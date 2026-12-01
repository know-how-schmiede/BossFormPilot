# BossFormPilot – Roadmap

Projektversion: `0.2.2`

Stand: 2026-12-01. Aktueller Meilenstein: **M2 – Grundgeometrie**, Projektversion auf Nutzervorgabe `0.2.2`. Bisherige Grundgeometrie und korrigierter Grundkörper-Durchgang sind unter `0.2.0`, der erweiterte Einschmelzsitz unter `0.2.1` vom Nutzer bestätigt. Mit `0.2.2` dürfen Sackloch und kleinere Schraubenbohrung des Einschmelzsitzes bei gewähltem Ziel tiefer als der Aufsatz reichen; eine nicht blockierende Warnung zeigt die Eindringtiefe und mögliche Durchbohrung. 64 Python-Tests bestehen. Version `0.2.2` ist nach erneuter ausdrücklicher Freigabe installiert; alle 31 Dateien sind per SHA-256 geprüft. Der Nutzer bestätigt den benannten Referenztest der Tiefenfreigabe, Warnung, Sperre ohne Ziel, Icon, Menüort und Titelversion 0.2.2. Ergänzende M2-Fälle bleiben offen. Die Timeline zeigt neueste Einträge zuerst.

Die Funktionsvorgaben stehen in der [Projektarbeitsanleitung](BossFormPilot_CODEX_Arbeitsanleitung.md). Abnahmen werden im [Prüfplan](../tests/MANUELLE_TESTS.md) und Änderungen in der [Timeline](timeline.md) festgehalten. Ein Meilenstein ist erst abgeschlossen, wenn seine Kriterien nachweislich erfüllt sind.

## Versionsfreigabe

- Für den Beginn von M1 hat der Nutzer Version `0.1.0` bestätigt. Für die Ergänzung des Kopierskripts innerhalb von M1 hat er anschließend Version `0.1.1` vorgegeben.
- Für M2 hat der Nutzer den Vorschlag `0.2.0` ausdrücklich bestätigt.
- Innerhalb von M2 hat der Nutzer anschließend ausdrücklich Version `0.2.1` vorgegeben. Diese ersetzt die aktuelle Projektversion; bisherige Fusion-Abnahmen und Screenshots bleiben dem tatsächlich getesteten Stand `0.2.0` zugeordnet.
- Für die Tiefenfreigabe in den Zielkörper hat der Nutzer anschließend ausdrücklich `0.2.2` vorgegeben. Bisherige Abnahmen behalten ihren tatsächlichen Stand `0.2.0` beziehungsweise `0.2.1`; aktuelle Projektversion ist `0.2.2`.
- Zu Beginn jedes weiteren Meilensteins schlägt Codex eine neue Version mit Begründung vor und übernimmt sie nach ausdrücklicher Bestätigung.
- Bei Änderungen innerhalb eines Meilensteins gibt der Nutzer die Version an. Ohne neue Angabe bleibt die bestätigte Version bestehen; vor einer Versionsänderung wird nachgefragt.
- Zentrale Quelle ist `fusion_addin/BossFormPilot/version.py`. README, Dokumentation, Plugin und Manifest verwenden diesen Stand; der Installer folgt in M5. Die Plugin-Versionsanzeige muss noch in Fusion geprüft werden.

## M1 – Gerüst

Status: **Vom Nutzer als Basis für den Übergang nach M2 freigegeben.** Detaillierte Auswahl-/Reiterfunktion wird mit M2 geprüft; dafür wird keine separate, nicht erfolgte M1-Abnahme behauptet.

