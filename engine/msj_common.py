# "Mom's Secret Job" — exec'd inside dna.py globals. Pure vector art: no AI images anywhere.
import random as _rnd

LILY = dict(skin=(0.86, 0.68, 0.55), hair=(0.16, 0.10, 0.07), hairstyle="long", outfit="hoodie", top=(0.48, 0.36, 0.72), seed=301, blush=True, pants=(0.25, 0.28, 0.40))
MOMB = dict(skin=(0.86, 0.68, 0.55), hair=(0.16, 0.10, 0.07), hairstyle="bun", outfit="cardigan", top=(0.92, 0.90, 0.95), no_lanyard=True, seed=302, blush=True)
MOMC = dict(MOMB, outfit="longsleeve", top=(0.30, 0.60, 0.62))              # cleaning smock
CHLOE = dict(skin=(0.98, 0.87, 0.78), hair=(0.96, 0.82, 0.42), hairstyle="long", outfit="hoodie", top=(0.96, 0.55, 0.72), seed=303, blush=True, pants=(0.85, 0.85, 0.9))
VANCE = dict(skin=(0.95, 0.80, 0.68), hair=(0.22, 0.18, 0.16), hairstyle="crew", outfit="suit", top=(0.20, 0.22, 0.28), seed=304)
COLS_EXTRA = {"N": (1, 1, 1), "LIL": (1, 1, 1), "MOM": (0.55, 0.9, 0.95), "CHL": (1, 0.6, 0.8), "VAN": (1, 0.4, 0.35)}


def _stars(ctx, n=80, seed=3):
    r = _rnd.Random(seed)
    for i in range(n):
        ctx.arc(r.random() * 1080, r.random() * 900, 1.5 + 2 * r.random(), 0, 6.283); ctx.set_source_rgba(1, 1, 1, 0.4 + 0.5 * r.random()); ctx.fill()


def city(ctx, y0=900, seed=5, lit=0.25):
    r = _rnd.Random(seed); x = -60
    while x < 1140:
        w = 80 + r.random() * 140; h = 200 + r.random() * 500
        ctx.rectangle(x, y0 - h, w, h + 600); ctx.set_source_rgb(0.07, 0.08, 0.14); ctx.fill()
        for wy in range(int(y0 - h) + 20, y0 + 300, 34):
            for wx in range(int(x) + 12, int(x + w) - 14, 26):
                if r.random() < lit: ctx.rectangle(wx, wy, 12, 16); ctx.set_source_rgba(1, 0.85, 0.5, 0.8); ctx.fill()
        x += w + 8


def office_night(ctx):
    room(ctx, back=(170, 470, 740, 760), wall=(0.10, 0.12, 0.22), floor=(0.30, 0.31, 0.36), ceil=(0.07, 0.08, 0.14), plank=False)
    ctx.save(); ctx.rectangle(190, 500, 700, 560); ctx.clip()
    g = cairo.LinearGradient(0, 500, 0, 1060); g.add_color_stop_rgb(0, 0.05, 0.06, 0.15); g.add_color_stop_rgb(1, 0.15, 0.12, 0.25); ctx.set_source(g); ctx.paint()
    _stars(ctx, 40, 9); city(ctx, 1060, 7, 0.3); ctx.restore()
    for x in (190, 365, 540, 715, 890): ctx.rectangle(x - 6, 500, 12, 560); ctx.set_source_rgb(0.25, 0.27, 0.33); ctx.fill()
    ctx.rectangle(190, 775, 700, 10); ctx.set_source_rgb(0.25, 0.27, 0.33); ctx.fill()
    for i in range(3):   # ceiling light strips
        y = 330 - i * 140; w = 260 + i * 160
        ctx.rectangle(540 - w / 2, y, w, 26); ctx.set_source_rgb(0.9, 0.95, 1.0); ctx.fill()
    for side in (-1, 1):  # desks
        x0 = 540 + side * 470
        poly(ctx, [(x0 - 230, 1230), (x0 + 230, 1230), (x0 + 260, 1330), (x0 - 260, 1330)]); fs(ctx, (0.35, 0.28, 0.24), 6)
        ctx.rectangle(x0 - 230, 1330, 460, 260); fs(ctx, (0.28, 0.22, 0.19), 6)
        rrect(ctx, x0 - 120, 1050, 240, 160, 10); fs(ctx, (0.12, 0.13, 0.16), 6)
        ctx.rectangle(x0 - 12, 1210, 24, 25); ctx.set_source_rgb(0.12, 0.13, 0.16); ctx.fill()


