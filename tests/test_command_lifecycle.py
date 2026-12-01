"""Prüft UI-Lebenszyklus ohne Fusion; ersetzt keine manuelle Fusion-Abnahme."""

import importlib
from pathlib import Path
import sys
from types import ModuleType, SimpleNamespace
import unittest
from unittest.mock import Mock, patch


ADDIN_PATH = Path(__file__).resolve().parents[1] / 'fusion_addin' / 'BossFormPilot'


class CommandLifecycleTests(unittest.TestCase):
    def setUp(self):
        self.definitions = {}
        self.controls = {}
        self.legacy_controls = {}
        self.ui = Mock()
        self.panel = Mock()
        self.legacy_panel = Mock()
        panels = {'SolidCreatePanel': self.panel, 'SolidScriptsAddinsPanel': self.legacy_panel}
        self.ui.workspaces.itemById.return_value.toolbarPanels.itemById.side_effect = panels.get
        self.ui.commandDefinitions.itemById.side_effect = self.definitions.get
        self.panel.controls.itemById.side_effect = self.controls.get
        self.legacy_panel.controls.itemById.side_effect = self.legacy_controls.get
        self.ui.commandDefinitions.addButtonDefinition.side_effect = self.add_definition
        self.panel.controls.addCommand.side_effect = self.add_control

        package_name = '_bossformpilot_test'
        package = ModuleType(package_name)
        package.__path__ = [str(ADDIN_PATH)]
        core = ModuleType('adsk.core')
        core.CommandCreatedEventArgs = object
        core.CommandEventArgs = object
        core.InputChangedEventArgs = object
        core.ValidateInputsEventArgs = object
        core.SelectionEventArgs = object
        core.DropDownStyles = SimpleNamespace(TextListDropDownStyle=1)
        core.ValueInput = SimpleNamespace(createByString=lambda expression: expression)
        core.Application = SimpleNamespace(get=lambda: SimpleNamespace(
            userInterface=self.ui, version='test-runtime', activeProduct=object()
        ))
        adsk = ModuleType('adsk')
        adsk.core = core
        utilities = ModuleType(f'{package_name}.lib.fusionAddInUtils')
        utilities.log = Mock()
        utilities.handle_error = Mock()
        utilities.add_handler = lambda event, callback, *, local_handlers: local_handlers.append(
            (event, callback)
        )
        library = ModuleType(f'{package_name}.lib')
        library.fusionAddInUtils = utilities
        modules = {
            package_name: package,
            'adsk': adsk,
            'adsk.core': core,
            f'{package_name}.lib': library,
            f'{package_name}.lib.fusionAddInUtils': utilities,
        }
        self.module_patch = patch.dict(sys.modules, modules)
        self.module_patch.start()
        self.addCleanup(self.module_patch.stop)
        # Echte config.py und version.py verwenden, ohne Fusion zu importieren.
        importlib.import_module(f'{package_name}.config')
        self.entry = ModuleType(f'{package_name}.commands.commandDialog.entry')
        entry_path = ADDIN_PATH / 'commands' / 'commandDialog' / 'entry.py'
        self.entry.__file__ = str(entry_path)
        self.entry.__package__ = f'{package_name}.commands.commandDialog'
        exec(compile(entry_path.read_text(encoding='utf-8'), str(entry_path), 'exec'), self.entry.__dict__)

    def add_definition(self, command_id, *args):
        if command_id in self.definitions:
            raise RuntimeError('Doppelte Befehlsdefinition')
        definition = Mock()
        definition.command_id = command_id
        definition.deleteMe.side_effect = lambda: self.definitions.pop(command_id, None)
        self.definitions[command_id] = definition
        return definition

    def add_control(self, definition, *args):
        command_id = definition.command_id
        if command_id in self.controls:
            raise RuntimeError('Doppelter Toolbar-Eintrag')
        control = Mock()
        control.deleteMe.side_effect = lambda: self.controls.pop(command_id, None)
        self.controls[command_id] = control
        return control

    def test_repeated_start_and_stop_leave_no_duplicate_ui_or_handlers(self):
        for _ in range(3):
            self.entry.start()
            self.assertEqual(len(self.controls), 1)
            self.assertEqual(len(self.definitions), 1)
            self.assertEqual(len(self.entry.definition_handlers), 1)
        for _ in range(2):
            self.entry.stop()
            self.assertFalse(self.controls)
            self.assertFalse(self.definitions)
            self.assertFalse(self.entry.definition_handlers)

    def test_failed_registration_cleans_up_definition_and_handlers(self):
        self.panel.controls.addCommand.side_effect = RuntimeError('Toolbar nicht verfügbar')
        with self.assertRaises(RuntimeError):
            self.entry.start()
        self.assertFalse(self.definitions)
        self.assertFalse(self.controls)
        self.assertFalse(self.entry.definition_handlers)

    def test_missing_workspace_does_not_create_partial_ui(self):
        self.ui.workspaces.itemById.return_value = None
        with self.assertRaises(RuntimeError):
            self.entry.start()
        self.assertFalse(self.definitions)
        self.assertFalse(self.controls)

    def test_start_migrates_existing_own_control_from_addins_to_create(self):
        command_id = self.entry.CMD_ID
        self.add_definition(command_id)
        old_control = Mock()
        old_control.deleteMe.side_effect = lambda: self.legacy_controls.pop(command_id)
        self.legacy_controls[command_id] = old_control
        self.entry.start()
        self.assertFalse(self.legacy_controls)
        self.assertEqual(list(self.controls), [command_id])
        self.assertTrue(self.controls[command_id].isPromoted)
        self.assertTrue(self.controls[command_id].isPromotedByDefault)

    def test_dialog_uses_versioned_title_without_version_field_and_registers_geometry_events(self):
        self.entry.start()
        title = self.ui.commandDefinitions.addButtonDefinition.call_args.args[1]
        self.assertEqual(title, f'BossFormPilot – Version {self.entry.config.ADDIN_VERSION}')
        command = Mock()
        create_tab, library_tab = Mock(), Mock()
        command.commandInputs.addTabCommandInput.side_effect = [create_tab, library_tab]
        self.entry.command_created(SimpleNamespace(command=command))
        for tab in (create_tab, library_tab):
            for call in tab.children.addTextBoxCommandInput.call_args_list:
                self.assertNotEqual(call.args[0], 'version_info')
                self.assertNotIn(self.entry.config.ADDIN_VERSION, call.args[2])
        self.assertTrue(command.isOKButtonVisible)
        self.assertFalse(command.isExecutedWhenPreEmpted)
        self.assertEqual(command.cancelButtonText, 'Abbrechen')
        self.assertEqual(command.okButtonText, 'Erstellen')
        callbacks = [callback for _, callback in self.entry.local_handlers]
        self.assertEqual(callbacks, [self.entry.command_pre_select,
                                    self.entry.command_execute, self.entry.command_input_changed,
                                    self.entry.command_validate_input, self.entry.command_destroy])
        self.entry.command_destroy(None)
        self.assertFalse(self.entry.local_handlers)

    def test_invalid_request_aborts_transaction_with_readable_error(self):
        args = SimpleNamespace(command=Mock(), executeFailed=False, executeFailedMessage='')
        with patch.object(self.entry, '_read_request', side_effect=ValueError('Bohrung zu groß')):
            self.entry.command_execute(args)
        self.assertTrue(args.executeFailed)
        self.assertIn('Bohrung zu groß', args.executeFailedMessage)

    def test_failure_after_partial_geometry_aborts_the_whole_transaction(self):
        args = SimpleNamespace(command=Mock(), executeFailed=False, executeFailedMessage='')
        engine = ModuleType('_bossformpilot_test.geometry')
        engine.create_bosses = Mock(side_effect=RuntimeError('Position 2: Verbindung fehlgeschlagen'))
        with patch.dict(sys.modules, {'_bossformpilot_test.geometry': engine}), patch.object(
            self.entry, '_read_request', return_value=(object(), object(), True)
        ):
            self.entry.command_execute(args)
        self.assertTrue(args.executeFailed)
        self.assertIn('Position 2', args.executeFailedMessage)

    def request_inputs(self):
        fields = {
            'shape': SimpleNamespace(selectedItem=SimpleNamespace(index=1)),
            'angle': SimpleNamespace(selectedItem=SimpleNamespace(index=1)),
            'bore_mode': SimpleNamespace(selectedItem=SimpleNamespace(index=0)),
            'position_link': SimpleNamespace(selectedItem=SimpleNamespace(index=1)),
            'reverse': SimpleNamespace(value=False),
            'positions': SimpleNamespace(selectionCount=1, selection=lambda _: SimpleNamespace(entity='point')),
            'target_body': SimpleNamespace(selectionCount=0),
        }
        for name, value in [('height', 0.8), ('top_diameter', 1), ('bore_diameter', 0.32), ('depth', 0.6),
                            ('insert_diameter', 0.5), ('insert_depth', 0.4)]:
            fields[name] = SimpleNamespace(value=value, isValidExpression=True, name=name)
        fields['insert_help'] = SimpleNamespace(isVisible=False)
        inputs = Mock()
        inputs.itemById.side_effect = fields.get
        return inputs, fields

    def test_request_converts_fusion_internal_units_to_mm(self):
        inputs, _ = self.request_inputs()
        engine = ModuleType('_bossformpilot_test.geometry')
        engine.prepare_selection = Mock(return_value=SimpleNamespace(points=['point'], target=None))
        fusion = ModuleType('adsk.fusion')
        fusion.Design = SimpleNamespace(cast=lambda product: product)
        with patch.dict(sys.modules, {'_bossformpilot_test.geometry': engine, 'adsk.fusion': fusion}), patch.object(
            sys.modules['adsk'], 'fusion', fusion, create=True
        ):
            parameters, _, linked = self.entry._read_request(inputs)
        self.assertEqual(parameters.height_mm, 8)
        self.assertEqual(parameters.top_diameter_mm, 10)
        self.assertEqual(parameters.bore_diameter_mm, 3.2)
        self.assertAlmostEqual(parameters.base_diameter_mm, 19.237604307, places=7)
        self.assertTrue(linked)

    def test_hidden_depth_does_not_block_through_hole(self):
        inputs, fields = self.request_inputs()
        fields['bore_mode'].selectedItem.index = 1
        fields['depth'].isValidExpression = False
        parameters = self.entry._parameters(inputs)
        parameters.validate()
        self.assertEqual(parameters.cut_depth_mm, 8)

    def test_insert_reads_four_independent_dimensions_in_mm(self):
        inputs, fields = self.request_inputs()
        fields['bore_mode'].selectedItem.index = 3
        fields['insert_diameter'].value = 0.48
        fields['insert_depth'].value = 0.35
        p = self.entry._parameters(inputs)
        p.validate()
        self.assertEqual(p.bore_diameter_mm, 3.2)
        self.assertEqual(p.depth_mm, 6)
        self.assertEqual(p.insert_diameter_mm, 4.8)
        self.assertEqual(p.insert_depth_mm, 3.5)

    def test_hidden_invalid_insert_expressions_do_not_block_other_modes(self):
        inputs, fields = self.request_inputs()
        fields['insert_diameter'].isValidExpression = False
        fields['insert_depth'].isValidExpression = False
        for mode in (0, 1, 2):
            fields['bore_mode'].selectedItem.index = mode
            self.entry._parameters(inputs).validate(has_target=True)
        fields['bore_mode'].selectedItem.index = 3
        with self.assertRaisesRegex(ValueError, 'insert_diameter'):
            self.entry._parameters(inputs)

    def test_insert_fields_follow_mode_and_keep_values_when_switching(self):
        inputs, fields = self.request_inputs()
        fields['base_diameter'] = SimpleNamespace(formattedText='')
        with patch.object(self.entry, '_update_status'):
            for mode in (3, 0, 1, 2, 3):
                fields['bore_mode'].selectedItem.index = mode
                self.entry.command_input_changed(SimpleNamespace(
                    input=SimpleNamespace(id='bore_mode'), inputs=inputs
                ))
                for input_id in ('insert_diameter', 'insert_depth', 'insert_help'):
                    self.assertEqual(fields[input_id].isVisible, mode == 3)
                self.assertEqual(fields['depth'].isVisible, mode in (0, 3))
                self.assertEqual(fields['insert_diameter'].value, 0.5)
                self.assertEqual(fields['insert_depth'].value, 0.4)

    def test_deep_bore_with_target_shows_warning_without_blocking_creation(self):
        engine, fusion = self.validation_engine()
        with patch.dict(sys.modules, {'_bossformpilot_test.geometry': engine, 'adsk.fusion': fusion}), patch.object(
            sys.modules['adsk'], 'fusion', fusion, create=True
        ):
            for mode in (0, 3):
                for shape in (0, 1):
                    with self.subTest(mode=mode, shape=shape):
                        inputs, fields = self.request_inputs()
                        fields['bore_mode'].selectedItem.index = mode
                        fields['shape'].selectedItem.index = shape
                        fields['depth'].value = 1.0
                        fields['target_body'].selectionCount = 1
                        fields['target_body'].selection = lambda _: SimpleNamespace(entity='target')
                        fields['status'] = SimpleNamespace(formattedText='')
                        args = SimpleNamespace(inputs=inputs, areInputsValid=False)
                        self.entry.command_validate_input(args)
                        self.assertTrue(args.areInputsValid)
                        self.assertIn('Warnung:', fields['status'].formattedText)
                        self.assertIn('2,000 mm', fields['status'].formattedText)
                        self.assertIn('durchbohren', fields['status'].formattedText)

    def test_deep_bore_without_target_is_blocked_and_shallow_has_no_warning(self):
        engine, fusion = self.validation_engine()
        with patch.dict(sys.modules, {'_bossformpilot_test.geometry': engine, 'adsk.fusion': fusion}), patch.object(
            sys.modules['adsk'], 'fusion', fusion, create=True
        ):
            for depth in (0.6, 1.0):
                inputs, fields = self.request_inputs()
                fields['bore_mode'].selectedItem.index = 3
                fields['depth'].value = depth
                fields['status'] = SimpleNamespace(formattedText='')
                args = SimpleNamespace(inputs=inputs, areInputsValid=False)
                self.entry.command_validate_input(args)
                self.assertEqual(args.areInputsValid, depth < 0.8)
                self.assertNotIn('Warnung:', fields['status'].formattedText)
                if depth >= 0.8:
                    self.assertIn('Zielkörper', fields['status'].formattedText)

    def test_cut_into_base_is_rejected_without_target_before_geometry(self):
        inputs, fields = self.request_inputs()
        fields['bore_mode'].selectedItem.index = 2
        engine = ModuleType('_bossformpilot_test.geometry')
        engine.prepare_selection = Mock()
        fusion = ModuleType('adsk.fusion')
        with patch.dict(sys.modules, {'_bossformpilot_test.geometry': engine, 'adsk.fusion': fusion}), patch.object(
            sys.modules['adsk'], 'fusion', fusion, create=True
        ):
            with self.assertRaisesRegex(ValueError, 'Zielkörper'):
                self.entry._read_request(inputs)
        engine.prepare_selection.assert_not_called()

    def test_native_selection_limits_do_not_require_a_target_or_override_validation(self):
        command = Mock()
        create_tab, library_tab = Mock(), Mock()
        command.commandInputs.addTabCommandInput.side_effect = [create_tab, library_tab]
        positions, target = Mock(), Mock()
        create_tab.children.addSelectionInput.side_effect = [positions, target]
        self.entry.command_created(SimpleNamespace(command=command))
        positions.setSelectionLimits.assert_called_once_with(0, 0)
        target.setSelectionLimits.assert_called_once_with(0, 0)

    def validation_engine(self):
        engine = ModuleType('_bossformpilot_test.geometry')
        engine.prepare_selection = Mock(side_effect=lambda design, points, target: SimpleNamespace(
            points=points, target=target
        ))
        fusion = ModuleType('adsk.fusion')
        fusion.Design = SimpleNamespace(cast=lambda product: product)
        return engine, fusion

    def test_all_permitted_modes_enable_creation_without_target(self):
        engine, fusion = self.validation_engine()
        with patch.dict(sys.modules, {'_bossformpilot_test.geometry': engine, 'adsk.fusion': fusion}), patch.object(
            sys.modules['adsk'], 'fusion', fusion, create=True
        ):
            for mode in (0, 1, 3):
                for shape in (0, 1):
                    for link in (1, 2):
                        with self.subTest(mode=mode, shape=shape, link=link):
                            inputs, fields = self.request_inputs()
                            fields['bore_mode'].selectedItem.index = mode
                            fields['shape'].selectedItem.index = shape
                            fields['position_link'].selectedItem.index = link
                            fields['status'] = SimpleNamespace(formattedText='')
                            args = SimpleNamespace(inputs=inputs, areInputsValid=False)
                            self.entry.command_validate_input(args)
                            self.assertTrue(args.areInputsValid)
                            self.assertIn('Ohne Zielkörper', fields['status'].formattedText)
                            self.assertIsNone(engine.prepare_selection.call_args.args[2])

    def test_multiple_target_bodies_are_rejected_before_geometry(self):
        inputs, fields = self.request_inputs()
        fields['target_body'].selectionCount = 2
        engine, fusion = self.validation_engine()
        with patch.dict(sys.modules, {'_bossformpilot_test.geometry': engine, 'adsk.fusion': fusion}), patch.object(
            sys.modules['adsk'], 'fusion', fusion, create=True
        ):
            with self.assertRaisesRegex(ValueError, 'höchstens einen Zielkörper'):
                self.entry._read_request(inputs)
        engine.prepare_selection.assert_not_called()

    def test_preselection_limits_target_but_not_positions(self):
        for field, count, expected in [('target_body', 0, True), ('target_body', 1, False),
                                       ('positions', 10, True)]:
            with self.subTest(field=field, count=count):
                args = SimpleNamespace(activeInput=SimpleNamespace(id=field, selectionCount=count), isSelectable=True)
                self.entry.command_pre_select(args)
                self.assertEqual(args.isSelectable, expected)

    def test_removing_target_refreshes_valid_standalone_request(self):
        inputs, fields = self.request_inputs()
        fields['status'] = SimpleNamespace(formattedText='alter Status')
        fields['base_diameter'] = SimpleNamespace(formattedText='')
        engine, fusion = self.validation_engine()
        with patch.dict(sys.modules, {'_bossformpilot_test.geometry': engine, 'adsk.fusion': fusion}), patch.object(
            sys.modules['adsk'], 'fusion', fusion, create=True
        ):
            self.entry.command_input_changed(SimpleNamespace(input=SimpleNamespace(id='target_body'), inputs=inputs))
            args = SimpleNamespace(inputs=inputs, areInputsValid=False)
            self.entry.command_validate_input(args)
        self.assertTrue(args.areInputsValid)
        self.assertIn('Ohne Zielkörper', fields['status'].formattedText)


if __name__ == '__main__':
    unittest.main()
