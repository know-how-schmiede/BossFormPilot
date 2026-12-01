# BossFormPilot

![BossFormPilot – Schraubdome und Abstandshalter](images/bossformpilot-banner.png)

Projektversion: `0.2.2`

BossFormPilot ist ein Python-Add-in für Autodesk Fusion der Know-How-Schmiede. Es erstellt zylindrische und konische Schraubdome sowie Abstandshalter an ausgewählten Skizzenpositionen. Die Grundgeometrie mit mehreren Bohrungsarten ist implementiert und zur Fusion-Abnahme vorbereitet. Live-Vorschau, Fußübergänge und Vorlagenbibliothek folgen in den nächsten Meilensteinen.

## Aktueller Stand

Die M1-Basis ist für den nächsten Schritt freigegeben: Icon, Menüplatzierung unter **Volumenkörper → Erstellen**, Versionsanzeige und Funktion nach Fusion-Neustart sind bestätigt. Version `0.2.0` wurde für M2 „Grundgeometrie“ ausdrücklich bestätigt.

M2 enthält Einzel- und Mehrfachpositionen, zylindrische und konische Aufsätze, Sackloch, Durchgang durch den Aufsatz, Durchgang einschließlich Zielkörper und Einschmelzsitz. Ohne Zielkörper entstehen eigene Körper; mit Zielkörper werden sie verbunden. Einheiten, Maße und Auswahl werden geprüft; Geometrie entsteht erst mit **Erstellen**. Bei Fehlern fordert der Befehl den Abbruch seiner gesamten Fusion-Transaktion an. Das tatsächliche Geometrie-, Rückgängig- und Fehlerverhalten ist noch nicht in Fusion abgenommen.

64 automatisierte Python-Tests sind bestanden. Einzel-/Mehrpunkterstellung, konische Aufsätze, Referenz-Sackloch und korrigierter Grundkörper-Durchgang sind bestätigt. Auch der Einschmelzsitz mit tieferem Schraubenfreiraum ist im Stand `0.2.1` bestätigt. Projektversion **0.2.2** erlaubt mit Zielkörper bei Sackloch und Einschmelzsitz eine Bohrungstiefe über die Aufsatzhöhe hinaus; der Dialog warnt dabei vor dem Schnitt in den Zielkörper und einer möglichen Durchbohrung. Version `0.2.2` wurde nach ausdrücklicher Freigabe nach Fusion kopiert; alle 31 Dateien sind per SHA-256 geprüft. Der benannte Nachtest ist mit „alles ok“ bestätigt: Bohrung in den Zielkörper, Warnung, Sperre ohne Ziel sowie Icon, Menüort und Titelversion 0.2.2. Weitere M2-Prüfungen bleiben offen.

Der Grundkörper-Durchgang ist nach der letzten Korrektur auch für **konische Aufsätze** bestätigt.

Auch die Erstellung aus **komplexen zusammenhängenden Linienzügen** ist unter `0.2.2` erfolgreich getestet.

![Komplexer Linienzug mit vorhandenen Aufsätzen und geöffnetem BossFormPilot-Dialog in Version 0.2.2](images/09-komplexe-linienzuege-dialog-0.2.2.png)

Der Screenshot zeigt das vorhandene Modell und den neu geöffneten Dialog. Für eine weitere Erstellung sind Positionen und Skizzenbezug noch zu wählen; die ausführliche Beschreibung steht in der [Bedienung in Bildern](docu/SCREENSHOTS.md).

## Kurzanleitung

BossFormPilot ist unter **Volumenkörper → Erstellen** am türkisfarbenen Aufsatzsymbol erreichbar.

![BossFormPilot im Menü Volumenkörper → Erstellen](images/01-menue-volumenkoerper-erstellen.png)

