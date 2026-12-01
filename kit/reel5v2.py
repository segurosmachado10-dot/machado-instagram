exec(open("head.py").read())
LOGO_PATH = "logo_full.png"
DUR = 26.6
KEY.clear(); KEY.update({"cinco","não","pagar","manda","vídeo","surpresa,","machado","beber","bebida","negar","habilitação","aplicativo","declarado","18","25","informado","alagada","propósito","sinistro?","jeito","certo,"})
SC = [0.0, 3.3, 5.45, 8.5, 11.75, 15.95, 19.15, 21.65]
def car(d, cx, cy, w, col=(226,232,240)):
    h = w*0.32
    d.rounded_rectangle((cx-w/2, cy-h*0.55, cx+w/2, cy+h*0.25), radius=30, fill=col)
    d.polygon([(cx-w*0.28, cy-h*0.55),(cx-w*0.16, cy-h*1.15),(cx+w*0.2, cy-h*1.15),(cx+w*0.33, cy-h*0.55)], fill=col)
    d.polygon([(cx-w*0.22, cy-h*0.6),(cx-w*0.13, cy-h*1.05),(cx+w*0.17, cy-h*1.05),(cx+w*0.27, cy-h*0.6)], fill=(148,190,230))
    for x in (cx-w*0.3, cx+w*0.3): d.ellipse((x-h*0.33, cy+h*0.02, x+h*0.33, cy+h*0.68), fill=(30,41,59))
def headbox(base, t):
    l, d = layer(); f = F(BLACK, 66)
    lines = ["5 CASOS QUE O SEGURO", "PODE NÃO PAGAR"]
    w = max(tw(d, s, f) for s in lines) + 90
    d.rounded_rectangle((W/2-w/2, 200, W/2+w/2, 200+2*76+56), radius=26, fill=WHITE)
    d.text((W/2, 228), lines[0], font=f, fill=INK, anchor="mt"); d.text((W/2, 304), lines[1], font=f, fill=RED, anchor="mt")
    base.alpha_composite(l)
def numbadge(d, n, cx=W/2, cy=560):
    d.ellipse((cx-90, cy-90, cx+90, cy+90), fill=YEL)
    d.text((cx, cy), str(n), font=F(BLACK, 130), fill=NAVY, anchor="mm")
def xmark(d, cx, cy, r):
    d.ellipse((cx-r, cy-r, cx+r, cy+r), fill=RED)
    w = int(r*0.24); d.line([(cx-r*0.45, cy-r*0.45),(cx+r*0.45, cy+r*0.45)], fill=WHITE, width=w); d.line([(cx+r*0.45, cy-r*0.45),(cx-r*0.45, cy+r*0.45)], fill=WHITE, width=w)
def label(base, t, t0, txt, y=1180, bg=WHITE, fg=INK):
    l, d = layer(); pill(d, W/2, y, txt, F(BLACK, 58), bg, fg, h=120); popin(base, l, t, t0, W/2, y)

def s_hook(base, t):
    l, d = layer(); car(d, W/2, 860, 640); xmark(d, 790, 700, 95)
    place(base, l, s=1.0+0.04*t, cy=860)
    if t > 0.35:
        ls, ds = layer(); pill(ds, W/2, 1170, "NÃO PAGA", F(BLACK, 110), RED, WHITE, padx=70, h=180)
        p = prog(t, 0.35, 0.25); place(base, ls, s=1.6-0.6*ease(p), alpha=min(1, p*3), cx=W/2, cy=1170)

def bottle(d, cx, cy, s=1.0, col=(34,139,84)):
    d.rounded_rectangle((cx-45*s, cy-60*s, cx+45*s, cy+170*s), radius=int(30*s), fill=col)
    d.rectangle((cx-18*s, cy-150*s, cx+18*s, cy-55*s), fill=col)
    d.rectangle((cx-22*s, cy-170*s, cx+22*s, cy-150*s), fill=YEL)
    d.rounded_rectangle((cx-40*s, cy+10*s, cx+40*s, cy+90*s), radius=8, fill=(240,240,230))
def s1(base, t):
    a = SC[1]; l, d = layer(); numbadge(d, 1); base.alpha_composite(l)
    l2, d2 = layer(); bottle(d2, 360, 860, 1.4); car(d2, 700, 900, 420)
    sw = 6*math.sin(t*5); place(base, l2, s=1, dx=sw, alpha=ease(prog(t, a+0.2, 0.4)))
    label(base, t, a+0.3, "DIRIGIR DEPOIS DE BEBER")
    if t > a+1.0:
        l3, d3 = layer(); pill(d3, W/2, 1330, "o seguro pode negar o conserto", F(BOLD, 44), RED, WHITE, h=96); popin(base, l3, t, a+1.0, W/2, 1330)
