"""Extra ad layouts, set 60 (added 2026-12-24).

ad_bear — carousel on a misty lilac mountain-morning background: a HIBERNATING BEAR and its den (new illustration type).
          Business problem: THE BUSINESS IS OPEN BUT ITS PROFILE LOOKS CLOSED (last post half a year ago). Visitors are not
          sure it is active and move on; waking the profile up only helps if the right people are there to see it. A guitar teacher (fictional, "המחשה") is the bear.
          A relevant organic audience = people interested in lessons today who can reach the teacher; the route
          (discover -> follow -> keep seeing -> understand the offer -> maybe reach out or buy) is five numbered paw prints.
          ForGrow only with the approved wording. No results, no dashboards, no chats, no real brands.
          Original logo on a navy tile.
"""
import random
from render import logo
from ads_extra28 import label, person, bubble
from ads_extra31 import heart, MINT, MINT_L, INK, MINT_D, SUB, GREY, GREY_D

SKY = "#DCD6F2"
SKY2 = "#F6E3E4"
GROUND = "#B9B4DC"
ROCK = "#8E8AB4"
ROCK_D = "#6F6A9A"
CAVE = "#2B2857"
FUR = "#A8704A"
FUR_D = "#87542F"
FUR_L = "#E3BE97"
WOOD = "#D79A5B"
WOOD_D = "#A66B35"
WHITE = "#FFFFFF"
ST = f"stroke='{INK}' stroke-width='5' stroke-linejoin='round' stroke-linecap='round'"


def guitar(x, y, s=1.0, rot=0):
    """Acoustic guitar centred on the sound hole, neck pointing up."""
    g = f"<g transform='translate({x} {y}) rotate({rot}) scale({s})'>"
    g += f"<rect x='-11' y='-205' width='22' height='170' fill='{WOOD_D}' {ST}/><rect x='-19' y='-250' width='38' height='52' rx='8' fill='{WOOD_D}' {ST}/>"
    for yy in (-238, -216):
        g += f"<circle cx='-25' cy='{yy}' r='6' fill='{WHITE}' stroke='{INK}' stroke-width='3'/><circle cx='25' cy='{yy}' r='6' fill='{WHITE}' stroke='{INK}' stroke-width='3'/>"
    g += (f"<path d='M 0,-62 C 48,-66 58,-30 44,-4 C 40,8 44,14 54,24 C 84,58 62,112 0,112 C -62,112 -84,58 -54,24 C -44,14 -40,8 -44,-4 C -58,-30 -48,-66 0,-62 Z' fill='{WOOD}' {ST}/>"
          f"<circle r='20' fill='{CAVE}' stroke='{INK}' stroke-width='4'/><rect x='-28' y='58' width='56' height='12' rx='4' fill='{WOOD_D}' stroke='{INK}' stroke-width='3'/>")
    for k in (-5, 0, 5):
        g += f"<line x1='{k}' y1='-200' x2='{k}' y2='62' stroke='{WHITE}' stroke-width='1.8'/>"
    return g + "</g>"


def head(x, y, s=1.0, asleep=False, tilt=0):
    g = f"<g transform='translate({x} {y}) rotate({tilt}) scale({s})'>"
    for sg in (-1, 1):
        g += f"<circle cx='{sg * 62}' cy='-58' r='30' fill='{FUR}' {ST}/><circle cx='{sg * 62}' cy='-58' r='14' fill='{FUR_L}'/>"
    g += f"<ellipse rx='92' ry='82' fill='{FUR}' {ST}/><ellipse cy='30' rx='46' ry='36' fill='{FUR_L}' stroke='{INK}' stroke-width='4'/>"
    g += f"<ellipse cy='14' rx='17' ry='12' fill='{INK}'/><path d='M 0,26 V 38 M -16,40 Q -8,50 0,38 Q 8,50 16,40' fill='none' stroke='{INK}' stroke-width='5' stroke-linecap='round'/>"
    for sg in (-1, 1):
        if asleep:
            g += f"<path d='M {sg * 40 - 15},-14 Q {sg * 40},2 {sg * 40 + 15},-14' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>"
        else:
            g += f"<circle cx='{sg * 38}' cy='-14' r='9' fill='{INK}'/><circle cx='{sg * 38 + 3}' cy='-17' r='3' fill='{WHITE}'/>"
    return g + "</g>"


