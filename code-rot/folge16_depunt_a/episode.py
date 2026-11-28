"""CODE ROT – Folge 16, Konzept A „Das Rätsel“: De Punt 1977.
Einstieg: das seltsamste Detail als Frage (Kampfjets über einem Zug). Spurensuche, Zwischenhaken, Auflösung in den letzten Sekunden.
Kein Roulette, keine Titelkarte, kein Schlussblock. Fakten: pipeline/depunt_gemein.py."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "pipeline"))
import depunt_gemein as D
from zweisprachig import S, fig, HALB, NAH

SPRACHE = "de"; STIMME, MODELL, STIMM_EINSTELLUNG = D.STIMME, D.MODELL, D.STIMM_EINSTELLUNG
ATMO = "atmo_nacht"; INTRO_VORLAUF = 0.04; FLUSS_STAERKE = 1.0; ATMO_DB, SFX_DB = -17, -9; UT_RUHIG = 1560
OHNE_SERIE = True; KALTSTART = None
BEFEHLE = []


def d(t):
    return t


SHOTS = [
    S(d("Warum fliegen sechs Kampfjets im *Tiefflug* über einen Zug?"), anim="jets", hookzeile="6 Kampfjets.|Über einem *Zug*.|Warum?", sfx="whoosh", ort="NIEDERLANDE"),
    S(d("Einen Zug, der seit fast drei Wochen auf einer *Wiese* steht."), anim="drohne", sfx="drone_hit"),
    S(d("Die Antwort ist verrückter, als du denkst."), figuren=[fig("du_seitenblick", NAH)], anim="loop_gras"),
    S(d("Drei Wochen vorher. Neun *Bewaffnete* ziehen die Notbremse."), anim="tag", sfx="impact"),
    S(d("Über fünfzig Fahrgäste sind jetzt *Geiseln*."), figuren=[fig("geisel_f_angst", HALB)], anim="loop_innen", sfx="heartbeat"),
    S(d("Die Fenster werden mit *Zeitungen* zugeklebt."), anim="fenster", sfx="tick"),
    S(d("Von draußen sieht niemand, wer wo sitzt."), anim="fenster"),
    S(d("Und das ist nicht mal das Seltsamste an diesem *Einsatz*."), figuren=[fig("du_seitenblick", HALB)], anim="loop_weit", sfx="drone_hit"),
    S(d("Die Forderung: 21 Gefangene frei. Und ein *Flugzeug*."), "svg:forderung", sprich=d("Die Forderung: einundzwanzig Gefangene frei. Und ein Flugzeug."), sfx="drone_hit"),
    S(d("Die Regierung verhandelt. Tag für Tag."), anim="nase"),
    S(d("Zwei schwangere Frauen dürfen gehen. Alle anderen *bleiben*."), figuren=[fig("geisel_m_angst", HALB)], anim="loop_innen"),
    S(d("Dann ist Schluss."), anim="licht", sfx="impact"),
    S(d("Die Regierung gibt den Befehl zum *Sturm*."), figuren=[fig("chef_entschlossen", HALB)], anim="loop_weit"),
    S(d("Du bist bei den *Mariniers*. Und du liegst im Gras."), figuren=[fig("du_entschlossen", NAH)], anim="loop_gras"),
    S(d("Vor dir: nur offenes Feld. Keine *Deckung*."), anim="gras", sfx="heartbeat"),
    S(d("Sehen sie euch kommen, sterben *Geiseln*."), figuren=[fig("chef_entschlossen", HALB, spricht=True)], anim="loop_weit", stimme="chef"),
    S(d("Und dann sagt dein Chef etwas Seltsames."), figuren=[fig("chef_seitenblick", HALB)], anim="loop_weit"),
    S(d("„Wenn die *Jets* kommen, lauft ihr.“"), figuren=[fig("chef_entschlossen_zeigen", NAH, aktion="zeigen_stoss")], anim="loop_weit", stimme="chef"),
    S(d("Welche Jets? Das hier ist kein *Krieg*."), figuren=[fig("du_angst", NAH)], anim="loop_gras"),
    S(d("Vier Uhr vierundfünfzig. Scharfschützen feuern auf die Abteile der *Kaper*."), anim="tracer", uhr="04:54", sfx="impact", blitz=True),
    S(d("Sekunden später: das lauteste Geräusch deines *Lebens*."), anim="jets2", sfx="whoosh"),
    S(d("Sechs Starfighter. Direkt über dem *Zug*."), anim="jets", sfx="impact"),
    S(d("Du *rennst*."), anim="sturm", sfx="impact"),
    S(d("An fünf Stellen gleichzeitig: *rein*."), anim="tueren", sfx="impact"),
    S(d("Über dir drehen die Jets ab. Und du verstehst immer noch nicht, *warum*."), figuren=[fig("du_angst", NAH)], anim="loop_gras"),
    S(d("Drei Minuten. Dann ist es *vorbei*."), anim="innen_rauch", sfx="heartbeat"),
    S(d("49 Geiseln kommen frei. Zwei *sterben*. Und sechs der neun Kaper."), anim="raus", sprich=d("Neunundvierzig Geiseln kommen frei. Zwei sterben. Und sechs der neun Kaper."), stille=True),
    S(d("Und die Jets? Haben keinen einzigen Schuss abgegeben."), anim="abflug"),
    S(d("Ihr Auftrag war nur: *Lärm*."), figuren=[fig("du_seitenblick", NAH)], anim="abflug"),
    S(d("So laut, dass im Zug niemand aufs *Feld* schaut."), anim="sturm"),
    S(d("Sondern nach *oben*."), anim="jets", sfx="impact"),
]
ANIM, ANIM_SHOTS = D.fertig(SHOTS, "CODE ROT · DE PUNT 1977")
TICKS_AUTO = True
