"""Prüft Auswahl und API-Orchestrierung mit Doubles; keine Kernel-/Fusion-Abnahme."""

import importlib
from pathlib import Path
import sys
from types import ModuleType, SimpleNamespace as NS
import unittest
from unittest.mock import Mock, patch

ADDIN_PATH = Path(__file__).resolve().parents[1] / 'fusion_addin/BossFormPilot'


class Collection:
    def __init__(self, items=()):
        self.items = list(items)

    @property
    def count(self):
        return len(self.items)

    def item(self, index):
        return self.items[index]

    def add(self, item):
        self.items.append(item)


class GeometryTests(unittest.TestCase):
    def setUp(self):
        package = ModuleType('_boss_geometry_test')
        package.__path__ = [str(ADDIN_PATH)]
        core = ModuleType('adsk.core')
        core.ValueInput = NS(createByReal=lambda value: value)
        core.Point3D = NS(create=lambda x, y, z: NS(x=x, y=y, z=z))
        core.ObjectCollection = NS(create=Collection)
        fusion = ModuleType('adsk.fusion')
        for cls, kind in [('SketchPoint', 'point'), ('SketchLine', 'line'), ('BRepBody', 'body')]:
            setattr(fusion, cls, NS(cast=lambda obj, kind=kind: obj if getattr(obj, 'kind', '') == kind else None))
        fusion.DesignTypes = NS(ParametricDesignType=1)
        fusion.ExtentDirections = NS(PositiveExtentDirection=1, NegativeExtentDirection=-1)
        fusion.FeatureOperations = NS(NewBodyFeatureOperation='new', CutFeatureOperation='cut', JoinFeatureOperation='join')
        fusion.FeatureHealthStates = NS(ErrorFeatureHealthState='error')
        fusion.DistanceExtentDefinition = NS(create=lambda value: ('distance', value))
        fusion.ToEntityExtentDefinition = NS(create=lambda body, chained: NS(
            entity=body, isChained=chained, isMinimumSolution=True
        ))
        adsk = ModuleType('adsk')
        adsk.core, adsk.fusion = core, fusion
        self.modules = patch.dict(sys.modules, {
            '_boss_geometry_test': package, 'adsk': adsk, 'adsk.core': core, 'adsk.fusion': fusion,
        })
        self.modules.start()
        self.addCleanup(self.modules.stop)
        self.engine = importlib.import_module('_boss_geometry_test.geometry')
        self.model = importlib.import_module('_boss_geometry_test.model')
        self.component = object()
        self.design = NS(activeComponent=self.component, designType=1)
        self.sketch = Mock(parentComponent=self.component, referencePlane=object())

    def point(self, x, y, z=0, sketch=None):
        return NS(kind='point', nativeObject=None, isValid=True,
                  parentSketch=sketch or self.sketch, geometry=NS(x=x, y=y, z=z))

    def body(self):
        return NS(kind='body', nativeObject=None, isValid=True, isSolid=True, parentComponent=self.component)

    def test_line_and_duplicate_point_are_processed_once(self):
        first, second = self.point(0, 0), self.point(1, 0)
        line = NS(kind='line', nativeObject=None, startSketchPoint=first, endSketchPoint=second)
        result = self.engine.prepare_selection(self.design, [line, first])
        self.assertEqual(result.points, [first, second])

    def test_face_bound_selection_does_not_read_reference_plane_or_roll_timeline(self):
        component = self.component

        class FaceBoundSketch:
            parentComponent = component
            isParametric = True

            @property
            def referencePlane(self):
                raise RuntimeError('3 : referencePlane is a BRepFace - need to roll timeline back before sketch')

        sketch = FaceBoundSketch()
        point = self.point(0, 0, sketch=sketch)
        result = self.engine.prepare_selection(self.design, [point], self.body())
        self.assertIs(result.sketch, sketch)
        self.assertEqual(result.points, [point])
        self.assertIs(result.design, self.design)

    def timeline_sketch(self, fail_on_read=False, fail_to_roll=False):
        timeline = NS(markerPosition=12)
        plane = NS(isValid=True)

        class HistoricalSketch:
            @property
            def referencePlane(self):
                if timeline.markerPosition != 4:
                    raise RuntimeError('referencePlane is a BRepFace - need to roll timeline back before sketch')
                if fail_on_read:
                    raise RuntimeError('Referenzfläche nicht verfügbar')
                return plane

        sketch = HistoricalSketch()

        def roll_before(before):
            self.assertTrue(before)
            timeline.markerPosition = 4
            return not fail_to_roll

        sketch.timelineObject = NS(rollTo=Mock(side_effect=roll_before))
        return sketch, NS(timeline=timeline), plane

    def test_face_reference_is_read_at_sketch_history_and_marker_is_restored(self):
        sketch, design, plane = self.timeline_sketch()
        self.assertIs(self.engine._reference_plane(sketch, design), plane)
        sketch.timelineObject.rollTo.assert_called_once_with(True)
        self.assertEqual(design.timeline.markerPosition, 12)

    def test_reference_read_failure_still_restores_original_marker(self):
        sketch, design, _ = self.timeline_sketch(fail_on_read=True)
        with self.assertRaisesRegex(RuntimeError, 'Referenzfläche'):
            self.engine._reference_plane(sketch, design)
        self.assertEqual(design.timeline.markerPosition, 12)

    def test_failed_rollback_still_restores_original_marker(self):
        sketch, design, _ = self.timeline_sketch(fail_to_roll=True)
        with self.assertRaisesRegex(ValueError, 'zurückgesetzt'):
            self.engine._reference_plane(sketch, design)
        self.assertEqual(design.timeline.markerPosition, 12)

    def test_reference_that_is_invalid_after_restoring_marker_is_rejected(self):
        sketch, design, plane = self.timeline_sketch()
        plane.isValid = False
        with self.assertRaisesRegex(ValueError, 'nicht mehr gültig'):
            self.engine._reference_plane(sketch, design)
        self.assertEqual(design.timeline.markerPosition, 12)

    def test_selection_rejects_mixed_sketches_components_and_nonplanar_points(self):
        bad_sketch = Mock(parentComponent=self.component)
        foreign = Mock(parentComponent=object())
        for points in ([self.point(0, 0), self.point(1, 0, sketch=bad_sketch)],
                       [self.point(0, 0, sketch=foreign)], [self.point(0, 0, z=0.1)]):
            with self.subTest(points=points), self.assertRaises(ValueError):
                self.engine.prepare_selection(self.design, points)

    def test_target_must_be_solid_in_active_component(self):
        target = self.body()
        target.parentComponent = object()
        with self.assertRaises(ValueError):
            self.engine.prepare_selection(self.design, [self.point(0, 0)], target)
        target.parentComponent, target.isSolid = self.component, False
        with self.assertRaises(ValueError):
            self.engine.prepare_selection(self.design, [self.point(0, 0)], target)

    def test_no_model_or_direct_design_has_readable_error(self):
        for design in (None, NS(designType=0)):
            with self.assertRaises(ValueError):
                self.engine.prepare_selection(design, [self.point(0, 0)])

    def test_missing_positions_remain_invalid_with_native_minimum_zero(self):
        with self.assertRaisesRegex(ValueError, 'mindestens einen Skizzenpunkt'):
            self.engine.prepare_selection(self.design, [])

    def test_direction_handles_flipped_sketch_normal_and_reversal(self):
        source = NS(normal=1)
        with patch.object(self.engine, '_normal', side_effect=lambda sketch: NS(
            dotProduct=lambda other: sketch.normal * other.value, value=sketch.normal
        )):
            for normal in (1, -1):
                for reverse in (False, True):
                    with self.subTest(normal=normal, reverse=reverse):
                        expected = normal * (-1 if reverse else 1)
                        self.assertEqual(self.engine._direction(source, NS(normal=normal), reverse), expected)
                        self.assertEqual(self.engine._direction(source, NS(normal=normal), reverse, True), -expected)

    def test_cut_explicitly_limits_participants_and_converts_mm_to_cm(self):
        definition = Mock()
        definition.setOneSideExtent.return_value = True
        feature = NS(healthState='ok')
        extrudes = Mock()
        extrudes.createInput.return_value = definition
        extrudes.add.return_value = feature
        component = NS(features=NS(extrudeFeatures=extrudes))
        sketch = NS(profiles=Collection(['profile']), isVisible=True)
        target = self.body()
        self.engine._extrude(component, sketch, 'cut', -1, 'Bohrung', depth_mm=6, participants=[target])
        self.assertEqual(definition.participantBodies, [target])
        self.assertEqual(definition.setOneSideExtent.call_args.args[0], ('distance', 0.6))
        self.assertFalse(sketch.isVisible)

    def test_all_modes_limit_cuts_to_boss_or_explicit_target(self):
        for mode in self.model.BORE_MODES:
            for with_target in (False, True):
                if mode == 'through_all' and not with_target:
                    continue
                with self.subTest(mode=mode, target=with_target):
                    target = self.body() if with_target else None
                    boss = self.body()
                    joined = NS(volume=12)
                    extrusion = NS(bodies=Collection([boss]), endFaces=Collection(['top']))
                    cut = NS(healthState='ok', bodies=Collection([NS(volume=11)]))
                    combine = Mock()
                    combine.add.return_value = NS(healthState='ok', bodies=Collection([joined]))
                    component = NS(features=NS(combineFeatures=combine))
                    selection = self.engine.PreparedSelection(component, self.sketch, [self.point(0, 0)], target)
                    params = self.model.BossParameters(bore_mode=mode)
                    circle_sketch = NS()
                    with patch.object(self.engine, '_reference_plane', return_value='base-plane'), patch.object(
                        self.engine, '_circle_sketch', return_value=circle_sketch
                    ), patch.object(
                        self.engine, '_direction', return_value=1
                    ), patch.object(self.engine, '_extrude', side_effect=[extrusion] + [cut] * (2 if mode == 'insert' else 1)) as extrude:
                        self.assertEqual(self.engine.create_bosses(selection, params, True), 1)
                    expected = [joined] if mode == 'through_all' else [boss]
                    self.assertEqual(extrude.call_args_list[1].kwargs['participants'], expected)
                    if mode == 'through_all':
                        self.assertIsNone(extrude.call_args_list[1].args[5])
                    self.assertEqual(combine.add.call_count, int(with_target))

    def test_insert_cuts_seat_then_deeper_clearance_at_both_line_endpoints_before_join(self):
        for shape in self.model.SHAPES:
            for reverse in (False, True):
                for with_target in (False, True):
                    with self.subTest(shape=shape, reverse=reverse, target=with_target):
                        first, second = self.point(0, 0), self.point(2, 0)
                        line = NS(kind='line', nativeObject=None, startSketchPoint=first, endSketchPoint=second)
                        target = self.body() if with_target else None
                        selection = self.engine.prepare_selection(self.design, [line], target)
                        events = []
                        bosses = [self.body(), self.body()]
                        bases = [NS(bodies=Collection([body]), endFaces=Collection([f'top-{i}']))
                                 for i, body in enumerate(bosses)]
                        combine = Mock()
                        combine.add.side_effect = lambda _: (
                            events.append('join') or NS(healthState='ok', bodies=Collection([target]))
                        )
                        selection.component = NS(features=NS(combineFeatures=combine))
                        params = self.model.BossParameters(shape=shape, bore_mode='insert', reverse=reverse)
                        count_new = 0

                        def extrude(*args, **kwargs):
                            nonlocal count_new
                            events.append(args[2])
                            if args[2] == 'new':
                                count_new += 1
                                return bases[count_new - 1]
                            return NS(healthState='ok')

                        with patch.object(self.engine, '_reference_plane', return_value='base'), patch.object(
                            self.engine, '_circle_sketch', return_value=NS()
                        ) as circle, patch.object(self.engine, '_direction', return_value=-1 if reverse else 1), patch.object(
                            self.engine, '_extrude', side_effect=extrude
                        ) as cuts:
                            self.assertEqual(self.engine.create_bosses(selection, params, True), 2)
                        self.assertEqual(events, ['new', 'new', 'cut', 'cut', 'cut', 'cut'] + ['join'] * (2 if with_target else 0))
                        self.assertEqual([call.args[3] for call in circle.call_args_list[2:]], [5, 3.2, 5, 3.2])
                        self.assertEqual([call.args[5] for call in cuts.call_args_list[2:]], [4, 6, 4, 6])
                        for index, call in enumerate(cuts.call_args_list[2:]):
                            self.assertIs(call.kwargs['participants'][0], bosses[index // 2])
                            self.assertEqual(len(call.kwargs['participants']), 1)
                            self.assertEqual(call.args[3], -1 if reverse else 1)

    def test_base_through_cut_ends_on_far_body_side_in_both_directions(self):
        for direction in (1, -1):
            with self.subTest(direction=direction):
                definition = Mock()
                definition.setOneSideExtent.return_value = True
                feature = NS(healthState='ok')
                extrudes = Mock()
                extrudes.createInput.return_value = definition
                extrudes.add.return_value = feature
                component = NS(features=NS(extrudeFeatures=extrudes))
                sketch = NS(profiles=Collection(['profile']), isVisible=True)
                target = self.body()
                self.engine._extrude(component, sketch, 'cut', direction, 'Durchgang', participants=[target])
                extent, actual_direction, taper = definition.setOneSideExtent.call_args.args
                self.assertIs(extent.entity, target)
                self.assertFalse(extent.isMinimumSolution)
                self.assertFalse(extent.isChained)
                self.assertEqual(actual_direction, direction)
                self.assertEqual(taper, 0)
                self.assertEqual(definition.participantBodies, [target])
                extrudes.add.assert_called_once_with(definition)

    def test_base_through_cut_rejects_missing_or_multiple_participants(self):
        for participants in (None, [], [self.body(), self.body()]):
            with self.subTest(participants=participants):
                extrudes = Mock()
                component = NS(features=NS(extrudeFeatures=extrudes))
                sketch = NS(profiles=Collection(['profile']), isVisible=True)
                with self.assertRaisesRegex(ValueError, 'genau einen verbundenen Schnittkörper'):
                    self.engine._extrude(component, sketch, 'cut', -1, 'Durchgang', participants=participants)
                extrudes.add.assert_not_called()

    def run_line_through_all(self, shape='cylinder', reverse=False, linked=True,
                             volumes=(21, 20), split_at=None, duplicate=False,
                             mode='through_all', depth_mm=6):
        first, second = self.point(0, 0), self.point(2, 0)
        line = NS(kind='line', nativeObject=None, startSketchPoint=first, endSketchPoint=second)
        target = self.body()
        selection = self.engine.prepare_selection(self.design, [line, first] if duplicate else [line], target)
        events = []
        bosses = [self.body(), self.body()]
        joined = [NS(volume=21), NS(volume=22)]
        results = [NS(volume=volume) for volume in volumes]
        definitions = []

        def combine_input(current, tools):
            definition = NS(target=current, tools=tools)
            definitions.append(definition)
            return definition

        def combine_add(definition):
            index = len([event for event in events if event[0] == 'join'])
            events.append(('join', definition))
            return NS(healthState='ok', bodies=Collection([joined[index]]))

        combine = NS(createInput=combine_input, add=combine_add)
        selection.component = NS(features=NS(combineFeatures=combine))
        base_features = [NS(bodies=Collection([body]), endFaces=Collection([f'top-{index}']))
                         for index, body in enumerate(bosses)]
        calls = []

        def extrude(*args, **kwargs):
            calls.append((args, kwargs))
            if args[2] == 'new':
                index = len([event for event in events if event[0] == 'new'])
                events.append(('new', index))
                return base_features[index]
            index = len([event for event in events if event[0] == 'cut'])
            events.append(('cut', index))
            bodies = [results[index]] if split_at != index else [results[index], NS(volume=1)]
            return NS(healthState='ok', bodies=Collection(bodies), errorOrWarningMessage='')

        def circle(*args):
            events.append(('profile', args[1]))
            return NS()

        params = self.model.BossParameters(shape=shape, bore_mode=mode, reverse=reverse, depth_mm=depth_mm)
        with patch.object(self.engine, '_reference_plane', return_value='base-plane'), patch.object(
            self.engine, '_circle_sketch', side_effect=circle
        ) as profiles, patch.object(self.engine, '_direction', return_value=-1 if reverse else 1), patch.object(
            self.engine, '_extrude', side_effect=extrude
        ):
            count = self.engine.create_bosses(selection, params, linked)
        return NS(count=count, events=events, calls=calls, definitions=definitions,
                  target=target, bosses=bosses, joined=joined, results=results, profiles=profiles)

    def test_line_through_all_cuts_final_joined_body_at_both_endpoints(self):
        for shape in self.model.SHAPES:
            for reverse in (False, True):
                for linked in (False, True):
                    with self.subTest(shape=shape, reverse=reverse, linked=linked):
                        case = self.run_line_through_all(shape, reverse, linked)
                        self.assertEqual(case.count, 2)
                        self.assertEqual([event[0] for event in case.events],
                                         ['profile', 'new', 'profile', 'new', 'profile', 'profile',
                                          'join', 'join', 'cut', 'cut'])
                        self.assertIs(case.definitions[0].target, case.target)
                        self.assertIs(case.definitions[1].target, case.joined[0])
                        self.assertEqual(case.calls[2][1]['participants'], [case.joined[1]])
                        self.assertEqual(case.calls[3][1]['participants'], [case.results[0]])
                        for args, kwargs in case.calls[2:]:
                            self.assertIsNone(args[5])
                            self.assertEqual(args[3], -1 if reverse else 1)
                            self.assertEqual(len(kwargs['participants']), 1)
                        for call in case.profiles.call_args_list:
                            self.assertEqual(call.args[-1], linked)

    def test_duplicate_line_endpoint_does_not_add_a_third_bore(self):
        case = self.run_line_through_all(duplicate=True)
        self.assertEqual(case.count, 2)
        self.assertEqual(len([event for event in case.events if event[0] == 'cut']), 2)

    def test_deep_blind_and_insert_bores_cut_current_joined_body_to_exact_depth(self):
        for mode in ('blind', 'insert'):
            for shape in self.model.SHAPES:
                for reverse in (False, True):
                    with self.subTest(mode=mode, shape=shape, reverse=reverse):
                        case = self.run_line_through_all(shape=shape, reverse=reverse, mode=mode,
                                                         depth_mm=10, volumes=(21, 20, 19, 18))
                        events = [event[0] for event in case.events]
                        self.assertLess(max(i for i, event in enumerate(events) if event == 'join'), events.index('cut'))
                        expected_depths = [4, 10, 4, 10] if mode == 'insert' else [10, 10]
                        self.assertEqual([args[5] for args, _ in case.calls[2:]], expected_depths)
                        for index, (args, kwargs) in enumerate(case.calls[2:]):
                            expected = case.joined[-1] if index == 0 else case.results[index - 1]
                            self.assertIs(kwargs['participants'][0], expected)
                            self.assertEqual(len(kwargs['participants']), 1)
                            self.assertEqual(args[3], -1 if reverse else 1)
                        self.assertEqual(events.count('join'), 2)

    def test_deep_bore_without_material_removal_reports_position(self):
        with self.assertRaisesRegex(ValueError, 'Position 1:.*kein Material'):
            self.run_line_through_all(mode='insert', depth_mm=10, volumes=(22, 20, 19, 18))

    def test_through_all_without_material_removal_fails_at_first_position(self):
        with self.assertRaisesRegex(ValueError, 'Position 1:.*kein Material.*vorher: 22000 mm³; nachher: 22000 mm³'):
            self.run_line_through_all(volumes=(22, 20))

    def test_through_all_without_material_removal_fails_at_second_position(self):
        with self.assertRaisesRegex(ValueError, 'Position 2:.*kein Material'):
            self.run_line_through_all(volumes=(21, 21))

    def test_through_all_rejects_split_result_body(self):
        with self.assertRaisesRegex(ValueError, 'Position 1:.*einzelnen Ergebniskörper'):
            self.run_line_through_all(split_at=0)

    def test_failed_second_position_reports_position_without_continuing(self):
        first = NS(bodies=Collection([self.body()]), endFaces=Collection(['top']))
        selection = self.engine.PreparedSelection(NS(), self.sketch, [self.point(0, 0), self.point(1, 0)], None)
        with patch.object(self.engine, '_reference_plane', return_value='base-plane'), patch.object(
            self.engine, '_circle_sketch', return_value=NS()
        ), patch.object(
            self.engine, '_direction', return_value=1
        ), patch.object(self.engine, '_extrude', side_effect=[first, RuntimeError('Kernel-Fehler')]) as extrude:
            with self.assertRaisesRegex(ValueError, 'Position 2'):
                self.engine.create_bosses(selection, self.model.BossParameters(), False)
        self.assertEqual(extrude.call_count, 2)


if __name__ == '__main__':
    unittest.main()
