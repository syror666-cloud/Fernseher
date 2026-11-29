"""CODE ROT – „PULS“: taktisches Atmen (Format nach @kernwerte: eine Szene, eine Anzeige, Lektion für dein Leben, persönliche Frage).
Animation: flacher Vektor-Stil (pipeline/blender/scene_flach.py), Puls-Anzeige, Atem-Box. Schnitt: ein kleines Wort mittig, Abschnittstitel im Bild.
Die Szene (Tür, Prüfung) ist erfunden; die angezeigten Pulswerte sind Teil der Szene, keine Messwerte. Belegt:
- Andersen, J. P. et al. (2015): „Applying Resilience Promotion Training Among Special Forces Police Officers“, SAGE Open (PMC4484868):
  Teilnehmer senkten über ein 5-tägiges Training ihren durchschnittlichen Puls signifikant und verbesserten die kontrollierte Atmung.
- „Tactical Breathing Enhances Police Performance in a Critical Incident Simulation“ (PsyArXiv-Preprint, präregistriert, osf.io/hwzsc):
  96 Polizeistudierende im 3. Jahr in Paaren, simulierte kritische Einsatzlage; Stress hing mit schlechterer Leistung zusammen;
  Paare mit Anweisung zum taktischen Atmen schnitten besser ab als die Kontrollgruppe.
- Technik „4 ein – 4 halten – 4 aus – 4 halten“ (Box-/taktisches Atmen) als gängige Form; Wirkung wird im Video nicht übertrieben."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "pipeline"))
import warum_gemein as W
from zweisprachig import S

SPRACHE = "de"; STIMME, MODELL, STIMM_EINSTELLUNG = W.STIMME, W.MODELL, W.STIMM_EINSTELLUNG
ATMO = "atmo_nacht"; INTRO_VORLAUF = 0.04; FLUSS_STAERKE = 1.0; ATMO_DB, SFX_DB = -22, -10; UT_RUHIG = 1560
OHNE_SERIE = True; KALTSTART = None
BEFEHLE = []
STIL = "flach"  # vierter Stil: flache Vektorgrafik wie @kernwerte, kleines gelbes Wort mittig

k = W.k


def fl(ort, extra=(), von=((0, 1.2, 30), (0, 1.2, 0), 24), nach=((0, 1.0, 30), (0, 1.0, 0), 25.5)):
    return k("flach", "tag", von, nach, ["--ort", ort, *extra], shake=0)


ANIM_BASIS = {
    "tuer": fl("tuer", ["--puls", "172,178,181", "--titel", "VOR DER TÜR"]),
    "haende": fl("haende", ["--puls", "181,184,186"], nach=((0, .6, 30), (0, .6, 0), 27)),
    "fehler": fl("tuer", ["--puls", "186,186,186", "--titel", "HIER PASSIEREN FEHLER", "--dunkel"]),
    "titel": fl("box", ["--titel", "TAKTISCHES ATMEN", "--schritt", "-1"]),
    "box": fl("box", ["--titel", "TAKTISCHES ATMEN", "--schritt", "0", "--puls", "186,160,138,121"]),
    "studie1": fl("studie", ["--titel", "SPEZIALEINHEIT · 5 TAGE TRAINING"]),
    "studie2": fl("simulation", ["--titel", "96 POLIZEISCHÜLER · SIMULATION"]),
    "pruefung": fl("pruefung", ["--puls", "158,166,171", "--titel", "DEINE TÜR"]),
    "box2": fl("box", ["--titel", "4 · 4 · 4 · 4", "--schritt", "0", "--puls", "171,150,128,112"]),
    "frage": fl("pruefung", ["--puls", "104,101,98", "--titel", "UND DU?", "--ruhig"]),
}
SHOTS = [
    S("Dein Herz rast. Du stehst vor einer Tür. Gleich geht sie *auf*.", anim="tuer", hookzeile="PULS *180*.|Und jetzt?", sfx="heartbeat"),
    S("Deine Hände zittern. Du hörst nur noch dein eigenes *Herz*.", anim="haende", sfx="heartbeat"),
    S("Genau in solchen Momenten passieren *Fehler*.", anim="fehler"),
    S("Deshalb trainieren Polizisten etwas, das fast lächerlich einfach *klingt*.", anim="titel", sfx="whoosh"),
    S("Vier Sekunden *einatmen*.", anim="box"),
    S("Vier Sekunden *halten*.", anim="box"),
    S("Vier Sekunden *ausatmen*.", anim="box"),
    S("Vier Sekunden halten. Und wieder von *vorn*.", anim="box"),
    S("Forscher haben das mit Spezialeinheiten der Polizei *trainiert*.", anim="studie1"),
    S("Nach fünf Tagen konnten sie ihren Puls deutlich *senken*.", anim="studie1", sfx="impact"),
    S("In einer anderen Studie spielten Polizeischüler einen gefährlichen Einsatz *durch*.", anim="studie2"),
    S("Die Paare mit taktischem Atmen waren *besser*.", anim="studie2", sfx="impact"),
    S("Und jetzt das Beste: Du brauchst dafür keine Tür und keinen *Einsatz*.", anim="pruefung", sfx="whoosh"),
    S("Prüfung. Streit. Vorstellungsgespräch. Dein Herz rast *genauso*.", anim="pruefung", sfx="heartbeat"),
    S("Vier rein. Vier halten. Vier raus. Vier *halten*.", anim="box2"),
    S("Wann hättest du das *gebraucht*?", anim="frage", zaehler="SCHREIB'S IN DIE KOMMENTARE 👇"),
]
ANIM, ANIM_SHOTS = W.fertig(SHOTS, ANIM_BASIS, "CODE ROT · PULS", licht="tag", kino=False)
TICKS_AUTO = True
