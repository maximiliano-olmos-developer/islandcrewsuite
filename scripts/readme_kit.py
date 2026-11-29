# Kit visual de README (estilo Island / ENODEUS): genera SVG animados para GitHub.
# Uso: import readme_kit as K; K.OUT = 'docs/assets/ui'; K.nav(...); K.section(...); ...
import os, html

OUT = 'assets/ui'
MID = '#07132D'; CY = '#00D9FF'; VI = '#873DFF'; SU = '#FFB52E'; CO = '#FF6B47'; GR = '#2BFF88'; INK = '#E8F1FF'
COLS = [CY, VI, SU, CO]
FONT = "font-family=\"'JetBrains Mono','SF Mono',Menlo,Consolas,monospace\""
DEFS = f'''<defs>
<linearGradient id="g" x1="0" x2="1"><stop offset="0" stop-color="{CY}"/><stop offset=".55" stop-color="{VI}"/><stop offset="1" stop-color="{SU}"/></linearGradient>
<linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0B1B3F"/><stop offset="1" stop-color="{MID}"/></linearGradient>
<pattern id="px" width="8" height="8" patternUnits="userSpaceOnUse"><rect width="1" height="1" fill="{CY}" opacity=".18"/></pattern>
<filter id="glow" x="-20%" y="-50%" width="140%" height="200%"><feGaussianBlur stdDeviation="3" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
</defs>'''

ICONS = {
 'reel':  ["XX..XX..XX", "XXXXXXXXXX", "..........", "XXXXXXXXXX", "X........X", "X..X.....X", "X..XXX...X", "X..XXXXX.X", "X..XXX...X", "XXXXXXXXXX"],
 'plug':  ["..X....X..", "..X....X..", ".XXXXXXXX.", ".X......X.", ".X......X.", "..X....X..", "...XXXX...", "....XX....", "....XX....", "....XX...."],
 'fx':    ["....X.....", "...XXX....", "XXXXXXXXX.", ".XXXXXXX..", "..XXXXX...", ".XXX.XXX..", ".XX...XX..", "X.......X.", "..........", ".........."],
 'text':  ["XXXXXXXXXX", "XXXXXXXXXX", "....XX....", "....XX....", "....XX....", "....XX....", "....XX....", "....XX....", "...XXXX...", ".........."],
 'up':    ["....XX....", "...XXXX...", "..XXXXXX..", ".XX.XX.XX.", "....XX....", "....XX....", "....XX....", "X...XX...X", "X........X", "XXXXXXXXXX"],
 'out':   ["XXXXXXXX..", "X......XX.", "X..XX..X.X", "X..XXX.XXX", "X..XX....X", "X........X", "X.XXXXXX.X", "X........X", "X........X", "XXXXXXXXXX"],
 'office':["....XX....", "...XXXX...", "..XXXXXX..", "XXXXXXXXXX", "X.X.XX.X.X", "XXXXXXXXXX", "X.X.XX.X.X", "XXXXXXXXXX", "X.X.XX.X.X", "XXXXXXXXXX"],
 'phone': ["XXX.......", "XXXX......", "XXX.......", ".XX.......", ".XXX......", "..XXX.....", "...XXX.XXX", "....XXXXXX", ".....XXXXX", "......XXX."],
 'mic':   ["...XXXX...", "..XXXXXX..", "..XXXXXX..", "..XXXXXX..", "X.XXXXXX.X", "X..XXXX..X", ".X......X.", "..XXXXXX..", "....XX....", "..XXXXXX.."],
 'book':  ["XXXX..XXXX", "X..XXXX..X", "X.X.XX.X.X", "X..X..X..X", "X.X.XX.X.X", "X..X..X..X", "X.X.XX.X.X", "X...XX...X", "XXXXXXXXXX", ".........."],
 'shield':["XXXXXXXXXX", "X........X", "X...XX...X", "X..XXXX..X", "X...XX...X", "X...XX...X", ".X......X.", "..X....X..", "...X..X...", "....XX...."],
 'chart': [".......XX.", ".......XX.", "....XX.XX.", "....XX.XX.", ".XX.XX.XX.", ".XX.XX.XX.", ".XX.XX.XX.", ".XX.XX.XX.", "..........", "XXXXXXXXXX"],
 'chip':  ["..X.X.X...", ".XXXXXXX..", "XX.....XX.", ".X.XXX.X..", "XX.X.X.XX.", ".X.XXX.X..", "XX.....XX.", ".XXXXXXX..", "..X.X.X...", ".........."],
 'brain': ["..XXXXX...", ".XX.X.XX..", "XX..X..XX.", "X.XXXXX.X.", "XX..X..XX.", "X.XXXXX.X.", "XX..X..XX.", ".XX.X.XX..", "..XXXXX...", "....X....."],
}


