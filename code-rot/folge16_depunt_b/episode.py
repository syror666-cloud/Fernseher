"""CODE ROT – Folge 16, Konzept B „Eine Nacht“: De Punt 1977, erzählt wie die Referenz.
Ein Ort, eine Nacht, zwei Kameraden mit Namen, Einsatzuhr, Regel-Box, falsche Erleichterung, Wendung mit dem Gegenstand aus dem Setup
(Zeitungen vor den Fenstern). Keine Zahlenkarten, kein Datum bis zum Schluss: „Das ist wirklich passiert.“ Fakten: pipeline/depunt_gemein.py.
Dramatisiert: Namen der Kameraden, Dialoge, Gefühle; die Abläufe sind belegt."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "pipeline"))
import depunt_gemein as D
from zweisprachig import S, fig, HALB, NAH

SPRACHE = "de"; STIMME, MODELL, STIMM_EINSTELLUNG = D.STIMME, D.MODELL, D.STIMM_EINSTELLUNG
ATMO = "atmo_nacht"; INTRO_VORLAUF = 0.04; FLUSS_STAERKE = 1.0; ATMO_DB, SFX_DB = -17, -9; UT_RUHIG = 1560
OHNE_SERIE = True; KALTSTART = None
BEFEHLE_KOPF = "Einsatzregeln"
BEFEHLE = ["1 · Keiner bewegt sich vor dem Signal", "2 · Wer sich ergibt, wird nicht beschossen", "!3 · In drei Minuten ist es vorbei"]


def d(t):
    return t


SHOTS = [
    S(d("Du liegst im nassen Gras. Seit *Stunden*."), figuren=[fig("du_angst", NAH)], anim="loop_gras", uhr="04:12", hookzeile="Du hast|*3 Minuten*.", sfx="heartbeat"),
    S(d("Vor dir steht ein Zug. Seit zwanzig *Tagen*."), anim="weit", uhr="04:12"),
    S(d("Darin: über fünfzig Geiseln. Und neun *Bewaffnete*."), anim="fenster", uhr="04:13", sfx="drone_hit"),
    S(d("Kurz vor fünf ist die Nacht am kältesten. Deine Hände *zittern*."), figuren=[fig("du_seitenblick", NAH)], anim="loop_gras", uhr="04:13"),
    S(d("Neben dir liegt Jan. Er flüstert:"), figuren=[fig("kollege_seitenblick", NAH)], anim="loop_gras", uhr="04:14"),
    S(d("„Die Fenster sind zugeklebt. Mit *Zeitungen*.“"), figuren=[fig("kollege_angst", NAH, spricht=True)], anim="loop_gras", stimme="jung", uhr="04:14"),
    S(d("„Wir sehen nicht, wer wo *sitzt*.“"), anim="fenster", stimme="jung", uhr="04:14"),
    S(d("Dein Gruppenführer kriecht heran. Drei *Regeln*."), figuren=[fig("chef_entschlossen", HALB)], anim="loop_weit", regeln=0, uhr="04:20"),
    S(d("Keiner bewegt sich vor dem *Signal*."), figuren=[fig("chef_entschlossen_zeigen", HALB, aktion="zeigen_stoss", spricht=True)], anim="loop_weit", regeln=1, stimme="chef"),
    S(d("Wer sich ergibt, wird nicht *beschossen*."), figuren=[fig("chef_entschlossen", NAH, spricht=True)], anim="loop_weit", regeln=2, stimme="chef"),
    S(d("In drei Minuten ist es *vorbei*."), figuren=[fig("chef_entschlossen_zeigen", NAH, aktion="zeigen_stoss", spricht=True)], anim="loop_weit", regeln=3, stimme="chef", sfx="impact"),
    S(d("Welches Signal? Das sagt er *nicht*."), figuren=[fig("du_seitenblick", NAH)], anim="loop_gras", uhr="04:31"),
    S(d("Jan flüstert: „Und wenn sie uns *sehen*?“"), figuren=[fig("kollege_angst", NAH, spricht=True)], anim="loop_gras", stimme="jung", uhr="04:33"),
    S(d("Keiner antwortet."), figuren=[fig("du_angst", NAH)], anim="loop_gras", uhr="04:33"),
    S(d("Im Zug geht ein Licht an. Und wieder *aus*."), anim="licht", uhr="04:40", sfx="tick"),
    S(d("Jan hört auf zu *atmen*."), figuren=[fig("kollege_angst", NAH)], anim="loop_gras", uhr="04:41", sfx="heartbeat"),
    S(d("Wieder Stille. Nur irgendwo ein *Vogel*."), anim="weit", uhr="04:50"),
    S(d("Dann knallt es. Von hinten. *Scharfschützen*."), anim="tracer", uhr="04:54", sfx="impact", blitz=True),
    S(d("Sie schießen auf die Abteile, in denen die Kaper *schlafen*."), anim="tracer", uhr="04:54"),
    S(d("Und über dir: ein *Brüllen*, das den Boden zittern lässt."), anim="jets", uhr="04:54", sfx="whoosh"),
    S(d("Sechs Kampfjets. So tief, dass du dich *duckst*."), anim="jets2", uhr="04:54", sfx="impact"),
    S(d("Das ist das *Signal*."), figuren=[fig("du_entschlossen", NAH)], anim="loop_gras", uhr="04:54", sfx="impact"),
    S(d("Du rennst. Über das offene *Feld*."), anim="sturm", uhr="04:55"),
    S(d("Fünf Teams. Fünf Türen. *Gleichzeitig*."), anim="tueren", uhr="04:55", sfx="impact"),
    S(d("Es knallt an allen Türen im selben Moment. Du bist *drin*."), anim="innen_rauch", uhr="04:55"),
    S(d("Rauch. Schreie. „*Runter*! Alle runter!“"), anim="innen_rauch", uhr="04:56", sfx="impact"),
    S(d("Ein Kaper hebt die Hände. Regel *zwei*."), figuren=[fig("du_waffe", HALB)], anim="innen_rauch", uhr="04:56", regeln=2),
    S(d("Drei Minuten. Es ist *vorbei*."), anim="raus", uhr="04:57", sfx="heartbeat"),
    S(d("Die Geiseln stolpern raus. Ins erste *Licht*."), anim="raus", uhr="05:03"),
    S(d("Du zählst mit. 47. 48. *49*."), figuren=[fig("du_erleichtert", NAH)], anim="raus", sprich=d("Du zählst mit. Siebenundvierzig. Achtundvierzig. Neunundvierzig."), uhr="05:05"),
    S(d("Jan grinst. *Geschafft*."), figuren=[fig("kollege_erleichtert", NAH)], anim="raus", uhr="05:06"),
    S(d("Aber zwei kommen nicht *raus*."), figuren=[fig("du_angst", NAH)], anim="raus", uhr="05:06", sfx="drone_hit", stille=True),
    S(d("Eine Frau hatte dort geschlafen, wo vorher ein Kaper *Wache* hielt."), anim="leer"),
    S(d("Hinter *Zeitungen*. Wo niemand reinsehen konnte."), anim="leer"),
    S(d("Das ist wirklich passiert. De Punt, Niederlande. 11. Juni *1977*."), anim="drohne", sprich=d("Das ist wirklich passiert. De Punt, Niederlande. Elfter Juni neunzehnhundertsiebenundsiebzig.")),
]
ANIM, ANIM_SHOTS = D.fertig(SHOTS, "CODE ROT · EINE NACHT")
TICKS_AUTO = True
