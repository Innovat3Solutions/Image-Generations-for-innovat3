#!/usr/bin/env python3
"""AD 7 v2: cinematic ZipPilot tile. Usage: build_ad7_v2.py <bg.png> <out_prefix>"""
import sys, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter

S = "/tmp/claude-0/-home-user-Image-Generations-for-innovat3/d923a5a1-42d1-5a89-8837-2df048d9006c/scratchpad"
W, H = 1800, 2400
SAFE = 120
GREEN = (124, 227, 44)
GREEN_HI = (178, 255, 110)
GREEN_DEEP = (74, 168, 16)
INK = (10, 14, 15)
WHITE = (250, 250, 248)
GREY = (175, 181, 176)

anton = lambda s: ImageFont.truetype(f"{S}/Anton-Regular.ttf", s)
black = lambda s: ImageFont.truetype(f"{S}/ArchivoBlack-Regular.ttf", s)

bg_path, prefix = sys.argv[1], sys.argv[2]
img = Image.open(bg_path).convert("RGBA").resize((W, H), Image.LANCZOS)

def text_mask(text, font, pad=80):
    tmp = Image.new("L", (W + pad * 2, H + pad * 2), 0)
    td = ImageDraw.Draw(tmp)
    td.text((pad, pad), text, font=font, fill=255)
    return tmp, pad

