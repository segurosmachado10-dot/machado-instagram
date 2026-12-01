exec(open("base_parts.py").read())
WATER = (37, 99, 235)
S = [x[0] for x in segs]
END = [x[1] for x in segs]
DUR = round(END[-1] + 2.2, 2)

def car(d, cx, cy, w, col=(226, 232, 240)):
    h = w * 0.32
    d.rounded_rectangle((cx - w / 2, cy - h * 0.55, cx + w / 2, cy + h * 0.25), radius=30, fill=col)
    d.polygon([(cx - w * 0.28, cy - h * 0.55), (cx - w * 0.16, cy - h * 1.15), (cx + w * 0.2, cy - h * 1.15), (cx + w * 0.33, cy - h * 0.55)], fill=col)
    d.polygon([(cx - w * 0.22, cy - h * 0.6), (cx - w * 0.13, cy - h * 1.05), (cx + w * 0.17, cy - h * 1.05), (cx + w * 0.27, cy - h * 0.6)], fill=(148, 190, 230))
    for x in (cx - w * 0.3, cx + w * 0.3):
        d.ellipse((x - h * 0.33, cy + h * 0.02, x + h * 0.33, cy + h * 0.68), fill=(30, 41, 59))

def rain(d, t, n=70, alpha=140):
    for i in range(n):
        x = (i * 157) % W; y = ((i * 263) + t * 1800) % (H + 200) - 100
        d.line([(x, y), (x - 12, y + 60)], fill=(147, 197, 253, alpha), width=4)

def flood(base, t, x0, lvl, amp=16):
    wl, wd = layer()
    pts = [(x0, H)] + [(x, lvl + amp * math.sin(x / 70 + t * 6)) for x in range(int(x0), W + 20, 20)] + [(W, H)]
    wd.polygon(pts, fill=WATER + (200,))
    base.alpha_composite(wl)

def road(d):
    d.rectangle((0, 1180, W, H), fill=(30, 41, 59))
    for x in range(0, W, 160):
        d.rectangle((x, 1320, x + 90, 1336), fill=(100, 116, 139))

def pill(d, cx, cy, txt, f, bg, fg, padx=50, h=110):
    w = tw(d, txt, f) + padx * 2
    d.rounded_rectangle((cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), radius=h / 2, fill=bg)
    d.text((cx, cy), txt, font=f, fill=fg, anchor="mm")

