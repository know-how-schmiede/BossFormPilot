# Dein erstes Fusion-Add-in mit Codex

Ein Add-in erweitert Autodesk Fusion um eigene Befehle. Das Beispiel in dieser Anleitung fügt einen Befehl für einen Lagersitz hinzu. Du brauchst Autodesk Fusion, VS Code mit Codex und Git.

## 1. Projektidee festlegen

Beschreibe mit ChatGPT oder Codex in wenigen Sätzen, wer das Add-in braucht, was der Befehl macht und wie du das Ergebnis prüfst. Wähle Name, Logo und Repository-Struktur. Lege dein Add-in-Repository an und erstelle einen Start-Commit.

Beispiel für das Ziel: Du wählst eine ebene Fläche und einen Platzierungspunkt, gibst 22 mm Durchmesser und 7 mm Tiefe ein und prüfst den fertigen Sitz mit dem Messen-Werkzeug in Fusion.

## 2. Fusion-Grundgerüst vorbereiten

1. Öffne in Fusion **Dienstprogramme → Skripte und Zusatzmodule**.
2. Erzeuge ein neues **Python-Add-in** und vergib Name und Kurzbeschreibung.
3. Öffne den Speicherort über den Eintrag in Fusion. Kopiere den vollständigen Add-in-Ordner nach `fusion_addin/` im Git-Repository.
4. Öffne das Repo in VS Code. Lege die Ordner `docu`, `images`, `fusion_addin`, `installer`, `tests` und `tools` sowie `docu/CODEX_Arbeitsanleitung.md`, `docu/ROADMAP.md` und `docu/timeline.md` an oder lass sie von Codex vorbereiten. Die Arbeitsanleitung regelt die Versionsfreigabe durch den Nutzer und die Dokumentation der Commit-Titel.

[Autodesk-Anleitung zu Skripten und Add-ins](https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/SLD-MANAGE-SCRIPTS-ADD-INS.htm)

## 3. Skills in Codex nutzen

Sobald die Foundry-Skills verfügbar sind, kopiere die vollständigen Skill-Ordner inklusive Begleitdateien aus Foundry nach `.agents/skills/` im Add-in-Repository. Öffne dieses Repository in VS Code und wähle den Skill im Codex-Chat über `$` aus. Der Pilot hilft beim Einstieg, die Fachskills kannst du auch direkt auswählen.

**In diesem Startpaket sind die Skills als Umsetzung geplant.** Du kannst die Prompts unten bereits ohne Skill-Aufruf nutzen. Sobald die Skills verfügbar sind, ergänze am Anfang des Prompts den jeweiligen Skill-Namen.

| Schritt | Skill | Beispiel für deinen Codex-Auftrag |
|---|---|---|
| Planen | `$fusion-addin-plan` | Plane einen Lagersitz-Dialog und danach einen CAD-Meilenstein. Schreibe die Abnahmekriterien in die Roadmap. |
| Grundgerüst | `$fusion-addin-create` | Prüfe mein Python-Add-in und richte die Projektstruktur und `version.py` ein. |
| Oberfläche | `$fusion-addin-ui` | Registriere einen Toolbar-Befehl mit Icon und Dialog. Der Dialog enthält Flächenauswahl, Durchmesser und Tiefe. |
| CAD-Funktion | `$fusion-addin-geometry` | Erzeuge den Ausschnitt entlang der Flächennormalen in den ausgewählten Körper hinein. Prüfe Eingaben und Einheiten. |
| Test | `$fusion-addin-test` | Teste die Python-Berechnungen und gib mir Schritte für eine waagerechte und eine schräge Testfläche in Fusion. |
| Release | `$fusion-addin-release` | Bereite das Paket mit der bereits in `version.py` gesetzten Version vor. |

## 4. Jeden Schritt in Fusion prüfen

Stoppe die installierte Kopie des Add-ins. Falls der Fusion-AddIns-Ordner nicht sicher bekannt ist, fragt Codex nach seinem vollständigen Pfad. Prüfe die Vorschau mit `node tools/copy_to_fusion.cjs --dry-run`. Vor jeder echten Kopie fragt Codex ausdrücklich nach deiner Zustimmung; anschließend verlangt das Skript beim Lauf `node tools/copy_to_fusion.cjs` zusätzlich `JA`. Starte das Add-in nach dem Kopieren erneut. Falls Fusion noch einen alten Stand lädt, starte Fusion neu.

- **Oberfläche:** Der Befehl erscheint mit Icon. Der Dialog öffnet und schließt sich. Nach Stoppen und erneutem Start erscheint der Befehl genau einmal.
- **CAD-Funktion:** Lege ein Testbauteil an. Prüfe den Ausschnitt mit 22 mm Durchmesser und 7 mm Tiefe. Wiederhole den Test auf einer schrägen Fläche und prüfe die Orientierung. Teste anschließend Abbrechen und Rückgängig.

Halte das Resultat fest und committe den geprüften Schritt. Wenn etwas schiefgeht, gib Codex deine Add-in-Version, den betroffenen Befehl, die Schritte und das erwartete Ergebnis. Bei Geometrieproblemen hilft ein kleines reproduzierbares Testmodell.
