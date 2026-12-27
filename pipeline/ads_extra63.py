"""Extra ad layouts, set 63 (added 2026-12-27).

ad_boots — carousel on a deep plum workshop wall: BOOTS, SOLES AND FOOTPRINTS of a small shoe-repair shop (new illustration type).
          Business problem: CAMERA-SHY OWNER — hates being filmed, so nothing is posted and people who need a repair do not know
          the shop exists. The work itself can be shown, but it has to reach a relevant audience. Fictional business ("המחשה").
          Route (discover -> follow -> keep seeing -> understand the offer -> maybe reach out or buy) is five numbered soles.
          ForGrow only with the approved wording. No results, no dashboards, no chats, no real brands. Original logo on a navy tile.
"""
from render import logo
from ads_extra28 import label, person
from ads_extra31 import heart, qbubble, MINT, MINT_L, INK, GREY

WALL, WALL2 = "#5A1A40", "#7A2A57"
FLOOR, FLOOR_D = "#E9B98A", "#C98F5E"
LEATHER, LEATHER_D, SOLE = "#C4622D", "#8E3F18", "#F7E3C0"
SUB, WHITE, CARD = "#F6D3E1", "#FFFFFF", "#FFF6EA"
ST = f"stroke='{INK}' stroke-width='5' stroke-linejoin='round' stroke-linecap='round'"


def boot(x, y, s=1.0, fill=LEATHER, broken=False, flip=False, lace=MINT, shine=False):
    """Lace-up boot, toe to the left; (x, y) = floor point under the middle; about 350 wide and 340 tall."""
    g = f"<g transform='translate({x} {y}) scale({-s if flip else s} {s})'>"
    front = f"<path d='M 30,-54 H -186 Q -198,-22 -170,-20 H 30 Z' fill='{SOLE}' {ST}/><path d='M -168,-37 H 20' stroke='{LEATHER_D}' stroke-width='5' stroke-dasharray='12 10'/>"
    g += f"<g transform='rotate(-11 30 -40)'>{front}</g>" if broken else front
    g += f"<path d='M 26,-54 H 152 V 0 H 60 V -20 H 26 Z' fill='{SOLE}' {ST}/>"
    g += f"<path d='M -26,-330 H 128 Q 122,-190 148,-54 H -184 Q -206,-138 -110,-156 Q -34,-170 -26,-240 Z' fill='{fill}' {ST}/>"
    g += f"<path d='M -184,-54 Q -200,-124 -128,-150 Q -92,-110 -98,-54 Z' fill='{LEATHER_D if fill == LEATHER else '#A9ACBA'}' {ST}/>"
    g += f"<path d='M -34,-346 H 136 V -306 H -34 Z' fill='{LEATHER_D if fill == LEATHER else '#A9ACBA'}' {ST}/>"
    for k in range(4):
        yy = -276 + k * 36
        g += f"<path d='M {-26 - k * k * 2.4:.0f},{yy} L {34 - k * 5},{yy + 14}' stroke='{INK}' stroke-width='15' stroke-linecap='round'/><path d='M {-26 - k * k * 2.4:.0f},{yy} L {34 - k * 5},{yy + 14}' stroke='{lace}' stroke-width='8' stroke-linecap='round'/>"
    if broken:
        g += f"<path d='M 70,-190 l 22,18 l -16,14 l 20,20' fill='none' stroke='{INK}' stroke-width='5' stroke-linecap='round'/>"
    if shine:
        g += f"<path d='M 92,-270 Q 88,-200 100,-130' fill='none' stroke='{WHITE}' stroke-width='10' stroke-linecap='round' opacity='.8'/>"
    return g + "</g>"


def spark(x, y, s=1.0):
    return f"<path transform='translate({x} {y}) scale({s})' d='M 0,-30 Q 4,-4 30,0 Q 4,4 0,30 Q -4,4 -30,0 Q -4,-4 0,-30 Z' fill='{WHITE}' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/>"


def floor(y):
    return f"<rect x='-10' y='{y}' width='1100' height='{1360 - y}' fill='{FLOOR}' {ST}/>" + "".join(
        f"<path d='M {x},{y + 4} L {x + (x - 540) * .25:.0f},1360' stroke='{FLOOR_D}' stroke-width='4'/>" for x in range(-80, 1200, 160))


def tripod(x, y):
    g = "".join(f"<path d='M {x},{y - 250} L {x + d},{y}' stroke='{INK}' stroke-width='14' stroke-linecap='round'/>" for d in (-70, 0, 70))
    return g + (f"<rect x='{x - 52}' y='{y - 430}' width='104' height='190' rx='18' fill='{INK}' stroke='{WHITE}' stroke-width='5'/>"
                f"<circle cx='{x + 20}' cy='{y - 396}' r='17' fill='#33407F' stroke='{WHITE}' stroke-width='5'/>")


