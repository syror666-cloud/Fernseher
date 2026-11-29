"""CODE ROT – „Ein Schuss in die Luft“ (Vorbild @story_zeit__: realistische 3D-Welt, Kamera fliegt mit der Kugel, Wort-für-Wort-Untertitel).
Animation: pipeline/blender/scene_kugel.py (Stadt bei Nacht, Feuerwerk, Wolken, Kugel mit türkiser Spiralspur). Szene erfunden, Zahlen belegt:
- Ordog et al., „Spent bullets and their injuries: the result of firing weapons into the sky“, Journal of Trauma 1994; 37(6):1003–6 (PubMed 7996596):
  118 Patienten mit Verletzungen durch herabfallende Geschosse (King/Drew Medical Center, Los Angeles, ab 1985), 77 % am Kopf getroffen,
  Sterblichkeit 32 % (38 Tote); Kriterium: Opfer und Umstehende hören keinen Schuss.
- CDC MMWR 53(50), 24.12.2004: Puerto Rico, Silvester 2003/04: 19 Verletzte durch vermutliche Freudenschüsse, davon 1 Toter.
- Physik: Ein Geschoss steigt, wird langsamer, kehrt um und fällt zurück; senkrecht abgefeuert kommt es deutlich langsamer an als es abgefeuert wurde
  (Hatcher), schräg abgefeuert behält es mehr Geschwindigkeit. Im Video keine genauen Geschwindigkeitswerte."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "pipeline"))
import warum_gemein as W
from zweisprachig import S

SPRACHE = "de"; STIMME, MODELL, STIMM_EINSTELLUNG = W.STIMME, W.MODELL, W.STIMM_EINSTELLUNG
ATMO = "atmo_nacht"; INTRO_VORLAUF = 0.04; FLUSS_STAERKE = 1.0; ATMO_DB, SFX_DB = -18, -9; UT_RUHIG = 1560
OHNE_SERIE = True; KALTSTART = None
BEFEHLE = []
STIL = "story"  # fünfter Stil: realistische 3D-Kamerafahrt, weißes Wort-für-Wort mittig unten


def ku(phase, von, nach, shake=.04):
    d = W.k("kugel", "tag", von, nach, ["--phase", phase], shake=shake)
    d["szene"] = "kugel"; d["args"] = [x for x in d["args"] if x not in ("--ort", "--zeit", "kugel", "tag")]
    return d


ANIM_BASIS = {
    "dach": ku("pov", ((-1.6, 3.4, 29.4), (.4, 6.4, 30.9), 24), ((-1.3, 3.8, 29.5), (.4, 6.4, 31.1), 26)),
    "steigen": ku("steigen", ((7, -9, 3), (0, 0, -2), 22), ((4, -6, 1.5), (0, 0, 2), 20), shake=.06),
    "gipfel": ku("gipfel", ((5, -8, 1), (0, 0, 0), 24), ((3, -5, .5), (0, 0, 0), 30), shake=.01),
    "fallen": ku("fallen", ((5, -7, 4), (0, 0, -6), 20), ((3, -5, 3), (0, 0, -8), 18), shake=.08),
}
SHOTS = [
    S("Silvester. Mitternacht. Jemand schießt aus Freude in den *Himmel*.", anim="dach", hookzeile="Ein Schuss|in die *Luft*.", sfx="impact"),
    S("Die Kugel steigt. Über die Dächer. Durch das *Feuerwerk*.", anim="steigen", sfx="whoosh"),
    S("Hunderte Meter hoch. Dann wird sie *langsamer*.", anim="steigen"),
    S("Und bleibt für einen Moment fast *stehen*.", anim="gipfel", stille=True),
    S("Dann fällt sie zurück. Schneller und *schneller*.", anim="fallen", sfx="whoosh"),
    S("Irgendwo unter ihr feiern Menschen auf Straßen und *Balkonen*.", anim="fallen"),
    S("Und sie hören den Schuss nicht einmal.", anim="fallen", sfx="impact"),
    S("In Los Angeles wurden 118 Menschen von solchen Kugeln getroffen.", anim="gipfel",
      sprich="In Los Angeles wurden hundertachtzehn Menschen von solchen Kugeln getroffen."),
    S("Die meisten am *Kopf*.", anim="gipfel"),
    S("38 von ihnen *starben*.", anim="gipfel", sprich="Achtunddreißig von ihnen starben.", stille=True),
    S("In einer einzigen Silvesternacht in Puerto Rico: 19 Verletzte. Ein *Toter*.", anim="dach",
      sprich="In einer einzigen Silvesternacht in Puerto Rico: neunzehn Verletzte. Ein Toter."),
    S("Wer in die Luft schießt, weiß nie, wo seine Kugel *landet*.", anim="steigen"),
    S("Hättest du gedacht, dass das *tödlich* sein kann?", anim="fallen"),
]
for _s in SHOTS:
    _s["move"] = "statisch"
ANIM, ANIM_SHOTS = W.fertig(SHOTS, ANIM_BASIS, "", licht="nacht", kino=False)
for _s in SHOTS:
    _s["kopfzeile"] = ""
TICKS_AUTO = True
