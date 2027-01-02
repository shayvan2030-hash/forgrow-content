"""Extra ad layouts, set 69 (added 2027-01-02).

ad_chameleon — carousel in a deep-green night jungle: a CHAMELEON on a branch whose skin changes with every post
          (cats / sea / food) to please whoever gave the last piece of advice (new illustration type). Business problem: the
          content follows the advice of family and friends, who are not the customers. Fictional electrician ("המחשה").
          Route (discover -> follow -> keep seeing -> understand the offer -> maybe reach out or buy) is a string of light bulbs.
          ForGrow only with the approved wording. No results, no dashboards, no chats, no real brands. Original logo on navy.
"""
from itertools import count
from render import logo
from ads_extra28 import label
from ads_extra31 import heart, qbubble, MINT, MINT_L, INK, GREY
from ads_extra66 import at, bubble, folk, limb
from ads_extra68 import rtext

BG, BG2, LEAF, LEAF2 = "#0B5148", "#07303A", "#11685B", "#0E5B51"
WOOD, WOOD_L, YEL, WHITE = "#A86B43", "#C98B5E", "#FFD25E", "#FFFFFF"
ORG, BLUE, RED = "#FF9D5C", "#7CCBFF", "#FF7468"
ST = f"stroke='{INK}' stroke-width='5' stroke-linejoin='round' stroke-linecap='round'"
SKIN = {"cat": ORG, "trip": BLUE, "food": RED, "biz": MINT, "mix": ORG}
_id = count()


def bolt(x, y, s=1, c=YEL, a=0):
    return at(x, y, s, f"<path d='M 8,-40 L -24,6 H -3 L -10,40 L 24,-8 H 3 Z' fill='{c}' {ST}/>", a)


def paw(x, y, s=1, c=WHITE, a=0):
    return at(x, y, s, f"<g fill='{c}'><ellipse cy='8' rx='17' ry='14'/><circle cx='-21' cy='-9' r='7'/><circle cx='-8' cy='-19' r='7'/><circle cx='8' cy='-19' r='7'/><circle cx='21' cy='-9' r='7'/></g>", a)


