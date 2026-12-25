"""Extra ad layouts, set 61 (added 2026-12-25).

ad_parrot — carousel on a sunny marigold background with tone-on-tone jungle leaves: a PARROT on a perch (new illustration type).
          Business problem: EVERY INQUIRY STARTS FROM ZERO — the owner repeats the same explanation like a parrot, because
          the people who call have never seen the business before. A small interior-design studio (fictional, "המחשה").
          A relevant organic audience has a chance to see what is offered before the first message; the route
          (discover -> follow -> keep seeing -> understand the offer -> maybe reach out or buy) is five numbered wooden beads on a parrot toy.
          ForGrow only with the approved wording. No results, no dashboards, no chats, no real brands.
          Original logo on a navy tile.
"""
from render import logo
from ads_extra28 import label, person, bubble
from ads_extra31 import heart, MINT, MINT_L, INK, GREY

BG, BG2, LEAF = "#FFD465", "#FFE59A", "#F6BE3F"
DARK_MINT = "#075E49"
SUB = "#2C3566"
RED, RED_D, BLUE, YEL = "#EE5A4F", "#C93F38", "#5B73D6", "#FFF1C2"
WOOD, WOOD_D = "#C98B52", "#8F5A2C"
WHITE = "#FFFFFF"
ST = f"stroke='{INK}' stroke-width='5' stroke-linejoin='round' stroke-linecap='round'"


def parrot(x, y, s=1.0, talk=False, flip=False, happy=False):
    """Parrot standing on y (perch top), facing left; about 330 tall above the perch, tail hangs 150 below."""
    g = f"<g transform='translate({x} {y}) scale({-s if flip else s} {s})'>"
    g += f"<path d='M 40,-60 L 122,150 L 88,142 L 74,164 L 50,130 L 30,140 L 4,-40 Z' fill='{BLUE}' {ST}/><path d='M 46,-10 L 78,118 M 30,0 L 48,110' stroke='{INK}' stroke-width='4' fill='none'/>"
    g += f"<path d='M -78,-210 C -104,-110 -78,-14 0,0 C 74,6 106,-70 84,-150 C 72,-204 44,-240 20,-262 Z' fill='{RED}' {ST}/>"
    g += f"<path d='M -74,-160 C -84,-90 -60,-26 -8,-10 C -20,-60 -30,-120 -40,-170 Z' fill='{YEL}' opacity='.9'/>"
    g += f"<path d='M 6,-190 C 70,-190 112,-120 104,-10 C 92,14 78,20 66,30 C 20,-10 -16,-90 6,-190 Z' fill='{MINT}' {ST}/><path d='M 34,-120 Q 62,-104 90,-110 M 38,-76 Q 66,-58 100,-64 M 54,-34 Q 76,-18 100,-24' fill='none' stroke='{INK}' stroke-width='4' stroke-linecap='round'/>"
    g += f"<path d='M -20,-326 C -14,-372 18,-386 40,-378 C 28,-366 26,-356 26,-346 C 44,-358 62,-356 74,-344 C 54,-340 46,-330 40,-316 Z' fill='{MINT}' {ST}/>"
    g += f"<circle cx='-16' cy='-262' r='78' fill='{RED}' {ST}/>"
    g += f"<path d='M -84,-284 C -60,-318 -8,-306 -4,-262 C -6,-226 -44,-206 -76,-222 Z' fill='{WHITE}' stroke='{INK}' stroke-width='4'/>"
    if happy:
        g += f"<path d='M -56,-262 Q -40,-284 -24,-262' fill='none' stroke='{INK}' stroke-width='7' stroke-linecap='round'/>"
    else:
        g += f"<circle cx='-40' cy='-266' r='12' fill='{INK}'/><circle cx='-44' cy='-270' r='4' fill='{WHITE}'/>"
    if talk:
        g += f"<path d='M -74,-236 C -100,-222 -112,-204 -100,-190 C -82,-192 -62,-206 -58,-222 Z' fill='{INK}' {ST}/>"
    else:
        g += f"<path d='M -78,-242 C -96,-232 -100,-216 -90,-206 C -76,-208 -62,-216 -60,-228 Z' fill='{INK}' {ST}/>"
    g += f"<path d='M -72,-296 C -122,-306 -150,-268 -138,-214 C -124,-236 -98,-240 -70,-238 Z' fill='#3A4478' {ST}/>"
    for fx in (-34, 14):
        g += f"<path d='M {fx - 14},-4 V 14 M {fx},-4 V 18 M {fx + 14},-4 V 14' stroke='{INK}' stroke-width='11' stroke-linecap='round'/>"
    return g + "</g>"