1. Übernimm den aktuellen Add-in-Ordner erst nach der unten beschriebenen Kopierfreigabe. Stoppe das Add-in vor dem Kopieren und starte es danach erneut.
2. Öffne ein parametrisches Design mit aktivierter Historie. Aktiviere die gewünschte Komponente und mache eine planare Quellskizze mit Punkten oder geraden Linien sichtbar.
3. Öffne **Volumenkörper → Erstellen → BossFormPilot**. Wähle Punkte oder Linien derselben Skizze. Linien liefern beide Endpunkte; gemeinsame Ecken werden einmal verarbeitet.
4. Wähle bei Bedarf einen Zielkörper derselben aktiven Komponente. Stelle Form, Höhe, oberen Außendurchmesser, Bohrungsart und Maße ein. Beim Kegelstumpf wird der Fußdurchmesser berechnet; über **Richtung umkehren** wächst der Aufsatz zur anderen Seite der Quellskizze.
5. Wähle unter **Skizzenbezug** ausdrücklich zwischen verknüpften und festen Positionen. Verknüpfte Mittelpunkte sollen den Quellpunkten folgen; feste Positionen werden einmalig übernommen. Verschieben und Löschen der Quellpunkte sind Teil der Fusion-Abnahme.
6. **Erstellen** erzeugt die Features; **Abbrechen** verwirft den Dialog ohne Geometrie. Der zweite Reiter ist bis M4 ein Hinweis auf die spätere Vorlagenverwaltung. Eine Live-Vorschau sowie Fase und Verrundung folgen in M3.

Bei **Sitz für Einschmelzgewindeeinsatz** bleiben Bohrungsdurchmesser und Bohrungstiefe für die Schraube erhalten. Zusätzlich erscheinen **Einschmelzdurchmesser** und **Einschmelztiefe**. Der größere Sitz ist kürzer als die kleinere Schraubenbohrung darunter. Beide Tiefen werden ab der Aufsatzoberseite gemessen. Ohne Zielkörper endet die Bohrung innerhalb des Aufsatzes; mit Ziel darf sie tiefer reichen. Die Warnung im Dialog zeigt die Eindringtiefe unterhalb der Aufsatzbasis und sperrt Erstellen nicht. Auch Sackloch unterstützt diese tiefere Bohrung mit Zielkörper.

Beispielwerte: Aufsatzhöhe 8 mm, Sitz Ø 5 mm und 4 mm tief, Schraubenbohrung Ø 3,2 mm und insgesamt 6 mm tief ergibt 2 mm Freiraum unter dem Sitz und 2 mm Boden. Mit Zielkörper und 10 mm Gesamtbohrungstiefe reicht die kleinere Bohrung stattdessen 2 mm in den Zielkörper. Der größere Sitz bleibt im Aufsatz. Der Schnitt kann bei dünnem Zielkörper durch diesen hindurchreichen; die Bohrungstiefe wird nicht automatisch auf dessen Dicke begrenzt. Werte an den Einsatz anpassen. Alle vier Maße sind für Vorlagen in M4 vorgesehen. Der bisherige Sitz in `0.2.1` ist bestätigt; die zusätzliche Tiefenfreigabe in `0.2.2` ist nach Freigabe kopiert und im benannten Referenzfall bestätigt.

Die [Bedienung in Bildern](docu/SCREENSHOTS.md) zeigt den vollständigen Ablauf mit Dialog, Positions- und Zielkörperauswahl, Bohrungsart und einem konischen Beispiel mit 30° Flankenwinkel.

![Beispiel: vier konische Aufsätze mit Bohrungen auf einer Platte](images/06-ergebnis-vier-konische-aufsaetze.png)

Die [M2-Prüffälle](tests/MANUELLE_TESTS.md) enthalten Referenzmaße und Erwartungen. Besonders zu prüfen sind die Orientierung auf schrägen Ebenen, die Begrenzung der Bohrung auf die ausgewählten Körper, die vollständige Rücknahme bei Fehlern und Rückgängig mit einem Schritt.

Eine Installationsanleitung für den fertigen Stand und ein Installationspaket folgen in Meilenstein 5. Für die lokale Entwicklung gibt es bereits das Kopierskript.

## Lokale Kopie nach Fusion

Das Werkzeug [`tools/copy_to_fusion.cjs`](tools/copy_to_fusion.cjs) liest den bestätigten übergeordneten AddIns-Ordner aus der lokalen, von Git ausgeschlossenen Datei `tools/fusion.local.json` (Feld `fusionAddinsDir`). Es ergänzt den Ziel-Unterordner `BossFormPilot` automatisch. Bei unbekanntem Installationsordner fragt Codex bei Projektstart nach dem vollständigen Pfad.

Vorschau ohne Änderung am Ziel:

```powershell
node .\tools\copy_to_fusion.cjs --dry-run
```

Vor jeder echten Kopie fragt Codex ausdrücklich, ob sie ausgeführt werden soll. Nach dieser Zustimmung und nachdem das Add-in in Fusion gestoppt wurde:

```powershell
node .\tools\copy_to_fusion.cjs
```

