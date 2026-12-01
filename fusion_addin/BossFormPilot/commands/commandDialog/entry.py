"""Deutscher Dialog und Befehlstransaktion für die Grundgeometrie."""

import html
import os

import adsk.core

from ... import config, model
from ...lib import fusionAddInUtils as futil

app = adsk.core.Application.get()
ui = app.userInterface

CMD_ID = f'{config.COMPANY_NAME}_{config.ADDIN_NAME}_cmdDialog'
CMD_NAME = 'BossFormPilot'
CMD_TITLE = f'{CMD_NAME} – Version {config.ADDIN_VERSION}'
CMD_DESCRIPTION = f'Schraubdome und Abstandshalter – Version {config.ADDIN_VERSION}'
WORKSPACE_ID = 'FusionSolidEnvironment'
PANEL_ID = 'SolidCreatePanel'
LEGACY_PANEL_ID = 'SolidScriptsAddinsPanel'
ICON_FOLDER = os.path.join(
    os.path.dirname(os.path.abspath(__file__)), 'resources', 'bossformpilot', ''
)

definition_handlers = []
local_handlers = []


def _panel(panel_id=PANEL_ID):
    workspace = ui.workspaces.itemById(WORKSPACE_ID)
    return workspace.toolbarPanels.itemById(panel_id) if workspace else None


def start():
    """Registriert genau einen Befehl, auch bei erneutem Aufruf."""
    panel = _panel()
    if panel is None:
        raise RuntimeError('Das Fusion-Menü Volumenkörper → Erstellen ist nicht verfügbar.')

    # Bereits vorhandene eigene UI und Handler vor der Registrierung entfernen.
    stop()
    try:
        definition = ui.commandDefinitions.addButtonDefinition(
            CMD_ID, CMD_TITLE, CMD_DESCRIPTION, ICON_FOLDER
        )
        futil.add_handler(
            definition.commandCreated, command_created,
            local_handlers=definition_handlers
        )
        control = panel.controls.addCommand(definition)
        control.isPromotedByDefault = True
        control.isPromoted = True
    except Exception:
        stop()
        raise

    futil.log(f'{CMD_NAME} {config.ADDIN_VERSION} gestartet; Fusion {app.version}')


def stop():
    """Entfernt nur den eigenen Toolbar-Eintrag, seine Definition und Handler."""
    # Auch einen eigenen Eintrag aus der bisherigen Platzierung entfernen.
    for panel_id in (PANEL_ID, LEGACY_PANEL_ID):
        panel = _panel(panel_id)
        control = panel.controls.itemById(CMD_ID) if panel else None
        if control:
            control.deleteMe()
    definition = ui.commandDefinitions.itemById(CMD_ID)
    if definition:
        definition.deleteMe()
    definition_handlers.clear()
    local_handlers.clear()