- [x] Pflichtordner und Zielordner für das Template anlegen.
- [x] Version `0.1.0`, README, Roadmap, Timeline und Prüfplan vorbereiten.
- [x] Der Nutzer kopiert sein Fusion-Template nach `fusion_addin/BossFormPilot/`.
- [x] Vorhandene Einstiegsdatei, Manifest, Hilfsmodule und Ressourcen prüfen.
- [x] Version aus `version.py` in das Plugin einbinden und Manifestangaben abgleichen.
- [x] Registrierung des Befehls im Arbeitsbereich Volumenkörper implementieren.
- [x] Deutsche Dialogreiter „Aufsatz erstellen“ und „Vorlagen verwalten“ sowie Auswahlfelder für Positionen und Zielkörper vorbereiten.
- [x] Python-Syntax, Versionsabgleich und automatisierte Tests für den UI-Lebenszyklus prüfen.
- [x] Wiederholtes Starten und Stoppen in Fusion prüfen (M1-01, Rückmeldung vom Nutzer).
- [x] Die Standard-Icons des Templates durch eigene SVG-Symbole für Toolbar und Add-in-Übersicht ersetzen; türkisfarbenes Aufsatzsymbol vom Nutzer bestätigt.
- [x] Bisherige Versionsanzeige in Fusion prüfen (M1-04, Rückmeldung vom Nutzer).
- [x] Menüwahl „Volumenkörper → Erstellen“ ausdrücklich erfragen, dokumentieren und Registrierung korrigieren.
- [x] Versionsanzeige in die Dialog-Titelzeile verschieben und das Versionsfeld im Dialoginhalt entfernen.
- [x] Rückmeldung zur Erreichbarkeit unter Volumenkörper dokumentieren; die vollständige Dialogabnahme von M1-02 bleibt offen.
- [x] Bestätigten Fusion-Zielordner lokal speichern und Kopierskript mit Vorschau sowie ausdrücklicher Bestätigung erstellen und mit temporären Testordnern prüfen.
- [x] Version `0.1.1` nach Nutzervorgabe in zentraler Datei, Manifest und aktueller Dokumentation übernehmen.
- [x] Echte Kopie von Version `0.1.1` nach ausdrücklicher Nutzerfreigabe ausführen und Ergebnis anhand aller 29 Dateien prüfen und dokumentieren.
- [x] Öffnen, Schließen/Abbrechen und erneutes Öffnen des Dialogs in Fusion prüfen (M1-03, Rückmeldung vom Nutzer).
- [x] Icon, Menüplatzierung, Titelzeile und Betrieb nach vollständigem Fusion-Neustart vom Nutzer bestätigt.
- [x] Übergang nach M2 auf ausdrücklichen Auftrag dokumentieren; detaillierte Auswahl-/Reiterfunktion in M2 weiterprüfen.

Abnahme: Genau ein Toolbar-Eintrag unter „Volumenkörper → Erstellen“ entsteht beim Starten und wird beim Stoppen entfernt. Ein erneuter Start erzeugt keine Duplikate. Der Dialog öffnet und schließt ohne Fehler oder bleibende Änderungen am Modell. Die Version aus `version.py` erscheint in der Titelzeile; ein Versionsfeld im Dialoginhalt entfällt. Das bestätigte türkisfarbene Aufsatzsymbol wird angezeigt. Die Fälle M1-01 bis M1-06 im Prüfplan sind bestanden.

## M2 – Grundgeometrie

Status: **Einschmelzsitz in 0.2.1 bestätigt. Referenztest der Tiefenfreigabe und Warnung sowie Titelversion 0.2.2 vom Nutzer bestätigt; ergänzende M2-Abnahmen offen. M2 weiterhin in Abnahme.**

