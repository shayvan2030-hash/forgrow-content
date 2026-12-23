"""Extra ad layouts, set 59 (added 2026-12-23).

ad_ferris — carousel on a NIGHT fairground background (string lights on the end card): a FERRIS WHEEL (new illustration type).
            Business problem: A CANCELLED APPOINTMENT AT THE LAST MINUTE and nobody relevant to tell about the free slot.
            A small facial-treatment studio (fictional, "המחשה"): the wheel keeps turning and one cabin stays empty.
            A relevant organic audience = people who live nearby and are interested; the route (discover -> follow ->
            keep seeing -> understand the offer -> maybe reach out or buy) is five numbered cabins, top to bottom.
            ForGrow only with the approved wording. No results, no dashboards, no chats, no real brands.
            Original logo, placed directly on the navy background it was supplied for.
"""
import math
from render import logo
from ads_extra28 import label, person
from ads_extra31 import heart, MINT, MINT_L, INK, GREY

NIGHT = "#16235F"
GROUND = "#0C1540"
LAV = "#C5CBEE"
PERI = "#8799DB"
CORAL = "#EE8B78"
SUN = "#F3C969"
WHITE = "#FFFFFF"
COLS = (CORAL, SUN, PERI, LAV)


def cabin(x, y, s=1.0, col=CORAL, rider=GREY, num=None, dash=False, empty=False):
    """Gondola hanging from the rim point (x, y); about 116 x 130 at s=1."""
    g = f"<g transform='translate({x:.1f} {y:.1f}) scale({s:.2f})' stroke-linejoin='round'>"
    g += f"<line x1='0' y1='0' x2='0' y2='26' stroke='{WHITE}' stroke-width='6'/>"
    d = " stroke-dasharray='11 8'" if dash or empty else ""
    line = WHITE if dash or empty else INK
    body = NIGHT if dash or empty else col
    g += f"<path d='M -58,58 L -58,118 Q -58,142 -34,142 L 34,142 Q 58,142 58,118 L 58,58 Z' fill='{body}' stroke='{line}' stroke-width='5'{d}/>"
    if num:
        g += label(0, 116, num, WHITE if dash else INK, 52)
    elif not empty:
        g += f"<path d='M -46,62 H 46 V 104 H -46 Z' fill='{WHITE}' stroke='{INK}' stroke-width='4'/>"
        g += (f"<path d='M -24,104 Q -24,86 0,86 Q 24,86 24,104 Z' fill='{rider}' stroke='{INK}' stroke-width='4'/>"
              f"<circle cx='0' cy='76' r='12' fill='{rider}' stroke='{INK}' stroke-width='4'/>")
    g += f"<path d='M -68,58 Q -58,22 0,20 Q 58,22 68,58 Z' fill='{body if dash or empty else WHITE}' stroke='{line}' stroke-width='5'{d}/>"
    g += f"<circle cx='0' cy='0' r='9' fill='{SUN}' stroke='{INK}' stroke-width='3'/>"
    return g + "</g>"


def rim(cx, cy, R, n, rot=0, legs=None):
    """Rims, spokes and hub. legs = ground y for the A-frame."""
    g = ""
    if legs:
        for sg in (-1, 1):
            g += f"<line x1='{cx}' y1='{cy}' x2='{cx + sg * R * .56:.1f}' y2='{legs}' stroke='{PERI}' stroke-width='18' stroke-linecap='round'/>"
    for r, w in ((R, 9), (R * .86, 5)):
        g += f"<circle cx='{cx}' cy='{cy}' r='{r:.1f}' fill='none' stroke='{LAV}' stroke-width='{w}'/>"
    for k in range(n * 2):
        a = math.radians(rot + k * 180 / n)
        g += (f"<line x1='{cx}' y1='{cy}' x2='{cx + R * math.sin(a):.1f}' y2='{cy - R * math.cos(a):.1f}' "
              f"stroke='{LAV}' stroke-width='{5 if k % 2 == 0 else 2.5}'/>")
    m = max(24, int(R / 9))
    for k in range(m):
        a = 2 * math.pi * k / m
        g += f"<circle cx='{cx + R * .93 * math.sin(a):.1f}' cy='{cy - R * .93 * math.cos(a):.1f}' r='5' fill='{SUN}'/>"
    return g + (f"<circle cx='{cx}' cy='{cy}' r='{R * .14:.1f}' fill='{MINT}' stroke='{INK}' stroke-width='5'/>"
                f"<circle cx='{cx}' cy='{cy}' r='{R * .05:.1f}' fill='{WHITE}' stroke='{INK}' stroke-width='4'/>")


