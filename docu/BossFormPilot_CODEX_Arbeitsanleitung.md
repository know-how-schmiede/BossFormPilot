# BossFormPilot – Projektbeschreibung und Arbeitsauftrag für Codex

Projektversion: `0.2.2`

## Ziel

BossFormPilot ist ein Python-Add-in für Autodesk Fusion der Know-How-Schmiede. Es erzeugt an ausgewählten Skizzenpositionen zylindrische oder konische Schraubdome und Abstandshalter. Typische Anwendungen sind Platinenhalter mit Einschmelzgewindeeinsätzen und Abstandshalter mit Durchgangsbohrung. Der Nutzer stellt Form und Maße in einem Fusion-Dialog ein, sieht eine Live-Vorschau und kann die Konfiguration als Vorlage wiederverwenden.

## Projektstart

1. Der Nutzer erstellt das GitHub-Repository `bossformpilot` und öffnet seinen lokalen Klon in Visual Studio beziehungsweise Visual Studio Code mit Codex.
2. Der Nutzer erstellt mit Fusion ein leeres **Python-Add-in** namens `BossFormPilot` und kopiert den kompletten Ordner nach `fusion_addin/BossFormPilot/`. Die Python-Einstiegsdatei und das Manifest liegen dort auf derselben Ebene. Mitgelieferte Hilfsmodule und Ressourcen bleiben Teil des Gerüsts.
3. Sobald der Nutzer das Gerüst bereitgestellt und den Start freigegeben hat, liest Codex die vorhandenen Projektanweisungen und prüft das Gerüst, den Git-Status und den Startpunkt des Befehls. Bei abweichender Struktur gelten die tatsächlich erzeugten Dateien als Ausgangspunkt.
4. Codex erstellt zuerst einen kurzen Umsetzungsplan mit den API-Fragen und den geplanten Funktionsprüfungen. Der vorhandene BossPilot-Prototyp dient bei Bedarf als Referenz für den Dialog und die Geometrieidee. Das frisch erzeugte Fusion-Gerüst ist die Grundlage für BossFormPilot.
5. Der Nutzer behält die Kontrolle über Commits, Push und Veröffentlichung. Codex führt diese Aktionen aus, wenn der Nutzer sie beauftragt.
6. Codex fragt nach dem vollständigen Fusion-AddIns-Verzeichnis, wenn es bei Projektstart nicht sicher bekannt ist. Ein Kopiervorgang dorthin erfordert jedes Mal eine ausdrückliche Zustimmung.

## Repo-Struktur

Codex legt zu Projektbeginn die Ordner `docu`, `images`, `fusion_addin`, `installer`, `tests` und `tools` im Stammverzeichnis des Git-Repositorys an. Zunächst leere Ordner erhalten eine `.gitkeep`-Datei, damit sie in Git erfasst werden.

| Pfad | Inhalt |
|---|---|
| `docu/` | Arbeitsanleitungen und weitere Projektdokumentation |
| `docu/CODEX_Arbeitsanleitung.md` | Allgemeine Codex-Arbeitsregeln |
| `docu/BossFormPilot_CODEX_Arbeitsanleitung.md` | Diese Projektbeschreibung und projektspezifische Arbeitsanweisung |
| `docu/ROADMAP.md` | Umsetzungsschritte und offene Entscheidungen |
| `docu/timeline.md` | Änderungen, Teststand und Commit-Titel je Version und Meilenstein |
| `images/` | Freigegebenes Logo und GitHub-Banner, sobald sie ins Repo kopiert wurden |
| `fusion_addin/BossFormPilot/` | Von Fusion erzeugtes Python-Gerüst und später der ausführbare Add-in-Code |
| `fusion_addin/BossFormPilot/version.py` | Zentrale, vom Nutzer bestätigte Projektversion |
| `installer/` | Installer-Definitionen und Dateien für Installation und Paketierung |
| `tests/` | Automatisierte Tests und dokumentierte manuelle Prüffälle |
| `tools/` | Hilfsskripte für Entwicklung, Versionsabgleich und Paketierung |
| `README.md` | Projektbeschreibung, Installation und Bedienung für GitHub |

