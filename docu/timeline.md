# BossFormPilot – Timeline

Die Einträge dokumentieren Änderungen je geplantem Commit. Historische Versionsangaben bleiben erhalten. Ein geplanter Commit wurde noch nicht erstellt; Commit und Push erfolgen auf Renés Auftrag.

## 2026-12-01 – Projektstruktur und Dialoggerüst für Version 0.1.0

- **Version:** `0.1.0`, von René mit dem Auftrag zur Umsetzung des vorgeschlagenen Vorgehens bestätigt.
- **Meilenstein:** M1 – Gerüst; im Repository implementiert, manuelle Fusion-Abnahme noch offen.
- **Commit-Titel:** `Projektstruktur und Fusion-Dialoggerüst für Version 0.1.0 vorbereiten`
- **Commit-Status:** Geplant; noch kein Commit erstellt und kein Push ausgeführt.

### Änderungen

- Allgemeine und projektspezifische Codex-Arbeitsanleitung um Pflichtordner, zentrale Version, Versionsfreigabe, Timeline und Commit-Titel ergänzt; Pfade in der Einsteigeranleitung abgeglichen.
- Ordner `docu`, `images`, `fusion_addin`, `installer`, `tests` und `tools` angelegt; leere Ordner mit `.gitkeep` vorbereitet.
- `fusion_addin/BossFormPilot/` für das vom Nutzer bereitgestellte Fusion-Template angelegt und `version.py` mit `__version__ = "0.1.0"` erstellt.
- README mit aktuellem Entwicklungsstand, Template-Zielpfad und Projektverweisen erstellt.
- Roadmap mit fünf Meilensteinen, Abnahmekriterien und offenen Entscheidungen erstellt.
- Manuellen Fusion-Prüfplan mit nachvollziehbaren Prüffällen vorbereitet; alle Fusion-Tests stehen aus.
- Node.js-Werkzeug zum Versionsabgleich von README, Roadmap und Prüfplan ohne externe Pakete angelegt. PowerShell-Skripte sind lokal durch die Ausführungsrichtlinie gesperrt; die Systemrichtlinie wurde nicht verändert.
- Das während der Vorbereitung von René eingefügte Fusion-Template geprüft und als Grundlage erhalten. Die Palette-Beispiele bleiben im Quellcode, werden aber nicht registriert.
- Den Befehl „BossFormPilot“ mit erneut ausführbarer Registrierung und Entfernung des eigenen Toolbar-Eintrags vorbereitet.
- Deutsche Dialogreiter, Positionsauswahl, optionalen Zielkörper und Versionsanzeige aus `version.py` implementiert. Der Dialog ist über „Schließen“ beendbar und erzeugt noch keine Geometrie.
- Manifest auf die bestätigte Projektversion abgeglichen und in die Versionsprüfung aufgenommen.
- Vier automatisierte Tests für den UI-Lebenszyklus ergänzt. Python-Laufzeitdateien über `.gitignore` ausgeschlossen.
- Allgemeine Arbeitsanleitung dem BossFormPilot-Projekt zugeordnet; die Foundry-Entwicklung als Referenz gekennzeichnet und den fehlenden Projektverweis korrigiert.

### Ausgeführte Checks

- Python-Syntaxprüfung: 14 Python-Dateien aus Template, Projekt und Tests erfolgreich mit `ast.parse` geprüft.
- Vier automatisierte Tests mit Python 3.14.7 aus der vorhandenen Fusion-Installation: alle bestanden. Geprüft sind wiederholter Start/Stop ohne doppelte UI oder Handler, Aufräumen bei fehlgeschlagener Registrierung, fehlender Arbeitsbereich sowie Versionsanzeige und Schließen ohne Execute-Handler.
- `node --check tools/check_version.cjs`: bestanden.
- `node tools/check_version.cjs`: README, Roadmap, Prüfplan und Manifest stimmen mit `version.py` (`0.1.0`) überein.
- Pflichtordner und lokale Dokumentverweise erfolgreich geprüft.
- Für die UI-Entscheidungen die lokalen Python-API-Definitionen und die Autodesk-Referenzen zu [Befehlen](https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/Commands_UM.htm), [Dialogeingaben](https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/CommandInputs_UM.htm) und [Auswahlfiltern](https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/SelectionFilters_UM.htm) herangezogen. Ein erfolgreicher Mock-Test bestätigt nicht das Verhalten in Fusion.