def gradient_text(img, xy, text, font, top_color, bottom_color, glow_color=None, glow_blur=34, glow_alpha=180, stroke=None):
    x, y = xy
    mask, pad = text_mask(text, font)
    bbox = mask.getbbox()
    if glow_color:
        glow = mask.filter(ImageFilter.GaussianBlur(glow_blur))
        layer = Image.new("RGBA", mask.size, glow_color + (0,))
        layer.putalpha(glow.point(lambda v: v * glow_alpha // 255))
        img.alpha_composite(layer, (int(x - pad), int(y - pad)))
    grad = Image.new("RGBA", mask.size, (0, 0, 0, 0))
    gh = bbox[3] - bbox[1] if bbox else mask.size[1]
    gd = ImageDraw.Draw(grad)
    for i in range(gh):
        t = i / max(1, gh - 1)
        col = tuple(int(top_color[c] + (bottom_color[c] - top_color[c]) * t) for c in range(3))
        gd.line([(0, bbox[1] + i), (mask.size[0], bbox[1] + i)], fill=col + (255,))
    grad.putalpha(mask)
    if stroke:
        sd = ImageDraw.Draw(img)
        sd.text((x, y), text, font=font, fill=stroke + (255,), stroke_width=6, stroke_fill=stroke + (255,))
    img.alpha_composite(grad, (int(x - pad), int(y - pad)))

d = ImageDraw.Draw(img)

# --- deepen upper zone slightly for plate contrast, darken lower CTA zone ---
shade = Image.new("RGBA", (W, H), (0, 0, 0, 0))
sd = ImageDraw.Draw(shade)
for i in range(300):
    sd.line([(0, 420 + i), (W, 420 + i)], fill=(5, 8, 9, int(110 * (1 - i / 300))))
for i in range(500):
    sd.line([(0, H - i), (W, H - i)], fill=(4, 6, 7, int(150 * (1 - i / 500))))
img.alpha_composite(shade)
d = ImageDraw.Draw(img)

# --- White plate: floating card with green underglow, not a full band ---
PL_W, PL_H = 1160, 330
PL_X, PL_Y = (W - PL_W) // 2, 110
uglow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
ud = ImageDraw.Draw(uglow)
ud.rounded_rectangle([PL_X - 14, PL_Y + 30, PL_X + PL_W + 14, PL_Y + PL_H + 34], radius=42, fill=GREEN + (150,))
uglow = uglow.filter(ImageFilter.GaussianBlur(36))
img.alpha_composite(uglow)
d = ImageDraw.Draw(img)
d.rounded_rectangle([PL_X, PL_Y, PL_X + PL_W, PL_Y + PL_H], radius=36, fill=WHITE + (255,))
d.rounded_rectangle([PL_X, PL_Y, PL_X + PL_W, PL_Y + PL_H], radius=36, outline=(225, 228, 224, 255), width=3)
logo = Image.open("generations/refs/innovat3-logo-black-transparent.png").convert("RGBA")
lw = 900
lh = int(logo.height * lw / logo.width)
logo = logo.resize((lw, lh), Image.LANCZOS)
img.alpha_composite(logo, ((W - lw) // 2, PL_Y + (PL_H - lh) // 2))
d = ImageDraw.Draw(img)

# --- Kicker with side rules ---
kick = "BUSINESS GROWTH PACK"
f_k = black(54)
track = 24
widths = [d.textlength(c, font=f_k) for c in kick]
kw = sum(widths) + track * (len(kick) - 1)
ky = 560
kx = (W - kw) / 2
rule_y = ky + 34
d.line([(SAFE + 20, rule_y), (kx - 46, rule_y)], fill=GREEN + (140,), width=3)
d.line([(kx + kw + 46, rule_y), (W - SAFE - 20, rule_y)], fill=GREEN + (140,), width=3)
x = kx
for c, w in zip(kick, widths):
    d.text((x, ky), c, font=f_k, fill=GREEN + (255,))
    x += w + track

# --- HERO: stacked 20% / OFF, gradient + glow, big and overlapping the scene ---
f_num = anton(620)
num = "20%"
nw = d.textlength(num, font=f_num)
nx = (W - nw) / 2
ny = 660
gradient_text(img, (nx, ny), num, f_num, GREEN_HI, GREEN_DEEP, glow_color=GREEN, glow_blur=44, glow_alpha=170)
d = ImageDraw.Draw(img)
f_off = anton(250)
off = "OFF"
ow = d.textlength(off, font=f_off)
ox = (W - ow) / 2
oy = ny + 640
gradient_text(img, (ox, oy), off, f_off, (255, 255, 255), (196, 204, 198), glow_color=(255, 255, 255), glow_blur=26, glow_alpha=60)
d = ImageDraw.Draw(img)

# --- Proof points: glass panel with green top edge and drawn checkmarks ---
pps = ["Automation & workflows", "CRM & lead nurture", "Marketing campaigns"]
f_pp = black(58)
panel_w = 1280
panel_h = 3 * 118 + 70
pxl = (W - panel_w) / 2
pyt = 1660
glass = Image.new("RGBA", (W, H), (0, 0, 0, 0))
gd2 = ImageDraw.Draw(glass)
gd2.rounded_rectangle([pxl, pyt, pxl + panel_w, pyt + panel_h], radius=34, fill=(12, 18, 16, 150))
img.alpha_composite(glass.filter(ImageFilter.GaussianBlur(0)))
d = ImageDraw.Draw(img)
d.rounded_rectangle([pxl, pyt, pxl + panel_w, pyt + panel_h], radius=34, outline=(124, 227, 44, 90), width=2)
d.line([(pxl + 34, pyt + 2), (pxl + panel_w - 34, pyt + 2)], fill=GREEN + (220,), width=4)
yy = pyt + 42
for pp in pps:
    cxm = pxl + 86
    cy = yy + 30
    d.line([(cxm - 20, cy + 4), (cxm - 4, cy + 22)], fill=GREEN + (255,), width=10)
    d.line([(cxm - 4, cy + 22), (cxm + 30, cy - 16)], fill=GREEN + (255,), width=10)
    d.text((pxl + 150, yy), pp, font=f_pp, fill=WHITE + (255,))
    yy += 118

# --- CTA: outlined pill with glow ---
f_cta = black(60)
cta = "FREE GROWTH CONSULTATION"
cw = d.textlength(cta, font=f_cta)
pw2, ph2 = cw + 170, 158
px2, py2 = (W - pw2) / 2, 2075
pglow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
pgd = ImageDraw.Draw(pglow)
pgd.rounded_rectangle([px2, py2, px2 + pw2, py2 + ph2], radius=ph2 / 2, outline=GREEN + (200,), width=14)
img.alpha_composite(pglow.filter(ImageFilter.GaussianBlur(18)))
d = ImageDraw.Draw(img)
d.rounded_rectangle([px2, py2, px2 + pw2, py2 + ph2], radius=ph2 / 2, outline=GREEN + (255,), width=7)
d.text((px2 + 85, py2 + (ph2 - 60) / 2 - 8), cta, font=f_cta, fill=WHITE + (255,))

# --- Contact line ---
site = "www.innovat3solutions.com"
f_s = black(44)
sw = d.textlength(site, font=f_s)
d.text(((W - sw) / 2, 2278 - 48), site, font=f_s, fill=GREY + (255,))

# --- film grain ---
random.seed(7)
grain = Image.effect_noise((W, H), 14).convert("L")
gl = Image.new("RGBA", (W, H), (255, 255, 255, 0))
gl.putalpha(grain.point(lambda v: max(0, v - 118) // 3))
img.alpha_composite(gl)

out = img.convert("RGB")
out.save(f"{S}/{prefix}.png", "PNG")
print("done", f"{S}/{prefix}.png")