def tower_ext(ctx):
    g = cairo.LinearGradient(0, 0, 0, 1920); g.add_color_stop_rgb(0, 0.03, 0.04, 0.12); g.add_color_stop_rgb(1, 0.18, 0.12, 0.28); ctx.set_source(g); ctx.paint()
    _stars(ctx, 120, 4); city(ctx, 1500, 11, 0.06)
    ctx.rectangle(300, 260, 480, 1700); fs(ctx, (0.10, 0.12, 0.20), 8)
    for r_ in range(22):
        for c in range(6):
            x = 330 + c * 75; y = 330 + r_ * 70
            lit = (r_ == 9 and c == 3)
            ctx.rectangle(x, y, 50, 44); ctx.set_source_rgb(*((1, 0.86, 0.45) if lit else (0.16, 0.19, 0.30))); ctx.fill()
    glow(ctx, 330 + 3 * 75 + 25, 330 + 9 * 70 + 22, 140, (1, 0.85, 0.4), 0.6)
    text(ctx, "VANCE", 540, 220, 110, col=(1, 0.84, 0.35), stroke=10)


def school_hall(ctx):
    room(ctx, back=(300, 560, 480, 560), wall=(0.88, 0.89, 0.92), floor=(0.82, 0.80, 0.74), ceil=(0.94, 0.94, 0.96), plank=False)
    for side, x0 in ((-1, -400), (1, 780)):
        for k in range(9):
            f0, f1 = k / 9, (k + 1) / 9
            if side < 0: xa, xb = -400 + f0 * 700, -400 + f1 * 700
            else: xa, xb = 780 + f0 * 700, 780 + f1 * 700
            ta = 560 - (560 - (-400)) * (1 - (xa + 400) / 700) * 0.0
            ctx.rectangle(xa + 4, 620 + (0 if side < 0 else 0), xb - xa - 8, 900); fs(ctx, (0.25, 0.45, 0.78), 4)
            ctx.rectangle(xa + 14, 700, 30, 8); ctx.set_source_rgb(0.15, 0.25, 0.45); ctx.fill()
    for x in range(330, 760, 60): ctx.rectangle(x, 640, 46, 420); fs(ctx, (0.30, 0.52, 0.85), 3)
    text(ctx, "MAPLE HIGH", 540, 600, 40, col=(0.75, 0.15, 0.15), stroke=6)


def elevator(ctx):
    room(ctx, back=(270, 470, 540, 900), wall=(0.62, 0.64, 0.68), floor=(0.20, 0.20, 0.22), ceil=(0.80, 0.82, 0.86), plank=False)
    for x in range(290, 800, 36): ctx.move_to(x, 470); ctx.line_to(x, 1370); ctx.set_source_rgba(1, 1, 1, 0.12); ctx.set_line_width(3); ctx.stroke()
    rrect(ctx, 830, 760, 110, 300, 12); fs(ctx, (0.45, 0.47, 0.5), 5)
    for i in range(5): ctx.arc(885, 800 + i * 55, 16, 0, 6.283); ctx.set_source_rgb(*((1, 0.8, 0.3) if i == 4 else (0.85, 0.85, 0.88))); ctx.fill()
    rrect(ctx, 430, 400, 220, 60, 10); fs(ctx, (0.1, 0.1, 0.12), 4); text(ctx, "10", 540, 445, 40, col=(1, 0.3, 0.25))