Das freigegebene Banner im README einbinden, sobald die Datei vorhanden ist. Das transparente Signet dient später als Grundlage für kleine Fusion-Icons. Die von Fusion erwarteten Ressourcenformate und Größen vor dem Export prüfen.

## Versionierung und Freigabe

- Codex legt `fusion_addin/BossFormPilot/version.py` als zentrale Quelle der Projektversion an. Die bestätigte Versionsnummer wird darin als `__version__` dokumentiert und mit dem Add-in ausgeliefert.
- Dokumentation, Plugin und `README.md` verwenden dieselbe Version. Das Plugin liest sie aus `version.py`. Bei jeder bestätigten Versionsänderung gleicht Codex die Versionsangaben in Dokumentation und README ab und leitet die Version für Manifest, Installer und Pakete daraus ab.
- Zu Beginn eines neuen Meilensteins aus `docu/ROADMAP.md` schlägt Codex eine neue Versionsnummer mit kurzer Begründung vor. Der Nutzer bestätigt die Versionsnummer ausdrücklich, bevor Codex sie übernimmt.
- Bei Änderungen innerhalb eines laufenden Meilensteins gibt der Nutzer die Versionsnummer an. Fehlt die Angabe, fragt Codex danach, bevor die Version geändert wird. Codex erhöht die Versionsnummer nicht eigenständig.
- Bis zur Bestätigung bleibt die bisher bestätigte Version bestehen. Wenn noch keine Version bestätigt wurde, wird die ausstehende Freigabe dokumentiert und keine Versionsnummer erfunden.

## Timeline und Commit-Titel

- Dokumentation ohne Personennamen und personalisierte Rechnerpfade formulieren. Testprotokolle enthalten keine Namensspalte; Datum, Versionsstand, Ergebnis und Freigabe bleiben nachvollziehbar. Historische Sachverhalte beim Entfernen von Namensbezügen erhalten.
- Codex dokumentiert alle Änderungen fortlaufend in `docu/timeline.md`, auch innerhalb eines Meilensteins und bei Anpassungen der Dokumentation.
- Die neuesten Einträge stehen direkt unter dem Dateikopf. Neue Einträge oben einfügen; bei gleichem Datum steht der zuletzt entstandene Eintrag zuerst. Historische Einträge und deren Versionsangaben erhalten.
- Jeder Eintrag für einen geplanten Commit enthält Datum, bestätigte Version beziehungsweise ausstehende Versionsfreigabe, Roadmap-Meilenstein, Änderungen, ausgeführte Checks und noch offene Tests.
- Für jeden Commit bei GitHub gibt Codex einen passenden, aussagekräftigen Titel an und hält ihn in der Timeline fest. Der Titel beschreibt die tatsächliche Änderung, beispielsweise `Vorlagen nach Fusion-Neustart wieder laden`.
- Noch nicht erstellte Commits werden als geplant gekennzeichnet. Bei einer beauftragten Commit-Erstellung wird der festgehaltene Titel verwendet. Nach der Erstellung kann ein Commit-Verweis ergänzt werden, ohne einen zusätzlichen Commit nur für den eigenen Hash zu erzeugen.
- Commits, Push und Veröffentlichung erfolgen weiterhin nur im Auftrag vom Nutzer.

## Menü, Icon und Versionsanzeige