def perch(x0, x1, y, post=None, base=None):
    g = ""
    if post:
        g += f"<rect x='{post - 11}' y='{y}' width='22' height='{base - y}' fill='{WOOD_D}' {ST}/><rect x='{post - 95}' y='{base - 22}' width='190' height='26' rx='13' fill='{WOOD_D}' {ST}/>"
    return g + f"<rect x='{x0}' y='{y}' width='{x1 - x0}' height='28' rx='14' fill='{WOOD}' {ST}/>"


def say(cx, cy, lines, fs=36, col=WHITE, tail=None, op=1, tc=INK, w=None):
    """Speech bubble; tail = (x, y) of the point it comes from."""
    w = w or max(len(t) for t in lines) * fs * .54 + 60
    h = len(lines) * fs * 1.25 + 40
    g = f"<g opacity='{op}'>"
    if tail:
        bx = max(cx - w / 2 + 50, min(cx + w / 2 - 50, tail[0]))
        by = cy + h / 2 - 3 if tail[1] > cy else cy - h / 2 + 3
        g += f"<path d='M {bx - 24:.0f},{by:.0f} L {tail[0]},{tail[1]} L {bx + 24:.0f},{by:.0f}' fill='{col}' {ST}/>"
    g += f"<rect x='{cx - w / 2:.0f}' y='{cy - h / 2:.0f}' width='{w:.0f}' height='{h:.0f}' rx='28' fill='{col}' {ST}/>"
    if tail:
        g += f"<path d='M {bx - 21:.0f},{by - 3 if tail[1] > cy else by + 3:.0f} h 42' stroke='{col}' stroke-width='9'/>"
    for k, t in enumerate(lines):
        g += label(cx, cy - h / 2 + 20 + fs * (.95 + 1.25 * k), t, tc, fs)
    return g + "</g>"


def card(cx, cy, kind, txt, s=1.0, rot=0):
    """A content card with a simple line drawing and a caption."""
    g = f"<g transform='translate({cx} {cy}) rotate({rot}) scale({s})'><rect x='-95' y='-120' width='190' height='240' rx='16' fill='{WHITE}' {ST}/><rect x='-78' y='-103' width='156' height='142' rx='8' fill='{MINT_L}'/>"
    L = f"fill='none' stroke='{INK}' stroke-width='5' stroke-linejoin='round' stroke-linecap='round'"
    if kind == "plan":
        g += f"<path d='M -56,-84 H 56 V 20 H -56 Z M 0,-84 V -44 M 0,-14 V 20 M -56,-30 H -26' {L}/>"
    if kind == "steps":
        g += f"<path d='M -58,18 V -10 H -20 V -42 H 18 V -74 H 58' {L}/><circle cx='-39' cy='-28' r='7' fill='{INK}'/><circle cx='-1' cy='-60' r='7' fill='{INK}'/>"
    if kind == "home":
        g += f"<path d='M -58,-30 L 0,-84 L 58,-30 M -42,-42 V 20 H 42 V -42' {L}/>" + heart(0, -8, 1.1, MINT, INK)
    return g + label(0, 88, txt, INK, 33) + "</g>"


def svg(h, g):
    return f"<svg width='940' height='{h}' viewBox='0 0 940 {h}' style='overflow:visible;display:block'>{g}</svg>"


