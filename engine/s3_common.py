# Shared cast / sets / props for the Dec-14 batch (bleachers, midnight drive, birthday envelopes). Pure vector.
exec(open(f"{HERE}/nl_common.py").read())   # brings msj_common + hand()/paper()/clock2 etc.
import random as _R

# ---------------- cast
ZOE = dict(skin=(0.72, 0.52, 0.38), hair=(0.10, 0.07, 0.06), hairstyle="curly", outfit="hoodie", top=(0.15, 0.62, 0.38), seed=501, blush=True, pants=(0.95, 0.95, 0.95))
ANNIE = dict(skin=(0.74, 0.54, 0.40), hair=(0.12, 0.08, 0.06), hairstyle="long", outfit="cardigan", top=(0.30, 0.45, 0.78), seed=502, blush=True, no_lanyard=True, no_badge=True)
GRAZ = dict(GRANDPA, skin=(0.74, 0.54, 0.40), hair=(0.82, 0.82, 0.84), top=(0.82, 0.16, 0.16), seed=503)
GRAZ_Y = dict(GRAZ, hair=(0.15, 0.10, 0.08))
LITTLE = dict(ANNIE, hairstyle="curly", outfit="hoodie", top=(0.98, 0.6, 0.7), seed=504)
MIA = dict(skin=(0.98, 0.86, 0.77), hair=(0.92, 0.78, 0.45), hairstyle="long", outfit="hoodie", top=(0.55, 0.40, 0.80), seed=511, blush=True, pants=(0.25, 0.28, 0.4))
DADM = dict(skin=(0.96, 0.82, 0.70), hair=(0.38, 0.26, 0.16), hairstyle="crew", outfit="sweater", top=(0.20, 0.30, 0.50), seed=512, pants=(0.3, 0.3, 0.35))
RAY = dict(DADM, hair=(0.42, 0.36, 0.30), hairstyle="curly", beard=True, top=(0.40, 0.42, 0.28), skin=(0.90, 0.74, 0.62), seed=513)
MOMM = dict(skin=(0.97, 0.84, 0.74), hair=(0.10, 0.08, 0.07), hairstyle="bun", outfit="cardigan", top=(0.85, 0.45, 0.40), seed=514, blush=True, no_lanyard=True, no_badge=True)
NORA = dict(skin=(0.93, 0.76, 0.62), hair=(0.25, 0.15, 0.09), hairstyle="bob", outfit="hoodie", top=(0.98, 0.72, 0.80), seed=521, blush=True, freckles=True, pants=(0.98, 0.72, 0.80))
NORA6 = dict(NORA, seed=522)
MOMB3 = dict(skin=(0.93, 0.76, 0.62), hair=(0.30, 0.18, 0.10), hairstyle="long", outfit="cardigan", top=(0.55, 0.40, 0.65), seed=523, blush=True, no_lanyard=True, no_badge=True)
HALE = dict(GRANDPA, skin=(0.95, 0.80, 0.70), hair=(0.88, 0.88, 0.90), outfit="cardigan", top=(0.45, 0.35, 0.25), seed=524, no_lanyard=True, no_badge=True)
G = dict(glasses=True)


def sky_day(ctx, top=(0.45, 0.70, 0.98), bot=(0.85, 0.93, 1.0), h=1920):
    g = cairo.LinearGradient(0, 0, 0, h); g.add_color_stop_rgb(0, *top); g.add_color_stop_rgb(1, *bot); ctx.set_source(g); ctx.paint()


def cloud(ctx, x, y, s):
    for dx, dy, r in ((0, 0, 60), (55, -20, 50), (100, 5, 45), (-50, 10, 40)):
        ctx.arc(x + dx * s, y + dy * s, r * s, 0, 6.283)
    ctx.set_source_rgba(1, 1, 1, 0.9); ctx.fill()


