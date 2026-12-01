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
        core.Application = SimpleNamespace(get=lambda: SimpleNamespace(
            userInterface=self.ui, version='test-runtime'
        ))
        adsk = ModuleType('adsk')
        adsk.core = core
        utilities = ModuleType(f'{package_name}.lib.fusionAddInUtils')
        utilities.log = Mock()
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

    def test_dialog_uses_versioned_title_without_version_field_or_execution(self):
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
        self.assertFalse(command.isOKButtonVisible)
        self.assertFalse(command.isExecutedWhenPreEmpted)
        self.assertEqual(command.cancelButtonText, 'Schließen')
        # Nur der Destroy-Handler ist registriert, kein Execute-/Preview-Handler.
        self.assertEqual(len(self.entry.local_handlers), 1)
        self.assertIs(self.entry.local_handlers[0][1], self.entry.command_destroy)
        self.entry.command_destroy(None)
        self.assertFalse(self.entry.local_handlers)


if __name__ == '__main__':
    unittest.main()
