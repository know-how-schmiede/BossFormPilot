# BossFormPilot – Roadmap

Projektversion: `0.1.0`

Stand: 2026-12-01. Aktueller Meilenstein: **M1 – Gerüst**. René hat Start/Stop (M1-01) und die bisherige Versionsanzeige (M1-04) bestätigt. Die korrigierte Platzierung unter „Volumenkörper → Erstellen“, Dialog und Icons sowie die neue Versionsanzeige in der Titelzeile müssen noch in Fusion abgenommen werden.

Die Funktionsvorgaben stehen in der [Projektarbeitsanleitung](BossFormPilot_CODEX_Arbeitsanleitung.md). Abnahmen werden im [Prüfplan](../tests/MANUELLE_TESTS.md) und Änderungen in der [Timeline](timeline.md) festgehalten. Ein Meilenstein ist erst abgeschlossen, wenn seine Kriterien nachweislich erfüllt sind.

## Versionsfreigabe

- Für M1 hat René Version `0.1.0` bestätigt.
- Zu Beginn jedes weiteren Meilensteins schlägt Codex eine neue Version mit Begründung vor und übernimmt sie nach Renés Bestätigung.
- Bei Änderungen innerhalb eines Meilensteins gibt René die Version an. Ohne neue Angabe bleibt die bestätigte Version bestehen; vor einer Versionsänderung wird nachgefragt.
- Zentrale Quelle ist `fusion_addin/BossFormPilot/version.py`. README, Dokumentation, Plugin und Manifest verwenden diesen Stand; der Installer folgt in M5. Die Plugin-Versionsanzeige muss noch in Fusion geprüft werden.

## M1 – Gerüst

Status: **Gerüst implementiert; wartet auf manuelle Fusion-Abnahme.**

- [x] Pflichtordner und Zielordner für das Template anlegen.
- [x] Version `0.1.0`, README, Roadmap, Timeline und Prüfplan vorbereiten.
- [x] René kopiert sein Fusion-Template nach `fusion_addin/BossFormPilot/`.
- [x] Vorhandene Einstiegsdatei, Manifest, Hilfsmodule und Ressourcen prüfen.
- [x] Version aus `version.py` in das Plugin einbinden und Manifestangaben abgleichen.
- [x] Registrierung des Befehls im Arbeitsbereich Volumenkörper implementieren.
- [x] Deutsche Dialogreiter „Aufsatz erstellen“ und „Vorlagen verwalten“ sowie Auswahlfelder für Positionen und Zielkörper vorbereiten.
- [x] Python-Syntax, Versionsabgleich und automatisierte Tests für den UI-Lebenszyklus prüfen.
- [x] Wiederholtes Starten und Stoppen in Fusion prüfen (M1-01, Rückmeldung von René).
- [x] Die Standard-Icons des Templates durch eigene SVG-Symbole für Toolbar und Add-in-Übersicht ersetzen; türkisfarbenes Aufsatzsymbol von René bestätigt.
- [x] Bisherige Versionsanzeige in Fusion prüfen (M1-04, Rückmeldung von René).
- [x] Menüwahl „Volumenkörper → Erstellen“ ausdrücklich erfragen, dokumentieren und Registrierung korrigieren.
- [x] Versionsanzeige in die Dialog-Titelzeile verschieben und das Versionsfeld im Dialoginhalt entfernen.
- [ ] Korrigierten Menüort, Öffnen und Schließen des Dialogs, Titelzeile und gewähltes Icon in Fusion prüfen.

Abnahme: Genau ein Toolbar-Eintrag unter „Volumenkörper → Erstellen“ entsteht beim Starten und wird beim Stoppen entfernt. Ein erneuter Start erzeugt keine Duplikate. Der Dialog öffnet und schließt ohne Fehler oder bleibende Änderungen am Modell. Die Version aus `version.py` erscheint in der Titelzeile; ein Versionsfeld im Dialoginhalt entfällt. Das bestätigte türkisfarbene Aufsatzsymbol wird angezeigt. Die Fälle M1-01 bis M1-06 im Prüfplan sind bestanden.

## M2 – Grundgeometrie

Status: **Geplant; Version wird zu Beginn vorgeschlagen.** Voraussetzung: M1 abgenommen.

- [ ] Einzelne Punkte und Linien aus derselben planaren Skizze auswerten; gemeinsame Endpunkte deduplizieren.
- [ ] Zylindrische und konische Aufsätze sowie Richtungswechsel umsetzen.
- [ ] Sackloch, beide Durchgangsmodi und Einschmelzsitz implementieren.
- [ ] Eigenständige Körper und Verbindung mit einem optionalen Zielkörper ermöglichen.
- [ ] Einheitenumrechnung und Maßberechnung zentral halten und ohne Fusion testen.
- [ ] Ungültige Eingaben erklären, Teilgeometrie bei Fehlern vermeiden und Rückgängig prüfen.

