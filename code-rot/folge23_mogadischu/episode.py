"""CODE ROT – „Warum …?“-Rätsel nach Konzept A (bestes Video: Folge 16 A): Warum zündeten Soldaten ein Feuer vor einem entführten Flugzeug an?
Mogadischu, 18.10.1977 (Neuauflage von Folge 1 in der A-Dramaturgie). Animation: Kino-3D (scene_rollfeld/scene_kabine aus Folge 1, EEVEE) + 2D-Figuren.
Schnitt: Frage zuerst, Spurensuche mit Zwischenhaken, Auflösung erst am Ende, keine Jahreszahl im Einstieg.
Fakten:
- 13.10.1977 Entführung der Lufthansa „Landshut“ (Palma–Frankfurt), etwa 30 min nach dem Start über Südfrankreich (en.wikipedia Lufthansa Flight 181);
  Stationen Rom, Larnaka, Dubai, Aden, Mogadischu; fünf Tage (13.–18.10.) (de/en.wikipedia).
- Kapitän Jürgen Schumann in Aden vom Anführer erschossen (de.wikipedia).
- Forderungen: Freilassung von elf RAF-Gefangenen (u. a. Baader, Ensslin) und 15 Mio. US-Dollar (Bundesarchiv; de.wikipedia; esut.de).
- Regierung täuschte Nachgeben vor („Zum Schein“, esut.de).
- „23.50 Uhr: Die somalischen Soldaten entzünden das Ablenkungsfeuer“, „einige hundert Meter vor dem Cockpit“ (esut.de, „43 Jahre Operation Feuerzauber“);
  Anführer Mahmud im Cockpit getroffen (esut.de); laut en.wikipedia lockte die Ablenkung den Anführer und einen weiteren Entführer ins Cockpit.
- Leitern an vier Türen und den Notausstiegen hinter den Tragflächen (esut.de); Codewort „Feuerzauber“, Zugriff 0:05 Uhr MEZ, Erfolgsmeldung 0:12 (esut.de; de.wikipedia).
- Sieben Minuten; alle 86 Geiseln befreit; drei der vier Entführer getötet (Bundesarchiv; esut.de).
- GSG 9 nach dem Olympia-Attentat 1972 gegründet (en.wikipedia), damals „nahezu unbekannt“ (de.wikipedia)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "pipeline"))
import warum_gemein as W
from zweisprachig import S, fig, HALB, NAH

SPRACHE = "de"; STIMME, MODELL, STIMM_EINSTELLUNG = W.STIMME, W.MODELL, W.STIMM_EINSTELLUNG
ATMO = "atmo_nacht"; INTRO_VORLAUF = 0.04; FLUSS_STAERKE = 1.0; ATMO_DB, SFX_DB = -17, -9; UT_RUHIG = 1560
OHNE_SERIE = True; KALTSTART = None
BEFEHLE = []

R = lambda args, keys, **kw: dict(szene="rollfeld", args=["--engine", "eevee", *args], keys=keys, **kw)
K = lambda licht, keys, **kw: dict(szene="kabine", args=["--engine", "eevee", "--licht", licht], keys=keys, **kw)
ANIM_BASIS = {  # Kamerafahrten aus Folge 1 (folge01_gsg9/episode.py), Feuer jetzt ab Bild 1
    "nase_feuer": R(["--fire", "1", "--leiter"], [(0, (44, -18, 1.3), (18, 0, 3), 26), (1, (36, -12, 1.7), (20, -1, 2.5), 26)], shake=.05),
    "drohne_anflug": R(["--fire", "0"], [(0, (-70, -80, 70), (0, 0, 0), 28), (1, (-40, -52, 38), (4, 0, 2), 30)]),
    "loop_boden": R(["--fire", "0"], [(0, (-4, -25, 0.6), (4, 0, 3.6), 28), (1, (-3.4, -24.7, 0.68), (4.5, 0, 3.6), 28)], loop=4.0, shake=0.12),
    "fenster_fahrt": R(["--fire", "0"], [(0, (8, -8.5, 3.1), (0, -1.9, 3.5), 30), (1, (3, -8.0, 3.2), (-5, -1.9, 3.5), 30)]),
    "kab_dunkel": K("dunkel", [(0, (-12, 0, 1.5), (5, 0, 1.2), 22), (1, (-8, 0, 1.45), (5, 0, 1.2), 22)]),
    "kab_hinten": K("dunkel", [(0, (6, 0, 1.5), (-10, 0, 1.2), 22), (1, (2, 0, 1.4), (-10, 0, 1.1), 22)]),
    "boden_push": R(["--fire", "0"], [(0, (-16, -36, 1.3), (6, 0, 4), 24), (1, (-11, -29, 1.5), (7, 0, 4.5), 24)]),
    "drohne_feuer": R(["--fire", "1", "--leiter"], [(0, (-30, -60, 50), (8, 0, 0), 28), (1, (-15, -48, 38), (12, 0, 0), 28)]),
    "leiter_kran": R(["--fire", "1", "--leiter"], [(0.0, (-10, -16, 0.8), (-1.5, -3, 2.2), 22), (0.55, (-5, -8, 1.6), (-1.2, -2.5, 3.3), 22),
                                                 (1.0, (-3.5, -6.0, 2.4), (-1.2, -1.9, 3.6), 22)]),
    "kab_zugriff": K("zugriff", [(0, (-2.5, 0, 1.6), (8, 0, 1.3), 22), (1, (1, 0, 1.55), (8, 0, 1.3), 22)], shake=.25),
    "rutsche": R(["--fire", "0.3", "--offen", "--rutsche", "--leiter"], [(0, (-30, -26, 1.6), (2, 0, 2.5), 26), (1, (-22, -20, 1.8), (2, 0, 2.5), 26)]),
    "boden_feuer": R(["--fire", "1", "--leiter"], [(0, (-10, -30, 1.1), (9, 0, 5), 24), (1, (-7, -26, 1.0), (10, 0, 4.5), 26)], shake=.08),
}
TIEF = dict(x=40, y=700, w=1000)
SHOTS = [
    S("Warum zünden Soldaten mitten in der Nacht ein Feuer vor einem entführten *Flugzeug* an?", anim="nase_feuer",
      hookzeile="Warum ein *Feuer*|vor dem|Flugzeug?", sfx="whoosh"),
    S("Ein Flugzeug mit 86 Geiseln. Seit fünf Tagen in der Hand von vier *Entführern*.", anim="drohne_anflug", sprich="Ein Flugzeug mit sechsundachtzig Geiseln. Seit fünf Tagen in der Hand von vier Entführern.", sfx="drone_hit"),
    S("Die Antwort ist genialer, als du *denkst*.", figuren=[fig("du_neutral", TIEF)], anim="loop_boden"),
    S("Fünf Tage vorher. Kurz nach dem Start wird die Lufthansa-Maschine *gekapert*.", anim="kab_dunkel", sfx="impact"),
    S("Rom. Zypern. Dubai. Aden. Fünf Tage *Irrflug*.", anim="fenster_fahrt"),
    S("In Aden erschießen die Entführer den Kapitän. Jürgen *Schumann*.", anim="kab_hinten", stille=True),
    S("Die Forderung: elf RAF-Gefangene frei. Und fünfzehn Millionen *Dollar*.", anim="kab_dunkel", sfx="drone_hit"),
    S("Dann landen sie in Mogadischu. Und eine Einheit, die kaum jemand kennt, fliegt *hinterher*.", anim="boden_push"),
    S("Die GSG 9. Gegründet nach dem Olympia-Attentat von *München*.", figuren=[fig("kollege_entschlossen", HALB)], anim="loop_boden",
      sprich="Die G S G neun. Gegründet nach dem Olympia-Attentat von München."),
    S("Das Problem: Die Entführer sitzen am Fenster. Jeder, der sich nähert, wird *gesehen*.", figuren=[fig("du_angst", TIEF)], anim="loop_boden", sfx="heartbeat"),
    S("Die Regierung tut so, als würde sie *nachgeben*.", figuren=[fig("truppfuehrer_seitenblick", HALB)], anim="loop_boden"),
    S("23:50 Uhr. Somalische Soldaten zünden ein Feuer an. Ein paar hundert Meter vor dem *Cockpit*.", anim="nase_feuer", uhr="23:50",
      sprich="Dreiundzwanzig Uhr fünfzig. Somalische Soldaten zünden ein Feuer an. Ein paar hundert Meter vor dem Cockpit.", sfx="whoosh"),
    S("Und der Anführer? Geht ins Cockpit. Und schaut nach *vorn*.", anim="drohne_feuer", uhr="23:58"),
    S("Hinten, im toten Winkel, legen Männer Leitern an. An Türen und *Notausstiege*.", anim="leiter_kran", uhr="00:03", sfx="tick"),
    S("Null Uhr fünf. Das Codewort: *Feuerzauber*.", figuren=[fig("truppfuehrer_entschlossen_zeigen", NAH, aktion="zeigen_stoss")], anim="leiter_kran", uhr="00:05", sfx="impact"),
    S("Sie stürmen an allen Türen *gleichzeitig*.", anim="kab_zugriff", uhr="00:05", sfx="impact", blitz=True),
    S("Sieben Minuten später: alle 86 Geiseln *frei*.", anim="rutsche", uhr="00:12", sprich="Sieben Minuten später: alle sechsundachtzig Geiseln frei."),
    S("Drei der vier Entführer sind *tot*.", anim="rutsche", stille=True),
    S("Das Feuer war nie die Gefahr. Es war die *Ablenkung*.", anim="boden_feuer"),
    S("Damit alle nach vorne schauen. Und keiner nach *hinten*.", figuren=[fig("du_entschlossen", TIEF)], anim="boden_feuer", sfx="impact"),
]
ANIM, ANIM_SHOTS = W.fertig(SHOTS, ANIM_BASIS, "CODE ROT · WARUM?", licht="nacht", kino=True)
TICKS_AUTO = True
