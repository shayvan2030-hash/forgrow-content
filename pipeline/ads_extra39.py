"""Extra ad layouts, set 39 (added 2026-11-29, replaces ad_chalkboard for the day).

ad_clothesline — carousel on a pale aqua background with soft wind lines: a clothesline between two wooden posts with
          one peg slot per weekday (א׳..ו׳, right to left). Business problem: a neighbourhood salon (fictional) is full on
          Thursday and Friday and quiet Sunday to Wednesday — the content keeps reaching the same circle, who come on the
          same days. A wider relevant audience (people whose week looks different) can start a route (discover ->
          follow -> keep seeing -> understand the offer -> maybe reach out), shown as cards pinned with pegs.
          No promise that slots fill. Illustration only. Original logo on a navy tile.
"""
from ads_extra28 import label, person, tag
from ads_extra31 import frame, MINT, MINT_L, INK, MINT_D, SUB, GREY, GREY_D

BG = "#E3F1F0"
WIND = "#C7E2E0"
WOOD = "#B9824E"
WOOD_D = "#8E5D33"
PEG = "#E9C48F"
CORAL = "#F29B83"
SUN = "#FFC94D"
LAV = "#C5CBEE"
DAYS = ["א׳", "ב׳", "ג׳", "ד׳", "ה׳", "ו׳"]


def rope_y(x, x1, x2, y, sag):
    mid, half = (x1 + x2) / 2, (x2 - x1) / 2
    return y + sag * (1 - ((x - mid) / half) ** 2)


def line(x1, x2, y, sag, h):
    """Two posts and a sagging rope; posts stand on y + h."""
    g = ""
    for x in (x1, x2):
        g += f"<rect x='{x - 9}' y='{y - 20}' width='18' height='{h + 20}' rx='6' fill='{WOOD}' stroke='{INK}' stroke-width='4'/>"
        g += f"<rect x='{x - 26}' y='{y - 14}' width='52' height='14' rx='5' fill='{WOOD_D}' stroke='{INK}' stroke-width='3'/>"
    g += (f"<path d='M {x1},{y} Q {(x1 + x2) / 2:.1f},{y + 2 * sag:.1f} {x2},{y}' fill='none' stroke='{INK}' stroke-width='4'/>")
    return g


def peg(x, y):
    return f"<rect x='{x - 6:.1f}' y='{y - 16:.1f}' width='12' height='30' rx='4' fill='{PEG}' stroke='{INK}' stroke-width='3'/>"


def shirt(cx, top, w, col):
    h = w * .95; s = w * .22
    g = (f"<path d='M {cx - w * .18:.1f},{top:.1f} L {cx - w / 2:.1f},{top + s * .4:.1f} L {cx - w / 2 - s * .2:.1f},{top + s * 1.5:.1f} "
         f"L {cx - w * .32:.1f},{top + s * 1.6:.1f} L {cx - w * .32:.1f},{top + h:.1f} L {cx + w * .32:.1f},{top + h:.1f} "
         f"L {cx + w * .32:.1f},{top + s * 1.6:.1f} L {cx + w / 2 + s * .2:.1f},{top + s * 1.5:.1f} L {cx + w / 2:.1f},{top + s * .4:.1f} "
         f"L {cx + w * .18:.1f},{top:.1f} Q {cx:.1f},{top + s * .9:.1f} {cx - w * .18:.1f},{top:.1f} Z' fill='{col}' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/>")
    return g + peg(cx - w * .3, top + 4) + peg(cx + w * .3, top + 4)


def towel(cx, top, w, col):
    h = w * 1.05
    g = f"<rect x='{cx - w / 2:.1f}' y='{top:.1f}' width='{w:.1f}' height='{h:.1f}' rx='6' fill='{col}' stroke='{INK}' stroke-width='4'/>"
    g += f"<rect x='{cx - w / 2:.1f}' y='{top + h * .72:.1f}' width='{w:.1f}' height='{h * .1:.1f}' fill='#FFFFFF' opacity='.7'/>"
    return g + peg(cx - w * .3, top + 4) + peg(cx + w * .3, top + 4)


def week(x1, x2, y, sag, full, cols=None, tags=True, w=96, fs=30, empty_pegs=True):
    """Clothes on the slots listed in `full` (indexes into DAYS, right to left). Empty slots get a lone peg."""
    n = len(DAYS); m = 70 + w * .25; step = (x2 - x1 - 2 * m) / (n - 1)
    g = ""
    cols = cols or {}
    for i, d in enumerate(DAYS):
        x = x2 - m - i * step
        ry = rope_y(x, x1, x2, y, sag)
        if tags:
            on = i in full
            g += (f"<circle cx='{x:.1f}' cy='{y - 62:.1f}' r='{fs * .9:.1f}' fill='{MINT if on else '#FFFFFF'}' stroke='{INK if on else GREY_D}' stroke-width='3'/>"
                  + label(x, y - 62 + fs * .34, d, INK if on else GREY_D, fs))
        if i in full:
            c = cols.get(i, MINT)
            g += shirt(x, ry, w, c) if i % 2 == 0 else towel(x, ry, w * .8, c)
        elif empty_pegs:
            g += peg(x, ry)
            g += (f"<rect x='{x - w * .36:.1f}' y='{ry + 14:.1f}' width='{w * .72:.1f}' height='{w * .8:.1f}' rx='6' fill='none' "
                  f"stroke='{GREY_D}' stroke-width='3' stroke-dasharray='8 8' opacity='.55'/>")
    return g


