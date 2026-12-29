"""Extra ad layouts, set 65 (added 2026-12-29).

ad_octopus — carousel in a deep navy sea: a coral OCTOPUS running a tiny alterations shop (new illustration type).
          Business problem: the owner does everything ALONE, every hand is busy, and the post is always "tomorrow", so people
          nearby who need the service never learn it exists. Fictional seamstress shop ("המחשה").
          Route (discover -> follow -> keep seeing -> understand the offer -> maybe reach out or buy) is five suckers on one arm.
          ForGrow only with the approved wording. No results, no dashboards, no chats, no real brands. Original logo on navy.
"""
from render import logo
from ads_extra28 import label, person
from ads_extra31 import heart, qbubble, MINT, MINT_L, INK, GREY

BG, BG2 = "#0A1238", "#2A3F9E"
CORAL, CORAL_D, CORAL_L = "#FF8B73", "#E8654F", "#FFD3C7"
SAND, SAND_D, WHITE, SUB, YEL, LAV = "#8799DB", "#6C7FC8", "#FFFFFF", "#C5CBEE", "#FFD25E", "#C5CBEE"
ST = f"stroke='{INK}' stroke-width='5' stroke-linejoin='round' stroke-linecap='round'"


def _bez(p, t):
    u = 1 - t
    c = (u ** 3, 3 * u * u * t, 3 * u * t * t, t ** 3)
    d = (-3 * u * u, 3 * u * u - 6 * u * t, 6 * u * t - 3 * t * t, 3 * t * t)
    x, y = (sum(k * q[i] for k, q in zip(c, p)) for i in (0, 1))
    dx, dy = (sum(k * q[i] for k, q in zip(d, p)) for i in (0, 1))
    m = (dx * dx + dy * dy) ** .5 or 1
    return x, y, -dy / m, dx / m


def arm(p, w0=66, w1=26, side=1, suckers=True):
    """Tapering tentacle along a cubic bezier; suckers on one side."""
    a, b, s = [], [], ""
    for i in range(41):
        t = i / 40
        x, y, nx, ny = _bez(p, t)
        w = (w0 + (w1 - w0) * t) / 2
        a.append(f"{x + nx * w:.1f},{y + ny * w:.1f}"); b.append(f"{x - nx * w:.1f},{y - ny * w:.1f}")
        if suckers and i > 9 and i % 5 == 0:
            s += f"<circle cx='{x + side * nx * w * .42:.1f}' cy='{y + side * ny * w * .42:.1f}' r='{w * .36:.1f}' fill='{CORAL_L}'/>"
    r = w1 / 2
    return f"<path d='M {' L '.join(a)} A {r} {r} 0 0 0 {b[-1]} L {' L '.join(reversed(b))} Z' fill='{CORAL}' {ST}/>" + s


def head(x, y, s=1.0, mood="ok"):
    """Octopus head, (x, y) = bottom centre."""
    g = (f"<g transform='translate({x} {y}) scale({s})'><path d='M -118,0 C -96,-60 -160,-110 -160,-190 C -160,-290 -90,-345 0,-345 C 90,-345 160,-290 160,-190 "
         f"C 160,-110 96,-60 118,0 Q 60,34 0,34 Q -60,34 -118,0 Z' fill='{CORAL}' {ST}/>"
         f"<path d='M -112,-236 Q -92,-290 -44,-306' stroke='{CORAL_L}' stroke-width='16' stroke-linecap='round' fill='none'/>")
    for d in (-1, 1):
        if mood == "tired":
            g += f"<path d='M {d * 58 - 32},-140 q 32,26 64,0' fill='none' stroke='{INK}' stroke-width='9' stroke-linecap='round'/>"
        else:
            g += f"<circle cx='{d * 58}' cy='-142' r='38' fill='{WHITE}' {ST}/><circle cx='{d * 54}' cy='-134' r='17' fill='{INK}'/><circle cx='{d * 54 + 6}' cy='-141' r='6' fill='{WHITE}'/>"
        g += f"<ellipse cx='{d * 102}' cy='-84' rx='20' ry='12' fill='{CORAL_D}' opacity='.7'/>"
    m = {"ok": "M -26,-76 q 26,28 52,0", "tired": "M -20,-66 q 20,-14 40,0", "busy": "M -28,-68 q 9,-15 18,0 t 18,0 t 18,0"}[mood]
    return g + f"<path d='{m}' fill='none' stroke='{INK}' stroke-width='8' stroke-linecap='round'/></g>"


