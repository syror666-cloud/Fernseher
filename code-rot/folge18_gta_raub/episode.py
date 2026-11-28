"""CODE ROT „Warum …?“ / GTA 6 gegen die Wirklichkeit #1: Was kostet dich ein Juwelier-Überfall wie in GTA 6 in Deutschland?
Trend: GTA 6 erschienen am 19.11.2026 (Feed voll davon). Keine Spielaufnahmen, keine Aussagen über konkrete Spielinhalte; nur eigene 3D-Bilder.
Fakten (gesetze-im-internet.de):
- § 250 Abs. 1 Nr. 1 a StGB: Waffe bei sich führen -> Freiheitsstrafe nicht unter drei Jahren.
- § 250 Abs. 2 Nr. 1 StGB: Waffe verwenden -> nicht unter fünf Jahren.
- Ungeladene Pistole als Drohmittel: nicht Abs. 2 Nr. 1, aber Abs. 1 Nr. 1 b -> nicht unter drei Jahren (BGH, u. a. Fundstellen hrr-strafrecht).
- § 315d Abs. 1 Nr. 3 StGB „Alleinrennen“: erfasst auch Polizeiflucht (BGH 4 StR 142/20 vom 24.03.2021; 4 StR 225/20); Strafrahmen bis zu zwei Jahre.
- § 73, § 73c StGB: Einziehung des Erlangten bzw. eines Geldbetrags in Höhe seines Werts (auch wenn ausgegeben)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "pipeline"))
import warum_gemein as W
from zweisprachig import S

SPRACHE = "de"; STIMME, MODELL, STIMM_EINSTELLUNG = W.STIMME, W.MODELL, W.STIMM_EINSTELLUNG
ATMO = "atmo_nacht"; INTRO_VORLAUF = 0.04; FLUSS_STAERKE = 1.0; ATMO_DB, SFX_DB = -20, -9; UT_RUHIG = 1560
OHNE_SERIE = True; KALTSTART = None
BEFEHLE = []
k = W.k
ANIM_BASIS = {
    "juw_hook": k("juwelier", "nacht", ((-1, -16, 1.4), (0, 12, 2.6), 24), ((-.5, -6, 1.6), (0, 12, 2.4), 28), ["--polizei", "0.35"], shake=.05),
    "juw_weit": k("juwelier", "nacht", ((-22, -18, 3.5), (0, 10, 3), 24), ((-18, -16, 3.2), (0, 10, 3), 24)),
    "vitrine": k("juwelier", "nacht", ((-2.2, 9.6, 2.3), (0, 13, 1.8), 40), ((1.8, 9.6, 2.2), (0, 13, 1.8), 44), blende=2.2),
    "flucht": k("juwelier", "nacht", ((30, -6, 1.0), (0, 2, 1), 22), ((24, -5, 1.0), (0, 2, 1), 22), ["--polizei", "0.0"], shake=.08),
    "paragraf": W.studio("paragraf", ((10, -3.5, 3.4), (0, 0, 2.6), 38), ((9, -2.5, 3.1), (0, 0, 2.6), 40), ["--dreh", "28"]),
    "paragraf315": W.studio("paragraf", ((10, -3.5, 3.4), (0, 0, 2.6), 38), ((9, -2.5, 3.1), (0, 0, 2.6), 40), ["--dreh", "-28", "--zahl", "315d"]),
    "paragraf73": W.studio("paragraf", ((10, -3.5, 3.4), (0, 0, 2.6), 38), ((9, -2.5, 3.1), (0, 0, 2.6), 40), ["--dreh", "28", "--zahl", "73c"]),
    "zelle": k("zelle", "tag", ((1.4, -1.7, 1.8), (-1.2, 1.5, 1.2), 18), ((1.0, -1.2, 1.6), (-1.2, 1.5, 1.1), 20), shake=.01),
    "zelle_fenster": k("zelle", "tag", ((-.6, -1.6, 1.0), (0, 1.9, 2.5), 20), ((-.3, -1.0, 1.1), (0, 1.9, 2.5), 24), blende=2.0),
}
SHOTS = [
    S("Ein Juwelier-Überfall wie in GTA 6. Was kostet dich das in *echt*?", anim="juw_hook", hookzeile="GTA 6 Überfall|in *echt*?", sfx="whoosh",
      sprich="Ein Juwelier-Überfall wie in G T A sechs. Was kostet dich das in echt?"),
    S("Im Spiel gibt's dafür ein paar *Sterne*.", anim="juw_weit"),
    S("In Deutschland ist das schwerer Raub. Paragraf 250.", anim="paragraf", sprich="In Deutschland ist das schwerer Raub. Paragraf zweihundertfünfzig.", zaehler="§ 250 STGB", sfx="impact"),
    S("Hast du eine Waffe nur dabei: mindestens drei Jahre *Gefängnis*.", anim="zelle", zaehler="MIN. 3 JAHRE"),
    S("Benutzt du sie: mindestens fünf *Jahre*.", anim="zelle_fenster", zaehler="MIN. 5 JAHRE", sfx="impact"),
    S("Selbst mit einer ungeladenen Pistole: mindestens *drei*.", anim="vitrine", zaehler="MIN. 3 JAHRE"),
    S("Dann die Flucht. Vollgas vor der *Polizei*.", anim="flucht", sfx="whoosh"),
    S("Das zählt als verbotenes Autorennen. Gegen dich *selbst*.", anim="paragraf315", zaehler="§ 315D STGB"),
    S("Dafür allein: bis zu zwei *Jahre*.", anim="paragraf315", zaehler="BIS 2 JAHRE"),
    S("Und die Beute? Wird eingezogen. Auch das, was du schon *ausgegeben* hast.", anim="paragraf73", zaehler="§ 73C STGB"),
    S("Im Spiel startest du einfach *neu*.", anim="juw_weit"),
    S("In echt sitzt du *Jahre*.", anim="zelle", stille=True),
    S("Welche GTA-Mission sollen wir als Nächstes *prüfen*?", anim="juw_hook", sprich="Welche G T A Mission sollen wir als Nächstes prüfen?", zaehler="SCHREIB'S IN DIE KOMMENTARE"),
]
ANIM, ANIM_SHOTS = W.fertig(SHOTS, ANIM_BASIS, "CODE ROT · GTA VS. ECHT", licht="nacht")
TICKS_AUTO = True
