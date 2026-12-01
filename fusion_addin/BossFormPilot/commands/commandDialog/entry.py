"""Dialoggerüst für BossFormPilot; Geometrie folgt in Meilenstein 2."""

import os

import adsk.core

from ... import config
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
    command.isOKButtonVisible = False
    command.cancelButtonText = 'Schließen'
    command.isExecutedWhenPreEmpted = False
    # M1 zeigt nur den Dialog; Positionen werden noch nicht ins Modell übernommen.
    command.isPositionDependent = False
    inputs = command.commandInputs

    create_tab = inputs.addTabCommandInput('create_tab', 'Aufsatz erstellen')
    create_inputs = create_tab.children
    create_inputs.addTextBoxCommandInput(
        'development_status', '',
        'Positionen und Zielkörper können ausgewählt werden. '
        'Die Erstellung von Aufsätzen folgt im nächsten Entwicklungsschritt.',
        3, True
    )
    positions = create_inputs.addSelectionInput(
        'positions', 'Positionen', 'Skizzenpunkte oder Skizzenlinien auswählen'
    )
    positions.addSelectionFilter('SketchPoints')
    positions.addSelectionFilter('SketchLines')
    positions.setSelectionLimits(0, 0)
    target = create_inputs.addSelectionInput(
        'target_body', 'Zielkörper (optional)', 'Optional einen Volumenkörper auswählen'
    )
    target.addSelectionFilter('SolidBodies')
    target.setSelectionLimits(0, 1)

    library_tab = inputs.addTabCommandInput('library_tab', 'Vorlagen verwalten')
    library_tab.children.addTextBoxCommandInput(
        'library_status', '',
        'Die Vorlagenbibliothek steht in einem späteren Entwicklungsschritt zur Verfügung.',
        2, True
    )
    futil.add_handler(command.destroy, command_destroy, local_handlers=local_handlers)


def command_destroy(args: adsk.core.CommandEventArgs):
    local_handlers.clear()