def _w(name, s):
    os.makedirs(OUT, exist_ok=True)
    open(os.path.join(OUT, name), 'w', encoding='utf-8').write(s)


def e(t):
    return html.escape(t)


def nav(key, label, col=CY):
    wd = 40 + len(label) * 13
    _w(f'nav-{key}.svg', f'''<svg xmlns="http://www.w3.org/2000/svg" width="{wd}" height="44" viewBox="0 0 {wd} 44">{DEFS}
<rect x="1.5" y="1.5" width="{wd-3}" height="41" rx="8" fill="url(#bg)" stroke="{col}" stroke-width="2"/>
<rect x="1.5" y="1.5" width="{wd-3}" height="41" rx="8" fill="url(#px)"/>
<rect x="8" y="35" width="{wd-16}" height="2" fill="{col}" opacity=".6"><animate attributeName="opacity" values=".2;.9;.2" dur="2.4s" repeatCount="indefinite"/></rect>
<text x="{wd/2}" y="27" text-anchor="middle" {FONT} font-size="15" font-weight="700" fill="{INK}" letter-spacing="2">{e(label)}</text></svg>''')


def section(fn, num, title, sub):
    _w(fn, f'''<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="96" viewBox="0 0 1000 96">{DEFS}
<rect width="1000" height="96" rx="12" fill="url(#bg)"/><rect width="1000" height="96" rx="12" fill="url(#px)"/>
<text x="28" y="62" {FONT} font-size="44" font-weight="800" fill="url(#g)" filter="url(#glow)">{num}</text>
<text x="112" y="46" {FONT} font-size="24" font-weight="800" fill="{INK}" letter-spacing="3">{e(title)}</text>
<text x="112" y="72" {FONT} font-size="14" fill="{CY}" opacity=".85">// {e(sub)}</text>
<rect x="112" y="84" width="860" height="2" fill="url(#g)" opacity=".7"/>
<rect x="112" y="82" width="40" height="6" rx="3" fill="{SU}" filter="url(#glow)"><animate attributeName="x" values="112;932;112" dur="6s" repeatCount="indefinite"/></rect>
<circle cx="965" cy="30" r="5" fill="{GR}"><animate attributeName="opacity" values="1;.25;1" dur="1.6s" repeatCount="indefinite"/></circle>
</svg>''')


def pulse(fn='pulse.svg'):
    p = 'M0 11 H380 L395 3 L410 19 L425 7 L440 15 L455 11 H1000'
    _w(fn, f'''<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="22" viewBox="0 0 1000 22">{DEFS}
<path d="{p}" fill="none" stroke="url(#g)" stroke-width="2"/>
<circle r="4" fill="{SU}" filter="url(#glow)"><animateMotion dur="4s" repeatCount="indefinite" path="{p}"/></circle></svg>''')


def ticker(fn, items, tag='LIVE'):
    seg = e('   ◆   '.join(items) + '   ◆   ')
    _w(fn, f'''<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="40" viewBox="0 0 1000 40">{DEFS}
<rect width="1000" height="40" rx="8" fill="url(#bg)" stroke="{CY}" stroke-opacity=".35"/>
<clipPath id="c"><rect x="120" y="0" width="870" height="40"/></clipPath>
<rect x="8" y="8" width="104" height="24" rx="5" fill="{CO}"/><text x="60" y="25" text-anchor="middle" {FONT} font-size="12" font-weight="800" fill="{MID}">{e(tag)}</text>
<g clip-path="url(#c)"><text y="26" {FONT} font-size="14" fill="{INK}">
<tspan x="0">{seg}{seg}</tspan>
<animate attributeName="x" from="130" to="-1900" dur="28s" repeatCount="indefinite"/></text></g></svg>''')


