"""Native Fusion-Features; Aufruf ausschließlich im Execute-Event des Befehls."""

from dataclasses import dataclass

import adsk.core
import adsk.fusion

from . import model


@dataclass
class PreparedSelection:
    component: object
    sketch: object
    points: list
    target: object
    design: object = None


def _native(entity):
    return entity.nativeObject or entity


def prepare_selection(design, entities, target=None):
    """Prüft ausschließlich lesend; alle Positionen liegen in einer aktiven Komponente."""
    if design is None:
        raise ValueError('Öffne zuerst ein Fusion-Konstruktionsdokument.')
    if design.designType != adsk.fusion.DesignTypes.ParametricDesignType:
        raise ValueError('Für BossFormPilot ist ein parametrisches Design mit aktivierter Historie erforderlich.')
    if not entities:
        raise ValueError('Wähle mindestens einen Skizzenpunkt oder eine Skizzenlinie.')
    component = design.activeComponent
    points = []
    source_sketch = None
    for selected in entities:
        entity = _native(selected)
        point = adsk.fusion.SketchPoint.cast(entity)
        line = adsk.fusion.SketchLine.cast(entity)
        if point:
            candidates = [point]
        elif line:
            candidates = [line.startSketchPoint, line.endSketchPoint]
        else:
            raise ValueError('Es sind nur Skizzenpunkte und gerade Skizzenlinien erlaubt.')
        for candidate in candidates:
            sketch = candidate.parentSketch
            if not candidate.isValid or sketch.parentComponent != component:
                raise ValueError('Alle Positionen müssen in der aktiven Komponente liegen.')
            if source_sketch is None:
                source_sketch = sketch
            elif sketch != source_sketch:
                raise ValueError('Alle Positionen müssen aus derselben Skizze stammen.')
            if abs(model.cm_to_mm(candidate.geometry.z)) > model.POSITION_TOLERANCE_MM:
                raise ValueError('Alle Positionen müssen in der planaren Skizzenebene liegen.')
            points.append(candidate)
    # referencePlane kann bei einer BRepFace ohne Timeline-Rollback fehlschlagen.
    # In der Eingabevalidierung weder diese Eigenschaft lesen noch die Timeline ändern.
    if not source_sketch.isParametric:
        raise ValueError('Die Quellskizze muss parametrisch an eine Ebene oder planare Fläche gebunden sein.')
    coordinates = [tuple(model.cm_to_mm(v) for v in (p.geometry.x, p.geometry.y, p.geometry.z)) for p in points]
    points = [points[index] for index in model.unique_position_indices(coordinates)]
    if target is not None:
        target = adsk.fusion.BRepBody.cast(_native(target))
        if not target or not target.isValid or not target.isSolid or target.parentComponent != component:
            raise ValueError('Der Zielkörper muss ein gültiger Volumenkörper der aktiven Komponente sein.')
    return PreparedSelection(component, source_sketch, points, target, design)


def _reference_plane(sketch, design):
    """Liest die ursprüngliche Skizzenauflage nur im Execute-Event aus.

    Für flächengebundene Skizzen muss der Marker vor der Skizze stehen. Es werden
    während des Rollbacks keine Features angelegt und keine Skizzen umdefiniert.
    """
    if design is None:
        raise ValueError('Das zugehörige Fusion-Design ist nicht verfügbar.')
    timeline = design.timeline
    original_marker = timeline.markerPosition
    try:
        if not sketch.timelineObject.rollTo(True):
            raise ValueError('Die Zeitleiste konnte zum Lesen der Skizzenauflage nicht zurückgesetzt werden.')
        plane = sketch.referencePlane
        if plane is None:
            raise ValueError('Die Quellskizze besitzt keine gültige Ebene oder planare Fläche.')
    finally:
        timeline.markerPosition = original_marker
    if not plane.isValid:
        raise ValueError('Die ursprüngliche Skizzenauflage ist am aktuellen Zeitleistenstand nicht mehr gültig.')
    return plane


def _normal(sketch):
    origin = sketch.sketchToModelSpace(adsk.core.Point3D.create(0, 0, 0))
    above = sketch.sketchToModelSpace(adsk.core.Point3D.create(0, 0, 1))
    normal = origin.vectorTo(above)
    normal.normalize()
    return normal


