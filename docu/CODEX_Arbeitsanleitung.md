# Arbeitsanweisung für Codex

Diese allgemeine Anleitung stammt aus dem Baukasten Fusion Add-in Foundry. In diesem Repository wird **BossFormPilot** entwickelt. Lies zuerst die [projektspezifische Arbeitsanleitung](BossFormPilot_CODEX_Arbeitsanleitung.md), die [Roadmap](ROADMAP.md) und die [Einsteigeranleitung](Fusion-Add-in-Entwicklung-fuer-Einsteiger.md). Bei Unterschieden gelten die projektspezifischen Vorgaben. Prüfe den vorhandenen Stand und bearbeite jeweils den beauftragten Meilenstein.

## Projektentscheidungen und Arbeitsregeln

- Foundry enthält Skills, Agentenprofile und wiederverwendbare Vorlagen. Jedes damit entwickelte Add-in hat sein eigenes Repository und seinen eigenen Versionsstand.
- Lege Skills unter `.agents/skills/<skill-name>/SKILL.md` ab. Halte Rollenprofile separat unter `.codex/agents/`. Der Pilot verweist für Detailarbeit auf die Fachskills.
- Verwende das in Autodesk Fusion erzeugte Python-Grundgerüst als Einstieg in das jeweilige Add-in. Das Verzeichnis `fusion_addin/<Name>/` enthält die Add-in-Dateien einschließlich Python-Einstiegsdatei und gleichnamigem Manifest.
- Beachte die folgenden Vorgaben zu Repo-Struktur, Versionierung und Änderungsdokumentation in jedem Add-in-Repository.
- Im Add-in-Repo hält `docu/CODEX_Arbeitsanleitung.md` die allgemeinen Arbeitsregeln fest; eine projektspezifische Arbeitsanleitung ergänzt sie. `docu/ROADMAP.md` beschreibt Meilensteine. `docu/timeline.md` dokumentiert Änderungen und Teststände.
- Arbeite im Repo. Für die Übernahme in die Fusion-Installation verwende das Kopierskript unter `tools/` und beachte die verbindliche Freigabe vor jeder Kopie. Plane pro geprüftem Schritt einen eigenen Commit ein.
- Halte Einheiten an der Grenze zwischen Dialog, Fachlogik und Fusion-API explizit fest. Verwende eine gemeinsame Stelle für die Umrechnung. Prüfe API-Methoden und Ereignisse anhand der Autodesk-Referenz und der verwendeten Fusion-Version.
- Gib pro Schritt geänderte Dateien, ausgeführte Checks und den nächsten manuellen Fusion-Test an. Kennzeichne offen, welche Tests noch ausstehen.

## Verbindliche Repo-Struktur

Lege zu Projektbeginn folgende Ordner im Stammverzeichnis des Git-Repositorys an. Falls ein Ordner zunächst leer bleibt, sichere ihn mit einer `.gitkeep`-Datei im Repository.

| Ordner | Inhalt |
|---|---|
| `docu/` | Arbeitsanleitungen, Roadmap, `timeline.md` und weitere Projektdokumentation |
| `images/` | Logos, Banner, Screenshots und weitere Bilddateien |
| `fusion_addin/` | Von Fusion erzeugtes Grundgerüst und ausführbarer Add-in-Code unter `<Name>/` |
| `installer/` | Installer-Definitionen und Dateien für Installation und Paketierung |
| `tests/` | Automatisierte Tests und dokumentierte manuelle Prüffälle |
| `tools/` | Hilfsskripte für Entwicklung, Versionsabgleich und Paketierung |

## Versionierung und Freigabe

- Lege `fusion_addin/<Name>/version.py` als zentrale Quelle der Projektversion an. Halte die bestätigte Versionsnummer dort als `__version__` fest. Die Datei wird mit dem Add-in ausgeliefert.
- Verwende diese Version einheitlich in der Dokumentation, im Plugin und in `README.md`. Das Plugin liest sie aus `version.py`; Versionsangaben in Dokumentation und README werden bei jeder bestätigten Versionsänderung abgeglichen. Leite Versionsangaben für Manifest, Installer und Pakete ebenfalls daraus ab.
- Zu Beginn eines neuen Meilensteins aus `docu/ROADMAP.md` schlägt Codex eine passende neue Versionsnummer mit kurzer Begründung vor. Übernimm sie erst nach ausdrücklicher Bestätigung durch den Nutzer.
- Bei Änderungen innerhalb eines laufenden Meilensteins gibt der Nutzer die Versionsnummer vor. Fehlt diese Angabe, frage danach, bevor du die Version änderst. Erhöhe oder ersetze die Versionsnummer nicht eigenständig.
- Solange die Versionsbestätigung aussteht, bleibt die bisher bestätigte Version bestehen. Falls noch keine Version bestätigt wurde, dokumentiere diesen offenen Stand ohne eine Versionsnummer zu erfinden.