def pipeline(fn, labels, subs):
    n = len(labels); xs = [90 + i * (820 / (n - 1)) for i in range(n)]
    nodes = ''
    for i, (x, l, s) in enumerate(zip(xs, labels, subs)):
        col = [CY, VI, SU, CO, CY, SU][i % 6]
        nodes += f'''<g><rect x="{x-62}" y="70" width="124" height="74" rx="10" fill="url(#bg)" stroke="{col}" stroke-width="2"><animate attributeName="stroke-opacity" values=".3;1;.3" dur="{n*0.8}s" begin="{i*0.8}s" repeatCount="indefinite"/></rect>
<text x="{x}" y="100" text-anchor="middle" {FONT} font-size="13" font-weight="800" fill="{INK}">{e(l)}</text>
<text x="{x}" y="122" text-anchor="middle" {FONT} font-size="10.5" fill="{col}">{e(s)}</text>
<text x="{x}" y="58" text-anchor="middle" {FONT} font-size="11" fill="{INK}" opacity=".5">0{i+1}</text></g>'''
    path = 'M' + ' L'.join(f'{x} 107' for x in xs)
    _w(fn, f'''<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="170" viewBox="0 0 1000 170">{DEFS}
<rect width="1000" height="170" rx="14" fill="url(#bg)"/><rect width="1000" height="170" rx="14" fill="url(#px)"/>
<path d="{path}" stroke="{CY}" stroke-opacity=".8" stroke-width="3" stroke-dasharray="6 6" fill="none"><animate attributeName="stroke-dashoffset" from="24" to="0" dur="1s" repeatCount="indefinite"/></path>
{nodes}
<circle r="6" fill="{SU}" filter="url(#glow)"><animateMotion dur="{n*0.8}s" repeatCount="indefinite" path="{path}"/></circle></svg>''')


def stats(fn, cards):
    g = ''
    for i, (big, small, col) in enumerate(cards):
        x = 10 + i * 247
        g += f'''<rect x="{x}" y="10" width="233" height="110" rx="12" fill="url(#bg)" stroke="{col}" stroke-width="2"/>
<rect x="{x}" y="10" width="233" height="110" rx="12" fill="url(#px)"/>
<text x="{x+116}" y="66" text-anchor="middle" {FONT} font-size="32" font-weight="800" fill="{col}" filter="url(#glow)">{e(big)}</text>
<text x="{x+116}" y="96" text-anchor="middle" {FONT} font-size="12" fill="{INK}" letter-spacing="1.5">{e(small)}</text>'''
    _w(fn, f'<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="130" viewBox="0 0 1000 130">{DEFS}{g}</svg>')


def card(fn, icon, title, lines, col):
    px = ''.join(f'<rect x="{30+c*7}" y="{36+r*7}" width="7" height="7" fill="{col}"/>' for r, row in enumerate(ICONS[icon]) for c, ch in enumerate(row) if ch == 'X')
    t = ''.join(f'<text x="128" y="{88+i*22}" {FONT} font-size="13.5" fill="{INK}" opacity=".85">{e(l)}</text>' for i, l in enumerate(lines))
    _w(fn, f'''<svg xmlns="http://www.w3.org/2000/svg" width="480" height="170" viewBox="0 0 480 170">{DEFS}
<rect x="1.5" y="1.5" width="477" height="167" rx="14" fill="url(#bg)" stroke="{col}" stroke-width="2"/><rect x="1.5" y="1.5" width="477" height="167" rx="14" fill="url(#px)"/>
<g filter="url(#glow)">{px}<animate attributeName="opacity" values="1;.6;1" dur="3s" repeatCount="indefinite"/></g>
<text x="128" y="54" {FONT} font-size="19" font-weight="800" fill="{col}" letter-spacing="1">{e(title)}</text>{t}</svg>''')


def badge(label, msg, col, logo=None):
    import urllib.parse as u
    s = f'https://img.shields.io/badge/{u.quote(label, safe="")}-{u.quote(msg, safe="")}-{col}?style=for-the-badge&labelColor=07132D'
    if logo:
        s += f'&logo={logo}&logoColor=white'
    return s


def wrap(text, width=33):
    out, cur = [], ''
    for w in text.split():
        if len(cur) + len(w) + (1 if cur else 0) > width:
            out.append(cur); cur = w
        else:
            cur = (cur + ' ' + w).strip()
    if cur:
        out.append(cur)
    return out[:3]