def _direction(source_sketch, profile_sketch, reverse=False, inward=False):
    sign = 1 if _normal(source_sketch).dotProduct(_normal(profile_sketch)) >= 0 else -1
    if reverse:
        sign *= -1
    if inward:
        sign *= -1
    directions = adsk.fusion.ExtentDirections
    return directions.PositiveExtentDirection if sign > 0 else directions.NegativeExtentDirection


def _circle_sketch(component, plane, source_point, diameter_mm, name, link_positions):
    sketch = component.sketches.addWithoutEdges(plane)
    if sketch is None:
        raise ValueError('Die Profilskizze konnte nicht erstellt werden.')
    sketch.name = name
    projected = sketch.project2([source_point], link_positions)
    if len(projected) != 1 or adsk.fusion.SketchPoint.cast(projected[0]) is None:
        raise ValueError('Der Skizzenpunkt konnte nicht eindeutig projiziert werden.')
    center = projected[0]
    if not link_positions:
        center.isFixed = True
    radius = model.mm_to_cm(diameter_mm / 2)
    circle = sketch.sketchCurves.sketchCircles.addByCenterRadius(center, radius)
    text_point = adsk.core.Point3D.create(center.geometry.x + radius * 1.3, center.geometry.y + radius * 1.3, 0)
    dimension = sketch.sketchDimensions.addDiameterDimension(circle, text_point)
    dimension.parameter.value = model.mm_to_cm(diameter_mm)
    if sketch.profiles.count != 1:
        raise ValueError('Für den Aufsatz wurde kein eindeutiges Kreisprofil gefunden.')
    return sketch


def _check_feature(feature):
    if feature is None:
        raise ValueError('Fusion hat kein gültiges Feature erzeugt.')
    if feature.healthState == adsk.fusion.FeatureHealthStates.ErrorFeatureHealthState:
        raise ValueError(feature.errorOrWarningMessage or 'Fusion meldet einen Geometriefehler.')
    return feature


def _extrude(component, sketch, operation, direction, name, depth_mm=None, taper=0, participants=None):
    extrudes = component.features.extrudeFeatures
    definition = extrudes.createInput(sketch.profiles.item(0), operation)
    if depth_mm is None:
        if participants is None or len(participants) != 1:
            raise ValueError('Der Grundkörper-Durchgang benötigt genau einen verbundenen Schnittkörper.')
        # Parametrisch bis zur fernen Seite des gewählten Körpers schneiden.
        # Die nahe Seite ist die Aufsatzoberseite und wäre keine Durchbohrung.
        extent = adsk.fusion.ToEntityExtentDefinition.create(participants[0], False)
        if extent is None:
            raise ValueError('Die Rückseite des verbundenen Körpers konnte nicht als Bohrungsende gesetzt werden.')
        extent.isMinimumSolution = False
    else:
        extent = adsk.fusion.DistanceExtentDefinition.create(
            adsk.core.ValueInput.createByReal(model.mm_to_cm(depth_mm))
        )
    if not definition.setOneSideExtent(extent, direction, adsk.core.ValueInput.createByReal(taper)):
        raise ValueError('Die Extrusionsrichtung oder -länge konnte nicht gesetzt werden.')
    if participants is not None:
        # Ohne diese Begrenzung würde Fusion alle geschnittenen Körper einbeziehen.
        definition.participantBodies = participants
    feature = _check_feature(extrudes.add(definition))
    feature.name = name
    sketch.isVisible = False
    return feature


def _join_bases(component, target, bases):
    for index, _, _, body in bases:
        try:
            tools = adsk.core.ObjectCollection.create()
            tools.add(body)
            definition = component.features.combineFeatures.createInput(target, tools)
            definition.operation = adsk.fusion.FeatureOperations.JoinFeatureOperation
            definition.isKeepToolBodies = False
            feature = _check_feature(component.features.combineFeatures.add(definition))
            feature.name = f'BossFormPilot {index} – Verbinden'
            if feature.bodies.count != 1:
                raise ValueError('Der Aufsatz konnte nicht mit dem Zielkörper verbunden werden.')
            target = feature.bodies.item(0)
        except Exception as error:
            raise ValueError(f'Verbindung an Position {index}: {error}') from error
    return target


