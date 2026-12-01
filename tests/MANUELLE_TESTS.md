# BossFormPilot – manueller Fusion-Prüfplan

Projektversion: `0.1.0`

Stand: 2026-12-01. **M1-01 und M1-04 wurden von René als funktionierend bestätigt.** M1-02 scheiterte an der bisherigen Menüplatzierung. René hat „Volumenkörper → Erstellen“ und das aktuelle türkisfarbene Aufsatzsymbol ausgewählt. Die Menüplatzierung ist im Code korrigiert; die Version wurde auf Wunsch in die Titelzeile verschoben. Diese Anpassungen müssen erneut in Fusion geprüft werden. Eine Dokument-, Syntax- oder Mock-Prüfung ersetzt keine Abnahme in Fusion.

## Testprotokoll

Bei der Ausführung je Prüffall Datum, tatsächlich getestete Add-in-Version, Fusion-Version, Windows-Version, Tester, beobachtetes Ergebnis und Status ergänzen. Status: offen, bestanden oder fehlgeschlagen. Abweichungen und notwendige Folgetests in `docu/timeline.md` festhalten.

## Prüffälle

| ID | Durchführung | Erwartetes Ergebnis | Status |
|---|---|---|---|
| M1-01 | Add-in starten, stoppen und den Vorgang wiederholen. | Genau ein Toolbar-Eintrag beim Start; nach Stop vollständig entfernt; keine Duplikate oder Fehler. | Bestanden laut René, 2026-12-01 |
| M1-02 | Befehl unter „Volumenkörper → Erstellen“ öffnen und beide Reiter aufrufen. | Befehl am bestätigten Menüort verfügbar; deutsche Dialogreiter und Auswahlfelder für Positionen und Zielkörper vorhanden. | Fehlgeschlagen laut René: bisher nur unter Dienstprogramme/Zusatzmodule; Korrektur implementiert, Nachtest offen |
| M1-03 | Dialog öffnen, abbrechen und erneut öffnen. | Keine Modelländerung oder zurückgebliebene UI; erneutes Öffnen funktioniert. | Offen |
| M1-04 | Plugin-Versionsanzeige mit `version.py` vergleichen. | Die tatsächlich angezeigte Version stimmt mit `__version__` überein. | Bestanden laut René, 2026-12-01; neue Titelanzeige separat unter M1-06 prüfen |
| M1-05 | Den vollständigen aktualisierten Add-in-Ordner übernehmen und das Add-in erneut starten; Toolbar und Add-in-Übersicht prüfen. | Das von René bestätigte türkisfarbene Aufsatzsymbol mit Bohrung ist an beiden Stellen sichtbar. | Offen; Icon-Auswahl bestätigt, Darstellung noch zu prüfen |
| M1-06 | Dialog öffnen, Titelzeile mit `version.py` vergleichen und Dialoginhalt prüfen. | Titel „BossFormPilot – Version 0.1.0“; kein zusätzliches Versionsfeld im Dialoginhalt. | Offen; Nachtest der geänderten Versionsanzeige |
| M2-01 | Einzelpunkt, Linie und Rechteck aus derselben planaren Skizze auswählen. | 1, 2 beziehungsweise 4 Aufsätze; gemeinsame Eckpunkte werden einmal verarbeitet. | Offen |
| M2-02 | Zylinder Ø 10 mm, Höhe 8 mm, Sackloch Ø 3,2 mm, Tiefe 6 mm erstellen; Richtung auch auf schräger Ebene umkehren. | 2 mm Boden; Maße, Orientierung und Richtungswechsel stimmen. | Offen |
| M2-03 | Kegelstumpf mit Höhe 8 mm, oberem Ø 10 mm und 30° erstellen; alle vier Winkel auswählen. | Fußdurchmesser rund 19,24 mm bei 30°; 15°, 30°, 45° und 60° sind verfügbar. | Offen |
| M2-04 | Ohne Zielkörper sowie mit Zielkörper und benachbartem Körper beide Durchgangsmodi prüfen. | Eigenständige beziehungsweise verbundene Aufsätze; Bohrung nur im vorgesehenen Umfang; Nachbarkörper unverändert. | Offen |
| M2-05 | Einschmelzsitz mit eigenen Maßen erstellen und im Schnitt messen. | Sitzdurchmesser und Sitztiefe stimmen mit der Eingabe überein. | Offen |
| M2-06 | Ungültige Maße eingeben, nicht ausführbare Geometrie versuchen und erfolgreiche Erstellung rückgängig machen. | Verständliche Meldungen; keine Teilgeometrie bei Fehlern; erfolgreicher Vorgang mit einem Rückgängig entfernt. | Offen |
| M3-01 | Auswahl, Maße und Richtung ändern; anschließend OK und Abbruch prüfen. | Vorschau folgt den Eingaben; endgültige Geometrie stimmt damit überein; temporäre Grafik wird entfernt. | Offen |
| M3-02 | Bei vorhandener Vorschau ungültige Werte eingeben und den Befehl beenden. | Veraltete Vorschau verschwindet; Ursache wird erklärt; keine Grafik oder Features bleiben zurück. | Offen |
| M3-03 | Fußfase und Verrundung an zylindrischen und konischen Aufsätzen sowie bei engen Abständen prüfen. | Übergang liegt am Fuß; Oberseite und Bohrungsöffnung bleiben erhalten; Fehler hinterlassen keine Teiländerungen. | Offen |
| M4-01 | Vorlage speichern; Namensfenster abbrechen; leere und doppelte Namen versuchen. | Gültige Vorlage erscheint sofort; Abbruch speichert nichts; ungültige Namen werden erklärt. | Offen |
| M4-02 | Vorlage laden, Dialogwerte ändern und anschließend ausdrücklich aktualisieren. | Laden aktualisiert Dialog und Vorschau; gespeicherte Vorlage ändert sich erst beim Aktualisieren. | Offen |
| M4-03 | Vorlage umbenennen, duplizieren und löschen; Fusion neu starten und anderes Modell öffnen. | Verwaltung funktioniert; verbleibende Vorlagen sind modellübergreifend und nach Neustart verfügbar. | Offen |
| M4-04 | Mit einer gesicherten Testbibliothek eine unlesbare beziehungsweise ungültige JSON-Datei prüfen. | Verständliche Fehlermeldung; vorhandene Daten werden nicht stillschweigend überschrieben. | Offen |
| M5-01 | ZIP entpacken und Versionen in Plugin, Manifest, README und Paketdaten vergleichen. | Vollständiger Add-in-Ordner mit einheitlicher freigegebener Version. | Offen |
| M5-02 | Installation, Update und Deinstallation mit dem Windows-Installer prüfen. | Add-in ist nutzbar; Update übernimmt den vorgesehenen Stand; Deinstallation entfernt die installierten Programmdateien. | Offen |
| M5-03 | Fälle M1 bis M4 auf dem zur Veröffentlichung vorgesehenen Stand wiederholen. | Keine offenen Fehler ohne ausdrücklich akzeptierte Einschränkung; Testumgebung und Ergebnisse sind protokolliert. | Offen |

