"""CODE ROT – Survival: „Du bist Geisel. Diese Regeln retten dein Leben.“ (Format nach @creepydillemas / Stickman Survival, FYP 29.11.2026)
Animation: flacher 2D-Cartoon (pipeline/svg_karten.py survival: Bank, Boden-POV, Tür mit Blaulicht) + Figuren, Uhr-HUD läuft mit.
Schnitt: POV „du“, großes Gesicht im ersten Bild, Regel für Regel mit Zähler, Zeitsprünge über die Uhr. Szenario ist erfunden, die Regeln nicht:
Quelle aller Regeln: EuNAT (European Network of Advisory Teams), Broschüre „Strategien für Prävention und Bewältigung – Entführung, Geiselnahme,
Erpressung, Anschläge“ (Europol-Server, erstellt BKA, 2017), Kapitel „Der Überfall“ S. 28, „Umgang mit den Tätern“ S. 29, „Die Verhandlungen“ S. 30,
„Ihre Rolle als Zeuge“ S. 33, „Freilassung, Befreiung oder Flucht“ S. 34. Wörtlich u. a.: „Die größte Gefährdung besteht zu Beginn“, „befolgen Sie alle
Anweisungen der Täter“, „machen Sie keine hektischen Bewegungen, fragen Sie erst“, „diskutieren Sie nicht; suchen Sie keinen direkten Blickkontakt“,
„Ihre einzige Aufgabe ist, zu überleben!“, „Mit der Dauer der Entführung sinkt die Gefahr“, „Äußern Sie sich politisch neutral“, „Verhandeln Sie nicht
mit den Tätern“, „Prägen Sie sich möglichst viele Details ein“ / „Geben Sie daher nicht zu erkennen …“, „Bei einer Befreiungsaktion leisten Sie den
Anweisungen der Sicherheitskräfte unbedingt genau Folge, auch wenn Sie zunächst nicht als Entführter erkannt werden“, „Fluchtversuch nur …
wenn das Gelingen absolut sicher erscheint“."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "pipeline"))
import warum_gemein as W
import zweisprachig as Z
from zweisprachig import S, fig, HALB, NAH

SPRACHE = "de"; STIMME, MODELL, STIMM_EINSTELLUNG = W.STIMME, W.MODELL, W.STIMM_EINSTELLUNG
ATMO = "atmo_nacht"; INTRO_VORLAUF = 0.04; FLUSS_STAERKE = 1.0; ATMO_DB, SFX_DB = -20, -9; UT_RUHIG = 1560
OHNE_SERIE = True; KALTSTART = None
BEFEHLE = []
GANZ_L = dict(x=-60, y=700, w=700); GANZ_R = dict(x=420, y=720, w=700)

SHOTS = [
    S("Du stehst in einer Bank. Plötzlich: zwei Männer mit *Masken*.", "svg:bank_1014", [fig("taeter_nah", NAH)], move="zoom_schnell",
      hookzeile="Du bist|*Geisel*.|Was jetzt?", uhr="10:14", sfx="impact"),
    S("Die ersten Minuten sind die *gefährlichsten*.", "svg:bank_1014", [fig("geisel_m_schock", NAH)], uhr="10:14", zaehler="REGEL 1"),
    S("Die Täter sind jetzt extrem angespannt. Also: Bleib ruhig. Befolge alle *Anweisungen*.", "svg:bank_1014",
      [fig("taeter_waffe", GANZ_R), fig("geisel_m_angst_ganz", GANZ_L)], uhr="10:15", zaehler="REGEL 1"),
    S("Regel zwei: Keine hektischen Bewegungen. Willst du dich bewegen? Frag *vorher*.", "svg:boden", [fig("geisel_m_angst", NAH)], uhr="10:16", zaehler="REGEL 2", sfx="tick"),
    S("Regel drei: Nicht diskutieren. Und keinen direkten *Blickkontakt*.", "svg:bank_1014", [fig("taeter_nah", HALB)], uhr="10:18", zaehler="REGEL 3", sfx="tick"),
    S("Deine einzige Aufgabe ist jetzt: *überleben*.", "svg:boden", [fig("geisel_m_angst", NAH)], uhr="10:20", stille=True),
    S("Eine Stunde später. Je länger es dauert, desto *sicherer* wird es für dich.", "svg:bank_1140", [fig("geisel_f_angst_ganz", GANZ_L), fig("geisel_m_angst_ganz", GANZ_R)], uhr="11:40", sfx="heartbeat"),
    S("Regel vier: Zeig, dass du ein Mensch bist. Familie, Hobbys. Aber keine *Politik*.", "svg:bank_1140", [fig("geisel_m_angst", NAH)], uhr="11:52", zaehler="REGEL 4", sfx="tick"),
    S("Regel fünf: Verhandle nicht selbst. Das machen *andere*.", "svg:bank_1140", [fig("taeter_waffe", HALB)], uhr="12:30", zaehler="REGEL 5", sfx="tick"),
    S("Regel sechs: Merk dir alles. Stimmen, Waffen, Geräusche. Aber zeig es *nicht*.", "svg:bank_1140", [fig("geisel_m_schock", NAH)], uhr="13:10", zaehler="REGEL 6", sfx="tick"),
    S("Dann fliegt die Tür *auf*.", "svg:tuer", move="zoom_schnell", uhr="14:02", sfx="impact", blitz=True),
    S("Regel sieben: Befolge jetzt genau die Anweisungen der *Polizei*.", "svg:tuer", uhr="14:02", zaehler="REGEL 7"),
    S("Auch wenn sie dich zuerst nicht als Geisel erkennen. Keine hektischen *Bewegungen*.", "svg:boden", [fig("geisel_m_angst", NAH)], uhr="14:03", zaehler="REGEL 7"),
    S("Und Flucht? Nur, wenn sie absolut *sicher* gelingt.", "svg:bank_1402", [fig("geisel_m_erleichtert", NAH)], uhr="14:05"),
    S("Diese Regeln stammen von europäischen *Polizei-Experten*.", "svg:bank_1402", [fig("geisel_f_erleichtert_ganz", GANZ_L), fig("geisel_m_erleichtert_ganz", GANZ_R)], uhr="14:06"),
    S("Welche Regel hättest du *gebrochen*?", "svg:bank_1402", [fig("geisel_m_erleichtert", NAH)], uhr="14:06", zaehler="REGEL 1–7? 👇", sfx="whoosh"),
]
Z.abschluss(SHOTS, "CODE ROT · ÜBERLEBEN")
for s in SHOTS:
    s["kino"] = False; s["licht"] = "innen"
ANIM, ANIM_SHOTS = {}, {}
TICKS_AUTO = True
