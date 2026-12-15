"""Extra ad layouts, set 51 (added 2026-12-15).

ad_junction — carousel on a pale steel-blue background with a faint grid of small crosses: a railway junction seen
             from above (new illustration type: tracks, a switch lever, a small train, station boards, a signal).
             Business problem: the business changed what it offers (a pivot). A small catering business (fictional,
             "המחשה") moved from catering for events to weekly home-meal trays. Most followers came for the old offer,
             so the train has moved onto a new track while the audience still waits on the old one: new content
             reaches people who followed for something else and they keep scrolling. A new offer needs people who are
             interested in it now: a relevant organic audience waiting at the new station, from which a route can
             start (discover -> follow -> keep seeing -> understand the offer -> maybe reach out or buy), shown as five
             numbered stops on a track. ForGrow is shown as a signal ("and measure what happens next"). No numbers, no
             dashboards. Original logo on a navy tile.
"""
import math

from ads_extra28 import person, tag, label, arrow
from ads_extra31 import frame, qbubble, heart, MINT, MINT_L, INK, MINT_D, SUB, GREY, GREY_D

BG = "#E4ECF2"
CROSS = "#C3D2E0"
GRAVEL = "#D8CDB8"
SLEEPER = "#9C7A55"
CAR = "#8799DB"
BOARD = "#FFFFFF"

OLD = "אירועים"
NEW = "מגשים לבית"


def track(d, w=1.0, gravel=GRAVEL):
    """Two rails with sleepers between them, drawn along any SVG path."""
    o, i, s = 34 * w, 24 * w, 22 * w
    return (f"<path d='{d}' fill='none' stroke='{INK}' stroke-width='{o:.1f}' stroke-linejoin='round'/>"
            f"<path d='{d}' fill='none' stroke='{gravel}' stroke-width='{i:.1f}' stroke-linejoin='round'/>"
            f"<path d='{d}' fill='none' stroke='{SLEEPER}' stroke-width='{s:.1f}' stroke-dasharray='{7 * w:.1f} {14 * w:.1f}'/>")


def train(cx, cy, ang=0, s=1.0, cars=1, loco=MINT):
    """Small toy train seen from above; loco centred at cx,cy heading towards `ang` (0 = up, clockwise)."""
    g = f"<g transform='translate({cx:.1f} {cy:.1f}) rotate({ang}) scale({s:.2f})'>"
    for k in range(cars, 0, -1):
        y = k * 122
        g += (f"<rect x='-34' y='{y - 52}' width='68' height='104' rx='14' fill='{CAR}' stroke='{INK}' stroke-width='5'/>"
              f"<rect x='-20' y='{y - 36}' width='40' height='72' rx='8' fill='#C5CBEE' stroke='{INK}' stroke-width='3'/>"
              f"<line x1='0' y1='{y - 70}' x2='0' y2='{y - 52}' stroke='{INK}' stroke-width='6'/>")
    g += (f"<path d='M -36,56 L -36,-30 Q -36,-62 0,-66 Q 36,-62 36,-30 L 36,56 Z' fill='{loco}' stroke='{INK}' "
          f"stroke-width='5' stroke-linejoin='round'/>"
          f"<rect x='-24' y='6' width='48' height='40' rx='8' fill='{INK}'/>"
          f"<circle cx='0' cy='-28' r='13' fill='#FFFFFF' stroke='{INK}' stroke-width='4'/>")
    return g + "</g>"


def board(cx, cy, txt, fs=34, good=True, post=60, dash=False):
    """Station name board on two short legs (legs go down from the board)."""
    w = len(txt) * fs * .58 + 56
    h = fs * 1.7
    d = " stroke-dasharray='9 7'" if dash else ""
    g = ""
    for lx in (cx - w * .3, cx + w * .3):
        g += f"<line x1='{lx:.1f}' y1='{cy:.1f}' x2='{lx:.1f}' y2='{cy + h / 2 + post:.1f}' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>"
    g += (f"<rect x='{cx - w / 2:.1f}' y='{cy - h / 2:.1f}' width='{w:.1f}' height='{h:.1f}' rx='12' fill='{BOARD}' "
          f"stroke='{MINT_D if good else INK}' stroke-width='6'{d}/>")
    g += label(cx, cy + fs * .36, txt, INK if good else GREY_D, fs)
    return g