def create_bosses(selection, parameters, link_positions):
    """Erzeugt Aufsätze, Bohrungen und optional Verbindungen in einer Befehlstransaktion.

    Der aufrufende Execute-Handler muss bei jeder Ausnahme executeFailed setzen,
    damit Fusion auch bereits erstellte Features dieses Aufrufs zurückrollt.
    """
    parameters.validate(has_target=selection.target is not None)
    component = selection.component
    source = selection.sketch
    target = selection.target
    operations = adsk.fusion.FeatureOperations
    # Einmalig mit abgesichertem Rollback lesen, bevor neue Features entstehen.
    reference_plane = _reference_plane(source, selection.design)
    bases = []
    # Zuerst alle Grundprofile erzeugen, bevor ein Zielkörper seine Topologie ändert.
    for index, point in enumerate(selection.points, 1):
        try:
            sketch = _circle_sketch(
                component, reference_plane, point, parameters.base_diameter_mm,
                f'BossFormPilot {index} – Grundprofil', link_positions
            )
            feature = _extrude(
                component, sketch, operations.NewBodyFeatureOperation,
                _direction(source, sketch, parameters.reverse),
                f'BossFormPilot {index} – Aufsatz', parameters.height_mm, parameters.taper_radians
            )
            if feature.bodies.count != 1:
                raise ValueError('Die Extrusion hat keinen einzelnen Aufsatz erzeugt.')
            body = feature.bodies.item(0)
            body.name = f'BossFormPilot_Aufsatz_{index}'
            bases.append((index, point, feature, body))
        except Exception as error:
            raise ValueError(f'Position {index}: {error}') from error

    bores = []
    # Alle aufliegenden Bohrprofile vor dem Verbinden anlegen. Dabei bleiben die
    # Oberseiten und die projizierten Quellpunkte noch unverändert verfügbar.
    for index, point, feature, body in bases:
        try:
            if feature.endFaces is None or feature.endFaces.count != 1:
                raise ValueError('Die Oberseite des Aufsatzes konnte nicht eindeutig bestimmt werden.')
            for step in parameters.bore_steps:
                bore = _circle_sketch(
                    component, feature.endFaces.item(0), point, step.diameter_mm,
                    f'BossFormPilot {index} – {step.label} – Profil', link_positions
                )
                direction = _direction(source, bore, parameters.reverse, inward=True)
                bores.append((index, bore, direction, body, step))
        except Exception as error:
            raise ValueError(f'Position {index}: {error}') from error

    cut_joined = parameters.bore_mode == 'through_all' or parameters.cuts_into_target
    if cut_joined:
        # Den endgültig verbundenen Körper schneiden. Ein späterer Join darf
        # keine zuvor getrennt geschnittenen Bohrungen wieder auffüllen.
        target = _join_bases(component, target, bases)

    for index, bore, direction, body, step in bores:
        try:
            participant = target if cut_joined else body
            volume_before = participant.volume if cut_joined else None
            cut = _extrude(
                component, bore, operations.CutFeatureOperation,
                direction,
                f'BossFormPilot {index} – {step.label}',
                step.depth_mm,
                participants=[participant]
            )
            if cut_joined:
                if cut.bodies.count != 1:
                    raise ValueError('Der Bohrungsschnitt hat keinen einzelnen Ergebniskörper erzeugt.')
                target = cut.bodies.item(0)
                volume_after = target.volume
                if not 0 < volume_after < volume_before:
                    detail = cut.errorOrWarningMessage
                    raise ValueError(
                        f'Der Bohrungsschnitt ({step.label}) hat kein Material aus dem verbundenen Körper entfernt. '
                        f'Volumen vorher: {volume_before * 1000:.12g} mm³; '
                        f'nachher: {volume_after * 1000:.12g} mm³. '
                        f'Fusion-Hinweis: {detail or "Kein zusätzlicher Hinweis."}'
                    )
        except Exception as error:
            raise ValueError(f'Position {index}: {error}') from error

    if target is not None and not cut_joined:
        _join_bases(component, target, bases)
    return len(bases)