Abnahme: Punkt, Linie und Rechteck ergeben 1, 2 und 4 Aufsätze. Die Referenzmaße, Bohrungsmodi und Richtungswechsel entsprechen der Projektbeschreibung. Benachbarte Körper bleiben erhalten. Ungültige Eingaben erzeugen keine Geometrie; eine erfolgreiche Erstellung lässt sich als ein Befehl rückgängig machen. Die Fälle M2-01 bis M2-06 sind bestanden.

## M3 – Vorschau und Fußübergänge

Status: **Geplant; Version wird zu Beginn vorgeschlagen.** Voraussetzung: M2 abgenommen.

- [ ] Live-Vorschau als Custom Graphics aus der gemeinsamen Maßberechnung erzeugen.
- [ ] Vorschau bei Auswahl, Maßänderung und Richtungswechsel aktualisieren.
- [ ] Veraltete oder temporäre Grafiken bei ungültigen Werten, OK, Abbruch und Befehlsende entfernen.
- [ ] Fußfase und Verrundung am verbundenen Zielkörper umsetzen und betroffene Kanten anhand der Geometrie ermitteln.
- [ ] Platzbedarf und nicht ausführbare Übergänge verständlich darstellen.

Abnahme: Die Vorschau folgt den Eingaben und entspricht der späteren Geometrie. Abbruch hinterlässt keine Grafik oder Features. Fase und Verrundung liegen am Fuß; Fehler hinterlassen keine Teiländerungen. Die Fälle M3-01 bis M3-03 sind bestanden.

## M4 – Vorlagenbibliothek

Status: **Geplant; Version wird zu Beginn vorgeschlagen.** Voraussetzung: M3 abgenommen.

- [ ] Vorlagen über ein natives Fusion-Namensfenster speichern und im Dialog laden.
- [ ] Leere Namen, Namenskonflikte und Abbruch behandeln.
- [ ] Umbenennen, Duplizieren, Löschen und ausdrückliches Aktualisieren ermöglichen.
- [ ] Nutzerbezogene JSON-Datei mit Schema-Version und eindeutigen Einheiten atomar speichern.
- [ ] Fehlerhafte Bibliotheksdateien verständlich melden.
- [ ] Nach dem Laden einer Vorlage die Vorschau aktualisieren.

Abnahme: Vorlagen stehen nach Fusion-Neustart und in anderen Modellen bereit. Einmalige Dialogänderungen verändern gespeicherte Vorlagen erst durch ausdrückliches Aktualisieren. Abbruch speichert nichts; Dateifehler werden verständlich behandelt. Die Fälle M4-01 bis M4-04 sind bestanden.

## M5 – Dokumentation und Paketierung

Status: **Geplant; Version wird zu Beginn vorgeschlagen.** Voraussetzung: M4 abgenommen.

- [ ] README um Installation, Bedienung und bekannte Grenzen ergänzen.
- [ ] Freigegebene Bilder einbinden, sobald vorhanden.
- [ ] Version in Dokumentation, Plugin, Manifest und Paketdaten abgleichen.
- [ ] ZIP-Paket des Add-in-Ordners und Windows-Installer mit Inno Setup vorbereiten.
- [ ] Installation, Update und Deinstallation prüfen und dokumentieren.
- [ ] Gesamten Funktionsumfang anhand des Prüfplans erneut abnehmen und verbleibende Grenzen festhalten.

Abnahme: ZIP und Installer enthalten den freigegebenen Versionsstand. Installation, Update und Deinstallation funktionieren auf dem dokumentierten Windows-/Fusion-Teststand. Alle erforderlichen Prüffälle sind bestanden oder verbleibende Einschränkungen ausdrücklich von René akzeptiert. Die Fälle M5-01 bis M5-03 sind bestanden.

## Offene Entscheidungen und Prüfungen

| Thema | Zu klären bis | Nächster Schritt |
|---|---|---|
| Fusion-Version für die manuelle Abnahme | M1 | Python 3.14.7 und lokale API-Definitionen wurden gefunden und geprüft. Die tatsächlich laufende Fusion-Version wird beim Add-in-Start protokolliert und muss ins Testprotokoll übernommen werden. |
| Bindung der Aufsatzmittelpunkte an die Quellskizze | M2 | Verhalten bei verschobenen und gelöschten Referenzpunkten prüfen und mit René festlegen. |
| Machbarkeit von Übergängen an konischen Aufsätzen und engen Abständen | M3 | Repräsentative Modelle in Fusion testen. |
| Bibliothekspfad und Verhalten bei unlesbaren Vorlagen | M4 | Nutzerbezogenen Speicherort sowie Wiederherstellung festlegen. |
| Installationspfade und Verhalten beim Update | M5 | Auf dem vorgesehenen Windows-/Fusion-System prüfen. |
