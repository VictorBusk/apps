"""Share images (Open Graph, 1200×630) for every generated page type: app pages, guides, packing lists and hubs.
Each card: Nyfjord's dark fjord background, a kicker, the page title, a short line and the app icon or an emoji tile.
Run after content changes: python3 scripts/og.py  (writes assets/og/*.jpg; scripts/build.py points each page at its card)."""
import os, re, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

sys.path.insert(0, os.path.dirname(__file__))
from content import APPS, ORDER, TEXT, GUIDES, GUIDE_META, GUIDE_TEXT
from packing_content import PACK, PACK_ORDER, PACK_UI, PACK_LANGS

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets/og")
W, H = 1200, 630
HN = "/System/Library/Fonts/HelveticaNeue.ttc"
EMOJI = "/System/Library/Fonts/Apple Color Emoji.ttc"
def font(size, index): return ImageFont.truetype(HN, size, index=index)   # 1 = Bold, 0 = Regular, 10 = Medium
GRADS = {"g-packed": ("#34c7a2", "#1f7fd6"), "g-trip": ("#ff8a5b", "#8a4dff"), "g-netto": ("#1fb57a", "#0f6f7a"),
         "g-barsel": ("#ff8a80", "#c2408f"), "g-fri": ("#6a5cff", "#3b3fd6"), "g-kitchen": ("#ffa94d", "#e8513a")}

def rgb(h): return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))

def background():
    img = Image.new("RGB", (W, H), (7, 13, 21))
    d = ImageDraw.Draw(img)
    for y in range(H):   # night sky → fjord blue
        t = y / H
        d.line([(0, y), (W, y)], fill=(int(7 + 12 * t), int(13 + 22 * t), int(21 + 34 * t)))
    glow = Image.new("RGB", (W, H), (0, 0, 0)); g = ImageDraw.Draw(glow)
    g.ellipse([760, -220, 1380, 400], fill=(40, 90, 160))
    img = Image.blend(img, Image.composite(glow, img, glow.convert("L").filter(ImageFilter.GaussianBlur(120))), 0.55)
    d = ImageDraw.Draw(img)
    # Mountains along the bottom, like the site's hero.
    d.polygon([(0, 560), (160, 470), (300, 540), (470, 440), (640, 545), (820, 470), (1000, 545), (1200, 480), (1200, 630), (0, 630)], fill=(16, 30, 48))
    d.polygon([(0, 600), (220, 530), (420, 590), (640, 520), (880, 600), (1080, 545), (1200, 585), (1200, 630), (0, 630)], fill=(12, 22, 36))
    return img

def rounded(im, r):
    m = Image.new("L", im.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, *im.size], r, fill=255)
    im.putalpha(m); return im

def tile(grad, emoji, size=250):
    a, b = (rgb(c) for c in GRADS.get(grad, ("#3b82f6", "#1e40af")))
    t = Image.new("RGB", (size, size))
    d = ImageDraw.Draw(t)
    for i in range(size * 2):
        f = i / (size * 2); col = tuple(int(a[j] + (b[j] - a[j]) * f) for j in range(3))
        d.line([(i, 0), (0, i)], fill=col, width=2)
    t = rounded(t, int(size * 0.23))
    em = Image.new("RGBA", (160, 160), (0, 0, 0, 0))
    ImageDraw.Draw(em).text((0, 0), emoji, font=ImageFont.truetype(EMOJI, 160), embedded_color=True)
    em = em.resize((int(size * 0.56),) * 2, Image.LANCZOS)
    t.alpha_composite(em, ((size - em.width) // 2, (size - em.height) // 2))
    return t

def wrap(d, text, f, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        test = (cur + " " + w).strip()
        if d.textlength(test, font=f) <= width: cur = test
        else: lines.append(cur); cur = w
    return lines + [cur]

def card(name, kicker, title, line, art):
    img = background().convert("RGBA")
    d = ImageDraw.Draw(img)
    x, maxw = 80, 700
    d.text((x, 92), kicker.upper(), font=font(26, 1), fill=(120, 175, 255))
    size = 76
    while True:
        f = font(size, 1); lines = wrap(d, title, f, maxw)
        if len(lines) <= 3 or size <= 52: break
        size -= 4
    y = 140
    for ln in lines:
        d.text((x, y), ln, font=f, fill=(240, 245, 252)); y += int(size * 1.12)
    fl = font(30, 0)
    for ln in wrap(d, line, fl, maxw)[:2]:
        d.text((x, y + 14), ln, font=fl, fill=(160, 176, 196)); y += 40
    mark = Image.open(os.path.join(ROOT, "assets/icon-192.png")).convert("RGBA").resize((52, 52), Image.LANCZOS)
    img.alpha_composite(rounded(mark, 12), (x, 506))
    d.text((x + 66, 512), "nyfjord", font=font(34, 1), fill=(235, 241, 250))
    d.text((x + 66 + d.textlength("nyfjord ", font=font(34, 1)), 517), "· nyfjord.com", font=font(27, 0), fill=(140, 158, 180))
    shadow = Image.new("RGBA", (art.width + 80, art.height + 80), (0, 0, 0, 0))
    ImageDraw.Draw(shadow).rounded_rectangle([40, 50, art.width + 40, art.height + 50], 60, fill=(0, 0, 0, 150))
    shadow = shadow.filter(ImageFilter.GaussianBlur(24))
    ax, ay = W - art.width - 110, (H - art.height) // 2 - 30
    img.alpha_composite(shadow, (ax - 40, ay - 40)); img.alpha_composite(art, (ax, ay))
    img.convert("RGB").save(os.path.join(OUT, name + ".jpg"), quality=86, optimize=True, progressive=True)

def app_icon(k, size=250):
    p = os.path.join(ROOT, f"assets/icons/{k}.png")
    if not os.path.exists(p): return tile(APPS[k]["grad"], "📱", size)
    return rounded(Image.open(p).convert("RGBA").resize((size, size), Image.LANCZOS), int(size * 0.23))

def main():
    os.makedirs(OUT, exist_ok=True); n = 0
    for k in PACK_ORDER:
        for l in PACK_LANGS:
            x = PACK[k][l]
            card(f"pack-{k}-{l}", PACK_UI[l]["lists"], x["title"], x["desc"].split(":")[0] + ".", tile(PACK[k]["grad"], PACK[k]["icon"])); n += 1
    for l in PACK_LANGS:
        u = PACK_UI[l]
        line = {"en": "Ski · beach · city · festival · camping · hiking · work", "da": "Ski · bad · storby · festival · camping · vandring · arbejde"}.get(l) \
            or u["hub_desc"].split(" – ")[0] + "."
        card(f"pack-hub-{l}", PACK_UI[l]["lists"], u["hub_title"], line, tile("g-packed", "🧳")); n += 1
    for k in ORDER:
        for l in ("en", "da"):
            x = TEXT[k][l]; tag, lead = x["tag"], x["lead"]
            card(f"app-{k}-{l}", f"{tag} · iPhone", APPS[k]["name"], re.split(r"[:.–]", lead)[0].strip() + ".", app_icon(k)); n += 1
    EMO = {"holiday": "🏖️"}
    for g in GUIDES:
        m = GUIDE_META[g]
        for l in ("en", "da"):
            x = GUIDE_TEXT[g][l]
            art = app_icon(m["app"]) if m["app"] else tile(m["grad"], EMO.get(m["icon"], "📘"))
            card(f"guide-{g}-{l}", "Guide" if l == "en" else "Guide", x["title"], m["card"][l][1], art); n += 1
    print(f"{n} share images in assets/og/")

if __name__ == "__main__":
    main()