# ---------------------------------------------------------------------------
# BANNER ANIMADO (hero): imagen incrustada con zoom de cine, escaneo láser, glitch,
# marco HUD, rejilla en movimiento, partículas y texto que se escribe solo.
def _b64(path, w=980, q=80, png=False):
    import base64, io
    from PIL import Image
    im = Image.open(path)
    im = im.convert('RGBA' if png else 'RGB')
    if im.width > w:
        im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    b = io.BytesIO()
    im.save(b, 'WEBP', quality=q, method=6); mime = 'webp'
    return f'data:image/{mime};base64,' + base64.b64encode(b.getvalue()).decode(), im.size


def hero_banner(fn, img, title, subtitle, chips, kicker='', focus='xMidYMid', mascot=None, eq=False, seed=7):
    """Banner 1280×480. title: lista de 1-2 líneas. chips: textos cortos de estado."""
    import random
    rnd = random.Random(seed)
    W, H = 1280, 480
    px, py, pw, ph = 640, 50, 600, 380            # panel de la imagen (monitor)
    imgs = img if isinstance(img, (list, tuple)) else [img]
    datas = [_b64(i, w=640, q=72)[0] for i in imgs]
    N = len(datas); slot = 4.0; dur = N * slot
    mdata = _b64(mascot, w=360, png=True)[0] if mascot else None
    fs = min(64, int(540 / (max(len(t) for t in title) * 0.82)))
    T = ''.join(f'<text x="56" y="{170 + i*74}" {_TF} font-size="{fs}" font-weight="900" fill="url(#g)" filter="url(#glow)" letter-spacing="2">{e(t)}</text>' for i, t in enumerate(title))
    G1 = ''.join(f'<text x="56" y="{170 + i*74}" {_TF} font-size="{fs}" font-weight="900" fill="{CY}" opacity="0" letter-spacing="2">{e(t)}'
                 f'<animate attributeName="opacity" values="0;0;.85;0;.7;0;0" keyTimes="0;.86;.87;.89;.9;.92;1" dur="5s" repeatCount="indefinite"/>'
                 f'<animate attributeName="x" values="56;56;50;62;53;56;56" keyTimes="0;.86;.87;.89;.9;.92;1" dur="5s" repeatCount="indefinite"/></text>' for i, t in enumerate(title))
    G2 = G1.replace(CY, '#FF2BD6').replace('values="56;56;50;62;53;56;56"', 'values="56;56;63;49;60;56;56"')
    ly = 170 + (len(title) - 1) * 74
    sub_w = min(560, int(sum(19 if ord(ch) > 0x2E80 else 11 for ch in subtitle) + 34))
    chip = ''
    cx = 56
    for i, c in enumerate(chips):
        w = 26 + sum(15.5 if ord(ch) > 0x2E80 else 8.4 for ch in c)
        col = [GR, CY, SU, VI, CO][i % 5]
        chip += (f'<g><rect x="{cx}" y="{ly+98}" width="{w:.0f}" height="30" rx="15" fill="{MID}" fill-opacity=".75" stroke="{col}" stroke-width="1.5"/>'
                 f'<circle cx="{cx+14}" cy="{ly+113}" r="4" fill="{col}"><animate attributeName="opacity" values="1;.2;1" dur="{1.2+i*.3:.1f}s" repeatCount="indefinite"/></circle>'
                 f'<text x="{cx+24}" y="{ly+118}" {FONT} font-size="12.5" font-weight="700" fill="{INK}" letter-spacing="1">{e(c)}</text></g>')
        cx += w + 10
    parts = ''.join(f'<circle cx="{rnd.randint(10, W-10)}" cy="{H+10}" r="{rnd.choice([1, 1.5, 2, 2.5])}" fill="{rnd.choice([CY, SU, VI, INK])}" opacity=".8">'
                    f'<animate attributeName="cy" from="{H+10}" to="-10" dur="{rnd.uniform(6, 14):.1f}s" begin="-{rnd.uniform(0, 14):.1f}s" repeatCount="indefinite"/>'
                    f'<animate attributeName="opacity" values="0;.9;0" dur="{rnd.uniform(6, 14):.1f}s" begin="-{rnd.uniform(0, 14):.1f}s" repeatCount="indefinite"/></circle>' for _ in range(34))
    grid = ''.join(f'<line x1="{640 + (i-10)*24}" y1="{H}" x2="{640 + (i-10)*110}" y2="{H+0}" />' for i in range(0))
    vlines = ''.join(f'<line x1="{x}" y1="300" x2="{640 + (x-640)*3.2:.0f}" y2="{H}" stroke="{CY}" stroke-opacity=".18"/>' for x in range(0, 1281, 64))
    hl = ''.join(f'<line x1="0" x2="{W}" y1="{y}" y2="{y}" stroke="{CY}" stroke-opacity=".16"><animate attributeName="y1" values="{y};{y+36}" dur="2.2s" repeatCount="indefinite"/><animate attributeName="y2" values="{y};{y+36}" dur="2.2s" repeatCount="indefinite"/></line>' for y in range(300, H, 36))
    corners = ''.join(f'<path d="{d}" fill="none" stroke="{CY}" stroke-width="3"><animate attributeName="stroke" values="{CY};{SU};{CY}" dur="3s" repeatCount="indefinite"/></path>' for d in [
        f'M{px-14} {py+30} V{py-14} H{px+30}', f'M{px+pw-30} {py-14} H{px+pw+14} V{py+30}', f'M{px-14} {py+ph-30} V{py+ph+14} H{px+30}', f'M{px+pw-30} {py+ph+14} H{px+pw+14} V{py+ph-30}'])
    eqb = ''
    if eq:
        for i in range(24):
            hgt = rnd.randint(8, 34)
            eqb += f'<rect x="{px+20+i*24}" y="{py+ph-20-hgt}" width="14" height="{hgt}" rx="3" fill="{SU}" opacity=".55"><animate attributeName="height" values="{hgt};{rnd.randint(6,40)};{rnd.randint(8,30)};{hgt}" dur="{rnd.uniform(.8,1.6):.2f}s" repeatCount="indefinite"/><animate attributeName="y" values="{py+ph-20-hgt};{py+ph-20-rnd.randint(6,40)};{py+ph-20-rnd.randint(8,30)};{py+ph-20-hgt}" dur="{rnd.uniform(.8,1.6):.2f}s" repeatCount="indefinite"/></rect>'
    masc = (f'<g><image href="{mdata}" x="{px+pw-230}" y="{py+ph-300}" width="250" height="300" preserveAspectRatio="xMidYMax meet">'
            f'<animateTransform attributeName="transform" type="translate" values="0 0;0 -12;0 0" dur="3.2s" repeatCount="indefinite"/></image></g>') if mdata else ''
    def _op(i):
        if N == 1: return ''
        f = 0.6 / dur; A, B = i * slot / dur, (i + 1) * slot / dur
        pts = [(0, 1), (B - f, 1), (B, 0), (1 - f, 0), (1, 1)] if i == 0 else [(0, 0), (A - f, 0), (A, 1), (B - f, 1), (B, 0)] + ([] if B >= 1 else [(1, 0)])
        return f'<animate attributeName="opacity" values="{";".join(str(v) for _, v in pts)}" keyTimes="{";".join(f"{t:.4f}" for t, _ in pts)}" dur="{dur}s" repeatCount="indefinite"/>'
    SLIDES = ''.join(f'<use href="#pic{i}" x="{-pw/2}" y="{-ph/2}" opacity="{1 if i == 0 else 0}">{_op(i)}</use>' for i in range(N))
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{DEFS}
<defs>
{''.join(f'<image id="pic{i}" href="{d}" x="0" y="0" width="{pw}" height="{ph}" preserveAspectRatio="{focus} slice"/>' for i, d in enumerate(datas))}
<clipPath id="panel"><rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="14"/></clipPath>
<filter id="blur"><feGaussianBlur stdDeviation="26"/></filter>
<filter id="tint"><feColorMatrix type="matrix" values="0 0 0 0 0  0 .9 0 0 .55  0 0 1 0 .9  0 0 0 .9 0"/></filter>
<linearGradient id="fade" x1="0" x2="1"><stop offset="0" stop-color="{MID}" stop-opacity=".97"/><stop offset=".5" stop-color="{MID}" stop-opacity=".82"/><stop offset="1" stop-color="{MID}" stop-opacity=".35"/></linearGradient>
<linearGradient id="beam" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{CY}" stop-opacity="0"/><stop offset=".5" stop-color="{CY}" stop-opacity=".55"/><stop offset="1" stop-color="{CY}" stop-opacity="0"/></linearGradient>
<pattern id="scan" width="4" height="4" patternUnits="userSpaceOnUse"><rect width="4" height="1" fill="#000" opacity=".35"/></pattern>
<clipPath id="typing"><rect x="56" y="{ly+30}" width="0" height="40"><animate attributeName="width" values="0;{sub_w};{sub_w};0" keyTimes="0;.35;.9;1" dur="9s" repeatCount="indefinite"/></rect></clipPath>
</defs>
<rect width="{W}" height="{H}" fill="{MID}"/>
<use href="#pic0" transform="translate(-80 -60) scale(2.4)" filter="url(#blur)" opacity=".55"/>
<rect width="{W}" height="{H}" fill="url(#fade)"/>
<rect width="{W}" height="{H}" fill="url(#px)" opacity=".7"/>
<g>{vlines}{hl}</g>
<g clip-path="url(#panel)">
  <g transform="translate({px+pw/2} {py+ph/2})"><g><animateTransform attributeName="transform" type="scale" values="1;1.1;1" dur="22s" repeatCount="indefinite"/>
  {SLIDES}
  <g opacity="0"><use href="#pic0" x="{-pw/2+10}" y="{-ph/2}" filter="url(#tint)"/><animate attributeName="opacity" values="0;0;.7;0;.5;0;0" keyTimes="0;.6;.61;.63;.64;.66;1" dur="7s" repeatCount="indefinite"/></g></g></g>
  {masc}
  {eqb}
  <rect x="{px}" y="{py}" width="{pw}" height="{ph}" fill="url(#scan)"/>
  <rect x="{px}" y="{py-80}" width="{pw}" height="80" fill="url(#beam)"><animate attributeName="y" values="{py-80};{py+ph}" dur="3.6s" repeatCount="indefinite"/></rect>
  <rect x="{px}" y="{py}" width="{pw}" height="{ph}" fill="none" stroke="{INK}" stroke-opacity=".08"/>