def sleeper(x, by, s=1.0):
    """Bear asleep on its side, about 440 wide."""
    g = f"<g transform='translate({x} {by}) scale({s})'>"
    g += f"<path d='M -120,0 C -150,-110 -40,-210 80,-200 C 210,-190 250,-80 226,0 Z' fill='{FUR}' {ST}/>"
    g += f"<ellipse cx='172' cy='-20' rx='62' ry='28' fill='{FUR_D}' {ST}/>"
    g += head(-110, -92, 1.0, True, -8)
    g += f"<path d='M -196,-34 Q -110,16 -20,-34 L -30,-4 Q -110,34 -186,-4 Z' fill='{MINT}' {ST}/>"
    g += f"<ellipse cx='-60' cy='-6' rx='56' ry='22' fill='{FUR_D}' {ST}/>"
    return g + "</g>"


def sitter(x, by, s=1.0, play=False, sign=None):
    """Bear sitting upright, about 300 wide and 400 tall; plays the guitar or holds a sign."""
    g = f"<g transform='translate({x} {by}) scale({s})'>"
    g += f"<path d='M -112,0 C -150,-120 -96,-236 0,-236 C 96,-236 150,-120 112,0 Z' fill='{FUR}' {ST}/>"
    g += f"<path d='M -62,-6 C -86,-90 -50,-160 0,-160 C 50,-160 86,-90 62,-6 Z' fill='{FUR_L}'/>"
    for sg in (-1, 1):
        g += f"<ellipse cx='{sg * 104}' cy='-20' rx='54' ry='34' fill='{FUR_D}' {ST}/>"
    g += head(0, -296, 1.0)
    g += f"<path d='M -84,-236 Q 0,-196 84,-236 L 78,-204 Q 0,-164 -78,-204 Z' fill='{MINT}' {ST}/><path d='M 40,-196 L 74,-204 L 88,-128 L 52,-122 Z' fill='{MINT}' {ST}/>"
    if play:
        g += guitar(-24, -96, .98, 62)
        g += f"<ellipse cx='-32' cy='-86' rx='34' ry='26' fill='{FUR_D}' {ST}/><ellipse cx='118' cy='-168' rx='28' ry='32' fill='{FUR_D}' {ST}/>"
    if sign:
        g += f"<rect x='-138' y='-146' width='276' height='98' rx='12' fill='{WHITE}' {ST}/>" + label(0, -76, sign, INK, 58)
        for sg in (-1, 1):
            g += f"<ellipse cx='{sg * 138}' cy='-94' rx='26' ry='32' fill='{FUR_D}' {ST}/>"
    return g + "</g>"


def den(cx, by, w, h, dark=CAVE):
    """Rocky mound with an arched opening; inner arch is .66 w wide."""
    x0, x1 = cx - w / 2, cx + w / 2
    a, t = w * .33, by - h * .74
    g = (f"<path d='M {x0},{by} C {x0 + w * .02},{by - h * .5} {x0 + w * .16},{by - h * .82} {x0 + w * .34},{by - h * .93} "
         f"C {cx},{by - h * 1.06} {x1 - w * .2},{by - h * .96} {x1 - w * .12},{by - h * .7} C {x1 - w * .03},{by - h * .5} {x1},{by - h * .3} {x1},{by} Z' fill='{ROCK}' {ST}/>")
    g += f"<path d='M {cx - a},{by} C {cx - a},{t + h * .1} {cx - a * .6},{t} {cx},{t} C {cx + a * .6},{t} {cx + a},{t + h * .1} {cx + a},{by} Z' fill='{dark}' {ST}/>"
    for px, py, r in ((.09, .3, .035), (.17, .66, .03), (.9, .34, .035), (.8, .74, .03), (.46, .87, .025)):
        g += f"<ellipse cx='{x0 + w * px}' cy='{by - h * py}' rx='{w * r}' ry='{w * r * .55}' fill='{ROCK_D}'/>"
    return g


def board(cx, cy, txt, fs=36, col=WHITE, post=None, tc=INK, rot=0):
    w = len(txt) * fs * .56 + 50
    g = f"<line x1='{cx}' y1='{cy}' x2='{cx}' y2='{post}' stroke='{INK}' stroke-width='12' stroke-linecap='round'/>" if post else ""
    return g + (f"<g transform='rotate({rot} {cx} {cy})'><rect x='{cx - w / 2:.1f}' y='{cy - fs:.1f}' width='{w:.1f}' height='{fs * 2:.1f}' rx='12' fill='{col}' stroke='{INK}' stroke-width='4'/>"
                + label(cx, cy + fs * .36, txt, tc, fs) + "</g>")


def paw(x, y, s, col, num=None, dash=False, rot=0):
    d = " stroke-dasharray='10 8'" if dash else ""
    g = f"<g transform='translate({x} {y}) scale({s}) rotate({rot})'>"
    for tx, ty in ((-52, -34), (-19, -62), (19, -62), (52, -34)):
        g += f"<ellipse cx='{tx}' cy='{ty}' rx='16' ry='20' fill='{col}' stroke='{INK}' stroke-width='4'{d}/>"
    g += f"<path d='M 0,-34 C 34,-34 62,8 54,32 C 46,54 20,46 0,46 C -20,46 -46,54 -54,32 C -62,8 -34,-34 0,-34 Z' fill='{col}' stroke='{INK}' stroke-width='4'{d}/></g>"
    return g + (label(x, y + 30 * s, num, INK, 56 * s) if num else "")