def skin(kind, x0=-160, x1=230):
    """Pattern that fills the body between x0 and x1."""
    w = x1 - x0
    g = f"<rect x='{x0}' y='-310' width='{w}' height='280' fill='{SKIN[kind]}'/>"
    if kind == "cat":
        g += "".join(paw(x, y, .95, WHITE, a) for x, y, a in ((-85, -190, -15), (-20, -110, 10), (10, -225, 12), (75, -150, -10), (135, -215, 15), (155, -105, 0)) if x0 + 20 < x < x1 - 20)
    if kind == "trip":
        g += "".join(f"<path d='M {x0},{y} " + "q 20,-22 40,0 t 40,0 " * (w // 80 + 2) + f"' fill='none' stroke='{WHITE}' stroke-width='11'/>" for y in (-238, -182, -126, -70))
    if kind == "food":
        g += "".join(f"<rect x='{x0 + i * 44}' y='{-300 + j * 44}' width='44' height='44' fill='{WHITE}' opacity='.85'/>" for i in range(w // 44 + 1) for j in range(7) if (i + j) % 2)
    if kind == "biz":
        g += "".join(bolt(x, y, .74, YEL, a) for x, y, a in ((-70, -165, -8), (5, -215, 6), (40, -115, -6), (105, -195, 8), (150, -125, 0)))
    return g


def chameleon(x, y, s=1, kind="biz", mood="ok", hat=None, flip=False, a=0):
    """Chameleon facing left, standing on a branch whose top is y; about 620 wide, 340 high."""
    hat = (kind == "biz") if hat is None else hat
    c = SKIN[kind]; tail = RED if kind == "mix" else c
    cid = f"ch{next(_id)}"
    body = "M -140,-120 C -140,-230 -40,-292 40,-284 C 140,-274 200,-200 206,-122 C 176,-66 60,-48 -20,-54 C -90,-58 -130,-80 -140,-120 Z"
    g = limb("M 186,-122 C 280,-128 326,-56 300,16 C 276,76 184,74 180,14 C 178,-34 240,-42 244,-4 C 245,14 226,20 216,8", tail, 30)
    g += limb("M 60,-84 L 84,-30 L 64,-4", c, 26) + limb("M -50,-84 L -24,-30 L -44,-4", c, 26)
    g += "".join(f"<path d='M {px - 16},{py + 10} L {px + 4},{py - 24} L {px + 22},{py + 8} Z' fill='{YEL}' {ST}/>" for px, py in ((-46, -262), (0, -280), (48, -280), (94, -264), (136, -236), (168, -202)))
    fill = skin("cat", -160, -20) + skin("trip", -20, 96) + skin("food", 96, 230) if kind == "mix" else skin(kind)
    g += f"<clipPath id='{cid}'><path d='{body}'/></clipPath><g clip-path='url(#{cid})'>{fill}</g><path d='{body}' fill='none' {ST}/>"
    g += limb("M 126,-90 L 150,-36 L 128,-2", tail, 30) + limb("M -96,-94 L -112,-36 L -92,-2", c, 30)
    for fx in (128, -92):
        g += f"<ellipse cx='{fx}' cy='4' rx='34' ry='17' fill='{tail if fx > 0 else c}' {ST}/><path d='M {fx},-10 V 18' {ST}/>"
    g += f"<path d='M -104,-130 C -92,-190 -84,-260 -52,-322 C -130,-344 -212,-300 -284,-214 C -300,-190 -284,-160 -250,-152 C -204,-112 -140,-100 -104,-130 Z' fill='{c}' {ST}/>"
    g += f"<path d='{'M -290,-186 Q -226,-150 -160,-192' if mood == 'ok' else 'M -284,-172 Q -226,-196 -166,-170'}' fill='none' stroke='{INK}' stroke-width='7' stroke-linecap='round'/>"
    g += f"<circle cx='-186' cy='-240' r='46' fill='{YEL}' {ST}/><circle cx='-190' cy='-240' r='29' fill='{WHITE}' {ST}/><circle cx='{-198}' cy='{-240 if mood == 'ok' else -228}' r='14' fill='{INK}'/><circle cx='-193' cy='-246' r='5' fill='{WHITE}'/>"
    if hat:
        g += at(-116, -312, 1, f"<path d='M -84,0 C -84,-92 84,-92 84,0 Z' fill='{WHITE}' {ST}/><path d='M -18,-68 Q 0,-76 18,-68 V 0 H -18 Z' fill='{MINT}' {ST}/><path d='M -112,0 H 90 Q 96,18 84,18 H -104 Q -120,18 -112,0 Z' fill='{WHITE}' {ST}/>", -18)
    if flip:
        g = f"<g transform='scale(-1 1)'>{g}</g>"
    return at(x, y, s, g, a)


def leaf(x, y, s=1, a=0, c=LEAF):
    return at(x, y, s, f"<path d='M 0,0 C 60,-90 190,-110 300,0 C 190,110 60,90 0,0 Z' fill='{c}'/><path d='M 10,0 H 270 M 80,0 L 120,-52 M 80,0 L 120,52 M 150,0 L 190,-52 M 150,0 L 190,52' stroke='{BG}' stroke-width='7' stroke-linecap='round' fill='none'/>", a)


def branch(y, x0=-20, x1=1100, h=40):
    g = f"<path d='M {x0},{y - 2} Q {(x0 + x1) / 2},{y + 12} {x1},{y - 4} V {y + h} Q {(x0 + x1) / 2},{y + h + 14} {x0},{y + h - 2} Z' fill='{WOOD}' {ST}/>"
    w = x1 - x0
    return g + "".join(f"<path d='M {x0 + w * k:.0f},{y + h * .55:.0f} h 64' stroke='{WOOD_L}' stroke-width='6' stroke-linecap='round'/>" for k in (.07, .34, .55, .82))


def jungle():
    return (leaf(-60, 520, 1, 18, LEAF2) + leaf(1150, 470, 1, 160, LEAF2) + leaf(-80, 1250, 1.2, -24) + leaf(1160, 1230, 1.2, 205)
            + leaf(300, 1400, 1.1, -70, LEAF2) + leaf(780, 1410, 1.1, -108, LEAF2))


def bulb(x, y, s=1, on=True, n=None, dash=False):
    """Hanging bulb; (x, y) is the centre of the glass."""
    d = " stroke-dasharray='12 9'" if dash else ""
    g = f"<circle r='86' fill='{YEL}' opacity='.2'/>" if on else ""
    g += f"<path d='M -20,-46 H 20 V -76 H -20 Z' fill='{GREY}' {ST}/>"
    g += f"<path d='M -22,-46 C -24,-34 -52,-24 -52,8 C -52,38 -28,56 0,56 C 28,56 52,38 52,8 C 52,-24 24,-34 22,-46 Z' fill='{YEL if on else WHITE}' {ST}{d}/>"
    return at(x, y, s, g + (label(0, 24, str(n), INK, 46) if n else ""))


def pic(kind):
    if kind == "cat":
        return (f"<path d='M -48,-20 L -46,-66 L -16,-44 H 16 L 46,-66 L 48,-20 C 52,40 -52,40 -48,-20 Z' fill='{ORG}' {ST}/><circle cx='-18' cy='-12' r='6' fill='{INK}'/><circle cx='18' cy='-12' r='6' fill='{INK}'/>"
                f"<path d='M -10,4 Q -4,12 0,4 Q 4,12 10,4 M -34,4 H -62 M 34,4 H 62' fill='none' {ST}/>")
    if kind == "trip":
        return (f"<path d='M 0,-52 V 34' {ST}/><path d='M -62,-14 C -56,-76 56,-76 62,-14 Z' fill='{BLUE}' {ST}/><path d='M -22,-14 C -18,-50 -8,-60 0,-60 C 8,-60 18,-50 22,-14 Z' fill='{WHITE}' {ST}/>"
                f"<path d='M -70,36 Q 0,16 70,36 Z' fill='{YEL}' {ST}/>")
    return (f"<path d='M -50,-22 H 50 V 14 Q 50,36 28,36 H -28 Q -50,36 -50,14 Z' fill='{RED}' {ST}/><path d='M -62,-22 H 62 M -14,-36 H 14 M -50,-4 H -68 M 50,-4 H 68' {ST}/>"
            f"<path d='M -20,-50 q -10,-10 0,-20 M 20,-50 q -10,-10 0,-20' fill='none' {ST}/>")


def card(x, y, kind, t, a=0, s=1):
    g = f"<rect x='-118' y='-118' width='236' height='236' rx='18' fill='{WHITE}' {ST}/><rect x='-98' y='-98' width='196' height='136' rx='10' fill='{MINT_L}'/>"
    return at(x, y, s, g + at(0, -20, .92, pic(kind)) + label(0, 92, t, INK, 44), a)


def scene(sc):
    k = sc["kind"]; g = jungle()
    if k == "intro":
        for x, kd, t, a in zip((880, 540, 200), ("cat", "trip", "food"), sc["cards"], (4, -3, 4)):
            g += f"<path d='M {x},380 V 420' stroke='{WOOD_L}' stroke-width='7'/>" + card(x, 530, kd, t, a)
        return g + branch(1120) + chameleon(560, 1120, 1.28, "mix", "hm") + qbubble(130, 745, 50)
    if k == "days":
        for (kd, t, d), y, fl in zip(sc["rows"], (640, 890, 1140), (0, 0, 0)):
            g += branch(y, -20, 1100, 28) + chameleon(280, y, .6, kd, "ok")
            g += rtext(990, y - 104, d, 40, MINT_L, 700) + rtext(990, y - 38, t, 62, WHITE)
        return g
    if k == "visitor":
        g += branch(1120) + chameleon(340, 1120, .98, "cat", "hm")
        g += folk(880, 1122, 400, GREY) + bubble(770, 560, 460, 190, sc["ask"], 50, (880, 712))
        return g + "".join(paw(x, y, 1.5, LEAF, a) for x, y, a in ((180, 560, -16), (330, 640, 12), (130, 700, 8)))
    if k == "fix":
        for i, (a, b) in enumerate(sc["rows"]):
            y = 530 + i * 184
            g += f"<rect x='80' y='{y - 82}' width='920' height='164' rx='26' fill='{WHITE}' {ST}/><circle cx='910' cy='{y}' r='48' fill='{YEL}' {ST}/>" + label(910, y + 19, str(i + 1), INK, 54)
            g += rtext(832, y - 8, a, 54) + rtext(832, y + 48, b, 38, "#33407F", 700)
        return g + branch(1190, -20, 1100, 28) + chameleon(540, 1190, .48, "biz")
    if k == "reach":
        g += branch(1130) + branch(430, -20, 1100, 24)
        for x in (150, 930):
            g += f"<path d='M {x},450 V 560' stroke='{INK}' stroke-width='7'/>" + bulb(x, 620, 1.25)
        g += chameleon(530, 1130, 1, "biz")
        for x, h in ((110, 300), (985, 300)):
            g += folk(x, 1290 - 158, h)
        return g
    if k == "route":
        P = [(890, 490), (790, 640), (890, 790), (790, 940), (890, 1090)]
        g += f"<path d='M 890,372 V 420 C 860,520 800,500 790,568 C 800,690 880,640 890,716 C 870,840 800,800 790,866 C 800,990 880,950 890,1020' fill='none' stroke='{INK}' stroke-width='9' stroke-linecap='round'/>"
        for i, ((x, y), l) in enumerate(zip(P, sc["labels"])):
            g += bulb(x, y, 1, i < 4, i + 1, i == 4) + rtext(x - 92, y + 22, l, 54, WHITE)
        return g + branch(1190, -20, 420, 26) + chameleon(168, 1190, .44, "biz")
    if k == "both":
        g += branch(1130) + chameleon(530, 1130, 1, "biz")
        for x, h, f in ((95, 300, MINT), (985, 300, MINT)):
            g += folk(x, 1132, h, f)
        return g + heart(150, 700, 2.6, MINT, INK) + heart(900, 700, 2.6, MINT, INK)
    if k == "end":
        return g + branch(1235) + chameleon(330, 1235, .92, "biz") + "".join(
            f"<path d='M {x},{1240} V {y - 60}' stroke='{INK}' stroke-width='0'/>" + folk(x, 1238, h) for x, y, h in ((790, 0, 250), (950, 0, 290)))
    return g


def ad_chameleon(spec):
    slides = spec["slides"]; n = len(slides); out = []
    for i, s in enumerate(slides):
        end = s.get("layout") == "end"
        sc = {"kind": "end"} if end else s["scene"]
        wrap = (f"<style>.ch mark{{color:{INK};background:{MINT};border-radius:14px;padding:0 16px;-webkit-box-decoration-break:clone;box-decoration-break:clone}}</style>"
                f"<div class='ch' style='position:absolute;inset:0;overflow:hidden;color:{WHITE};background:linear-gradient(180deg,{BG} 0%,{BG2} 100%)'>"
                f"<svg width='1080' height='1350' viewBox='0 0 1080 1350' style='position:absolute;inset:0'>{scene(sc)}</svg>")
        if end:
            out.append(wrap + f"""<div style='position:absolute;inset:0;padding:80px;display:flex;flex-direction:column;gap:30px'>
              <div><div style='background:{INK};border-radius:28px;padding:20px 32px;display:inline-flex'>{logo(110)}</div></div>
              <h2 style='font-size:{s.get('size', 66)}px;line-height:1.3'>{s['head']}</h2>
              <p style='font-size:36px;color:{WHITE};font-weight:700;line-height:1.4'>{s['body']}</p>
              <div><div style='display:inline-block;background:{YEL};color:{INK};font-weight:900;font-size:46px;padding:22px 46px;border-radius:999px'>{s['cta']}</div></div>
              <div><span style='display:inline-block;font-size:28px;font-weight:700;padding:8px 22px;border-radius:999px;border:3px solid {WHITE};color:{WHITE}'>{s['tag']}</span></div></div></div>""")
            continue
        dots = "".join(f"<i style='flex:1;height:6px;border-radius:3px;background:{MINT if k <= i else 'rgba(255,255,255,.25)'}'></i>" for k in range(n))
        st = (f"<div style='position:absolute;left:90px;top:{s.get('stamp_top', 520)}px;transform:rotate(-4deg);background:{WHITE};color:{INK};"
              f"border:4px solid {INK};border-radius:10px;padding:8px 30px;font-size:42px;font-weight:900'>{s['stamp']}</div>" if s.get("stamp") else "")
        out.append(wrap + f"""<div style='position:absolute;top:56px;left:80px;right:80px;display:flex;gap:10px'>{dots}</div>
          <div style='position:absolute;top:96px;right:80px;left:80px;display:flex;flex-direction:column;gap:14px'>
            <div style='font-size:32px;font-weight:900;color:{YEL}'>{s['kicker']}</div>
            <h2 style='font-size:{s.get('size', 68)}px;line-height:1.24'>{s['head']}</h2>
            {f"<p style='font-size:36px;color:{WHITE};line-height:1.4;font-weight:700'>{s['body']}</p>" if s.get('body') else ''}</div>{st}
          <div style='position:absolute;bottom:26px;right:80px;left:80px;display:flex;justify-content:space-between;align-items:center'>
            <div style='background:{INK};border-radius:20px;padding:12px 20px;display:inline-flex'>{logo(58)}</div>
            <span style='font-size:26px;font-weight:700;background:{WHITE};color:{INK};border-radius:6px;padding:2px 12px'>{spec.get('note', 'המחשה')}</span></div></div>""")
    return out