def scene(sc):
    k = sc["kind"]
    if k == "intro":
        g = perch(530, 900, 575, 720, 800) + parrot(722, 575, 1.3, talk=True)
        for i, (cy, op) in enumerate(((150, .45), (310, .7), (480, 1))):
            g += say(238 + i * 10, cy, ["אנחנו מעצבים דירות…"], 40, WHITE, (530, 340) if i == 2 else None, op)
        g += label(238, 625, "שוב. ושוב. ושוב.", SUB, 42)
        return svg(810, g)
    if k == "calls":
        g = say(470, 80, ["מה כלול, איך זה עובד, למי זה מתאים…"], 42, WHITE, (690, 270))
        g += perch(610, 900, 560, 760, 740) + parrot(765, 560, 1.0, talk=True)
        for i, (x, h) in enumerate(((490, 240), (290, 215), (95, 240))):
            g += person(x, 740, h, GREY) + bubble(x, 740 - h - 62, 38)
            g += f"<rect x='{x - 74}' y='664' width='148' height='52' rx='10' fill='{WHITE}' stroke='{INK}' stroke-width='4'/>" + label(x, 702, f"פנייה {i + 1}", INK, 33)
        return svg(750, g)
    if k == "guess":
        g = person(470, 740, 330, GREY)
        g += say(180, 330, ["אתם בוחרים", "ספות?"], 40) + say(470, 180, ["רק משפצים?"], 40) + say(765, 330, ["זה גם לדירה", "קטנה?"], 40)
        for cx, cy, r in ((345, 420, 15), (378, 455, 10), (470, 290, 15), (470, 335, 10), (600, 420, 15), (565, 455, 10)):
            g += f"<circle cx='{cx}' cy='{cy}' r='{r}' fill='{WHITE}' stroke='{INK}' stroke-width='4'/>"
        g += perch(750, 930, 640, 840, 740) + parrot(842, 640, .55)
        return svg(750, g)
    if k == "seen":
        g = f"<path d='M 20,92 Q 330,150 640,92' fill='none' stroke='{INK}' stroke-width='6'/>"
        for x, y, kd, t, r in ((535, 250, "plan", "מה כלול", 3), (330, 262, "steps", "איך עובדים", 0), (125, 250, "home", "למי מתאים", -3)):
            g += card(x, y, kd, t, 1.0, r) + f"<rect x='{x - 10}' y='{y - 142}' width='20' height='48' rx='6' fill='{WOOD}' stroke='{INK}' stroke-width='4'/>"
        for x, h, f in ((125, 230, MINT_L), (330, 260, MINT), (535, 230, MINT_L)):
            g += person(x, 740, h, f)
        g += perch(670, 930, 560, 800, 740) + parrot(800, 560, .92, happy=True)
        return svg(750, g)
    if k == "route":
        n = len(sc["labels"])
        g = f"<path d='M 820,0 V {90 + (n - 1) * 165}' stroke='{WOOD_D}' stroke-width='12'/>"
        for i, l in enumerate(sc["labels"]):
            last = i == n - 1
            y = 90 + i * 165
            d = " stroke-dasharray='12 9'" if last else ""
            g += f"<rect x='750' y='{y - 56}' width='140' height='112' rx='40' fill='{WHITE if last else (MINT if i % 2 == 0 else MINT_L)}' stroke='{INK}' stroke-width='5'{d}/>"
            g += label(820, y + 21, str(i + 1), INK, 60)
            g += f"<text x='715' y='{y + 18}' font-family='Heebo' font-weight='900' font-size='50' text-anchor='start' direction='rtl' fill='{INK}'>{l}</text>"
        g += perch(-10, 160, 720, 75, 810) + parrot(75, 720, .5, flip=True, happy=True)
        return svg(820, g)
    if k == "both":
        g = perch(560, 900, 545, 730, 740) + parrot(728, 545, 1.12, happy=True)
        for x, h, f in ((85, 220, MINT_L), (255, 270, MINT), (425, 220, MINT_L)):
            g += person(x, 740, h, f)
        g += heart(255, 420, 1.7, MINT, INK)
        return svg(750, g)
    return ""


def leaf(x, y, s, rot, col):
    ribs = "".join(f"<path d='M 0,{-40 - k * 44} L {sg * (92 - abs(k - 1.5) * 16)},{-78 - k * 44}' stroke='{BG}' stroke-width='9' stroke-linecap='round'/>" for k in range(4) for sg in (-1, 1))
    return (f"<g transform='translate({x} {y}) rotate({rot}) scale({s})'><path d='M 0,0 C -130,-40 -130,-200 0,-290 C 130,-200 130,-40 0,0 Z' fill='{col}'/>"
            f"<path d='M 0,30 V -270' stroke='{BG}' stroke-width='9'/>{ribs}</g>")