def street_night(ctx):
    g = cairo.LinearGradient(0, 0, 0, 1100); g.add_color_stop_rgb(0, 0.04, 0.05, 0.14); g.add_color_stop_rgb(1, 0.20, 0.15, 0.30); ctx.set_source(g); ctx.paint()
    _stars(ctx, 60, 8); city(ctx, 1050, 3, 0.12)
    poly(ctx, [(-200, 2000), (1280, 2000), (620, 1050), (460, 1050)]); ctx.set_source_rgb(0.15, 0.15, 0.18); ctx.fill()
    ctx.rectangle(-200, 1050, 1480, 20); ctx.set_source_rgb(0.25, 0.25, 0.3); ctx.fill()
    for k in range(6):
        f = (k / 6) ** 1.7; y = 1060 + f * 900; w = 6 + 40 * f
        ctx.rectangle(540 - w / 2, y, w, 18 + 60 * f); ctx.set_source_rgb(0.95, 0.85, 0.4); ctx.fill()
    for x in (150, 930):
        ctx.rectangle(x - 8, 700, 16, 400); ctx.set_source_rgb(0.2, 0.2, 0.25); ctx.fill(); glow(ctx, x, 700, 200, (1, 0.85, 0.5), 0.5)


def bank_front(ctx):
    g = cairo.LinearGradient(0, 0, 0, 1300); g.add_color_stop_rgb(0, 0.50, 0.75, 0.97); g.add_color_stop_rgb(1, 0.85, 0.93, 1.0); ctx.set_source(g); ctx.paint()
    ctx.rectangle(-100, 1450, 1300, 600); ctx.set_source_rgb(0.75, 0.75, 0.72); ctx.fill()
    poly(ctx, [(80, 640), (540, 420), (1000, 640)]); fs(ctx, (0.92, 0.90, 0.85), 6)
    ctx.rectangle(110, 640, 860, 90); fs(ctx, (0.90, 0.88, 0.82), 6); text(ctx, "CITY BANK", 540, 705, 64, col=(0.15, 0.3, 0.55))
    ctx.rectangle(130, 730, 820, 720); fs(ctx, (0.95, 0.93, 0.88), 6)
    for x in (200, 350, 730, 880): ctx.rectangle(x - 35, 760, 70, 690); fs(ctx, (1, 1, 1), 4)
    rrect(ctx, 460, 1100, 160, 350, 10); fs(ctx, (0.35, 0.55, 0.75), 5)


SETS.update({"office_night": office_night, "tower_ext": tower_ext, "school_hall": school_hall, "elevator": elevator,
             "street_night": street_night, "bank_front": bank_front})


def SET(bg, z=(1.0, 1.1), blur=0, cy=960, post=None, amp=0):
    return INS(lambda c, lt, d: None, bg=bg, blur=blur, z=z, cy=cy, post=post, amp=amp)


def mini_head(ctx, ch, x, y, s):
    draw_char(ctx, ch, dict(x=x, y=head_y(s, y), s=s, mood=M("happy")), CUR["t"])


# ---------------------------------------------------------------- props
def badge(ctx, lt, d, slide=False):
    ctx.set_source_rgb(0.33, 0.22, 0.15); ctx.paint(); glow(ctx, 540, 900, 700, (1, 0.85, 0.6), 0.25)
    for y in range(0, 1920, 90): ctx.move_to(0, y); ctx.line_to(1080, y + 30); ctx.set_source_rgba(0, 0, 0, 0.08); ctx.set_line_width(4); ctx.stroke()
    ox = 300 * (1 - sm(clamp(lt / 0.6))) if slide else 0
    ctx.save(); ctx.translate(540 + ox, 1000); ctx.rotate(-0.06)
    ctx.move_to(-60, -560); ctx.curve_to(-200, -300, -60, -420, -30, -330); ctx.move_to(60, -560); ctx.curve_to(200, -300, 60, -420, 30, -330)
    ctx.set_source_rgb(0.15, 0.35, 0.65); ctx.set_line_width(26); ctx.stroke()
    rrect(ctx, -270, -340, 540, 720, 30); fs(ctx, (0.97, 0.97, 0.98), 7)
    ctx.rectangle(-270, -340, 540, 130); ctx.set_source_rgb(0.12, 0.14, 0.22); ctx.fill()
    text(ctx, "VANCE TOWER", 0, -255, 56, col=(1, 0.84, 0.35))
    rrect(ctx, -110, -180, 220, 240, 14); fs(ctx, (0.85, 0.88, 0.92), 5)
    ctx.save(); ctx.rectangle(-110, -180, 220, 240); ctx.clip(); mini_head(ctx, MOMC, 0, -90, 0.62); ctx.restore()
    text(ctx, "NIGHT SHIFT", 0, 140, 52, col=(0.75, 0.15, 0.15))
    text(ctx, "CLEANING STAFF", 0, 215, 44, col=(0.2, 0.2, 0.28))
    rrect(ctx, -200, 270, 400, 60, 8); ctx.set_source_rgb(0.15, 0.15, 0.18); ctx.fill()
    ctx.restore()


