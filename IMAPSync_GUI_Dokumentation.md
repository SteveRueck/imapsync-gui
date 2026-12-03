# IMAPSync GUI – Dokumentation

**Version:** 0.4.0  
**Sprachen:** Deutsch, English, Español, Français, Italiano  
**Plattform:** Windows (Python 3.x / eigenständige .exe)  
**Lizenz:** GNU General Public License v3.0 (GPL v3)  
**Quellcode:** [github.com/SteveRueck/imapsync-gui](https://github.com/SteveRueck/imapsync-gui)

---

## Inhaltsverzeichnis

1. [Was ist IMAPSync GUI?](#1-was-ist-imapsync-gui)
2. [Hintergrund: Warum dieses Tool?](#2-hintergrund-warum-dieses-tool)
3. [Voraussetzungen](#3-voraussetzungen)
4. [Installation & Start](#4-installation--start)
   - 4.1 [Als Python-Skript](#41-als-python-skript)
   - 4.2 [Als eigenständige .exe](#42-als-eigenständige-exe)
5. [Projektstruktur](#5-projektstruktur)
6. [Benutzeroberfläche – Tabs im Überblick](#6-benutzeroberfläche--tabs-im-überblick)
   - 6.1 [Tab: Konfiguration](#61-tab-konfiguration)
   - 6.2 [Tab: Ordner](#62-tab-ordner)
   - 6.3 [Tab: Optionen](#63-tab-optionen)
   - 6.4 [Tab: Profile](#64-tab-profile)
   - 6.5 [Tab: Ausführung](#65-tab-ausführung)
   - 6.6 [Tab: Einstellungen](#66-tab-einstellungen)
   - 6.7 [Tab: Über](#67-tab-über)
7. [Typischer Arbeitsablauf](#7-typischer-arbeitsablauf)
8. [Technische Besonderheiten](#8-technische-besonderheiten)
9. [EXE-Erstellung (Build)](#9-exe-erstellung-build)
10. [Bekannte Einschränkungen & Hinweise](#10-bekannte-einschränkungen--hinweise)
11. [Dateien im Überblick](#11-dateien-im-überblick)
12. [Lizenz & Bezugsquellen](#12-lizenz--bezugsquellen)

---

## 1. Was ist IMAPSync GUI?

**IMAPSync** ist ein bewährtes Kommandozeilen-Tool, das E-Mails vollständig von einem IMAP-Server auf einen anderen überträgt – inklusive Ordnerstruktur, Flags (gelesen, beantwortet, …) und Metadaten. Es läuft auf Linux, macOS und Windows und wird von Systemadministratoren weltweit für Mailserver-Migrationen eingesetzt.

Der Nachteil: IMAPSync hat keine grafische Oberfläche. Wer es einmalig oder selten benutzt, muss sich durch eine lange Kommandozeile mit vielen Parametern kämpfen.

**IMAPSync GUI** schließt diese Lücke. Die Anwendung ist eine grafische Windows-Oberfläche (GUI), die:

- alle relevanten Parameter übersichtlich in Eingabefeldern darstellt,
- direkt mit dem Quellserver kommuniziert, um die Ordnerstruktur zu laden,
- den fertigen IMAPSync-Befehl automatisch zusammenbaut,
- eine `.bat`-Datei erzeugt und IMAPSync direkt aus der GUI heraus starten kann,
- die Ausgabe in Echtzeit farbig im Log-Bereich anzeigt,
- Konfigurationen als Profile speichert und wiederverwenden lässt.

Die GUI ist komplett in Python mit tkinter geschrieben und kommt ohne externe GUI-Frameworks aus. Sie kann entweder direkt als `.py`-Skript gestartet oder mit PyInstaller als eigenständige `.exe` gebaut werden.

**Quellcode & Download:** [github.com/SteveRueck/imapsync-gui](https://github.com/SteveRueck/imapsync-gui)

---

## 2. Hintergrund: Warum dieses Tool?

Anlass für die Entwicklung war ein Umzug von **Microsoft Office 365** zu **Mailbox.org**. Ein solcher Wechsel klingt nach einem Klick in der Systemsteuerung – ist in der Realität aber ein mehrstufiger Prozess, bei dem alle E-Mails, Ordner und deren Struktur verlustfrei übertragen werden müssen.

IMAPSync ist für diesen Zweck das empfohlene Werkzeug. Ein typischer Befehl sieht so aus:

```
imapsync --host1 outlook.office365.com --user1 nutzer@example.com --password1 "MeinPasswort"
         --host2 imap.mailbox.org --user2 nutzer@mailbox.org --password2 "NeuesPasswort"
         --ssl1 --ssl2 --port1 993 --port2 993
         --automap --subscribeall --nofoldersizes
```

Ein solcher Befehl ist fehleranfällig, wenn man ihn von Hand tippt – vor allem mit Sonderzeichen in Passwörtern, verschiedenen Ports oder Ordner-Ausnahmen. Die GUI nimmt diese Komplexität weg und macht den Vorgang auch für technisch weniger versierte Nutzer nachvollziehbar.

---

## 3. Voraussetzungen

### Für den direkten Python-Start

| Anforderung | Details |
|---|---|
| Python | 3.9 oder neuer |
| tkinter | ist in der Standard-Python-Installation für Windows enthalten |
| imapsync | muss separat installiert oder als `.exe` vorliegen (siehe [imapsync.lamiral.info](https://imapsync.lamiral.info)) |

### Für die fertige `.exe`

Keine weiteren Voraussetzungen – die `.exe` ist vollständig eigenständig. Python und tkinter müssen **nicht** installiert sein.

---

## 4. Installation & Start

### 4.1 Als Python-Skript

1. Python herunterladen und installieren: [python.org](https://www.python.org/downloads/)  
   Wichtig: Bei der Installation „**Add Python to PATH**" aktivieren.

2. Dateien in einen Ordner kopieren (z. B. `C:\Tools\imapsync-gui\`):
   - `imapsync_gui.py`
   - `imapsync.exe` (die eigentliche IMAPSync-Executable)

3. GUI starten:
   ```
   python imapsync_gui.py
   ```
   oder per Doppelklick auf `imapsync_gui.py` (wenn `.py`-Dateien mit Python verknüpft sind).

### 4.2 Als eigenständige .exe

Entweder die bereits gebaute `IMAPSync_GUI.exe` aus dem `dist\`-Ordner direkt ausführen, oder selbst bauen (siehe [Abschnitt 9](#9-exe-erstellung-build)).

Die `.exe` erstellt beim ersten Start automatisch einen `profiles\`-Unterordner im selben Verzeichnis.

---

## 5. Projektstruktur

```
imapsync-gui/
├── imapsync_gui.py          # Hauptskript (GUI-Anwendung)
├── lxb_optik.py             # Oberfläche: Farben, Kopf-/Fusszeile, Reiter, Karten
├── imapsync_gui.ico         # Programm-Icon für die EXE
├── IMAPSync_GUI.spec         # PyInstaller-Konfiguration für den EXE-Build
├── build_exe_v0_4_0.bat      # Build-Skript: erstellt dist\IMAPSync_GUI.exe
├── about.json                # Optional: Kontaktdaten ohne Neubuild überschreiben
├── logo_to_base64.py         # Hilfsskript: Logo in Quellcode einbetten
├── LICENSE                   # GNU General Public License v3.0
├── README.md                 # Projektbeschreibung (Deutsch & English)
├── imapsync.exe              # Das eigentliche IMAPSync-Tool (separat beschaffen)
└── profiles\                 # Wird automatisch angelegt; enthält gespeicherte Profile als .json
```

---

## 6. Benutzeroberfläche – Tabs im Überblick

Die GUI ist in **sieben Tabs** gegliedert. Oben steht eine farbige Kopfzeile mit Icon, Titel und Statusanzeige, unten eine Fusszeile mit Copyright. Die Oberfläche ist hell und flach (Kopfband in Dunkelblau, weisse Karten, blaue Akzente); der aktive Tab ist weiss hinterlegt und blau beschriftet.

---

### 6.1 Tab: Konfiguration
Dies ist der Ausgangspunkt. Hier werden die Verbindungsdaten für Quell- und Zielserver eingetragen.

**IMAPSync Executable**  
Pfad zur `imapsync.exe`. Standardmäßig wird `imapsync` im PATH gesucht. Über „Durchsuchen" kann eine abweichende Datei ausgewählt werden. Enthält der Pfad Leerzeichen, werden automatisch Anführungszeichen gesetzt.

**Testlauf (--dry)**  
Wenn aktiviert, führt IMAPSync einen kompletten Lauf durch, ohne tatsächlich Daten zu kopieren. Ideal zum Testen, ob die Verbindung klappt und wie viele E-Mails übertragen würden.

**Quellserver / Zielserver**  
Jeweils:
- Hostname oder IP-Adresse
- Port (Standardwert: 993)
- Benutzername
- Passwort (wird in der Anzeige maskiert mit ●)
- SSL und/oder STARTTLS aktivierbar per Checkbox

---

### 6.2 Tab: Ordner
Dieser Tab ermöglicht es, gezielt einzelne Ordner für die Synchronisation auszuwählen oder auszuschließen, ohne alle Ordner manuell tippen zu müssen.

**Ordner vom Quellserver abrufen**  
Mit einem Klick verbindet sich die GUI über IMAP direkt mit dem Quellserver (die im Konfiguration-Tab eingetragenen Zugangsdaten werden genutzt) und lädt die gesamte Ordnerliste. Dies geschieht in einem Hintergrund-Thread, sodass die Oberfläche nicht einfriert.

Die Ordner werden als **aufklappbarer Baum** dargestellt. Ordner mit Unterordnern (z. B. `INBOX.Archiv.2023`) werden hierarchisch angezeigt. Das IMAP-Trennzeichen (in der Regel `.` oder `/`) wird automatisch aus der Serverantwort ermittelt.

**Checkboxen mit kaskadierender Auswahl**  
Ein Klick auf einen übergeordneten Ordner wählt automatisch alle Unterordner mit aus – oder ab. Die Auswahl wird mit kleinen Kästchen (leer bzw. mit Haken) vor dem Ordnernamen angezeigt.

**Modus: Include oder Exclude**  
Per Radiobutton wählbar:
- **Include** – nur die ausgewählten Ordner werden synchronisiert (`--include`-Flags)
- **Exclude** – alle Ordner außer den ausgewählten werden synchronisiert (`--exclude`-Flags)

Werden keine Ordner ausgewählt, synchronisiert IMAPSync automatisch alle Ordner.

**Weitere Buttons:**
- Alle auswählen / Alle abwählen
- Alle ausklappen / Alle einklappen

---

### 6.3 Tab: Optionen
Häufig benötigte IMAPSync-Flags als einfache Checkboxen, aufgeteilt in zwei Spalten:

**Sync-Verhalten (links)**

| Option | IMAPSync-Flag | Bedeutung |
|---|---|---|
| E-Mails auf Ziel löschen die auf Quelle fehlen | `--delete2` | Spiegelt Löschungen mit |
| Duplikate auf Ziel löschen | `--delete2duplicates` | Entfernt doppelte Nachrichten |
| Alle Ordner abonnieren | `--subscribeall` | Setzt IMAP-Subscriptions |
| Ordner automatisch mappen | `--automap` | Mappt Sondernamen (z. B. Sent → Gesendet) |
| Ordnergrößen nicht berechnen | `--nofoldersizes` | Beschleunigt den Start |
| Nur Ordner anlegen | `--justfolders` | Erstellt Ordnerstruktur ohne E-Mails |
| UIDs für Abgleich verwenden | `--useuid` | Präziserer Duplikatcheck |

**Weitere Optionen (rechts)**

| Option | IMAPSync-Flag | Bedeutung |
|---|---|---|
| Duplikate nicht überspringen | `--noskipduplicates` | Kopiert auch Duplikate |
| Modulversionen nicht ausgeben | `--no_modulesversion` | Schlankere Ausgabe |
| Keine Update-Prüfung | `--noreleasecheck` | Schnellerer Start ohne Netzabfrage |
| MD5-Auth deaktivieren | `--noauthmd5` | Für Server die MD5-CRAM nicht unterstützen |
| TLS vollständig deaktivieren | `--notls` | Nur für ältere Server ohne TLS |
| ACLs nicht synchronisieren | `--nosyncacls` | Überspringt Zugriffsrechte |
| Gelöschte auf Quelle bereinigen | `--expunge1` | EXPUNGE auf Quellserver |
| Gelöschte auf Ziel bereinigen | `--expunge2` | EXPUNGE auf Zielserver |

**Zusätzliche Argumente (Freitext)**  
Für alle weiteren IMAPSync-Parameter, die nicht per Checkbox abgedeckt sind, z. B.:
```
--maxage 30  --regexflag 's/\\Seen//'
```

---

### 6.4 Tab: Profile
Profile speichern alle Einstellungen (Quell-/Zielserver, Zugangsdaten, gewählte Optionen, Ordner-Modus, .bat-Pfad) in einer `.json`-Datei im `profiles\`-Unterordner.

**Speichern:** Ein Dialog fragt nach einem Profilnamen. Als Vorschlag wird der Hostname des Quellservers verwendet. Leerzeichen im Namen werden automatisch durch `_` ersetzt.

**Laden:** Aus der Tabelle ein Profil auswählen und auf „Laden" klicken. Alle Felder werden sofort befüllt.

**Löschen:** Nach einer Sicherheitsabfrage wird die `.json`-Datei gelöscht.

Die Profil-Tabelle zeigt Quellserver, Zielserver und Benutzernamen zur schnellen Übersicht.

---

### 6.5 Tab: Ausführung
Hier läuft alles zusammen.

**Befehl generieren & .bat erstellen**  
Die GUI baut aus allen eingetragenen Parametern den vollständigen IMAPSync-Befehl zusammen und speichert ihn in eine `.bat`-Datei (Standardpfad: `imapsync_run.bat` im Arbeitsverzeichnis). Der Befehl wird im Vorschau-Feld angezeigt.

Passwörter mit Sonderzeichen werden automatisch in Anführungszeichen eingeschlossen. Enthält der Pfad zur IMAPSync-Executable Leerzeichen, wird dieser ebenfalls korrekt gequotet.

**📋 Kopieren**  
Kopiert den generierten Befehl in die Zwischenablage, z. B. um ihn manuell in einem Terminal auszuführen.

**▶ .bat ausführen**  
Startet die `.bat`-Datei über `cmd.exe` in einem Hintergrundprozess. Die Ausgabe von IMAPSync erscheint in Echtzeit im Log-Bereich, farblich hervorgehoben:

| Farbe | Bedeutung |
|---|---|
| Grün | Erfolgsmeldungen (ok, done, success, completed) |
| Gelb | Warnungen und Hinweise |
| Rot | Fehler |
| Blau | Informationen |

Mehrere Läufe werden im Log durch eine Trennlinie (`═══…`) mit Laufnummer voneinander getrennt. Der Log wird **nicht automatisch geleert** – so ist der Verlauf aller Läufe einer Sitzung nachvollziehbar. Manuell leeren über „Log leeren".

**⏹ Stopp**  
Beendet den laufenden IMAPSync-Prozess sofort (`process.terminate()`).

**Statuszeile**  
Am unteren Rand des Tabs zeigt eine farbige Statuszeile den aktuellen Zustand: Bereit, Läuft, Abgeschlossen, Gestoppt, Fehler.

---

### 6.6 Tab: Einstellungen
**Sprache**  
Die Anzeigesprache der gesamten GUI kann ohne Neustart umgeschaltet werden. Unterstützt werden:
- 🇩🇪 Deutsch
- 🇬🇧 English
- 🇪🇸 Español
- 🇫🇷 Français
- 🇮🇹 Italiano

Alle Labels, Buttons, Statusmeldungen und Tooltips werden sofort aktualisiert.

**Pfad der .bat-Datei**  
Legt fest, wohin die generierte `.bat`-Datei geschrieben wird. Über „Pfad wählen" kann ein anderer Speicherort und Dateiname gewählt werden.

---

### 6.7 Tab: Über

Der About-Tab zeigt Informationen zum Tool und zum Entwickler. Das Layout besteht aus drei Bereichen:

**Logo-Banner (oben, volle Breite)**  
Zeigt das eingebettete Logo links und die Versionsnummer rechts.

**Linke Karte – Über das Tool**  
Kurzbeschreibung der Anwendung und ein klickbarer Link zum IMAPSync-Projekt. Der Text ist in allen fünf Sprachen übersetzt und wird beim Sprachwechsel sofort aktualisiert.

**Rechte Karte – Kontakt**  
Name des Entwicklers, E-Mail-Adresse und Blog-URL. E-Mail und Blog-Link sind klickbar – E-Mail öffnet den Standard-Mail-Client, der Blog-Link den Browser. Die Bezeichnungen (Entwickler / Developer / Développeur …) sind vollständig übersetzt; E-Mail und Blog sind in allen Sprachen gleich.

Die Kontaktdaten und das Logo sind direkt in die `.py`-Datei eingebettet und benötigen keine externe Datei. Eine optionale `about.json` im selben Ordner wie die EXE kann einzelne Felder überschreiben, ohne einen Neubuild zu erfordern.

---

## 7. Typischer Arbeitsablauf

Der folgende Ablauf beschreibt einen E-Mail-Umzug von Office 365 zu Mailbox.org als konkretes Beispiel.

**Schritt 1 – Konfiguration eintragen**  
Tab „Konfiguration" öffnen:
- IMAPSync Executable: Pfad zur `imapsync.exe` eintragen oder per Durchsuchen wählen
- Quellserver: `outlook.office365.com`, Port `993`, SSL ✓, Benutzername, Passwort
- Zielserver: `imap.mailbox.org`, Port `993`, SSL ✓, neuer Benutzername, neues Passwort
- Testlauf aktivieren (zur Sicherheit zunächst)

**Schritt 2 – Ordner prüfen (optional)**  
Tab „Ordner" → „Ordner vom Quellserver abrufen" klicken. Die Ordnerliste erscheint als Baum. Bei Bedarf einzelne Ordner abwählen (z. B. Junk, Gelöschte Elemente).

**Schritt 3 – Optionen setzen**  
Tab „Optionen":
- „Ordner automatisch mappen" aktivieren (wichtig bei Office 365, da dort Sondernamen wie `Sent Items` gemappt werden müssen)
- „Alle Ordner abonnieren" aktivieren
- „Ordnergrößen nicht berechnen" aktivieren (deutlich schneller)

**Schritt 4 – Testlauf durchführen**  
Tab „Ausführung" → „Befehl generieren & .bat erstellen" → „.bat ausführen". Im Log erscheint die IMAPSync-Ausgabe. Prüfen, ob Verbindung klappt und wie viele E-Mails gefunden werden.

**Schritt 5 – Echter Lauf**  
Zurück zu Tab „Konfiguration", Testlauf deaktivieren. Wieder zu „Ausführung", Befehl neu generieren und starten. Je nach Postfachgröße kann der Vorgang Minuten bis Stunden dauern.

**Schritt 6 – Profil speichern**  
Tab „Profile" → „Speichern". Bei einem Folgelauf (IMAPSync überspringt bereits vorhandene E-Mails) einfach Profil laden und neu starten.

---

## 8. Technische Besonderheiten

### Eigenständiges Oberflächen-Modul `lxb_optik.py`

Das Aussehen steckt in einem eigenen, kleinen Modul ohne Abhängigkeiten ausser tkinter. Es enthält:

- die Farbpalette (Kopfband `#0E3A5C`, weisse Karten, grüne/gelbe/rote Statusfarben),
- `stil_einrichten()`: flacher Stil für Schaltflächen, Eingabefelder, Listen und Reiter (Grundlage ist das Theme `clam`, damit die Farben auf jedem Rechner gleich aussehen),
- `Kopfzeile`, `Fusszeile`, `Karte` (weisse Karte mit dünnem Rand) und `Reiter` (normale `ttk.Notebook`-Reiter mit Sprachwechsel),
- `haken_bilder()`: zwei kleine Bilder (leer/angehakt) für die Ordnerliste. Sie sind unabhängig von Schriftarten, deshalb gibt es keine Darstellungsprobleme mit Sonderzeichen mehr.

Wichtig: `lxb_optik.py` muss beim Start der `.py` im selben Ordner liegen. PyInstaller nimmt das Modul beim Build automatisch in die EXE auf.

### Hintergrund-Threads

Zwei Operationen laufen in eigenen Daemon-Threads, damit die GUI reaktionsfähig bleibt:

- **Ordner abrufen:** Der IMAP-Login und `M.list()` können je nach Server mehrere Sekunden dauern. Das Ergebnis wird über `self.after(0, ...)` sicher in den Haupt-Thread zurückgegeben.
- **IMAPSync-Prozess:** `subprocess.Popen` startet `cmd.exe /c imapsync_run.bat`. Die stdout/stderr-Ausgabe wird zeilenweise gelesen und live ins Log geschrieben. `process.terminate()` beendet den Prozess bei Bedarf sofort.

### IMAP-Ordnerbaum mit automatischer Hierarchie

Die Ordnerliste, die IMAP zurückliefert, ist eine flache Liste vollständiger Pfade (z. B. `INBOX.Archiv.2023`). Die GUI baut daraus einen echten Baum: Elternknoten werden automatisch angelegt, auch wenn sie auf dem Server kein eigenständiges Postfach sind (also nur als Namespace existieren). Das IMAP-Trennzeichen (`.` oder `/`) wird aus der Serverantwort automatisch erkannt.

### Befehlsgenerierung mit korrektem Quoting

Der generierte IMAPSync-Befehl (`_build_command`) setzt Anführungszeichen intelligent:
- Passwörter und Hostnamen werden immer gequotet
- Der Pfad zur Executable wird nur dann gequotet, wenn er Leerzeichen enthält
- Ordnernamen im Include/Exclude-Modus werden einzeln als Argumente übergeben

### Persistenter Log

Der Log-Bereich wird während einer Sitzung nicht automatisch geleert. Mehrere aufeinanderfolgende Läufe (z. B. erster Test, dann echter Lauf) sind durch Trennlinien voneinander abgegrenzt und mit einer Laufnummer versehen (`Run #1`, `Run #2`, …). So lässt sich der Fortschritt eines mehrstufigen Umzugs vollständig nachverfolgen.

### Mehrsprachigkeit ohne Neustart

Alle UI-Texte sind in einem zentralen Dictionary `T` hinterlegt, das fünf Sprachen umfasst. Bei einem Sprachwechsel ruft `_refresh_all_labels()` alle Widget-`config(text=…)`-Aufrufe auf – ohne die Widgets neu zu erstellen oder den Zustand zu verlieren. Im About-Tab werden auch die Kontakt-Labels (Entwickler / Developer / …) aktualisiert; dafür werden ihre Widget-Referenzen beim Erstellen in der Liste `_about_contact_lbls` gespeichert.

### Eingebettetes Logo ohne externe Abhängigkeiten

Das Logo wird nicht zur Laufzeit aus einer Datei geladen, sondern ist bereits als **fertig skaliertes PNG in Base64** direkt im Quellcode hinterlegt. Es wird über `tk.PhotoImage(data=…)` geladen – eine native tkinter-Funktion, die kein Pillow oder andere externe Bibliotheken benötigt. Das Vorverarbeiten (Skalierung auf Displaygröße) passiert einmalig beim Entwickeln mit Pillow; in der fertigen EXE ist keine Bildverarbeitungs-Bibliothek mehr erforderlich.

---

## 9. EXE-Erstellung (Build)

Die eigenständige `.exe` wird mit **PyInstaller** gebaut. Zwei Wege stehen zur Verfügung:

### Weg 1: Build-Skript (empfohlen)

```
build_exe_v0_4_0.bat
```

Das Skript:
1. Sucht Python automatisch (`py`, `python`, `python3`)
2. Prüft, ob PyInstaller installiert ist – und installiert es bei Bedarf (`pip install pyinstaller`)
3. Beendet eine eventuell laufende `IMAPSync_GUI.exe` (damit die alte EXE nicht gesperrt ist)
4. Löscht eine vorhandene `dist\IMAPSync_GUI.exe`
5. Baut die neue EXE mit `--onefile --windowed`

**`--onefile`:** Alles (Python-Interpreter, Module, Skript) wird in eine einzige `.exe` gepackt. Kein Installations-Ordner, kein Setup notwendig.

**`--windowed`:** Kein Konsolenfenster beim Start. Die Anwendung erscheint direkt als GUI.

Das Ergebnis liegt unter: `dist\IMAPSync_GUI.exe`

### Weg 2: PyInstaller direkt mit der .spec-Datei

```
python -m PyInstaller IMAPSync_GUI.spec
```

Die `IMAPSync_GUI.spec` enthält exakt dieselbe Konfiguration wie das Build-Skript. Sie kann für erweiterte Anpassungen (z. B. Icon einbetten, zusätzliche Dateien bündeln) editiert werden.

### Hinweis zu Virenscannern

PyInstaller-EXEs werden von manchen Virenscannern fälschlicherweise als Verdächtig eingestuft (False Positive), weil sie einen Python-Interpreter einbetten. Das Verhalten ist bekannt und unbedenklich. Bei Problemen: Ausnahme für den Build-Ordner im Virenscanner eintragen.

---

## 10. Bekannte Einschränkungen & Hinweise

**Windows only**  
Die GUI ist für Windows entwickelt. Das Build-Skript und die `.bat`-Generierung sind auf Windows ausgelegt. Unter Linux/macOS kann das Python-Skript mit Anpassungen am Shell-Befehl prinzipiell auch laufen, wurde jedoch nicht getestet.

**imapsync separat**  
Die eigentliche `imapsync.exe` für Windows ist **nicht** im Paket enthalten. Sie muss separat von [imapsync.lamiral.info](https://imapsync.lamiral.info) heruntergeladen werden. Die Windows-Version ist kostenpflichtig (einmalige Lizenzgebühr); die Linux-Version ist kostenlos.

**Passwörter im Klartext in der .bat**  
Die generierte `.bat`-Datei enthält das Passwort im Klartext, da IMAPSync es als Kommandozeilenargument erwartet. Die Datei sollte nach dem Umzug gelöscht werden. Profile-JSONs enthalten die Passwörter ebenfalls unverschlüsselt.

**Ordner-Abruf nur über IMAP**  
Der Ordnerbaum im Tab „Ordner" wird über eine direkte IMAP-Verbindung geladen. Office 365 erfordert dafür ggf. „Modern Authentication" deaktiviert oder App-Passwörter, wenn Multi-Faktor-Authentifizierung aktiv ist.

**Keine automatische Wiederholung bei Fehler**  
Wenn IMAPSync bei einem Ordner abbricht, muss der Lauf manuell neu gestartet werden. IMAPSync selbst überspringt beim Wiederanlauf bereits übertragene Nachrichten.

---

## 11. Dateien im Überblick

| Datei | Beschreibung |
|---|---|
| `imapsync_gui.py` | Haupt-Anwendung, aktuelle Version |
| `lxb_optik.py` | Helle Oberfläche (Farben, Kopf- und Fusszeile, Reiter, Karten), muss neben `imapsync_gui.py` liegen |
| `imapsync_gui.ico` | Programm-Icon, wird beim Build in die EXE eingebettet |
| `IMAPSync_GUI.spec` | PyInstaller-Spec für den EXE-Build |
| `build_exe_v0_4_0.bat` | Automatisiertes Build-Skript |
| `about.json` | Optional: überschreibt Kontaktdaten ohne Neubuild |
| `logo_to_base64.py` | Hilfsskript zum Einbetten eines neuen Logos in den Quellcode |
| `LICENSE` | GNU General Public License v3.0 |
| `README.md` | Projektbeschreibung auf Deutsch und Englisch |
| `profiles\*.json` | Gespeicherte Verbindungsprofile (automatisch angelegt) |
| `imapsync_run.bat` | Generierter Startbefehl (wird bei jedem „Generieren" überschrieben) |
| `dist\IMAPSync_GUI.exe` | Fertige eigenständige Anwendung (nach dem Build) |

---

## 12. Lizenz & Bezugsquellen

### Lizenz

IMAPSync GUI steht unter der **GNU General Public License v3.0 (GPL v3)**.

Das bedeutet konkret:
- Der Quellcode darf frei verwendet, verändert und weitergegeben werden
- Abgeleitete Werke müssen ebenfalls unter der GPL v3 veröffentlicht werden
- Der ursprüngliche Urheber muss genannt werden
- Es darf keine proprietäre Closed-Source-Version erstellt werden

Vollständiger Lizenztext: [gnu.org/licenses/gpl-3.0](https://www.gnu.org/licenses/gpl-3.0)

### Urheber

**Steve Rückwardt – TAS LEX-Partner.Net**  
📧 [info@lex-blog.de](mailto:info@lex-blog.de)  
🌐 [lex-blog.de](https://lex-blog.de)

### Bezugsquellen

| Was | Wo |
|---|---|
| Quellcode & Releases | [github.com/SteveRueck/imapsync-gui](https://github.com/SteveRueck/imapsync-gui) |
| Fertige EXE (Download) | [github.com/SteveRueck/imapsync-gui/releases](https://github.com/SteveRueck/imapsync-gui/releases) |
| imapsync (Kommandozeilen-Tool) | [imapsync.lamiral.info](https://imapsync.lamiral.info) |
| Blog & Hintergrundartikel | [lex-blog.de](https://lex-blog.de) |

### Hinweis zu imapsync

IMAPSync GUI ist ein unabhängiges Drittanbieter-Projekt und steht in keiner offiziellen
Verbindung zum imapsync-Projekt von Gilles Lamiral. imapsync selbst unterliegt eigenen
Lizenzbedingungen.

---

*Dokumentation erstellt für IMAPSync GUI v0.4.0 – Copyright © 2026 Steve Rückwardt*