def command_created(args: adsk.core.CommandCreatedEventArgs):
    command = args.command
    command.isOKButtonVisible = True
    command.okButtonText = 'Erstellen'
    command.cancelButtonText = 'Abbrechen'
    command.isExecutedWhenPreEmpted = False
    command.isPositionDependent = True
    inputs = command.commandInputs

    create_tab = inputs.addTabCommandInput('create_tab', 'Aufsatz erstellen')
    create_inputs = create_tab.children
    positions = create_inputs.addSelectionInput(
        'positions', 'Positionen', 'Skizzenpunkte oder Skizzenlinien auswählen'
    )
    positions.addSelectionFilter('SketchPoints')
    positions.addSelectionFilter('SketchLines')
    # Bei mehreren Auswahlfeldern die Freigabe vollständig selbst validieren.
    # Native Mindestzahlen können validateInputs abhängig vom Fokus überlagern.
    positions.setSelectionLimits(0, 0)
    target = create_inputs.addSelectionInput(
        'target_body', 'Zielkörper (optional)', 'Optional einen Volumenkörper auswählen'
    )
    target.addSelectionFilter('SolidBodies')
    target.setSelectionLimits(0, 0)

    def dropdown(input_id, label, labels, selected=0):
        control = create_inputs.addDropDownCommandInput(
            input_id, label, adsk.core.DropDownStyles.TextListDropDownStyle
        )
        for index, text in enumerate(labels):
            control.listItems.add(text, index == selected)
        return control

    dropdown('shape', 'Aufsatzform', ('Zylindrisch', 'Konisch'))
    for input_id, label, default in (
        ('height', 'Höhe', '8 mm'), ('top_diameter', 'Oberer Außendurchmesser', '10 mm'),
        ('bore_diameter', 'Bohrungsdurchmesser', '3.2 mm'), ('depth', 'Bohrungstiefe ab Oberseite', '6 mm'),
    ):
        create_inputs.addValueInput(input_id, label, 'mm', adsk.core.ValueInput.createByString(default))
    for input_id, label, default in (
        ('insert_diameter', 'Einschmelzdurchmesser', '5 mm'),
        ('insert_depth', 'Einschmelztiefe ab Oberseite', '4 mm'),
    ):
        control = create_inputs.addValueInput(input_id, label, 'mm', adsk.core.ValueInput.createByString(default))
        control.isVisible = False
    insert_help = create_inputs.addTextBoxCommandInput(
        'insert_help', '',
        'Die kleinere Bohrung reicht tiefer als der Einschmelzsitz und bietet Schraubenfreiraum. '
        'Beide Tiefen gelten ab der Aufsatzoberseite. Beispielwerte an den Einsatz anpassen; '
        'Vorlagen zum Speichern und Laden folgen in M4.', 3, True
    )
    insert_help.isVisible = False
    angle = dropdown('angle', 'Flankenwinkel zur Achse', tuple(f'{a}°' for a in model.CONE_ANGLES), selected=1)
    angle.isVisible = False
    create_inputs.addBoolValueInput('reverse', 'Richtung umkehren', True, '', False)
    dropdown('bore_mode', 'Bohrungsart', (
        'Sackloch', 'Durchgang durch den Aufsatz',
        'Durchgang durch Aufsatz und Grundkörper', 'Sitz für Einschmelzgewindeeinsatz'
    ))
    dropdown('position_link', 'Skizzenbezug', (
        'Bitte auswählen', 'Mit Quellskizze verknüpfen', 'Feste Positionen übernehmen'
    ))
    create_inputs.addTextBoxCommandInput('base_diameter', '', 'Fußdurchmesser: 10 mm', 1, True)
    create_inputs.addTextBoxCommandInput(
        'status', '', 'Skizzenpositionen wählen und Skizzenbezug festlegen. Vorschau und Fußübergänge folgen in M3.',
        5, True
    )

    library_tab = inputs.addTabCommandInput('library_tab', 'Vorlagen verwalten')
    library_tab.children.addTextBoxCommandInput(
        'library_status', '',
        'Die Vorlagenbibliothek steht in einem späteren Entwicklungsschritt zur Verfügung.',
        2, True
    )
    for event, callback in (
        (command.preSelect, command_pre_select),
        (command.execute, command_execute), (command.inputChanged, command_input_changed),
        (command.validateInputs, command_validate_input), (command.destroy, command_destroy),
    ):
        futil.add_handler(event, callback, local_handlers=local_handlers)


def _creation_inputs(inputs):
    tab = inputs.itemById('create_tab')
    return tab.children if tab else inputs


def _parameters(inputs):
    def length(input_id):
        control = inputs.itemById(input_id)
        if not control.isValidExpression:
            raise ValueError(f'Ungültiger Maßausdruck: {control.name}.')
        return model.cm_to_mm(control.value)

    mode = model.BORE_MODES[inputs.itemById('bore_mode').selectedItem.index]
    return model.BossParameters(
        shape=model.SHAPES[inputs.itemById('shape').selectedItem.index],
        height_mm=length('height'), top_diameter_mm=length('top_diameter'),
        angle_deg=model.CONE_ANGLES[inputs.itemById('angle').selectedItem.index],
        bore_mode=mode, bore_diameter_mm=length('bore_diameter'),
        depth_mm=length('depth') if mode in ('blind', 'insert') else 0,
        reverse=inputs.itemById('reverse').value,
        insert_diameter_mm=length('insert_diameter') if mode == 'insert' else 0,
        insert_depth_mm=length('insert_depth') if mode == 'insert' else 0,
    )