def clock2(ctx, lt, d):
    ctx.set_source_rgb(0.05, 0.05, 0.08); ctx.paint()
    rrect(ctx, 140, 760, 800, 400, 40); fs(ctx, (0.12, 0.12, 0.15), 8)
    on = (int(lt * 2) % 2 == 0)
    text(ctx, "2:00" if on else "2 00", 540, 1030, 230, col=(1, 0.2, 0.15)); text(ctx, "AM", 820, 1110, 60, col=(1, 0.2, 0.15))
    glow(ctx, 540, 960, 500, (1, 0.2, 0.1), 0.25)


def empty_bed(ctx, lt, d):
    BG(ctx, "bedroom_night", 0); overlay(ctx, (0, 0, 0.1), 0.25)


def lux_phone(ctx, lt, d):
    ctx.set_source_rgb(0.95, 0.9, 0.95); ctx.paint(); glow(ctx, 540, 900, 700, (1, 0.9, 1), 0.5)
    ctx.save(); ctx.translate(540, 950); ctx.rotate(0.06 * math.sin(lt * 2))
    rrect(ctx, -200, -400, 400, 800, 60); fs(ctx, (0.85, 0.75, 0.9), 8)
    rrect(ctx, -175, -375, 350, 750, 45); g = cairo.LinearGradient(0, -375, 0, 375); g.add_color_stop_rgb(0, 0.9, 0.5, 0.8); g.add_color_stop_rgb(1, 0.4, 0.5, 0.95); ctx.set_source(g); ctx.fill()
    ctx.restore()
    for i in range(6):
        a = lt * 2 + i; x = 540 + 330 * math.cos(a); y = 950 + 420 * math.sin(a * 1.3)
        text(ctx, "*", x, y, 70, col=(1, 0.85, 0.3))
    p = back_out(clamp((lt - 0.3) / 0.3))
    ctx.save(); ctx.translate(800, 1400); ctx.rotate(-0.2); ctx.scale(p, p); rrect(ctx, -170, -60, 340, 120, 20); fs(ctx, (1, 1, 1), 6)
    text(ctx, "$1,499", 0, 25, 70, col=(0.75, 0.15, 0.15)); ctx.restore()


def pancakes(ctx, lt, d):
    BG(ctx, "kitchen", 16); overlay(ctx, (1, 0.9, 0.7), 0.15)
    ctx.arc(540, 1150, 360, 0, 6.283); fs(ctx, (0.97, 0.97, 0.98), 8)
    for i in range(5):
        ctx.save(); ctx.translate(540, 1170 - i * 55); ctx.scale(1, 0.3); ctx.arc(0, 0, 250, 0, 6.283); ctx.restore(); fs(ctx, (0.88, 0.62, 0.30), 6)
    ctx.rectangle(470, 900, 140, 50); fs(ctx, (1, 0.95, 0.6), 4)
    for k in range(3):
        y = 820 - (lt * 120 + k * 90) % 250; ctx.move_to(500 + k * 40, y); ctx.curve_to(470 + k * 40, y - 40, 530 + k * 40, y - 80, 500 + k * 40, y - 120)
        ctx.set_source_rgba(1, 1, 1, 0.4); ctx.set_line_width(10); ctx.stroke()