def lever(cx, by, right=True, s=1.0):
    """Switch lever box: handle thrown to the right (towards the new track) or left."""
    a = 28 if right else -28
    g = f"<g transform='translate({cx:.1f} {by:.1f}) scale({s:.2f})'>"
    g += (f"<g transform='rotate({a})'><line x1='0' y1='-6' x2='0' y2='-96' stroke='{INK}' stroke-width='10' stroke-linecap='round'/>"
          f"<circle cx='0' cy='-100' r='16' fill='{MINT}' stroke='{INK}' stroke-width='5'/></g>"
          f"<rect x='-46' y='-22' width='92' height='42' rx='10' fill='#B9875A' stroke='{INK}' stroke-width='5'/>")
    return g + "</g>"


def signal(cx, by, h=230, on=True):
    """Railway signal on a post: a mint light when on."""
    top = by - h
    return (f"<line x1='{cx}' y1='{by}' x2='{cx}' y2='{top + 40}' stroke='{INK}' stroke-width='9' stroke-linecap='round'/>"
            f"<rect x='{cx - 34}' y='{top - 54}' width='68' height='120' rx='22' fill='{INK}'/>"
            f"<circle cx='{cx}' cy='{top - 22}' r='20' fill='{'#2B3566' if on else '#E2574C'}'/>"
            f"<circle cx='{cx}' cy='{top + 32}' r='20' fill='{MINT if on else '#2B3566'}'/>"
            + (f"<circle cx='{cx}' cy='{top + 32}' r='36' fill='{MINT}' opacity='.28'/>" if on else "")
            + f"<rect x='{cx - 50}' y='{by - 10}' width='100' height='20' rx='8' fill='{INK}'/>")


def post_card(cx, cy, s=1.0):
    """A generic post: a card with a meal tray drawing (no UI, no numbers)."""
    g = f"<g transform='translate({cx:.1f} {cy:.1f}) scale({s:.2f})'>"
    g += (f"<rect x='-90' y='-110' width='180' height='220' rx='18' fill='#FFFFFF' stroke='{INK}' stroke-width='5'/>"
          f"<rect x='-70' y='-90' width='140' height='120' rx='10' fill='{MINT_L}'/>"
          f"<rect x='-54' y='-66' width='108' height='72' rx='10' fill='#FFFFFF' stroke='{INK}' stroke-width='4'/>"
          f"<line x1='0' y1='-66' x2='0' y2='6' stroke='{INK}' stroke-width='4'/>"
          f"<line x1='-54' y1='-30' x2='0' y2='-30' stroke='{INK}' stroke-width='4'/>"
          f"<circle cx='27' cy='-30' r='16' fill='{MINT}' stroke='{INK}' stroke-width='3'/>"
          f"<rect x='-70' y='50' width='110' height='14' rx='7' fill='{GREY}'/>"
          f"<rect x='-70' y='76' width='70' height='14' rx='7' fill='{GREY}'/>")
    return g + "</g>"


def junction(base=860, split=600, lx=230, rx=710, top=60, curve=120):
    """Main line from the bottom, splitting into an old (left) and a new (right) branch."""
    old = f"M 470,{base} L 470,{split} C 470,{split - curve} {lx},{split - curve - 40} {lx},{split - 2 * curve - 60} L {lx},{top}"
    new = f"M 470,{split} C 470,{split - curve} {rx},{split - curve - 40} {rx},{split - 2 * curve - 60} L {rx},{top}"
    return old, new