def tape(x, y):
    """Measuring tape round the neck (stands for the trade)."""
    g = f"<path d='M {x - 112},{y - 6} Q {x},{y + 50} {x + 112},{y - 6}' fill='none' stroke='{INK}' stroke-width='38' stroke-linecap='round'/><path d='M {x - 112},{y - 6} Q {x},{y + 50} {x + 112},{y - 6}' fill='none' stroke='{YEL}' stroke-width='28' stroke-linecap='round'/>"
    return g + f"<path d='M {x - 104},{y} Q {x},{y + 50} {x + 104},{y}' fill='none' stroke='{INK}' stroke-width='14' stroke-dasharray='4 18'/>"


def at(x, y, s, a, body):
    return f"<g transform='translate({x} {y}) rotate({a}) scale({s})'>{body}</g>"


def scissors(x, y, s=1, a=0):
    b = "".join(f"<path d='M {d * 6},0 L {-d * 30},-92 Q {-d * 6},-70 {d * 12},-6 Z' fill='{WHITE}' {ST}/><circle cx='{d * 27}' cy='38' r='22' fill='none' stroke='{INK}' stroke-width='22'/><circle cx='{d * 27}' cy='38' r='22' fill='none' stroke='{MINT}' stroke-width='12'/>" for d in (-1, 1))
    return at(x, y, s, a, b + f"<circle r='7' fill='{INK}'/>")


def iron(x, y, s=1, a=0):
    return at(x, y, s, a, f"<path d='M -80,40 H 80 Q 74,-20 10,-24 H -64 Z' fill='{LAV}' {ST}/><path d='M -88,40 H 88 V 56 H -88 Z' fill='{WHITE}' {ST}/>"
              f"<path d='M -56,-24 V -62 H 22 Q 40,-60 40,-20' fill='none' stroke='{INK}' stroke-width='26' stroke-linecap='round' stroke-linejoin='round'/><path d='M -56,-24 V -62 H 22 Q 40,-60 40,-20' fill='none' stroke='{MINT}' stroke-width='15' stroke-linecap='round' stroke-linejoin='round'/>")


def spool(x, y, s=1, a=0, c=YEL):
    return at(x, y, s, a, f"<rect x='-32' y='-42' width='64' height='84' fill='{c}' {ST}/><path d='M -32,-20 L 32,-10 M -32,2 L 32,12 M -32,22 L 32,32' stroke='{INK}' stroke-width='4'/>"
              f"<rect x='-46' y='-60' width='92' height='20' rx='6' fill='{WHITE}' {ST}/><rect x='-46' y='40' width='92' height='20' rx='6' fill='{WHITE}' {ST}/>")


def handset(x, y, s=1, a=0):
    d = "M -56,20 Q -56,-34 0,-34 Q 56,-34 56,20"
    return at(x, y, s, a, f"<path d='{d}' fill='none' stroke='{INK}' stroke-width='38'/><path d='{d}' fill='none' stroke='{WHITE}' stroke-width='27'/>"
              + "".join(f"<rect x='{k - 28}' y='10' width='56' height='36' rx='12' fill='{WHITE}' {ST}/>" for k in (-56, 56)))


def dress(x, y, s=1, a=0, c=MINT):
    return at(x, y, s, a, f"<path d='M 0,-84 V -100 q 16,-6 10,-20 q -14,-12 -24,4' fill='none' stroke='{WHITE}' stroke-width='7' stroke-linecap='round'/>"
              f"<path d='M -34,-84 L -14,-70 H 14 L 34,-84 L 40,-20 L 26,0 L 72,96 H -72 L -26,0 L -40,-20 Z' fill='{c}' {ST}/><path d='M -26,0 H 26' stroke='{INK}' stroke-width='5'/>")


def trousers(x, y, s=1, a=0, c=LAV, torn=False):
    b = f"<path d='M -44,-80 H 44 L 58,84 H 12 L 0,-22 L -12,84 H -58 Z' fill='{c}' {ST}/><path d='M -46,-60 H 46' stroke='{INK}' stroke-width='5'/>"
    if torn:
        b += f"<path d='M 16,16 l 12,10 l 10,-12 l 10,12 l -6,16 l -12,-6 l -12,8 Z' fill='{BG}' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/>"
    return at(x, y, s, a, b)


