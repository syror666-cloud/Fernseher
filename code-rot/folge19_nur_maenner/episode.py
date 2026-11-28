"""CODE ROT „Warum …?“: Warum müssen in Deutschland nur Männer zur Bundeswehr?
Fakten:
- Seit Anfang Januar 2026 erhalten 18-jährige deutsche Staatsangehörige den Fragebogen; Männer müssen antworten, für Frauen freiwillig
  (bundesregierung.de „Fragen und Antworten zum Neuen Wehrdienst“; bundeswehr.de Fragebogen).
- Verpflichtende Musterung für Männer ab Jahrgang 2008 ab 1. Juli 2027 (Wehrdienst-Modernisierungsgesetz, u. a. wehrdienstwissen.de).
- Art. 12a Abs. 1 GG: „Männer können vom vollendeten achtzehnten Lebensjahr an zum Dienst in den Streitkräften … verpflichtet werden.“
- Art. 12a Abs. 4 GG: Frauen „dürfen auf keinen Fall zum Dienst mit der Waffe verpflichtet werden“.
- Früher Verbot des Waffendienstes; EuGH 11.01.2000, Rs. C-285/98 (Tanja Kreil, Elektronikerin); seit Januar 2001 alle Laufbahnen offen
  (EuGH-Pressemitteilung; bundesregierung.de „25 Jahre Frauen an der Waffe“; bundeswehr.de).
- Frauenanteil 13,71 % (Wehrbericht, Wehrbeauftragter Otte, Bundestag 2026).
- Grundgesetzänderung braucht Zweidrittelmehrheit in Bundestag und Bundesrat (Art. 79 Abs. 2 GG)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "pipeline"))
import warum_gemein as W
from zweisprachig import S

SPRACHE = "de"; STIMME, MODELL, STIMM_EINSTELLUNG = W.STIMME, W.MODELL, W.STIMM_EINSTELLUNG
ATMO = "atmo_nacht"; INTRO_VORLAUF = 0.04; FLUSS_STAERKE = 1.0; ATMO_DB, SFX_DB = -20, -9; UT_RUHIG = 1560
OHNE_SERIE = True; KALTSTART = None
BEFEHLE = []
OBEN = ((0, -8, 70), (0, 0, 0), 35)
ANIM_BASIS = {
    "menschen_haelfte": W.raster("mensch", 100, 50, ((0, -4, 32), (0, 6, 0), 30), ((0, -10, 72), (0, 0, 0), 35), ["--zufall"], ab=.0, dauer=.6),
    "brief": W.studio("brief", ((12, -3.5, 3.6), (0, 0, 2.8), 40), ((10, -2.5, 3.3), (0, 0, 2.8), 42), ["--aktion", "0.05"]),
    "brief_nah": W.studio("brief", ((7, -1.6, 4.6), (0, 0, 4.4), 45), ((6.4, -1.2, 4.5), (0, 0, 4.4), 48)),
    "buch": W.studio("buch", ((15, -3, 8.5), (0, 0, 2.2), 40), ((12, -2, 7.2), (0, 0, 2.2), 42)),
    "buch_nah": W.studio("buch", ((6, 1.2, 6.4), (0, 2.6, 4.6), 45), ((5, 1.8, 5.8), (0, 2.6, 4.6), 50), blende=2.8),
    "waage": W.studio("waage", ((14, -4, 5), (0, 0, 4.2), 36), ((12, -3, 4.6), (0, 0, 4.2), 38), ["--aktion", "0.25"]),
    "frauen": W.raster("mensch", 100, 14, OBEN, ((0, -6, 62), (0, 0, 0), 35), ["--farbe", "1,0.78,0.1"], ab=.05, dauer=.7),
    "menschen_ende": W.raster("mensch", 100, 50, ((0, -10, 72), (0, 0, 0), 35), ((0, -6, 60), (0, 0, 0), 35), ["--zufall"], ab=0, dauer=.01),
}
SHOTS = [
    S("Warum müssen in Deutschland nur *Männer* zur Bundeswehr?", anim="menschen_haelfte", hookzeile="Warum nur|*Männer*?", sfx="whoosh"),
    S("Seit Januar bekommt jeder 18-Jährige Post von der *Bundeswehr*.", anim="brief", sprich="Seit Januar bekommt jeder Achtzehnjährige Post von der Bundeswehr."),
    S("Männer *müssen* antworten. Frauen *dürfen*.", anim="brief_nah", zaehler="PFLICHT NUR FÜR MÄNNER", sfx="impact"),
    S("Und ab Juli 2027 wird für Männer die Musterung *Pflicht*.", anim="brief_nah", sprich="Und ab Juli zweitausendsiebenundzwanzig wird für Männer die Musterung Pflicht."),
    S("Der Grund steht im Grundgesetz. Artikel 12a.", anim="buch", sprich="Der Grund steht im Grundgesetz. Artikel zwölf a.", zaehler="ART. 12A GG"),
    S("Dort steht: *Männer* können zum Dienst verpflichtet werden.", anim="buch_nah", zaehler="ART. 12A GG"),
    S("Und über Frauen: Sie dürfen auf keinen Fall zum Dienst mit der Waffe *verpflichtet* werden.", anim="buch_nah", zaehler="ART. 12A GG", sfx="impact"),
    S("Dabei durften Frauen bis 2001 gar nicht an die *Waffe*.", anim="waage", sprich="Dabei durften Frauen bis zweitausendeins gar nicht an die Waffe."),
    S("Bis eine Elektronikerin klagte. Und vor dem Europäischen Gerichtshof *gewann*.", anim="waage", zaehler="EUGH 2000"),
    S("Heute sind 13,7 Prozent der Soldaten *Frauen*.", anim="frauen", sprich="Heute sind dreizehn Komma sieben Prozent der Soldaten Frauen.", zaehler="13,7 %"),
    S("Eine Pflicht auch für Frauen? Dafür bräuchte es eine Zweidrittelmehrheit. Für eine Änderung des *Grundgesetzes*.", anim="buch"),
    S("Pflicht für alle, oder für *keinen*? Schreib's in die Kommentare.", anim="menschen_ende", zaehler="ALLE · KEINER · NUR MÄNNER"),
]
ANIM, ANIM_SHOTS = W.fertig(SHOTS, ANIM_BASIS, "CODE ROT · WARUM?")
TICKS_AUTO = True
