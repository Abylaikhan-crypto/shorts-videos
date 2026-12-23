# "Dad's Lunchbox Notes" — exec'd inside dna.py globals. Pure vector art.
exec(open(f"{HERE}/msj_common.py").read())   # reuse city/street/school/bucket helpers + SET()

AVA = dict(skin=(0.97, 0.84, 0.74), hair=(0.62, 0.28, 0.12), hairstyle="curly", outfit="hoodie", top=(0.98, 0.76, 0.28), seed=401, blush=True, freckles=True, pants=(0.25, 0.30, 0.45))
MOMN = dict(skin=(0.96, 0.82, 0.72), hair=(0.55, 0.40, 0.24), hairstyle="bob", outfit="cardigan", top=(0.40, 0.62, 0.48), seed=402, blush=True, no_lanyard=True, no_badge=True)
DADN = dict(skin=(0.95, 0.80, 0.68), hair=(0.40, 0.25, 0.14), hairstyle="crew", outfit="sweater", top=(0.75, 0.25, 0.22), seed=403, beard=True)
DADS = dict(DADN, skin=(0.92, 0.82, 0.76), hairstyle="none", beard=False, outfit="longsleeve", top=(0.70, 0.82, 0.92))   # sick: pale, no hair, gown
NURN = dict(NURSE, seed=404)
INK = (0.12, 0.22, 0.55)


