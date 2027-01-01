"""Extra ad layouts, set 68 (added 2027-01-01).

ad_penguins — carousel on a tangerine winter sky with white ice and periwinkle water: a row of look-alike PENGUINS with the same
          name sign, one of them with a mint scarf (new illustration type). Business problem: several businesses share a similar
          name, so somebody who only knows the name can land on another one. Fictional dance studio ("המחשה").
          Route (discover -> follow -> keep seeing -> understand the offer -> maybe reach out or buy) is five ice floes.
          ForGrow only with the approved wording. No results, no dashboards, no chats, no real brands. Original logo on navy.
"""
from render import logo
from ads_extra28 import label
from ads_extra31 import heart, qbubble, MINT, MINT_L, INK, GREY
from ads_extra66 import at, bubble, folk, limb

SKY, SKY2, ICE, ICE_D, SEA, SEA_D = "#FFA55C", "#FFE3C2", "#FFFFFF", "#C9DDF7", "#8799DB", "#6C80CB"
BODY, BEAK, YEL, WHITE, SUB, LAV = "#2B3A86", "#FF7F3F", "#FFD25E", "#FFFFFF", "#26336F", "#C5CBEE"
ST = f"stroke='{INK}' stroke-width='5' stroke-linejoin='round' stroke-linecap='round'"


def rtext(x, y, t, size=50, fill=INK, weight=900):
    """Right-aligned Hebrew text; x is the right edge."""
    return f"<text x='{x}' y='{y}' font-family='Heebo' font-weight='{weight}' font-size='{size}' text-anchor='start' direction='rtl' fill='{fill}'>{t}</text>"


def penguin(x, y, s=1, scarf=False, mood="ok", up=False, body=BODY, a=0, look=0):
    """Penguin; feet at (x, y), about 400 high."""
    g = ""
    for d in (-1, 1):
        g += f"<path d='M {d * 20},-8 Q {d * 16},-34 {d * 48},-34 Q {d * 92},-26 {d * 92},-4 Q {d * 56},8 {d * 20},-8 Z' fill='{BEAK}' {ST}/>"
        g += (f"<path d='M {d * 96},-232 Q {d * 178},-262 {d * 186},-336 Q {d * 120},-322 {d * 84},-280 Z' fill='{body}' {ST}/>" if up else
              f"<path d='M {d * 98},-236 Q {d * 156},-170 {d * 140},-92 Q {d * 104},-110 {d * 92},-160 Z' fill='{body}' {ST}/>")
    g += f"<path d='M 0,-400 C 78,-400 100,-340 102,-280 C 128,-190 132,-20 0,-20 C -132,-20 -128,-190 -102,-280 C -100,-340 -78,-400 0,-400 Z' fill='{body}' {ST}/>"
    g += f"<path d='M 0,-236 C 62,-236 88,-170 84,-116 C 80,-52 44,-34 0,-34 C -44,-34 -80,-52 -84,-116 C -88,-170 -62,-236 0,-236 Z' fill='{WHITE}' {ST}/>"
    g += f"<path d='M 0,-338 C 14,-372 74,-366 74,-312 C 74,-266 30,-254 0,-254 C -30,-254 -74,-266 -74,-312 C -74,-366 -14,-372 0,-338 Z' fill='{WHITE}' {ST}/>"
    for d in (-1, 1):
        g += f"<circle cx='{d * 34 + look}' cy='-316' r='11' fill='{INK}'/><circle cx='{d * 34 + look + 4}' cy='-320' r='4' fill='{WHITE}'/>"
        if scarf:
            g += f"<ellipse cx='{d * 54}' cy='-290' rx='12' ry='8' fill='{BEAK}' opacity='.45'/>"
        if mood == "hm":
            g += f"<path d='M {d * 20 + look},{-348} L {d * 48 + look},{-338}' stroke='{INK}' stroke-width='7' stroke-linecap='round'/>"
    g += f"<path d='M {-22 + look},-302 Q {look},-318 {22 + look},-302 Q {look},-262 {-22 + look},-302 Z' fill='{BEAK}' {ST}/>"
    if scarf:
        g += f"<path d='M 40,-236 L 86,-130 L 40,-116 L 14,-226 Z' fill='{MINT}' {ST}/><path d='M 50,-170 L 68,-178 M 58,-146 L 78,-152' stroke='{INK}' stroke-width='5'/>"
        g += f"<path d='M -104,-268 Q 0,-212 104,-268 L 110,-232 Q 0,-176 -110,-232 Z' fill='{MINT}' {ST}/>"
    return at(x, y, s, g, a)