def eyes(x, y, s=1.0):
    return "".join(f"<circle cx='{x + d * s}' cy='{y}' r='{6.5 * s}' fill='{INK}'/>" for d in (-15, 15))


def wood_shelf(x, y, w):
    return f"<rect x='{x}' y='{y}' width='{w}' height='26' rx='6' fill='{FLOOR_D}' {ST}/>"


def sole_step(cx, cy, fill, num, dash=False, flip=False):
    """Shoe sole lying on its side, toe to the left, number on it."""
    d = " stroke-dasharray='11 8'" if dash else ""
    v = -1 if flip else 1
    return (f"<g transform='translate({cx} {cy}) scale(1 {v})'><path d='M -112,4 Q -110,-50 -50,-50 Q 0,-46 34,-34 V 36 Q -10,36 -52,46 Q -108,46 -112,4 Z' fill='{fill}' stroke='{INK}' stroke-width='5' stroke-linejoin='round'{d}/>"
            f"<path d='M 50,-34 H 84 Q 116,-28 116,2 Q 116,32 84,36 H 50 Z' fill='{fill}' stroke='{INK}' stroke-width='5' stroke-linejoin='round'{d}/></g>"
            + label(cx - 42, cy + 20, num, INK, 58))


def scene(sc):
    k = sc["kind"]
    if k == "intro":
        g = floor(1010) + person(800, 1100, 440, MINT) + eyes(806, 742, 1.5) + f"<path d='M 796,776 q 14,-10 28,0' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>"
        g += boot(545, 1170, 1.5, shine=True) + tripod(160, 1165)
        return g + f"<path d='M 236,800 h 50 M 232,760 l 44,-24 M 232,840 l 44,24' stroke='{WHITE}' stroke-width='8' stroke-linecap='round'/>"
    if k == "empty":
        g = floor(1030)
        for r in range(2):
            for c in range(3):
                x, y = 90 + c * 172, 560 + r * 200
                g += f"<rect x='{x}' y='{y}' width='150' height='178' rx='14' fill='{WALL2}' stroke='{SUB}' stroke-width='5' stroke-dasharray='14 11'/>"
                g += f"<path d='M {x + 55},{y + 89} h 40' stroke='{SUB}' stroke-width='7' stroke-linecap='round'/>"
        g += person(815, 1150, 330, MINT) + eyes(803, 884, 1.3)
        g += f"<rect x='650' y='930' width='330' height='220' rx='10' fill='{LEATHER}' {ST}/><rect x='632' y='910' width='366' height='50' rx='8' fill='{LEATHER_D}' {ST}/>"
        return g + f"<rect x='715' y='1000' width='200' height='84' rx='8' fill='{CARD}' {ST}/>" + label(815, 1056, "נעליים", INK, 44)
    if k == "unknown":
        g = floor(1030)
        for x, h in ((170, 300), (540, 330), (900, 300)):
            g += person(x, 1090, h, GREY) + qbubble(x, 1090 - h - 66, 48)
        for x in (185, 545, 895):
            g += boot(x, 1180, .5, GREY, broken=True, lace=WHITE)
        return g
    if k == "work":
        g = floor(1060)
        for i, (t, f) in enumerate((("לפני", GREY), ("בתיקון", MINT_L), ("אחרי", MINT))):
            x = 700 - i * 310
            g += f"<rect x='{x}' y='610' width='300' height='400' rx='16' fill='{CARD}' {ST}/><path d='M {x + 3},930 H {x + 297} V 994 Q {x + 297},1007 {x + 284},1007 H {x + 16} Q {x + 3},1007 {x + 3},994 Z' fill='{f}'/><path d='M {x},930 H {x + 300}' {ST}/>" + label(x + 150, 984, t, INK, 44)
        g += boot(858, 900, .7, GREY, broken=True, lace=WHITE)
        # mid card: hammer + thread + sole
        g += f"<g transform='translate(565 790) rotate(-32)'><rect x='-13' y='-60' width='26' height='180' rx='10' fill='{FLOOR_D}' {ST}/><path d='M -66,-104 H 40 Q 66,-100 70,-58 H -66 Z' fill='#9AA0B8' {ST}/></g>"
        g += f"<g transform='translate(470 850)'><rect x='-36' y='-46' width='72' height='92' fill='{MINT}' {ST}/><rect x='-46' y='-60' width='92' height='20' rx='6' fill='{FLOOR_D}' {ST}/><rect x='-46' y='40' width='92' height='20' rx='6' fill='{FLOOR_D}' {ST}/><path d='M -36,-20 L 36,-8 M -36,4 L 36,16' stroke='{INK}' stroke-width='4'/></g>"
        g += boot(238, 900, .7, shine=True) + spark(126, 690, .9)
        for x in (300, 540, 780):
            g += person(x, 1190, 130, MINT if x == 540 else MINT_L)
        return g + heart(420, 1120, 1.5, MINT, INK) + heart(660, 1120, 1.5, MINT, INK)
    if k == "route":
        g = ""
        for i, l in enumerate(sc["labels"]):
            y = 475 + i * 155
            x = 880 if i % 2 == 0 else 845
            last = i == 4
            g += sole_step(x, y, WHITE if last else (MINT if i % 2 == 0 else MINT_L), str(i + 1), last, i % 2 == 1)
            g += f"<text x='{x - 140}' y='{y + 18}' font-family='Heebo' font-weight='900' font-size='50' text-anchor='start' direction='rtl' fill='{WHITE}'>{l}</text>"
        return g
    if k == "both":
        g = floor(1030)
        for x, h, f in ((220, 290, MINT_L), (540, 340, MINT), (860, 290, MINT_L)):
            g += person(x, 1090, h, f)
        for x in (225, 545, 865):
            g += boot(x, 1180, .5, shine=True)
        return g + heart(380, 850, 2.2, MINT, INK) + heart(700, 850, 2.2, MINT, INK)
    if k == "end":
        return floor(1130) + boot(250, 1260, .95, shine=True) + spark(110, 960, 1.1) + spark(400, 1040, .9)
    return ""


