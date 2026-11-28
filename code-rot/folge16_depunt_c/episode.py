"""CODE ROT – Folge 16, Konzept C „Du entscheidest“: De Punt 1977 als Mitrate-Spiel.
Drei Entscheidungen mit A/B und Countdown, danach jeweils was wirklich passiert ist. Am Ende: „Wie viele hattest du richtig?“
Kommentar ohne Meinung (eine Zahl). Fakten: pipeline/depunt_gemein.py."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "pipeline"))
import depunt_gemein as D
from zweisprachig import S, fig, HALB, NAH

SPRACHE = "de"; STIMME, MODELL, STIMM_EINSTELLUNG = D.STIMME, D.MODELL, D.STIMM_EINSTELLUNG
ATMO = "atmo_nacht"; INTRO_VORLAUF = 0.04; FLUSS_STAERKE = 1.0; ATMO_DB, SFX_DB = -17, -9; UT_RUHIG = 1560
OHNE_SERIE = True; KALTSTART = None
BEFEHLE = []
CD = 2.6  # Sekunden Countdown zum Mitraten


def d(t):
    return t


W1 = dict(frage="Die Kaper drohen. Was tust du?", a="Sofort stürmen", b="Warten")
W2 = dict(frage="Wo stürmt ihr rein?", a="Eine Tür, alle hintereinander", b="Fünf Stellen gleichzeitig")
W3 = dict(frage="Vor dem Zug: offenes Feld. Wie kommt ihr ran?", a="Im Dunkeln kriechen", b="Mit Kampfjets")

SHOTS = [
    S(d("Drei Entscheidungen. Eine falsche, und *Geiseln* sterben."), anim="drohne", hookzeile="3 Entscheidungen.|1 falsche:|*Geiseln sterben*.", zaehler="WIE VIELE SCHAFFST DU?", sfx="impact"),
    S(d("Ein Zug in Holland. Neun Bewaffnete. Über fünfzig *Geiseln*."), anim="fenster", zaehler="DE PUNT · 1977"),
    S(d("Seit Tagen sitzen sie hinter zugeklebten *Fenstern*."), anim="fenster", zaehler="DE PUNT · 1977"),
    S(d("Spiel mit. Antworte im Kopf, bevor die Zeit *abläuft*."), figuren=[fig("du_seitenblick", NAH)], anim="loop_gras"),
    S(d("Du leitest den Einsatz. Merk dir deine *Antworten*."), figuren=[fig("du_entschlossen", NAH)], anim="loop_weit"),
    S(d("Entscheidung eins: Die Kaper drohen, Geiseln zu *töten*. Was tust du?"), anim="loop_innen", wahl=dict(W1, countdown=True), halte=CD, zaehler="ENTSCHEIDUNG 1 / 3", sfx="tick"),
    S(d("Richtig ist: *Warten*."), anim="loop_innen", wahl=dict(W1, richtig="b"), zaehler="ENTSCHEIDUNG 1 / 3", sfx="impact"),
    S(d("Fast drei Wochen lang wird verhandelt. Erst dann fällt der *Plan*."), anim="nase"),
    S(d("Zwei schwangere Frauen kommen in dieser Zeit *frei*."), figuren=[fig("geisel_f_erleichtert", HALB)], anim="loop_innen"),
    S(d("Entscheidung zwei: Wo stürmt ihr *rein*?"), anim="loop_weit", wahl=dict(W2, countdown=True), halte=CD, zaehler="ENTSCHEIDUNG 2 / 3", sfx="tick"),
    S(d("Antwort B. An fünf Stellen *gleichzeitig*."), anim="tueren", wahl=dict(W2, richtig="b"), zaehler="ENTSCHEIDUNG 2 / 3", sfx="impact"),
    S(d("Keiner im Zug soll wissen, wo es *anfängt*."), figuren=[fig("chef_entschlossen", HALB)], anim="loop_weit"),
    S(d("Fünf Teams. Fünf Türen. Im selben *Moment*."), anim="innen_rauch"),
    S(d("Jetzt die schwerste. Vor dem Zug liegt nur offenes Feld. Wie kommt ihr ungesehen *ran*?"), anim="loop_gras", wahl=dict(W3, countdown=True), halte=CD, zaehler="ENTSCHEIDUNG 3 / 3", sfx="tick"),
    S(d("Klingt verrückt. Aber es ist *B*."), anim="jets", wahl=dict(W3, richtig="b"), zaehler="ENTSCHEIDUNG 3 / 3", sfx="impact"),
    S(d("Vier Uhr vierundfünfzig. Sechs Starfighter donnern im Tiefflug über den *Zug*."), anim="jets2", uhr="04:54", sfx="whoosh"),
    S(d("Kein einziger Schuss aus der Luft. Nur *Lärm*."), anim="tracer"),
    S(d("Alle im Zug schauen nach oben. Und deine Leute *rennen*."), anim="sturm", sfx="impact"),
    S(d("Drei Minuten später: 49 Geiseln frei. Zwei *tot*."), anim="raus", sprich=d("Drei Minuten später: neunundvierzig Geiseln frei. Zwei tot."), stille=True),
    S(d("Sechs Kaper sterben. Drei werden *festgenommen*."), anim="raus"),
    S(d("Also: Wie viele hattest du *richtig*?"), figuren=[fig("du_seitenblick", NAH)], anim="abflug", zaehler="0 · 1 · 2 · 3 ?"),
]
ANIM, ANIM_SHOTS = D.fertig(SHOTS, "CODE ROT · DU ENTSCHEIDEST")
TICKS_AUTO = True