# ---------------- sets
def field(ctx):
    sky_day(ctx); cloud(ctx, 220, 300, 1.2); cloud(ctx, 800, 420, 1.0)
    ctx.rectangle(0, 760, 1080, 1160); ctx.set_source_rgb(0.30, 0.68, 0.32); ctx.fill()
    for k in range(8):
        y0 = 760 + (k / 8) ** 1.6 * 1160; y1 = 760 + ((k + 1) / 8) ** 1.6 * 1160
        if k % 2: ctx.rectangle(0, y0, 1080, y1 - y0); ctx.set_source_rgb(0.34, 0.74, 0.36); ctx.fill()
    ctx.rectangle(330, 600, 420, 170); st(ctx, (1, 1, 1), 14)
    for x in range(345, 750, 30): ctx.move_to(x, 610); ctx.line_to(x, 765); st(ctx, (1, 1, 1, ), 2)
    poly(ctx, [(200, 1920), (880, 1920), (620, 900), (460, 900)]); ctx.set_source_rgba(1, 1, 1, 0.0); ctx.fill()
    ctx.move_to(-100, 1250); ctx.line_to(1180, 1250); st(ctx, (1, 1, 1), 10)
    ctx.save(); ctx.translate(540, 1250); ctx.scale(1, 0.25); ctx.arc(0, 0, 300, 0, 6.283); ctx.restore(); st(ctx, (1, 1, 1), 10)


def bleachers(ctx):
    sky_day(ctx); cloud(ctx, 260, 250, 1.1)
    for i in range(7):
        y = 560 + i * 170
        ctx.rectangle(-20, y, 1120, 34); fs(ctx, (0.78, 0.80, 0.84), 5)
        ctx.rectangle(-20, y + 34, 1120, 136); ctx.set_source_rgb(0.42, 0.45, 0.52); ctx.fill()
    for x in (100, 540, 980): ctx.rectangle(x - 10, 560, 20, 1360); ctx.set_source_rgba(0, 0, 0, 0.2); ctx.fill()


def BENCH(y=1290):
    def f(c, lt, d):
        c.rectangle(-20, y, 1120, 40); fs(c, (0.78, 0.80, 0.84), 6)
        c.rectangle(-20, y + 40, 1120, 700); c.set_source_rgb(0.42, 0.45, 0.52); c.fill()
    return f


def lot(ctx):
    sky_day(ctx, (0.55, 0.75, 0.98))
    ctx.rectangle(0, 900, 1080, 120); ctx.set_source_rgb(0.30, 0.65, 0.32); ctx.fill()
    for x in range(0, 1080, 40): ctx.move_to(x, 820); ctx.line_to(x, 1000); st(ctx, (0.6, 0.6, 0.62), 4)
    ctx.move_to(0, 830); ctx.line_to(1080, 830); st(ctx, (0.6, 0.6, 0.62), 6)
    ctx.rectangle(0, 1000, 1080, 920); ctx.set_source_rgb(0.38, 0.39, 0.42); ctx.fill()
    for x in range(-60, 1100, 260): ctx.move_to(x, 1000); ctx.line_to(x - 120, 1920); st(ctx, (0.95, 0.95, 0.9), 10)
    car(ctx, 220, 1000, (0.85, 0.25, 0.2)); car(ctx, 880, 1000, (0.3, 0.5, 0.8))


def car(ctx, x, y, col, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -200, -150, 400, 150, 40); fs(ctx, col, 6)
    poly(ctx, [(-120, -150), (-70, -250), (90, -250), (140, -150)]); fs(ctx, col, 6)
    poly(ctx, [(-95, -155), (-60, -230), (5, -230), (5, -155)]); fs(ctx, (0.75, 0.88, 0.98), 4)
    poly(ctx, [(25, -155), (25, -230), (80, -230), (115, -155)]); fs(ctx, (0.75, 0.88, 0.98), 4)
    for wx in (-120, 120): ctx.arc(wx, 0, 50, 0, 6.283); fs(ctx, (0.12, 0.12, 0.14), 6)
    ctx.restore()