</g>
<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="14" fill="none" stroke="url(#g)" stroke-width="2.5" stroke-dasharray="70 30"><animate attributeName="stroke-dashoffset" from="0" to="-400" dur="6s" repeatCount="indefinite"/></rect>
{corners}
<text x="{px+18}" y="{py+ph-14}" {FONT} font-size="11" fill="{INK}" opacity=".75">REC ● 4K · 25FPS</text>
<circle cx="{px+pw-22}" cy="{py+22}" r="6" fill="#FF2B4A"><animate attributeName="opacity" values="1;.15;1" dur="1.2s" repeatCount="indefinite"/></circle>
<text x="{px+pw-34}" y="{py+27}" text-anchor="end" {FONT} font-size="12" font-weight="800" fill="{INK}">LIVE</text>
<text x="56" y="80" {FONT} font-size="13" fill="{CY}" letter-spacing="4">{e(kicker)}</text>
<rect x="56" y="92" width="0" height="3" fill="url(#g)"><animate attributeName="width" values="0;320;320;0" keyTimes="0;.3;.9;1" dur="6s" repeatCount="indefinite"/></rect>
{T}{G1}{G2}
<g clip-path="url(#typing)"><text x="56" y="{ly+58}" {FONT} font-size="18" fill="{INK}">&gt; {e(subtitle)}</text></g>
<rect x="56" y="{ly+42}" width="10" height="20" fill="{SU}"><animate attributeName="x" values="56;{56+sub_w};{56+sub_w};56" keyTimes="0;.35;.9;1" dur="9s" repeatCount="indefinite"/><animate attributeName="opacity" values="1;0;1" dur=".8s" repeatCount="indefinite"/></rect>
{chip}
{parts}
<rect x="1.5" y="1.5" width="{W-3}" height="{H-3}" rx="18" fill="none" stroke="{CY}" stroke-opacity=".35" stroke-width="2"/>
</svg>'''
    _w(fn, svg)
    return len(svg)


_TF = "font-family=\"'Arial Black','Segoe UI Black','Helvetica Neue',Impact,sans-serif\""


def donut(fn, title, items, total_label='TOTAL'):
    """Anillo animado: gira, los segmentos se dibujan, una luz orbita y la leyenda se llena. items: [(nombre, valor)]."""
    import math
    W, H = 1000, 460; cx, cy, r = 250, 240, 150; C = 2 * math.pi * r
    tot = sum(v for _, v in items)
    pal = [CY, VI, SU, CO, GR, '#FF2BD6', '#3D8BFF', '#FFE45C', '#9B7BFF', '#00FFC6', '#FF8A3D', '#5CF2FF', '#C04BFF', '#FFC23D', '#4BFF8A', '#FF5C7A']
    segs, off = '', 0
    for i, (n, v) in enumerate(items):
        L = C * v / tot; col = pal[i % len(pal)]
        segs += (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{col}" stroke-width="46" stroke-dasharray="{max(L-2,1):.1f} {C:.1f}" stroke-dashoffset="{-off:.1f}" filter="url(#glow)">'
                 f'<animate attributeName="stroke-dasharray" values="0 {C:.1f};{max(L-2,1):.1f} {C:.1f};{max(L-2,1):.1f} {C:.1f};0 {C:.1f}" keyTimes="0;.18;.9;1" dur="12s" begin="{i*0.06:.2f}s" repeatCount="indefinite"/>'
                 f'<animate attributeName="stroke-width" values="46;54;46" dur="{2+i%4*0.5}s" repeatCount="indefinite"/></circle>')
        off += L
    rot = f'<animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" to="360 {cx} {cy}" dur="40s" repeatCount="indefinite"/>'
    orbit = f'M{cx} {cy-r-44} a{r+44} {r+44} 0 1 1 -0.01 0'
    leg = ''
    cols = 2; per = math.ceil(len(items) / cols)
    for i, (n, v) in enumerate(items):
        col = pal[i % len(pal)]; x = 470 + (i // per) * 260; y = 70 + (i % per) * 44
        bw = 150 * v / max(vv for _, vv in items)
        leg += (f'<rect x="{x}" y="{y-12}" width="12" height="12" rx="3" fill="{col}"/>'
                f'<text x="{x+20}" y="{y-1}" {FONT} font-size="13" fill="{INK}">{e(n)}</text>'
                f'<text x="{x+235}" y="{y-1}" text-anchor="end" {FONT} font-size="13" font-weight="800" fill="{col}">{v}</text>'
                f'<rect x="{x+20}" y="{y+6}" width="{bw:.0f}" height="4" rx="2" fill="{col}" opacity=".8"><animate attributeName="width" values="0;{bw:.0f};{bw:.0f};0" keyTimes="0;.2;.9;1" dur="12s" begin="{i*0.08:.2f}s" repeatCount="indefinite"/></rect>')
    ticks = ''.join(f'<line x1="{cx + (r+28)*math.cos(a):.1f}" y1="{cy + (r+28)*math.sin(a):.1f}" x2="{cx + (r+36)*math.cos(a):.1f}" y2="{cy + (r+36)*math.sin(a):.1f}" stroke="{CY}" stroke-opacity=".5" stroke-width="2"/>' for a in [k * math.pi / 30 for k in range(60)])
    _w(fn, f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{DEFS}
<rect width="{W}" height="{H}" rx="16" fill="url(#bg)"/><rect width="{W}" height="{H}" rx="16" fill="url(#px)"/>
<text x="30" y="40" {FONT} font-size="18" font-weight="800" fill="{INK}" letter-spacing="2">{e(title)}</text>
<g>{rot}<g transform="rotate(-90 {cx} {cy})">{segs}</g></g>
<g opacity=".7"><animateTransform attributeName="transform" type="rotate" from="360 {cx} {cy}" to="0 {cx} {cy}" dur="24s" repeatCount="indefinite"/>{ticks}</g>
<circle cx="{cx}" cy="{cy}" r="{r+44}" fill="none" stroke="url(#g)" stroke-width="1.5" stroke-dasharray="4 10"/>
<circle r="7" fill="{SU}" filter="url(#glow)"><animateMotion dur="6s" repeatCount="indefinite" path="{orbit}"/></circle>
<circle r="5" fill="{CY}" filter="url(#glow)"><animateMotion dur="9s" begin="-3s" repeatCount="indefinite" path="{orbit}"/></circle>
<circle cx="{cx}" cy="{cy}" r="{r-40}" fill="{MID}" stroke="{CY}" stroke-opacity=".4"><animate attributeName="stroke-opacity" values=".2;.9;.2" dur="2.4s" repeatCount="indefinite"/></circle>
<text x="{cx}" y="{cy+6}" text-anchor="middle" {FONT} font-size="58" font-weight="800" fill="url(#g)" filter="url(#glow)">{tot}</text>
<text x="{cx}" y="{cy+36}" text-anchor="middle" {FONT} font-size="12" fill="{INK}" letter-spacing="3">{e(total_label)}</text>
{leg}
</svg>''')