- Der Nutzer hat **Volumenkörper → Erstellen** als Menüplatzierung gewählt. Verwende im Design-Arbeitsbereich `FusionSolidEnvironment` das Panel `SolidCreatePanel`. Der bisherige Ort „Dienstprogramme → Zusatzmodule“ ist für den BossFormPilot-Befehl abzulösen. Entferne beim Wechsel eigene alte Einträge, ohne fremde Befehle zu verändern.
- Der Nutzer hat das **aktuelle türkisfarbene Aufsatzsymbol mit Bohrung** bestätigt. Quelle: `images/BossFormPilot.svg`. Verwende die daraus erzeugten Toolbar-SVGs und das im Manifest referenzierte Add-in-Symbol.
- Die Version aus `version.py` erscheint in der Dialog-Titelzeile als „BossFormPilot – Version <Version>“. Ein separates Versionsfeld im Dialoginhalt entfällt.
- Bei Erstellung und Installationsprüfung sind Menüplatzierung und Icon ausdrücklich mit dem Nutzer abzustimmen beziehungsweise gegen seine bestätigte Auswahl zu prüfen. Für zukünftige Projekte gelten dieselben Abfragen gemäß der allgemeinen Arbeitsanleitung; diese projektspezifische Auswahl wird nicht als Standard für andere Projekte vorausgesetzt.

## Kopieren in die Fusion-Installation

- Der Nutzer hat seinen übergeordneten AddIns-Ordner bestätigt. Der rechnerbezogene Pfad ist lokal in `tools/fusion.local.json` unter `fusionAddinsDir` gespeichert; diese Datei ist von Git ausgeschlossen. Das Skript ergänzt den Unterordner `BossFormPilot` selbst.
- Vorschau ohne Änderungen: `node tools/copy_to_fusion.cjs --dry-run`.
- Vor dem echten Lauf zeigt Codex die konkrete Quelle, das Ziel und die Version an und fragt den Nutzer ausdrücklich, ob kopiert werden soll. Erst nach dieser Zustimmung startet Codex `node tools/copy_to_fusion.cjs` und beantwortet die darin enthaltene Nachfrage mit `JA`. Ein früheres Okay gilt nicht automatisch für weitere Kopien.
- Bevor Codex den Nutzer zu einem Fusion-Test auffordert, fragt Codex zuerst, ob der aktuelle Stand kopiert werden soll. Nach der konkreten Freigabe wird zuerst kopiert und die Übernahme geprüft. Eine gerade freigegebene und verifizierte Kopie desselben Stands wird für die anschließende Testaufforderung berücksichtigt, ohne dieselbe Kopie erneut zu erfragen.
- Der Nutzer stoppt das Add-in vor dem Kopieren und startet es danach erneut. Code und Ressourcen werden vollständig übernommen, ohne zusätzliche Zieldateien zu löschen; Python-Caches und `.vscode` bleiben bei der Kopie außen vor.
- Zielpfad nicht erraten: Fehlt die lokale Konfiguration oder ist der Installationsordner unklar, fragt Codex nach dem vollständigen Verzeichnis. Ein bestätigter Zielpfad ist noch keine Freigabe zum Kopieren.

## Reiter „Aufsatz erstellen“

### Positionen und Zielkörper

