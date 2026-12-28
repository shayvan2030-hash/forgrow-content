"""Extra ad layouts, set 64 (added 2026-12-28).

ad_bubbles — carousel on a bubblegum-pink wall: SOAP BUBBLES with flowers inside (new illustration type).
          Business problem: STORIES ONLY — everything the owner posts disappears after a day, so whoever discovers the
          business tomorrow finds an almost empty profile. Fictional florist ("המחשה").
          Route (discover -> follow -> keep seeing -> understand the offer -> maybe reach out or buy) is five numbered bubbles.
          ForGrow only with the approved wording. No results, no dashboards, no chats, no real brands. Original logo on a navy tile.
"""
import math
from render import logo
from ads_extra28 import label, person
from ads_extra31 import heart, qbubble, MINT, MINT_L, INK, GREY

BG, BG2 = "#FFB9D2", "#FFDCE8"
TABLE, TABLE_D = "#8799DB", "#6C7FC8"
FILM, WHITE, SUB = "#E3F6FF", "#FFFFFF", "#33407F"
YEL, RED, LAV = "#FFD25E", "#F2557A", "#A98BEA"
ST = f"stroke='{INK}' stroke-width='5' stroke-linejoin='round' stroke-linecap='round'"


def flower(x, y, s=1.0, fill=RED, stem=70):
    g = f"<g transform='translate({x} {y}) scale({s})'>"
    if stem:
        g += f"<path d='M 0,0 V {stem}' stroke='{INK}' stroke-width='13' stroke-linecap='round'/><path d='M 0,0 V {stem}' stroke='{MINT}' stroke-width='6' stroke-linecap='round'/>"
    for k in range(6):
        a = math.radians(k * 60)
        g += f"<circle cx='{22 * math.cos(a):.1f}' cy='{22 * math.sin(a):.1f}' r='16' fill='{fill}' stroke='{INK}' stroke-width='4'/>"
    return g + f"<circle r='14' fill='{YEL if fill != YEL else WHITE}' stroke='{INK}' stroke-width='4'/></g>"


def bouquet(x, y, s=1.0):
    """Wrapped bouquet, (x, y) = middle."""
    g = f"<g transform='translate({x} {y}) scale({s})'>"
    for fx, fy, c in ((-46, -34, LAV), (46, -34, YEL), (0, -62, RED)):
        g += flower(fx, fy, 1, c, 60)
    return g + f"<path d='M -66,2 L 66,2 L 18,92 H -18 Z' fill='{WHITE}' {ST}/><path d='M -30,60 H 30' stroke='{MINT}' stroke-width='12' stroke-linecap='round'/></g>"


def bubble(cx, cy, r, inner="", fill=FILM, op=.85, dash=False):
    d = " stroke-dasharray='15 11'" if dash else ""
    return (f"<circle cx='{cx}' cy='{cy}' r='{r}' fill='{fill}' fill-opacity='{op}'/>" + inner +
            f"<circle cx='{cx}' cy='{cy}' r='{r}' fill='none' stroke='{INK}' stroke-width='5'{d}/>"
            f"<path d='M {cx - r * .74:.1f},{cy - r * .2:.1f} A {r * .77:.1f} {r * .77:.1f} 0 0 1 {cx - r * .2:.1f},{cy - r * .74:.1f}' fill='none' stroke='{WHITE}' stroke-width='{max(6, r * .09):.1f}' stroke-linecap='round'/>")


def pop(cx, cy, r, color=INK):
    g = ""
    for k in range(12):
        a = math.radians(k * 30 + 8)
        r2 = r * (1.18 if k % 2 else 1.0)
        g += f"<path d='M {cx + r * .72 * math.cos(a):.1f},{cy + r * .72 * math.sin(a):.1f} L {cx + r2 * math.cos(a):.1f},{cy + r2 * math.sin(a):.1f}' stroke='{color}' stroke-width='8' stroke-linecap='round'/>"
    return g


def table(y):
    return f"<rect x='-10' y='{y}' width='1100' height='{1370 - y}' fill='{TABLE}' {ST}/><path d='M 0,{y + 26} H 1080' stroke='{TABLE_D}' stroke-width='8'/>"


def wand(x, y, a=0, s=1.0):
    """Bubble wand, (x, y) = centre of the ring; the handle goes down."""
    return (f"<g transform='translate({x} {y}) rotate({a}) scale({s})'><path d='M 0,48 V 210' stroke='{INK}' stroke-width='28' stroke-linecap='round'/>"
            f"<path d='M 0,48 V 210' stroke='{MINT}' stroke-width='18' stroke-linecap='round'/>"
            f"<circle r='44' fill='{FILM}' fill-opacity='.8' stroke='{INK}' stroke-width='26'/><circle r='44' fill='none' stroke='{MINT}' stroke-width='16'/></g>")


