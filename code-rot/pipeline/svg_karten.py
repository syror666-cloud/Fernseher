"""Flache SVG-Hintergründe (1080×1920) für zwei neue Animationsarten:
- Rang-Video („Dein Leben als jeder Rang“): Spiel-Oberfläche mit Level-Karte und Rangleiter, „DU“-Marker auf der aktuellen Stufe.
- Survival-Video: flacher 2D-Cartoon (Bank innen, Boden-POV, Tür mit Blaulicht) im Stil animierter Dilemma-Kanäle.
Aufruf: python svg_karten.py <folge-ordner> rang|survival"""
import sys, pathlib, html

W, H = 1080, 1920
FONT = "font-family:'Montserrat Black','Arial Black',sans-serif"


def kopf(extra=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">'
            '<defs><filter id="korn"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="4"/>'
            '<feColorMatrix values="0 0 0 0 1 0 0 0 0 1 0 0 0 0 1 0 0 0 .05 0"/></filter>'
            '<radialGradient id="vig" cx="50%" cy="45%" r="75%"><stop offset="55%" stop-color="#000" stop-opacity="0"/>'
            '<stop offset="100%" stop-color="#000" stop-opacity=".65"/></radialGradient>' + extra + '</defs>')


def fuss():
    return f'<rect width="{W}" height="{H}" filter="url(#korn)"/><rect width="{W}" height="{H}" fill="url(#vig)"/></svg>'


def t(x, y, s, gr, farbe="#fff", anchor="middle", stroke=0, ls=0, op=1):
    st = f' stroke="#000" stroke-width="{stroke}" paint-order="stroke"' if stroke else ""
    return (f'<text x="{x}" y="{y}" font-size="{gr}" fill="{farbe}" text-anchor="{anchor}" opacity="{op}" '
            f'style="{FONT};letter-spacing:{ls}px"{st}>{html.escape(s)}</text>')


# ---------------------------------------------------------------- Rang-Leiter
LEITER = ["Bewerber", "Anwärter", "Polizeimeister · A7", "Polizeiobermeister · A8", "Polizeihauptmeister · A9", "GSG 9",
          "Polizeikommissar · A9", "Polizeirat · A13", "Ltd. Polizeidirektor · A16"]
GRUEN, ROT, GOLD = "#1f6f4a", "#e0232e", "#f2c14e"


def leiter(aktiv, y0=1720, dy=118, x=90, b=900, alle_hell=False):
    s = []
    for i, name in enumerate(LEITER):
        y = y0 - i * dy
        an = i == aktiv; erreicht = i < aktiv or alle_hell
        fill = "#f8f4e8" if an else ("#24412f" if erreicht else "#1a1d21")
        rand = GOLD if an else ("#3f7a57" if erreicht else "#30353b")
        s.append(f'<rect x="{x}" y="{y - 82}" width="{b}" height="96" rx="14" fill="{fill}" stroke="{rand}" stroke-width="5"/>')
        streifen = min(i + 1, 4) if i < 5 else (5 if i == 5 else 3)
        for k in range(streifen):
            s.append(f'<rect x="{x + 26 + k * 18}" y="{y - 64}" width="10" height="60" rx="3" fill="{"#1a1d21" if an else GOLD}" opacity=".9"/>')
        s.append(t(x + 130, y - 18, name, 44, "#111" if an else ("#cfe8d7" if erreicht else "#8a9099"), "start"))
        if an:
            s.append(f'<rect x="{x + b - 150}" y="{y - 70}" width="130" height="70" rx="12" fill="{ROT}"/>')
            s.append(t(x + b - 85, y - 20, "DU", 44, "#fff"))
    return "".join(s)