def hand(ctx, s, x, y, size, col=INK, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    ctx.select_font_face("Poppins", cairo.FONT_SLANT_ITALIC, cairo.FONT_WEIGHT_NORMAL); ctx.set_font_size(size)
    e = ctx.text_extents(s); ctx.move_to(-e.width / 2 - e.x_bearing, 0); ctx.set_source_rgb(*col); ctx.show_text(s); ctx.restore()


def paper(ctx, x, y, w, h, rot=0.0, col=(1, 0.98, 0.86)):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    ctx.rectangle(-w / 2 + 8, -h / 2 + 10, w, h); ctx.set_source_rgba(0, 0, 0, 0.25); ctx.fill()
    ctx.rectangle(-w / 2, -h / 2, w, h); fs(ctx, col, 4)
    for yy in range(int(-h / 2 + 60), int(h / 2 - 20), 52): ctx.move_to(-w / 2 + 20, yy); ctx.line_to(w / 2 - 20, yy); ctx.set_source_rgba(0.5, 0.6, 0.9, 0.35); ctx.set_line_width(2); ctx.stroke()
    ctx.restore()


# ---------------------------------------------------------------- sets
def hosp_room(ctx):
    room(ctx, back=(220, 480, 640, 760), wall=(0.80, 0.88, 0.88), floor=(0.78, 0.80, 0.82), ceil=(0.92, 0.95, 0.95), plank=False)
    rrect(ctx, 600, 560, 230, 280, 8); fs(ctx, (0.55, 0.75, 0.95), 6); ctx.move_to(715, 560); ctx.line_to(715, 840); st(ctx, (1, 1, 1), 6)
    rrect(ctx, 260, 640, 180, 130, 10); fs(ctx, (0.15, 0.17, 0.2), 6)
    ctx.new_path()
    for i, x in enumerate(range(275, 426, 6)):
        ph = (x - 275) / 150; y = 705 - (40 if 0.45 < ph < 0.5 else 0); (ctx.line_to if i else ctx.move_to)(x, y)
    st(ctx, (0.3, 1, 0.5), 4)
    ctx.move_to(350, 770); ctx.line_to(350, 1240); st(ctx, (0.5, 0.52, 0.55), 10)
    # bed
    poly(ctx, [(120, 1180), (960, 1180), (1010, 1300), (70, 1300)]); fs(ctx, (0.95, 0.96, 0.98), 6)
    ctx.rectangle(70, 1300, 940, 110); fs(ctx, (0.62, 0.78, 0.90), 6)
    ctx.rectangle(60, 1000, 40, 420); fs(ctx, (0.6, 0.62, 0.66), 5); ctx.rectangle(980, 1060, 40, 360); fs(ctx, (0.6, 0.62, 0.66), 5)


def reception(ctx):
    room(ctx, back=(240, 520, 600, 640), wall=(0.88, 0.92, 0.94), floor=(0.82, 0.84, 0.86), ceil=(0.95, 0.97, 0.98), plank=False)
    text(ctx, "RIVERSIDE HOSPITAL", 540, 610, 50, col=(0.15, 0.4, 0.55))
    ctx.move_to(540, 650); ctx.line_to(540, 720); ctx.move_to(505, 685); ctx.line_to(575, 685); st(ctx, (0.85, 0.2, 0.25), 18)
    rrect(ctx, 260, 760, 170, 220, 10); fs(ctx, (0.75, 0.88, 0.85), 5)
    rrect(ctx, 650, 760, 170, 220, 10); fs(ctx, (0.75, 0.88, 0.85), 5)


def DESKF(c, lt, d):
    c.rectangle(-20, 1330, 1120, 120); fs(c, (0.88, 0.90, 0.92), 8)
    c.rectangle(-20, 1450, 1120, 520); fs(c, (0.35, 0.55, 0.62), 8)


def door214(ctx):
    room(ctx, back=(160, 360, 760, 1100), wall=(0.80, 0.86, 0.86), floor=(0.80, 0.82, 0.84), ceil=(0.95, 0.96, 0.97), plank=False)
    rrect(ctx, 300, 520, 480, 940, 10); fs(ctx, (0.62, 0.72, 0.80), 8)
    rrect(ctx, 400, 600, 280, 260, 8); fs(ctx, (0.75, 0.88, 0.95), 5)
    rrect(ctx, 430, 420, 220, 80, 10); fs(ctx, (1, 1, 1), 5); text(ctx, "214", 540, 478, 54, col=(0.15, 0.3, 0.45))
    rrect(ctx, 680, 1000, 90, 34, 14); fs(ctx, (0.75, 0.75, 0.78), 5)


def bus_int(ctx):
    ctx.set_source_rgb(0.12, 0.13, 0.18); ctx.paint()
    ctx.save(); ctx.rectangle(80, 380, 920, 640); ctx.clip()
    g = cairo.LinearGradient(0, 380, 0, 1020); g.add_color_stop_rgb(0, 0.95, 0.65, 0.45); g.add_color_stop_rgb(1, 0.55, 0.45, 0.65); ctx.set_source(g); ctx.paint()
    ctx.translate(-(CUR["t"] * 260) % 600, 0)
    for k in range(3): ctx.save(); ctx.translate(k * 600, 0); city(ctx, 1020, 21 + k, 0.15); ctx.restore()
    ctx.restore()
    rrect(ctx, 80, 380, 920, 640, 20); st(ctx, (0.55, 0.58, 0.62), 22)
    ctx.move_to(540, 380); ctx.line_to(540, 1020); st(ctx, (0.55, 0.58, 0.62), 16)
    ctx.rectangle(0, 1020, 1080, 900); ctx.set_source_rgb(0.30, 0.32, 0.38); ctx.fill()
    ctx.move_to(0, 300); ctx.line_to(1080, 300); st(ctx, (0.75, 0.75, 0.78), 14)


SETS.update({"hosp_room": hosp_room, "reception": reception, "door214": door214, "bus_int": bus_int})


# ---------------------------------------------------------------- props
def lunchbox(ctx, lt, d):
    ctx.set_source_rgb(0.86, 0.80, 0.70); ctx.paint(); glow(ctx, 540, 900, 700, (1, 0.95, 0.8), 0.3)
    rrect(ctx, 140, 700, 800, 620, 50); fs(ctx, (0.30, 0.55, 0.85), 8)
    rrect(ctx, 180, 740, 720, 540, 36); fs(ctx, (0.85, 0.92, 1.0), 5)
    ctx.arc(330, 1080, 110, 0, 6.283); fs(ctx, (0.85, 0.15, 0.18), 6); ctx.move_to(330, 975); ctx.line_to(345, 930); st(ctx, (0.35, 0.22, 0.1), 10)
    rrect(ctx, 480, 960, 360, 260, 20); fs(ctx, (0.95, 0.85, 0.55), 6)
    up = sm(clamp((lt - 0.4) / 0.8))
    ctx.save(); ctx.translate(560, 820 - 260 * up); ctx.rotate(-0.08 + 0.05 * up)
    paper(ctx, 0, 0, 420, 240, 0)
    hand(ctx, "Love, Dad", 0, 20, 64); ctx.restore()


def note_big(ctx, lt, d, lines=("Proud of you,", "kiddo!", "Eat your apple.", "Love, Dad"), head=None, col=(1, 0.98, 0.86)):
    ctx.set_source_rgb(0.30, 0.38, 0.55); ctx.paint(); glow(ctx, 540, 900, 700, (1, 0.95, 0.85), 0.3)
    paper(ctx, 540, 920, 820, 900, -0.03, col)
    if head: text(ctx, head, 540, 560, 60, col=(0.75, 0.15, 0.15))
    for i, l in enumerate(lines):
        a = clamp((lt - 0.15 - i * 0.45) / 0.3)
        if a <= 0: continue
        ctx.push_group(); hand(ctx, l, 540, 680 + i * 130, 82, rot=-0.03); ctx.pop_group_to_source(); ctx.paint_with_alpha(a)
    if lines[-1].startswith("Love"):
        ctx.save(); ctx.translate(800, 1230); ctx.scale(0.5, 0.5); ctx.move_to(0, 60); ctx.curve_to(-140, -30, -90, -140, 0, -80); ctx.curve_to(90, -140, 140, -30, 0, 60); fs(ctx, (0.9, 0.2, 0.3), 4); ctx.restore()


def grad_note(ctx, lt, d):
    note_big(ctx, lt, d, ("Happy", "graduation day.", "I'm sorry I", "couldn't be there."), head="DAY 3,650", col=(0.98, 0.95, 0.88))


def oil_rig(ctx, lt, d):
    g = cairo.LinearGradient(0, 0, 0, 1920); g.add_color_stop_rgb(0, 0.55, 0.72, 0.90); g.add_color_stop_rgb(0.6, 0.85, 0.90, 0.95); ctx.set_source(g); ctx.paint()
    ctx.rectangle(0, 1200, 1080, 720); ctx.set_source_rgb(0.15, 0.35, 0.55); ctx.fill()
    for k in range(8):
        y = 1260 + k * 80; x0 = -(lt * 60 + k * 90) % 200
        for x in range(int(x0) - 200, 1200, 200): ctx.move_to(x, y); ctx.curve_to(x + 50, y - 20, x + 100, y + 20, x + 150, y); st(ctx, (0.6, 0.8, 0.95), 4)
    for x in (300, 780): ctx.rectangle(x - 25, 900, 50, 500); fs(ctx, (0.85, 0.55, 0.2), 6)
    ctx.rectangle(220, 850, 640, 90); fs(ctx, (0.35, 0.38, 0.42), 6); ctx.rectangle(260, 700, 300, 150); fs(ctx, (0.9, 0.9, 0.92), 6)
    poly(ctx, [(640, 850), (720, 380), (800, 850)]); st(ctx, (0.85, 0.2, 0.2), 12)
    for y in range(460, 850, 70): ctx.move_to(720 - (y - 380) * 0.17, y); ctx.line_to(720 + (y - 380) * 0.17, y + 50); st(ctx, (0.85, 0.2, 0.2), 6)
    rrect(ctx, 160, 300, 760, 260, 130); ctx.set_source_rgba(1, 1, 1, 0.92); ctx.fill()
    text(ctx, "NO SIGNAL", 540, 455, 76, col=(0.8, 0.15, 0.15))


def note_box(ctx, lt, d, future=False):
    ctx.set_source_rgb(0.10, 0.10, 0.16); ctx.paint(); glow(ctx, 540, 1000, 600, (1, 0.85, 0.5), 0.45)
    poly(ctx, [(170, 1000), (910, 1000), (980, 1650), (100, 1650)]); fs(ctx, (0.72, 0.52, 0.32), 7)
    import random as R_; r = R_.Random(7)
    for i in range(14):
        x = 230 + r.random() * 620; y = 980 - r.random() * 60 - (i % 3) * 25
        ctx.save(); ctx.translate(x, y); ctx.rotate(r.uniform(-0.3, 0.3)); ctx.rectangle(-110, -150, 220, 170); fs(ctx, (1, 0.98, 0.86), 3)
        hand(ctx, "Dad", 0, -70, 34); ctx.restore()
    poly(ctx, [(100, 1650), (980, 1650), (1000, 1720), (80, 1720)]); fs(ctx, (0.55, 0.38, 0.22), 6)
    if future:
        for i, (s, x, y, rot) in enumerate((("DAY 1,000", 330, 640, -0.12), ("DAY 2,000", 740, 520, 0.1), ("DAY 3,000", 520, 360, -0.05))):
            p = back_out(clamp((lt - i * 0.5) / 0.3))
            if p <= 0: continue
            ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(p, p); paper(ctx, 0, 0, 360, 200, 0); text(ctx, s, 0, 25, 58, col=(0.75, 0.15, 0.15)); ctx.restore()


def bracelet(ctx, lt, d):
    ctx.set_source_rgb(0.72, 0.52, 0.32); ctx.paint(); glow(ctx, 540, 960, 700, (1, 0.9, 0.7), 0.3)
    ctx.save(); ctx.translate(540, 900); ctx.rotate(-0.08)
    ctx.save(); ctx.scale(1, 0.45); ctx.arc(0, 0, 420, 0, 6.283); ctx.restore(); st(ctx, (0.95, 0.95, 0.97), 60)
    rrect(ctx, -330, -120, 660, 240, 26); fs(ctx, (1, 1, 1), 6)
    text(ctx, "RIVERSIDE HOSPITAL", 0, -50, 38, col=(0.15, 0.4, 0.55))
    text(ctx, "DANIEL BROOKS", 0, 20, 52, col=(0.15, 0.15, 0.2))
    text(ctx, "ROOM 214", 0, 85, 44, col=(0.8, 0.15, 0.15))
    ctx.restore()


def handle_cu(ctx, lt, d):
    BG(ctx, "door214", 8)
    ctx.save(); ctx.translate(560, 1000); ctx.scale(2.6, 2.6)
    rrect(ctx, -40, -20, 200, 50, 22); fs(ctx, (0.75, 0.75, 0.78), 4)
    ctx.restore()
    p = sm(clamp(lt / 0.8))
    ctx.save(); ctx.translate(980 - 260 * p, 1040)
    ctx.rectangle(0, -60, 500, 140); fs(ctx, AVA["top"], 6)
    rrect(ctx, -150, -70, 180, 150, 60); fs(ctx, AVA["skin"], 6)
    ctx.restore()
    glow(ctx, 540, 1000, 300 + 30 * math.sin(lt * 6), (1, 0.9, 0.7), 0.15)


def notes_rain(ctx, lt, d):
    BG(ctx, "hosp_room", 10); overlay(ctx, (0.05, 0.05, 0.1), 0.3)
    import random as R_; r = R_.Random(11)
    for i in range(26):
        x = r.random() * 1080; sp = 250 + r.random() * 300; y = (r.random() * 2200 + lt * sp) % 2200 - 200
        ctx.save(); ctx.translate(x, y); ctx.rotate(math.sin(lt * 2 + i) * 0.4); ctx.rectangle(-80, -55, 160, 110); fs(ctx, (1, 0.98, 0.86), 3)
        hand(ctx, "Dad", 0, 10, 30); ctx.restore()
    label(ctx, lt, 0.3, "10 YEARS of notes", 540, 960, 88, -0.05, (1, 0.86, 0.15))


def morning_note(ctx, lt, d):
    BG(ctx, "kitchen", 3); overlay(ctx, (1, 0.9, 0.7), 0.12)
    draw_char(ctx, DADN, dict(x=540, y=head_y(1.5, 880), s=1.5, mood=M("happy", smile=0.8), lookY=0.6, armR=("ik", 120, 330, -1)), CUR["t"])
    ctx.rectangle(-20, 1350, 1120, 600); fs(ctx, (0.62, 0.42, 0.26), 8)
    paper(ctx, 560, 1300, 300, 170, -0.06)
    hand(ctx, "Love, Dad", 560, 1320, 46, rot=-0.06)
    label(ctx, lt, 0.4, "every morning", 540, 520, 80, -0.05, (1, 0.86, 0.15))


LIGHT = None