def under_bridge(ctx):
    ctx.set_source_rgb(0.04, 0.05, 0.10); ctx.paint()
    ctx.rectangle(0, 1450, 1080, 470); ctx.set_source_rgb(0.08, 0.12, 0.20); ctx.fill()
    for k in range(6): ctx.move_to(0, 1500 + k * 70); ctx.line_to(1080, 1500 + k * 70); st(ctx, (0.15, 0.22, 0.35), 3)
    ctx.rectangle(0, 1150, 1080, 300); ctx.set_source_rgb(0.22, 0.20, 0.20); ctx.fill()
    ctx.move_to(-100, 0); ctx.line_to(-100, 700); ctx.curve_to(150, 250, 930, 250, 1180, 700); ctx.line_to(1180, 0); ctx.close_path(); fs(ctx, (0.30, 0.30, 0.34), 8)
    for x in range(40, 1080, 120): ctx.rectangle(x, 60, 70, 40); ctx.set_source_rgba(0, 0, 0, 0.2); ctx.fill()
    poly(ctx, [(640, 1160), (820, 860), (1000, 1160)]); fs(ctx, (0.35, 0.50, 0.40), 6)
    poly(ctx, [(800, 1160), (820, 960), (840, 1160)]); ctx.set_source_rgb(0.05, 0.05, 0.08); ctx.fill()
    fire_barrel(ctx, 230, 1180)


def fire_barrel(ctx, x, y):
    t = CUR["t"]
    glow(ctx, x, y - 160, 380 + 25 * math.sin(t * 9), (1, 0.55, 0.15), 0.55)
    ctx.rectangle(x - 80, y - 170, 160, 170); fs(ctx, (0.35, 0.30, 0.28), 6)
    for k in range(3):
        fx = x - 40 + k * 40; h = 90 + 30 * math.sin(t * 11 + k * 2)
        ctx.move_to(fx - 30, y - 170); ctx.curve_to(fx - 20, y - 170 - h * 0.6, fx, y - 170 - h, fx, y - 170 - h); ctx.curve_to(fx, y - 170 - h, fx + 20, y - 170 - h * 0.6, fx + 30, y - 170)
        ctx.set_source_rgb(1, 0.65 - k * 0.1, 0.15); ctx.fill()


def suburb(ctx, dawn=True):
    if dawn: sky_day(ctx, (0.30, 0.30, 0.55), (0.98, 0.70, 0.55), 1100)
    else: sky_day(ctx)
    for x, col in ((-80, (0.80, 0.70, 0.55)), (380, (0.70, 0.78, 0.85)), (840, (0.85, 0.80, 0.68))):
        ctx.rectangle(x, 650, 360, 420); fs(ctx, col, 6); poly(ctx, [(x - 30, 650), (x + 180, 470), (x + 390, 650)]); fs(ctx, (0.45, 0.28, 0.25), 6)
        ctx.rectangle(x + 140, 880, 80, 190); fs(ctx, (0.35, 0.25, 0.2), 5)
        ctx.rectangle(x + 40, 730, 80, 80); fs(ctx, (1, 0.9, 0.6) if dawn else (0.75, 0.88, 0.98), 4)
    ctx.rectangle(0, 1070, 1080, 250); ctx.set_source_rgb(0.40, 0.62, 0.35); ctx.fill()
    ctx.rectangle(0, 1320, 1080, 600); ctx.set_source_rgb(0.40, 0.40, 0.44); ctx.fill()
    ctx.rectangle(770, 1100, 22, 260); fs(ctx, (0.4, 0.3, 0.2), 4)
    rrect(ctx, 700, 1010, 170, 110, 40); fs(ctx, (0.25, 0.35, 0.60), 6)
    ctx.rectangle(860, 1010, 14, 60); ctx.set_source_rgb(0.9, 0.15, 0.15); ctx.fill()


