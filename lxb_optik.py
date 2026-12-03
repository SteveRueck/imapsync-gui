# -*- coding: utf-8 -*-
"""
lxb_optik.py - Gemeinsame helle Optik fuer die Tools von lex-blog.de (TAS LEX-Partner.Net)

Eigenstaendiges Modul ohne Abhaengigkeiten ausser tkinter: Farben, Stil, Kopfzeile,
Fusszeile, Karten, Reiter und Haken-Bilder.

Copyright (C) 2026  Steve Rueckwardt <info@lex-blog.de>
Lizenz: GNU General Public License v3 oder spaeter (siehe LICENSE)
"""
import datetime as _dt
import sys
import tkinter as tk
import webbrowser
from tkinter import ttk

# ------------------------------------------------------------------ Farben
KOPF         = "#0E3A5C"   # Kopfband, Hauptakzent
KOPF_TEXT    = "#FFFFFF"
KOPF_UNTER   = "#A9C4DA"

BG_MAIN      = "#F0F3F7"   # Fensterhintergrund
BG_CARD      = "#FFFFFF"   # Karten
BG_INPUT     = "#FFFFFF"   # Eingabefelder, Listen, Protokoll
FG_TEXT      = "#1F2933"
FG_LABEL     = "#5B6770"
ACCENT       = KOPF
ACCENT_DK    = "#0A2B45"
ACCENT_HELL  = "#DCE8F2"   # Auswahl in Listen
SUCCESS      = "#1B7F5B"
WARNING      = "#9A6700"
DANGER       = "#C0392B"
BORDER       = "#CBD3DB"

STATUS_OK, STATUS_WARNUNG, STATUS_FEHLER = "#2EC4A0", "#FFC857", "#FF7A6B"   # Punkt in der Kopfzeile

FONT   = "Segoe UI"
MONO   = "Consolas"

COPYRIGHT_START = 2026
COPYRIGHT_TEXT  = "lex-blog.de - TAS LEX-Partner.Net"
COPYRIGHT_URL   = "https://lex-blog.de"


def copyright_text():
    """z. B. '(c) 2026 lex-blog.de - TAS LEX-Partner.Net' (ab 2027 '2026-2027')."""
    jahr = _dt.date.today().year
    jahre = str(COPYRIGHT_START) if jahr <= COPYRIGHT_START else "%d–%d" % (COPYRIGHT_START, jahr)
    return "© %s %s" % (jahre, COPYRIGHT_TEXT)


# ------------------------------------------------------------------ Windows-Feinheiten
def app_id_setzen(app_id):
    """Eigene Taskleisten-Gruppe und scharfe Darstellung bei Skalierung > 100 % (nur Windows)."""
    if sys.platform != "win32":
        return
    try:
        import ctypes
        ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(app_id)
    except Exception:
        pass
    try:
        import ctypes
        ctypes.windll.shcore.SetProcessDpiAwareness(1)
    except Exception:
        pass


def fenster_icon(fenster, png_b64):
    """Fenster-/Taskleistenicon aus einem Base64-PNG (Bild bleibt am Fenster haengen)."""
    try:
        bild = tk.PhotoImage(data=png_b64)
        fenster.iconphoto(True, bild)
        fenster._icon_bild = bild
    except Exception:
        pass


