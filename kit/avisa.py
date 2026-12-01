exec(open("base.py").read())
W, H = 1080, 1350
TOT = 7
def headbox(d, lines, y=150, f=None, bgc=WHITE, fg=INK):
    f = f or F(BLACK, 74)
    lh = int(f.size * 1.12)
    wmax = max(d.textlength(l, font=f) for l in lines)
    h = lh * len(lines) + 60
    d.rounded_rectangle((540 - wmax / 2 - 50, y, 540 + wmax / 2 + 50, y + h), radius=28, fill=bgc)
    yy = y + 30
    for l in lines:
        d.text((540, yy), l, font=f, fill=fg, anchor="mt"); yy += lh
    return y + h
def warn(d, cx, cy, r):
    d.polygon([(cx, cy - r), (cx + r * 1.05, cy + r * 0.8), (cx - r * 1.05, cy + r * 0.8)], fill=RED)
    d.text((cx, cy + r * 0.18), "!", font=F(BLACK, int(r * 1.1)), fill=WHITE, anchor="mm")

# capa
im, d = bg(W, H)
warn(d, 540, 250, 95)
y = headbox(d, ["AVISA SEU CORRETOR", "SE ISSO ACONTECER"], y=400, f=F(BLACK, 80))
d.rounded_rectangle((170, y + 50, 910, y + 160), radius=55, fill=YEL)
d.text((540, y + 105), "ou o seguro pode não pagar", font=F(BLACK, 50), fill=NAVY, anchor="mm")
d.text((540, y + 260), "5 mudanças que você precisa informar", font=F(SEMI, 42), fill=WHITE, anchor="mt")
d.text((540, y + 330), "arrasta pro lado  →", font=F(BOLD, 40), fill=YEL, anchor="mt")
footer(d, W, H, 1, TOT); im.save("carrossel-avisa-corretor-1.jpg", quality=92)

items = [
 ("MUDOU DE ENDEREÇO", "O CEP onde o carro dorme muda o risco e o preço do seguro.", "Endereço desatualizado pode virar dor de cabeça na hora do sinistro.", "pin"),
 ("TROCOU DE CARRO", "O seguro cobre o veículo que está na apólice.", "Vendeu ou trocou? Avise para transferir a cobertura e não ficar descoberto.", "car"),
 ("COMEÇOU A USAR PRA TRABALHO OU APLICATIVO", "Uso comercial ou de aplicativo sem declarar é um dos motivos mais comuns de negativa.", "Declarado, você fica protegido do jeito certo.", "phone"),
 ("TEM MOTORISTA NOVO", "Filho tirou a carta? Condutor de 18 a 25 anos que usa o carro precisa estar informado.", "Omitir pode fazer o seguro recusar a indenização.", "person"),
 ("MEXEU NO CARRO", "Kit gás, rodas especiais, som, blindagem...", "Acessório ou modificação que não foi informada pode não ser indenizada.", "tool"),
]
def ic(d, kind, cx, cy, r):
    if kind == "pin": icon_pin(d, cx, cy - r * 0.3, r * 0.7)
    elif kind == "person": icon_person(d, cx, cy - r * 0.2, r)
    elif kind == "car":
        d.rounded_rectangle((cx - r * 1.2, cy - r * 0.2, cx + r * 1.2, cy + r * 0.45), radius=24, fill=YEL)
        d.polygon([(cx - r * 0.7, cy - r * 0.2), (cx - r * 0.45, cy - r * 0.75), (cx + r * 0.5, cy - r * 0.75), (cx + r * 0.8, cy - r * 0.2)], fill=YEL)
        for x in (cx - r * 0.7, cx + r * 0.7): d.ellipse((x - r * 0.28, cy + r * 0.25, x + r * 0.28, cy + r * 0.8), fill=NAVY, outline=YEL, width=10)
    elif kind == "phone":
        d.rounded_rectangle((cx - r * 0.6, cy - r, cx + r * 0.6, cy + r), radius=30, fill=YEL)
        d.rounded_rectangle((cx - r * 0.48, cy - r * 0.82, cx + r * 0.48, cy + r * 0.72), radius=16, fill=NAVY)
        icon_pin(d, cx, cy - r * 0.25, r * 0.25)
    elif kind == "tool":
        d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=YEL, width=22)
        for k in range(8):
            a = k * math.pi / 4
            d.line([(cx + math.cos(a) * r * 0.95, cy + math.sin(a) * r * 0.95), (cx + math.cos(a) * r * 1.25, cy + math.sin(a) * r * 1.25)], fill=YEL, width=30)
        d.ellipse((cx - r * 0.35, cy - r * 0.35, cx + r * 0.35, cy + r * 0.35), fill=YEL)

for i, (tit, l1, l2, kind) in enumerate(items):
    im, d = bg(W, H)
    d.ellipse((80, 110, 210, 240), fill=YEL)
    d.text((145, 175), str(i + 1), font=F(BLACK, 84), fill=NAVY, anchor="mm")
    ic(d, kind, 820, 250, 130)
    f = F(BLACK, 80)
    lines = wrap(d, tit, f, 900)
    y = 470 if len(lines) == 1 else 400
    for ln in lines:
        d.text((90, y), ln, font=f, fill=WHITE); y += 94
    y += 30
    d.rounded_rectangle((90, y, 990, y + 8), radius=4, fill=YEL); y += 50
    y = para(d, 90, y, l1, F(SEMI, 56), (226, 232, 240), 900, 74) + 40
    d.rounded_rectangle((90, y, 990, y + 60 + 72 * len(wrap(d, l2, F(BOLD, 52), 840))), radius=30, fill=(17, 40, 92))
    para(d, 120, y + 30, l2, F(BOLD, 52), YEL, 840, 72)
    footer(d, W, H, i + 2, TOT); im.save(f"carrossel-avisa-corretor-{i+2}.jpg", quality=92)

# final
im, d = bg(W, H)
y = headbox(d, ["AVISAR É RÁPIDO", "E EVITA SURPRESA"], y=170, f=F(BLACK, 76))
y = para(d, 110, y + 60, "Mudou alguma coisa? Manda uma mensagem e a gente atualiza a sua apólice. Simples assim.", F(SEMI, 46), WHITE, 860, 62)
d.rounded_rectangle((110, y + 30, 970, y + 130), radius=50, outline=YEL, width=5)
d.text((540, y + 80), "SALVA E MANDA PRA QUEM PRECISA", font=F(BLACK, 44), fill=YEL, anchor="mm")
y += 110
d.rectangle((0, y + 60, W, y + 260), fill=YEL)
d.text((540, y + 120), "MACHADO", font=F(BLACK, 92), fill=NAVY, anchor="mm")
d.text((540, y + 205), "CORRETORA DE SEGUROS", font=F(BOLD, 46), fill=NAVY, anchor="mm")
d.rounded_rectangle((230, y + 320, 850, y + 430), radius=55, fill=WA)
d.text((540, y + 375), "(61) 99686-4910", font=F(BLACK, 58), fill=WHITE, anchor="mm")
footer(d, W, H, 7, TOT); im.save("carrossel-avisa-corretor-7.jpg", quality=92)
print("ok")
