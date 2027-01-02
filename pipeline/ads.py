"""Ad creatives with custom illustrations (built on render.py's brand, fonts and logo).

Usage: python3 pipeline/ads.py content/<date>/<slug>/spec.json
Supported spec types: "ad_local_map" (single 1080x1350 image), "ad_journey" (carousel, phone illustrations),
"ad_storefront" (single image, light background), "ad_calendar" (carousel, wall-calendar pages),
"ad_shape_video" (1080x1920 MP4, frame-by-frame shape-sorter animation) — the last three live in ads_extra.py;
"ad_scale" (image), "ad_signpost" (carousel), "ad_spotlight" (video) live in ads_extra2.py;
"ad_checklist" (carousel, clipboard self-check) lives in ads_extra3.py; "ad_theater" (carousel, theatre hall) in ads_extra4.py.
"""
import asyncio, base64, json, math, pathlib, random, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from playwright.async_api import async_playwright
from render import THEME as T, html, logo, shoot

W, H = 1080, 1350


def cta_button(text):
    return (f"<div style='display:inline-block;background:{T['acc']};color:{T['bg3']};font-weight:800;"
            f"font-size:38px;padding:22px 40px;border-radius:999px'>{text}</div>")


def tag(text):
    return (f"<span style='display:inline-block;font-size:26px;font-weight:700;padding:8px 20px;border-radius:999px;"
            f"border:2px solid {T['line']};color:{T['sub']}'>{text}</span>")


def top_bar(right_tag=None):
    return (f"<div style='position:absolute;top:64px;right:80px;left:80px;display:flex;justify-content:space-between;"
            f"align-items:flex-start'>{logo(118)}{tag(right_tag) if right_tag else ''}</div>")


# ---------------- Ad 1: local map ----------------
def map_svg(seed=4):
    rnd = random.Random(seed)
    w, h = 920, 420; cx, cy, r = 460, 210, 150
    streets = "".join(f"<line x1='{x}' y1='0' x2='{x + rnd.randint(-60, 60)}' y2='{h}' stroke='{T['line']}' stroke-width='2'/>"
                      for x in range(40, w, 92))
    streets += "".join(f"<line x1='0' y1='{y}' x2='{w}' y2='{y + rnd.randint(-40, 40)}' stroke='{T['line']}' stroke-width='2'/>"
                       for y in range(30, h, 84))
    inside, outside = [], []
    while len(inside) < 16:
        a = rnd.random() * 2 * math.pi; d = r * math.sqrt(rnd.random()) * 0.9
        if d > 46:
            inside.append((cx + d * math.cos(a), cy + d * math.sin(a)))
    while len(outside) < 70:
        x, y = rnd.uniform(14, w - 14), rnd.uniform(14, h - 14)
        if math.hypot(x - cx, y - cy) > r + 26:
            outside.append((x, y))
    dots = "".join(f"<circle cx='{x:.0f}' cy='{y:.0f}' r='9' fill='{T['peri']}' opacity='0.45'/>" for x, y in outside)
    dots += "".join(f"<circle cx='{x:.0f}' cy='{y:.0f}' r='12' fill='{T['acc']}'/>" for x, y in inside)
    icon = base64.b64encode((pathlib.Path(__file__).resolve().parents[1] / "brand" / "logo_icon.png").read_bytes()).decode()
    pin = f"<image href='data:image/png;base64,{icon}' x='{cx - 40}' y='{cy - 40}' width='80' height='80'/>"
    ring = (f"<circle cx='{cx}' cy='{cy}' r='{r}' fill='{T['acc']}' fill-opacity='0.08' stroke='{T['acc']}' "
            f"stroke-width='3' stroke-dasharray='14 10'/>")
    return (f"<svg width='{w}' height='{h}' viewBox='0 0 {w} {h}' xmlns='http://www.w3.org/2000/svg'>"
            f"<rect width='{w}' height='{h}' rx='28' fill='rgba(255,255,255,0.03)'/>{streets}{ring}{dots}{pin}</svg>")


