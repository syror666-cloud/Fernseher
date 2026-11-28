"""CODE ROT „Warum …?“: Wie lange reicht die Munition der Bundeswehr? (Antwort: öffentlich unbekannt, aus Sicherheitsgründen)
Fakten / Zuschreibungen:
- NATO-Vorgabe: 30-Tage-Vorrat; „kann von der Bundeswehr aktuell nicht eingehalten werden“ (Bundestagsdrucksachen 20. WP, u. a. 20/4509, 20/8698).
- „Nur für zwei Tage“: Medienberichte (u. a. pcwelt, „Munition für maximal zwei Tage Krieg“, verlinkt in einer Bundestagsdrucksache) –
  im Text ausdrücklich als Berichte bezeichnet, nicht als offizielle Zahl.
- Wehrbeauftragte Eva Högl, Juni 2022 (Rheinische Post): im Verteidigungsfall könnte schnell die Munition ausgehen; Tagesspiegel:
  jahrzehntelang gespart, Munition stand nicht weit oben auf der Einkaufsliste.
- Heute: Milliarden für Munitionsbeschaffung im Haushalt 2026 (defence-network.com), Engpässe bei Industrie-/Lagerkapazität.
- Wie lange die Vorräte reichen, lässt sich aus öffentlichen Angaben nicht bestimmen; Details werden aus Sicherheitsgründen nicht
  veröffentlicht (Markt und Mittelstand, 11/2026)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "pipeline"))
import warum_gemein as W
from zweisprachig import S

SPRACHE = "de"; STIMME, MODELL, STIMM_EINSTELLUNG = W.STIMME, W.MODELL, W.STIMM_EINSTELLUNG
ATMO = "atmo_nacht"; INTRO_VORLAUF = 0.04; FLUSS_STAERKE = 1.0; ATMO_DB, SFX_DB = -20, -9; UT_RUHIG = 1560
OHNE_SERIE = True; KALTSTART = None
BEFEHLE = []
k = W.k
TAGE = ((0, -5, 38), (0, 0, 0), 35)
ANIM_BASIS = {
    "depot_hook": k("depot", "tag", ((-40, 0, 1.6), (10, 0, 2.4), 22), ((-28, 0, 1.8), (10, 0, 2.4), 22), ["--leer_anteil", "0.55"], shake=.04),
    "tage30": W.raster("tag", 30, 30, TAGE, ((0, -4, 34), (0, 0, 0), 35), ["--farbe", "0.15,0.85,0.35"], ab=.05, dauer=.75),
    "depot_leer": k("depot", "tag", ((-10, 1.2, 4.5), (10, -3.2, 2), 26), ((-4, 1.0, 4.2), (14, -3.2, 2), 26), ["--leer_anteil", "0.85"], shake=.02),
    "tage2": W.raster("tag", 30, 2, TAGE, ((0, -3, 30), (0, 0, 0), 35), ["--farbe", "1,0.05,0.02"], ab=.1, dauer=.3),
    "granate": W.studio("granate", ((14, -5, 3.4), (0, 0, 3.0), 36), ((12, -4, 3.2), (0, 0, 3.0), 38), ["--dreh", "20"]),
    "kiste": W.studio("kiste", ((9, -5, 3.8), (0, 0, 1.2), 34), ((8, -4, 3.4), (0, 0, 1.2), 36), ["--zahl", "GEHEIM"]),
}
SHOTS = [
    S("Wie lange könnte Deutschland im Krieg kämpfen? Die Antwort ist *geheim*.", anim="depot_hook", hookzeile="Wie lange reicht|unsere *Munition*?", sfx="whoosh"),
    S("Die NATO verlangt Munition für mindestens 30 *Tage*.", anim="tage30", sprich="Die NATO verlangt Munition für mindestens dreißig Tage.", zaehler="NATO: 30 TAGE"),
    S("In Papieren des Bundestags steht: Das schafft die Bundeswehr *nicht*.", anim="depot_leer", sfx="impact"),
    S("In Medienberichten war sogar von nur zwei *Tagen* die Rede.", anim="tage2", zaehler="BERICHTE: 2 TAGE"),
    S("Die Wehrbeauftragte warnte 2022: Im Ernstfall könnte die Munition schnell *ausgehen*.", anim="granate",
      sprich="Die Wehrbeauftragte warnte zweitausendzweiundzwanzig: Im Ernstfall könnte die Munition schnell ausgehen."),
    S("Der Grund: Jahrzehntelang wurde *gespart*.", anim="depot_leer"),
    S("Munition stand nicht weit oben auf der *Einkaufsliste*.", anim="granate"),
    S("Jetzt fließen Milliarden in neue *Munition*.", anim="granate"),
    S("Aber die Industrie kommt mit dem Bauen kaum *hinterher*.", anim="depot_hook"),
    S("Und wie viel heute im Lager liegt? Das sagt niemand. Aus *Sicherheitsgründen*.", anim="kiste", zaehler="GEHEIM", sfx="impact"),
    S("Denn diese Zahl wäre für jeden Gegner *Gold* wert.", anim="kiste"),
    S("Würdest du dich darauf *verlassen*? Ja oder nein?", anim="tage2", zaehler="JA ODER NEIN?"),
]
ANIM, ANIM_SHOTS = W.fertig(SHOTS, ANIM_BASIS, "CODE ROT · WARUM?")
TICKS_AUTO = True