def wheel(cx, cy, R, n=8, s=1.0, legs=None, special=None, empty=True, happy=()):
    """Full wheel. special = index of the free cabin (clockwise from the top)."""
    g = rim(cx, cy, R, n, 0, legs)
    for k in range(n):
        a = 2 * math.pi * k / n
        x, y = cx + R * math.sin(a), cy - R * math.cos(a)
        if k == special:
            g += cabin(x, y, s, empty=True) if empty else cabin(x, y, s, MINT, MINT)
        else:
            g += cabin(x, y, s, COLS[k % 4], MINT_L if k in happy else GREY)
    return g


def sign(cx, cy, txt, col=WHITE, fs=36, w=None, tc=INK):
    w = w or len(txt) * fs * .56 + 48
    return (f"<rect x='{cx - w / 2:.1f}' y='{cy - fs * .95:.1f}' width='{w:.1f}' height='{fs * 1.9:.1f}' rx='14' fill='{col}' stroke='{INK}' stroke-width='4'/>"
            + label(cx, cy + fs * .36, txt, tc, fs))


def ground(y, h=400):
    return f"<rect x='-100' y='{y}' width='1140' height='{h}' fill='{GROUND}'/><rect x='-100' y='{y}' width='1140' height='6' fill='{PERI}' opacity='.6'/>"


def svg(h, g):
    return f"<svg width='940' height='{h}' viewBox='0 0 940 {h}' style='overflow:visible'>{g}</svg>"


def scene(sc):
    k = sc["kind"]
    if k == "intro":
        R, cx, cy = 300, 470, 370
        g = ground(850) + wheel(cx, cy, R, 8, .92, 850, special=2)
        return svg(900, g + sign(cx + R + 58, cy + 172, "16:00 פנוי", MINT, 34))
    if k == "away":
        g = ground(720)
        g += f"<line x1='700' y1='20' x2='700' y2='70' stroke='{WHITE}' stroke-width='6'/>" + cabin(700, 60, 2.5, empty=True)
        g += sign(700, 296, "16:00", MINT, 44)
        g += sign(700, 500, "התפנה תור", WHITE, 46)
        for x, h, t in ((130, 220, "גרים רחוק"), (370, 220, "קולגות")):
            g += person(x, 720, h, GREY) + sign(x, 450, t, LAV, 32) + heart(x, 385, 1.3)
        g += person(250, 720, 170, GREY) + sign(250, 280, "משפחה וחברים", LAV, 32) + heart(250, 215, 1.3)
        g += f"<line x1='250' y1='314' x2='250' y2='536' stroke='{LAV}' stroke-width='4' stroke-dasharray='4 12' stroke-linecap='round'/>"
        return svg(760, g)
    if k == "near":
        g = ground(720)
        g += f"<line x1='690' y1='10' x2='690' y2='70' stroke='{WHITE}' stroke-width='6'/>" + cabin(690, 50, 2.9, MINT, MINT)
        g += sign(690, 540, "16:00", WHITE, 46)
        for x, h, f in ((95, 190, MINT_L), (245, 240, MINT), (400, 190, MINT_L)):
            g += person(x, 720, h, f)
        g += sign(245, 340, "גרים קרוב", WHITE, 40) + sign(245, 250, "מכירים את הסטודיו", WHITE, 40)
        g += heart(245, 440, 1.7, MINT, INK)
        return svg(760, g)
    if k == "route":
        # centre of a huge wheel sits off the right edge; cabins run down its left rim, labels read right to left
        cx, cy, R = 1120, 440, 540
        g = ("<defs><linearGradient id='fd' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#000'/><stop offset='.08' stop-color='#fff'/>"
             "<stop offset='.88' stop-color='#fff'/><stop offset='1' stop-color='#000'/></linearGradient>"
             "<mask id='mk' maskUnits='userSpaceOnUse' x='0' y='-10' width='1100' height='890'><rect x='0' y='-10' width='1100' height='890' fill='url(#fd)'/></mask></defs>"
             f"<g mask='url(#mk)'>{rim(cx, cy, R, 16)}</g>")
        for i, l in enumerate(sc["labels"]):
            last = i == len(sc["labels"]) - 1
            y = 20 + i * 176
            x = cx - math.sqrt(R * R - (y - cy) ** 2)
            g += cabin(x, y, 1.0, MINT if i % 2 == 0 else MINT_L, num=str(i + 1), dash=last)
            lx = min(x - 92, cx - math.sqrt(R * R - (y + 108 - cy) ** 2) - 26)   # keep the label clear of the rim
            g += (f"<text x='{lx:.1f}' y='{y + 108}' font-family='Heebo' font-weight='900' font-size='{sc.get('fs', 46)}' "
                  f"text-anchor='start' direction='rtl' fill='{LAV if last else WHITE}'>{l}</text>")
        return svg(890, g)
    if k == "both":
        g = ground(690) + wheel(640, 300, 225, 8, .7, 690, special=2, empty=False, happy=(1, 3, 4, 5, 6, 7, 0))
        g += person(70, 690, 170, MINT_L) + person(200, 690, 215, MINT) + person(330, 690, 170, MINT_L)
        g += heart(200, 430, 1.5, MINT, INK)
        return svg(740, g)
    return ""


