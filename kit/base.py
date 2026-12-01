import math
from PIL import Image, ImageDraw, ImageFont

NAVY = (10, 26, 64); NAVY2 = (17, 40, 92); YEL = (255, 199, 44); WHITE = (255, 255, 255)
RED = (236, 64, 64); GREEN = (34, 197, 94); GREY = (148, 163, 184); INK = (15, 23, 42); WA = (37, 211, 102)
D = "/usr/share/fonts/opentype/inter/"
BLACK, BOLD, SEMI, MED = D + "InterDisplay-Black.otf", D + "InterDisplay-Bold.otf", D + "InterDisplay-SemiBold.otf", D + "InterDisplay-Medium.otf"
def F(p, s): return ImageFont.truetype(p, s)

def bg(w, h):
    im = Image.new("RGB", (w, h), NAVY); d = ImageDraw.Draw(im)
    for (x, y, r, c) in [(w * 0.15, h * 0.2, w * 0.42, NAVY2), (w * 0.9, h * 0.85, w * 0.5, NAVY2)]:
        d.ellipse((x - r, y - r, x + r, y + r), fill=c)
    for gy in range(80, h, 90):
        for gx in range(50, w, 90):
            d.ellipse((gx - 3, gy - 3, gx + 3, gy + 3), fill=(30, 58, 120))
    return im, d

def wrap(d, text, f, maxw):
    out, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) > maxw and cur: out.append(cur); cur = w
        else: cur = t
    out.append(cur); return out

def para(d, x, y, text, f, fill, maxw, lh):
    for ln in wrap(d, text, f, maxw):
        d.text((x, y), ln, font=f, fill=fill); y += lh
    return y

LOGO = Image.open("logo_full.png")
def logo_at(im, cx, cy, w):
    l = LOGO.resize((w, int(LOGO.height * w / LOGO.width)), Image.LANCZOS)
    im.paste(l, (int(cx - l.width / 2), int(cy - l.height / 2)), l)

def footer(d, w, h, page, total):
    logo_at(d._image, w / 2, h - 88, 215)
    d.text((60, h - 90), "@machadoseguross", font=F(SEMI, 32), fill=(203, 213, 225))
    s = f"{page}/{total}"
    d.text((w - 60, h - 90), s, font=F(SEMI, 32), fill=(203, 213, 225), anchor="ra")

def icon_pin(d, cx, cy, r):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=YEL)
    d.polygon([(cx - r * 0.75, cy + r * 0.5), (cx + r * 0.75, cy + r * 0.5), (cx, cy + r * 1.7)], fill=YEL)
    d.ellipse((cx - r * 0.4, cy - r * 0.4, cx + r * 0.4, cy + r * 0.4), fill=NAVY)

def icon_person(d, cx, cy, r):
    d.ellipse((cx - r * 0.55, cy - r * 1.1, cx + r * 0.55, cy), fill=YEL)
    d.pieslice((cx - r, cy + r * 0.1, cx + r, cy + r * 2.1), 180, 360, fill=YEL)

def icon_shield(d, cx, cy, r):
    d.polygon([(cx - r, cy - r), (cx + r, cy - r), (cx + r, cy + r * 0.2), (cx, cy + r * 1.2), (cx - r, cy + r * 0.2)], fill=YEL)
    d.line([(cx - r * 0.45, cy), (cx - r * 0.1, cy + r * 0.38), (cx + r * 0.5, cy - r * 0.35)], fill=NAVY, width=int(r * 0.22))

def icon_sliders(d, cx, cy, r):
    for i, p in enumerate([0.3, 0.7, 0.45]):
        y = cy - r * 0.7 + i * r * 0.7
        d.line([(cx - r, y), (cx + r, y)], fill=YEL, width=int(r * 0.14))
        x = cx - r + 2 * r * p
        d.ellipse((x - r * 0.22, y - r * 0.22, x + r * 0.22, y + r * 0.22), fill=WHITE, outline=YEL, width=6)


def story(lines_top, big, sub, cta, fname, accent=YEL):
    im, d = bg(1080, 1920)
    y = 330
    for ln in lines_top:
        d.text((540, y), ln, font=F(BOLD, 60), fill=(203, 213, 225), anchor="mt"); y += 76
    y += 40
    for ln in big:
        d.text((540, y), ln, font=F(BLACK, 118), fill=WHITE, anchor="mt"); y += 132
    y += 40
    d.rounded_rectangle((120, y, 960, y + 150), radius=75, fill=accent)
    d.text((540, y + 75), sub, font=F(BLACK, 58), fill=NAVY, anchor="mm")
    y += 260
    for ln in wrap(d, cta, F(SEMI, 46), 860):
        d.text((540, y), ln, font=F(SEMI, 46), fill=WHITE, anchor="mt"); y += 64
    logo_at(im, 540, 1640, 340)
    d.text((540, 1790), "@machadoseguross", font=F(SEMI, 34), fill=(203, 213, 225), anchor="mt")
    im.save(fname, quality=92)