def porch(ctx):
    sky_day(ctx, (0.35, 0.35, 0.60), (0.95, 0.75, 0.60))
    ctx.rectangle(60, 300, 960, 1300); fs(ctx, (0.78, 0.74, 0.66), 6)
    for y in range(340, 1600, 60): ctx.move_to(60, y); ctx.line_to(1020, y); st(ctx, (0.68, 0.64, 0.56), 3)
    rrect(ctx, 330, 560, 420, 1000, 12); fs(ctx, (0.20, 0.38, 0.30), 8)
    for (x, y) in ((380, 620), (560, 620), (380, 1080), (560, 1080)): rrect(ctx, x, y, 140, 380, 8); st(ctx, (0.14, 0.28, 0.22), 6)
    ctx.arc(690, 1080, 18, 0, 6.283); fs(ctx, (0.85, 0.75, 0.3), 4)
    rrect(ctx, 440, 420, 200, 90, 10); fs(ctx, (0.9, 0.85, 0.7), 5); text(ctx, "HALE", 540, 482, 50, col=(0.3, 0.2, 0.1))
    ctx.rectangle(0, 1560, 1080, 360); ctx.set_source_rgb(0.55, 0.42, 0.30); ctx.fill()


def party(ctx):
    BG(ctx, "living", 0)
    for i, (x, y, col) in enumerate(((150, 400, (0.95, 0.3, 0.35)), (300, 330, (0.3, 0.6, 0.95)), (820, 360, (1, 0.8, 0.2)), (950, 450, (0.5, 0.85, 0.4)))):
        yy = y + 10 * math.sin(CUR["t"] * 2 + i)
        ctx.save(); ctx.translate(x, yy); ctx.scale(1, 1.2); ctx.arc(0, 0, 60, 0, 6.283); ctx.restore(); fs(ctx, col, 5)
        ctx.move_to(x, yy + 72); ctx.curve_to(x - 20, yy + 150, x + 20, yy + 200, x, yy + 280); st(ctx, (0.3, 0.3, 0.3), 3)
    text(ctx, "HAPPY BIRTHDAY", 540, 400, 64, col=(1, 0.86, 0.2), stroke=8)


SETS.update({"field": field, "bleachers": bleachers, "lot": lot, "under_bridge": under_bridge, "suburb": suburb,
             "suburb_day": lambda c: suburb(c, False), "porch": porch, "party": party})


# ---------------- props
def sepia(ctx, x, y, w, h, a=0.55):
    ctx.save(); ctx.rectangle(x, y, w, h); ctx.clip()
    ctx.set_operator(cairo.OPERATOR_HSL_SATURATION); ctx.rectangle(x, y, w, h); ctx.set_source_rgb(0.5, 0.5, 0.5); ctx.fill()
    ctx.set_operator(cairo.OPERATOR_OVER); ctx.rectangle(x, y, w, h); ctx.set_source_rgba(0.75, 0.55, 0.30, a * 0.6); ctx.fill(); ctx.restore()


def old_photo(ctx, lt, d):
    ctx.set_source_rgb(0.42, 0.45, 0.52); ctx.paint()
    ctx.save(); ctx.translate(540, 940); ctx.rotate(-0.05)
    ctx.rectangle(-400, -520, 800, 1000); fs(ctx, (0.97, 0.95, 0.90), 6)
    ctx.save(); ctx.translate(-340, -460); ctx.rectangle(0, 0, 680, 780); ctx.clip(); ctx.scale(680 / 1080, 780 / 1300)
    field(ctx)
    draw_char(ctx, GRAZ_Y, dict(x=540, y=head_y(1.6, 820), s=1.6, mood=M("joy"), armL=("ang", -2.6, -2.9), armR=("ang", 2.6, 2.9)), CUR["t"])
    draw_char(ctx, LITTLE, dict(x=540, y=head_y(1.1, 380), s=1.1, mood=M("joy"), armL=("ang", -2.4, -2.9), armR=("ang", 2.4, 2.9)), CUR["t"])
    ctx.restore(); sepia(ctx, -340, -460, 680, 780)
    ctx.restore()