def ad_local_map(spec):
    s = spec["image"]
    legend = (f"<div style='display:flex;gap:36px;font-size:28px;color:{T['sub']}'>"
              f"<span><span style='display:inline-block;width:20px;height:20px;border-radius:50%;background:{T['acc']};margin-left:10px'></span>{s['legend_in']}</span>"
              f"<span><span style='display:inline-block;width:18px;height:18px;border-radius:50%;background:{T['peri']};opacity:.5;margin-left:10px'></span>{s['legend_out']}</span></div>")
    body = f"""{top_bar(s.get('tag'))}
    <div style='position:absolute;top:220px;right:80px;left:80px;display:flex;flex-direction:column;gap:22px'>
      <h1 style='font-size:70px;line-height:1.1'>{s['head']}</h1>
      <div style='display:flex;flex-direction:column;gap:14px;align-items:center'>{map_svg()}{legend}
        <div style='font-size:22px;color:{T['sub']};align-self:flex-start'>המחשה</div></div>
      <p style='font-size:36px;color:{T['ink']};line-height:1.4'>{s['value']}</p>
      <div>{cta_button(s['cta'])}</div>
    </div>"""
    return [body]


# ---------------- Ad 2: journey carousel ----------------
def phone(inner):
    return (f"<div style='width:430px;height:780px;border-radius:56px;background:#0B1238;border:10px solid #2A3A86;"
            f"box-shadow:0 30px 80px rgba(0,0,0,.35);padding:30px 22px;display:flex;flex-direction:column;gap:16px;overflow:hidden'>"
            f"<div style='align-self:center;width:120px;height:10px;border-radius:5px;background:#2A3A86'></div>{inner}</div>")


def tile(color, label="", h=170):
    return (f"<div style='height:{h}px;border-radius:18px;background:{color};display:flex;align-items:flex-end;"
            f"padding:14px;font-size:22px;font-weight:700;color:#0B1238'>{label}</div>")


SCREENS = {
    "explore": lambda: phone(
        "<div style='display:grid;grid-template-columns:repeat(3,1fr);gap:8px'>" +
        "".join(tile('#22306E', h=120) for _ in range(4)) + tile(T['acc'], 'פילאטיס', 120) +
        "".join(tile('#22306E', h=120) for _ in range(7)) + "</div>"),
    "post": lambda: phone(
        f"<div style='display:flex;gap:12px;align-items:center'><div style='width:54px;height:54px;border-radius:50%;background:{T['acc']}'></div>"
        f"<div style='font-size:24px;font-weight:700;color:#fff'>סטודיו פילאטיס · דוגמה</div></div>"
        + tile('#C5CBEE', 'שיעור ניסיון לנשים אחרי לידה', 430) +
        f"<div style='font-size:22px;color:{T['sub']}'>♡ 💬 ↗</div>"),
    "follow": lambda: phone(
        f"<div style='display:flex;gap:16px;align-items:center'><div style='width:96px;height:96px;border-radius:50%;background:{T['acc']}'></div>"
        f"<div style='font-size:26px;font-weight:800;color:#fff'>סטודיו פילאטיס<br><span style='font-weight:400;color:{T['sub']};font-size:22px'>דוגמה · הרצליה</span></div></div>"
        f"<div style='background:#2A3A86;color:#fff;text-align:center;border-radius:14px;padding:14px;font-size:26px;font-weight:800'>עוקבת ✓</div>"
        "<div style='display:grid;grid-template-columns:repeat(3,1fr);gap:8px'>" +
        "".join(tile(c, h=120) for c in ('#8799DB', '#C5CBEE', '#22306E', '#22306E', '#8799DB', '#22306E')) + "</div>"),
    "offer": lambda: phone(
        "<div style='display:flex;flex-direction:column;gap:12px'>" +
        tile('#C5CBEE', 'מה מקבלים בשיעור ניסיון', 170) + tile('#8799DB', 'למי זה מתאים', 170) +
        tile(T['acc'], 'לו״ז קבוצות בוקר', 170) + "</div>"),
    "contact": lambda: phone(
        f"<div style='flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:28px'>"
        f"<div style='width:190px;height:190px;border-radius:50%;background:{T['acc']};display:flex;align-items:center;justify-content:center;font-size:96px'>✉</div>"
        f"<div style='font-size:34px;font-weight:800;color:#fff'>פנייה חדשה</div>"
        f"<div style='font-size:24px;color:{T['sub']};text-align:center'>שאלה על שיעור ניסיון</div></div>"),
}


