# BossFormPilot – Bedienung in Bildern

Projektversion: `0.2.2`

Die Aufnahmen zeigen BossFormPilot `0.2.0` und `0.2.2` in Autodesk Fusion am 2026-12-01. Die ursprünglichen Beispiele und Fehlerbilder stammen aus `0.2.0`; Abschnitt 7 zeigt das aktuelle Modell mit Dialog in `0.2.2`. Voraussetzung sind ein parametrisches Design mit aktivierter Historie, eine sichtbare planare Skizze und die passende aktive Komponente. Die Übernahme des aktuellen Plugin-Stands erfolgt nach der in der [README](../README.md#lokale-kopie-nach-fusion) beschriebenen Kopierfreigabe.

Die Projektversion `0.2.2` mit tieferer Bohrung in den Zielkörper ist nach ausdrücklicher Freigabe installiert; alle 31 Dateien sind per SHA-256 geprüft. Der Nutzer bestätigt den benannten Nachtest mit „alles ok“: tiefe Bohrung mit Ziel, Warnung und Sperre ohne Ziel sowie Icon, Menüort und Titelversion. Der bisherige Einschmelzsitz unter `0.2.1` ist vom Nutzer bestätigt. Alle Bilder bleiben unveränderte Originalaufnahmen ihres jeweils genannten Versionsstands.

## 1. BossFormPilot aufrufen

Öffne **Volumenkörper → Erstellen** und klicke auf das türkisfarbene Aufsatzsymbol. Der Tooltip enthält den Namen und die Version des Plugins.

![Menü Volumenkörper → Erstellen mit BossFormPilot-Symbol und Versions-Tooltip](../images/01-menue-volumenkoerper-erstellen.png)

## 2. Dialog und Ausgangsmaße

Der Reiter **Aufsatz erstellen** enthält Positionen, optionalen Zielkörper, Aufsatzform und Maße. Die Standardwerte sind 8 mm Höhe, 10 mm Außendurchmesser sowie ein Sackloch mit 3,2 mm Durchmesser und 6 mm Tiefe. Die Version steht in der Titelzeile.

**Erstellen** wird erst bei gültiger Auswahl und gültigen Eingaben verfügbar. Wähle dafür auch den **Skizzenbezug**. Die Vorlagenverwaltung folgt in M4; die Live-Vorschau und Fußübergänge folgen in M3.

![Ausgangsdialog mit Standardmaßen und noch fehlender Positionsauswahl](../images/02-dialog-aufsatz-erstellen.png)

## 3. Positionen, Zielkörper und Bohrungsart wählen

Wähle Skizzenpunkte oder gerade Skizzenlinien aus derselben Skizze. Eine Linie liefert beide Endpunkte; gemeinsame Ecken werden einmal verarbeitet. Der Status zeigt die Anzahl der eindeutigen Positionen.

Wähle die Platte als **Zielkörper**, wenn die Aufsätze mit ihr verbunden werden sollen. Ohne Zielkörper entstehen eigenständige Körper. Quelle und Ziel gehören zur aktiven Komponente.

Teststand: Die Erstellung ohne Zielkörper ist nach einer gemeldeten Dialogsperre erneut zu prüfen. Die Anpassung wurde nach ausdrücklicher Freigabe nach Fusion übernommen und die Dateiübernahme geprüft; der Fusion-Nachtest steht aus.

| Bohrungsart | Verwendung |
|---|---|
| Sackloch | Bohrung ab Oberseite mit begrenzter Tiefe. Ohne Zielkörper kleiner als die Aufsatzhöhe; mit Ziel darf sie tiefer reichen, mit Warnung im Dialog. |
| Durchgang durch den Aufsatz | Bohrung bis zur Aufsatzbasis; die Grundplatte wird dabei nicht zusätzlich geschnitten. |
| Durchgang durch Aufsatz und Grundkörper | Bohrung auch durch den gewählten Zielkörper; ein Zielkörper ist erforderlich. |
| Sitz für Einschmelzgewindeeinsatz | Größerer, kürzerer Sitz mit zusätzlichem Einschmelzdurchmesser und eigener Einschmelztiefe; darunter eine kleinere, tiefere Schraubenbohrung. Beide Tiefen ab Aufsatzoberseite. |

Die beiden Einschmelzmaße sind zusätzliche Felder, die nur bei diesem Modus erscheinen. Die Bohrungstiefe bleibt die Gesamttiefe für die Schraube. Bei 8 mm Höhe, Sitz Ø 5 × 4 mm und Bohrung Ø 3,2 × 6 mm bleiben 2 mm Schraubenfreiraum unter dem Sitz und 2 mm Boden; dieser Stand ist unter `0.2.1` bestätigt. Ab Projektversion `0.2.2` darf die Bohrung mit Zielkörper auch tiefer reichen: 10 mm Gesamtbohrungstiefe bei 8 mm Höhe ergibt 2 mm Eindringtiefe unter der Aufsatzbasis. Der Dialog warnt vor dem Schnitt in den Zielkörper und einer möglichen Durchbohrung. Ohne Ziel bleibt die Bohrungstiefe kleiner als die Aufsatzhöhe; die Einschmelztiefe bleibt stets im Aufsatz. Die älteren Screenshots zeigen diese neuen Felder und die Warnung noch nicht. Die Tiefenfreigabe ist nach Freigabe kopiert und der benannte Referenzfall einschließlich Warnung und Sperre ohne Ziel vom Nutzer bestätigt. Ein neuer Screenshot dazu liegt nicht vor. Das Speichern und Laden aller vier Maße folgt in M4.

Das Beispiel zeigt zwei eindeutige Positionen, eine gewählte Platte und **Durchgang durch Aufsatz und Grundkörper**. Höhe: 6 mm, Außendurchmesser: 10 mm, Bohrungsdurchmesser: 3,2 mm.

Unter **Skizzenbezug** kannst du **Mit Quellskizze verknüpfen** oder **Feste Positionen übernehmen** wählen. Verknüpfte Mittelpunkte sollen den Quellpunkten folgen; feste Positionen werden einmalig übernommen. Das Verhalten bei späteren Skizzenänderungen wird im [Prüfplan](../tests/MANUELLE_TESTS.md) gesondert geprüft.

![Zwei Positionen und ein Zielkörper mit gewähltem Durchgang durch Aufsatz und Grundkörper](../images/03-positionen-zielkoerper-durchgang.png)

## 4. Konische Aufsätze einstellen

Wähle **Konisch** und stelle den Flankenwinkel zur Aufsatzachse ein. Verfügbar sind 15°, 30°, 45° und 60°. Der berechnete Fußdurchmesser wird im Dialog angezeigt.

Das abgebildete Beispiel verwendet:

| Einstellung | Wert |
|---|---|
| Höhe | 6 mm |
| Oberer Außendurchmesser | 10 mm |
| Flankenwinkel zur Achse | 30° |
| Bohrungsdurchmesser | 3,2 mm |
| Berechneter Fußdurchmesser | 16,928 mm |

Die Berechnung lautet `D_Fuß = D_oben + 2 × Höhe × tan(Flankenwinkel)`. **Richtung umkehren** kehrt die Wuchsrichtung senkrecht zur Quellskizze um.

Die im Modell bereits vorhandenen Körper bleiben beim Ändern der Dialogwerte bestehen. Neue Aufsätze entstehen erst nach **Erstellen**; eine Live-Vorschau ist in diesem Stand noch nicht vorhanden.

![Konische Aufsatzform mit 6 mm Höhe, 10 mm oberem Durchmesser und 30 Grad Winkel](../images/04-konische-aufsaetze-parameter.png)

## 5. Aufsätze erstellen

Prüfe Auswahl und Maße und klicke auf **Erstellen**. Im gezeigten Ergebnis befinden sich zwei zylindrische und zwei konische Aufsätze auf derselben Platte. **Abbrechen** beendet den Dialog ohne die neue Geometrie anzulegen.

![Ergebnis mit zwei zylindrischen und zwei konischen Aufsätzen samt Bohrungsöffnungen](../images/05-ergebnis-zylinder-und-kegelstumpf.png)

## 6. Beispiel mit vier konischen Aufsätzen

Vier eindeutige Positionen an den Ecken der Skizze ergeben in diesem Beispiel vier konische Aufsätze mit Bohrungsöffnungen.

![Vier konische Aufsätze an den Ecken einer rechteckigen Skizze auf einer Platte](../images/06-ergebnis-vier-konische-aufsaetze.png)

## 7. Komplexe zusammenhängende Linienzüge in Version 0.2.2

Das Modell zeigt mehrere bereits erzeugte Aufsätze entlang eines zusammenhängenden Skizzenlinienzugs auf der oberen Platte sowie weitere seitlich ausgerichtete Aufsätze. Der Nutzer hat die problemlose Erstellung mit komplexen zusammenhängenden Linienzügen unter `0.2.2` bestätigt.

![Modell mit mehreren Aufsätzen entlang eines zusammenhängenden Linienzugs und geöffnetem BossFormPilot-Dialog in Version 0.2.2](../images/09-komplexe-linienzuege-dialog-0.2.2.png)

Der neu geöffnete Dialog zeigt **BossFormPilot – Version 0.2.2** in der Titelzeile und folgende aktuelle Eingaben:

| Einstellung | Sichtbarer Wert |
|---|---|
| Aufsatzform | Zylindrisch |
| Höhe | 8 mm |
| Oberer Außendurchmesser | 10 mm |
| Bohrungsdurchmesser | 3,2 mm |
| Bohrungstiefe ab Oberseite | 6 mm |
| Bohrungsart | Sackloch |
| Skizzenbezug | Bitte auswählen |

Für einen weiteren Aufruf zuerst die gewünschten Skizzenlinien oder Punkte wählen und den **Skizzenbezug** festlegen. Im Bild sind Positions- und Zielkörperauswahl leer, der Skizzenbezug noch offen und **Erstellen** deshalb gesperrt. Die sichtbaren Aufsätze gehören zum bereits vorhandenen Modell. Ihre konkreten Erstellungsmaße oder Bohrungsverläufe lassen sich aus den aktuellen Dialogwerten nicht ableiten.

## Ergebnis kontrollieren

Kontrolliere die Maße im Modell. Ob eine Bohrung auch durch die Grundplatte reicht, lässt sich an der Unterseite oder mit einer Schnittanalyse prüfen. Die gezeigten Oberansichten zeigen die Bohrungsöffnungen; die vollständige Durchbohrung und die Begrenzung auf den vorgesehenen Zielkörper werden in M2-04 geprüft.

Die bisherigen Nutzertests bestätigen Einzel-/Mehrpunkterstellung, konische Aufsätze und die Tiefenprüfung. M2-02 mit Referenzzylinder, Sackloch und Richtungswechsel auf schräger Ebene ist bestanden. Weitere Abnahmen, einschließlich der konischen Referenzmaße, aller Winkel, Durchgangsmodi, Rückgängig und Skizzenbindung, stehen im [manuellen Prüfplan](../tests/MANUELLE_TESTS.md).

Beim Grundkörper-Durchgang mit Linienauswahl meldete der Nutzer zunächst Aufsätze ohne Bohrungen, nach dem ersten Umbau einen Abbruch wegen fehlenden Materialabtrags. Die weitere Anpassung auf ein parametrisches Bohrungsende an der fernen Körperseite wurde nach erneuter Freigabe kopiert; alle 31 Dateien sind per SHA-256 geprüft. Der Nutzer bestätigt den zuvor fehlgeschlagenen Fall danach mit „funktioniert jetzt“. Die Rücknahme des vorherigen Fehlers ist ebenfalls bestätigt. Die nachfolgenden Bilder zeigen den historischen Fehlerfall; ein neuer Ergebnis-Screenshot zur letzten Korrektur liegt noch nicht vor.

## Dokumentierter Fehlerfall: fehlende Bohrungen

Der zusätzliche Screenshot zeigt Aufsätze auf unterschiedlich orientierten Flächen. Bei zwei Aufsätzen auf der schrägen Fläche ist die Stirnfläche geschlossen; andere Aufsätze zeigen eine Bohrungsöffnung. Die zugehörigen Dialogparameter und die vollständige Durchbohrung des Grundkörpers sind aus dem Bild nicht ablesbar.

![Fehlernachweis: zwei geschlossene Aufsatzstirnflächen neben Aufsätzen mit sichtbaren Bohrungsöffnungen](../images/07-fehler-fehlende-bohrungen-schraege-flaeche.png)

Dieses Bild ergänzt den historischen Fehler in M2-04. Der Grundkörper-Durchgang wurde inzwischen erneut angepasst, kopiert und vom Nutzer im Nachtest bestätigt; das Bild zeigt diesen erfolgreichen Nachtest nicht.

Der anschließend gelieferte Dialog-Screenshot zeigt Version 0.2.0 mit einem gewählten Positionsobjekt, zwei erkannten Positionen und einem gewählten Zielkörper. Einstellungen: zylindrisch, Höhe 8 mm, Außendurchmesser 10 mm, Bohrungsdurchmesser 3,2 mm, Richtung nicht umgekehrt, **Durchgang durch Aufsatz und Grundkörper**, **Mit Quellskizze verknüpfen**. Der Status meldet zwei eindeutige Positionen; „Erstellen“ ist verfügbar. Der noch offene Dialog zeigt weder das Ergebnis dieses Aufrufs noch den vollständigen Bohrungsverlauf.

![Dialog zum gemeldeten Fehler: zwei erkannte Positionen mit Zielkörper und Grundkörper-Durchgang](../images/08-fehler-grundkoerper-durchgang-dialog.png)

[Zurück zur README](../README.md)
