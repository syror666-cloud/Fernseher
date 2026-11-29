"""CODE ROT – „Dein Leben als jeder Rang bei der Bundespolizei – bis zur GSG 9“ (Format nach @dr.artstyle, FYP 29.11.2026).
Animation: Spiel-Oberfläche (pipeline/svg_karten.py: Level-Karte + Rangleiter mit „DU“-Marker), 2D-Figuren nur bei der GSG 9.
Schnitt: Level für Level, jede Stufe ein Zwischenhaken, Schluss „UND DU?“.
Fakten:
- Amtsbezeichnungen/Besoldungsgruppen: BPolLV Anlage 1 (gesetze-im-internet.de/bpollv_2011/anlage_1.html): A7 Polizeimeister, A8 Polizeiobermeister,
  A9 Polizeihauptmeister / Polizeikommissar (Eingangsamt gehobener Dienst), A13 Polizeirat (Eingangsamt höherer Dienst), A16 Leitender Polizeidirektor.
- Grundgehalt Bund 2026 (oeffentlicher-dienst.info, Tabelle „Beamte Bund 2026 nach Rdschr. BMI vom 03.09.2025“, Anwendung seit 01.05.2026):
  A7 Stufe 1 3.766,04 €; A9 Stufe 8 5.442,40 €; A13 Stufe 1 6.411,88 €; A16 Stufe 8 11.075,86 € (brutto, ohne Zulagen).
- Voraussetzungen Bundespolizei (komm-zur-bundespolizei.de): mittlerer Dienst 16–27 Jahre, zweieinhalbjährige Ausbildung, Realschulabschluss,
  Schwimmabzeichen Bronze, nicht vorbestraft; gehobener Dienst: dreijähriger Studiengang.
- GSG 9 (komm-zur-bundespolizei.de/gsg9-der-bundespolizei): Laufbahnausbildung mittlerer oder gehobener Dienst, Eignungsauswahlverfahren bestehen,
  zehnmonatige Basis- und Spezialausbildung; „körperlich und geistig absolut fit“."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "pipeline"))
import warum_gemein as W
from zweisprachig import S, fig, HALB, NAH

SPRACHE = "de"; STIMME, MODELL, STIMM_EINSTELLUNG = W.STIMME, W.MODELL, W.STIMM_EINSTELLUNG
ATMO = "atmo_nacht"; INTRO_VORLAUF = 0.04; FLUSS_STAERKE = 1.0; ATMO_DB, SFX_DB = -24, -9; UT_RUHIG = 1560
OHNE_SERIE = True; KALTSTART = None
BEFEHLE = []
UNTEN = dict(x=520, y=980, w=560)  # Figur rechts unten neben der Leiter


def L(n, text, **kw):
    return S(text, f"svg:rang_{n}", move=kw.pop("move", "zoom_in"), sfx=kw.pop("sfx", "tick"), **kw)


SHOTS = [
    S("Dein Leben als jeder Rang bei der Bundespolizei. Bis zur *GSG 9*.", "svg:rang_titel", move="zoom_schnell", sfx="whoosh",
      sprich="Dein Leben als jeder Rang bei der Bundespolizei. Bis zur G S G neun."),
    L(1, "Level eins: der *Bewerber*. Du bist mindestens sechzehn.", sfx="impact"),
    L(1, "Du brauchst einen Realschulabschluss. Das Schwimmabzeichen in Bronze. Und keine *Vorstrafen*."),
    L(2, "Level zwei: *Anwärter*. Zweieinhalb Jahre Ausbildung.", sfx="impact"),
    L(3, "Level drei: *Polizeimeister*. Besoldungsgruppe A7.", sprich="Level drei: Polizeimeister. Besoldungsgruppe A sieben.", sfx="impact"),
    L(3, "Rund 3.770 Euro Grundgehalt. Brutto, zum *Start*.", sprich="Rund dreitausendsiebenhundertsiebzig Euro Grundgehalt. Brutto, zum Start."),
    L(3, "Du arbeitest an Bahnhöfen, Flughäfen und an der *Grenze*."),
    L(4, "Level vier: *Polizeiobermeister*. A8.", sprich="Level vier: Polizeiobermeister. A acht.", sfx="impact"),
    L(5, "Level fünf: *Polizeihauptmeister*. A9. Bis zu rund 5.440 Euro.", sprich="Level fünf: Polizeihauptmeister. A neun. Bis zu rund fünftausendvierhundertvierzig Euro.", sfx="impact"),
    L(5, "Und jetzt kommt der große Schritt. Die *GSG 9*.", sprich="Und jetzt kommt der große Schritt. Die G S G neun.", sfx="drone_hit"),
    L(6, "Erst das Auswahlverfahren. Weiter kommt nur, wer körperlich und geistig absolut *fit* ist.",
      figuren=[fig("du_entschlossen", UNTEN)]),
    L(6, "Dann zehn Monate Basis- und *Spezialausbildung*.", figuren=[fig("du_neutral", UNTEN)]),
    L(6, "Level sechs: *GSG 9*. Die Antiterroreinheit der Bundespolizei.", sprich="Level sechs: G S G neun. Die Antiterroreinheit der Bundespolizei.",
      figuren=[fig("kollege_entschlossen", UNTEN)], sfx="impact"),
    L(7, "Und wer führt? Level sieben: *Polizeikommissar*. Gehobener Dienst, nach drei Jahren Studium.", sfx="impact"),
    L(8, "Level acht: *Polizeirat*. Höherer Dienst. Rund 6.410 Euro zum Start.", sprich="Level acht: Polizeirat. Höherer Dienst. Rund sechstausendvierhundertzehn Euro zum Start.", sfx="impact"),
    L(9, "Level neun: *Leitender* Polizeidirektor. A16. Bis zu rund 11.080 Euro.",
      sprich="Level neun: Leitender Polizeidirektor. A sechzehn. Bis zu rund elftausendachtzig Euro.", sfx="impact"),
    S("Und du? Auf welchem *Level* würdest du aufhören?", "svg:rang_ende", move="zoom_in", sfx="whoosh", zaehler="SCHREIB DEIN LEVEL 👇"),
]
import zweisprachig as Z
Z.abschluss(SHOTS, "CODE ROT · DEIN LEBEN ALS")
for s in SHOTS:
    s["kino"] = False; s["licht"] = "nacht"; s["ohne_vignette"] = True
ANIM, ANIM_SHOTS = {}, {}
TICKS_AUTO = True