# ------------------------------------------------------------------ Stil
def stil_einrichten(fenster):
    """Helles, flaches Erscheinungsbild (Theme 'clam' als Grundlage, damit Farben ueberall gleich wirken)."""
    s = ttk.Style(fenster)
    s.theme_use("clam")
    s.configure(".", background=BG_MAIN, foreground=FG_TEXT, font=(FONT, 10),
                fieldbackground=BG_INPUT, bordercolor=BORDER, lightcolor=BG_CARD,
                darkcolor=BORDER, troughcolor=BG_MAIN,
                selectbackground=ACCENT_HELL, selectforeground=FG_TEXT, focuscolor=BG_CARD)
    s.configure("TFrame", background=BG_MAIN)
    s.configure("TLabel", background=BG_MAIN, foreground=FG_TEXT)

    s.configure("TEntry", fieldbackground=BG_INPUT, foreground=FG_TEXT, insertcolor=FG_TEXT,
                bordercolor=BORDER, lightcolor=BORDER, darkcolor=BORDER, padding=5)
    s.map("TEntry", bordercolor=[("focus", ACCENT)], lightcolor=[("focus", ACCENT)],
          darkcolor=[("focus", ACCENT)])
    s.configure("TCombobox", fieldbackground=BG_INPUT, foreground=FG_TEXT, padding=4,
                bordercolor=BORDER, arrowcolor=ACCENT)
    s.map("TCombobox", fieldbackground=[("readonly", BG_INPUT)], bordercolor=[("focus", ACCENT)])

    for name in ("TCheckbutton", "TRadiobutton"):
        s.configure(name, background=BG_CARD, foreground=FG_TEXT)
        s.map(name, background=[("active", BG_CARD)], foreground=[("disabled", FG_LABEL)])

    s.configure("TScrollbar", background="#DDE3E9", troughcolor=BG_MAIN, bordercolor=BG_MAIN,
                arrowcolor=FG_LABEL, gripcount=0)
    s.map("TScrollbar", background=[("active", "#C3CCD5")])

    # Reiter
    s.configure("TNotebook", background=BG_MAIN, borderwidth=0, tabmargins=(0, 0, 0, 0))
    s.configure("TNotebook.Tab", background="#DDE3E9", foreground=FG_LABEL, padding=(16, 8),
                font=(FONT, 10), borderwidth=0)
    s.map("TNotebook.Tab",
          background=[("selected", BG_CARD), ("active", "#E9EEF3")],
          foreground=[("selected", ACCENT)],
          font=[("selected", (FONT, 10, "bold"))],
          padding=[("selected", (16, 8))], expand=[("selected", (0, 0, 0, 0))])
    s.layout("TNotebook.Tab", [("Notebook.tab", {"sticky": "nswe", "children": [
        ("Notebook.padding", {"side": "top", "sticky": "nswe", "children": [
            ("Notebook.label", {"side": "top", "sticky": ""})]})]})])

    # Listen
    s.configure("Treeview", background=BG_INPUT, fieldbackground=BG_INPUT, foreground=FG_TEXT,
                rowheight=26, borderwidth=1, bordercolor=BORDER, lightcolor=BORDER, darkcolor=BORDER)
    s.map("Treeview", background=[("selected", ACCENT_HELL)], foreground=[("selected", FG_TEXT)])
    s.configure("Treeview.Heading", background="#E6EBF0", foreground=ACCENT, font=(FONT, 9, "bold"),
                relief="flat", padding=(6, 4))
    s.map("Treeview.Heading", background=[("active", "#DCE3EA")])

    # Schaltflaechen
    for name, bg, hov in (("Acc.TButton", ACCENT, ACCENT_DK),
                          ("Suc.TButton", SUCCESS, "#146048"),
                          ("Dan.TButton", DANGER, "#9E2D22")):
        s.configure(name, background=bg, foreground="#FFFFFF", font=(FONT, 10, "bold"),
                    padding=(14, 6), borderwidth=0, relief="flat", focuscolor=bg)
        s.map(name, background=[("disabled", "#C9D1D9"), ("active", hov), ("pressed", hov)],
              foreground=[("disabled", "#8A949E")])
    s.configure("Neu.TButton", background="#E4E9EE", foreground=FG_TEXT, font=(FONT, 10),
                padding=(12, 6), borderwidth=1, bordercolor=BORDER, relief="flat", focuscolor="#E4E9EE")
    s.map("Neu.TButton", background=[("disabled", "#EEF1F4"), ("active", "#D5DCE3"), ("pressed", "#D5DCE3")],
          foreground=[("disabled", "#8A949E")])
    return s


# ------------------------------------------------------------------ Bausteine
class Karte(tk.Frame):
    """Weisse Karte mit duenner Umrandung. Inhalt wie bisher in 'karte.inner' (= die Karte selbst)."""

    def __init__(self, master, **kw):
        kw.setdefault("bg", BG_CARD)
        super().__init__(master, highlightthickness=1, highlightbackground=BORDER,
                         highlightcolor=BORDER, bd=0, **kw)
        self.inner = self