def sign(x, y, w, h, lines, size=40, fill=WHITE, a=0, sub=None):
    """Board hung in front of a penguin; (x, y) = centre."""
    g = f"<rect x='{-w / 2}' y='{-h / 2}' width='{w}' height='{h}' rx='16' fill='{fill}' {ST}/>"
    y0 = -(len(lines) - 1) * size * .62 + size * .35
    for i, t in enumerate(lines):
        g += label(0, round(y0 + i * size * 1.24), t, INK, size)
    return at(x, y, 1, g, a)


def ice(y=1120, snow=True):
    g = '' if not snow else "".join(f"<g fill='{WHITE}'><circle cx='{a}' cy='{b}' r='{r}'/></g>" for a, b, r in ((60, 520, 9), (1010, 470, 11), (1030, 690, 7), (48, 760, 7), (560, 480, 7), (330, 540, 6), (770, 560, 9)))
    g += f"<path d='M -10,{y - 30} L 90,{y - 150} L 190,{y - 60} L 280,{y - 120} L 420,{y} H -10 Z M 1090,{y - 60} L 1000,{y - 170} L 900,{y - 70} L 830,{y - 110} L 690,{y} H 1090 Z' fill='{ICE_D}' {ST}/>"
    g += f"<rect x='-10' y='{y + 100}' width='1100' height='{1360 - y}' fill='{SEA}'/>"
    g += f"<path d='M -10,{y + 118} L 70,{y + 150} L 190,{y + 126} L 330,{y + 158} L 520,{y + 130} L 700,{y + 160} L 880,{y + 128} L 1090,{y + 154} V {y + 90} H -10 Z' fill='{ICE_D}' {ST}/>"
    return g + f"<path d='M -10,{y} H 1090 V {y + 104} L 880,{y + 86} L 700,{y + 116} L 520,{y + 88} L 330,{y + 116} L 190,{y + 84} L 70,{y + 108} L -10,{y + 80} Z' fill='{ICE}' {ST}/>"


def note(x, y, s=1, c=MINT):
    return at(x, y, s, f"<path d='M -22,26 V -44 L 34,-56 V 14' fill='none' stroke='{INK}' stroke-width='9' stroke-linejoin='round'/><ellipse cx='-36' cy='28' rx='19' ry='14' fill='{c}' {ST}/><ellipse cx='20' cy='16' rx='19' ry='14' fill='{c}' {ST}/>")


def floe(x, y, w, n, last=False):
    d = " stroke-dasharray='13 10'" if last else ""
    c = [MINT, YEL, MINT, YEL, WHITE][n - 1]
    g = f"<path d='M {-w},0 L {-w * .72},-36 L {w * .6},-40 L {w},-4 L {w * .76},36 L {-w * .66},38 Z' transform='translate(0 14)' fill='{SEA_D}'/>"
    g += f"<path d='M {-w},0 L {-w * .72},-36 L {w * .6},-40 L {w},-4 L {w * .76},36 L {-w * .66},38 Z' fill='{WHITE}' {ST}{d}/><circle r='34' cy='-2' fill='{c}' {ST}/>"
    return at(x, y, 1, g + label(0, 14, str(n), INK, 44))