def note(x, y, s=1.0, col=MINT):
    return (f"<g transform='translate({x} {y}) scale({s})' {ST}><path d='M 14,0 V -62 L 58,-74 V -12' fill='none' stroke-width='7'/>"
            f"<ellipse cx='0' cy='0' rx='16' ry='12' fill='{col}'/><ellipse cx='44' cy='-12' rx='16' ry='12' fill='{col}'/></g>")


def log(x0, x1, y):
    return (f"<rect x='{x0}' y='{y - 26}' width='{x1 - x0}' height='52' rx='26' fill='{WOOD_D}' {ST}/>"
            f"<circle cx='{x0 + 26}' cy='{y}' r='24' fill='{WOOD}' stroke='{INK}' stroke-width='4'/><circle cx='{x0 + 26}' cy='{y}' r='10' fill='none' stroke='{INK}' stroke-width='3'/>")


def zzz(x, y, col=WHITE):
    return "".join(f"<text x='{x + k * 46}' y='{y - k * 44}' font-family='Heebo' font-weight='900' font-size='{44 + k * 16}' fill='{col}'>z</text>" for k in range(3))


def svg(h, g):
    return f"<svg width='940' height='{h}' viewBox='0 0 940 {h}' style='overflow:visible;display:block'>{g}</svg>"


def scene(sc):
    k = sc["kind"]
    if k == "intro":
        g = den(500, 780, 900, 700) + sleeper(500, 776, 1.02) + zzz(490, 440)
        g += board(495, 205, "פוסט אחרון: לפני חצי שנה", 40, WHITE, rot=-2)
        return svg(800, g)
    if k == "away":
        g = den(690, 700, 500, 440) + sleeper(700, 696, .54) + zzz(690, 490)
        for i, (x, h, f) in enumerate(((70, 215, GREY), (225, 190, GREY), (385, 215, GREY))):
            g += person(x, 740, h, f, dash=i == 0, op=.75 if i == 0 else 1)
        for k2 in range(4):
            g += paw(520 + k2 * 90, 758 - (k2 % 2) * 26, .34, WHITE, rot=-90)
        g += f"<path d='M 330,440 H 90 M 118,414 L 88,440 L 118,466' fill='none' stroke='{INK}' stroke-width='8' stroke-linecap='round' stroke-linejoin='round'/>"
        g += board(210, 360, "ממשיכים הלאה", 36, WHITE)
        return svg(760, g)
    if k == "back":
        g = sitter(700, 740, 1.16, sign="אני ער!")
        g += board(230, 330, "עברו לתחביב אחר", 32) + board(230, 240, "חברים ומשפחה", 32)
        g += person(120, 740, 220, GREY) + person(300, 740, 250, GREY)
        g += heart(120, 480, 1.4) + bubble(300, 435, 34)
        return svg(760, g)
    if k == "audience":
        g = sitter(690, 740, 1.16, play=True)
        for x, h, f in ((80, 200, MINT_L), (215, 235, MINT), (350, 200, MINT_L)):
            g += person(x, 706, h, f)
        g += log(0, 440, 722)
        g += note(420, 400, 1.0) + note(300, 330, .8, WHITE) + note(520, 280, .8, WHITE)
        g += board(180, 420, "רוצים ללמוד עכשיו", 32, MINT_L)
        return svg(760, g)
    if k == "route":
        g = ""
        xs = (850, 770, 850, 770, 850)
        for i, l in enumerate(sc["labels"]):
            last = i == len(sc["labels"]) - 1
            y = 90 + i * 172
            if not last:
                g += (f"<path d='M {xs[i]},{y + 60} Q {(xs[i] + xs[i + 1]) / 2 + (36 if i % 2 == 0 else -36)},{y + 80} {xs[i + 1]},{y + 86}' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round' stroke-dasharray='2 14' opacity='.55'/>")
            g += paw(xs[i], y, 1.0, WHITE if last else (MINT if i % 2 == 0 else MINT_L), str(i + 1), last, 0)
            g += (f"<text x='{xs[i] - 100}' y='{y + 22}' font-family='Heebo' font-weight='900' font-size='48' text-anchor='start' direction='rtl' "
                  f"fill='{SUB if last else INK}'>{l}</text>")
        g += sitter(90, 850, .43, play=True)
        return svg(860, g)
    if k == "both":
        g = den(600, 700, 660, 560) + sitter(600, 700, .92, play=True)
        for x, h, f in ((70, 200, MINT_L), (215, 240, MINT)):
            g += person(x, 720, h, f)
        g += person(890, 720, 200, MINT_L) + heart(215, 425, 1.6, MINT, INK) + note(330, 330, .9) + note(70, 430, .7, WHITE)
        return svg(740, g)
    return ""