def bucket(ctx, x, y, s=1.0, tip=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(tip); ctx.scale(s, s)
    poly(ctx, [(-90, -110), (90, -110), (70, 110), (-70, 110)]); fs(ctx, (0.95, 0.75, 0.15), 7)
    ctx.move_to(-90, -110); ctx.curve_to(-90, -230, 90, -230, 90, -110); ctx.set_source_rgb(0.3, 0.3, 0.32); ctx.set_line_width(8); ctx.stroke()
    ctx.restore()


def spill(ctx, lt, d):
    BG(ctx, "office_night", 10); overlay(ctx, (0, 0, 0.1), 0.2)
    u = clamp(lt / 0.5)
    bucket(ctx, 540 + 250 * u, 1300 + 120 * u, 1.6, 1.6 * u)
    ctx.save(); ctx.translate(560, 1560); ctx.scale(1 + 2.2 * sm(u), 0.25 + 0.4 * sm(u)); ctx.arc(0, 0, 180, 0, 6.283); ctx.restore()
    ctx.set_source_rgba(0.55, 0.75, 0.95, 0.75 * u); ctx.fill()
    r = _rnd.Random(2)
    for i in range(20):
        a = r.uniform(-2.8, -0.3); v = r.uniform(300, 900); tt = clamp(lt - 0.1)
        x = 620 + math.cos(a) * v * tt; y = 1400 + math.sin(a) * v * tt + 1600 * tt * tt
        if y < 1700: ctx.arc(x, y, 12, 0, 6.283); ctx.set_source_rgba(0.6, 0.8, 1, 0.8); ctx.fill()
    pop_word(ctx, lt, 0.05, "SPLASH!", 540, 700, 140, col=(1, 1, 1), life=1.0)


def heart_hole(ctx, lt, d):
    ctx.set_source_rgb(0.97, 0.93, 0.92); ctx.paint(); glow(ctx, 540, 900, 600, (1, 0.6, 0.6), 0.3)
    b = 1 + 0.05 * max(0, math.sin(lt * 7)) ** 8
    ctx.save(); ctx.translate(540, 900); ctx.scale(2.6 * b, 2.6 * b)
    ctx.move_to(0, 60); ctx.curve_to(-140, -30, -90, -140, 0, -80); ctx.curve_to(90, -140, 140, -30, 0, 60); fs(ctx, (0.88, 0.18, 0.25), 3)
    ctx.arc(18, -40, 14, 0, 6.283); ctx.set_source_rgb(0.97, 0.93, 0.92); ctx.fill(); ctx.restore()
    ctx.new_path()
    for x in range(0, 1081, 8):
        ph = (x / 1080 * 3 - lt) % 1; y = 1450 - (200 if 0.45 < ph < 0.48 else -80 if 0.48 <= ph < 0.51 else 0)
        (ctx.line_to if x else ctx.move_to)(x, y)
    st(ctx, (0.9, 0.2, 0.25), 8)
    text(ctx, "x3 SURGERIES", 540, 1680, 70, col=(0.2, 0.2, 0.3))


def bills(ctx, lt, d):
    ctx.set_source_rgb(0.30, 0.22, 0.18); ctx.paint()
    for i, (amt, rot, x, y) in enumerate((("$84,200", -0.12, 420, 800), ("$126,500", 0.08, 640, 1000), ("$59,900", -0.05, 470, 1220))):
        p = back_out(clamp((lt - i * 0.25) / 0.3))
        if p <= 0: continue
        ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(p, p)
        ctx.rectangle(-300, -380, 600, 760); fs(ctx, (0.98, 0.98, 0.96), 5)
        text(ctx, "HOSPITAL BILL", 0, -290, 46, col=(0.2, 0.2, 0.3))
        for k in range(5): ctx.rectangle(-240, -200 + k * 60, 480, 16); ctx.set_source_rgb(0.82, 0.82, 0.85); ctx.fill()
        text(ctx, amt, 0, 210, 90, col=(0.8, 0.12, 0.12)); ctx.restore()


def paid_letter(ctx, lt, d):
    ctx.set_source_rgb(0.18, 0.16, 0.22); ctx.paint(); glow(ctx, 540, 960, 700, (1, 0.9, 0.7), 0.3)
    ctx.save(); ctx.translate(540, 960); ctx.rotate(-0.04)
    ctx.rectangle(-360, -500, 720, 1000); fs(ctx, (0.98, 0.98, 0.96), 6)
    text(ctx, "ST. MARY HOSPITAL", 0, -400, 50, col=(0.2, 0.3, 0.5))
    for k in range(7): ctx.rectangle(-290, -300 + k * 55, 580 - (k % 3) * 80, 14); ctx.set_source_rgb(0.82, 0.82, 0.85); ctx.fill()
    text(ctx, "BALANCE: $0.00", 0, 200, 64, col=(0.2, 0.2, 0.3))
    p = clamp((lt - 0.5) / 0.15); s_ = 2.2 - 1.2 * p
    if p > 0:
        ctx.save(); ctx.translate(0, 380); ctx.rotate(-0.15); ctx.scale(s_, s_)
        rrect(ctx, -290, -70, 580, 140, 14); ctx.set_source_rgba(0.1, 0.6, 0.25, 0.9 * p); ctx.set_line_width(14); ctx.stroke()
        text(ctx, "PAID IN FULL", 0, 30, 84, col=(0.1, 0.6, 0.25)); ctx.restore()
    ctx.restore()


def scr_seccam(ctx, lt):
    ctx.set_source_rgb(0.12, 0.12, 0.12); ctx.paint()
    ctx.save(); ctx.translate(-160, -300); ctx.scale(320 / 1080, 600 / 1920 * 1.0)
    ctx.translate(0, 300); BG(ctx, "office_night", 0)
    draw_char(ctx, VANCE, dict(x=380, y=head_y(1.2, 860), s=1.2, legs=True, mood=M("angry")), CUR["t"])
    draw_char(ctx, MOMC, dict(x=700, y=head_y(0.9, 1150), s=0.9, mood=M("sad")), CUR["t"])
    bucket(ctx, 560, 1400, 1.0, 1.4)
    ctx.restore()
    ctx.set_operator(cairo.OPERATOR_HSL_SATURATION); ctx.rectangle(-160, -310, 320, 620); ctx.set_source_rgb(0.5, 0.5, 0.5); ctx.fill(); ctx.set_operator(cairo.OPERATOR_OVER)
    for k in range(-310, 310, 6): ctx.rectangle(-160, k, 320, 2); ctx.set_source_rgba(0, 0, 0, 0.25); ctx.fill()
    if int(lt * 2) % 2 == 0: ctx.arc(-130, -280, 8, 0, 6.283); ctx.set_source_rgb(1, 0.1, 0.1); ctx.fill()
    text(ctx, "CAM 10-B", 100, -270, 18, col=(1, 1, 1))


def ending_bank(ctx, lt, d):
    BG(ctx, "bank_front", 3)
    draw_char(ctx, MOMB, dict(x=540, y=head_y(1.5, 900), s=1.5, legs=True, mood=M("happy", smile=0.8), armR=("ang", 2.4, 2.9)), CUR["t"])
    rrect(ctx, 600, 1180, 120, 60, 8); fs(ctx, (1, 1, 1), 3); text(ctx, "ROSA", 660, 1222, 26, col=(0.15, 0.3, 0.55))
    label(ctx, lt, 0.4, "for real this time", 540, 520, 76, -0.05, (1, 0.86, 0.15))


def bike_ride(ctx, lt, d):
    BG(ctx, "street_night", 4)
    sx = 540 + 30 * math.sin(lt * 3)
    ctx.save(); ctx.translate(sx, 1500)
    for wx in (-170, 170): ctx.arc(wx, 160, 110, 0, 6.283); ctx.set_source_rgb(0.1, 0.1, 0.12); ctx.set_line_width(16); ctx.stroke()
    ctx.move_to(-170, 160); ctx.line_to(-20, 0); ctx.line_to(170, 160); ctx.move_to(-20, 0); ctx.line_to(140, -10)
    ctx.set_source_rgb(0.8, 0.2, 0.3); ctx.set_line_width(16); ctx.stroke(); ctx.restore()
    draw_char(ctx, LILY, dict(x=sx - 10, y=head_y(1.25, 1020), s=1.25, mood=M("worried"), tilt=0.12), CUR["t"])
    speed_lines(ctx, lt, 540, 1100, 0.25, horiz=True)


LIGHT = None
