# Dec-24 batch: "The Extra Plate" (3 parts) + three complete one-part stories. Pure vector.
exec(open(f"{HERE}/s3_common.py").read())
NO = dict(no_lanyard=True, no_badge=True)
EMMA = dict(skin=(0.97, 0.85, 0.76), hair=(0.45, 0.22, 0.10), hairstyle="long", outfit="hoodie", top=(0.80, 0.22, 0.25), seed=601, blush=True, freckles=True, pants=(0.25, 0.28, 0.4))
GMA = dict(skin=(0.96, 0.82, 0.73), hair=(0.86, 0.86, 0.89), hairstyle="bun", outfit="cardigan", top=(0.35, 0.50, 0.42), seed=602, blush=True, **NO)
GPA = dict(skin=(0.94, 0.78, 0.67), hair=(0.84, 0.84, 0.87), hairstyle="crew", outfit="sweater", top=(0.25, 0.32, 0.48), seed=603)
THOM = dict(skin=(0.94, 0.79, 0.68), hair=(0.42, 0.34, 0.28), hairstyle="crew", outfit="sweater", top=(0.45, 0.35, 0.25), beard=True, seed=604)
THOY = dict(THOM, beard=False, hair=(0.40, 0.24, 0.12), top=(0.65, 0.25, 0.25), seed=605)
GPAY = dict(GPA, hair=(0.35, 0.22, 0.13), seed=606)
LEO = dict(skin=(0.62, 0.43, 0.31), hair=(0.08, 0.06, 0.05), hairstyle="curly", outfit="hoodie", top=(0.98, 0.70, 0.22), seed=611, pants=(0.25, 0.28, 0.4))
JOE = dict(skin=(0.93, 0.77, 0.65), hair=(0.80, 0.80, 0.83), hairstyle="crew", outfit="longsleeve", top=(0.28, 0.38, 0.58), seed=612, **NO)
BOYL = dict(skin=(0.70, 0.50, 0.36), hair=(0.10, 0.07, 0.05), hairstyle="crew", outfit="hoodie", top=(0.40, 0.70, 0.45), seed=613, pants=(0.3, 0.3, 0.35))
NEWD = dict(BOYL, outfit="longsleeve", top=(0.28, 0.38, 0.58), seed=614, **NO)
SIS = lambda i: dict(BOYL, hairstyle=("curly", "bun", "long")[i], top=((0.98, .6, .7), (.7, .55, .9), (1, .85, .4))[i], seed=615 + i, blush=True)
OWEN = dict(skin=(0.97, 0.84, 0.74), hair=(0.25, 0.16, 0.10), hairstyle="crew", outfit="hoodie", top=(0.25, 0.55, 0.62), seed=621, pants=(0.3, 0.3, 0.35))
REED = dict(skin=(0.60, 0.42, 0.31), hair=(0.12, 0.09, 0.08), hairstyle="bun", outfit="cardigan", top=(0.62, 0.24, 0.34), seed=622, **NO)
SUBT = dict(MOMB, hair=(0.75, 0.5, 0.25), top=(0.5, 0.6, 0.8), seed=623)
TESS = dict(skin=(0.95, 0.80, 0.69), hair=(0.18, 0.11, 0.07), hairstyle="long", outfit="hoodie", top=(0.45, 0.40, 0.78), seed=631, blush=True, pants=(0.25, 0.28, 0.4))
MCOAT = dict(skin=(0.95, 0.80, 0.69), hair=(0.22, 0.14, 0.09), hairstyle="bob", outfit="cardigan", top=(0.48, 0.42, 0.34), seed=632, blush=True, **NO)
MNEW = dict(MCOAT, top=(0.85, 0.20, 0.25), seed=633)
COLS_EXTRA = {"N": (1, 1, 1), "KID": (1, .86, .4), "BOY": (1, .86, .4), "GMA": (1, .7, .85), "GPA": (.6, .85, 1), "THO": (.7, 1, .7), "MOM": (1, .7, .85), "DRV": (.6, .85, 1), "MAN": (.7, 1, .7), "TEA": (1, .7, .85)}
UP = dict(armL=("ang", -2.5, -3.0), armR=("ang", 2.5, 3.0))
LEG = dict(legs=True)
SNOW = lambda c, lt, d: snow(c, CUR["t"], 90, 3, 7, 200)
def BOTH(*f): return lambda c, lt, d: [g(c, lt, d) for g in f] and None
def TBL(y=1290, col=(0.72, 0.18, 0.20)):
    def g(c, lt, d):
        c.rectangle(-60, y, 1200, 800); fs(c, col, 8)
        for x in range(-40, 1140, 120): c.arc(x + 60, y + 4, 60, 0, 3.1416); fs(c, (0.97, 0.95, 0.92), 4)
    return g