def _read_request(command_inputs):
    from ... import geometry
    import adsk.fusion

    inputs = _creation_inputs(command_inputs)
    parameters = _parameters(inputs)
    positions = inputs.itemById('positions')
    target_input = inputs.itemById('target_body')
    if target_input.selectionCount > 1:
        raise ValueError('Wähle höchstens einen Zielkörper oder lasse die Zielkörperauswahl leer.')
    target = target_input.selection(0).entity if target_input.selectionCount else None
    parameters.validate(has_target=target is not None)
    link_index = inputs.itemById('position_link').selectedItem.index
    if link_index == 0:
        raise ValueError('Wähle, ob die Positionen mit der Quellskizze verknüpft oder fest übernommen werden.')
    selection = geometry.prepare_selection(
        adsk.fusion.Design.cast(app.activeProduct),
        [positions.selection(i).entity for i in range(positions.selectionCount)], target
    )
    return parameters, selection, link_index == 1


def _update_status(command_inputs):
    inputs = _creation_inputs(command_inputs)
    try:
        parameters, selection, linked = _read_request(command_inputs)
        text = f'{len(selection.points)} eindeutige Position(en). ' + (
            'Ohne Zielkörper: eigenständige Körper. ' if selection.target is None
            else 'Mit Zielkörper verbinden. '
        ) + (
            'Mit Quellskizze verknüpft.' if linked else 'Positionen werden fest übernommen.'
        )
        if parameters.cuts_into_target:
            depth = f'{parameters.target_depth_mm:.3f}'.replace('.', ',')
            text += (
                f' Warnung: Die Bohrung reicht {depth} mm über die Aufsatzbasis in den Zielkörper '
                'und kann ihn durchbohren.'
            )
        valid = True
    except Exception as error:
        text = str(error)
        valid = False
    status = inputs.itemById('status')
    formatted = html.escape(text)
    if status.formattedText != formatted:
        status.formattedText = formatted
    return valid


def command_pre_select(args: adsk.core.SelectionEventArgs):
    selection_input = args.activeInput
    if selection_input and selection_input.id == 'target_body' and selection_input.selectionCount >= 1:
        args.isSelectable = False


def command_input_changed(args: adsk.core.InputChangedEventArgs):
    if args.input.id in ('status', 'base_diameter', 'insert_help'):
        return
    inputs = _creation_inputs(args.inputs)
    inputs.itemById('angle').isVisible = inputs.itemById('shape').selectedItem.index == 1
    inputs.itemById('depth').isVisible = inputs.itemById('bore_mode').selectedItem.index in (0, 3)
    is_insert = inputs.itemById('bore_mode').selectedItem.index == 3
    for input_id in ('insert_diameter', 'insert_depth', 'insert_help'):
        inputs.itemById(input_id).isVisible = is_insert
    try:
        parameters = _parameters(inputs)
        diameter = f'{parameters.base_diameter_mm:.3f}'.replace('.', ',')
        text = f'Fußdurchmesser: {diameter} mm'
    except Exception:
        text = 'Fußdurchmesser: ungültige Eingabe'
    foot = inputs.itemById('base_diameter')
    if foot.formattedText != text:
        foot.formattedText = text
    _update_status(args.inputs)


def command_validate_input(args: adsk.core.ValidateInputsEventArgs):
    args.areInputsValid = _update_status(args.inputs)


def command_execute(args: adsk.core.CommandEventArgs):
    try:
        parameters, selection, linked = _read_request(args.command.commandInputs)
        from ... import geometry
        count = geometry.create_bosses(selection, parameters, linked)
        futil.log(f'{CMD_NAME} {config.ADDIN_VERSION}: {count} Aufsatz/Aufsätze erstellt.')
    except Exception as error:
        # Die native Befehlstransaktion verwirft auch bereits erzeugte Teilgeometrie.
        args.executeFailed = True
        args.executeFailedMessage = f'BossFormPilot: {error}'
        futil.handle_error('BossFormPilot.execute')


def command_destroy(args: adsk.core.CommandEventArgs):
    local_handlers.clear()