def card(d, cx, cy, s=1.0):
    d.rounded_rectangle((cx-260*s, cy-160*s, cx+260*s, cy+160*s), radius=30, fill=WHITE)
    d.rounded_rectangle((cx-260*s, cy-160*s, cx+260*s, cy-90*s), radius=30, fill=(30,58,120)); d.rectangle((cx-260*s, cy-110*s, cx+260*s, cy-90*s), fill=(30,58,120))
    d.text((cx, cy-125*s), "HABILITAÇÃO", font=F(BLACK, int(40*s)), fill=WHITE, anchor="mm")
    d.rounded_rectangle((cx-220*s, cy-60*s, cx-80*s, cy+110*s), radius=16, fill=(203,213,225))
    for k in range(4): d.rounded_rectangle((cx-50*s, cy-50*s+k*45*s, cx+220*s-(k%2)*60*s, cy-25*s+k*45*s), radius=8, fill=(203,213,225))
def s2(base, t):
    a = SC[2]; l, d = layer(); numbadge(d, 2); base.alpha_composite(l)
    l2, d2 = layer(); card(d2, W/2, 880, 1.2); popin(base, l2, t, a+0.15, W/2, 880)
    if t > a+0.9:
        lx, dx = layer(); xmark(dx, 820, 760, 85); popin(base, lx, t, a+0.9, 820, 760)
    label(base, t, a+0.6, "MOTORISTA SEM HABILITAÇÃO")
def s3(base, t):
    a = SC[3]; l, d = layer(); numbadge(d, 3); base.alpha_composite(l)
    l2, d2 = layer(); phone(d2, 340, 700, 400, 560)
    d2.rounded_rectangle((380, 760, 700, 1220), radius=40, fill=(226,232,240))
    for k in range(3): d2.rounded_rectangle((410, 800+k*120, 670, 890+k*120), radius=20, fill=WHITE)
    d2.text((540, 845), "Nova corrida", font=F(BOLD, 34), fill=INK, anchor="mm")
    d2.text((540, 965), "R$ 23,90", font=F(BLACK, 40), fill=GREEN, anchor="mm")
    popin(base, l2, t, a+0.15, 540, 980)
    if t > a+1.2:
        l3, d3 = layer(); pill(d3, 800, 760, "NÃO DECLARADO", F(BLACK, 40), RED, WHITE, h=90); popin(base, l3, t, a+1.2, 800, 760)
    label(base, t, a+0.4, "USO PARA APLICATIVO", y=1300)
def person(d, cx, cy, s, col):
    d.ellipse((cx-60*s, cy-250*s, cx+60*s, cy-130*s), fill=col)
    d.rounded_rectangle((cx-90*s, cy-120*s, cx+90*s, cy+90*s), radius=int(60*s), fill=col)
def s4(base, t):
    a = SC[4]; l, d = layer(); numbadge(d, 4); base.alpha_composite(l)
    l2, d2 = layer(); person(d2, 420, 1000, 1.3, WHITE); person(d2, 680, 1020, 1.05, YEL)
    pill(d2, 680, 745, "18 A 25 ANOS", F(BLACK, 46), YEL, NAVY, h=90)
    popin(base, l2, t, a+0.2, 540, 880)
    if t > a+2.2:
        l3, d3 = layer(); pill(d3, W/2, 1210, "NÃO INFORMADO NA APÓLICE", F(BLACK, 50), RED, WHITE, h=110); popin(base, l3, t, a+2.2, W/2, 1210)
def s5(base, t):
    a = SC[5]; l, d = layer(); numbadge(d, 5); base.alpha_composite(l)
    l2, d2 = layer(); car(d2, W/2+math.sin(t*2)*10, 960, 560); base.alpha_composite(l2)
    lvl = 1060 - 140*ease(prog(t, a+0.3, 1.2)); flood(base, t, 0, lvl)
    l3, d3 = layer(); rain(d3, t); base.alpha_composite(l3)
    label(base, t, a+0.5, "ATRAVESSAR ALAGAMENTO", y=1300)

def s_share(base, t):
    a = SC[6]
    l, d = layer()
    cx, cy = W/2, 1000
    d.polygon([(cx-260, cy), (cx+260, cy-200), (cx+90, cy+230), (cx+10, cy+60)], fill=YEL)
    d.polygon([(cx+10, cy+60), (cx+260, cy-200), (cx-20, cy+150)], fill=(230, 170, 20))
    p = ease(prog(t, a, 0.4)); place(base, l, s=0.6+0.4*back(prog(t, a, 0.4)), dx=(1-p)*-200, alpha=p, cy=cy)
    l2, d2 = layer()
    ctext(d2, W/2, 560, "MANDA PRA QUEM", F(BLACK, 92), WHITE, "mm"); ctext(d2, W/2, 670, "PRECISA SABER", F(BLACK, 104), YEL, "mm")
    popin(base, l2, t, a+0.1, W/2, 615)
    if t > a+0.9:
        l3, d3 = layer(); pill(d3, W/2, 1300, "o motorista da família, o filho, o amigo...", F(BOLD, 42), WHITE, INK, h=100); popin(base, l3, t, a+0.9, W/2, 1300)