def scene(sc, w=940):
    k = sc["kind"]
    if k == "intro":
        g = f"<svg width='{w}' height='880' viewBox='0 0 {w} 880'>"
        old, new = junction(880, 620, 230, 710, 150)
        g += track(old) + track(new)
        g += board(230, 92, OLD, 34, good=False, post=40)
        g += board(710, 92, NEW, 34, good=True, post=40)
        for x, by in ((90, 300), (370, 270), (92, 450), (360, 420)):
            g += person(x, by, 92, GREY, dash=True)
        g += qbubble(840, 290, 34, GREY_D)
        g += train(710, 340, 0, .95, 1)
        g += lever(620, 760, right=True)
        g += tag(240, 790, "העסק עבר למסלול חדש", "#FFFFFF", MINT_D, 30)
        return g + "</svg>"
    if k == "gap":
        g = f"<svg width='{w}' height='800' viewBox='0 0 {w} 800'>"
        old, new = junction(800, 600, 210, 730, 160)
        g += track(old, .85) + track(new, .85)
        g += board(210, 98, OLD, 32, good=False, post=40)
        g += board(730, 98, NEW, 32, good=True, post=40)
        g += train(730, 330, 0, .8, 1)
        crowd = ((80, 320), (345, 300), (80, 470), (360, 440), (170, 610))
        for x, by in crowd:
            g += person(x, by, 84, GREY, dash=True)
        g += qbubble(470, 250, 32, GREY_D)
        g += post_card(845, 560, .75)
        g += arrow(760, 520, 430, 400, GREY_D, 6)
        g += tag(210, 720, "באו בשביל האירועים", "#FFFFFF", GREY_D, 28)
        g += tag(735, 720, "הפוסט על ההצעה החדשה", "#FFFFFF", MINT_D, 28)
        return g + "</svg>"
    if k == "split":
        g = f"<svg width='{w}' height='840' viewBox='0 0 {w} 840'>"
        for cx, good in ((705, False), (235, True)):
            x0 = cx - 215
            g += (f"<clipPath id='c{cx}'><rect x='{x0}' y='40' width='430' height='640' rx='26'/></clipPath>"
                  f"<rect x='{x0}' y='40' width='430' height='640' rx='26' fill='#FBFCFE'/><g clip-path='url(#c{cx})'>")
            g += track(f"M {cx - 70},700 L {cx - 70},200", .8)
            g += board(cx + 20, 120, NEW, 28, good=True, post=36)
            g += train(cx - 70, 470, 0, .7, 1)
            if good:
                for x, by, f in ((cx + 40, 330, MINT), (cx + 130, 340, MINT_L), (cx + 60, 460, MINT_L),
                                 (cx + 150, 470, MINT), (cx + 100, 590, MINT)):
                    g += person(x, by, 76, f)
                g += heart(cx + 160, 230, .8, "#FFFFFF", MINT_D)
            else:
                g += qbubble(cx + 90, 330, 34, GREY_D)
                for x, by, ex in ((cx + 70, 520, 1), (cx + 40, 640, 1)):
                    g += person(x, by, 72, GREY, dash=True)
                    g += arrow(x + 34, by - 36, x + 110, by - 36, GREY_D, 5)
            g += "</g>"
            g += f"<rect x='{x0}' y='40' width='430' height='640' rx='26' fill='none' stroke='{INK}' stroke-width='5'/>"
        g += tag(705, 760, "קהל שבא בשביל הישן", "#FFFFFF", GREY_D, 28)
        g += tag(235, 760, "קהל רלוונטי לחדש", "#FFFFFF", MINT_D, 28)
        return g + "</svg>"
    if k == "route":
        labels = sc["labels"]; n = len(labels)
        g = f"<svg width='{w}' height='880' viewBox='0 0 {w} 880'>"
        ys = [120 + i * 155 for i in range(n)]
        g += track(f"M 870,840 L 870,20", .9)
        for i, (y, l) in enumerate(zip(ys, labels)):
            last = i == n - 1
            d = " stroke-dasharray='8 6'" if last else ""
            g += (f"<circle cx='870' cy='{y}' r='36' fill='{'#FFFFFF' if last else MINT}' stroke='{INK}' stroke-width='5'{d}/>"
                  + label(870, y + 13, str(i + 1), INK, 38))
            tw = len(l) * 40 * .56 + 48
            rx = 808 - tw
            g += (f"<rect x='{rx:.1f}' y='{y - 34:.1f}' width='{tw:.1f}' height='68' rx='34' fill='#FFFFFF' "
                  f"stroke='{INK}' stroke-width='4'{d}/>")
            g += label(rx + tw / 2, y + 14, l, SUB if last else INK, 40)
        return g + "</svg>"
    if k == "one":
        g = f"<svg width='{w}' height='700' viewBox='0 0 {w} 700'>"
        g += track("M 300,700 L 300,40", .95)
        g += train(300, 420, 0, .9, 1)
        g += signal(170, 560, 250, True)
        g += board(640, 110, NEW, 34, good=True, post=40)
        for x, by, f in ((500, 330, MINT), (620, 350, MINT_L), (740, 330, MINT), (540, 480, MINT_L), (680, 500, MINT),
                         (810, 470, MINT_L)):
            g += person(x, by, 88, f)
        g += heart(820, 250, .9, "#FFFFFF", MINT_D)
        return g + "</svg>"
    return ""


def crosses(end=False):
    g = ""
    for row in range(15):
        for col in range(12):
            x = 45 + col * 90 + (45 if row % 2 else 0)
            y = 45 + row * 90
            g += f"<path d='M {x - 8},{y} L {x + 8},{y} M {x},{y - 8} L {x},{y + 8}' stroke='{CROSS}' stroke-width='3' stroke-linecap='round'/>"
    return f"<svg width='1080' height='1350' viewBox='0 0 1080 1350' style='position:absolute;inset:0;opacity:{.5 if end else .75}'>{g}</svg>"


def ad_junction(spec):
    return frame(spec, scene, crosses, BG)
