cam = lambda z0=1., z1=1.05, cx=540, cy=960, sh=0.: (lambda lt, d: (lerp(z0, z1, sm(lt / d)), cx, cy, sh))
LS = lambda sc, i: TL[sc]["lines"][i]["start"]; LEN = lambda sc, i: LS(sc, i) + TL[sc]["lines"][i]["dur"]
REST = lambda fl=1: (([(-215, 330), (-250, 500), (-90, 580)],), ([(215, 330), (250, 500), (90, 580)],))
def two(g=None, b=None, ph=True):
    def f(c, lt, d):
        T = CUR["T"]; G = dict(l=.55, lid=.30, b=4); G.update(g or {}); B = dict(l=-.5, lid=.45); B.update(b or {})
        who(c, "GMA", 300, 770, 1.0, arms=REST(), **G); who(c, "BOY", 785, 830, .98, arms=(([(215, 330), (262, 480), (150, 590)],),), **B); table(c)
        if ph: j = 7 * sin(T * 70) * (sin(T * 5) > -.3); phone(c, 550 + j, 1262, .56, .10 + j * .004, ring=T if sin(T * 5) > -.3 else 0)
    return f
def solo(k, y=860, s=1.75, x=540, **kw): return lambda c, lt, d: who(c, k, x, y, s, **kw)
def held(c, lt, d):
    T = CUR["T"]; j = 9 * sin(T * 70) * (sin(T * 5) > -.3); path(c, [(700, 1990), (760, 1500), (820, 1130)]); st(c, INKC, 320); path(c, [(700, 1990), (760, 1500), (820, 1130)]); st(c, SLV["GMA"][0], 298)
    path(c, [(610, 1250), (930, 1290), (900, 1010), (850, 760), (760, 720), (640, 900)], True); fs(c, SK, 12); phone(c, 540 + j, 830, 1.95, -.06, ring=T if sin(T * 5) > -.3 else 0)
    for i in range(4): y = 640 + i * 125; path(c, [(860, y - 10), (760, y - 34), (708, y - 4), (716, y + 44), (780, y + 66), (880, y + 70)], True); fs(c, SK, 11); line(c, [(724, y + 6), (738, y + 26)], 5)
    path(c, [(300, 1290), (250, 1120), (262, 980), (318, 950), (356, 1000), (350, 1130), (460, 1260)], True); fs(c, SK, 11)
def dad_door(c, lt, d):
    u = pop(lt / .35); who(c, "DAD", 540 + 260 * (1 - u), 690, 1.12, l=-.35, lid=.58, b=6, a=.25, tilt=-.05, arms=(([(255, 350), (330, 560), (196, 640)], dict(pose="fist")),)); x, y = 760 + 260 * (1 - u), 1310
    rr(c, x - 78, y, 150, 150, 20); fs(c, (.93, .90, .84), 9); c.arc(x + 88, y + 74, 40, -1.4, 1.4); st(c, INKC, 26); c.arc(x + 88, y + 74, 40, -1.4, 1.4); st(c, (.93, .90, .84), 10); txt(c, "NO.", x - 4, y + 98, 60, (.72, .16, .15))
    for k in range(2): yy = lambda q: y - 20 - q * 42 - (CUR["T"] * 30) % 20; line(c, [(x - 30 + k * 50 + 14 * sin(q * 1.5 + CUR["T"] * 2 + k), yy(q)) for q in range(5)], 7, (1, 1, 1, .5))
def fridge(c, lt, d):
    u = sm(lt / .5); x = lerp(1500, 0, u)
    if lt < .62: path(c, [(1200, 1500), (900 + 100 * (1 - u), 1300), (300 + 700 * (1 - u), 1010)]); st(c, INKC, 178); path(c, [(1200, 1500), (900 + 100 * (1 - u), 1300), (300 + 700 * (1 - u), 1010)]); st(c, SLV["GMA"][0], 158); hand(c, 300 + 700 * (1 - u), 1010, -1.2, 1.9)
    if .5 < lt < 1.1: k = pop((lt - .5) / .15); c.save(); c.translate(540, 640); c.rotate(-.1); c.scale(k, k); txt(c, "SLAM", 0, 0, 210, (1, .88, .3), 34); c.restore()