def bag(x, y, s=1, a=0):
    return at(x, y, s, a, f"<path d='M -22,-40 Q -22,-78 0,-78 Q 22,-78 22,-40' fill='none' stroke='{WHITE}' stroke-width='8'/><path d='M -50,-42 H 50 L 58,58 H -58 Z' fill='{YEL}' {ST}/>") 


def phone(x, y, s=1, a=0, post=True):
    """Generic smartphone: a post with a dress, or a blank dashed post."""
    b = f"<rect x='-72' y='-130' width='144' height='260' rx='24' fill='{INK}' stroke='{WHITE}' stroke-width='6'/><rect x='-56' y='-104' width='112' height='208' rx='8' fill='{WHITE}'/>"
    if post:
        b += f"<rect x='-46' y='-92' width='92' height='128' fill='{CORAL_L}'/>" + dress(0, -20, .5) + f"<path d='M -42,58 H 42 M -42,80 H 14' stroke='{SAND}' stroke-width='10' stroke-linecap='round'/>"
    else:
        b += f"<rect x='-44' y='-90' width='88' height='126' rx='8' fill='none' stroke='{SAND_D}' stroke-width='5' stroke-dasharray='11 9'/><path d='M 0,-48 V -6 M -21,-27 H 21' stroke='{SAND_D}' stroke-width='8' stroke-linecap='round'/>"
    return at(x, y, s, a, b)


def sea(y=1150):
    g = "".join(f"<circle cx='{x}' cy='{c}' r='{r}' fill='none' stroke='{SUB}' stroke-width='4' opacity='.4'/>" for x, c, r in ((60, 720, 13), (92, 670, 8), (1020, 590, 14), (1042, 540, 8), (985, 900, 9), (44, 1000, 9)))
    return g + f"<path d='M -10,{y + 10} Q 270,{y - 26} 560,{y + 6} T 1090,{y - 4} V 1360 H -10 Z' fill='{SAND}' {ST}/><path d='M 150,{y + 60} h 50 M 470,{y + 44} h 40 M 850,{y + 56} h 56' stroke='{SAND_D}' stroke-width='9' stroke-linecap='round'/>"


def weed(x, by, h, c=MINT):
    d = f"M {x},{by} q -26,{-h * .25} 0,{-h * .5} t 0,{-h * .5}"
    return f"<path d='{d}' fill='none' stroke='{INK}' stroke-width='25' stroke-linecap='round'/><path d='{d}' fill='none' stroke='{c}' stroke-width='15' stroke-linecap='round'/>"