def pine(x, y, h, col):
    return "".join(f"<path d='M {x},{y - h + k * h * .22} L {x + h * (.16 + .06 * k)},{y - h * .62 + k * h * .24} H {x - h * (.16 + .06 * k)} Z' fill='{col}'/>" for k in range(3))


def backdrop(gy):
    r = random.Random(60)
    g = f"<svg width='1080' height='1350' style='position:absolute;inset:0'>"
    g += f"<path d='M 0,{gy - 330} L 190,{gy - 520} L 400,{gy - 340} L 640,{gy - 560} L 860,{gy - 360} L 1080,{gy - 500} V 1350 H 0 Z' fill='#C9C2EA' opacity='.55'/>"
    for k in range(13):
        g += pine(k * 92 - 10 + r.randint(-14, 14), gy + 12, r.randint(200, 330), "#BDB5E2")
    g += f"<path d='M 0,{gy} Q 270,{gy - 26} 540,{gy} T 1080,{gy} V 1350 H 0 Z' fill='{GROUND}'/>"
    return g + "</svg>"


def ad_bear(spec):
    slides = spec["slides"]; n = len(slides); out = []
    tile = lambda h: f"<div style='background:{INK};border-radius:20px;padding:12px 20px;display:inline-flex'>{logo(h)}</div>"
    for i, s in enumerate(slides):
        end = s.get("layout") == "end"
        route = not end and s["scene"]["kind"] == "route"
        wrap = (f"<style>.bg mark{{color:{MINT_D};background:none}}</style><div class='bg' style='position:absolute;inset:0;overflow:hidden;"
                f"color:{INK};background:linear-gradient(180deg,{SKY2} 0%,{SKY} 70%)'>" + ("" if route else backdrop(1190 if end else 1130)))
        if end:
            out.append(wrap + f"""<div style='position:absolute;left:70px;bottom:70px;width:940px'>{svg(300, sitter(130, 290, .72, play=True) + note(270, 60, .7))}</div>
            <div style='position:absolute;inset:0;padding:110px 90px;display:flex;flex-direction:column;gap:38px'>
              <div>{tile(120)}</div>
              <h2 style='font-size:{s.get('size', 66)}px;line-height:1.2'>{s['head']}</h2>
              <p style='font-size:36px;color:{SUB};font-weight:700;line-height:1.4'>{s['body']}</p>
              <div><div style='display:inline-block;background:{MINT};color:{INK};font-weight:800;font-size:44px;padding:24px 46px;border-radius:999px'>{s['cta']}</div></div>
              <div><span style='display:inline-block;font-size:28px;font-weight:700;padding:8px 22px;border-radius:999px;border:2px solid {INK};background:{WHITE}'>{s['tag']}</span></div></div></div>""")
            continue
        dots = "".join(f"<i style='flex:1;height:6px;border-radius:3px;background:{MINT_D if k <= i else 'rgba(16,27,79,.18)'}'></i>" for k in range(n))
        st = (f"<div style='position:absolute;left:96px;bottom:{s.get('stamp_bottom', 800)}px;transform:rotate(-4deg);background:{MINT};color:{INK};"
              f"border-radius:10px;padding:10px 30px;font-size:42px;font-weight:900'>{s['stamp']}</div>" if s.get("stamp") else "")
        out.append(wrap + f"""<div style='position:absolute;bottom:{s.get('scene_bottom', 140)}px;left:70px;width:940px'>{scene(s['scene'])}</div>
          <div style='position:absolute;top:56px;left:80px;right:80px;display:flex;gap:10px'>{dots}</div>
          <div style='position:absolute;top:96px;right:80px;left:80px;display:flex;flex-direction:column;gap:14px'>
            <div style='font-size:32px;font-weight:900;color:{SUB}'>{s['kicker']}</div>
            <h2 style='font-size:{s.get('size', 62)}px;line-height:1.14'>{s['head']}</h2>
            {f"<p style='font-size:35px;color:{SUB};line-height:1.4;font-weight:700'>{s['body']}</p>" if s.get('body') else ''}</div>{st}
          <div style='position:absolute;bottom:26px;right:80px;left:80px;display:flex;justify-content:space-between;align-items:center'>{tile(58)}
            <span style='font-size:26px;font-weight:700;background:{WHITE};border-radius:6px;padding:2px 12px'>{spec.get('note', 'המחשה')}</span></div></div>""")
    return out
