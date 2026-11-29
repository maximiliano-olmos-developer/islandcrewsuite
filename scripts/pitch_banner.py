# -*- coding: utf-8 -*-
# Banner de venta: frases enormes que pasan de derecha a izquierda sobre las pantallas reales del programa.
# Uso: import pitch_banner as PB; PB.make(K, "docs/assets/ui", imgs, PITCH, kicker)   (K = readme_kit)
import html


def _w(t, fs, cw=0.74):
    return sum(fs * (1.0 if ord(c) > 0x2E80 else cw * 0.45 if c == " " else cw) for c in t)


def svg(K, imgs, phrases, chips, kicker, seed=3, th=None):
    th = dict(THEMES["default"], **(th or {}))
    W, H = 1280, 480
    datas = [K._b64(i, w=1280, q=70)[0] for i in imgs]
    N = len(datas); slot = 4.0; dur = N * slot
    sep = f"   {th['sep']}   "
    line = sep.join(phrases) + sep
    fs = 150
    L = _w(line, fs, th.get("cw", 0.74))
    speed = 340.0                                   # píxeles por segundo
    T = L / speed
    tx = (f'<text x="0" y="0" font-family="{th["font"]}" font-size="{fs}" font-weight="900" font-style="{th["italic"]}" textLength="{L:.0f}" lengthAdjust="spacingAndGlyphs" '
          f'fill="url(#gp)" stroke="{th["stroke"]}" stroke-width="{th["sw"]}" paint-order="stroke" filter="url(#glow2)">{html.escape(line)}</text>')
    def op(i):
        if N == 1: return ''
        f = 0.8 / dur; A, B = i * slot / dur, (i + 1) * slot / dur
        pts = [(0, 1), (B - f, 1), (B, 0), (1 - f, 0), (1, 1)] if i == 0 else [(0, 0), (A - f, 0), (A, 1), (B - f, 1), (B, 0)] + ([] if B >= 1 else [(1, 0)])
        return f'<animate attributeName="opacity" values="{";".join(str(v) for _, v in pts)}" keyTimes="{";".join(f"{t:.4f}" for t, _ in pts)}" dur="{dur}s" repeatCount="indefinite"/>'
    bg = ''.join(f'<image href="{d}" x="-40" y="-30" width="{W+80}" height="{H+60}" preserveAspectRatio="xMidYMid slice" opacity="{1 if i == 0 else 0}">{op(i)}'
                 f'<animateTransform attributeName="transform" type="translate" values="0 0;-30 -10;0 0" dur="{dur*2}s" repeatCount="indefinite"/></image>' for i, d in enumerate(datas))
    chip = ''; cw = [26 + sum(15.5 if ord(ch) > 0x2E80 else 9.2 for ch in c) for c in chips]; cx = (W - (sum(cw) + 12 * (len(chips) - 1))) / 2
    for i, (c, w) in enumerate(zip(chips, cw)):
        col = th["chips"][i % len(th["chips"])]
        chip += (f'<g><rect x="{cx:.0f}" y="420" width="{w:.0f}" height="34" rx="17" fill="{th["bg"]}" fill-opacity=".88" stroke="{col}" stroke-width="2"/>'
                 f'<circle cx="{cx+15:.0f}" cy="437" r="5" fill="{col}"><animate attributeName="opacity" values="1;.2;1" dur="{1.2+i*.3:.1f}s" repeatCount="indefinite"/></circle>'
                 f'<text x="{cx+27:.0f}" y="443" {K.FONT} font-size="14" font-weight="800" fill="{K.INK}" letter-spacing="1">{html.escape(c)}</text></g>')
        cx += w + 12
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{K.DEFS}
<defs>
<linearGradient id="gp" x1="0" x2="1400" y1="0" y2="0" gradientUnits="userSpaceOnUse" spreadMethod="reflect">{"".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in zip((0, .3, .55, .8, 1), th["stops"]))}</linearGradient>
<linearGradient id="ln" x1="0" x2="1"><stop offset="0" stop-color="{th["stops"][0]}"/><stop offset=".5" stop-color="{th["stops"][2]}"/><stop offset="1" stop-color="{th["stops"][3]}"/></linearGradient>
<filter id="glow2" x="-5%" y="-30%" width="110%" height="160%"><feGaussianBlur stdDeviation="6" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<linearGradient id="dark" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{th["bg"]}" stop-opacity=".5"/><stop offset=".5" stop-color="{th["bg"]}" stop-opacity=".7"/><stop offset="1" stop-color="{th["bg"]}" stop-opacity=".92"/></linearGradient>
<pattern id="scan" width="4" height="4" patternUnits="userSpaceOnUse"><rect width="4" height="1" fill="#000" opacity=".3"/></pattern>
<clipPath id="r"><rect width="{W}" height="{H}" rx="18"/></clipPath>
</defs>
<g clip-path="url(#r)">
<rect width="{W}" height="{H}" fill="{th["bg"]}"/>
{bg}
<rect width="{W}" height="{H}" fill="url(#dark)"/>
<rect width="{W}" height="{H}" fill="url(#scan)"/>
<rect width="{W}" height="{H}" fill="url(#px)" opacity=".5"/>
<rect x="0" y="120" width="{W}" height="220" fill="{th["band"]}" opacity=".66"/>
{deco(th, W, H)}
<rect x="0" y="118" width="{W}" height="2" fill="url(#ln)"><animate attributeName="opacity" values=".4;1;.4" dur="2s" repeatCount="indefinite"/></rect>
<rect x="0" y="340" width="{W}" height="2" fill="url(#ln)"><animate attributeName="opacity" values="1;.4;1" dur="2s" repeatCount="indefinite"/></rect>
<g transform="translate(0 285)"><g>{tx}<g transform="translate({L:.0f} 0)">{tx}</g>
<animateTransform attributeName="transform" type="translate" from="{W} 0" to="{W-L:.0f} 0" dur="{T:.1f}s" repeatCount="indefinite"/></g></g>
<text x="{W/2}" y="70" text-anchor="middle" {K.FONT} font-size="18" font-weight="800" fill="{th["kick"]}" letter-spacing="8">{html.escape(kicker)}</text>
<rect x="{W/2-160}" y="84" width="320" height="3" fill="url(#ln)"><animate attributeName="opacity" values=".3;1;.3" dur="3s" repeatCount="indefinite"/></rect>
<circle cx="{W-40}" cy="40" r="7" fill="#FF2B4A"><animate attributeName="opacity" values="1;.15;1" dur="1.2s" repeatCount="indefinite"/></circle>
<text x="{W-56}" y="45" text-anchor="end" {K.FONT} font-size="13" font-weight="800" fill="{K.INK}">LIVE</text>
{chip}
</g>
<rect x="1.5" y="1.5" width="{W-3}" height="{H-3}" rx="18" fill="none" stroke="{th["stops"][0]}" stroke-opacity=".7" stroke-width="3"/>
</svg>'''


def make(K, out, imgs, PITCH, kicker, theme="default"):
    for l, (ph, chips) in PITCH.items():
        open(f"{out}/hero-{l}.svg", "w", encoding="utf-8").write(svg(K, imgs, ph, chips, kicker, th=THEMES.get(theme, THEMES["default"])))


AB = "'Arial Black','Segoe UI Black','Helvetica Neue',Impact,sans-serif"
IMP = "Impact,'Haettenschweiler','Arial Narrow Bold','Arial Black',sans-serif"
GEO = "'Futura','Century Gothic','Avenir Next','Arial Black',sans-serif"
MONO = "'JetBrains Mono','SF Mono',Menlo,Consolas,monospace"
THEMES = {
 "default": dict(stops=["#00D9FF", "#FFFFFF", "#FFB52E", "#FF2BD6", "#00D9FF"], bg="#07132D", band="#07132D", kick="#00D9FF", chips=["#2BFF88", "#00D9FF", "#FFB52E", "#873DFF"],
                 sep="◆", font=AB, italic="normal", stroke="#07132D", sw=6, deco="none"),
 # Cabra Beats: club de música, neón magenta y violeta con ecualizador
 "music": dict(stops=["#FF2BD6", "#FFFFFF", "#B04BFF", "#00E5FF", "#FF2BD6"], bg="#12051F", band="#1A0630", kick="#FF5BE0", chips=["#FF2BD6", "#B04BFF", "#00E5FF", "#FFE45C"],
               sep="♪", font=AB, italic="normal", stroke="#12051F", sw=7, deco="eq"),
 # Booker Brody: Marte y espacio, naranjas y cobres con estrellas
 "mars": dict(stops=["#FF8A3D", "#FFE3C2", "#FF4E2B", "#FFC24A", "#FF8A3D"], bg="#1C0B07", band="#2A0F08", kick="#FFB07A", chips=["#FF8A3D", "#FFC24A", "#FF4E2B", "#FFE3C2"],
              sep="✦", font=GEO, italic="normal", stroke="#1C0B07", sw=7, deco="stars", cw=0.68),
 # Island Creative Studio: cine, dorado y negro con película
 "cinema": dict(stops=["#FFD36B", "#FFFFFF", "#E8A317", "#FF6B47", "#FFD36B"], bg="#0E0B06", band="#000000", kick="#FFD36B", chips=["#FFD36B", "#E8A317", "#FF6B47", "#FFFFFF"],
                sep="▶", font=IMP, italic="normal", stroke="#000000", sw=6, deco="film", cw=0.56),
 # Oficina IA: centralita, azul eléctrico y verde señal con onda de voz
 "telecom": dict(stops=["#2BFF88", "#E8FFF4", "#00B3FF", "#5C7CFF", "#2BFF88"], bg="#031422", band="#04223A", kick="#2BFF88", chips=["#2BFF88", "#00B3FF", "#5C7CFF", "#E8FFF4"],
                 sep="●", font=AB, italic="italic", stroke="#031422", sw=6, deco="wave"),
 # Suite: tropical canario, amarillo sol, turquesa y coral
 "tropical": dict(stops=["#FFD60A", "#FFFFFF", "#00D2C1", "#FF6F61", "#FFD60A"], bg="#04232A", band="#05333B", kick="#FFD60A", chips=["#FFD60A", "#00D2C1", "#FF6F61", "#9BFF6B"],
                  sep="✺", font=AB, italic="normal", stroke="#04232A", sw=7, deco="sun"),
 # MyBrain: red neuronal, lila, rosa y blanco
 "neural": dict(stops=["#C39BFF", "#FFFFFF", "#FF7AC6", "#7AA8FF", "#C39BFF"], bg="#0F0A24", band="#170F36", kick="#C39BFF", chips=["#C39BFF", "#FF7AC6", "#7AA8FF", "#FFFFFF"],
                sep="◉", font=GEO, italic="normal", stroke="#0F0A24", sw=7, deco="neural", cw=0.68),
 # virtual-office: centro de mando 3D, verde terminal y cian
 "matrix": dict(stops=["#39FF14", "#E9FFE0", "#00FFC8", "#9DFF00", "#39FF14"], bg="#02140A", band="#03200F", kick="#39FF14", chips=["#39FF14", "#00FFC8", "#9DFF00", "#E9FFE0"],
                sep="▣", font=MONO, italic="normal", stroke="#02140A", sw=6, deco="grid", cw=0.62),
}


def deco(th, W, H):
    import random
    r = random.Random(11); c = th["stops"]; d = th["deco"]; o = ""
    if d == "eq":
        for i in range(0, W, 20):
            h = r.randint(6, 30)
            for y0, sg in ((120, -1), (340, 1)):
                y = y0 - h if sg < 0 else y0
                o += (f'<rect x="{i+3}" y="{y}" width="12" height="{h}" fill="{c[i//20 % 4]}" opacity=".7">'
                      f'<animate attributeName="height" values="{h};{r.randint(4,34)};{h}" dur="{r.uniform(.5,1.3):.2f}s" repeatCount="indefinite"/>'
                      + (f'<animate attributeName="y" values="{y0-h};{y0-r.randint(4,34)};{y0-h}" dur="{r.uniform(.5,1.3):.2f}s" repeatCount="indefinite"/>' if sg < 0 else '') + '</rect>')
    elif d == "stars":
        for _ in range(70):
            x, y, s = r.randint(0, W), r.randint(0, H), r.choice([1, 1.5, 2, 3])
            o += f'<circle cx="{x}" cy="{y}" r="{s}" fill="{r.choice(c[:4])}"><animate attributeName="opacity" values=".1;1;.1" dur="{r.uniform(1.5,4):.1f}s" begin="-{r.uniform(0,4):.1f}s" repeatCount="indefinite"/></circle>'
        o += f'<circle cx="{W-150}" cy="90" r="46" fill="{c[2]}" opacity=".35"/><circle cx="{W-150}" cy="90" r="46" fill="none" stroke="{c[3]}" stroke-opacity=".6" stroke-width="2"/>'
    elif d == "film":
        for y0 in (98, 344):
            o += f'<rect x="0" y="{y0}" width="{W}" height="38" fill="#000" opacity=".85"/><g><animateTransform attributeName="transform" type="translate" from="0 0" to="-40 0" dur="1s" repeatCount="indefinite"/>'
            o += "".join(f'<rect x="{x+10}" y="{y0+10}" width="20" height="18" rx="3" fill="{c[0]}" opacity=".75"/>' for x in range(0, W + 80, 40)) + '</g>'
    elif d == "wave":
        pts = " ".join(f"{x},{360 + 14 * __import__('math').sin(x / 28)}" for x in range(-60, W + 120, 8))
        for k, col in enumerate((c[0], c[2])):
            o += (f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="3" opacity=".8" transform="translate(0 {k*16})">'
                  f'<animateTransform attributeName="transform" type="translate" values="0 {k*16};-176 {k*16}" dur="{2+k}s" repeatCount="indefinite"/></polyline>')
        o += "".join(f'<circle cx="{W/2}" cy="230" r="{rr}" fill="none" stroke="{c[0]}" stroke-opacity=".25"><animate attributeName="r" values="40;420" dur="4s" begin="{rr/100:.1f}s" repeatCount="indefinite"/><animate attributeName="stroke-opacity" values=".5;0" dur="4s" begin="{rr/100:.1f}s" repeatCount="indefinite"/></circle>' for rr in (0, 130, 260))
    elif d == "sun":
        o += f'<g transform="translate({W/2} 230)" opacity=".28"><g><animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="60s" repeatCount="indefinite"/>'
        o += "".join(f'<path d="M0 0 L{900*__import__("math").cos((a-3)/57.3):.0f} {900*__import__("math").sin((a-3)/57.3):.0f} L{900*__import__("math").cos((a+3)/57.3):.0f} {900*__import__("math").sin((a+3)/57.3):.0f} Z" fill="{c[0] if a % 30 else c[2]}"/>' for a in range(0, 360, 15)) + '</g></g>'
    elif d == "neural":
        n = [(r.randint(20, W - 20), r.choice([r.randint(10, 110), r.randint(350, 470)])) for _ in range(34)]
        for i, (x, y) in enumerate(n):
            for x2, y2 in n[i + 1:i + 3]:
                o += f'<line x1="{x}" y1="{y}" x2="{x2}" y2="{y2}" stroke="{c[0]}" stroke-opacity=".35"/>'
            o += f'<circle cx="{x}" cy="{y}" r="4" fill="{r.choice(c[:4])}"><animate attributeName="r" values="2;6;2" dur="{r.uniform(1.5,3):.1f}s" begin="-{r.uniform(0,3):.1f}s" repeatCount="indefinite"/></circle>'
    elif d == "grid":
        o += "".join(f'<line x1="{x}" y1="0" x2="{x}" y2="{H}" stroke="{c[0]}" stroke-opacity=".12"/>' for x in range(0, W, 40))
        o += f'<g><animateTransform attributeName="transform" type="translate" from="0 0" to="0 40" dur="1.5s" repeatCount="indefinite"/>' + "".join(f'<line x1="0" y1="{y}" x2="{W}" y2="{y}" stroke="{c[0]}" stroke-opacity=".12"/>' for y in range(-40, H, 40)) + '</g>'
        o += "".join(f'<text x="{x}" y="0" font-family="{MONO}" font-size="14" fill="{c[0]}" opacity=".5">{"".join(r.choice("01") for _ in range(1))}<animate attributeName="y" values="-20;{H+20}" dur="{r.uniform(3,7):.1f}s" begin="-{r.uniform(0,7):.1f}s" repeatCount="indefinite"/></text>' for x in range(15, W, 55))
    return o
