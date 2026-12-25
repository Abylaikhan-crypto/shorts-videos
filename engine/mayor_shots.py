exec(open(f"{HERE}/x_common.py").read())
HEADER = ["THE FAKE MAYOR", "FULL STORY"]; END_T = LE("m", 0) + 0.3
HOOK = [("THE WHOLE TOWN", (1, 1, 1)), ("IS LYING TO", (1, 1, 1)), ("MY GRANDPA.", (1, 0.3, 0.3))]
MAY = dict(GPA, outfit="suit", top=(.24, .28, .42), seed=701)
IVY = dict(skin=(.80, .60, .46), hair=(.20, .12, .08), hairstyle="curly", outfit="hoodie", top=(.96, .55, .30), seed=702, blush=True, pants=(.25, .28, .4))
BAK = dict(skin=(.95, .78, .66), hair=(.55, .25, .12), hairstyle="crew", outfit="longsleeve", top=(.96, .95, .92), beard=True, seed=703, **NO)
COP = dict(skin=(.52, .36, .27), hair=(.08, .06, .05), hairstyle="crew", outfit="longsleeve", top=(.16, .22, .42), seed=704, **NO)
RICH = dict(VANCE, **NO, hair=(.75, .72, .68), top=(.12, .12, .15), seed=705)
SASH = lambda c, x, y, s: (c.save(), c.translate(x, y), c.scale(s, s), c.arc(0, 0, 34, 0, 6.283), fs(c, (.95, .78, .30), 5), star(c, 0, 0, 20), c.set_source_rgb(.75, .5, .1), c.fill(), c.restore())


def town(ctx):
    sky_day(ctx, (.45, .72, .98), (.95, .93, .85), 1100); cloud(ctx, 250, 330, 1.1); cloud(ctx, 860, 250, .9)
    for x, w, h, col, n, aw in ((-30, 380, 560, (.86, .56, .42), "BAKERY", (.90, .30, .30)), (350, 380, 640, (.62, .72, .80), "LIBRARY", (.25, .45, .62)), (730, 400, 540, (.92, .82, .60), "CAFE", (.30, .60, .42))):
        ctx.rectangle(x, 1130 - h, w, h); fs(ctx, col, 7)
        for k in range(2): ctx.rectangle(x + 60 + k * 170, 1170 - h, 90, 110); fs(ctx, (.78, .90, .98), 5)
        ctx.rectangle(x + 40, 890, w - 80, 240); fs(ctx, (.75, .88, .96), 6)
        for k in range(8): ctx.rectangle(x + 24 + k * (w - 48) / 8, 850, (w - 48) / 8, 60); ctx.set_source_rgb(*(aw if k % 2 else (1, 1, 1))); ctx.fill()
        ctx.rectangle(x + 24, 850, w - 48, 60); st(ctx, OUT if "OUT" in globals() else (.1, .1, .12), 5); text(ctx, n, x + w / 2, 832, 52, col=(1, 1, 1), stroke=8)
    ctx.rectangle(0, 1130, 1080, 110); fs(ctx, (.80, .79, .76), 5); ctx.rectangle(0, 1240, 1080, 700); ctx.set_source_rgb(.42, .43, .47); ctx.fill()


def office(ctx):
    room(ctx, back=(120, 480, 840, 680), wall=(.52, .36, .26), floor=(.40, .26, .18), ceil=(.86, .80, .70)); r = _R.Random(3)
    for sx in (140, 700):
        ctx.rectangle(sx, 520, 240, 520); fs(ctx, (.36, .22, .14), 7)
        for row in range(4):
            x = sx + 14
            while x < sx + 212: w = r.uniform(16, 32); h = r.uniform(80, 106); ctx.rectangle(x, 640 + row * 128 - h, w, h); fs(ctx, r.choice([(.75, .25, .22), (.25, .42, .62), (.86, .70, .30), (.32, .55, .40), (.60, .40, .62)]), 3); x += w + 2
            ctx.rectangle(sx, 640 + row * 128, 240, 14); fs(ctx, (.30, .18, .11), 4)
    ctx.rectangle(420, 560, 240, 300); fs(ctx, (.75, .90, 1), 9); ctx.move_to(540, 560); ctx.line_to(540, 860); st(ctx, (.95, .93, .9), 8); glow(ctx, 540, 700, 420, (1, .95, .75), .35)


def DESK(y=1270):
    def f(c, lt, d):
        c.rectangle(-20, y, 1120, 60); fs(c, (.55, .33, .20), 8); c.rectangle(-20, y + 60, 1120, 700); fs(c, (.46, .27, .16), 8)
        poly(c, [(330, y + 270), (750, y + 270), (780, y + 390), (300, y + 390)]); fs(c, (.92, .76, .34), 7); text(c, "MAYOR", 540, y + 360, 84, col=(.25, .16, .08))
        poly(c, [(80, y + 6), (300, y - 10), (320, y + 26), (70, y + 40)]); fs(c, (1, 1, .97), 4)
    return f