exec(open("cta.py").read().replace("S[5]", "SC[7]").replace("quero cotar um seguro de vida", "quero fazer meu seguro auto").replace("de nascimento que eu faço a cotação", "e a placa que a gente cota pra você").replace("Claro! Me passa sua data", "Claro! Me manda seu nome"))
FNS = [s_hook, s1, s2, s3, s4, s5, s_share, s_cta]
SCN = [(SC[i] if i else 0.0, SC[i+1] if i+1 < len(SC) else DUR+1, fn) for i, fn in enumerate(FNS)]
_L = Image.open(LOGO_PATH)
LOGO_S = _L.resize((210, int(_L.height*210/_L.width)), Image.LANCZOS)
def frame(t):
    base = background(t)
    for a, b, fn in SCN:
        if a <= t < b:
            sl, _ = layer(); fn(sl, t)
            pin = ease(prog(t, a, 0.22)) if a > 0 else 1
            pout = inout(prog(t, b-0.16, 0.16)) if b < DUR else 0
            place(base, sl, s=0.94+0.06*pin, dx=-pout*W*0.6, dy=(1-pin)*160, alpha=min(1, pin*1.5)*(1-pout)); break
    if t < SC[7]:
        headbox(base, t); captions(base, t)
        ImageDraw.Draw(base).text((W-60, 110), "@machadoseguross", font=F(SEMI, 32), fill=(203,213,225), anchor="rm")
    base.alpha_composite(LOGO_S, (44, 60))
    ImageDraw.Draw(base).rectangle((0, 0, W*t/DUR, 10), fill=YEL)
    return base.convert("RGB")
SR = 44100
def sfx():
    n = int(DUR*SR); out = np.zeros(n); rng = np.random.default_rng(3)
    def add(t0, sig, g):
        i = int(t0*SR); j = min(n, i+len(sig))
        if i < n: out[i:j] += sig[:j-i]*g
    def noise(dd, lp=40): k = int(dd*SR); return np.convolve(rng.standard_normal(k), np.ones(lp)/lp, mode="same")
    def whoosh(dd=0.28): k = int(dd*SR); return noise(dd)*np.sin(np.linspace(0, np.pi, k))**2
    def pop(f=880, dd=0.09): k = int(dd*SR); tt = np.arange(k)/SR; return np.sin(2*np.pi*(f+600*np.exp(-tt*40))*tt)*np.exp(-tt*45)
    def buzz(dd=0.35): k = int(dd*SR); tt = np.arange(k)/SR; return np.sign(np.sin(2*np.pi*140*tt))*np.exp(-tt*6)*0.5
    def ding(f=1320, dd=0.6): k = int(dd*SR); tt = np.arange(k)/SR; return (np.sin(2*np.pi*f*tt)+0.5*np.sin(4*np.pi*f*tt))*np.exp(-tt*7)
    for s in SC[1:]: add(s-0.08, whoosh(), 0.35); add(s+0.05, pop(1000), 0.35)
    for t0 in (0.35, SC[2]+0.9, SC[3]+1.2, SC[4]+2.2): add(t0, buzz(), 0.35)
    add(SC[7]+1.4, pop(1200), 0.35); add(SC[7]+1.9, ding(), 0.3)
    out = out/max(1e-9, np.abs(out).max())*0.6
    with wave.open("sfx5.wav", "w") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out*32767).astype(np.int16).tobytes())
if __name__ == "__main__":
    if sys.argv[1:2] == ["stills"]:
        for tt in [float(x) for x in sys.argv[2:]]: frame(tt).save(f"v2_{tt:05.1f}.jpg", quality=85)
        sys.exit()
    sfx(); n = int(DUR*FPS)
    p = subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-i","narr_v2_tight.mp3","-i","sfx5.wav",
        "-filter_complex","[1:a]apad,volume=1.0[n];[2:a]volume=0.55[s];[n][s]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[a]",
        "-map","0:v","-map","[a]","-c:v","libx264","-preset","veryfast","-crf","20","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-t",str(DUR),"-movflags","+faststart","tmp5v2.mp4"], stdin=subprocess.PIPE)
    for i in range(n): p.stdin.write(frame(i/FPS).tobytes())
    p.stdin.close(); p.wait(); print("exit", p.returncode)