def bottle(x, by, s=1.0):
    return (f"<g transform='translate({x} {by}) scale({s})'><path d='M -70,0 V -150 Q -70,-185 -40,-190 V -214 H 40 V -190 Q 70,-185 70,-150 V 0 Z' fill='{WHITE}' {ST}/>"
            f"<rect x='-70' y='-130' width='140' height='88' fill='{MINT}' {ST}/>"
            f"<circle cx='-22' cy='-80' r='18' fill='{FILM}' {ST}/><circle cx='24' cy='-94' r='12' fill='{FILM}' {ST}/></g>")


def vase(x, by, s=1.0, fill=MINT):
    g = f"<g transform='translate({x} {by}) scale({s})'>"
    for fx, fy, c in ((-44, -190, LAV), (44, -190, YEL), (0, -224, RED)):
        g += flower(fx, fy, 1, c, 120)
    return g + f"<path d='M -52,-118 H 52 Q 36,-90 58,-58 Q 70,-20 44,0 H -44 Q -70,-20 -58,-58 Q -36,-90 -52,-118 Z' fill='{fill}' {ST}/></g>"


def face(x, y, s=1.0, mood=1):
    return "".join(f"<circle cx='{x + d * s}' cy='{y}' r='{6.5 * s}' fill='{INK}'/>" for d in (-16, 16)) + (
        f"<path d='M {x - 14 * s},{y + 20 * s} q {14 * s},{12 * mood * s} {28 * s},0' fill='none' stroke='{INK}' stroke-width='{4.5 * s}' stroke-linecap='round'/>")


def scene(sc):
    k = sc["kind"]
    if k == "intro":
        g = table(1090) + person(845, 1090, 430, MINT) + face(833, 742, 1.5)
        g += bubble(255, 800, 185, bouquet(255, 800, 1.5)) + bubble(500, 560, 100, flower(500, 545, 1.2, YEL, 40))
        g += bubble(520, 960, 72, flower(520, 960, 1.1, LAV, 0)) + bubble(770, 540, 54) + bubble(100, 555, 46) + bubble(925, 560, 28)
        return g + wand(655, 850, -14) + bottle(180, 1200, .95)
    if k == "gone":
        g = table(1090)
        g += bubble(785, 780, 185, bouquet(785, 780, 1.5)) + pop(270, 780, 185)
        g += "".join(f"<ellipse cx='{x}' cy='{y}' rx='17' ry='10' transform='rotate({a} {x} {y})' fill='{c}' stroke='{INK}' stroke-width='4'/>" for x, y, a, c in
                     ((205, 1060, 20, RED), (290, 1072, -30, LAV), (350, 1052, 45, YEL), (250, 840, 30, RED), (310, 740, -20, LAV)))
        g += f"<path d='M 560,780 H 490 M 512,756 L 488,780 L 512,804' fill='none' stroke='{INK}' stroke-width='10' stroke-linecap='round' stroke-linejoin='round'/>"
        return g + label(785, 1180, "בבוקר", INK, 56) + label(270, 1180, "למחרת", INK, 56)
    if k == "empty":
        g = table(1090)
        g += f"<rect x='300' y='500' width='480' height='500' rx='34' fill='{WHITE}' {ST}/><circle cx='700' cy='575' r='42' fill='{MINT}' {ST}/>"
        g += f"<path d='M 630,560 H 470 M 630,594 H 530' stroke='{GREY}' stroke-width='16' stroke-linecap='round'/>"
        for r in range(2):
            for c in range(3):
                g += f"<rect x='{328 + c * 144}' y='{650 + r * 165}' width='136' height='150' rx='12' fill='{BG2}' stroke='{SUB}' stroke-width='4' stroke-dasharray='12 10'/>"
        g += flower(684, 725, 1, RED, 0)
        for x, h in ((140, 330), (940, 330)):
            g += person(x, 1200, h, GREY) + qbubble(x, 1200 - h - 64, 48)
        return g
    if k == "stays":
        g = table(1090)
        for x, t, f in ((560, "פוסט: נשאר", MINT), (90, "סטורי: נעלם", GREY)):
            g += f"<rect x='{x}' y='610' width='430' height='430' rx='24' fill='{WHITE}' {ST}/>" + f"<path d='M {x},950 H {x + 430} V 1016 Q {x + 430},1040 {x + 406},1040 H {x + 24} Q {x},1040 {x},1016 Z' fill='{f}' {ST}/>" + label(x + 215, 1012, t, INK, 46)
        g += vase(775, 935, 1.12)
        g += bubble(305, 780, 122, bouquet(305, 785, .95), dash=True)
        for x in (260, 540, 820):
            g += person(x, 1210, 130, MINT if x == 540 else MINT_L)
        return g + heart(400, 1150, 1.6, WHITE, INK) + heart(680, 1150, 1.6, WHITE, INK)
    if k == "route":
        g = ""
        for i, l in enumerate(sc["labels"]):
            r = 50 + i * 8
            y = [455, 590, 738, 898, 1070][i]
            x = 890 - (i % 2) * 46
            g += bubble(x, y, r, fill=WHITE if i == 4 else (MINT if i % 2 == 0 else MINT_L), op=1, dash=i == 4) + label(x, y + 20, str(i + 1), INK, 58)
            g += f"<text x='{x - r - 32}' y='{y + 18}' font-family='Heebo' font-weight='900' font-size='50' text-anchor='start' direction='rtl' fill='{INK}'>{l}</text>"
        return g + bubble(170, 540, 62, flower(170, 540, 1.1, RED, 0)) + bubble(120, 760, 40) + bubble(150, 1130, 30)
    if k == "both":
        g = table(1090)
        for x, h, f in ((200, 300, MINT_L), (540, 350, MINT), (880, 300, MINT_L)):
            g += person(x, 1090, h, f) + face(x, 1090 - h + h * .18, h / 330)
        for x in (370, 710):
            g += vase(x, 1180, .9, WHITE)
        return g + bubble(360, 740, 78, heart(360, 746, 2.2, MINT, INK)) + bubble(730, 720, 92, heart(730, 726, 2.6, MINT, INK)) + bubble(540, 620, 40) + bubble(930, 640, 34)
    if k == "end":
        return table(1130) + vase(215, 1235, 1.15) + bubble(420, 1010, 60, heart(420, 1014, 1.8, MINT, INK)) + bubble(110, 850, 34)
    return ""


