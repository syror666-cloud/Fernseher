"""Gemeinsame Bausteine für Folge 16 (De Punt 1977) in drei Konzept-Fassungen.
Fakten (NOS 19.11.2014 „De Punt: precisievuur, straaljagers en mariniers“; en.wikipedia „1977 Dutch train hijacking“):
23.5.1977 ca. 9 Uhr Notbremse bei De Punt (Intercity Assen–Groningen), 9 bewaffnete Molukker; 54 Passagiere bleiben als Geiseln,
Fenster mit Zeitungen abgedeckt; Forderung u. a. Freilassung von 21 Gefangenen, später Flugzeug. Knapp drei Wochen (20 Tage).
11.6.1977, 4:54 Uhr: Präzisionsschützen feuern auf die Abteile der Geiselnehmer; sechs F-104 Starfighter fliegen tief über den Zug
(Ablenkung, Deckung für die Mariniers über offenes Gelände); Mariniers dringen an fünf Stellen ein, nach drei Minuten vorbei.
Befehl: nicht auf Geiselnehmer schießen, die sich deutlich ergeben. 6 Geiselnehmer tot, 3 festgenommen; 2 Geiseln tot (eine Frau schlief
an einem Platz, an dem vorher ein Geiselnehmer Wache gehalten hatte); 49 Geiseln befreit."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import zweisprachig as Z
from zweisprachig import S, fig, HALB, NAH

STIMME = "JH302OKVzGGJc47f08ex"
MODELL = "eleven_v3"
STIMM_EINSTELLUNG = {"stability": 0.5, "similarity_boost": 0.8, "style": 0.45, "use_speaker_boost": True, "speed": 1.0}
WEIT = dict(x=40, y=760, w=1000)

la = Z.kamera("depunt")


def k(ort, zeit, von, nach=None, extra=(), loop=None, shake=0.03, blende=2.8):
    return la(ort, zeit, von, nach, ["--blende", str(blende), *extra], loop, shake)


# Kamerapositionen (Zug längs x bei y=0, Fenster ~3,2 m hoch, Feld auf der -y-Seite)
ANIM = {
    "weit": k("feld", "daemmerung", ((-26, -62, 1.0), (0, 0, 4.5), 24), ((-23, -55, 1.2), (0, 0, 4.8), 24), blende=0),
    "loop_weit": k("feld", "daemmerung", ((-26, -62, 1.0), (0, 0, 4.5), 24), ((-25.6, -61.4, 1.05), (0, 0, 4.6), 24), loop=3.0, blende=0),
    "gras": k("feld", "daemmerung", ((-4, -36, .45), (0, 0, 3.2), 32), ((-3, -33, .5), (1, 0, 3.2), 32), ["--liegen"], blende=2.0),
    "loop_gras": k("feld", "daemmerung", ((-4, -36, .45), (0, 0, 3.2), 32), ((-3.8, -35.6, .5), (.2, 0, 3.2), 32), ["--liegen"], loop=3.0, blende=2.0),
    "nase": k("feld", "daemmerung", ((-44, -16, 1.4), (-28, 0, 2.6), 30), ((-41, -14, 1.6), (-28, 0, 2.6), 30), ["--licht"], blende=4),
    "fenster": k("feld", "daemmerung", ((1, -6.5, 2.9), (6, -1.5, 3.2), 35), ((4, -6, 3.0), (9, -1.5, 3.2), 35), ["--licht"], blende=2.8),
    "drohne": k("feld", "daemmerung", ((-70, -110, 46), (0, 0, 0), 35), ((-40, -100, 40), (0, 0, 0), 35), blende=0),
    "licht": k("feld", "nacht", ((-14, -40, 1.0), (0, 0, 3.4), 40), ((-13, -38, 1.0), (0, 0, 3.4), 40), ["--licht"], blende=2.0),
    "tracer": k("feld", "daemmerung", ((-30, -58, 1.6), (2, 0, 3.4), 26), ((-28, -56, 1.6), (2, 0, 3.4), 26), ["--tracer", "0.08"], shake=.06, blende=0),
    "jets": k("feld", "daemmerung", ((-6, -42, .8), (0, -6, 12), 18), ((-6, -41, .8), (0, 0, 9), 18), ["--jets", "0.0", "--jet_z", "15"], shake=.12, blende=0),
    "jets2": k("feld", "daemmerung", ((-48, -40, 2.0), (0, 0, 8), 24), ((-46, -38, 2.0), (0, 0, 8), 24), ["--jets", "0.0", "--jet_z", "13", "--jet_x", "0"], shake=.1, blende=0),
    "sturm": k("feld", "daemmerung", ((-2, -58, 1.3), (0, 0, 2.5), 28), ((-1, -48, 1.5), (0, 0, 2.5), 28), ["--sturm", "0.05", "--tracer", "0.0"], shake=.1, blende=0),
    "tueren": k("feld", "daemmerung", ((-34, -22, 1.8), (0, 0, 2.4), 26), ((-32, -20, 1.8), (0, 0, 2.4), 26), ["--tueren", "0.15"], shake=.12, blende=0),
    "raus": k("feld", "morgen", ((14, -20, 1.6), (0, -2, 2.0), 30), ((12, -18, 1.6), (0, -2, 2.0), 30), ["--raus", "0.0"], blende=4),
    "abflug": k("feld", "morgen", ((-10, -30, 1.2), (0, 60, 20), 24), ((-10, -29, 1.3), (0, 80, 26), 24), ["--jets", "0.0", "--jet_z", "22"], blende=0),
    "tag": k("feld", "tag", ((40, -34, 2.2), (0, 0, 3), 30), ((36, -30, 2.2), (-4, 0, 3), 30), ["--faehrt"], blende=0),
    "innen": k("innen", "daemmerung", ((-14, .1, 1.6), (10, 0, 1.3), 22), ((-12.5, .1, 1.6), (10, 0, 1.3), 22), blende=2.0),
    "loop_innen": k("innen", "daemmerung", ((-14, .1, 1.6), (10, 0, 1.3), 22), ((-13.7, .12, 1.62), (10, 0, 1.3), 22), loop=3.0, blende=2.0),
    "innen_rauch": k("innen", "daemmerung", ((-12, .2, 1.5), (10, 0, 1.3), 22), ((-10, .2, 1.4), (10, 0, 1.3), 22), ["--rauch"], shake=.15, blende=0),
    "leer": k("innen", "morgen", ((-3.4, -.6, 1.9), (-4.65, 1.0, .65), 32), ((-3.9, -.4, 1.75), (-4.65, 1.0, .65), 32), ["--leer"], blende=1.6),
}

LICHT_ZU = {"tag": "tag", "raus": "morgen", "abflug": "morgen", "leer": "innen", "innen": "innen", "loop_innen": "innen",
            "innen_rauch": "innen", "licht": "nacht"}


def fertig(SHOTS, kopfzeile):
    """Kino-Modus für alle Einstellungen, passende Lichtstimmung für die Figuren, Kopfzeile."""
    Z.abschluss(SHOTS, kopfzeile)
    for s in SHOTS:
        s["kino"] = True
        s["licht"] = LICHT_ZU.get(s.get("anim", ""), "daemmerung")
        if s.get("anim", "").startswith(("jets", "tracer", "sturm", "tueren")):
            s["licht"] = "feuer" if s.get("anim") in ("tueren",) else s["licht"]
    # Nicht-Schleifen, die mehrmals getrennt vorkommen, bekommen je Vorkommen eine eigene Animation (Ereignisse starten jedes Mal neu)
    zaehl, prev, out = {}, None, {}
    for s in SHOTS:
        a = s.get("anim")
        if not a:
            prev = None; continue
        basis = a
        if "loop" not in ANIM[basis]:
            if prev != basis:
                zaehl[basis] = zaehl.get(basis, 0) + 1
            if zaehl[basis] > 1:
                s["anim"] = f"{basis}_{zaehl[basis]}"
        out[s["anim"]] = ANIM[basis]; prev = basis
    anim_shots = {i: s["anim"] for i, s in enumerate(SHOTS) if s.get("anim")}
    return out, anim_shots
