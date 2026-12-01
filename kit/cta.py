def s_cta(base, t):
    a = S[5] - 0.1
    lay, d = layer()
    px, py, pw, ph = 190, 170, 700, 900
    d.rounded_rectangle((px, py, px + pw, py + ph), radius=60, fill=(236, 229, 221))
    d.rounded_rectangle((px, py, px + pw, py + 150), radius=60, fill=(7, 94, 84))
    d.rectangle((px, py + 90, px + pw, py + 150), fill=(7, 94, 84))
    d.ellipse((px + 40, py + 35, px + 120, py + 115), fill=YEL)
    ctext(d, px + 80, py + 75, "M", F(BLACK, 48), NAVY, "mm")
    d.text((px + 145, py + 40), "Machado Corretora", font=F(BOLD, 38), fill=WHITE)
    d.text((px + 145, py + 88), "online", font=F(MED, 28), fill=(200, 240, 230))
    p = ease(prog(t, a, 0.35))
    place(base, lay, s=0.85 + 0.15 * p, alpha=p, cx=W / 2, cy=600)
    if p < 1: return
    msg = "quero cotar um seguro de vida"
    if t >= a + 0.6:
        l, dl = layer(); bx2 = px + pw - 30; f = F(MED, 33)
        w = tw(dl, msg, f) + 50
        dl.rounded_rectangle((bx2 - w, py + 200, bx2, py + 285), radius=26, fill=(217, 253, 211))
        dl.text((bx2 - w + 25, py + 224), msg, font=f, fill=INK)
        popin(base, l, t, a + 0.6, bx2 - w / 2, py + 240, 0.25)
    if t >= a + 1.5:
        l, dl = layer()
        dl.rounded_rectangle((px + 40, py + 320, px + 630, py + 460), radius=26, fill=WHITE)
        dl.text((px + 70, py + 340), "Claro! Me passa sua data", font=F(MED, 36), fill=INK)
        dl.text((px + 70, py + 392), "de nascimento que eu faço a cotação", font=F(MED, 34), fill=INK)
        popin(base, l, t, a + 1.5, px + 335, py + 390, 0.25)
    l, dl = layer()
    ctext(dl, W / 2, 1170, "Faça sua cotação com a", F(BOLD, 54), WHITE, "mm")
    dl.rectangle((0, 1230, W, 1420), fill=YEL)
    ctext(dl, W / 2, 1290, "MACHADO", F(BLACK, 90), NAVY, "mm")
    ctext(dl, W / 2, 1375, "CORRETORA DE SEGUROS", F(BOLD, 46), NAVY, "mm")
    popin(base, l, t, a + 0.3, W / 2, 1320)
    if t >= a + 2.0:
        l, dl = layer()
        dl.rounded_rectangle((230, 1500, 850, 1600), radius=50, fill=WA)
        ctext(dl, W / 2, 1550, "(61) 99686-4910", F(BLACK, 58), WHITE, "mm")
        ctext(dl, W / 2, 1660, "@machadoseguross", F(SEMI, 40), GREY, "mm")
        popin(base, l, t, a + 2.0, W / 2, 1550)