def karte_level(nr, titel, zeilen, aktiv):
    s = [kopf(), f'<rect width="{W}" height="{H}" fill="#0f1215"/>',
         '<rect x="0" y="0" width="1080" height="1920" fill="#14301f" opacity=".35"/>']
    for k in range(0, H, 60):  # feines Raster wie ein Spielmenü
        s.append(f'<rect x="0" y="{k}" width="{W}" height="2" fill="#ffffff" opacity=".025"/>')
    s.append(t(540, 330, f"LEVEL {nr}", 150, "#fff", stroke=10, ls=6))
    s.append(t(540, 430, titel.upper(), 66, GOLD, stroke=6, ls=3))
    for k, z in enumerate(zeilen):
        s.append(t(540, 520 + k * 64, z, 44, "#d9dde2"))
    s.append(leiter(aktiv, y0=1780, dy=112))
    s.append(fuss())
    return "".join(s)


def karte_titel():
    s = [kopf(), f'<rect width="{W}" height="{H}" fill="#0f1215"/>']
    s.append(t(540, 560, "DEIN LEBEN ALS", 76, "#c9ced4", ls=10))
    s.append(t(540, 700, "JEDER RANG", 150, "#fff", stroke=12, ls=4))
    s.append(t(540, 800, "BUNDESPOLIZEI · BIS ZUR GSG 9", 50, GOLD, ls=3))
    s.append(leiter(-1, y0=1780, dy=112))
    s.append(fuss())
    return "".join(s)


def karte_ende():
    s = [kopf(), f'<rect width="{W}" height="{H}" fill="#0f1215"/>']
    s.append(t(540, 520, "UND DU?", 170, "#fff", stroke=12, ls=4))
    s.append(t(540, 620, "WELCHES LEVEL SCHAFFST DU?", 54, GOLD, ls=2))
    s.append(leiter(8, y0=1780, dy=112, alle_hell=True))
    s.append(fuss())
    return "".join(s)


def rang(folge):
    out = pathlib.Path(folge) / "svg"; out.mkdir(parents=True, exist_ok=True)
    karten = {
        "rang_titel": karte_titel(),
        "rang_1": karte_level(1, "Der Bewerber", ["Mindestens 16 Jahre", "Realschulabschluss", "Schwimmabzeichen Bronze"], 0),
        "rang_2": karte_level(2, "Der Anwärter", ["Zweieinhalb Jahre Ausbildung", "Mittlerer Dienst"], 1),
        "rang_3": karte_level(3, "Polizeimeister", ["Besoldungsgruppe A7", "ca. 3.770 € Grundgehalt brutto"], 2),
        "rang_4": karte_level(4, "Polizeiobermeister", ["Besoldungsgruppe A8"], 3),
        "rang_5": karte_level(5, "Polizeihauptmeister", ["Besoldungsgruppe A9", "bis ca. 5.440 € Grundgehalt"], 4),
        "rang_6": karte_level(6, "GSG 9", ["Eignungsauswahlverfahren", "10 Monate Basis- & Spezialausbildung"], 5),
        "rang_7": karte_level(7, "Polizeikommissar", ["Gehobener Dienst · A9", "Drei Jahre Studium"], 6),
        "rang_8": karte_level(8, "Polizeirat", ["Höherer Dienst · A13", "ca. 6.410 € Grundgehalt brutto"], 7),
        "rang_9": karte_level(9, "Ltd. Polizeidirektor", ["Besoldungsgruppe A16", "bis ca. 11.080 € Grundgehalt"], 8),
        "rang_ende": karte_ende(),
    }
    for n, svg in karten.items():
        (out / f"{n}.svg").write_text(svg, encoding="utf-8")
    return list(karten)