def scene(sc, w=940):
    k = sc["kind"]
    if k == "intro":
        g = f"<svg width='{w}' height='720' viewBox='0 0 {w} 720'>"
        g += line(20, 920, 250, 40, 440)
        g += week(20, 920, 250, 40, {4, 5}, {4: MINT, 5: CORAL}, w=140, fs=34)
        g += tag(700, 640, "ראשון עד רביעי: שקט", "#FFFFFF", GREY_D, 32)
        g += tag(210, 640, "חמישי ושישי: מלא", "#FFFFFF", MINT_D, 32)
        return g + "</svg>"
    if k == "same":
        g = f"<svg width='{w}' height='720' viewBox='0 0 {w} 720'>"
        g += line(20, 920, 120, 30, 600)
        g += week(20, 920, 120, 30, {4, 5}, {4: LAV, 5: LAV}, w=124, fs=30)
        xs = (120, 230, 340, 450)
        for x in xs:
            g += person(x, 690, 170, LAV)
        g += (f"<path d='M 300,500 C 300,400 250,320 225,262' fill='none' stroke='{SUB}' stroke-width='5' stroke-dasharray='4 12' stroke-linecap='round'/>")
        g += tag(700, 560, "אותו מעגל של אנשים", "#FFFFFF", SUB, 32)
        g += label(700, 630, "שבאים כשנוח להם", SUB, 30, 800)
        return g + "</svg>"
    if k == "split":
        g = f"<svg width='{w}' height='800' viewBox='0 0 {w} 800'>"
        # top (read first): same circle
        g += tag(470, 40, "התוכן מגיע רק לאותו מעגל", "#FFFFFF", GREY_D, 30)
        g += line(30, 910, 150, 18, 190)
        g += week(30, 910, 150, 18, {4, 5}, {4: LAV, 5: LAV}, w=90, fs=26)
        # bottom: plus a wider relevant audience
        g += tag(470, 430, "התוכן מגיע גם לקהל רלוונטי נוסף", "#FFFFFF", MINT_D, 30)
        g += line(30, 910, 540, 18, 190)
        g += week(30, 910, 540, 18, {0, 1, 2, 3, 4, 5},
                  {0: MINT, 1: SUN, 2: MINT_L, 3: CORAL, 4: LAV, 5: LAV}, w=90, fs=26)
        g += label(470, 790, "אנשים שהשבוע שלהם נראה אחרת יכולים להכיר אתכם", SUB, 28, 800)
        return g + "</svg>"
    if k == "route":
        labels = sc["labels"]; n = len(labels); rows = ""
        for i, l in enumerate(labels):
            last = i == n - 1
            rows += (f"<div style='position:relative;display:flex;align-items:center;gap:22px;background:{'#FFFFFF' if last else '#FFFFFF'};"
                     f"border:4px {'dashed' if last else 'solid'} {INK};border-radius:14px;padding:12px 26px;margin-top:24px;"
                     f"transform:rotate({(-1.2, .8, -.6, 1, -.4)[i % 5]}deg);box-shadow:8px 8px 0 rgba(16,27,79,.12)'>"
                     f"<span style='position:absolute;top:-24px;right:60px;width:16px;height:38px;border-radius:5px;background:{PEG};border:3px solid {INK}'></span>"
                     f"<span style='position:absolute;top:-24px;left:60px;width:16px;height:38px;border-radius:5px;background:{PEG};border:3px solid {INK}'></span>"
                     f"<span style='flex:none;width:58px;height:58px;border-radius:50%;background:{'#FFFFFF' if last else MINT};"
                     f"border:3.5px {'dashed' if last else 'solid'} {INK};display:flex;align-items:center;justify-content:center;font-size:30px;font-weight:900;color:{INK}'>{i + 1}</span>"
                     f"<span style='font-size:40px;font-weight:900;color:{SUB if last else INK}'>{l}</span></div>")
        return f"<div style='width:760px;display:flex;flex-direction:column'>{rows}</div>"
    if k == "one":
        g = f"<svg width='{w}' height='620' viewBox='0 0 {w} 620'>"
        g += line(20, 920, 110, 30, 490)
        g += week(20, 920, 110, 30, {0, 1, 2, 3, 4, 5},
                  {0: MINT, 1: SUN, 2: MINT_L, 3: CORAL, 4: MINT, 5: LAV}, w=104, fs=30, tags=True)
        for x, h, f in ((130, 170, MINT), (250, 130, MINT_L), (690, 135, MINT_L), (810, 175, MINT)):
            g += person(x, 600, h, f)
        return g + "</svg>"
    return ""


def wind(end=False):
    g = ""
    for k in range(9):
        y = 90 + k * 150
        x = (k * 233) % 700
        g += (f"<path d='M {x},{y} q 60,-26 120,0 t 120,0 q 40,18 70,-8' fill='none' stroke='{WIND}' stroke-width='6' "
              f"stroke-linecap='round'/>")
    return f"<svg width='1080' height='1350' viewBox='0 0 1080 1350' style='position:absolute;inset:0;opacity:{.6 if end else 1}'>{g}</svg>"


def ad_clothesline(spec):
    return frame(spec, scene, wind, BG)