- Einzelne Skizzenpunkte oder Skizzenlinien auswählen. Eine Linie liefert beide Endpunkte. Für vier Rechteckecken können die vier Punkte oder Seiten gewählt werden. Positionen an gemeinsamen Ecken werden einmal verarbeitet.
- Für die erste Ausbaustufe stammen alle Positionen aus derselben planaren Skizze der aktiven Komponente. Der Aufsatz wächst senkrecht zur Skizzenebene. Die Richtung lässt sich umkehren.
- Ohne Zielkörper entstehen eigenständige Volumenkörper. Mit Zielkörper werden alle Aufsätze mit ihm verbunden. Falls eine Verbindung fehlschlägt, benennt die Meldung soweit möglich die betroffene Position. Ein fehlgeschlagener Vorgang hinterlässt keine teilweise erzeugte Geometrie.
- Beide Auswahlfelder haben native Mindestzahl null; die eigene Validierung verlangt mindestens ein Positionsobjekt und höchstens einen Zielkörper. Die Vorselektion begrenzt die Zielkörperauswahl auf einen Körper. Ein Zielkörper ist nur bei „Durchgang durch Aufsatz und Grundkörper“ Pflicht; Sackloch, Aufsatz-Durchgang und Einschmelzsitz bleiben ohne Zielkörper gültig.
- Der Dialog bietet beide Arten des Skizzenbezugs zur ausdrücklichen Auswahl an: verknüpfte Projektion (Mittelpunkte folgen den Quellpunkten) oder feste Positionen. Eine allgemeine Projektvoreinstellung ist noch nicht bestätigt. Verschieben und Löschen der Quellpunkte sind in Fusion zu prüfen; verlorene Referenzen dürfen nicht stillschweigend neu zugeordnet werden.
- Für M2 ist ein parametrisches Design mit aktivierter Historie erforderlich. Quellskizze und optionaler Zielkörper gehören zur aktiven Komponente. Die originale Skizze wird nicht um zusätzliche Profilkreise erweitert; das Add-in erzeugt eigene, bemaßte Profilskizzen.
- Die Auswahlvalidierung darf bei flächengebundenen Skizzen `referencePlane` nicht direkt auslesen und die Zeitleiste nicht bewegen. Die Referenzebene wird erst im Execute-Event einmalig vor dem Anlegen neuer Features mit zurückgesetzter Zeitleiste gelesen; die ursprüngliche Markerposition ist in jedem Fall wiederherzustellen. Die Quellskizze wird dabei nicht umdefiniert.

### Aufsatzform

| Form | Eingaben und Geometrie |
|---|---|
| Zylindrisch | Höhe und Außendurchmesser. Der Durchmesser ist über die Höhe konstant. |
| Konisch | Höhe, oberer Außendurchmesser und Flankenwinkel aus 15°, 30°, 45°, 60°. Der Aufsatz ist ein Kegelstumpf mit planer Oberseite. Er verbreitert sich zur Grundfläche. |

Der Winkel wird zur Aufsatzachse gemessen. Der errechnete Fußdurchmesser ist im Dialog sichtbar: **D_Fuß = D_oben + 2 × Höhe × tan(Flankenwinkel)**. Beispiel: 8 mm Höhe, 10 mm oberer Durchmesser, 30° ergeben rund 19,24 mm Fußdurchmesser vor einem zusätzlichen Fußübergang.

### Bohrung und Einschmelzsitz

| Auswahl | Eingabe und Ergebnis |
|---|---|
| Sackloch | Durchmesser und Gesamttiefe ab Oberseite. Ohne Zielkörper kleiner als die Aufsatzhöhe; mit Zielkörper auch bis in diesen hinein, mit nicht blockierender Warnung bei Überschreiten der Höhe. |
| Durchgang durch den Aufsatz | Durchmesser. Die Bohrung reicht bis zur Aufsatzbasis. Ein verbundener Grundkörper wird in diesem Modus nicht zusätzlich geschnitten. |
| Durchgang durch Aufsatz und Grundkörper | Durchmesser. Erfordert einen Zielkörper. Die Bohrung schneidet den Aufsatz und den gewählten Grundkörper in Achsrichtung. |
| Sitz für Einschmelzgewindeeinsatz | Vier getrennte Maße: Bohrungsdurchmesser und gesamte Bohrungstiefe für die Schraube sowie Einschmelzdurchmesser und Einschmelztiefe für den größeren Einsatzsitz. Beide Tiefen ab Aufsatzoberseite. Unter dem Sitz bleibt eine kleinere, tiefere Bohrung als Schraubenfreiraum. |

Die Bohrung muss an der Öffnung Material um sich behalten. Beim Kegelstumpf ist der obere Außendurchmesser dafür maßgebend. Beim beabsichtigten Schnitt durch den Grundkörper prüfen, dass andere Körper unangetastet bleiben.