def scene(sc):
    k = sc["kind"]
    if k == "intro":
        g = ice(1080)
        for x, sf in ((150, 0), (410, 0), (670, 1), (930, 0)):
            g += penguin(x, 1160, 1.0, bool(sf))
        for x, sf in ((150, 0), (410, 0), (670, 1), (930, 0)):
            g += sign(x, 1040, 232, 88, [sc["name"]], 40, MINT if sf else WHITE)
        g += f"<rect x='190' y='490' width='700' height='110' rx='55' fill='{WHITE}' {ST}/><circle cx='822' cy='540' r='22' fill='none' stroke='{INK}' stroke-width='9'/><path d='M 838,557 L 856,576' stroke='{INK}' stroke-width='10' stroke-linecap='round'/>"
        return g + rtext(770, 560, sc["name"], 50) + qbubble(252, 545, 34)
    if k == "four":
        g = ice(1080)
        for x, t, sf in zip((930, 670, 410, 150), sc["who"], (0, 1, 0, 0)):
            g += penguin(x, 1160, 1.0, bool(sf))
            g += f"<path d='M {x - 20},642 L {x},694 L {x + 20},642' fill='{YEL}' {ST}/><rect x='{x - 118}' y='530' width='236' height='114' rx='26' fill='{YEL}' {ST}/>" + label(x, 602, t, INK, 42)
            g += f"<path d='M {x - 16},643 H {x + 16}' stroke='{YEL}' stroke-width='7'/>"
        for x, sf in zip((930, 670, 410, 150), (0, 1, 0, 0)):
            g += sign(x, 1040, 232, 88, [sc["name"]], 40, MINT if sf else WHITE)
        return g
    if k == "wrong":
        g = ice(1080)
        g += folk(850, 1170, 380, GREY, "sad") + bubble(810, 600, 410, 190, sc["ask"], 46, (850, 770))
        g += penguin(290, 1170, 1.2, False, "hm") + sign(290, 1020, 250, 88, [sc["name"]], 42)
        return g + bubble(275, 570, 390, 170, sc["ans"], 46, (290, 690), YEL)
    if k == "plate":
        g = ice(1130, False)
        for i, (t, h, c) in enumerate(sc["parts"]):
            y = 560 + i * 148
            g += f"<rect x='420' y='{y - 62}' width='580' height='124' rx='24' fill='{c}' {ST}/>" + rtext(966, y + 19, t, 54)
            g += rtext(376, y + 16, h, 44) + f"<path d='M 414,{y} H 392' stroke='{INK}' stroke-width='8' stroke-linecap='round'/>"
        return g + penguin(170, 1230, .74, True) + bubble(660, 1040, 680, 150, sc["extra"], 42) + f"<path d='M 322,1016 L 272,1030 L 322,1058' fill='{WHITE}' {ST}/><path d='M 322,1019 V 1055' stroke='{WHITE}' stroke-width='7'/>"
    if k == "reach":
        g = ice(1090)
        for x in (90, 990):
            g += penguin(x, 1110, .6, False, body="#9AA6D6")
        g += penguin(540, 1170, 1.2, True, up=True, a=-5)
        for x, h in ((190, 300), (330, 340), (750, 340), (890, 300)):
            g += folk(x, 1175, h)
        return g + note(300, 720, 1.3) + note(790, 690, 1.3, YEL) + note(140, 800, .9, YEL) + note(940, 800, .9)
    if k == "route":
        P = [(890, 500), (790, 645), (890, 790), (790, 935), (890, 1080)]
        g = f"<rect x='-10' y='400' width='1100' height='960' fill='{SEA}'/><path d='M -10,400 H 1090' {ST}/>"
        g += "".join(f"<path d='M {x},{y} q 20,-14 40,0 t 40,0' fill='none' stroke='{WHITE}' stroke-width='6' stroke-linecap='round' opacity='.55'/>" for x, y in ((60, 470), (70, 690), (250, 590), (190, 880), (420, 1150), (620, 1180), (60, 1010)))
        for i, ((x, y), l) in enumerate(zip(P, sc["labels"])):
            g += floe(x, y, 104, i + 1, i == 4) + rtext(x - 124, y + 17, l, 52)
        return g + f"<path d='M 20,1216 L 60,1176 L 260,1170 L 310,1210 L 270,1250 L 60,1252 Z' fill='{WHITE}' {ST}/>" + penguin(165, 1222, .52, True, up=True)
    if k == "both":
        g = ice(1090) + penguin(540, 1175, 1.3, True, up=True)
        for x, h, f in ((110, 280, MINT_L), (265, 320, MINT), (815, 320, MINT), (970, 280, MINT_L)):
            g += folk(x, 1180, h, f)
        return g + heart(200, 790, 2.6, MINT, INK) + heart(880, 790, 2.6, MINT, INK)
    if k == "end":
        g = ice(1170, False)
        for x in (560, 705, 850, 995):
            g += penguin(x, 1225, .46, False, body="#9AA6D6")
        return g + penguin(230, 1290, .95, True, up=True) + note(450, 1010, 1.1)
    return ""