def scene(sc):
    k = sc["kind"]
    if k == "intro":
        x, y = 540, 990
        arms = [((470, 960), (330, 960), (330, 760), (240, 640)), ((610, 960), (750, 960), (750, 760), (840, 640)),
                ((460, 985), (340, 1010), (270, 900), (150, 890)), ((620, 985), (740, 1010), (810, 900), (930, 890)),
                ((480, 1005), (380, 1090), (290, 1040), (180, 1120)), ((600, 1005), (700, 1090), (790, 1040), (900, 1120)),
                ((515, 1010), (500, 1100), (450, 1110), (405, 1160)), ((565, 1010), (580, 1100), (630, 1110), (675, 1160))]
        g = sea(1190) + "".join(arm(p, side=1 if i % 2 else -1) for i, p in enumerate(arms)) + head(x, y, 1.0, "busy") + tape(x, y - 8)
        return (g + scissors(232, 610, 1.05, -18) + dress(850, 625, 1.0, 8) + iron(140, 860, .95) + handset(945, 868, .95, 12)
                + spool(165, 1120, .95, -8) + bag(918, 1118, 1.0, 6) + trousers(392, 1165, .72, -6) + spool(690, 1160, .8, 10, MINT))
    if k == "tomorrow":
        g = sea(1150)
        arms = [((300, 1050), (200, 1080), (180, 1160), (80, 1170)), ((440, 1050), (540, 1080), (540, 1160), (650, 1168)),
                ((330, 1070), (290, 1140), (250, 1170), (200, 1195)), ((410, 1070), (450, 1140), (480, 1175), (530, 1200)), ((370, 1080), (370, 1130), (360, 1160), (355, 1205))]
        g += "".join(arm(p, side=1 if i % 2 else -1) for i, p in enumerate(arms)) + head(370, 1060, 1.05, "tired") + tape(370, 1052)
        g += phone(815, 960, 1.45, 5, False)
        g += "".join(at(nx, ny, 1, a, f"<rect x='-88' y='-52' width='176' height='104' fill='{c}' {ST}/>" + label(0, 18, "מחר", INK, 54)) for nx, ny, a, c in ((715, 700, -7, YEL), (915, 740, 6, MINT), (950, 1115, -5, YEL)))
        return g + label(560, 690, "z", SUB, 64) + label(605, 630, "z", SUB, 46)
    if k == "seeking":
        g = sea(1150)
        g += f"<path d='M 545,600 V 1155' stroke='{SUB}' stroke-width='6' stroke-dasharray='16 16' opacity='.7'/>"
        g += person(790, 1190, 400, GREY) + "".join(f"<circle cx='{790 + d * 26}' cy='872' r='8' fill='{INK}'/>" for d in (-1, 1)) + f"<path d='M 772,904 q 18,-12 36,0' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>"
        g += trousers(960, 1080, 1.05, 6, LAV, True) + qbubble(960, 790, 62)
        arms = [((230, 1050), (150, 1080), (130, 1150), (70, 1165)), ((330, 1050), (410, 1080), (420, 1150), (480, 1165)), ((280, 1070), (270, 1120), (290, 1160), (270, 1200))]
        g += "".join(arm(p, 60, 24, 1 if i % 2 else -1) for i, p in enumerate(arms)) + head(280, 1060, .92, "busy") + tape(280, 1050)
        return g + spool(75, 1115, .75) + scissors(480, 1110, .85, 12) + label(280, 655, "כאן מתקנים", WHITE, 46) + label(770, 655, "כאן מחפשים", WHITE, 46)
    if k == "reach":
        g = sea(1150)
        for x, h in ((130, 270), (330, 300), (530, 270)):
            g += person(x, 1190, h, MINT) + "".join(f"<circle cx='{x + d * 16}' cy='{1190 - h + h * .19:.0f}' r='6' fill='{INK}'/>" for d in (-1, 1))
        g += dress(130, 800, .62, 0, YEL) + trousers(330, 765, .62) + at(530, 795, .62, 0, f"<path d='M -70,-70 H 70' stroke='{WHITE}' stroke-width='12' stroke-linecap='round'/><path d='M -58,-66 H 58 L 64,80 H -64 Z' fill='{CORAL_L}' {ST}/><path d='M -24,-60 V 74 M 18,-60 V 74' stroke='{INK}' stroke-width='4'/>")
        arms = [((800, 1060), (740, 1110), (720, 1160), (670, 1185)), ((900, 1060), (960, 1090), (980, 1140), (1040, 1165)), ((850, 1070), (850, 1120), (870, 1160), (850, 1205)), ((800, 1040), (690, 1050), (690, 900), (690, 760))]
        g += "".join(arm(p, 62, 26, 1 if i % 2 else -1) for i, p in enumerate(arms)) + head(860, 1060, .95) + tape(860, 1050)
        return g + phone(690, 690, .95, -6)
    if k == "route":
        g = arm(((1010, 1290), (1000, 930), (900, 700), (880, 440)), 190, 96, suckers=False)
        for i, l in enumerate(sc["labels"]):
            y = [478, 622, 772, 928, 1092][i]; x = [886, 906, 932, 960, 988][i]; r = 38 + i * 5
            d = " stroke-dasharray='12 9'" if i == 4 else ""
            g += f"<circle cx='{x}' cy='{y}' r='{r}' fill='{WHITE if i == 4 else MINT}' stroke='{INK}' stroke-width='5'{d}/>" + label(x, y + 18, str(i + 1), INK, 50)
            g += f"<text x='{x - 118}' y='{y + 18}' font-family='Heebo' font-weight='900' font-size='52' text-anchor='start' direction='rtl' fill='{WHITE}'>{l}</text>"
        return sea(1200) + g + '<path' + sea(1200).split('<path', 1)[1] + weed(90, 1225, 260) + weed(150, 1225, 170, LAV)
    if k == "both":
        g = sea(1150)
        arms = [((470, 1010), (360, 1010), (330, 860), (250, 770)), ((610, 1010), (720, 1010), (750, 860), (830, 770)),
                ((480, 1030), (400, 1090), (380, 1130), (330, 1150)), ((600, 1030), (680, 1090), (700, 1130), (750, 1150)), ((540, 1040), (540, 1090), (530, 1130), (545, 1190))]
        g += "".join(arm(p, side=1 if i % 2 else -1) for i, p in enumerate(arms)) + head(540, 1020, .98) + tape(540, 1010)
        g += heart(240, 750, 3.0, MINT, INK) + heart(842, 750, 3.0, MINT, INK)
        for x, h, f in ((95, 250, MINT_L), (235, 290, MINT), (845, 290, MINT), (985, 250, MINT_L)):
            g += person(x, 1200, h, f) + "".join(f"<circle cx='{x + d * 15}' cy='{1200 - h + h * .19:.0f}' r='6' fill='{INK}'/>" for d in (-1, 1))
        return g
    if k == "end":
        arms = [((215, 1185), (110, 1200), (90, 1250), (30, 1260)), ((265, 1185), (370, 1210), (380, 1260), (450, 1270)), ((250, 1185), (400, 1200), (400, 1090), (425, 1060)), ((240, 1175), (240, 1240), (250, 1270), (240, 1310))]
        return sea(1230) + "".join(arm(p, 56, 24, 1 if i % 2 else -1) for i, p in enumerate(arms)) + head(240, 1190, .72) + tape(240, 1182).replace("<path", "<path transform='translate(67 331) scale(.72)'") + heart(432, 1036, 2.2, MINT, INK) + weed(960, 1290, 250) + weed(1020, 1290, 170, LAV)
    return ""