Im Einschmelzmodus werden die beiden zusätzlichen Sitzfelder eingeblendet. Es gilt **0 < Bohrungsdurchmesser < Einschmelzdurchmesser < oberer Außendurchmesser** und **0 < Einschmelztiefe < min(Bohrungstiefe, Aufsatzhöhe)**. Die Bohrungstiefe ist die Gesamttiefe ab Oberseite, kein Zusatz zur Sitztiefe. Ohne Zielkörper bleibt sie kleiner als die Aufsatzhöhe; mit Ziel darf sie diese erreichen oder überschreiten. Bei Überschreitung im gültigen Dialog eine Warnung mit der rechnerischen Eindringtiefe `Bohrungstiefe − Aufsatzhöhe` und Hinweis auf mögliche Durchbohrung des Ziels anzeigen. Die Warnung sperrt Erstellen nicht. Der größere Einschmelzsitz bleibt im Aufsatz; nur die kleinere Schraubenbohrung darf in den gewählten Zielkörper reichen.

Beispiele bei 8 mm Höhe und Sitz Ø 5 × 4 mm: Bohrung Ø 3,2 × 6 mm ergibt 2 mm Schraubenfreiraum unter dem Sitz und 2 mm Boden. Mit Zielkörper und 10 mm Gesamtbohrungstiefe reicht dieselbe kleinere Bohrung 2 mm über die Aufsatzbasis in den Zielkörper. Dies sind anpassbare Beispiele, keine Maße für einen bestimmten Einsatz; Sitzmaße nach Datenblatt beziehungsweise Probedruck wählen. Bei Überschreitung alle Aufsätze zuerst verbinden, dann die beiden Schnittstufen mit ihrer exakten Tiefe ausschließlich am aktuellen verbundenen Ergebniskörper ausführen. Kein späteres Verbinden darf die Bohrung auffüllen. Kurze Bohrungen bleiben vor dem optionalen Verbinden auf den Aufsatz begrenzt. Moduswechsel erhält die Werte; ausgeblendete Sitzfelder blockieren andere Bohrungsarten nicht. Der Nutzer bestätigt den bisherigen Einschmelzsitz in `0.2.1`; die Erweiterung in den Zielkörper in `0.2.2` ist nach Freigabe kopiert und im benannten Referenzfall vom Nutzer mit „alles ok“ bestätigt, einschließlich Warnung und Sperre ohne Ziel. Ergänzende Vergleichsvarianten bleiben offen.

Beim Durchgang durch Aufsatz und Grundkörper alle Aufsätze zuerst mit dem gewählten Ziel verbinden. Die Bohrprofile vorher an den noch unveränderten Aufsatzoberseiten anlegen; anschließend ausschließlich den verbundenen Ergebniskörper durchgehend schneiden. Dafür `ToEntityExtentDefinition` mit diesem Körper und `isMinimumSolution = False` verwenden: parametrisches Ende an der fernen Körperseite statt `ThroughAllExtentDefinition`. Die gewählte Richtung beibehalten, keine feste Ersatzlänge oder ungewählten Körper einbeziehen. Nach jedem Schnitt am verbundenen Körper dessen aktuellen Ergebniskörper weiterverwenden und abnehmendes Volumen prüfen. Ohne Materialabtrag oder bei mehreren Ergebniskörpern die gesamte Befehlstransaktion mit Positionsangabe abbrechen; ohne Materialabtrag zusätzlich die Volumenwerte in mm³ und den Fusion-Hinweis melden. Sackloch und Einschmelzsitz mit Bohrungstiefe größer als der Aufsatzhöhe verwenden dieselbe Reihenfolge Verbinden vor Schneiden, aber die eingegebene endliche Tiefe. Aufsatz-Durchgang und kurze Bohrungen behalten Schneiden vor optionalem Verbinden bei. Der Nutzer hat den vollständigen Grundkörper-Durchgang im bisherigen Stand bestätigt; weitere Varianten und Körperbegrenzung bleiben Teil der M2-Abnahme.

