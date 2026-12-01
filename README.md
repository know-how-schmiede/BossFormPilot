# BossFormPilot

Projektversion: `0.1.0`

BossFormPilot ist ein geplantes Python-Add-in für Autodesk Fusion der Know-How-Schmiede. Es soll zylindrische und konische Schraubdome sowie Abstandshalter an ausgewählten Skizzenpositionen erstellen. Vorgesehen sind mehrere Bohrungsarten, eine Live-Vorschau, Fußübergänge und eine Vorlagenbibliothek.

## Aktueller Stand

Das von René bereitgestellte Fusion-Template ist eingebunden. Für Meilenstein 1 „Gerüst“ sind der Befehl „BossFormPilot“, die deutschen Reiter „Aufsatz erstellen“ und „Vorlagen verwalten“, die Positions- und Zielkörperauswahl sowie die Versionsanzeige implementiert. Version `0.1.0` wurde von René für diesen Meilenstein bestätigt.

Das Dialoggerüst erzeugt noch keine Geometrie und lässt sich über „Schließen“ beenden. Die Palette-Beispielbefehle aus dem Template bleiben als Referenz im Quellcode, werden aber nicht registriert. René hat Start/Stop (M1-01) und die bisherige Versionsanzeige (M1-04) in Fusion bestätigt. Seine Menüwahl **Volumenkörper → Erstellen** ist jetzt implementiert; das türkisfarbene Aufsatzsymbol ist als Icon bestätigt. Die Version erscheint im Code ausschließlich im Dialogtitel „BossFormPilot – Version 0.1.0“, das bisherige Versionsfeld entfällt. Menüplatzierung, Dialog, neue Titelzeile und Icon-Darstellung sind noch in Fusion zu prüfen; M1 bleibt offen.

## Fusion-Template und erster Funktionstest

1. Erstelle in Autodesk Fusion ein leeres Python-Add-in mit dem Namen `BossFormPilot`.
2. Kopiere den Inhalt dieses Add-in-Ordners nach [`fusion_addin/BossFormPilot/`](fusion_addin/BossFormPilot/). Kopiere die mitgelieferten Hilfsmodule und Ressourcen mit.
3. Die Dateien `BossFormPilot.py` und `BossFormPilot.manifest` müssen direkt unter `fusion_addin/BossFormPilot/` liegen. Vermeide einen zusätzlichen verschachtelten Ordner `BossFormPilot/BossFormPilot/`. Die bereits angelegte `version.py` bleibt erhalten.
4. Das aktuelle Template wurde bereits geprüft und die Projektversion eingebunden. Stoppe das Add-in, kopiere den vollständigen aktuellen Add-in-Ordner in deine Fusion-Installation und starte es erneut. Prüfe M1-02, M1-03, M1-05 und M1-06 aus dem [Prüfplan](tests/MANUELLE_TESTS.md): Aufruf unter „Volumenkörper → Erstellen“, beide Reiter, Schließen/erneutes Öffnen, Version in der Titelzeile und das bestätigte Icon.

Eine Installationsanleitung für den fertigen Stand und ein Installationspaket folgen in Meilenstein 5. Für die Entwicklung kopiert René den vollständigen Add-in-Ordner zur Prüfung manuell in seine Fusion-Installation.

## Repository-Struktur

| Pfad | Zweck |
|---|---|
| `docu/` | Arbeitsanleitungen, Roadmap und Timeline |
| `images/` | Logos, Banner und Screenshots |
| `fusion_addin/BossFormPilot/` | Fusion-Template und später ausführbares Add-in |
| `fusion_addin/BossFormPilot/version.py` | Zentrale Projektversion |
| `installer/` | Installer-Definitionen und Paketierung |
| `tests/` | Tests und manuelle Prüffälle |
| `tools/` | Hilfsskripte für die Entwicklung |

## Version und Prüfungen

Die zentrale Versionsnummer steht in [`version.py`](fusion_addin/BossFormPilot/version.py). Bei einem neuen Roadmap-Meilenstein schlägt Codex eine Version vor; René bestätigt sie vor der Übernahme. Innerhalb eines Meilensteins gibt René die Version an. Dokumentation, Plugin und Paketierung verwenden diesen Stand.

Die Versionsangaben in README, Roadmap und Prüfplan lassen sich mit dem vorhandenen Node.js vom Repo-Stamm aus prüfen:

```powershell
node .\tools\check_version.cjs
```

Diese Prüfung benötigt Node.js und verwendet ausschließlich dessen Standardbibliothek. Sie prüft die zentrale Versionsdefinition, die genannten Dokumente und das Manifest. Das Plugin importiert die Version über `config.py`; die tatsächliche Anzeige wird in Fusion geprüft.

Die automatisierten Tests können mit einer verfügbaren Python-3-Laufzeit ausgeführt werden:

```powershell
python -B -m unittest discover -s tests -p 'test_*.py' -v
```

Wenn `python` lokal nur ein Windows-App-Alias ist, verwende stattdessen den vollständigen Pfad einer Python-Laufzeit. Für die bisherigen Prüfungen wurde Python `3.14.7` aus der vorhandenen Fusion-Installation verwendet. Die Tests simulieren die Fusion-Oberfläche; die manuellen Fusion-Funktionstests bleiben separat erforderlich.

## Projektdokumentation

Das eigene Aufsatzsymbol liegt als Vektorvorlage in [`images/BossFormPilot.svg`](images/BossFormPilot.svg). `node tools/build_icons.cjs` erzeugt daraus die SVG-Dateien in den Größen 16 und 32 für den Toolbar-Befehl sowie das Symbol für die Add-in-Übersicht. Die ursprünglichen Template-Symbole bleiben als Referenz erhalten, werden vom BossFormPilot-Befehl aber nicht verwendet.

- [BossFormPilot-Arbeitsanleitung](docu/BossFormPilot_CODEX_Arbeitsanleitung.md): Funktionen und projektspezifische Regeln.
- [Allgemeine Codex-Arbeitsanleitung](docu/CODEX_Arbeitsanleitung.md): Arbeitsablauf und gemeinsame Regeln.
- [Roadmap](docu/ROADMAP.md): Meilensteine, Abnahmekriterien und offene Entscheidungen.
- [Timeline](docu/timeline.md): Änderungen, Prüfstand und geplante Commit-Titel.
- [Manuelle Fusion-Tests](tests/MANUELLE_TESTS.md): Prüffälle und Abnahmestatus.
- [Einsteigeranleitung](docu/Fusion-Add-in-Entwicklung-fuer-Einsteiger.md): Einstieg in die Entwicklung.

## Lizenz

Eigener Projektcode steht unter der [MIT-Lizenz](LICENSE). Die mit dem Fusion-Template gelieferten Autodesk-Hilfsmodule enthalten eigene [Lizenz- und Haftungshinweise](fusion_addin/BossFormPilot/lib/fusionAddInUtils/general_utils.py), die erhalten bleiben.
