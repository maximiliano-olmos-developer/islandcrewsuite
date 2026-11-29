# -*- coding: utf-8 -*-
# Banner de venta: frases enormes que pasan de derecha a izquierda sobre las pantallas reales del programa.
# Uso: import pitch_banner as PB; PB.make(K, "docs/assets/ui", imgs, PITCH, kicker)   (K = readme_kit)
import html


def _w(t, fs):
    return sum(fs * (1.0 if ord(c) > 0x2E80 else 0.33 if c == " " else 0.74) for c in t)


def svg(K, imgs, phrases, chips, kicker, seed=3):
    W, H = 1280, 480
    datas = [K._b64(i, w=1280, q=70)[0] for i in imgs]
    N = len(datas); slot = 4.0; dur = N * slot
    sep = "   ◆   "
    line = sep.join(phrases) + sep
    fs = 150
    L = _w(line, fs)
    speed = 340.0                                   # píxeles por segundo
    T = L / speed
    tx = (f'<text x="0" y="0" {K._TF} font-size="{fs}" font-weight="900" textLength="{L:.0f}" lengthAdjust="spacingAndGlyphs" '
          f'fill="url(#gp)" stroke="#07132D" stroke-width="6" paint-order="stroke" filter="url(#glow2)">{html.escape(line)}</text>')
    def op(i):
        if N == 1: return ''
        f = 0.8 / dur; A, B = i * slot / dur, (i + 1) * slot / dur
        pts = [(0, 1), (B - f, 1), (B, 0), (1 - f, 0), (1, 1)] if i == 0 else [(0, 0), (A - f, 0), (A, 1), (B - f, 1), (B, 0)] + ([] if B >= 1 else [(1, 0)])
        return f'<animate attributeName="opacity" values="{";".join(str(v) for _, v in pts)}" keyTimes="{";".join(f"{t:.4f}" for t, _ in pts)}" dur="{dur}s" repeatCount="indefinite"/>'
    bg = ''.join(f'<image href="{d}" x="-40" y="-30" width="{W+80}" height="{H+60}" preserveAspectRatio="xMidYMid slice" opacity="{1 if i == 0 else 0}">{op(i)}'
                 f'<animateTransform attributeName="transform" type="translate" values="0 0;-30 -10;0 0" dur="{dur*2}s" repeatCount="indefinite"/></image>' for i, d in enumerate(datas))
    chip = ''; cw = [26 + sum(15.5 if ord(ch) > 0x2E80 else 9.2 for ch in c) for c in chips]; cx = (W - (sum(cw) + 12 * (len(chips) - 1))) / 2
    for i, (c, w) in enumerate(zip(chips, cw)):
        col = [K.GR, K.CY, K.SU, K.VI, K.CO][i % 5]
        chip += (f'<g><rect x="{cx:.0f}" y="420" width="{w:.0f}" height="34" rx="17" fill="#07132D" fill-opacity=".85" stroke="{col}" stroke-width="2"/>'
                 f'<circle cx="{cx+15:.0f}" cy="437" r="5" fill="{col}"><animate attributeName="opacity" values="1;.2;1" dur="{1.2+i*.3:.1f}s" repeatCount="indefinite"/></circle>'
                 f'<text x="{cx+27:.0f}" y="443" {K.FONT} font-size="14" font-weight="800" fill="{K.INK}" letter-spacing="1">{html.escape(c)}</text></g>')
        cx += w + 12
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{K.DEFS}
<defs>
<linearGradient id="gp" x1="0" x2="1400" y1="0" y2="0" gradientUnits="userSpaceOnUse" spreadMethod="reflect"><stop offset="0" stop-color="#00D9FF"/><stop offset=".33" stop-color="#FFFFFF"/><stop offset=".55" stop-color="#FFB52E"/><stop offset=".8" stop-color="#FF2BD6"/><stop offset="1" stop-color="#00D9FF"/></linearGradient>
<filter id="glow2" x="-5%" y="-30%" width="110%" height="160%"><feGaussianBlur stdDeviation="6" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<linearGradient id="dark" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#07132D" stop-opacity=".55"/><stop offset=".5" stop-color="#07132D" stop-opacity=".72"/><stop offset="1" stop-color="#07132D" stop-opacity=".9"/></linearGradient>
<pattern id="scan" width="4" height="4" patternUnits="userSpaceOnUse"><rect width="4" height="1" fill="#000" opacity=".3"/></pattern>
<clipPath id="r"><rect width="{W}" height="{H}" rx="18"/></clipPath>
</defs>
<g clip-path="url(#r)">
<rect width="{W}" height="{H}" fill="#07132D"/>
{bg}
<rect width="{W}" height="{H}" fill="url(#dark)"/>
<rect width="{W}" height="{H}" fill="url(#scan)"/>
<rect width="{W}" height="{H}" fill="url(#px)" opacity=".5"/>
<rect x="0" y="120" width="{W}" height="220" fill="#07132D" opacity=".62"/>
<rect x="0" y="118" width="{W}" height="2" fill="url(#g)"><animate attributeName="opacity" values=".4;1;.4" dur="2s" repeatCount="indefinite"/></rect>
<rect x="0" y="340" width="{W}" height="2" fill="url(#g)"><animate attributeName="opacity" values="1;.4;1" dur="2s" repeatCount="indefinite"/></rect>
<g transform="translate(0 285)"><g>{tx}<g transform="translate({L:.0f} 0)">{tx}</g>
<animateTransform attributeName="transform" type="translate" from="{W} 0" to="{W-L:.0f} 0" dur="{T:.1f}s" repeatCount="indefinite"/></g></g>
<text x="{W/2}" y="70" text-anchor="middle" {K.FONT} font-size="18" font-weight="800" fill="{K.CY}" letter-spacing="8">{html.escape(kicker)}</text>
<rect x="{W/2-160}" y="84" width="320" height="3" fill="url(#g)"><animate attributeName="opacity" values=".3;1;.3" dur="3s" repeatCount="indefinite"/></rect>
<circle cx="{W-40}" cy="40" r="7" fill="#FF2B4A"><animate attributeName="opacity" values="1;.15;1" dur="1.2s" repeatCount="indefinite"/></circle>
<text x="{W-56}" y="45" text-anchor="end" {K.FONT} font-size="13" font-weight="800" fill="{K.INK}">LIVE</text>
{chip}
</g>
<rect x="1.5" y="1.5" width="{W-3}" height="{H-3}" rx="18" fill="none" stroke="{K.CY}" stroke-opacity=".5" stroke-width="3"/>
</svg>'''


def make(K, out, imgs, PITCH, kicker):
    for l, (ph, chips) in PITCH.items():
        open(f"{out}/hero-{l}.svg", "w", encoding="utf-8").write(svg(K, imgs, ph, chips, kicker))
