"""Einstellungen der Seite (Nutzerwunsch 05.12.2026): alles, was eine Seite ausmacht (Name, Konto, Logo, Farben,
Stimme, Musik, Abspann), steht in reelkit/seiten/<seite>.json und kann dort ohne Programmierung geaendert werden.
Welche Datei gilt: Umgebungsvariable REEL_SEITE (Pfad) oder Aufruf-Option --seite, sonst seiten/saudi.json."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
def _pfad():
    for i, x in enumerate(sys.argv):
        if x == "--seite" and i + 1 < len(sys.argv): return sys.argv[i + 1]
        if x.startswith("--seite="): return x.split("=", 1)[1]
    return os.environ.get("REEL_SEITE") or os.path.join(HERE, "seiten", "saudi.json")
PFAD = _pfad()
if not os.path.isabs(PFAD) and not os.path.exists(PFAD): PFAD = os.path.join(HERE, "seiten", PFAD if PFAD.endswith(".json") else PFAD + ".json")
C = json.load(open(PFAD, encoding="utf-8"))
def datei(rel): return rel if os.path.isabs(rel) else os.path.join(ROOT, rel)
def rgb(h): h = h.lstrip("#"); return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
F = {k: rgb(v) for k, v in C["farben"].items()}