def ad_bubbles(spec):
    slides = spec["slides"]; n = len(slides); out = []
    tile = lambda h: f"<div style='background:{INK};border-radius:20px;padding:12px 20px;display:inline-flex'>{logo(h)}</div>"
    for i, s in enumerate(slides):
        end = s.get("layout") == "end"
        sc = {"kind": "end"} if end else s["scene"]
        wrap = (f"<style>.bb mark{{color:{INK};background:{MINT};border-radius:14px;padding:0 16px;-webkit-box-decoration-break:clone;box-decoration-break:clone}}</style>"
                f"<div class='bb' style='position:absolute;inset:0;overflow:hidden;color:{INK};background:radial-gradient(circle at 50% 55%,{BG2} 0%,{BG} 78%)'>"
                f"<svg width='1080' height='1350' viewBox='0 0 1080 1350' style='position:absolute;inset:0'>{scene(sc)}</svg>")
        if end:
            out.append(wrap + f"""<div style='position:absolute;inset:0;padding:100px 90px;display:flex;flex-direction:column;gap:34px'>
              <div>{tile(120)}</div>
              <h2 style='font-size:{s.get('size', 66)}px;line-height:1.3'>{s['head']}</h2>
              <p style='font-size:36px;color:{SUB};font-weight:700;line-height:1.4'>{s['body']}</p>
              <div><div style='display:inline-block;background:{INK};color:{WHITE};font-weight:800;font-size:44px;padding:24px 46px;border-radius:999px'>{s['cta']}</div></div>
              <div><span style='display:inline-block;font-size:28px;font-weight:700;padding:8px 22px;border-radius:999px;border:2px solid {INK};background:{WHITE};color:{INK}'>{s['tag']}</span></div></div></div>""")
            continue
        dots = "".join(f"<i style='flex:1;height:6px;border-radius:3px;background:{INK if k <= i else 'rgba(16,27,79,.2)'}'></i>" for k in range(n))
        st = (f"<div style='position:absolute;left:90px;top:{s.get('stamp_top', 520)}px;transform:rotate(-4deg);background:{WHITE};color:{INK};"
              f"border:4px solid {INK};border-radius:10px;padding:8px 30px;font-size:42px;font-weight:900'>{s['stamp']}</div>" if s.get("stamp") else "")
        out.append(wrap + f"""<div style='position:absolute;top:56px;left:80px;right:80px;display:flex;gap:10px'>{dots}</div>
          <div style='position:absolute;top:96px;right:80px;left:80px;display:flex;flex-direction:column;gap:14px'>
            <div style='font-size:32px;font-weight:900;color:{SUB}'>{s['kicker']}</div>
            <h2 style='font-size:{s.get('size', 68)}px;line-height:1.24'>{s['head']}</h2>
            {f"<p style='font-size:36px;color:{SUB};line-height:1.4;font-weight:700'>{s['body']}</p>" if s.get('body') else ''}</div>{st}
          <div style='position:absolute;bottom:26px;right:80px;left:80px;display:flex;justify-content:space-between;align-items:center'>{tile(58)}
            <span style='font-size:26px;font-weight:700;background:{WHITE};color:{INK};border-radius:6px;padding:2px 12px'>{spec.get('note', 'המחשה')}</span></div></div>""")
    return out