## Ausgeführte Fusion-Tests

| Datum | Prüffall | Tester | Getesteter Stand | Beobachtung | Fusion-/Windows-Version |
|---|---|---|---|---|---|
| 2026-12-01 | M1-01 | René | Freigegebener Repo-Stand 0.1.0; Anzeige noch nicht separat bestätigt | „M1-01 funktioniert“; es wird noch das Fusion-Standardsymbol angezeigt. Start/Stop bestanden, Icon-Nachtest unter M1-05 offen. | Noch nicht mitgeteilt |
| 2026-12-01 | M1-04 | René | 0.1.0, bisherige Versionsanzeige im Dialoginhalt | „M1-04 funktioniert auch.“ Gewünschte Änderung: Version ausschließlich in der Titelzeile. Die neue Darstellung ist unter M1-06 nachzuprüfen. | Noch nicht mitgeteilt |
| 2026-12-01 | M1-02 | René | 0.1.0, bisherige Platzierung | Befehl erscheint nur unter „Dienstprogramme/Zusatzmodule“. Gewählter Zielort: „Volumenkörper / Erstellen“. Nachtest der Korrektur offen. | Noch nicht mitgeteilt |

Als Nächstes M1-02, M1-03, M1-05 und M1-06 mit dem aktualisierten vollständigen Add-in-Ordner prüfen. Dabei ausdrücklich Menüplatzierung und Icon gegen Renés Auswahl bestätigen. Im aktuellen Dialoggerüst heißt die Schaltfläche zum Beenden „Schließen“; ein OK-Button wird erst mit der Geometrieerstellung benötigt.

## Automatisierte Vorprüfungen

Am 2026-12-01 mit Python 3.14.7 aus der vorhandenen Fusion-Installation ausgeführt: vier Tests in `test_command_lifecycle.py`, alle bestanden. Geprüft wurden wiederholte Registrierung und Entfernung ohne doppelte UI oder Handler, Aufräumen nach fehlgeschlagener Registrierung, ein fehlender Arbeitsbereich sowie Versionsanzeige und Schließen des Dialogs ohne Execute-Handler. Diese Tests verwenden eine simulierte Oberfläche.

Nach der Anpassung von Menü und Titelzeile am selben Tag: fünf Tests bestanden. Zusätzlich wird der Wechsel eines vorhandenen eigenen Toolbar-Eintrags von „Zusatzmodule“ nach „Erstellen“ geprüft. Der Versionstest prüft jetzt den registrierten Titel und das Fehlen des bisherigen Versionsfelds. Die tatsächliche Titelzeile und Menüplatzierung bleiben in Fusion nachzuprüfen.