def garland(y, dip):
    p = f"<path d='M -10,{y} Q 270,{y + dip} 540,{y} Q 810,{y + dip} 1090,{y}' fill='none' stroke='{PERI}' stroke-width='4'/>"
    for half in (0, 1):
        for k in range(1, 8):
            t = k / 8
            x = 540 * half + 540 * t
            yy = y + dip * 2 * t * (1 - t)
            p += f"<circle cx='{x:.0f}' cy='{yy + 14:.0f}' r='11' fill='{(SUN, MINT, CORAL, LAV)[(k + half) % 4]}'/>"
    return f"<svg width='1080' height='1350' style='position:absolute;inset:0'>{p}</svg>"


def ad_ferris(spec):
    slides = spec["slides"]; n = len(slides); out = []
    for i, s in enumerate(slides):
        wrap = (f"<style>.bg mark{{color:{MINT};background:none}}</style><div class='bg' style='position:absolute;inset:0;overflow:hidden;"
                f"color:{WHITE};background:linear-gradient(180deg,#101B4F 0%,{NIGHT} 55%,#26357F 100%)'>")
        if s.get("layout") == "end":
            out.append(wrap + garland(70, 110) + garland(1180, 110) + f"""<div style='position:absolute;inset:0;padding:110px 90px;display:flex;flex-direction:column;justify-content:center;gap:40px'>
              {logo(170)}
              <h2 style='font-size:{s.get('size', 60)}px;line-height:1.2'>{s['head']}</h2>
              <p style='font-size:36px;color:{LAV};font-weight:700'>{s['body']}</p>
              <div><div style='display:inline-block;background:{MINT};color:{INK};font-weight:800;font-size:42px;padding:24px 46px;border-radius:999px'>{s['cta']}</div></div>
              <div><span style='display:inline-block;font-size:28px;font-weight:700;padding:8px 22px;border-radius:999px;border:2px solid {LAV};color:{LAV}'>{s['tag']}</span></div></div></div>""")
            continue
        dots = "".join(f"<i style='flex:1;height:6px;border-radius:3px;background:{MINT if k <= i else 'rgba(255,255,255,.22)'}'></i>" for k in range(n))
        st = (f"<div style='position:absolute;left:96px;bottom:{s.get('stamp_bottom', 800)}px;transform:rotate(-4deg);background:{MINT};color:{INK};"
              f"border-radius:10px;padding:10px 30px;font-size:42px;font-weight:900'>{s['stamp']}</div>" if s.get("stamp") else "")
        out.append(wrap + f"""<div style='position:absolute;left:0;right:0;bottom:0;height:130px;background:{GROUND if s['scene']['kind'] != 'route' else 'none'}'></div>
          <div style='position:absolute;bottom:{s.get('scene_bottom', 110)}px;left:70px;width:940px'>{scene(s['scene'])}</div>
          <div style='position:absolute;top:56px;left:80px;right:80px;display:flex;gap:10px'>{dots}</div>
          <div style='position:absolute;top:104px;right:80px;left:80px;display:flex;flex-direction:column;gap:14px'>
            <div style='font-size:32px;font-weight:900;color:{SUN}'>{s['kicker']}</div>
            <h2 style='font-size:{s.get('size', 62)}px;line-height:1.14'>{s['head']}</h2>
            {f"<p style='font-size:35px;color:{LAV};line-height:1.4;font-weight:700'>{s['body']}</p>" if s.get('body') else ''}</div>{st}
          <div style='position:absolute;bottom:28px;right:80px;left:80px;display:flex;justify-content:space-between;align-items:center'>{logo(84)}
            <span style='font-size:26px;color:{INK};font-weight:700;background:{WHITE};border-radius:6px;padding:2px 12px'>{spec.get('note', 'המחשה')}</span></div></div>""")
    return out