def photo_back(ctx, lt, d):
    ctx.set_source_rgb(0.42, 0.45, 0.52); ctx.paint()
    ctx.save(); ctx.translate(540, 940); ctx.rotate(0.04)
    ctx.rectangle(-400, -520, 800, 1000); fs(ctx, (0.93, 0.88, 0.76), 6); ctx.restore()
    for i, l in enumerate(("To my", "little Annie.", "Love, Dad")):
        a = clamp((lt - 0.1 - i * 0.5) / 0.3)
        if a > 0: ctx.push_group(); hand(ctx, l, 540, 800 + i * 140, 92, rot=0.04); ctx.pop_group_to_source(); ctx.paint_with_alpha(a)


def goal(ctx, lt, d):
    BG(ctx, "field", 3)
    p = clamp(lt / 0.5); x = 540 + 120 * math.sin(p * 3); y = 1500 - 820 * sm(p)
    if p < 1:
        ctx.arc(x, y, 70 - 30 * p, 0, 6.283); fs(ctx, (1, 1, 1), 6)
    speed_lines(ctx, lt, 540, 960, 0.3)
    pop_word(ctx, lt, 0.45, "GOAL!", 540, 1100, 200, col=(1, 0.86, 0.15), life=2.0)


def envelope(ctx, lt, d):
    ctx.set_source_rgb(0.95, 0.80, 0.85); ctx.paint(); glow(ctx, 540, 900, 700, (1, 1, 0.9), 0.4)
    ctx.save(); ctx.translate(540, 1050); ctx.rotate(-0.05)
    ctx.rectangle(-380, -230, 760, 460); fs(ctx, (0.98, 0.96, 0.92), 6)
    ctx.move_to(-380, -230); ctx.line_to(0, 40); ctx.line_to(380, -230); st(ctx, (0.75, 0.72, 0.68), 5)
    ctx.restore()
    u = sm(clamp((lt - 0.3) / 0.7))
    ctx.save(); ctx.translate(560, 980 - 380 * u); ctx.rotate(0.06)
    ctx.rectangle(-300, -130, 600, 260); fs(ctx, (0.45, 0.68, 0.45), 6); ctx.arc(0, 0, 80, 0, 6.283); st(ctx, (0.25, 0.45, 0.25), 6)
    text(ctx, "100", 0, 25, 70, col=(0.2, 0.4, 0.2)); text(ctx, "$", -220, 40, 90, col=(0.2, 0.4, 0.2)); ctx.restore()


