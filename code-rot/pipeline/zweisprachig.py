"""Gemeinsames für zweisprachige Folgen (de/es): gleiche Einstellungen, Texte je Sprache nebeneinander.

Basisfolge folgeNN_x/episode.py schreibt Texte als L("deutsch", "español"); folgeNN_x_es/episode.py setzt nur die Sprache."""
import os, importlib.util, pathlib

SPRACHE = os.environ.get("CR_SPRACHE", "de")
ES = SPRACHE == "es"
TAG, ABEND, FEUER, INNEN, NACHT = "brightness(.95)", "brightness(.97) sepia(.12) saturate(1.15)", "brightness(.95) sepia(.3) saturate(1.4)", "brightness(.9) saturate(1.05)", "brightness(.84) saturate(1.05)"
SIL = "brightness(0) drop-shadow(0 0 14px rgba(255,170,90,.55))"
SILB = "brightness(0) drop-shadow(0 0 14px rgba(120,160,255,.6))"
HALB, NAH = dict(x=90, y=640, w=920), dict(x=5, y=440, w=1070)
FX_FEUER = [dict(typ="flimmern", x=540, y=900, r=900, alpha=0.14, seed=2), dict(typ="rauch", x=540, y=1500, breite=1000, hoehe=1300, n=8, seed=3, alpha=0.5), dict(typ="glut", x=540, y=1600, breite=1000, hoehe=1400, n=80, seed=4)]


def L(de, es):
    return es if ES else de


def fig(name, pos, **kw):
    d = dict(src=name + ".svg", **pos); d.update(kw); return d


def gz(x, y, w):
    return dict(x=x, y=y, w=w, boden=True)


def S(text, bg="x", figuren=(), move="zoom_in", **extra):
    """text/sprich: str oder (de, es)."""
    if isinstance(text, tuple):
        text = L(*text)
    for k in ("sprich", "ort"):
        if isinstance(extra.get(k), tuple):
            extra[k] = L(*extra[k])
    return {k: v for k, v in dict(text=text, bg=bg, figuren=list(figuren), move=move, **extra).items() if v is not None}


def intro(einheit_svg, titel, titel_sprich, unter, zelle, hook=None):
    """Roulette-Anfang (4 Einstellungen) + Titelkarte, gesprochen vom normalen Erzähler."""
    h = L(*hook) if hook else None
    return [
        S(("Eine dieser *Einheiten*", "Una de estas *unidades*"), "intro", logo=True, sfx="whoosh", anim="roulette", hooktext=h, hook_pop=True),
        S(("holt dich heute Nacht.", "viene por ti esta noche."), "intro", logo=True, sfx="whoosh", anim="roulette", hooktext=h),
        S(("Mal sehen,", "Veamos"), "intro", logo=True, sfx="whoosh", anim="roulette", hooktext=h),
        S(("ob du *zurückkommst*.", "si *regresas*."), "intro", logo=True, sfx="alarm", ende_blitz=True, anim="roulette", hooktext=h),
        S("", f"intro_zelle:{zelle}", [fig(einheit_svg, dict(x=250, y=465, w=580, boden=True), tiefe=1, filter="drop-shadow(0 0 26px rgba(255,60,40,.7))")],
          move="zoom_schnell", anim="zelle", titel=f"*{titel}*", titel_sprich=L(*titel_sprich), untertitel=L(*unter), ringe=True, logo=True, pause=1.5, sfx="impact")]


def teaser():
    return [S(("Und morgen?", "¿Y mañana?"), "intro", logo=True, sfx="whoosh", anim="roulette_aus"),
            S(("Holt dich eine *andere*.", "Vendrá *otra*."), "intro", logo=True, sfx="alarm", ende_schwarz=True, anim="roulette_aus")]


def roulette(zelle, ersatz=""):
    k = [(0, (0, -8, 2), (0, 0, 2), 34), (1, (0, -8, 2), (0, 0, 2), 34)]; ex = ["--ziel", str(zelle), "--sprache", SPRACHE] + (["--ersatz", ersatz] if ersatz else [])
    return {n: dict(szene="roulette", args=["--modus", m, *ex], keys=k) for n, m in (("roulette", "lauf"), ("zelle", "zelle"), ("roulette_aus", "ende"))}


def kamera(szene):
    def la(ort, zeit, von, nach=None, extra=(), loop=None, shake=0.05):
        nach = nach or von
        d = dict(szene=szene, args=["--ort", ort, "--zeit", zeit, *extra], shake=shake, keys=[(0, *von), (0.5, *nach), (1, *von)] if loop else [(0, *von), (1, *nach)])
        if loop:
            d["loop"] = loop
        return d
    return la


def ticks(dauer, landung=0.70):
    return [(round((1 - (1 - (k + 0.5) / 16) ** (1 / 2.6)) * landung * dauer, 3), -15 if k < 11 else -11) for k in range(16)]


def abschluss(SHOTS, kopfzeile, feuer=()):
    for s in SHOTS:
        if feuer and s.get("anim", "").startswith(tuple(feuer)):
            s["fx"] = FX_FEUER
        s["umriss"] = False; s["kopfzeile"] = kopfzeile
        if ES:
            s["uhr_wort"] = " H"


def lade_als(sprache, basis):
    """Für folgeNN_x_es/episode.py: Basisfolge in der anderen Sprache laden und ihre Namen zurückgeben."""
    import sys
    alt = os.environ.get("CR_SPRACHE"); os.environ["CR_SPRACHE"] = sprache
    sys.modules.pop("zweisprachig", None)
    try:
        p = pathlib.Path(basis); s = importlib.util.spec_from_file_location("basis_" + p.parent.name + "_" + sprache, p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
    finally:
        os.environ.pop("CR_SPRACHE", None) if alt is None else os.environ.__setitem__("CR_SPRACHE", alt)
        sys.modules.pop("zweisprachig", None)
    return {k: v for k, v in vars(m).items() if not k.startswith("_")}