## Timeline und Commit-Titel

Dokumentation ohne Personennamen und personalisierte Rechnerpfade führen. Rückmeldungen, Tests und Freigaben neutral mit Datum und tatsächlichem Versionsstand dokumentieren. Lokale Zielpfade in der ausgeschlossenen Projektkonfiguration speichern; in der Dokumentation neutrale Platzhalter verwenden.

Die neuesten Einträge stehen in `docu/timeline.md` immer direkt unter dem Dateikopf. Neue Einträge oben einfügen; bei gleichem Datum steht der zuletzt entstandene Eintrag zuerst. Vorhandene historische Inhalte und Versionsangaben erhalten.

- Dokumentiere Änderungen fortlaufend in `docu/timeline.md`, einschließlich Änderungen innerhalb eines Meilensteins und Änderungen an der Dokumentation.
- Halte pro geplantem Commit Datum, bestätigte Version oder ausstehende Versionsfreigabe, Roadmap-Meilenstein, Änderungen, ausgeführte Checks und offene Tests fest.
- Gib für jeden GitHub-Commit einen kurzen, aussagekräftigen Titel an, der die tatsächliche Änderung beschreibt, beispielsweise `Vorschau bei ungültigen Maßen entfernen`. Trage den vorgesehenen Titel in der Timeline ein und verwende ihn bei der beauftragten Commit-Erstellung.
- Kennzeichne noch nicht erstellte Commits als geplant. Ergänze nach der Commit-Erstellung den Commit-Verweis, soweit verfügbar, ohne einen Commit nur zum Nachtragen seines eigenen Hashs zu erzeugen.
- Der Nutzer behält die Kontrolle über Commits, Push und Veröffentlichung. Ein vorgeschlagener Commit-Titel ist keine Freigabe für diese Aktionen; führe sie aus, wenn der Nutzer sie beauftragt.

## Verbindliche UI-Abstimmung für dieses und zukünftige Fusion-Projekte

- Frage vor der Erstellung beziehungsweise ersten Registrierung ausdrücklich, in welchem Fusion-Arbeitsbereich, Reiter und Menü/Panel das Plugin angezeigt werden soll. Übernimm die Platzierung des Templates nicht ungefragt. Halte die Antwort im Projekt fest und ermittle dazu die passenden Fusion-UI-IDs.
- Frage ausdrücklich, welches Icon verwendet werden soll. Kläre die konkrete Datei beziehungsweise das gewünschte Motiv sowie die Verwendung in Toolbar und Add-in-Übersicht. Verwende ein eigenes Motiv, ein Logo oder Template-Icons erst nach der Auswahl durch den Nutzer.
- Bei der Prüfung der Installation lässt du den Nutzer ausdrücklich bestätigen, ob das Plugin am vereinbarten Menüort mit dem gewählten Icon erscheint. Verwende bereits bestätigte Entscheidungen und frage bei Änderungen oder Unklarheiten gezielt nach. Ein Eintrag unter „Dienstprogramme → Zusatzmodule“ allein bestätigt keine korrekte Menüplatzierung.
- Lege die freigegebene Icon-Vorlage unter `images/` ab und liefere die daraus erzeugten, von Fusion unterstützten Größen und Formate vollständig mit dem Add-in aus. Unterscheide den Ressourcenordner für Befehlssymbole vom Icon-Verweis des Manifests. Prüfe Pfade, Dateinamen und Darstellung in Fusion; ein Standardsymbol ist kein Nachweis des gewählten Icons.
- Zeige die aus `version.py` gelesene Version in der Dialog-Titelzeile als „<Projektname> – Version <Version>“. Verzichte auf ein zusätzliches Versionsfeld im Dialoginhalt. Prüfe nach einer Änderung der Anzeige erneut die Titelzeile in Fusion.
- Dokumentiere Menüwahl, Icon-Auswahl, Versionsdarstellung und deren Abnahme in Arbeitsanleitung, Prüfplan und Timeline. Ein bestandener Test des bisherigen Stands bleibt dokumentiert; notwendige Nachtests werden ausdrücklich ergänzt.

## Fusion-Zielordner und Freigabe vor dem Kopieren

