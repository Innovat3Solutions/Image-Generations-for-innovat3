#!/usr/bin/env python3
"""AD 7 - Innovat3 Solutions 3x4in direct-mail tile. Flat PNG (1800x2400) + vector-text PDF source."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter

S = "/tmp/claude-0/-home-user-Image-Generations-for-innovat3/d923a5a1-42d1-5a89-8837-2df048d9006c/scratchpad"
W, H = 1800, 2400          # 3x4 in at 600 dpi
SAFE = 120                 # 0.2 in
GREEN = (124, 227, 44)     # #7CE32C
INK = (10, 14, 15)         # #0A0E0F
WHITE = (247, 248, 246)
GREY = (168, 174, 170)

anton = lambda s: ImageFont.truetype(f"{S}/Anton-Regular.ttf", s)
black = lambda s: ImageFont.truetype(f"{S}/ArchivoBlack-Regular.ttf", s)

img = Image.open(f"{S}/ad7_bg.png").convert("RGB").resize((W, H), Image.LANCZOS)
d = ImageDraw.Draw(img)

def tracked(d, cx, y, text, font, fill, tracking):
    widths = [d.textlength(c, font=font) for c in text]
    total = sum(widths) + tracking * (len(text) - 1)
    x = cx - total / 2
    for c, w in zip(text, widths):
        d.text((x, y), c, font=font, fill=fill)
        x += w + tracking
    return total

# --- White plate with real logo, full-bleed top band ---
PLATE_H = 400
d.rectangle([0, 0, W, PLATE_H], fill=WHITE)
d.rectangle([0, PLATE_H, W, PLATE_H + 10], fill=GREEN)   # green keyline under plate
logo = Image.open("generations/refs/innovat3-logo-black-transparent.png").convert("RGBA")
lw = 880
lh = int(logo.height * lw / logo.width)
logo = logo.resize((lw, lh), Image.LANCZOS)
img.paste(logo, ((W - lw) // 2, (PLATE_H - lh) // 2), logo)
d = ImageDraw.Draw(img)

# --- Kicker ---
tracked(d, W / 2, 560, "BUSINESS GROWTH PACK", black(56), GREEN, 26)

# --- Hero offer: 20% OFF ---
f_hero = anton(430)
t1, t2 = "20%", " OFF"
w1 = d.textlength(t1, font=f_hero); w2 = d.textlength(t2, font=f_hero)
hx = (W - (w1 + w2)) / 2
hy = 700
# soft glow behind hero
glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
gd = ImageDraw.Draw(glow)
gd.text((hx, hy), t1, font=f_hero, fill=GREEN + (160,))
glow = glow.filter(ImageFilter.GaussianBlur(28))
img.paste(Image.alpha_composite(img.convert("RGBA"), glow).convert("RGB"), (0, 0))
d = ImageDraw.Draw(img)
d.text((hx, hy), t1, font=f_hero, fill=GREEN)
d.text((hx + w1, hy), t2, font=f_hero, fill=WHITE)

# --- Proof points ---
f_pp = black(62)
pps = ["Automation & workflows", "CRM & lead nurture", "Marketing campaigns"]
y = 1420
for pp in pps:
    w = d.textlength(pp, font=f_pp)
    bx = (W - w) / 2 - 56
    d.rectangle([bx, y + 26, bx + 26, y + 52], fill=GREEN)
    d.text(((W - w) / 2 + 8, y), pp, font=f_pp, fill=WHITE)
    y += 128

# --- CTA outlined pill ---
f_cta = black(64)
cta = "FREE GROWTH CONSULTATION"
cw = d.textlength(cta, font=f_cta)
pw, ph = cw + 180, 170
px, py = (W - pw) / 2, 1900
d.rounded_rectangle([px, py, px + pw, py + ph], radius=ph / 2, outline=GREEN, width=8)
d.text((px + 90, py + (ph - 64) / 2 - 10), cta, font=f_cta, fill=WHITE)

# --- Contact line ---
site = "www.innovat3solutions.com"
f_site = black(46)
sw = d.textlength(site, font=f_site)
d.text(((W - sw) / 2, 2190), site, font=f_site, fill=GREY)

img.save(f"{S}/ad7_innovat3_tile.png", "PNG")
print("PNG done", img.size)

# ---------- Vector-text PDF source (3x4 in, text as vectors, bg + logo embedded) ----------
from reportlab.pdfgen import canvas
from reportlab.lib.units import inch
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

pdfmetrics.registerFont(TTFont("Anton", f"{S}/Anton-Regular.ttf"))
pdfmetrics.registerFont(TTFont("ArchivoBlack", f"{S}/ArchivoBlack-Regular.ttf"))
PW, PH = 3 * inch, 4 * inch
k = PW / W  # px -> pt scale
c = canvas.Canvas(f"{S}/ad7_innovat3_tile_source.pdf", pagesize=(PW, PH))
c.drawImage(f"{S}/ad7_bg.png", 0, 0, PW, PH)
# plate + keyline
c.setFillColorRGB(*[v / 255 for v in WHITE]); c.rect(0, PH - PLATE_H * k, PW, PLATE_H * k, stroke=0, fill=1)
c.setFillColorRGB(*[v / 255 for v in GREEN]); c.rect(0, PH - (PLATE_H + 10) * k, PW, 10 * k, stroke=0, fill=1)
c.drawImage("generations/refs/innovat3-logo-black-transparent.png", (W - lw) / 2 * k, PH - ((PLATE_H - lh) / 2 + lh) * k, lw * k, lh * k, mask="auto")
def ptext(c, x_px, y_px, text, fontname, size_px, rgb, charspace=0.0):
    c.setFillColorRGB(*[v / 255 for v in rgb])
    t = c.beginText(x_px * k, PH - (y_px + size_px) * k)
    t.setFont(fontname, size_px * k)
    t.setCharSpace(charspace * k)
    t.textOut(text)
    c.drawText(t)
kick = "BUSINESS GROWTH PACK"
kw = pdfmetrics.stringWidth(kick, "ArchivoBlack", 56 * k) + 26 * k * (len(kick) - 1)
ptext(c, (W - kw / k) / 2, 560, kick, "ArchivoBlack", 56, GREEN, 26)
ptext(c, hx, hy + 70, t1, "Anton", 430, GREEN)
ptext(c, hx + w1, hy + 70, t2, "Anton", 430, WHITE)
yy = 1420
for pp in pps:
    w = pdfmetrics.stringWidth(pp, "ArchivoBlack", 62 * k) / k
    bx = (W - w) / 2 - 56
    c.setFillColorRGB(*[v / 255 for v in GREEN]); c.rect(bx * k, PH - (yy + 52) * k, 26 * k, 26 * k, stroke=0, fill=1)
    ptext(c, (W - w) / 2 + 8, yy, pp, "ArchivoBlack", 62, WHITE)
    yy += 128
c.setStrokeColorRGB(*[v / 255 for v in GREEN]); c.setLineWidth(8 * k)
c.roundRect(px * k, PH - (py + ph) * k, pw * k, ph * k, (ph / 2) * k, stroke=1, fill=0)
ptext(c, px + 90, py + (ph - 64) / 2 - 10, cta, "ArchivoBlack", 64, WHITE)
ptext(c, (W - sw) / 2, 2190, site, "ArchivoBlack", 46, GREY)
c.showPage(); c.save()
print("PDF done")
