"""CODE ROT „Warum …?“ #1 – Warum hieß der Starfighter in Deutschland „Witwenmacher“?
Neues Format (FYP-Recherche 28.11.2026): eine Frage zu einem Objekt, 3D-Objekt-Szenen, ~40 s, keine Figuren, keine Jahreszahl im Einstieg,
Schluss mit Ja/Nein-Frage. Fakten:
- 916 beschafft, 269 abgestürzt, 116 Piloten tot (Bundesarchiv „Eine Momentaufnahme aus der Starfighter-Krise“; Das Parlament,
  Kalenderblatt „Hightech-Jet oder Witwenmacher“ 19.03.2026; Deutsches Museum Flugwerft Schleißheim, F-104 G).
- 1965: 27 Abstürze, 17 tote Piloten (Das Parlament).
- Ursprünglich Überschall-Tagjäger (Entwurf 1954); in Deutschland Jagdbomber, Abfangjäger, Aufklärer bei schlechtem Wetter und
  im Tiefflug -> umfangreiche Umbauten (Deutsches Museum). Spannweite 6,7 m, Landegeschwindigkeit 270–350 km/h je nach Beladung (DM).
- Wenig Erfahrung bei Piloten und Bodenpersonal, Technik viel komplexer, Infrastruktur für Unterbringung/Wartung fehlte (Bundesarchiv).
- Absturzrate sank später auf internationalen Durchschnitt (bundeswehr.de, „Der Starfighter wird ausgemustert“)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "pipeline"))
import zweisprachig as Z
from zweisprachig import S

SPRACHE = "de"; STIMME, MODELL = "JH302OKVzGGJc47f08ex", "eleven_v3"
STIMM_EINSTELLUNG = {"stability": 0.5, "similarity_boost": 0.8, "style": 0.45, "use_speaker_boost": True, "speed": 1.0}
ATMO = "atmo_nacht"; INTRO_VORLAUF = 0.04; FLUSS_STAERKE = 1.0; ATMO_DB, SFX_DB = -20, -9; UT_RUHIG = 1560
OHNE_SERIE = True; KALTSTART = None
BEFEHLE = []

la = Z.kamera("jet")


def k(ort, zeit, von, nach, extra=(), shake=0.03, blende=0):
    return la(ort, zeit, von, nach, ["--blende", str(blende), *extra], None, shake)


FLUG = ["--mitflug", "--nb", "--tempo", "5"]
ANIM_BASIS = {
    # Mitflug: Koordinaten relativ zum Jet (Nase +x)
    "tief_hook": k("tief", "grau", ((15, -9, -1.4), (2, 0, .4), 26), ((8, -6.5, -.6), (1, 0, .4), 22), FLUG + ["--jet_z", "22"], shake=.14),
    "tief_seite": k("tief", "grau", ((-7, -15, 2.2), (2, 0, 0), 24), ((-1, -13, 1.4), (2, 0, 0), 24), FLUG + ["--jet_z", "14"], shake=.12),
    "tief_lande": k("tief", "grau", ((22, -20, -5), (0, 0, 0), 30), ((17, -17, -3.6), (0, 0, 0), 30), ["--mitflug", "--tempo", "3.2", "--jet_z", "9"], shake=.06),
    "raster_nah": k("raster", "tag", ((0, -18, 55), (0, 0, 0), 30), ((0, -30, 160), (0, 0, 0), 32)),
    "raster_rot": k("raster", "tag", ((0, -40, 160), (0, 0, 0), 32), ((0, -60, 1150), (0, 0, 0), 45), ["--rot_ab", "0.04", "--rot_dauer", "0.8"]),
    "raster_ende": k("raster", "tag", ((0, -60, 1150), (0, 0, 0), 45), ((0, -45, 980), (0, 0, 0), 45), ["--rot_ab", "0", "--rot_dauer", "0.01"]),
    "studio_dreh": k("studio", "tag", ((24, -7, 7), (0, 0, 2), 38), ((22, -6, 6), (0, 0, 2), 36), ["--dreh", "25"], blende=4),
    "studio_fahrt": k("studio", "tag", ((-7, -15, 3), (-6, 0, 2.2), 30), ((9, -14, 3), (8, 0, 2.2), 30), blende=4),
    "fluegel": k("studio", "tag", ((22, -2, 14), (0, 0, 2.2), 40), ((20, -2, 12.5), (0, 0, 2.2), 40), ["--mark", "fluegel"]),
    "kanzel": k("studio", "tag", ((10, -5.5, 4.6), (4.3, 0, 2.7), 42), ((8.5, -4.5, 4.2), (4.3, 0, 2.7), 50), ["--mark", "kanzel"], blende=2.8),
    "studio_front": k("studio", "tag", ((30, -3, 3.2), (0, 0, 2.2), 40), ((21, -2.5, 2.8), (0, 0, 2.2), 40), ["--nb"], blende=4),
}

SHOTS = [
    S("Warum hieß dieser Jet in Deutschland *Witwenmacher*?", anim="tief_hook", hookzeile="Warum hieß er|*Witwenmacher*?", sfx="whoosh"),
    S("916 Stück kaufte die *Bundeswehr*.", anim="raster_nah", sprich="Neunhundertsechzehn Stück kaufte die Bundeswehr.", zaehler="916 JETS"),
    S("269 davon stürzten *ab*.", anim="raster_rot", sprich="Zweihundertneunundsechzig davon stürzten ab.", zaehler="269 ABGESTÜRZT", sfx="impact"),
    S("116 Piloten *starben*.", anim="raster_ende", sprich="Hundertsechzehn Piloten starben.", zaehler="116 PILOTEN TOT", stille=True),
    S("Grund eins: Gebaut wurde er als schneller *Tagjäger*.", anim="studio_dreh", zaehler="GRUND 1"),
    S("Deutschland machte ihn zum Jagdbomber, Aufklärer und *Allwetterjäger*.", anim="studio_fahrt", zaehler="GRUND 1"),
    S("Im Tiefflug. Bei schlechtem *Wetter*.", anim="tief_seite", zaehler="GRUND 1", sfx="whoosh"),
    S("Dafür wurde er stark *umgebaut*.", anim="studio_dreh", zaehler="GRUND 1"),
    S("Grund zwei: diese *Flügel*.", anim="fluegel", zaehler="GRUND 2", sfx="impact"),
    S("Spannweite: nur 6,7 *Meter*.", anim="fluegel", sprich="Spannweite: nur sechs Komma sieben Meter.", zaehler="GRUND 2"),
    S("Landen musste er mit bis zu 350 *km/h*.", anim="tief_lande", sprich="Landen musste er mit bis zu dreihundertfünfzig Stundenkilometern.", zaehler="GRUND 2"),
    S("Grund drei: Piloten und Mechaniker kannten so viel Technik noch *nicht*.", anim="kanzel", zaehler="GRUND 3", sfx="impact"),
    S("Und es fehlten Hallen und *Werkstätten*.", anim="studio_fahrt", zaehler="GRUND 3"),
    S("Allein 1965: 27 Abstürze. 17 tote *Piloten*.", anim="raster_ende",
      sprich="Allein neunzehnhundertfünfundsechzig: siebenundzwanzig Abstürze. Siebzehn tote Piloten.", zaehler="1965", stille=True),
    S("Erst Jahre später sank die Zahl auf das Niveau anderer *Länder*.", anim="tief_seite"),
    S("Würdest du *einsteigen*?", anim="studio_front", zaehler="JA ODER NEIN?", sfx="impact"),
]

Z.abschluss(SHOTS, "CODE ROT · WARUM?")
for s in SHOTS:
    s["kino"] = True; s["licht"] = "tag"
# Nicht-Schleifen, die mehrmals getrennt vorkommen, bekommen je Vorkommen eine eigene Animation
_z, _prev, ANIM = {}, None, {}
for s in SHOTS:
    a = s["anim"]
    if _prev != a:
        _z[a] = _z.get(a, 0) + 1
    if _z[a] > 1:
        s["anim"] = f"{a}_{_z[a]}"
    ANIM[s["anim"]] = ANIM_BASIS[a]; _prev = a
ANIM_SHOTS = {i: s["anim"] for i, s in enumerate(SHOTS)}
TICKS_AUTO = True