# ---- sets
def night_grad(ctx, a=(0.05, 0.07, 0.18), b=(0.20, 0.22, 0.38)):
    g = cairo.LinearGradient(0, 0, 0, 1300); g.add_color_stop_rgb(0, *a); g.add_color_stop_rgb(1, *b); ctx.set_source(g); ctx.paint()


def dinner(ctx):
    room(ctx, back=(140, 520, 800, 640), wall=(0.62, 0.36, 0.30), floor=(0.45, 0.28, 0.20), ceil=(0.80, 0.68, 0.56), side=(0.54, 0.30, 0.26))
    ctx.rectangle(600, 610, 230, 270); fs(ctx, (0.10, 0.14, 0.30), 9); ctx.move_to(715, 610); ctx.line_to(715, 880); st(ctx, (0.95, 0.93, 0.9), 8)
    for i in range(14): ctx.arc(612 + (i * 53) % 206, 625 + (i * 37) % 240, 4, 0, 6.283); ctx.set_source_rgb(1, 1, 1); ctx.fill()
    string_lights(ctx, 140, 545, 940, 545, 16, 34); xmas_tree(ctx, 270, 1130, 0.72); glow(ctx, 540, 420, 620, (1, 0.78, 0.45), 0.3)


def dinner_late(ctx): dinner(ctx); overlay(ctx, (0.02, 0.03, 0.12), 0.55)


def porch_snow(ctx):
    night_grad(ctx); ctx.rectangle(60, 260, 960, 1340); fs(ctx, (0.42, 0.24, 0.22), 6)
    for y in range(300, 1600, 56): ctx.move_to(60, y); ctx.line_to(1020, y); st(ctx, (0.35, 0.19, 0.18), 4)
    rrect(ctx, 330, 560, 420, 1040, 12); fs(ctx, (0.16, 0.34, 0.26), 9); ctx.arc(690, 1090, 18, 0, 6.283); fs(ctx, (0.9, 0.78, 0.3), 4)
    ctx.arc(540, 760, 105, 0, 6.283); st(ctx, (0.12, 0.42, 0.2), 44); ctx.arc(540, 868, 24, 0, 6.283); fs(ctx, (0.88, 0.16, 0.2), 4)
    for x in (190, 890): rrect(ctx, x - 32, 620, 64, 110, 10); fs(ctx, (1, 0.85, 0.5), 6); glow(ctx, x, 675, 330, (1, 0.72, 0.35), 0.55)
    ctx.rectangle(-20, 1590, 1120, 400); ctx.set_source_rgb(0.86, 0.90, 0.98); ctx.fill()
    ctx.rectangle(40, 240, 1000, 40); ctx.set_source_rgb(0.95, 0.97, 1); ctx.fill()


def snow_street(ctx):
    night_grad(ctx); _stars(ctx, 50, 5)
    for x, c in ((-90, (0.30, 0.20, 0.24)), (330, (0.22, 0.26, 0.36)), (760, (0.32, 0.24, 0.22))):
        ctx.rectangle(x, 640, 380, 460); fs(ctx, c, 6); poly(ctx, [(x - 30, 645), (x + 190, 450), (x + 410, 645)]); fs(ctx, (0.92, 0.95, 1), 6)
        for wx in (60, 230): ctx.rectangle(x + wx, 760, 90, 110); fs(ctx, (1, 0.82, 0.45), 5)
    ctx.rectangle(0, 1090, 1080, 830); ctx.set_source_rgb(0.80, 0.86, 0.97); ctx.fill()
    ctx.rectangle(905, 420, 18, 760); fs(ctx, (0.15, 0.16, 0.2), 4); ctx.arc(914, 410, 40, 0, 6.283); fs(ctx, (1, 0.92, 0.65), 5); glow(ctx, 914, 420, 560, (1, 0.8, 0.45), 0.6)