def ad_boots(spec):
    slides = spec["slides"]; n = len(slides); out = []
    tile = lambda h: f"<div style='background:{INK};border-radius:20px;padding:12px 20px;display:inline-flex'>{logo(h)}</div>"
    for i, s in enumerate(slides):
        end = s.get("layout") == "end"
        sc = {"kind": "end"} if end else s["scene"]
        wrap = (f"<style>.bt mark{{color:{MINT};background:none}}</style><div class='bt' style='position:absolute;inset:0;overflow:hidden;"
                f"color:{WHITE};background:radial-gradient(circle at 50% 60%,{WALL2} 0%,{WALL} 75%)'>"
                f"<svg width='1080' height='1350' viewBox='0 0 1080 1350' style='position:absolute;inset:0'>{scene(sc)}</svg>")
        if end:
            out.append(wrap + f"""<div style='position:absolute;inset:0;padding:100px 90px;display:flex;flex-direction:column;gap:34px'>
              <div>{tile(120)}</div>
              <h2 style='font-size:{s.get('size', 66)}px;line-height:1.2'>{s['head']}</h2>
              <p style='font-size:36px;color:{SUB};font-weight:700;line-height:1.4'>{s['body']}</p>
              <div><div style='display:inline-block;background:{MINT};color:{INK};border:4px solid {INK};font-weight:800;font-size:44px;padding:22px 44px;border-radius:999px'>{s['cta']}</div></div>
              <div><span style='display:inline-block;font-size:28px;font-weight:700;padding:8px 22px;border-radius:999px;border:2px solid {INK};background:{WHITE};color:{INK}'>{s['tag']}</span></div></div></div>""")
            continue
        dots = "".join(f"<i style='flex:1;height:6px;border-radius:3px;background:{MINT if k <= i else 'rgba(255,255,255,.25)'}'></i>" for k in range(n))
        st = (f"<div style='position:absolute;left:90px;top:{s.get('stamp_top', 520)}px;transform:rotate(-4deg);background:{MINT};color:{INK};"
              f"border:4px solid {INK};border-radius:10px;padding:8px 30px;font-size:42px;font-weight:900'>{s['stamp']}</div>" if s.get("stamp") else "")
        out.append(wrap + f"""<div style='position:absolute;top:56px;left:80px;right:80px;display:flex;gap:10px'>{dots}</div>
          <div style='position:absolute;top:96px;right:80px;left:80px;display:flex;flex-direction:column;gap:14px'>
            <div style='font-size:32px;font-weight:900;color:{SUB}'>{s['kicker']}</div>
            <h2 style='font-size:{s.get('size', 68)}px;line-height:1.14'>{s['head']}</h2>
            {f"<p style='font-size:36px;color:{SUB};line-height:1.4;font-weight:700'>{s['body']}</p>" if s.get('body') else ''}</div>{st}
          <div style='position:absolute;bottom:26px;right:80px;left:80px;display:flex;justify-content:space-between;align-items:center'>{tile(58)}
            <span style='font-size:26px;font-weight:700;background:{WHITE};color:{INK};border-radius:6px;padding:2px 12px'>{spec.get('note', 'המחשה')}</span></div></div>""")
    return out