class Reiter(ttk.Notebook):
    """Reiterleiste; update_labels() setzt alle Beschriftungen neu (Sprachwechsel)."""

    def update_labels(self, texte):
        for i, text in enumerate(texte):
            self.tab(i, text=text)


class Kopfzeile(tk.Frame):
    """Farbige Kopfzeile: Icon, Titel, Untertitel; rechts Statuspunkt und Statustext."""

    def __init__(self, master, icon=None, titel="", untertitel=""):
        super().__init__(master, bg=KOPF)
        self._icon = icon
        innen = tk.Frame(self, bg=KOPF)
        innen.pack(fill="x", padx=16, pady=10)
        if icon is not None:
            tk.Label(innen, image=icon, bg=KOPF).pack(side="left", padx=(0, 12))
        texte = tk.Frame(innen, bg=KOPF)
        texte.pack(side="left")
        tk.Label(texte, text=titel, bg=KOPF, fg=KOPF_TEXT, font=(FONT, 15, "bold")).pack(anchor="w")
        self._unter = tk.Label(texte, text=untertitel, bg=KOPF, fg=KOPF_UNTER, font=(FONT, 9))
        self._unter.pack(anchor="w")
        rechts = tk.Frame(innen, bg=KOPF)
        rechts.pack(side="right")
        self._punkt = tk.Canvas(rechts, width=12, height=12, highlightthickness=0, bg=KOPF)
        self._punkt.pack(side="left", padx=(0, 6))
        self._kreis = self._punkt.create_oval(1, 1, 11, 11, fill=STATUS_OK, outline="")
        self._status = tk.Label(rechts, text="", bg=KOPF, fg=KOPF_TEXT, font=(FONT, 9))
        self._status.pack(side="left")

    def untertitel_setzen(self, text):
        self._unter.config(text=text)

    def status_setzen(self, text, art="ok"):
        farbe = {"ok": STATUS_OK, "warnung": STATUS_WARNUNG, "fehler": STATUS_FEHLER}.get(art, STATUS_OK)
        self._punkt.itemconfigure(self._kreis, fill=farbe)
        self._status.config(text=text)


class Fusszeile(tk.Frame):
    """Schmale Fusszeile mit Copyright. Vor dem Hauptinhalt packen: Fusszeile(self).pack(side='bottom', fill='x')."""

    def __init__(self, master):
        super().__init__(master, bg=BG_MAIN)
        tk.Frame(self, bg=BORDER, height=1).pack(fill="x")
        text = tk.Label(self, text=copyright_text(), bg=BG_MAIN, fg=FG_LABEL, cursor="hand2",
                        font=(FONT, 8))
        text.pack(side="left", padx=12, pady=3)
        text.bind("<Button-1>", lambda _e: webbrowser.open(COPYRIGHT_URL))


def haken_bilder(master, groesse=14):
    """Zwei Kaestchen-Bilder (leer / mit Haken) fuer Auswahllisten - unabhaengig von Schriftarten."""
    leer = tk.PhotoImage(master=master, width=groesse, height=groesse)
    voll = tk.PhotoImage(master=master, width=groesse, height=groesse)
    leer.put("#7C8893", to=(0, 0, groesse, groesse))
    leer.put("#FFFFFF", to=(1, 1, groesse - 1, groesse - 1))
    voll.put(KOPF, to=(0, 0, groesse, groesse))
    # Haken: kurzer Schenkel links unten, langer nach rechts oben (fuer 14 px ausgelegt)
    punkte = [(3, 7), (4, 8), (5, 9), (6, 10), (7, 9), (8, 8), (9, 7), (10, 6), (11, 5), (11, 4)]
    for x, y in punkte:
        for dy in (0, -1):
            if 0 <= x < groesse and 0 <= y + dy < groesse:
                voll.put("#FFFFFF", (x, y + dy))
    return leer, voll