def ad_journey(spec):
    slides = spec["slides"]; n = len(slides); out = []
    for i, s in enumerate(slides):
        dots = "".join(f"<i style='flex:1;height:6px;border-radius:3px;background:{T['acc'] if k <= i else T['line']}'></i>"
                       for k in range(n))
        if s.get("layout") == "end":
            body = f"""<div style='position:absolute;inset:0;padding:110px 90px;display:flex;flex-direction:column;justify-content:center;gap:40px'>
              {logo(300)}
              <h2 style='font-size:62px;line-height:1.2'>{s['head']}</h2>
              <p style='font-size:36px;color:{T['sub']}'>{s.get('body', '')}</p>
              <div>{cta_button(s['cta'])}</div><div>{tag(s['tag']) if s.get('tag') else ''}</div></div>"""
        else:
            body = f"""<div style='position:absolute;top:56px;left:80px;right:80px;display:flex;gap:10px'>{dots}</div>
            <div style='position:absolute;inset:0;padding:120px 80px 90px;display:flex;gap:44px;align-items:center'>
              <div style='flex:1;display:flex;flex-direction:column;gap:24px;min-width:0'>
                {f"<div style='font-size:32px;font-weight:900;color:{T['acc']}'>{s['kicker']}</div>" if s.get('kicker') else ''}
                <h2 style='font-size:{s.get('size', 64)}px;line-height:1.15'>{s['head']}</h2>
                <p style='font-size:34px;color:{T['sub']};line-height:1.45'>{s.get('body', '')}</p>
                {f"<div style='font-size:22px;color:{T['sub']}'>{s['note']}</div>" if s.get('note') else ''}
              </div>
              <div style='flex:none'>{SCREENS[s['screen']]()}</div>
            </div>
            <div style='position:absolute;bottom:48px;right:80px'>{logo(96)}</div>"""
        out.append(body)
    return out


from ads_extra import ad_storefront, ad_calendar, ad_shape_video  # noqa: E402  (2026-10-28 layouts)

KINDS = {"ad_local_map": ad_local_map, "ad_journey": ad_journey, "ad_storefront": ad_storefront, "ad_calendar": ad_calendar}
from ads_extra2 import ad_scale, ad_signpost, ad_spotlight  # noqa: E402  (2026-10-28, run 2)

KINDS.update({"ad_scale": ad_scale, "ad_signpost": ad_signpost})
from ads_extra3 import ad_checklist  # noqa: E402  (2026-10-29)

KINDS["ad_checklist"] = ad_checklist
from ads_extra4 import ad_theater  # noqa: E402  (2026-10-29, run 2)

KINDS["ad_theater"] = ad_theater
from ads_extra5 import ad_receipt  # noqa: E402  (2026-10-29, run 3)

KINDS["ad_receipt"] = ad_receipt
from ads_extra6 import ad_radio  # noqa: E402  (2026-10-30)

KINDS["ad_radio"] = ad_radio
from ads_extra7 import ad_garden  # noqa: E402  (2026-10-31)

KINDS["ad_garden"] = ad_garden
from ads_extra8 import ad_lighthouse  # noqa: E402  (2026-11-01)

KINDS["ad_lighthouse"] = ad_lighthouse
from ads_extra9 import ad_keys  # noqa: E402  (2026-11-02)

KINDS["ad_keys"] = ad_keys
from ads_extra10 import ad_bricks  # noqa: E402  (2026-11-03)

KINDS["ad_bricks"] = ad_bricks
from ads_extra11 import ad_mail  # noqa: E402  (2026-11-04)

KINDS["ad_mail"] = ad_mail
from ads_extra12 import ad_magnet  # noqa: E402  (2026-11-05)

KINDS["ad_magnet"] = ad_magnet
from ads_extra13 import ad_ripples  # noqa: E402  (2026-11-06)

KINDS["ad_ripples"] = ad_ripples
from ads_extra14 import ad_dominoes  # noqa: E402  (2026-11-07)

KINDS["ad_dominoes"] = ad_dominoes
from ads_extra15 import ad_pond  # noqa: E402  (2026-11-08)

KINDS["ad_pond"] = ad_pond
from ads_extra16 import ad_busstop  # noqa: E402  (2026-11-09)
from ads_extra17 import ad_table  # noqa: E402  (2026-11-10)