### Fußübergang

- **Scharfkantig**, **45°-Fase** mit Fasenmaß oder **Verrundung** mit Radius.
- Fase und Verrundung setzen einen Zielkörper voraus. Zuerst wird der Aufsatz verbunden, dann der Übergang an der umlaufenden Innenkante zwischen Aufsatz und Grundfläche erzeugt. Die Kante anhand ihrer Lage und angrenzenden Flächen ermitteln, nicht über einen festen Kantenindex.
- Den Platzbedarf in der Vorschau zeigen und enge Abstände oder überstehende Füße erkennbar machen, soweit die Fläche zuverlässig geprüft werden kann. Die genaue Machbarkeit entscheidet die Geometrieerzeugung in Fusion. Auf konischen Flanken die Lage der resultierenden Übergangskante und des Fußrings separat prüfen.

### Live-Vorschau

- Standardmäßig aktiv. Aktualisierung bei Punkt- und Linienauswahl, Maßänderung, Richtungswechsel und Laden einer Vorlage.
- Als leichtgewichtige Liniengrafik mit Fusion Custom Graphics darstellen: oberer und unterer Kreis, verbindende Mantellinien, Bohrungsöffnung und Bohrungsende in einer anderen Farbe sowie bei Bedarf ein zusätzlicher Fußring.
- Bei ungültigen Werten veraltete Vorschau entfernen und die Ursache im Dialog anzeigen. Bei **OK**, **Abbrechen** und beim Beenden des Befehls die temporäre Grafik aufräumen.
- Erst nach **OK** Feature-Geometrie und Einträge in der Fusion-Zeitleiste erzeugen. Das komplette Ergebnis soll sich als ein Befehl rückgängig machen lassen.

## Vorlagenbibliothek

Der Reiter **Aufsatz erstellen** enthält eine Vorlagenauswahl und **Als Vorlage speichern …**. Der Nutzer kann die Maße auch ohne fertige Modellauswahl als Vorlage speichern. Die Schaltfläche öffnet ein natives Fusion-Eingabefenster über `UserInterface.inputBox()`. Bei Abbruch entsteht kein Eintrag. Leere Namen ablehnen und bei Namenskollisionen eine eindeutige Eingabe verlangen. Gespeicherte Einträge erscheinen sofort in der Liste. Das Zusammenspiel zwischen Eingabefenster und offenem Add-in-Dialog in Fusion prüfen.

Im Reiter **Vorlagen verwalten** kann der Nutzer Einträge ansehen, umbenennen, duplizieren und löschen. Eine Vorlage lässt sich ausdrücklich mit den aktuellen gültigen Werten aktualisieren. Beim Laden werden die Werte in den Dialog übernommen. Änderungen für einen einzelnen Aufsatz verändern den Bibliothekseintrag erst über **Vorlage aktualisieren**.

Vorlagen enthalten Aufsatzform, Maße, Winkel, Bohrungsart, Bohrungs- beziehungsweise Sitzmaße sowie Art und Maß des Fußübergangs. Skizzenpositionen und Zielkörper werden im jeweiligen Fusion-Modell gewählt. Die Bibliothek soll pro Nutzer und modellübergreifend verfügbar sein. Als technische Lösung ist eine lokale JSON-Datei mit Schema-Version im Benutzerprofil vorgesehen. Maße werden darin mit eindeutiger Einheit gespeichert. Schreibvorgänge atomar ausführen und für nicht lesbare Daten eine verständliche Meldung anzeigen. Das Speichern einer Vorlage ist ein eigener Vorgang und kann unabhängig von der Geometrieerstellung erfolgen.

Für Einschmelzgewindeeinsätze in M4 alle vier Maße unabhängig speichern und laden: `bore_diameter_mm`, `depth_mm`, `insert_diameter_mm`, `insert_depth_mm`. Diese stehen bereits als eigene Parameter mit Einheit Millimeter im Modell. Die zwei Schnittstufen werden daraus abgeleitet. Die tatsächliche Vorlagenbibliothek ist damit noch nicht implementiert; beim späteren Laden alle vier Dialogwerte gemeinsam übernehmen und danach vollständig validieren.