### Offene Arbeiten und nächster Fusion-Test

- René kopiert den vollständigen aktuellen Ordner `fusion_addin/BossFormPilot/` zur Prüfung in seine Fusion-Installation.
- Zuerst M1-01 bis M1-04 aus `tests/MANUELLE_TESTS.md` in Fusion ausführen und Testumgebung sowie Ergebnisse dokumentieren.
- Fusion-Funktionstests sind noch nicht ausgeführt. M1 bleibt bis zur manuellen Abnahme offen; die tatsächlich laufende Fusion-Version und das Betriebssystem sind im Testprotokoll zu ergänzen.

## 2026-12-01 – M1-01 bestätigt und eigene Icons eingebunden

- **Version:** `0.1.0` unverändert; keine neue Versionsnummer vom Nutzer angegeben.
- **Meilenstein:** M1 – Gerüst; Start/Stop bestätigt, weitere Abnahme offen.
- **Commit-Titel:** `BossFormPilot-Symbole statt Fusion-Standardicons verwenden`
- **Commit-Status:** Geplant; noch kein Commit erstellt und kein Push ausgeführt.

### Rückmeldung und Änderungen

- René meldet: „M1-01 funktioniert“, sieht aber noch das Fusion-Standardsymbol. M1-01 im Prüfplan als bestanden erfasst. Fusion- und Windows-Version wurden noch nicht mitgeteilt.
- Ursache im Repository: Die korrekt referenzierten Icon-Dateien stammen aus dem Template und zeigen dessen Standardsymbol; ein eigenes Projekt-Icon war noch nicht vorhanden.
- Eine einfache Vektorvorlage für einen türkisfarbenen Aufsatz mit Bohrung unter `images/BossFormPilot.svg` angelegt. Sie dient als technisches Projektsymbol, bis gegebenenfalls ein freigegebenes Markensignet vorliegt.
- Mit `tools/build_icons.cjs` daraus Toolbar-Dateien `16x16.svg` und `32x32.svg` sowie `BossFormPilot.svg` für die Add-in-Übersicht erzeugt. Eigener Ressourcen-Unterordner verhindert eine Vermischung mit den alten Template-PNGs.
- Icon-Pfad des Toolbar-Befehls und `iconFilename` im Manifest auf die eigenen Dateien umgestellt. Die ursprünglichen Template-Bilder bleiben als Referenz erhalten.
- Die Größen und das SVG-Format entsprechen der [Autodesk-Referenz für Befehlssymbole](https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/UserInterface_UM.htm). Die tatsächliche Darstellung ist in Fusion nachzuprüfen.
- README, Roadmap und Prüfplan aktualisiert; M1-05 als Icon-Nachtest ergänzt.

### Ausgeführte Checks

- `node --check tools/build_icons.cjs` und Erzeugung der drei SVG-Dateien erfolgreich.
- XML, Größen und ViewBox beider Toolbar-SVGs sowie Existenz und XML des im Manifest referenzierten Add-in-Symbols geprüft.
- Python-Syntax des angepassten Befehls und alle vier automatisierten UI-Lebenszyklus-Tests bestanden.
- Versionsabgleich von README, Roadmap, Prüfplan und Manifest mit `version.py` bestanden; alle lokalen Dokumentverweise vorhanden.

### Offene Arbeiten und nächster Fusion-Test

- Add-in stoppen, den vollständigen aktualisierten Ordner `fusion_addin/BossFormPilot/` in die Fusion-Installation kopieren und erneut starten.
- Toolbar-Symbol und Symbol in der Add-in-Übersicht unter M1-05 prüfen; die tatsächliche Darstellung wurde noch nicht bestätigt.
- M1-02 bis M1-04 (Dialog, Schließen/erneutes Öffnen, Versionsanzeige) sowie die Testumgebung ergänzen. M1 bleibt offen.