def card_note(ctx, lt, d):
    note_big(ctx, lt, d, ("For the girl", "who saved me."), col=(0.98, 0.96, 0.92))
    for i in range(10):
        a = clamp((lt - 1.2 - i * 0.06) / 0.2)
        if a > 0: ctx.save(); ctx.translate(140 + (i % 5) * 200, 1560 + (i // 5) * 150); ctx.rotate(0.1 * math.sin(i)); ctx.rectangle(-80, -50, 160, 100); fs(ctx, (0.98, 0.96, 0.92), 4); ctx.restore()


def clipping(ctx, lt, d):
    ctx.set_source_rgb(0.30, 0.22, 0.18); ctx.paint()
    ctx.save(); ctx.translate(540, 940); ctx.rotate(-0.04)
    ctx.rectangle(-420, -620, 840, 1200); fs(ctx, (0.93, 0.89, 0.76), 5)
    text(ctx, "THE DAILY POST", 0, -530, 50, col=(0.2, 0.18, 0.15))
    ctx.move_to(-380, -490); ctx.line_to(380, -490); st(ctx, (0.2, 0.18, 0.15), 4)
    for i, l in enumerate(("GIRL, 6, CALLS 911", "SAVES NEIGHBOR")): text(ctx, l, 0, -400 + i * 80, 62, col=(0.12, 0.10, 0.08))
    ctx.save(); ctx.translate(-300, -250); ctx.rectangle(0, 0, 600, 520); ctx.clip(); ctx.scale(600 / 1080, 520 / 940)
    BG(ctx, "suburb_day", 0); draw_char(ctx, NORA6, dict(x=540, y=head_y(1.3, 520), s=1.3, mood=M("happy", smile=0.6), armR=("ik", 140, -110, -1)), CUR["t"])
    rrect(ctx, 640, 360, 60, 110, 10); ctx.set_source_rgb(0.1, 0.1, 0.12); ctx.fill()
    ctx.restore(); sepia(ctx, -300, -250, 600, 520, 0.4)
    for k in range(5): ctx.rectangle(-300, 320 + k * 46, 600 - (k % 2) * 120, 14); ctx.set_source_rgb(0.55, 0.52, 0.45); ctx.fill()
    ctx.restore()


def ice(ctx, lt, d):
    sky_day(ctx, (0.70, 0.78, 0.88), (0.90, 0.92, 0.96), 900)
    ctx.rectangle(0, 860, 1080, 1060); ctx.set_source_rgb(0.80, 0.90, 0.96); ctx.fill()
    for x in (60, 980): poly(ctx, [(x - 80, 860), (x, 600), (x + 80, 860)]); ctx.set_source_rgb(0.2, 0.35, 0.28); ctx.fill()
    p = clamp(lt / 0.4)
    r = _R.Random(5)
    for k in range(9):
        a = k / 9 * 6.283 + r.random() * 0.3; L = (160 + r.random() * 260) * p
        ctx.move_to(540, 1300); ctx.line_to(540 + math.cos(a) * L, 1300 + math.sin(a) * L * 0.4); st(ctx, (0.45, 0.6, 0.75), 5)
    if lt > 0.4:
        ctx.save(); ctx.translate(540, 1300); ctx.scale(1, 0.4); ctx.arc(0, 0, 230, 0, 6.283); ctx.restore(); ctx.set_source_rgb(0.10, 0.20, 0.35); ctx.fill()
        sink = clamp((lt - 0.4) / 1.5)
        ctx.save(); ctx.rectangle(0, 0, 1080, 1300); ctx.clip()
        draw_char(ctx, dict(DADM, hair=(0.38, 0.26, 0.16)), dict(x=540, y=head_y(0.9, 1180 + 80 * sink), s=0.9, mood=M("scared"), armL=("ang", -2.6, -3.0), armR=("ang", 2.6, 3.0)), CUR["t"])
        ctx.restore()
        pop_word(ctx, lt, 0.4, "CRACK!", 540, 700, 150, col=(1, 1, 1), life=1.2)


def key_prop(ctx, lt, d):
    ctx.set_source_rgb(0.35, 0.28, 0.40); ctx.paint(); glow(ctx, 540, 960, 600, (1, 0.85, 0.5), 0.45)
    p = back_out(clamp(lt / 0.4))
    ctx.save(); ctx.translate(540, 960); ctx.rotate(-0.5 + 0.05 * math.sin(lt * 2)); ctx.scale(p * 1.6, p * 1.6)
    ctx.arc(-150, 0, 90, 0, 6.283); ctx.arc_negative(-150, 0, 40, 6.283, 0); fs(ctx, (0.95, 0.78, 0.30), 5)
    ctx.rectangle(-65, -22, 280, 44); fs(ctx, (0.95, 0.78, 0.30), 5)
    for x in (140, 190): ctx.rectangle(x, 20, 30, 50); fs(ctx, (0.95, 0.78, 0.30), 4)
    ctx.restore()
    label(ctx, lt, 0.5, "spare room", 540, 600, 80, -0.05, (1, 1, 1))


def bag_food(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    poly(c, [(-70, -90), (70, -90), (85, 90), (-85, 90)]); fs(c, (0.78, 0.62, 0.42), 6)
    c.arc(-25, -100, 25, 0, 6.283); fs(c, (0.95, 0.4, 0.3), 4); c.rectangle(10, -140, 40, 60); fs(c, (0.95, 0.85, 0.5), 4)
    c.restore()


def cake(ctx, lt, d):
    BG(ctx, "party", 12)
    ctx.save(); ctx.translate(540, 1200)
    ctx.save(); ctx.scale(1, 0.25); ctx.arc(0, 0, 400, 0, 6.283); ctx.restore(); fs(ctx, (0.97, 0.97, 0.98), 6)
    ctx.rectangle(-300, -320, 600, 320); fs(ctx, (0.98, 0.75, 0.82), 6)
    ctx.save(); ctx.translate(0, -320); ctx.scale(1, 0.22); ctx.arc(0, 0, 300, 0, 6.283); ctx.restore(); fs(ctx, (1, 0.9, 0.93), 6)
    for i in range(6):
        x = -200 + i * 80; ctx.rectangle(x - 10, -460, 20, 120); fs(ctx, (0.5, 0.7, 1.0), 3)
        f = 1 + 0.15 * math.sin(lt * 14 + i); ctx.save(); ctx.translate(x, -480); ctx.scale(f, f); ctx.move_to(0, -40); ctx.curve_to(25, -10, 15, 15, 0, 15); ctx.curve_to(-15, 15, -25, -10, 0, -40); ctx.set_source_rgb(1, 0.8, 0.2); ctx.fill(); ctx.restore()
        glow(ctx, 540 + x, 1200 - 490, 80, (1, 0.8, 0.3), 0.4)
    ctx.restore()


def wallet(ctx, lt, d):
    BG(ctx, "porch", 10)
    p = clamp(lt / 0.35); y = 1200 + 500 * p * p
    ctx.save(); ctx.translate(540, y); ctx.rotate(0.3 * (1 - p))
    rrect(ctx, -170, -110, 340, 220, 20); fs(ctx, (0.40, 0.25, 0.15), 6); ctx.move_to(-170, -10); ctx.line_to(170, -10); st(ctx, (0.3, 0.18, 0.1), 4)
    ctx.restore()
    if p >= 1: pop_word(ctx, lt, 0.35, "thud", 540, 1450, 80, col=(1, 1, 1), life=0.8)


def SLAM(c, lt, d): pop_word(c, lt, 0.15, "SLAM!", 540, 760, 160, col=(1, 1, 1), life=1.2)


def big_clock(txt, col=(1, 0.2, 0.15)):
    def f(ctx, lt, d):
        ctx.set_source_rgb(0.05, 0.05, 0.08); ctx.paint()
        rrect(ctx, 140, 760, 800, 400, 40); fs(ctx, (0.12, 0.12, 0.15), 8)
        text(ctx, txt, 540, 1030, 200, col=col); glow(ctx, 540, 960, 500, col, 0.22)
    return f


def text_card(lines, bg=(0.08, 0.08, 0.12)):
    def f(ctx, lt, d):
        ctx.set_source_rgb(*bg); ctx.paint()
        for i, (s, size, col) in enumerate(lines):
            a = clamp((lt - i * 0.35) / 0.25)
            if a > 0: ctx.push_group(); text(ctx, s, 540, 900 + i * (size + 40), size, col=col); ctx.pop_group_to_source(); ctx.paint_with_alpha(a)
    return f


def ENDC(title, q, base):
    return END(title, [(q, 52, (1, 0.86, 0.15)), ("Follow Paper & Plot", 46, (1, 1, 1)), ("This story is fiction.", 34, (0.8, 0.8, 0.8))], END_T, base=base)


BLK = lambda c, lt, d: (rrect(c, 60, 1250, 960, 230, 30), fs(c, (0.62, 0.78, 0.90), 7))
LIGHT = None
