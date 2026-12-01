import math, subprocess, sys, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H, FPS, DUR = 1080, 1920, 30, 31.0
NAVY = (10, 26, 64); NAVY2 = (17, 40, 92); YEL = (255, 199, 44); WHITE = (255, 255, 255)
RED = (236, 64, 64); GREEN = (34, 197, 94); WA = (37, 211, 102); GREY = (148, 163, 184); INK = (15, 23, 42)
D = "/usr/share/fonts/opentype/inter/"
BLACK, XB, BOLD, SEMI, MED = D + "InterDisplay-Black.otf", D + "InterDisplay-ExtraBold.otf", D + "InterDisplay-Bold.otf", D + "InterDisplay-SemiBold.otf", D + "InterDisplay-Medium.otf"
_fc = {}
def F(p, s):
    k = (p, int(s))
    if k not in _fc: _fc[k] = ImageFont.truetype(p, int(s))
    return _fc[k]

def cl(x): return max(0.0, min(1.0, x))
def ease(x): x = cl(x); return 1 - (1 - x) ** 3
def inout(x): x = cl(x); return 3 * x * x - 2 * x * x * x
def back(x):
    x = cl(x); c1 = 1.9; c3 = c1 + 1
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2
def prog(t, a, d=0.3): return cl((t - a) / d)

def tw(d, s, f): return d.textlength(s, font=f)
def ctext(d, cx, y, s, f, fill, anchor="mt"):
    d.text((cx, y), s, font=f, fill=fill, anchor=anchor)

def layer():
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); return im, ImageDraw.Draw(im)

def place(base, lay, s=1.0, dx=0, dy=0, alpha=1.0, cx=W / 2, cy=H / 2):
    if alpha <= 0 or s <= 0.01: return
    if abs(s - 1) > 0.002:
        sm = lay.resize((max(1, int(W * s)), max(1, int(H * s))), Image.BILINEAR)
        out = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        out.paste(sm, (int(cx - cx * s + dx), int(cy - cy * s + dy)), sm)
        lay = out
    elif dx or dy:
        out = Image.new("RGBA", (W, H), (0, 0, 0, 0)); out.paste(lay, (int(dx), int(dy)), lay); lay = out
    if alpha < 0.999:
        a = lay.getchannel("A").point(lambda v: int(v * alpha)); lay = lay.copy(); lay.putalpha(a)
    base.alpha_composite(lay)

def popin(base, lay, t, t0, cx=W / 2, cy=H / 2, dur=0.32):
    p = prog(t, t0, dur)
    if p <= 0: return
    place(base, lay, s=0.55 + 0.45 * back(p), alpha=min(1, p * 3), cx=cx, cy=cy)

# ---------------- background
def background(t):
    im = Image.new("RGBA", (W, H), NAVY + (255,))
    d = ImageDraw.Draw(im)
    # slow drifting soft circles
    for i, (x0, y0, r, c) in enumerate([(200, 400, 420, NAVY2), (900, 1500, 520, NAVY2), (950, 300, 260, (22, 52, 120))]):
        x = x0 + 40 * math.sin(t * 0.6 + i); y = y0 + 40 * math.cos(t * 0.5 + i * 2)
        d.ellipse((x - r, y - r, x + r, y + r), fill=c)
    # dot grid
    for gy in range(120, H, 90):
        for gx in range(60, W, 90):
            d.ellipse((gx - 3, gy - 3, gx + 3, gy + 3), fill=(30, 58, 120))
    return im

# ---------------- timeline of narration (from silence detection)
import json as _j
segs = [tuple(x) for x in _j.load(open("segs.json"))]
KEY = {"faltar", "amanhã", "contas", "aluguel", "luz", "escola", "família", "pé", "morte", "invalidez", "doenças", "graves", "vida", "idade", "orçamento", "machado", "cotação"}
words = []
for a, b, s in segs:
    ws = s.split(); tot = sum(len(w) + 1 for w in ws); acc = 0
    for w in ws:
        st = a + (b - a) * acc / tot; acc += len(w) + 1
        words.append([st, w, a, b])
chunks = []
for a, b, s in segs:
    ws = [w for w in words if w[2] == a]
    groups, cur, ln = [], [], 0
    for w in ws:
        cur.append(w); ln += len(w[1])
        if ln >= 11 or w[1][-1] in ",.!?":
            groups.append(cur); cur, ln = [], 0
    if cur: groups.append(cur)
    for i, g in enumerate(groups):
        end = groups[i + 1][0][0] if i + 1 < len(groups) else b + 0.3
        chunks.append((g[0][0], end, g))

def captions(base, t):
    for (a, b, g) in chunks:
        if a <= t < b:
            lay, d = layer()
            f = F(BLACK, 92)
            txt = [w[1].upper() for w in g]
            # wrap into max 2 lines of <= 900px
            lines, cur = [], []
            for i, s in enumerate(txt):
                if cur and tw(d, " ".join([txt[j] for j in cur] + [s]), f) > 920:
                    lines.append(cur); cur = []
                cur.append(i)
            lines.append(cur)
            y = 1440 if len(lines) == 1 else 1390
            for ln in lines:
                full = " ".join(txt[i] for i in ln); x = (W - tw(d, full, f)) / 2
                for i in ln:
                    s = txt[i]; ws = g[i][0]
                    key = s.lower().strip(",.!?") in KEY
                    p = prog(t, ws, 0.12)
                    col = YEL if key else WHITE
                    a = int(90 + 165 * ease(p))
                    d.text((x, y + (1 - ease(p)) * 14), s, font=f, fill=col + (a,), stroke_width=6, stroke_fill=(5, 12, 30, a))
                    x += tw(d, s + " ", f)
                y += 112
            base.alpha_composite(lay)
            return

# ---------------- scene helpers
def phone(d, x, y, w, h):
    d.rounded_rectangle((x, y, x + w, y + h), radius=70, fill=(8, 12, 24))
    d.rounded_rectangle((x + 16, y + 16, x + w - 16, y + h - 16), radius=56, fill=(241, 245, 249))
    d.rounded_rectangle((x + w / 2 - 70, y + 34, x + w / 2 + 70, y + 66), radius=16, fill=(8, 12, 24))

def check(d, cx, cy, r, col=GREEN):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=col)
    d.line([(cx - r * 0.45, cy + r * 0.02), (cx - r * 0.1, cy + r * 0.38), (cx + r * 0.5, cy - r * 0.35)], fill=WHITE, width=max(4, int(r * 0.22)), joint="curve")

def money(v): return "R$ " + f"{v:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")