## 2026-12-01 – Menüwahl und Versionsanzeige präzisiert

- **Version:** `0.1.0` unverändert; keine neue Versionsnummer vom Nutzer angegeben.
- **Meilenstein:** M1 – Gerüst; teilweise in Fusion bestätigt, Nachtests offen.
- **Commit-Titel:** `BossFormPilot unter Erstellen platzieren und Version im Dialogtitel anzeigen`
- **Commit-Status:** Geplant; noch kein Commit erstellt und kein Push ausgeführt.

### Rückmeldungen und Entscheidungen

- René bestätigt M1-04 für die bisherige Versionsanzeige. Diese Abnahme bleibt dokumentiert. Gewünschte Änderung: Version in die Titelzeile verschieben und das Versionsfeld im Dialoginhalt entfernen. Dafür ist M1-06 als Nachtest ergänzt.
- René meldet M1-02 als nicht funktionierend: Der Befehl erscheint bisher nur unter „Dienstprogramme/Zusatzmodule“.
- Auf ausdrückliche Nachfrage wählt René **Volumenkörper → Erstellen** als Menüort und bestätigt das **aktuelle türkisfarbene Aufsatzsymbol** als Icon.

### Änderungen

- Registrierung auf `SolidCreatePanel` im Design-Arbeitsbereich umgestellt. Die Zuordnung zu „Volumenkörper → Erstellen“ anhand der [Autodesk-UI-Referenz](https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/UserInterface_UM.htm) geprüft. Der Befehl wird im Panel hervorgehoben.
- Beim Start und Stop werden eigene Einträge sowohl am neuen als auch am bisherigen Menüort entfernt, um veraltete oder doppelte Einträge beim Wechsel zu vermeiden.
- Aus `version.py` abgeleiteten Befehlsnamen „BossFormPilot – Version 0.1.0“ für die Dialog-Titelzeile registriert; das Eingabefeld `version_info` entfernt. Die tatsächliche Anzeige ist in Fusion zu bestätigen.
- Beide Arbeitsanleitungen um verbindliche Abfragen für Menüort und konkretes Icon vor der Umsetzung sowie deren Bestätigung bei der Installationsprüfung ergänzt. Die Versionsanzeige in der Titelzeile gilt ebenfalls für zukünftige Projekte.
- Diese allgemeinen Vorgaben zusätzlich in `C:/Users/Rene/.codex/AGENTS.md` hinterlegt, wie vom Nutzer für zukünftige Projekte gewünscht. Die BossFormPilot-spezifische Menü- und Icon-Auswahl wird nicht als pauschaler Standard auf andere Projekte übertragen.
- README, Roadmap und Prüfplan aktualisiert; historische Abnahmen von neuen Nachtests getrennt dokumentiert.

### Ausgeführte Checks

- Fünf automatisierte Tests mit Python 3.14.7 bestanden, einschließlich Wechsel eines alten eigenen Eintrags nach „Erstellen“, Registrierung des versionierten Namens und Entfernen des Versionsfelds.
- Python-Syntaxprüfung aller 14 Projekt- und Testdateien bestanden.
- Versionsabgleich von README, Roadmap, Prüfplan und Manifest mit `version.py` bestanden.

### Nächste manuelle Prüfung

- Add-in stoppen, vollständigen aktualisierten Ordner nach Fusion kopieren und erneut starten.
- M1-02: Aufruf unter **Volumenkörper → Erstellen** sowie beide Reiter und Auswahlfelder prüfen.
- M1-03: Schließen und erneutes Öffnen prüfen.
- M1-05: Anzeige des bestätigten türkisfarbenen Symbols in Toolbar und Add-in-Übersicht bestätigen.
- M1-06: Titel **BossFormPilot – Version 0.1.0** ohne zusätzliches Versionsfeld prüfen.
- Tatsächliche Fusion- und Windows-Version für das Testprotokoll ergänzen. M1 bleibt bis zur Abnahme der offenen Prüffälle offen.