KINDS["ad_busstop"] = ad_busstop
KINDS["ad_table"] = ad_table
from ads_extra18 import ad_shelf  # noqa: E402  (2026-11-11)

KINDS["ad_shelf"] = ad_shelf
from ads_extra19 import ad_stamps  # noqa: E402  (2026-11-12)

KINDS["ad_stamps"] = ad_stamps
from ads_extra20 import ad_tailor  # noqa: E402  (2026-11-13)

KINDS["ad_tailor"] = ad_tailor
from ads_extra21 import ad_puzzle  # noqa: E402  (2026-11-14)

KINDS["ad_puzzle"] = ad_puzzle
from ads_extra22 import ad_mirror  # noqa: E402  (2026-11-15)

KINDS["ad_mirror"] = ad_mirror
from ads_extra23 import ad_tincans  # noqa: E402  (2026-11-17)

KINDS["ad_tincans"] = ad_tincans
from ads_extra24 import ad_kite  # noqa: E402  (2026-11-18)

KINDS["ad_kite"] = ad_kite
from ads_extra25 import ad_tickets  # noqa: E402  (2026-11-19)

KINDS["ad_tickets"] = ad_tickets
from ads_extra26 import ad_heartjar  # noqa: E402  (2026-11-20)

KINDS["ad_heartjar"] = ad_heartjar
from ads_extra27 import ad_boardgame  # noqa: E402  (2026-11-21)

KINDS["ad_boardgame"] = ad_boardgame
from ads_extra28 import ad_compass  # noqa: E402  (2026-11-22)

KINDS["ad_compass"] = ad_compass
from ads_extra29 import ad_windows  # noqa: E402  (2026-11-23)

KINDS["ad_windows"] = ad_windows
from ads_extra30 import ad_megaphone  # noqa: E402  (2026-11-23, replaces ad_windows for the day)

KINDS["ad_megaphone"] = ad_megaphone
from ads_extra31 import ad_boxes  # noqa: E402  (2026-11-24)

KINDS["ad_boxes"] = ad_boxes
from ads_extra32 import ad_eggs  # noqa: E402  (2026-11-24, replaces ad_boxes for the day)

KINDS["ad_eggs"] = ad_eggs
from ads_extra33 import ad_hourglass  # noqa: E402  (2026-11-25)

KINDS["ad_hourglass"] = ad_hourglass
from ads_extra34 import ad_merrygoround  # noqa: E402  (2026-11-26)

KINDS["ad_merrygoround"] = ad_merrygoround
from ads_extra35 import ad_manual  # noqa: E402  (2026-11-26, replaces ad_merrygoround for the day)

KINDS["ad_manual"] = ad_manual
from ads_extra36 import ad_corkboard  # noqa: E402  (2026-11-27)

KINDS["ad_corkboard"] = ad_corkboard
from ads_extra37 import ad_dough  # noqa: E402  (2026-11-28)

KINDS["ad_dough"] = ad_dough
from ads_extra38 import ad_chalkboard  # noqa: E402  (2026-11-29)

KINDS["ad_chalkboard"] = ad_chalkboard
from ads_extra39 import ad_clothesline  # noqa: E402  (2026-11-29, replaces ad_chalkboard for the day)

KINDS["ad_clothesline"] = ad_clothesline
from ads_extra40 import ad_dollhouse  # noqa: E402  (2026-11-30)

KINDS["ad_dollhouse"] = ad_dollhouse
from ads_extra41 import ad_constellation  # noqa: E402  (2026-12-02)

KINDS["ad_constellation"] = ad_constellation
from ads_extra42 import ad_park  # noqa: E402  (2026-12-02, replaces ad_constellation for the day)

KINDS["ad_park"] = ad_park
from ads_extra43 import ad_pinata  # noqa: E402  (2026-12-03)

KINDS["ad_pinata"] = ad_pinata
from ads_extra44 import ad_streetlamp  # noqa: E402  (2026-12-08)

KINDS["ad_streetlamp"] = ad_streetlamp
from ads_extra45 import ad_vending  # noqa: E402  (2026-12-09)

KINDS["ad_vending"] = ad_vending
from ads_extra46 import ad_boomerang  # noqa: E402  (2026-12-10)