def backdrop():
    g = "<svg width='1080' height='1350' style='position:absolute;inset:0;opacity:.62'>"
    for x, y, s, r in ((-20, 640, 1.2, 62), (1100, 760, 1.25, -64), (-30, 1010, 1.05, 38), (1110, 1130, 1.0, -38), (1090, 90, 1.0, -128), (0, 60, .95, 128)):
        g += leaf(x, y, s, r, LEAF)
    return g + "</svg>"


def ad_parrot(spec):
    slides = spec["slides"]; n = len(slides); out = []
    tile = lambda h: f"<div style='background:{INK};border-radius:20px;padding:12px 20px;display:inline-flex'>{logo(h)}</div>"
    floor = f"<div style='position:absolute;left:0;right:0;bottom:0;height:%dpx;background:#F2A93B;border-top:5px solid {INK}'></div>"
    for i, s in enumerate(slides):
        end = s.get("layout") == "end"
        wrap = (f"<style>.pr mark{{color:{DARK_MINT};background:none}}</style><div class='pr' style='position:absolute;inset:0;overflow:hidden;"
                f"color:{INK};background:linear-gradient(180deg,{BG2} 0%,{BG} 60%)'>{backdrop()}{floor % (120 if end else 152)}")
        if end:
            out.append(wrap + f"""<div style='position:absolute;left:70px;bottom:112px;width:940px'>{svg(420, perch(20, 290, 260, 155, 412) + parrot(155, 260, .74, happy=True, flip=True))}</div>
            <div style='position:absolute;inset:0;padding:110px 90px;display:flex;flex-direction:column;gap:36px'>
              <div>{tile(120)}</div>
              <h2 style='font-size:{s.get('size', 66)}px;line-height:1.2'>{s['head']}</h2>
              <p style='font-size:36px;color:{SUB};font-weight:700;line-height:1.4'>{s['body']}</p>
              <div><div style='display:inline-block;background:{MINT};color:{INK};border:4px solid {INK};font-weight:800;font-size:44px;padding:22px 44px;border-radius:999px'>{s['cta']}</div></div>
              <div><span style='display:inline-block;font-size:28px;font-weight:700;padding:8px 22px;border-radius:999px;border:2px solid {INK};background:{WHITE}'>{s['tag']}</span></div></div></div>""")
            continue
        dots = "".join(f"<i style='flex:1;height:6px;border-radius:3px;background:{DARK_MINT if k <= i else 'rgba(16,27,79,.2)'}'></i>" for k in range(n))
        st = (f"<div style='position:absolute;left:96px;bottom:{s.get('stamp_bottom', 800)}px;transform:rotate(-4deg);background:{MINT};color:{INK};"
              f"border:4px solid {INK};border-radius:10px;padding:8px 30px;font-size:42px;font-weight:900'>{s['stamp']}</div>" if s.get("stamp") else "")
        out.append(wrap + f"""<div style='position:absolute;bottom:{s.get('scene_bottom', 140)}px;left:70px;width:940px'>{scene(s['scene'])}</div>
          <div style='position:absolute;top:56px;left:80px;right:80px;display:flex;gap:10px'>{dots}</div>
          <div style='position:absolute;top:96px;right:80px;left:80px;display:flex;flex-direction:column;gap:14px'>
            <div style='font-size:32px;font-weight:900;color:{SUB}'>{s['kicker']}</div>
            <h2 style='font-size:{s.get('size', 62)}px;line-height:1.14'>{s['head']}</h2>
            {f"<p style='font-size:36px;color:{SUB};line-height:1.4;font-weight:700'>{s['body']}</p>" if s.get('body') else ''}</div>{st}
          <div style='position:absolute;bottom:26px;right:80px;left:80px;display:flex;justify-content:space-between;align-items:center'>{tile(58)}
            <span style='font-size:26px;font-weight:700;background:{WHITE};border-radius:6px;padding:2px 12px'>{spec.get('note', 'המחשה')}</span></div></div>""")
    return out