# ---------------------------------------------------------------- Survival: flache Cartoon-Kulissen
def bank(dunkel=False, uhrzeit="10:14"):
    wand, boden = ("#2b3442", "#1c2029") if dunkel else ("#5b6b80", "#3a3f4a")
    s = [kopf(), f'<rect width="{W}" height="{H}" fill="{wand}"/>', f'<rect y="1280" width="{W}" height="640" fill="{boden}"/>']
    for k in range(-1, 4):  # Fenster mit Jalousie
        x = 60 + k * 300
        s.append(f'<rect x="{x}" y="260" width="220" height="520" rx="8" fill="#9fb6cf" opacity="{.35 if dunkel else .8}"/>')
        for j in range(12):
            s.append(f'<rect x="{x}" y="{270 + j * 42}" width="220" height="16" fill="#1d2430" opacity=".55"/>')
    s.append('<rect x="0" y="880" width="1080" height="400" fill="#7d5a3c"/><rect x="0" y="860" width="1080" height="34" fill="#a4774f"/>')
    for x in (120, 470, 820):  # Schalter
        s.append(f'<rect x="{x}" y="900" width="160" height="200" rx="10" fill="#b8c7d6" opacity=".35"/>')
    s.append('<circle cx="900" cy="170" r="80" fill="#f3efe4" stroke="#222" stroke-width="10"/>')
    hh, mm = [int(v) for v in uhrzeit.split(":")]
    import math
    for laenge, w_, deg in ((40, 10, (hh % 12 + mm / 60) * 30), (62, 7, mm * 6)):
        r = math.radians(deg - 90)
        s.append(f'<line x1="900" y1="170" x2="{900 + math.cos(r) * laenge:.0f}" y2="{170 + math.sin(r) * laenge:.0f}" stroke="#222" stroke-width="{w_}" stroke-linecap="round"/>')
    s.append(t(220, 170, "BANK", 70, "#e8ecf1", op=.85, ls=12))
    s.append(fuss())
    return "".join(s)


def boden_pov():
    s = [kopf(), '<rect width="1080" height="1920" fill="#2a2f3a"/>']
    for k in range(0, 1920, 160):
        s.append(f'<rect x="0" y="{k}" width="1080" height="6" fill="#000" opacity=".25"/>')
    for k in range(0, 1080, 270):
        s.append(f'<rect x="{k}" y="0" width="6" height="1920" fill="#000" opacity=".2"/>')
    s.append('<ellipse cx="540" cy="1500" rx="420" ry="90" fill="#000" opacity=".35"/>')
    s.append(fuss())
    return "".join(s)


def tuer_blaulicht():
    s = [kopf('<radialGradient id="blau" cx="50%" cy="40%" r="60%"><stop offset="0" stop-color="#3a7bff" stop-opacity=".85"/>'
              '<stop offset="1" stop-color="#3a7bff" stop-opacity="0"/></radialGradient>'),
         '<rect width="1080" height="1920" fill="#10151f"/>', '<rect x="240" y="420" width="600" height="1100" fill="#dfe9ff"/>',
         '<rect x="240" y="420" width="600" height="1100" fill="url(#blau)"/>']
    for x in (330, 520, 710):  # Silhouetten der Beamten im Gegenlicht
        s.append(f'<circle cx="{x}" cy="820" r="62" fill="#0b0d12"/><rect x="{x - 95}" y="880" width="190" height="640" rx="40" fill="#0b0d12"/>')
        s.append(f'<rect x="{x - 120}" y="980" width="70" height="320" rx="20" fill="#0b0d12"/>')
    s.append('<rect y="1520" width="1080" height="400" fill="#1a1d24"/>')
    s.append(fuss())
    return "".join(s)


def survival(folge):
    out = pathlib.Path(folge) / "svg"; out.mkdir(parents=True, exist_ok=True)
    karten = {"bank_1014": bank(False, "10:14"), "bank_1140": bank(True, "11:40"), "bank_1402": bank(True, "14:02"),
              "boden": boden_pov(), "tuer": tuer_blaulicht()}
    for n, svg in karten.items():
        (out / f"{n}.svg").write_text(svg, encoding="utf-8")
    return list(karten)


if __name__ == "__main__":
    print({"rang": rang, "survival": survival}[sys.argv[2]](sys.argv[1]))