def corner(ctx):
    g = cairo.LinearGradient(0, 0, 0, 1100); g.add_color_stop_rgb(0, 0.50, 0.62, 0.78); g.add_color_stop_rgb(1, 0.95, 0.85, 0.75); ctx.set_source(g); ctx.paint()
    ctx.rectangle(0, 1000, 1080, 200); ctx.set_source_rgb(0.50, 0.62, 0.42); ctx.fill()
    for x in (90, 330, 960): ctx.rectangle(x - 12, 720, 24, 300); fs(ctx, (0.4, 0.28, 0.2), 5); ctx.arc(x, 660, 110, 0, 6.283); fs(ctx, (0.82, 0.52, 0.25), 6)
    ctx.rectangle(520, 760, 260, 250); fs(ctx, (0.62, 0.60, 0.58), 6); poly(ctx, [(495, 765), (650, 640), (805, 765)]); fs(ctx, (0.4, 0.36, 0.36), 6)
    for wx in (550, 680): ctx.rectangle(wx, 810, 66, 70); fs(ctx, (0.45, 0.34, 0.25), 5); ctx.move_to(wx, 810); ctx.line_to(wx + 66, 880); ctx.move_to(wx + 66, 810); ctx.line_to(wx, 880); st(ctx, (0.3, 0.22, 0.16), 7)
    ctx.rectangle(0, 1190, 1080, 70); fs(ctx, (0.75, 0.75, 0.74), 5); ctx.rectangle(0, 1260, 1080, 660); ctx.set_source_rgb(0.32, 0.33, 0.37); ctx.fill()
    ctx.rectangle(853, 820, 14, 400); fs(ctx, (0.4, 0.42, 0.45), 4); rrect(ctx, 790, 700, 140, 130, 16); fs(ctx, (0.98, 0.80, 0.15), 6); text(ctx, "BUS", 860, 785, 48, col=(0.1, 0.1, 0.12))


def bus_door(ctx):
    ctx.set_source_rgb(0.96, 0.74, 0.12); ctx.paint(); ctx.rectangle(0, 1480, 1080, 60); ctx.set_source_rgb(0.12, 0.12, 0.14); ctx.fill()
    ctx.rectangle(230, 300, 620, 1330); fs(ctx, (0.15, 0.16, 0.2), 10)
    ctx.save(); ctx.rectangle(250, 320, 580, 1290); ctx.clip(); ctx.translate(0, 180); corner(ctx); ctx.restore()
    for k in range(3): ctx.rectangle(230, 1630 + k * 80, 620, 80); fs(ctx, (0.30 - .05 * k,) * 3, 5)
    for x in (140, 230, 820, 910): ctx.rectangle(x - (0 if x > 500 else 0), 300, 34, 1330); fs(ctx, (0.55, 0.65, 0.75), 6)


def classroom(ctx):
    room(ctx, back=(120, 480, 840, 660), wall=(0.90, 0.86, 0.74), floor=(0.66, 0.50, 0.36), ceil=(0.95, 0.94, 0.90))
    rrect(ctx, 210, 560, 660, 330, 10); fs(ctx, (0.16, 0.36, 0.30), 12); hand(ctx, "Essay: My Life", 540, 700, 62, (0.95, 0.97, 0.95)); ctx.move_to(300, 760); ctx.line_to(780, 760); st(ctx, (0.8, 0.88, 0.84), 4)
    ctx.arc(540, 420, 50, 0, 6.283); fs(ctx, (1, 1, 1), 6); ctx.move_to(540, 420); ctx.line_to(540, 390); ctx.move_to(540, 420); ctx.line_to(562, 430); st(ctx, (0.1, 0.1, 0.1), 5)


def school_snow(ctx):
    sky_day(ctx, (0.62, 0.72, 0.85), (0.90, 0.93, 0.98), 1000); ctx.rectangle(-20, 560, 700, 640); fs(ctx, (0.72, 0.36, 0.30), 7); ctx.rectangle(-20, 540, 720, 36); fs(ctx, (0.96, 0.98, 1), 5)
    text(ctx, "SCHOOL", 330, 680, 70, col=(0.98, 0.95, 0.88))
    for x in (60, 250, 440): ctx.rectangle(x, 760, 120, 150); fs(ctx, (0.72, 0.86, 0.96), 6)
    ctx.rectangle(0, 1160, 1080, 760); ctx.set_source_rgb(0.90, 0.94, 1.0); ctx.fill()


