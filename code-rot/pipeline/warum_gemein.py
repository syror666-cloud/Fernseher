"""Gemeinsame Bausteine für das Format „Warum …?“ (ab Folge 17): Objekt-/Ort-Szenen aus pipeline/blender/scene_jet.py,
Kino-Modus, Kopfzeile, Umbenennung wiederholter Animationen. Siehe Memory fyp-recherche-2811."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import zweisprachig as Z

STIMME, MODELL = "JH302OKVzGGJc47f08ex", "eleven_v3"
STIMM_EINSTELLUNG = {"stability": 0.5, "similarity_boost": 0.8, "style": 0.45, "use_speaker_boost": True, "speed": 1.0}
la = Z.kamera("jet")


def k(ort, zeit, von, nach, extra=(), shake=0.03, blende=0):
    return la(ort, zeit, von, nach, ["--blende", str(blende), *[str(x) for x in extra]], None, shake)


def studio(objekt, von, nach, extra=(), blende=4, shake=.02):
    return k("studio", "tag", von, nach, ["--objekt", objekt, *extra], shake, blende)


def raster(form, n, hell, von, nach, extra=(), ab=0.05, dauer=0.7):
    return k("raster", "tag", von, nach, ["--form", form, "--n", n, "--hell", hell, "--rot_ab", ab, "--rot_dauer", dauer, *extra])


def fertig(SHOTS, ANIM_BASIS, kopfzeile, licht="tag"):
    Z.abschluss(SHOTS, kopfzeile)
    for s in SHOTS:
        s["kino"] = True; s["licht"] = licht
    z, prev, anim = {}, None, {}
    for s in SHOTS:
        a = s["anim"]
        if prev != a:
            z[a] = z.get(a, 0) + 1
        if z[a] > 1:
            s["anim"] = f"{a}_{z[a]}"
        anim[s["anim"]] = ANIM_BASIS[a]; prev = a
    return anim, {i: s["anim"] for i, s in enumerate(SHOTS)}