- Frage bei Projektstart nach dem vollständigen Fusion-Plugin-Verzeichnis, wenn der Zielordner nicht sicher bekannt und vom Nutzer bestätigt ist. Gemeint ist der übergeordnete AddIns-Ordner, in dem der Projektordner liegt. Errate den Pfad nicht aus Standardwerten und übertrage einen Pfad nicht ungefragt auf einen anderen Rechner.
- Halte den bestätigten Pfad in einer lokalen, von Git ausgeschlossenen Konfiguration fest. In diesem Projekt liest `tools/copy_to_fusion.cjs` ihn aus `tools/fusion.local.json` (`fusionAddinsDir`); ein explizites Pfadargument ist ebenfalls möglich. Bei fehlender oder unklarer Angabe frage erneut nach.
- Erstelle und verwende ein Kopierskript unter `tools/`, das Quellordner, konkreten Zielordner und Version anzeigt. Eine Vorschau (`--dry-run`) darf Zielverzeichnisse und Dateien nicht verändern.
- **Frage vor jedem tatsächlichen Kopiervorgang ausdrücklich, ob er ausgeführt werden soll.** Warte auf die konkrete Zustimmung; ein bestätigter Pfad oder eine frühere Kopierfreigabe ersetzt sie nicht. Bei Codex-Nutzung hole diese Zustimmung im Chat ein, bevor du den schreibenden Skriptlauf startest. Beantworte die zusätzliche Skriptnachfrage nur auf Grundlage dieser konkreten Zustimmung.
- **Bevor du den Nutzer zu einem Fusion-Test aufforderst, frage zuerst, ob der aktuelle Stand in die Fusion-Installation kopiert werden soll.** Warte auf die Antwort und führe eine freigegebene Kopie vor der Testaufforderung aus. Berücksichtige eine bereits ausdrücklich erteilte Freigabe für genau diesen Lauf; eine gerade ausgeführte und geprüfte Kopie desselben unveränderten Stands muss nicht erneut freigegeben werden. Falls der Nutzer nicht kopieren möchte, halte den tatsächlich getesteten installierten Stand fest.
- Das Skript verlangt zusätzlich ein ausdrückliches `JA` vor der ersten Änderung am Ziel. Eine leere oder ablehnende Antwort führt zum Abbruch. Es gibt keinen Schalter, der die Nachfrage überspringt.
- Vor der Kopie das Add-in in Fusion stoppen lassen. Kopiere Code, Manifest, Version und Ressourcen in den projektspezifischen Unterordner; überschreibe passende Dateien, ohne andere Zieldateien zu löschen. Python-Caches und lokale IDE-Konfigurationen werden ausgelassen.
- Prüfe Skript und Freigabeverhalten zuerst mit temporären Testordnern. Führe erst nach Nutzerfreigabe die echte Kopie aus und dokumentiere Ergebnis, Ziel und Version in der Timeline. Anschließend Add-in neu starten und Menüort, Icon und Versionsanzeige prüfen lassen.

## Referenz: Entwicklung des Foundry-Baukastens

Die folgende Reihenfolge beschreibt die Entwicklung des separaten Foundry-Baukastens. Für BossFormPilot gilt ausschließlich die Meilensteinfolge aus `docu/ROADMAP.md`; das Anlegen der hier genannten Skills ist kein Auftrag für dieses Repository.

1. **Pilot und Planung.** Erstelle `fusion-addin-pilot` und `fusion-addin-plan`. Der Planungs-Skill erzeugt aus der Projektidee einen Bedienablauf und eine Roadmap. Der Pilot erkennt den aktuellen Meilenstein anhand der Projektdokumente.
2. **Vorlage und UI.** Erstelle `fusion-addin-create` und `fusion-addin-ui`. Lege dokumentierte Vorlagen für die drei Projektdateien und ein Beispiel für Ressourcen und Befehlsregistrierung an. Prüfe am Referenz-Add-in Toolbar, Icon, Dialog und das Aufräumen beim Stoppen. Wiederholtes Starten und Stoppen soll genau einen Toolbar-Eintrag erzeugen und wieder entfernen.
3. **Geometrie und Tests.** Erstelle `fusion-addin-geometry` und `fusion-addin-test`. Implementiere als Referenz einen einfachen Lagersitz. Teste reine Berechnungen ohne Fusion. In Fusion prüft der Nutzer Durchmesser, Tiefe und Orientierung an einer waagerechten sowie einer schrägen Ebene, den Abbruch des Dialogs und Rückgängig.
4. **Paketierung.** Erstelle `fusion-addin-release`. Der erste Release-Kandidat liefert ein ZIP des Add-in-Ordners und einen Windows-Installer auf Basis von Inno Setup. Prüfe die Version in den Paketdaten und dokumentiere Installation, Update und Deinstallation.
5. **Fehlerberichte als Ausbau.** Definiere ein Schema aus Add-in-Version, Fusion-Version, Betriebssystem, Befehls-ID, Fehlercode, Reproduktionsschritten und optionalem bereinigtem Logauszug. Der Tester sieht den Bericht vor dem Senden. Der Meldedienst verwaltet den Zugriff auf GitHub serverseitig. Ein späterer Agentenlauf verarbeitet vom Projekt freigegebene Issues als Test- und Reparaturauftrag.

## Referenz: Erster Codex-Auftrag für Foundry

> Prüfe den Stand des Foundry-Repositorys. Setze Meilenstein 1 mit dem Pilot- und Planungsskill um. Benutze das Lagersitz-Beispiel aus der Projektbeschreibung als Probelauf. Zeige anhand einer Beispiel-Roadmap, welcher Skill nach der Planung übernommen hätte.