def brick_corner(ctx):
    sky_day(ctx, (0.55, 0.65, 0.80), (0.86, 0.90, 0.97), 1000); ctx.rectangle(-20, 200, 520, 1100); fs(ctx, (0.66, 0.34, 0.28), 8)
    for r_ in range(18):
        ctx.move_to(-20, 200 + r_ * 60); ctx.line_to(500, 200 + r_ * 60); st(ctx, (0.55, 0.27, 0.22), 4)
        for k in range(5): x = k * 120 + (60 if r_ % 2 else 0); ctx.move_to(min(x, 498), 200 + r_ * 60); ctx.line_to(min(x, 498), 260 + r_ * 60); st(ctx, (0.55, 0.27, 0.22), 4)
    ctx.rectangle(0, 1290, 1080, 640); ctx.set_source_rgb(0.90, 0.94, 1.0); ctx.fill()


SETS.update(dict(dinner=dinner, dinner_late=dinner_late, porch_snow=porch_snow, snow_street=snow_street, corner=corner, bus_door=bus_door, classroom=classroom, school_snow=school_snow, brick_corner=brick_corner))


# ---- props
def plate(ctx, lt, d, late=False):
    ctx.set_source_rgb(0.72, 0.18, 0.20); ctx.paint()
    for x in range(-60, 1140, 160):
        for y in range(0, 1920, 160): ctx.rectangle(x + 80 * ((y // 160) % 2), y, 80, 80); ctx.set_source_rgba(1, 1, 1, 0.05); ctx.fill()
    a = 0.55 if late else 0.3; glow(ctx, 820, 640, 620, (1, 0.75, 0.35), a)
    ctx.arc(540, 960, 330, 0, 6.283); fs(ctx, (0.98, 0.98, 0.96), 9); ctx.arc(540, 960, 235, 0, 6.283); st(ctx, (0.80, 0.70, 0.35), 8)
    for k in range(4): ctx.rectangle(108 + k * 22, 740, 10, 130); ctx.set_source_rgb(0.85, 0.87, 0.9); ctx.fill()
    rrect(ctx, 106, 860, 80, 40, 16); fs(ctx, (0.85, 0.87, 0.9), 5); rrect(ctx, 134, 890, 24, 330, 10); fs(ctx, (0.85, 0.87, 0.9), 5)
    rrect(ctx, 915, 740, 44, 260, 20); fs(ctx, (0.88, 0.9, 0.93), 5); rrect(ctx, 923, 1000, 28, 220, 10); fs(ctx, (0.75, 0.77, 0.8), 5)
    rrect(ctx, 785, 500, 70, 170, 10); fs(ctx, (0.97, 0.94, 0.85), 6); f_ = 1 + .12 * math.sin(CUR["t"] * 13)
    ctx.save(); ctx.translate(820, 490); ctx.scale(f_, f_ * 1.1); ctx.move_to(0, -80); ctx.curve_to(42, -20, 24, 10, 0, 10); ctx.curve_to(-24, 10, -42, -20, 0, -80); ctx.restore(); ctx.set_source_rgb(1, 0.76, 0.2); ctx.fill()
    if late: overlay(ctx, (0.02, 0.03, 0.14), 0.35); glow(ctx, 820, 440, 420, (1, 0.7, 0.3), 0.5)


def env_shape(ctx, stamp=True, name="Thomas"):
    ctx.rectangle(-330, -200, 660, 400); fs(ctx, (0.96, 0.93, 0.84), 6)
    hand(ctx, name, -20, 20, 84); hand(ctx, "from Dad", -190, -130, 34)
    ctx.rectangle(210, -170, 90, 105); fs(ctx, (0.75, 0.25, 0.28), 4); star(ctx, 255, -118, 30); ctx.set_source_rgb(1, 0.9, 0.6); ctx.fill()


def red_stamp(ctx, p, lines=("RETURN", "TO SENDER")):
    if p <= 0: return
    ctx.save(); ctx.translate(30, 90); ctx.rotate(-0.16); k = 2.4 - 1.4 * p; ctx.scale(k, k); rrect(ctx, -235, -85, 470, 170, 14); ctx.set_source_rgba(.85, .1, .12, p); ctx.set_line_width(12); ctx.stroke()
    for i, l in enumerate(lines): text(ctx, l, 0, -8 + 66 * i, 64, col=(.85, .1, .12))
    ctx.restore()


def letters(ctx, lt, d):
    ctx.set_source_rgb(0.33, 0.24, 0.19); ctx.paint(); glow(ctx, 540, 850, 700, (1, .8, .5), .3); r = _R.Random(4)
    for i in range(12):
        p = back_out(clamp((lt - i * .13) / .25))
        if p <= 0: continue
        ctx.save(); ctx.translate(540 + r.uniform(-210, 210), 820 + r.uniform(-360, 330)); ctx.rotate(r.uniform(-.45, .45)); ctx.scale(.82 * p, .82 * p); env_shape(ctx); red_stamp(ctx, clamp((lt - i * .13 - .2) / .1)); ctx.restore()


def one_letter(ctx, lt, d, stamp=True):
    ctx.set_source_rgb(0.33, 0.24, 0.19); ctx.paint(); glow(ctx, 540, 850, 700, (1, .8, .5), .35)
    ctx.save(); ctx.translate(540, 860); ctx.rotate(-.05); ctx.scale(1.35, 1.35); env_shape(ctx)
    if stamp: red_stamp(ctx, clamp((lt - .15) / .12))
    ctx.restore()


def big_note(lines, head=None, col=(1, .98, .88), ink=INK, bg=(.18, .20, .34), size=92, step=.35, y0=800):
    def g(ctx, lt, d):
        ctx.set_source_rgb(*bg); ctx.paint(); glow(ctx, 540, 850, 720, (1, .9, .7), .3); paper(ctx, 540, 840, 860, 800, -.03, col)
        if head: text(ctx, head, 540, 590, 60, col=(.75, .15, .15))
        for i, l in enumerate(lines):
            a = clamp((lt - .1 - i * step) / .25)
            if a > 0: ctx.push_group(); hand(ctx, l, 540, y0 + i * 130, size, ink, -.03); ctx.pop_group_to_source(); ctx.paint_with_alpha(a)
    return g


def clock_min(ctx, lt, d):
    ctx.set_source_rgb(.10, .12, .2); ctx.paint(); glow(ctx, 540, 820, 650, (1, .85, .5), .25); ctx.arc(540, 820, 360, 0, 6.283); fs(ctx, (.98, .98, .95), 16)
    for k in range(12): a = k * math.pi / 6; ctx.move_to(540 + 300 * math.cos(a), 820 + 300 * math.sin(a)); ctx.line_to(540 + 335 * math.cos(a), 820 + 335 * math.sin(a)); st(ctx, (.15, .15, .2), 10)
    ctx.move_to(540, 820); ctx.line_to(420, 740); st(ctx, (.12, .12, .16), 18); ctx.move_to(540, 820); ctx.line_to(560, 590); st(ctx, (.12, .12, .16), 13)
    a = -math.pi / 2 + 6.283 * clamp(lt / max(d, .1)); ctx.move_to(540, 820); ctx.line_to(540 + 290 * math.cos(a), 820 + 290 * math.sin(a)); st(ctx, (.88, .16, .18), 8); ctx.arc(540, 820, 18, 0, 6.283); fs(ctx, (.88, .16, .18), 4)


def bus_out(x0=0.0, x1=0.0, weather=None):
    def g(ctx, lt, d):
        BG(ctx, "corner", 2); x = lerp(x0, x1, sm(lt / d)); ctx.save(); ctx.translate(500 + x, 1290 + 3 * math.sin(CUR["t"] * 14)); ctx.scale(1.25, 1.25)
        rrect(ctx, -400, -330, 790, 330, 40); fs(ctx, (.98, .76, .12), 8); ctx.rectangle(-400, -120, 790, 16); ctx.set_source_rgb(.1, .1, .12); ctx.fill()
        for k in range(5): rrect(ctx, -365 + k * 118, -285, 98, 110, 10); fs(ctx, (.72, .87, .96), 5)
        rrect(ctx, 240, -290, 110, 280, 8); fs(ctx, (.35, .45, .55), 6); text(ctx, "SCHOOL BUS", -100, -50, 50, col=(.1, .1, .12))
        for wx in (-240, 160): ctx.arc(wx, 5, 66, 0, 6.283); fs(ctx, (.12, .12, .14), 6); ctx.arc(wx, 5, 28, 0, 6.283); fs(ctx, (.6, .6, .64), 4)
        ctx.restore()
        if weather == "snow": snow(ctx, CUR["t"], 110, 3, 7, 230)
        if weather == "rain":
            overlay(ctx, (.1, .14, .25), .3); r = _R.Random(2)
            for i in range(110): xx = r.uniform(0, 1150); y = (r.uniform(0, 1950) + CUR["t"] * 1700) % 1950; ctx.move_to(xx, y); ctx.line_to(xx - 12, y + 60); st(ctx, (.8, .88, 1, ), 3)
    return g


def essay(ctx, lt, d, grade="F", note="Do better.", n=1, col=(.85, .1, .12)):
    ctx.set_source_rgb(.55, .40, .28); ctx.paint(); glow(ctx, 540, 850, 700, (1, .9, .7), .25)
    for i in range(n - 1, -1, -1): paper(ctx, 540 + i * 26, 850 - i * 20, 760, 1000, -.03 + i * .05, (1, 1, .97))
    ctx.save(); ctx.translate(540, 850); ctx.rotate(-.03); hand(ctx, "My Life", 0, -400, 60, (.15, .15, .25)); r = _R.Random(n)
    for k in range(13): ctx.rectangle(-320, -340 + k * 56, 560 + r.uniform(-90, 80), 9); ctx.set_source_rgba(.2, .25, .5, .45); ctx.fill()
    p = clamp((lt - .12) / .14)
    if p > 0: k = 2.6 - 1.6 * p; ctx.save(); ctx.translate(210, -250); ctx.rotate(.12); ctx.scale(k, k); ctx.arc(0, -62, 120, 0, 6.283); st(ctx, col, 12); text(ctx, grade, 0, 0, 170 if len(grade) == 1 else 120, col=col); ctx.restore()
    a = clamp((lt - .5) / .3)
    if a > 0 and note: ctx.push_group(); hand(ctx, note, 0, 210, 110, col, -.06); ctx.pop_group_to_source(); ctx.paint_with_alpha(a)
    ctx.restore()


def car_sleep(ctx, lt, d):
    BG(ctx, "street_night", 6); ctx.save(); ctx.translate(0, 60); car(ctx, 540, 1260, (.38, .46, .56), 2.3); ctx.restore()
    for x, ch, s in ((455, OWEN, .42), (645, MOMB3, .45)): draw_char(ctx, ch, dict(x=x, y=head_y(s, 865), s=s, mood=M("sad", lid=.9)), CUR["t"])
    glow(ctx, 540, 860, 300, (1, .8, .5), .2); label(ctx, lt, .3, "our home", 540, 560, 84, -.05, (1, .86, .15))


def pocket_env(ctx, lt, d):
    ctx.set_source_rgb(.48, .42, .34); ctx.paint()
    for y in range(-100, 1950, 46): ctx.move_to(0, y); ctx.line_to(1080, y + 70); st(ctx, (.43, .37, .30), 5)
    rrect(ctx, 170, 960, 740, 1100, 40); fs(ctx, (.52, .46, .37), 10); u = sm(clamp(lt / .8)); ctx.save(); ctx.rectangle(0, 0, 1080, 970); ctx.clip()
    ctx.save(); ctx.translate(540, 1130 - 430 * u); ctx.rotate(-.05); ctx.rectangle(-300, -200, 600, 520); fs(ctx, (.97, .95, .88), 6); hand(ctx, "New coat", 0, -20, 104); ctx.restore(); ctx.restore()


def receipts(ctx, lt, d):
    ctx.set_source_rgb(.30, .26, .36); ctx.paint(); glow(ctx, 540, 850, 700, (1, .88, .65), .3)
    its = (("sneakers", "$64", 300, 560, -.12), ("school trip", "$90", 760, 610, .1), ("phone", "$180", 320, 1000, .07), ("birthday", "$75", 760, 1050, -.08)); w = ("sneakers", "trip", "phone", "birthday")
    for k, (n, pr, x, y, r) in enumerate(its):
        p = back_out(clamp((CUR["t"] - WT("h", w[k]) + .1) / .25))
        if p <= 0: continue
        ctx.save(); ctx.translate(x, y); ctx.rotate(r); ctx.scale(p, p); ctx.rectangle(-195, -190, 390, 380); fs(ctx, (1, 1, .98), 5); text(ctx, "RECEIPT", 0, -125, 38, col=(.5, .5, .55)); text(ctx, n, 0, -20, 56, col=(.15, .15, .22)); text(ctx, pr, 0, 100, 84, col=(.75, .15, .15)); ctx.restore()


def gift_box(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s); c.rectangle(-150, -100, 300, 220); fs(c, (.95, .92, .86), 7); c.rectangle(-170, -140, 340, 60); fs(c, (.95, .92, .86), 7); c.rectangle(-22, -140, 44, 260); fs(c, (.85, .2, .25), 5)
    for sx in (-1, 1): c.move_to(0, -140); c.curve_to(sx * 110, -240, sx * 120, -130, 0, -140); fs(c, (.85, .2, .25), 5)
    c.restore()


def tape(P_s=2.7): return lambda c, lt, d, *a: None