def ad_octopus(spec):
    slides = spec["slides"]; n = len(slides); out = []
    for i, s in enumerate(slides):
        end = s.get("layout") == "end"
        sc = {"kind": "end"} if end else s["scene"]
        wrap = (f"<style>.oc mark{{color:{INK};background:{MINT};border-radius:14px;padding:0 16px;-webkit-box-decoration-break:clone;box-decoration-break:clone}}</style>"
                f"<div class='oc' style='position:absolute;inset:0;overflow:hidden;color:{WHITE};background:radial-gradient(circle at 50% 62%,{BG2} 0%,#14246A 48%,{BG} 100%)'>"
                f"<svg width='1080' height='1350' viewBox='0 0 1080 1350' style='position:absolute;inset:0'>{scene(sc)}</svg>")
        if end:
            out.append(wrap + f"""<div style='position:absolute;inset:0;padding:100px 90px;display:flex;flex-direction:column;gap:36px'>
              <div>{logo(120)}</div>
              <h2 style='font-size:{s.get('size', 66)}px;line-height:1.3'>{s['head']}</h2>
              <p style='font-size:36px;color:{SUB};font-weight:700;line-height:1.4'>{s['body']}</p>
              <div><div style='display:inline-block;background:{MINT};color:{INK};font-weight:900;font-size:46px;padding:24px 46px;border-radius:999px'>{s['cta']}</div></div>
              <div><span style='display:inline-block;font-size:28px;font-weight:700;padding:8px 22px;border-radius:999px;border:2px solid {SUB};color:{WHITE}'>{s['tag']}</span></div></div></div>""")
            continue
        dots = "".join(f"<i style='flex:1;height:6px;border-radius:3px;background:{MINT if k <= i else 'rgba(255,255,255,.25)'}'></i>" for k in range(n))
        st = (f"<div style='position:absolute;left:90px;top:{s.get('stamp_top', 520)}px;transform:rotate(-4deg);background:{WHITE};color:{INK};"
              f"border:4px solid {INK};border-radius:10px;padding:8px 30px;font-size:42px;font-weight:900'>{s['stamp']}</div>" if s.get("stamp") else "")
        out.append(wrap + f"""<div style='position:absolute;top:56px;left:80px;right:80px;display:flex;gap:10px'>{dots}</div>
          <div style='position:absolute;top:96px;right:80px;left:80px;display:flex;flex-direction:column;gap:14px'>
            <div style='font-size:32px;font-weight:900;color:{SUB}'>{s['kicker']}</div>
            <h2 style='font-size:{s.get('size', 68)}px;line-height:1.24'>{s['head']}</h2>
            {f"<p style='font-size:36px;color:{SUB};line-height:1.4;font-weight:700'>{s['body']}</p>" if s.get('body') else ''}</div>{st}
          <div style='position:absolute;bottom:26px;right:80px;left:80px;display:flex;justify-content:space-between;align-items:center'>
            <div style='background:{INK};border-radius:20px;padding:12px 20px;display:inline-flex'>{logo(58)}</div>
            <span style='font-size:26px;font-weight:700;background:{WHITE};color:{INK};border-radius:6px;padding:2px 12px'>{spec.get('note', 'המחשה')}</span></div></div>""")
    return out