- [x] Einzelne Punkte und Linien aus derselben planaren Skizze auswerten; gemeinsame Endpunkte deduplizieren.
- [x] Erfolgreiche Erstellung aus komplexen zusammenhängenden Linienzügen unter `0.2.2` vom Nutzer bestätigt.
- [x] Zylindrische und konische Aufsätze sowie Richtungswechsel implementieren.
- [x] Sackloch, beide Durchgangsmodi und Einschmelzsitz implementieren.
- [x] Eigenständige Körper und Verbindung mit einem optionalen Zielkörper implementieren.
- [x] Einheitenumrechnung und Maßberechnung zentral halten und ohne Fusion testen.
- [x] Auswahl und Maße validieren, Fehler mit Positionsangabe melden und bei Fehlern den Abbruch der Fusion-Befehlstransaktion anfordern.
- [x] 64 Python-Tests einschließlich Regressionstests für Referenzebenen, Auswahlvalidierung, Linienendpunkte, Stufenbohrungen und tiefe Bohrungen mit Zielkörper ausführen.
- [x] Kopie von `0.2.0` ausdrücklich freigeben lassen, ausführen und alle 31 Zieldateien per SHA-256 prüfen.
- [x] Gemeldeten BRepFace-Fehler der Referenzebenenabfrage im Repository korrigieren; Originalposition der Zeitleiste auch im Fehlerfall wiederherstellen.
- [x] Korrigierten Stand nach erneuter ausdrücklicher Freigabe kopieren und alle 31 Dateien per SHA-256 prüfen.
- [x] Nachtest nach der Referenzebenen-Korrektur dokumentieren: Erstellung an einem und mehreren Punkten funktioniert laut Rückmeldung. Die Markerposition wurde nicht gesondert bestätigt.
- [x] Nutzerrückmeldung zur verhinderten Bohrungstiefe größer als die Aufsatzhöhe dokumentieren; weitere Grenz-/Fehlerfälle bleiben offen.
- [x] Konische Aufsätze laut Rückmeldung erfolgreich; vier Exemplare mit Bohrungen im Screenshot dokumentieren. Referenzmaße und alle Winkel bleiben zur Prüfung offen.
- [x] M2-02 vom Nutzer als bestanden bestätigt: Referenzzylinder Ø 10 × 8 mm, Sackloch Ø 3,2 × 6 mm, 2 mm Boden sowie Orientierung/Richtungswechsel auch auf schräger Ebene.
- [x] Linienauswahl mit Aufsätzen an beiden Endpunkten vom Nutzer bestätigt.
- [x] Dialogfreigabe bei leerem Zielkörper über eigene Anzahlprüfung und Vorselektion absichern; maximal ein Zielkörper, Pflichtziel nur für Grundkörper-Durchgang.
- [x] Anpassungen von Dialogfreigabe und Grundkörper-Durchgang nach erneuter ausdrücklicher Zustimmung kopieren; alle 31 Dateien per SHA-256 und Zielmanifest auf Version `0.2.0` prüfen.
- [ ] Erstellung ohne Zielkörper mit dem gerade kopierten Stand in Fusion nachtesten.
- [x] Einschmelzsitz um getrennten Sitzdurchmesser/Sitztiefe und eine tiefere, kleinere Schraubenbohrung erweitern; eigene Parameter für spätere Vorlagen vorsehen.
- [x] Version `0.2.1` einschließlich erweitertem Einschmelzsitz nach konkreter Freigabe kopieren und alle 31 Dateien per SHA-256 sowie die Manifestversion prüfen.
- [x] Erfolgreichen Einschmelzsitz-Nachtest im kopierten Stand `0.2.1` dokumentieren: der Nutzer meldet „ok, das geht auch“ zum benannten Referenzfall.
- [x] Endliche Bohrungstiefe über Aufsatzhöhe bei gewähltem Ziel zulassen, Warnung anzeigen und am verbundenen Körper schneiden; größeren Sitz weiter im Aufsatz begrenzen.
- [x] Version `0.2.2` nach erneuter konkreter Freigabe kopieren; alle 31 Dateien per SHA-256 sowie die Manifestversion prüfen.
- [x] Benannten Referenzfall von M2-08 in `0.2.2` abnehmen: 2 mm Eindringtiefe bei 10 mm Bohrung und 8 mm Höhe, Warnung, Sperre ohne Ziel sowie Icon, Menüort und Titelversion vom Nutzer bestätigt.
- [ ] Ergänzende M2-08-Fälle prüfen: weitere Formen/Richtungen/Linien, Sacklochvergleich, Nachbarkörper und Grenzwerte.
- [x] Fehlende Bohrungen beim Grundkörper-Durchgang mit Linienauswahl dokumentieren; alle Aufsätze vor dem Durchgang verbinden und Materialabtrag je Bohrung prüfen.
- [x] Nachtest des zuletzt kopierten Durchgangs dokumentieren: Abbruch wegen fehlenden Materialabtrags an Position 1; vollständige Fehler-Rücknahme vom Nutzer bestätigt.
- [x] Durchgang im Repository auf parametrisches Ende an der fernen Körperseite umstellen und Fehlermeldung um Volumenwerte und Fusion-Hinweis ergänzen.
- [x] Weitere Anpassung bis zur fernen Körperseite nach erneuter Freigabe kopieren und alle 31 Dateien per SHA-256 sowie die Manifestversion prüfen.
- [x] Erfolgreichen Fusion-Nachtest des zuvor fehlgeschlagenen Grundkörper-Durchgangs dokumentieren: der Nutzer meldet nach letzter Kopie „funktioniert jetzt“.
- [x] Zusätzlichen Nachtest desselben Grundkörper-Durchgangs mit konischen Aufsätzen vom Nutzer bestätigt.
- [ ] Ergänzende Körperbegrenzung mit Nachbarkörper und Vergleichsvarianten im Rahmen von M2-04 abnehmen.
- [ ] Geometrie, Richtungen, Körperbegrenzung, Skizzenbezug, vollständige Fehler-Rücknahme und Rückgängig in Fusion prüfen.