def cold(c, lt, d):
    T = CUR["T"]; j = 7 * sin(T * 70) * (sin(T * 5) > -.3); phone(c, 560 + j, 985, 1.02, .12, ring=T if sin(T * 5) > -.3 else 0)
    for i in range(7): x = 494 + i * 32; Y = 752 + (i * 4); path(c, [(x - 14, Y - 2), (x + 14, Y), (x + 1, Y + 44 + 22 * (i % 3))], True); fs(c, (.85, .95, 1), 5)
def three(gp=None, dg=None, up=0.):
    def f(c, lt, d):
        who(c, "DAD", 545, 560, .80, l=0, lid=.55, b=2, **(dg or {})); who(c, "GMA", 250, 800, .92, **dict(dict(l=.5, lid=.3, arms=REST()), **(gp or {}))); who(c, "BOY", 830, 830, .92, l=-.5, lid=.5, arms=(([(215, 330), (262, 480), (150, 590)],),), **{}); table(c); toaster(c, 560, 1330, .82, up(lt) if callable(up) else up)
    return f
def ding(c, lt, d):
    u = pop((lt - .35) / .16) if lt > .35 else 0; toaster(c, 540, 1080, 2.0, u); table(c, 1240)
    if lt > .35: k = pop((lt - .35) / .15); c.save(); c.translate(540, 470); c.rotate(.08); c.scale(k, k); txt(c, "DING!", 0, 0, 190, (1, .88, .3), 32); c.restore()
SHOTS = {
    "a": [(0., "kitchen", 0, cam(1.0, 1.10, 480, 900), two(dict(lid=.12, b=16)))],
    "b": [(0., "kitchen", 9, cam(1., 1.05), solo("BOY", l=-.35, lid=.48)), (LEN("b", 0) - .95, "kitchen", 9, cam(1.12, 1.16), solo("BOY", l=-.1, lid=.55, tilt=.05))],
    "c": [(0., "kitchen", 14, cam(1., 1.08), held), (.9, "kitchen", 9, cam(1.0, 1.16), solo("GMA", l=.25, lid=.10, b=14, a=.5, p=.4))],
    "d": [(0., "kitchen", 9, cam(1.04, 1.08), solo("BOY", l=-.35, lid=.55, tilt=-.04)), (LS("d", 1) - .2, "kitchen", 9, cam(1.16, 1.26, 540, 900), solo("GMA", l=-.3, lid=.38, a=.8, p=-.9, tilt=.07, arms=(([(330, 700), (262, 470), (24, 330)], dict(pose="point", hr=-.08, hs=.95)),)))],
    "e": [(0., "hallway", 0, cam(1., 1.05), dad_door), (LS("e", 1) - .22, "kitchen", 9, cam(1.05, 1.22, 540, 880), solo("GMA", l=.1, lid=.34, a=.7))],
    "f": [(0., "kitchen", 0, cam(1.05, 1.10, 620, 930), two(dict(l=.5, lid=.35, a=.5))), (LS("f", 1) - .2, "kitchen", 9, cam(1.0, 1.24, 540, 880), solo("GMA", l=0, lid=.22, b=6, a=1.1))],
    "g": [(0., "fridge_out", 0, cam(1., 1.02, sh=0), fridge), (1.05, "fridge_in", 0, cam(1., 1.08), cold), (LS("g", 0) - .15, "kitchen", 0, cam(1.0, 1.04, 540, 930), three()), (LS("g", 1) - .2, "kitchen", 9, cam(1.05, 1.14), solo("GMA", l=.3, lid=.5, cv=-1.2, tilt=-.04))],
    "h": [(0., "kitchen", 0, cam(1.0, 1.03, 540, 930), three()), (1.0, "kitchen", 12, cam(1., 1.04), ding), (2.05, "kitchen", 0, cam(1.0, 1.08, 480, 900), three(dict(l=.35, lid=.05, b=18, py=.6), None, 1.)), (LEN("h", 0) + .25, "kitchen", 9, cam(1.1, 1.3, 540, 870), solo("GMA", l=0, lid=.25, a=.9))],
}