KINDS["ad_boomerang"] = ad_boomerang
from ads_extra47 import ad_orchard  # noqa: E402  (2026-12-11)

KINDS["ad_orchard"] = ad_orchard
from ads_extra48 import ad_giftbox  # noqa: E402  (2026-12-12)

KINDS["ad_giftbox"] = ad_giftbox
from ads_extra49 import ad_feeder  # noqa: E402  (2026-12-13)

KINDS["ad_feeder"] = ad_feeder
from ads_extra50 import ad_iceberg  # noqa: E402  (2026-12-14)

KINDS["ad_iceberg"] = ad_iceberg
from ads_extra51 import ad_junction  # noqa: E402  (2026-12-15)

KINDS["ad_junction"] = ad_junction
from ads_extra52 import ad_balloons  # noqa: E402  (2026-12-16)

KINDS["ad_balloons"] = ad_balloons
from ads_extra53 import ad_barrel  # noqa: E402  (2026-12-17)

KINDS["ad_barrel"] = ad_barrel
from ads_extra54 import ad_skyline  # noqa: E402  (2026-12-18)

KINDS["ad_skyline"] = ad_skyline
from ads_extra55 import ad_snowglobe  # noqa: E402  (2026-12-19)

KINDS["ad_snowglobe"] = ad_snowglobe

from ads_extra56 import ad_bleachers  # noqa: E402  (2026-12-20)

KINDS["ad_bleachers"] = ad_bleachers
from ads_extra57 import ad_rotary  # noqa: E402  (2026-12-21)

KINDS["ad_rotary"] = ad_rotary
from ads_extra58 import ad_wardrobe  # noqa: E402  (2026-12-22)

KINDS["ad_wardrobe"] = ad_wardrobe
from ads_extra59 import ad_ferris  # noqa: E402  (2026-12-23)

KINDS["ad_ferris"] = ad_ferris
from ads_extra60 import ad_bear  # noqa: E402  (2026-12-24)

KINDS.update({"ad_bear": ad_bear})

from ads_extra61 import ad_parrot  # noqa: E402  (2026-12-25)

KINDS.update({"ad_parrot": ad_parrot})
from ads_extra62 import ad_sailboat  # noqa: E402  (2026-12-26)

KINDS.update({"ad_sailboat": ad_sailboat})
from ads_extra63 import ad_boots  # noqa: E402  (2026-12-27)
from ads_extra64 import ad_bubbles  # noqa: E402  (2026-12-28)

KINDS.update({"ad_boots": ad_boots})
KINDS.update({"ad_bubbles": ad_bubbles})
from ads_extra65 import ad_octopus  # noqa: E402  (2026-12-29)
from ads_extra66 import ad_alien  # noqa: E402  (2026-12-30)

KINDS.update({"ad_octopus": ad_octopus})
KINDS.update({"ad_alien": ad_alien})
from ads_extra67 import ad_robot  # noqa: E402  (2026-12-31)

KINDS.update({"ad_robot": ad_robot})

from ads_extra68 import ad_penguins  # noqa: E402  (2027-01-01)

KINDS.update({"ad_penguins": ad_penguins})
from ads_extra69 import ad_chameleon  # noqa: E402  (2027-01-02)

KINDS.update({"ad_chameleon": ad_chameleon})
VIDEO_KINDS = {"ad_shape_video": ad_shape_video, "ad_spotlight": ad_spotlight}


async def main(spec_path):
    spec_path = pathlib.Path(spec_path).resolve()
    spec = json.loads(spec_path.read_text(encoding="utf-8"))
    out = spec_path.parent / "out"; out.mkdir(exist_ok=True)
    if spec["type"] in VIDEO_KINDS:
        await VIDEO_KINDS[spec["type"]](spec, out)
        print("rendered", spec["id"]); return
    bodies = KINDS[spec["type"]](spec)
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page()
        for i, body in enumerate(bodies):
            name = "image.jpg" if len(bodies) == 1 else f"slide_{i + 1:02d}.jpg"
            await shoot(pg, body, out / name, W, H)
        await b.close()
    for f in out.glob("*.png"):
        f.unlink()
    print("rendered", spec["id"])


if __name__ == "__main__":
    for a in sys.argv[1:]:
        asyncio.run(main(a))