def coloring(ctx, lt, d):
    ctx.set_source_rgb(.46, .27, .16); ctx.paint(); glow(ctx, 540, 850, 700, (1, .9, .7), .3)
    ctx.save(); ctx.translate(540, 850); ctx.rotate(-.04); ctx.rectangle(-390, -520, 780, 1000); fs(ctx, (1, 1, .98), 6); text(ctx, "CITY LAW No. 214", 0, -420, 62, col=(.2, .2, .28))
    ell_ = lambda x, y, a, b: (ctx.save(), ctx.translate(x, y), ctx.scale(a, b), ctx.new_sub_path(), ctx.arc(0, 0, 1, 0, 6.283), ctx.restore())
    for x, y, a, b, col in ((0, 10, 210, 150, (.62, .80, .95)), (-190, -110, 110, 100, (.62, .80, .95)), (-150, -110, 60, 74, (.98, .75, .82))): ell_(x, y, a, b); fs(ctx, col, 9)
    for x in (-110, -30, 60, 130): ctx.rectangle(x - 26, 110, 56, 110); fs(ctx, (1, 1, 1), 9)
    ctx.move_to(-290, -80); ctx.curve_to(-360, 20, -330, 110, -260, 100); st(ctx, (.62, .80, .95), 44); ctx.arc(-225, -130, 11, 0, 6.283); fs(ctx, (.1, .1, .12), 2)
    u = clamp((lt - .35) / .7); ctx.save(); ctx.rectangle(-300, 280, 620 * u, 200); ctx.clip(); hand(ctx, "Mayor Walter", 10, 390, 96); ctx.restore(); ctx.restore()


SETS.update(town=town, office=office)
G_ = lambda m, x=540, s=1.45, **k: (MAY, x, 860, s, m, None, k)
SHOTS = {
    "a": SC("a", ["but"], [MED([G_(M("happy", smile=.6), legs=True)], "town", blur=2), ECU(IVY, M("worried"), "town")]),
    "b": SC("b", ["so"], [ECU(MAY, M("neutral", lid=.3), "office"), MED([(BAK, 230, 900, 1.15, M("joy"), None, dict(legs=True, armR=("ang", 2.5, 3.0))), (MAY, 540, 860, 1.25, M("happy", smile=.6), None, LEG), (COP, 850, 890, 1.15, M("joy"), None, dict(legs=True, armL=("ang", -2.5, -3.0)))], "town", blur=2)]),
    "c": SC("c", [("the", None, 1), "even"], [MED([(BAK, 540, 880, 1.45, M("happy", smile=.5), None, dict(armR=("ang", 2.3, 3.6), legs=True))], "town", blur=2), MED([(COP, 340, 870, 1.4, M("happy"), None, dict(legs=True)), (MAY, 740, 880, 1.35, M("happy", smile=.6), None, dict(legs=True))], "town", blur=3), INS(bus_out(-300, 0))]),
    "d": SC("d", ["he", "they're"], [SET("office", z=(1.0, 1.12)), MED([(MAY, 540, 880, 1.45, M("happy"), None, dict(lookY=.8))], "office", blur=2, fg=DESK()), INS(coloring)]),
    "e": SC("e", [("the", 1)], [MED([(RICH, 540, 860, 1.5, M("cold"), None, dict(legs=True))], "office", blur=4), ECU(RICH, M("cold"), "office", "DRV")]),
    "f": SC("f", ["but", "grandpa"], [ECU(IVY, M("scared"), "office"), MED([(MAY, 350, 880, 1.35, M("happy"), None), (IVY, 760, 960, 1.25, M("worried"), None)], "office", blur=3, fg=DESK()), ECU(IVY, M("crying"), "office", "KID")]),
    "g": SC("g", ["and", "some"], [ECU(MAY, M("neutral"), "office", lookY=.6), ECU(MAY, M("happy", smile=.5), "office"), ECU(MAY, M("happy", smile=.4, tear=.3), "office", "GPA")]),
    "h": SC("h", [], [ECU(IVY, M("shock"), "office", "KID")]),
    "i": SC("i", ["then", "and"], [ECU(MAY, M("happy", smile=.3), "office", "GPA"), MED([(BAK, 300, 930, 1.3, M("sad"), None), (MAY, 760, 880, 1.35, M("sad", smile=.2), None)], "office", blur=3, fg=DESK()), ECU(MAY, M("sad", smile=.3), "office", "GPA")]),
    "j": SC("j", [("the", None, 1), "for"], [ECU(BAK, M("crying"), "office"), ECU(COP, M("crying"), "office"), MED([(COP, 300, 920, 1.3, M("sad", tear=.4), None), (MAY, 760, 880, 1.35, M("sad", smile=.3), None)], "office", blur=3, fg=DESK())]),
    "k": SC("k", ["he"], [ECU(IVY, M("crying", smile=.2), "office"), MED([(MAY, 400, 870, 1.45, M("happy", smile=.6), None, dict(legs=True, armR=("ik", 200, -40, -1))), (IVY, 690, 960, 1.3, M("happy", tear=.4, smile=.6), None, LEG)], "office", blur=4)]),
    "l": SC("l", ["he", "and", "mr"], [MED([(RICH, 540, 860, 1.5, M("neutral"), None, dict(legs=True))], "town", blur=3), SET("office", z=(1.05, 1.15)), MED([(RICH, 300, 910, 1.35, M("sad"), None), (MAY, 760, 880, 1.35, M("happy", smile=.4), None)], "office", blur=3, fg=DESK()), ECU(RICH, M("crying"), "office", "DRV")]),
    "m": SC("m", [], [lambda c, lt, d: (ENDC("THE END", "Who listens to YOU?", ECU(MAY, M("happy", smile=.6), "office", z=(1.1, 1.1))) if CUR["t"] >= END_T - .1 else ECU(MAY, M("happy", smile=.6), "office"))(c, lt, d)]),
}