Das Skript zeigt Quelle, Ziel und Version an und verlangt `JA`. Ohne diese Bestätigung kopiert es nichts. Ein bestätigter Zielpfad oder eine frühere Zustimmung genügt nicht für einen neuen Kopiervorgang. Gleichnamige Dateien werden überschrieben; andere Zieldateien bleiben erhalten. Python-Caches und `.vscode` werden nicht mitkopiert. Danach das Add-in neu starten.

Bevor Codex zu einem Fusion-Test auffordert, fragt Codex zuerst, ob der aktuelle Stand kopiert werden soll. Eine gerade mit Freigabe ausgeführte und geprüfte Kopie desselben unveränderten Stands gilt dabei als bereits erledigte Vorbereitung.

Alternativ zur lokalen Konfiguration kann der bestätigte Pfad explizit mit `--fusion-addins-dir "<vollständiger AddIns-Ordner>"` angegeben werden. Der Zielpfad wird nicht automatisch aus einem Standardverzeichnis erraten.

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

Die zentrale Versionsnummer steht in [`version.py`](fusion_addin/BossFormPilot/version.py). Bei einem neuen Roadmap-Meilenstein schlägt Codex eine Version vor; die Freigabe erfolgt vor der Übernahme. Innerhalb eines Meilensteins wird die Version ausdrücklich vorgegeben. Dokumentation, Plugin und Paketierung verwenden diesen Stand.

Die Versionsangaben in den aktuellen Projektdokumenten einschließlich der Bildanleitung lassen sich mit dem vorhandenen Node.js vom Repo-Stamm aus prüfen:

```powershell
node .\tools\check_version.cjs
```

Diese Prüfung benötigt Node.js und verwendet ausschließlich dessen Standardbibliothek. Sie prüft die zentrale Versionsdefinition, die genannten Dokumente und das Manifest. Das Plugin importiert die Version über `config.py`; die tatsächliche Anzeige wird in Fusion geprüft.

Die automatisierten Tests können mit einer verfügbaren Python-3-Laufzeit ausgeführt werden:

```powershell
python -B -m unittest discover -s tests -p 'test_*.py' -v
```

Wenn `python` lokal nur ein Windows-App-Alias ist, verwende stattdessen den vollständigen Pfad einer Python-Laufzeit. Für die bisherigen Prüfungen wurde Python `3.14.7` aus der vorhandenen Fusion-Installation verwendet. Die Tests simulieren die Fusion-Oberfläche; die manuellen Fusion-Funktionstests bleiben separat erforderlich.

Das Kopierskript wird getrennt mit temporären Testordnern im Repository geprüft; die echte Fusion-Installation wird dabei nicht beschrieben:

```powershell
node --test .\tests\copy_to_fusion.test.cjs
```

## Projektdokumentation

Das eigene Aufsatzsymbol liegt als Vektorvorlage in [`images/BossFormPilot.svg`](images/BossFormPilot.svg). `node tools/build_icons.cjs` erzeugt daraus die SVG-Dateien in den Größen 16 und 32 für den Toolbar-Befehl sowie das Symbol für die Add-in-Übersicht. Die ursprünglichen Template-Symbole bleiben als Referenz erhalten, werden vom BossFormPilot-Befehl aber nicht verwendet.

- [BossFormPilot-Arbeitsanleitung](docu/BossFormPilot_CODEX_Arbeitsanleitung.md): Funktionen und projektspezifische Regeln.
- [Bedienung in Bildern](docu/SCREENSHOTS.md): Schrittfolge mit den Original-Screenshots aus Fusion.
- [Allgemeine Codex-Arbeitsanleitung](docu/CODEX_Arbeitsanleitung.md): Arbeitsablauf und gemeinsame Regeln.
- [Roadmap](docu/ROADMAP.md): Meilensteine, Abnahmekriterien und offene Entscheidungen.
- [Timeline](docu/timeline.md): Änderungen, Prüfstand und geplante Commit-Titel.
- [Manuelle Fusion-Tests](tests/MANUELLE_TESTS.md): Prüffälle und Abnahmestatus.
- [Einsteigeranleitung](docu/Fusion-Add-in-Entwicklung-fuer-Einsteiger.md): Einstieg in die Entwicklung.

## Lizenz

Eigener Projektcode steht unter der [MIT-Lizenz](LICENSE). Die mit dem Fusion-Template gelieferten Autodesk-Hilfsmodule enthalten eigene [Lizenz- und Haftungshinweise](fusion_addin/BossFormPilot/lib/fusionAddInUtils/general_utils.py), die erhalten bleiben.