## Reihenfolge der Entwicklung

1. **Gerüst:** Add-in starten und stoppen, Befehl im Arbeitsbereich Volumenkörper registrieren, Reiter und Auswahlfelder anlegen.
2. **Grundgeometrie:** Ein- und Mehrfachpositionen, zylindrische und konische Aufsätze, Bohrungsmodi, optionalen Zielkörper und Eingabeprüfung umsetzen.
3. **Vorschau und Fußübergänge:** Gemeinsame Maßberechnung für Drahtmodell und endgültige Geometrie verwenden. Vorschau, Fase und Verrundung in Fusion prüfen.
4. **Bibliothek:** Vorlagen laden, speichern und verwalten. Neustart und Abbruchfälle prüfen.
5. **Dokumentation und Paketierung:** README, Version und Funktionsstand abgleichen. Add-in aus dem vorgesehenen Ordner in Fusion installieren und testen.

Vor API-Entscheidungen die Autodesk-Dokumentation und die lokal installierten Python-API-Definitionen prüfen. Von Fusion gelieferte Längen liegen in internen Einheiten vor. Dialogwerte, Geometrieberechnung und JSON-Speicherung an klaren Stellen umrechnen. Die sichtbaren Dialogtexte sind für die erste Version auf Deutsch. Halte den Code möglichst nah am vorhandenen Gerüst und trenne Dialog, Maßberechnung und Bibliothek dort, wo die Trennung Tests und Fehlersuche erleichtert.

## Abnahme in Fusion

| Prüffall | Erwartung |
|---|---|
| Einzelpunkt, Linie, Rechteck | Es entstehen 1, 2 beziehungsweise 4 Aufsätze. Gemeinsame Ecken werden nur einmal verwendet. |
| Zylinder 10 × 8 mm, Sackloch Ø 3,2 × 6 mm | Im Schnitt bleiben 2 mm Boden. Richtungswechsel funktioniert auf einer anders orientierten Ebene. |
| Kegelstumpf 8 mm hoch, oben Ø 10 mm, 30° | Fußdurchmesser rund 19,24 mm. Alle vier Winkel sind auswählbar. |
| Durchgang in einer Konstruktion mit Zielkörper und benachbartem Körper | Durchgang nur durch Aufsatz beziehungsweise durch Aufsatz plus Zielkörper, je nach Auswahl. Der benachbarte Körper bleibt erhalten. |
| Einschmelzsitz | Eigenständige Sitzmaße und tiefere Schraubenbohrung sind im Schnitt messbar; beide Tiefen ab Oberseite, Schraubenfreiraum und Boden bleiben erhalten. |
| Fußfase und Verrundung | Übergang sitzt am Fuß. Aufsatzoberseite und Bohrungsöffnung behalten ihre Form. Nicht machbare Geometrie hinterlässt keine Teiländerungen. |
| Vorschau und Abbruch | Änderungen sind beim Eingeben sichtbar. Nach Abbruch bleiben weder Vorschaugrafik noch neu erzeugte Features zurück. |
| Vorlage speichern und wieder laden | Namensfenster, Abbruch, Namenskollision und Verwaltung funktionieren. Gespeicherte Maße sind nach Fusion-Neustart und in einer anderen Datei verfügbar. |
| Ungültige Eingaben und Rückgängig | Ungültige Maße werden erklärt. Eine erfolgreiche Erstellung lässt sich als ein Befehl rückgängig machen. |

Syntaxprüfung und Fusion-Funktionstest getrennt dokumentieren. Ein Prüffall gilt erst nach Ausführung in Fusion und Beobachtung des erwarteten Ergebnisses als abgenommen.