Abnahme: Punkt, Linie und Rechteck ergeben 1, 2 und 4 Aufsätze. Die Referenzmaße, Bohrungsmodi und Richtungswechsel entsprechen der Projektbeschreibung. Benachbarte Körper bleiben erhalten. Ungültige Eingaben erzeugen keine Geometrie; eine erfolgreiche Erstellung lässt sich als ein Befehl rückgängig machen. Die gewählte Skizzenbindung verhält sich nachvollziehbar bei Verschieben und Löschen der Quellpunkte. Die Fälle M2-01 bis M2-08 sind bestanden.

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
- [ ] Beim Einschmelzsitz Bohrungsdurchmesser, gesamte Bohrungstiefe, Einschmelzdurchmesser und Einschmelztiefe unabhängig in Millimetern speichern und gemeinsam laden; alle Werte validieren.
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

Abnahme: ZIP und Installer enthalten den freigegebenen Versionsstand. Installation, Update und Deinstallation funktionieren auf dem dokumentierten Windows-/Fusion-Teststand. Alle erforderlichen Prüffälle sind bestanden oder verbleibende Einschränkungen ausdrücklich vom Nutzer akzeptiert. Die Fälle M5-01 bis M5-03 sind bestanden.

## Offene Entscheidungen und Prüfungen

| Thema | Zu klären bis | Nächster Schritt |
|---|---|---|
| Fusion-Version für die manuelle Abnahme | M1 | Python 3.14.7 und lokale API-Definitionen wurden gefunden und geprüft. Die tatsächlich laufende Fusion-Version wird beim Add-in-Start protokolliert und muss ins Testprotokoll übernommen werden. |
| Bindung der Aufsatzmittelpunkte an die Quellskizze | M2 | Beide Varianten sind im Dialog ausdrücklich wählbar; keine Projektvoreinstellung bestätigt. Verknüpfte Projektion sowie feste Positionen bei verschobenen/gelöschten Referenzen in Fusion prüfen (M2-07). |
| Machbarkeit von Übergängen an konischen Aufsätzen und engen Abständen | M3 | Repräsentative Modelle in Fusion testen. |
| Bibliothekspfad und Verhalten bei unlesbaren Vorlagen | M4 | Nutzerbezogenen Speicherort sowie Wiederherstellung festlegen. |
| Installationspfade und Verhalten beim Update | M5 | Auf dem vorgesehenen Windows-/Fusion-System prüfen. |