def ad_penguins(spec):
    slides = spec["slides"]; n = len(slides); out = []
    for i, s in enumerate(slides):
        end = s.get("layout") == "end"
        sc = {"kind": "end"} if end else s["scene"]
        wrap = (f"<style>.pg mark{{color:{INK};background:{MINT};border-radius:14px;padding:0 16px;-webkit-box-decoration-break:clone;box-decoration-break:clone}}</style>"
                f"<div class='pg' style='position:absolute;inset:0;overflow:hidden;color:{INK};background:linear-gradient(180deg,{SKY} 0%,{SKY} 26%,{SKY2} 82%)'>"
                f"<svg width='1080' height='1350' viewBox='0 0 1080 1350' style='position:absolute;inset:0'>{scene(sc)}</svg>")
        if end:
            out.append(wrap + f"""<div style='position:absolute;inset:0;padding:80px;display:flex;flex-direction:column;gap:32px'>
              <div><div style='background:{INK};border-radius:28px;padding:20px 32px;display:inline-flex'>{logo(110)}</div></div>
              <h2 style='font-size:{s.get('size', 66)}px;line-height:1.3'>{s['head']}</h2>
              <p style='font-size:36px;color:{INK};font-weight:700;line-height:1.4'>{s['body']}</p>
              <div><div style='display:inline-block;background:{INK};color:{WHITE};font-weight:900;font-size:46px;padding:24px 46px;border-radius:999px'>{s['cta']}</div></div>
              <div><span style='display:inline-block;font-size:28px;font-weight:700;padding:8px 22px;border-radius:999px;border:3px solid {INK};color:{INK}'>{s['tag']}</span></div></div></div>""")
            continue
        dots = "".join(f"<i style='flex:1;height:6px;border-radius:3px;background:{INK if k <= i else 'rgba(16,27,79,.22)'}'></i>" for k in range(n))
        st = (f"<div style='position:absolute;left:90px;top:{s.get('stamp_top', 520)}px;transform:rotate(-4deg);background:{WHITE};color:{INK};"
              f"border:4px solid {INK};border-radius:10px;padding:8px 30px;font-size:42px;font-weight:900'>{s['stamp']}</div>" if s.get("stamp") else "")
        out.append(wrap + f"""<div style='position:absolute;top:56px;left:80px;right:80px;display:flex;gap:10px'>{dots}</div>
          <div style='position:absolute;top:96px;right:80px;left:80px;display:flex;flex-direction:column;gap:14px'>
            <div style='font-size:32px;font-weight:900;color:{INK}'>{s['kicker']}</div>
            <h2 style='font-size:{s.get('size', 68)}px;line-height:1.24'>{s['head']}</h2>
            {f"<p style='font-size:36px;color:{INK};line-height:1.4;font-weight:700'>{s['body']}</p>" if s.get('body') else ''}</div>{st}
          <div style='position:absolute;bottom:26px;right:80px;left:80px;display:flex;justify-content:space-between;align-items:center'>
            <div style='background:{INK};border-radius:20px;padding:12px 20px;display:inline-flex'>{logo(58)}</div>
            <span style='font-size:26px;font-weight:700;background:{WHITE};color:{INK};border-radius:6px;padding:2px 12px'>{spec.get('note', 'המחשה')}</span></div></div>""")
    return out
