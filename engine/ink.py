"""Ink style: thick black line, white faces, sleepy eyes, warm detailed backgrounds. python ink.py PART mids|render [scenes]"""
import cairo, math, random, sys, json, os, subprocess, numpy as np, cv2
W, H, FPS = 1080, 1920, 30
HERE = os.path.dirname(os.path.abspath(__file__)); PART = sys.argv[1]; TL = {s["id"]: s for s in json.load(open(f"{HERE}/{PART}/timeline.json"))}
INKC = (.055, .05, .06); SK = (.965, .955, .945); pi = math.pi; sin, cos = math.sin, math.cos
clamp = lambda x, a=0., b=1.: max(a, min(b, x)); sm = lambda x: clamp(x) ** 2 * (3 - 2 * clamp(x)); lerp = lambda a, b, u: a + (b - a) * u
def pop(x): x = clamp(x) - 1; return 1 + 2.7 * x ** 3 + 1.7 * x ** 2

def path(c, pts, close=False):
    """smooth Catmull-Rom through points"""
    n = len(pts); g = (lambda i: pts[i % n]) if close else (lambda i: pts[max(0, min(n - 1, i))])
    c.move_to(*pts[0])
    for i in range(n if close else n - 1):
        p0, p1, p2, p3 = g(i - 1), g(i), g(i + 1), g(i + 2)
        c.curve_to(p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6, p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6, *p2)
    if close: c.close_path()
def poly(c, pts): c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.close_path()
def fs(c, col, lw=9): c.set_source_rgb(*col); c.fill_preserve(); st(c, INKC, lw) if lw else c.new_path()
def st(c, col=INKC, lw=9): c.set_source_rgba(*col); c.set_line_width(lw); c.set_line_join(1); c.set_line_cap(1); c.stroke()
def ell(c, x, y, a, b, r=0): c.save(); c.translate(x, y); c.rotate(r); c.scale(a, b); c.new_sub_path(); c.arc(0, 0, 1, 0, 2 * pi); c.restore()
def rr(c, x, y, w, h, r): c.new_sub_path(); c.arc(x + w - r, y + r, r, -pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, pi / 2); c.arc(x + r, y + h - r, r, pi / 2, pi); c.arc(x + r, y + r, r, pi, 1.5 * pi); c.close_path()
def line(c, pts, lw=6, col=INKC): path(c, pts); st(c, col, lw)
def glow(c, x, y, r, col, a):
    g = cairo.RadialGradient(x, y, 0, x, y, r); g.add_color_stop_rgba(0, *col, a); g.add_color_stop_rgba(.5, *col, a * .35); g.add_color_stop_rgba(1, *col, 0); c.set_source(g); c.arc(x, y, r, 0, 7); c.fill()
def vgrad(c, x, y, w, h, a, b): g = cairo.LinearGradient(0, y, 0, y + h); g.add_color_stop_rgb(0, *a); g.add_color_stop_rgb(1, *b); c.rectangle(x, y, w, h); c.set_source(g); c.fill()
def txt(c, s, x, y, size, col=(1, 1, 1), stroke=0, font="Poppins", bold=True, scol=INKC):
    c.select_font_face(font, 0, 1 if bold else 0); c.set_font_size(size); e = c.text_extents(s); c.move_to(x - e.width / 2 - e.x_bearing, y); c.text_path(s)
    if stroke: c.set_source_rgb(*scol); c.set_line_width(stroke); c.set_line_join(1); c.stroke_preserve()
    c.set_source_rgb(*col); c.fill()

# ------------------------------------------------ backgrounds (drawn once, then given paper texture)
def flower(c, x, y, s, r=0, col=(.72, .16, .15)):
    c.save(); c.translate(x, y); c.rotate(r); c.scale(s, s)
    for k in range(3): c.save(); c.rotate(k * 2.1 + .5); ell(c, 34, 0, 20, 8); c.set_source_rgb(.36, .46, .30); c.fill(); c.restore()
    for k in range(5): a = k * 2 * pi / 5; ell(c, 15 * cos(a), 15 * sin(a), 13, 10, a); c.set_source_rgb(*col); c.fill()
    ell(c, 0, 0, 8, 8); c.set_source_rgb(.93, .72, .32); c.fill(); c.restore()
def city_window(c, x, y, w, h):
    c.save(); c.rectangle(x, y, w, h); c.clip(); vgrad(c, x, y, w, h, (.07, .13, .33), (.22, .34, .60)); r = random.Random(4)
    for k in range(6):
        bx = x - 30 + k * w / 5.2; bh = h * r.uniform(.38, .72); bw = w / 5.6; c.rectangle(bx, y + h - bh, bw, bh); fs(c, (.13, .19, .38), 4)
        for iy in range(int(bh // 52)):
            for ix in range(3):
                if r.random() < .6: c.rectangle(bx + 14 + ix * bw / 3.2, y + h - bh + 20 + iy * 52, bw / 5.5, 28); c.set_source_rgb(*((.98, .76, .36) if r.random() < .75 else (.20, .28, .5))); c.fill()
        c.rectangle(bx - 4, y + h - bh - 12, bw + 8, 14); fs(c, (.86, .91, .98), 3)
    path(c, [(x - 20, y + h + 20), (x + w * .1, y + h * .7), (x + w * .16, y + h * .35), (x + w * .13, y + h * .1)]); st(c, (.05, .07, .15), 15)
    for (a, b) in (((.15, .4), (.34, .22)), ((.14, .55), (.33, .47)), ((.16, .3), (.02, .15))): path(c, [(x + w * a[0], y + h * a[1]), (x + w * (a[0] + b[0]) / 2, y + h * ((a[1] + b[1]) / 2 + .02)), (x + w * b[0], y + h * b[1])]); st(c, (.05, .07, .15), 8); c.move_to(x + w * a[0], y + h * a[1] - 6); c.line_to(x + w * b[0], y + h * b[1] - 5); st(c, (.88, .93, 1), 4)
    path(c, [(x - 10, y + h + 10), (x - 10, y + h - 40), (x + w * .3, y + h - 58), (x + w * .7, y + h - 30), (x + w + 10, y + h - 50), (x + w + 10, y + h + 10)], True); fs(c, (.86, .91, .99), 5); c.restore()
WIN = (330, 210, 560, 690)
def kitchen(c):
    vgrad(c, 0, 0, W, H, (.80, .62, .42), (.90, .74, .54)); r = random.Random(2)
    for x in range(0, W, 54): c.rectangle(x, 0, 25, H); c.set_source_rgba(.70, .47, .30, .20); c.fill()
    for j in range(22):
        for i in range(11): flower(c, i * 108 + 54 * (j % 2) + 10, j * 84 + 20, .34, i + j, (.72, .40, .30))
    x, y, w, h = WIN; c.rectangle(x - 46, y - 46, w + 92, h + 92); fs(c, (.94, .90, .82), 9); city_window(c, x, y, w, h); c.rectangle(x, y, w, h); st(c, INKC, 8)
    for q in (.5,): c.rectangle(x + w * q - 13, y, 26, h); fs(c, (.94, .90, .82), 6)
    c.rectangle(x, y + h * .30, w, 24); fs(c, (.94, .90, .82), 6); c.rectangle(x - 76, y + h + 40, w + 152, 42); fs(c, (.88, .82, .72), 8)
    # lace curtains
    for sx in (-1, 1):
        ox = x - 40 if sx < 0 else x + w + 40; f = lambda u: ox - sx * u
        pts = [(f(-30), y - 60), (f(250), y - 60), (f(215), y + 130), (f(130), y + 330), (f(60), y + 480), (f(70), y + h + 30), (f(-30), y + h + 30)]
        poly(c, pts[:1] + pts[1:]); c.new_path(); path(c, pts, True); c.set_source_rgba(.985, .95, .88, .93); c.fill_preserve(); st(c, INKC, 7)
        for k in range(5): line(c, [(f(k * 48), y - 50), (f(k * 40 + 4), y + 150), (f(k * 22), y + 400)], 3, (.62, .52, .42))
        for k in range(11): u = k / 10; px = lerp(f(235), f(66), u ** .8); py = lerp(y + 40, y + 470, u); ell(c, px, py, 15, 15); c.set_source_rgb(.985, .95, .88); c.fill_preserve(); st(c, INKC, 4); ell(c, px, py, 5, 5); c.set_source_rgb(.62, .52, .42); c.fill()
    c.rectangle(x - 110, y - 84, w + 220, 26); fs(c, (.47, .29, .17), 7)
    # shelf left
    for yy in (430, 700):
        c.rectangle(-20, yy, 226, 26); fs(c, (.50, .31, .18), 7)
    for i, (px, col) in enumerate(((30, (.80, .30, .22)), (105, (.92, .86, .72)), (172, (.36, .50, .42)))): rr(c, px - 30, 330 + 10 * (i % 2), 62, 100 - 10 * (i % 2), 12); fs(c, col, 6); c.rectangle(px - 24, 318 + 10 * (i % 2), 50, 18); fs(c, (.62, .42, .25), 5)
    for px in (40, 128): ell(c, px, 634, 62, 62); fs(c, (.95, .94, .92), 6); ell(c, px, 634, 40, 40); st(c, (.24, .40, .66), 5); flower(c, px, 634, .8, 0, (.24, .40, .66))
    # calendar right
    c.rectangle(966, 430, 130, 210); fs(c, (.97, .94, .88), 6); c.rectangle(966, 430, 130, 52); fs(c, (.76, .20, .17), 6); txt(c, "DEC", 1022, 468, 36); txt(c, "25", 1022, 590, 84, (.15, .13, .13))
    rr(c, 940, 820, 170, 30, 4); fs(c, (.50, .31, .18), 7); path(c, [(985, 820), (975, 745), (1060, 745), (1050, 820)]); c.close_path(); fs(c, (.74, .38, .24), 6)
    for a in (-1.2, -.6, 0, .6, 1.1): path(c, [(1017, 745), (1017 + 45 * sin(a), 690 - 30 * cos(a)), (1017 + 100 * sin(a), 660 - 60 * cos(a)), (1017 + 40 * sin(a) + 14, 700)], True); fs(c, (.28, .44, .27), 5)
    # string lights
    for k in range(16): u = k / 15; px = u * W; py = 118 + 46 * sin(u * pi * 3) ** 2; ell(c, px, py, 10, 14); c.set_source_rgb(*((1, .55, .35), (1, .86, .45), (.55, .85, .6))[k % 3]); c.fill_preserve(); st(c, INKC, 3); glow(c, px, py, 60, (1, .75, .4), .5)
    glow(c, 540, 60, 1050, (1, .76, .40), .42); c.rectangle(0, 0, W, H); g = cairo.RadialGradient(540, 700, 500, 540, 900, 1350); g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, .16, .05, .03, .55); c.set_source(g); c.fill()
def hallway(c):
    vgrad(c, 0, 0, W, H, (.55, .40, .32), (.44, .31, .26))
    for j in range(24):
        for i in range(12): flower(c, i * 100 + 50 * (j % 2), j * 82, .32, i * j, (.45, .24, .20))
    c.rectangle(170, 170, 740, 1800); fs(c, (.42, .25, .15), 11); vgrad(c, 226, 226, 628, 1700, (.17, .13, .16), (.10, .08, .10)); c.rectangle(226, 226, 628, 1700); st(c, INKC, 9)
    rr(c, 300, 330, 180, 230, 6); fs(c, (.62, .44, .22), 8); c.rectangle(322, 352, 136, 186); fs(c, (.50, .62, .66), 5); glow(c, 700, 420, 420, (1, .7, .35), .35)
    c.rectangle(940, 470, 160, 40); fs(c, (.42, .25, .15), 8); path(c, [(985, 500), (960, 760), (980, 1050), (1110, 1050), (1110, 500)], True); fs(c, (.30, .36, .46), 8)
    rr(c, 40, 760, 76, 110, 10); fs(c, (.92, .88, .80), 6); rr(c, 62, 790, 32, 50, 6); fs(c, (.98, .96, .92), 4); glow(c, 540, 100, 900, (1, .72, .4), .3)
def fridge_out(c):
    kitchen(c); rr(c, 130, 150, 820, 1900, 46); fs(c, (.88, .90, .86), 12); c.move_to(130, 760); c.line_to(950, 760); st(c, INKC, 11)
    for y0, h in ((420, 250), (840, 330)): rr(c, 190, y0, 42, h, 20); fs(c, (.68, .70, .68), 8)
    c.rectangle(520, 330, 260, 200); fs(c, (.98, .93, .66), 6); txt(c, "MILK", 640, 410, 50, (.2, .2, .3)); txt(c, "TRUST NO ONE", 650, 480, 30, (.72, .15, .15)); ell(c, 650, 338, 18, 18); fs(c, (.8, .2, .2), 5)
    c.rectangle(560, 900, 220, 280); fs(c, (.97, .96, .92), 6); c.rectangle(584, 924, 172, 160); fs(c, (.58, .74, .88), 5); ell(c, 640, 1010, 26, 30); fs(c, SK, 5); ell(c, 704, 1022, 22, 26); fs(c, SK, 5); flower(c, 850, 620, 1.6); flower(c, 420, 1040, 1.4, 1, (.25, .42, .66))
def fridge_in(c):
    vgrad(c, 0, 0, W, H, (.90, .96, .98), (.70, .82, .88)); 
    for y in (520, 1240, 1760): c.rectangle(-20, y, 1120, 34); fs(c, (.80, .88, .92), 8)
    for k, x in enumerate((90, 270)): rr(c, x, 210, 140, 310, 26); fs(c, ((.93, .93, .90), (.95, .75, .30))[k], 8); c.rectangle(x + 34, 168, 72, 46); fs(c, (.75, .22, .2), 7); txt(c, ("MILK", "KEFIR")[k], x + 70, 380, 38, (.2, .25, .45))
    for k in range(4): path(c, [(560 + k * 118, 520), (548 + k * 118, 460), (600 + k * 118, 390), (652 + k * 118, 460), (640 + k * 118, 520)], True); fs(c, (.96, .86, .74), 7)
    path(c, [(20, 1240), (10, 1010), (90, 930), (250, 950), (300, 1080), (290, 1240)], True); fs(c, (.40, .66, .36), 8); txt(c, "PEAS", 155, 1120, 70, (.98, .98, .9), 8)
    ell(c, 930, 1150, 150, 92); fs(c, (.95, .94, .92), 8); ell(c, 930, 1100, 128, 50); fs(c, (.86, .34, .22), 7); ell(c, 890, 1090, 24, 12); fs(c, (.95, .92, .85), 4)
    for k in range(5): ell(c, 130 + k * 200, 1690, 84, 76); fs(c, ((.92, .52, .14), (.78, .2, .2))[k % 2], 7); line(c, [(130 + k * 200, 1615), (136 + k * 200, 1596)], 7)
    glow(c, 540, 60, 900, (1, 1, .9), .7)
BGS = dict(kitchen=kitchen, hallway=hallway, fridge_out=fridge_out, fridge_in=fridge_in); _bg = {}
def tex(img, k=1.0):
    r = np.random.default_rng(7); lo = cv2.resize(r.standard_normal((60, 34)).astype(np.float32), (W, H), interpolation=cv2.INTER_CUBIC); mid = cv2.resize(r.standard_normal((480, 270)).astype(np.float32), (W, H)); hi = r.standard_normal((H, W)).astype(np.float32)
    n = (1 + k * (.022 * lo + .022 * mid + .02 * hi))[..., None]; return np.clip(img.astype(np.float32) * n, 0, 255).astype(np.uint8)
def bg(name, blur=0):
    if (name, blur) not in _bg:
        s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); BGS[name](cairo.Context(s)); a = tex(np.ndarray((H, W, 4), np.uint8, s.get_data())[..., :3])
        if blur: a = cv2.GaussianBlur(a, (0, 0), blur)
        _bg[name, blur] = cv2.cvtColor(a, cv2.COLOR_BGR2BGRA)
    return _bg[name, blur]

# ------------------------------------------------ props
def bowl(c, x, y, s, fill, items):
    c.save(); c.translate(x, y); c.scale(s, s); ell(c, 0, 0, 150, 46); fs(c, (.93, .92, .9), 8); items(c); path(c, [(-150, 0), (-120, 80), (-50, 118), (50, 118), (120, 80), (150, 0)]); c.curve_to(110, 62, -110, 62, -150, 0); c.close_path(); fs(c, fill, 8)
    for k in range(-2, 3): flower(c, k * 46, 76 - abs(k) * 9, .62, k, (.22, .38, .64))
    c.restore()
def mand(c, x, y, r=46): ell(c, x, y, r, r * .92); fs(c, (.95, .53, .12), 7); ell(c, x - r * .35, y - r * .35, r * .2, r * .12, -.6); c.set_source_rgba(1, .85, .6, .9); c.fill(); ell(c, x + 4, y - r * .7, 5, 4); c.set_source_rgb(.25, .35, .15); c.fill()
def tea(c, x, y, s=1): c.save(); c.translate(x, y); c.scale(s, s); ell(c, 0, 62, 108, 28); fs(c, (.94, .93, .91), 7); path(c, [(-66, 0), (-52, 48), (-20, 66), (20, 66), (52, 48), (66, 0)]); c.close_path(); fs(c, (.95, .94, .92), 7); ell(c, 0, 0, 66, 20); fs(c, (.62, .30, .10), 7); flower(c, 0, 38, .5, 0, (.22, .38, .64)); c.restore()
def toaster(c, x, y, s=1, up=0.):
    c.save(); c.translate(x, y); c.scale(s, s)
    for dx in (-46, 40): rr(c, dx - 62, -150 - 110 * up, 124, 170, 30); fs(c, (.80, .52, .26), 8); rr(c, dx - 44, -132 - 110 * up, 88, 130, 20); c.set_source_rgb(.93, .74, .46); c.fill()
    rr(c, -160, -100, 320, 210, 44); fs(c, (.76, .20, .18), 9); rr(c, -132, -112, 264, 26, 12); fs(c, (.25, .22, .24), 6); c.rectangle(-150, 40, 300, 14); c.set_source_rgb(.92, .86, .78); c.fill(); ell(c, 100, -10, 22, 22); fs(c, (.93, .9, .86), 6); rr(c, 158, -60 + 60 * (1 - up), 30, 36, 8); fs(c, (.25, .22, .24), 6); rr(c, -140, 106, 40, 20, 4); fs(c, (.2, .2, .2), 4); rr(c, 100, 106, 40, 20, 4); fs(c, (.2, .2, .2), 4); c.restore()
_tb = {}
def table(c, y=1290, toast=None, key="t"):
    if key not in _tb:
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W + 200, 900); k = cairo.Context(s); path(k, [(0, 40), (320, 22), (880, 22), (1280, 40)]); k.line_to(1280, 900); k.line_to(0, 900); k.close_path(); fs(k, (.92, .82, .68), 10); r = random.Random(5)
        for j in range(8):
            for i in range(9): flower(k, i * 160 + 80 * (j % 2) + r.uniform(-14, 14), 110 + j * 104, 1.25, r.random() * 6, (.74, .20, .16) if (i + j) % 3 else (.80, .42, .22))
        for i in range(27): ell(k, i * 50, 34 + 8 * abs(i - 13) / 13, 26, 14); k.set_source_rgb(.985, .95, .88); k.fill_preserve(); st(k, INKC, 5)
        ell(k, 640, 330, 300, 66); k.set_source_rgba(.3, .1, .05, .25); k.fill()
        bowl(k, 330, 300, 1.15, (.95, .94, .92), lambda c: [mand(c, a, b) for a, b in ((-80, -18), (80, -20), (0, -30), (-40, -72), (46, -74), (4, -118))])
        ell(k, 700, 370, 200, 60); fs(k, (.95, .94, .92), 8); ell(k, 700, 362, 150, 40); st(k, (.22, .38, .64), 5)
        for i, (a, b) in enumerate(((600, 350), (690, 372), (785, 352), (650, 320), (742, 318))): ell(k, a, b, 56, 30); fs(k, (.83, .58, .32), 6); [(ell(k, a - 26 + 17 * q, b - 6 + 7 * (q % 2), 5, 4), k.set_source_rgb(.32, .17, .1), k.fill()) for q in range(4)]
        tea(k, 1010, 300, 1.05); _tb[key] = s
    c.set_source_surface(_tb[key], -100, y); c.paint()
def phone(c, x, y, s, rot, lit=1., ring=0.):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); rr(c, -120, -235, 240, 470, 36); fs(c, (.60, .52, .74), 9); rr(c, -102, -215, 204, 430, 24); g = cairo.LinearGradient(0, -215, 0, 215); g.add_color_stop_rgb(0, .13, .16, .36); g.add_color_stop_rgb(1, .52, .30, .42); c.set_source(g); c.fill_preserve(); st(c, INKC, 5)
    txt(c, "ALARM", 0, -110, 34, (1, .9, .7)); txt(c, "6:00", 0, -30, 84); rr(c, -76, 70, 152, 60, 30); fs(c, (.93, .42, .24), 5); txt(c, "STOP", 0, 111, 32); c.restore()
    if ring:
        for sg in (-1, 1):
            for k in range(3): r0 = s * (175 + k * 42) + 8 * sin(ring * 30); a = 0 if sg > 0 else pi; c.arc(x, y - 40 * s, r0, a - .32 + rot, a + .32 + rot); st(c, (1, .93, .7), 10 - 2 * k)
def hand(c, x, y, rot=0, s=1., pose="fist", flip=1):
    """white cartoon hand, wrist at origin pointing up (-y)"""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s * flip, s)
    if pose == "point":
        path(c, [(-34, 20), (-46, -40), (-40, -86), (-26, -98), (-24, -190), (-6, -204), (10, -188), (12, -100), (40, -92), (50, -50), (34, 20)], True); fs(c, SK, 9); line(c, [(12, -100), (14, -64), (2, -52)], 6); line(c, [(34, -82), (32, -50), (18, -44)], 6); line(c, [(-40, -44), (-14, -30), (8, -36)], 6)
    else:
        path(c, [(-36, 24), (-56, -30), (-54, -84), (-30, -112), (4, -116), (38, -102), (54, -60), (38, 24)], True); fs(c, SK, 9)
        for k in range(3): line(c, [(-26 + k * 24, -108 + 4 * k), (-24 + k * 25, -76), (-28 + k * 25, -52)], 6)
        line(c, [(-54, -50), (-24, -34), (6, -44), (18, -36)], 7)
    c.restore()
def arm(c, pts, w, col, cuff, pose="fist", flip=1, hs=1., hr=None):
    c.save(); path(c, pts); st(c, INKC, w + 18); path(c, pts); st(c, col, w); c.restore(); (x0, y0), (x1, y1) = pts[-2:]; a = math.atan2(y1 - y0, x1 - x0) + pi / 2
    mx, my = pts[len(pts) // 2]; line(c, [(mx - 26, my - 14), (mx, my + 4), (mx + 22, my - 6)], 6); line(c, [(mx - 8, my + 26), (mx + 14, my + 30)], 5)
    hand(c, x1, y1, a if hr is None else hr, hs, pose, flip); c.save(); c.translate(x1, y1); c.rotate(a); rr(c, -w / 2 - 8, -8, w + 16, 46, 14); fs(c, cuff, 8); [line(c, [(q, 0), (q, 30)], 4) for q in (-w / 3, -w / 9, w / 9, w / 3)]; c.restore()

# ------------------------------------------------ people: origin = head centre, head ~ 300x380
def eyes(c, l, lid, bl, pupil=0, r=46, py=0.):
    for sg in (-1, 1):
        x = 78 * sg * (1 - .10 * abs(l) * (1 if sg * l > 0 else 0)) + 46 * l; y = -18; o = clamp(1 - bl) * (1 - lid); top = y - r * .62 + r * 1.05 * (1 - o)
        c.save(); ell(c, x, y, r, r * .74); c.set_source_rgb(.995, .995, .995); c.fill_preserve(); st(c, INKC, 7); ell(c, x, y, r - 2, r * .74 - 2); c.clip()
        if o > .12: ell(c, x + 17 * l + 14 * pupil, y + 7 + 10 * py, 12.5, 13.5); c.set_source_rgb(*INKC); c.fill()
        c.rectangle(x - r - 5, y - r - 10, 2 * r + 10, top - y + r + 10); c.set_source_rgb(*SK); c.fill(); c.restore()
        c.move_to(x - r * .97, top); c.curve_to(x - r * .3, top - 7, x + r * .3, top - 7, x + r * .97, top); st(c, INKC, 10)
def brow(c, l, up, ang, w=8, L=44, col=INKC):
    for sg in (-1, 1): x = 78 * sg + 46 * l; y = -86 - up; line(c, [(x - L, y + sg * ang * 16), (x, y - 7), (x + L, y - sg * ang * 16)], w, col)
def mouth(c, l, m, y=118, w=34, curve=0.):
    x = 46 * l
    if m < .16: line(c, [(x - w, y + 6 * curve), (x, y - 5 * curve), (x + w * .9, y + 5 * curve)], 9); return
    h = 12 + 34 * m; ww = w * (1.05 - .15 * m); path(c, [(x - ww, y - 4), (x, y - 13), (x + ww, y - 4), (x + ww * .7, y + h * .7), (x, y + h), (x - ww * .7, y + h * .7)], True); fs(c, (.24, .05, .07), 9); c.save(); path(c, [(x - ww, y - 4), (x, y - 13), (x + ww, y - 4), (x + ww * .7, y + h * .7), (x, y + h), (x - ww * .7, y + h * .7)], True); c.clip(); ell(c, x + 4, y + h, ww * .7, h * .5); c.set_source_rgb(.80, .33, .34); c.fill(); c.rectangle(x - ww * .7, y - 14, ww * 1.4, 13); c.set_source_rgb(1, 1, 1); c.fill(); c.restore()
def nose(c, l, big=1.): d = 1 if l >= 0 else -1; x = 46 * l; line(c, [(x + 2 * d, 6), (x + 22 * d * big, 50), (x + 20 * d * big, 66), (x - 8 * d, 70)], 8)
def face(c, l, w=150, h=190, chin=1.): path(c, [(-w + 8, -50), (-w * .98, 40), (-w * .72, 130), (-w * .28 + 10 * l, h * chin), (w * .28 + 10 * l, h * chin), (w * .72, 130), (w * .98, 40), (w - 8, -50), (w * .72, -160), (0, -195), (-w * .72, -160)], True); fs(c, SK, 10)
def ear(c, l, w=150):
    for sg in (-1, 1):
        k = 1 - .75 * max(0, sg * l); ell(c, sg * (w - 2) - 14 * l, 14, 34 * k, 44); fs(c, SK, 9)
        if k > .5: line(c, [(sg * (w + 10) - 14 * l, -2), (sg * (w - 6) - 14 * l, 14), (sg * (w + 4) - 14 * l, 30)], 5)
def strands(c, pts): [line(c, p, 4, (.62, .62, .66)) for p in pts]
def grandma(c, P):
    l, m = P["l"], P["m"]; red = (.74, .17, .16)
    # body
    path(c, [(-86, 170), (-190, 214), (-262, 330), (-300, 640), (300, 640), (262, 330), (190, 214), (86, 170)], True); fs(c, (.20, .42, .42), 10)
    for k in range(-5, 6): line(c, [(k * 48, 300 + abs(k) * 10), (k * 52 + 5, 470), (k * 54, 640)], 4, (.12, .30, .30))
    path(c, [(-70, 176), (0, 330), (70, 176)], True); fs(c, (.95, .92, .86), 8); [(ell(c, 0, y, 13, 13), fs(c, (.93, .78, .42), 5)) for y in (400, 500, 600)]
    # scarf behind, face, scarf front
    path(c, [(-160, 60), (-196, -40), (-172, -170), (-80, -246), (0, -262), (80, -246), (172, -170), (196, -40), (160, 60), (110, 190), (0, 240), (-110, 190)], True); fs(c, red, 10)
    face(c, l, 140, 182)
    path(c, [(-142, 20), (-134, -60), (-104, -118), (-40, -132 - 4 * l), (30, -136), (104, -118), (134, -60), (142, 20), (176, 10), (190, -60), (166, -172), (78, -244), (0, -260), (-78, -244), (-166, -172), (-190, -60), (-176, 10)], True); fs(c, red, 9)
    c.save(); path(c, [(-142, 20), (-134, -60), (-104, -118), (-40, -132), (30, -136), (104, -118), (134, -60), (142, 20), (176, 10), (190, -60), (166, -172), (78, -244), (0, -260), (-78, -244), (-166, -172), (-190, -60), (-176, 10)], True); c.clip()
    for x, y, r in ((-150, -60, 1), (-118, -168, 2), (-30, -196, 0), (62, -190, 1), (136, -138, 3), (166, -40, 2)): flower(c, x, y, 1.0, r, (.97, .86, .62))
    c.restore(); path(c, [(-104, -112), (-60, -96), (0, -104), (58, -96), (104, -112), (60, -138), (0, -140), (-60, -136)], True); fs(c, (.88, .88, .90), 7); strands(c, [[(-60, -124), (-40, -110)], [(0, -128), (4, -110)], [(50, -124), (40, -108)]])
    path(c, [(-24, 196), (-74, 270), (-40, 290), (0, 214), (44, 292), (78, 268), (24, 196)], True); fs(c, red, 8); ell(c, 0, 204, 26, 20); fs(c, red, 8)
    brow(c, l, P["b"], P["a"], 9, 36, (.55, .55, .58)); eyes(c, l, P["lid"], P["bl"], P.get("p", 0), 44, P.get("py", 0))
    for sg in (-1, 1): x = 78 * sg + 46 * l; ell(c, x, -16, 62, 58); st(c, (.62, .43, .16), 12); ell(c, x, -16, 62, 58); st(c, INKC, 3)
    line(c, [(46 * l - 18, -22), (46 * l, -30), (46 * l + 18, -22)], 9); nose(c, l, 1.25); mouth(c, l, m, 122, 32, P.get("cv", .4))
    for sg in (-1, 1): line(c, [(46 * l + sg * 64, 84), (46 * l + sg * 74, 112), (46 * l + sg * 66, 136)], 5); line(c, [(sg * 118 + 14 * l, 32), (sg * 100 + 20 * l, 44)], 4)
def boy(c, P):
    l, m = P["l"], P["m"]; hood = (.86, .60, .20)
    path(c, [(-90, 176), (-196, 226), (-262, 340), (-292, 640), (292, 640), (262, 340), (196, 226), (90, 176)], True); fs(c, hood, 10)
    path(c, [(-150, 214), (-96, 150), (0, 200), (96, 150), (150, 214), (80, 290), (0, 306), (-80, 290)], True); fs(c, (.76, .50, .14), 9); [line(c, [(sg * 34, 290), (sg * 38, 420)], 9, (.97, .95, .9)) or line(c, [(sg * 38, 408), (sg * 38, 430)], 14) for sg in (-1, 1)]
    line(c, [(-200, 420), (-180, 520), (-190, 620)], 6); line(c, [(200, 420), (184, 520), (190, 620)], 6)
    path(c, [(-168, 40), (-182, -90), (-130, -210), (0, -246), (130, -210), (182, -90), (168, 40)], True); fs(c, INKC, 8); ear(c, l, 140); face(c, l, 140, 184)
    fr = [(-168, 20), (-184, -90), (-140, -204), (-10, -250), (30, -266), (56, -240), (136, -204), (184, -90), (164, 20), (140, -30), (120, -90), (84, -52 + 6 * l), (60, -104), (18, -46), (-14, -104), (-52, -50), (-82, -104), (-118, -60), (-136, -20)]
    eyes(c, l, P["lid"], P["bl"], P.get("p", 0), 46, P.get("py", 0)); path(c, fr, True); fs(c, INKC, 8); strands(c, [[(-128, -150), (-100, -196), (-60, -220)], [(-40, -160), (-14, -210)], [(50, -150), (40, -208)], [(110, -130), (96, -184)], [(150, -80), (146, -130)], [(-150, -60), (-152, -110)]])
    nose(c, l, .85); mouth(c, l, m, 118, 30, P.get("cv", .25)); [line(c, [(78 * sg + 46 * l - 26, 32), (78 * sg + 46 * l + 6, 38), (78 * sg + 46 * l + 28, 30)], 4, (.6, .56, .6)) for sg in (-1, 1)]
    path(c, [(-150, 200), (-128, 262), (-60, 296)]); st(c, INKC, 40); path(c, [(-150, 200), (-128, 262), (-60, 296)]); st(c, (.30, .34, .42), 24)
    ell(c, -140, 196, 44, 58, .3); fs(c, (.30, .34, .42), 9); ell(c, 140, 196, 44, 58, -.3); fs(c, (.30, .34, .42), 9)
def dad(c, P):
    l, m = P["l"], P["m"]; robe = (.46, .16, .20)
    path(c, [(-100, 176), (-226, 232), (-310, 370), (-380, 1500), (380, 1500), (310, 370), (226, 232), (100, 176)], True); fs(c, robe, 11); c.save(); path(c, [(-100, 176), (-226, 232), (-310, 370), (-380, 1500), (380, 1500), (310, 370), (226, 232), (100, 176)], True); c.clip()
    for k in range(-6, 7): line(c, [(k * 62, 150), (k * 66, 1000)], 7, (.62, .30, .22)); line(c, [(k * 62 + 16, 150), (k * 66 + 16, 1000)], 3, (.80, .62, .32))
    for k in range(12): line(c, [(-360, 240 + k * 70), (360, 240 + k * 70)], 7, (.34, .10, .15))
    c.restore(); path(c, [(-96, 180), (0, 470), (96, 180)], True); fs(c, (.93, .92, .90), 9); path(c, [(-110, 170), (-150, 240), (-20, 560), (10, 520), (-70, 230)], True); fs(c, (.36, .11, .15), 8); path(c, [(110, 170), (150, 240), (30, 560), (0, 520), (70, 230)], True); fs(c, (.36, .11, .15), 8)
    c.rectangle(-340, 700, 680, 70); fs(c, (.36, .11, .15), 9)
    path(c, [(-172, 60), (-184, -40), (-150, -120), (150, -120), (184, -40), (172, 60)], True); fs(c, INKC, 8); ear(c, l, 148); face(c, l, 148, 200)
    for sg in (-1, 1): path(c, [(sg * 146, 30), (sg * 164, -40), (sg * 146, -112), (sg * 116, -128), (sg * 124, -60), (sg * 126, 10)], True); fs(c, INKC, 5)
    line(c, [(-30, -204), (-10, -240), (24, -226)], 6); line(c, [(6, -200), (24, -236), (52, -218)], 6); line(c, [(-90, -150), (0, -162), (84, -150)], 4, (.62, .58, .58))
    x = 46 * l; path(c, [(-142, 10), (-138, 90), (-104, 168), (-40, 218), (40 + 6 * l, 218), (104, 168), (138, 90), (142, 10), (112, 62), (x + 62, 78), (x, 72), (x - 62, 78), (-112, 62)], True); fs(c, INKC, 7); strands(c, [[(-108, 90), (-92, 140)], [(-60, 160), (-46, 196)], [(0, 176), (2, 206)], [(56, 164), (46, 196)], [(104, 96), (92, 140)]])
    ell(c, x, 122, 46, 24); c.set_source_rgb(*SK); c.fill() if m < .16 else c.new_path(); mouth(c, l, m, 120, 32, -.2 if m < .16 else 0); path(c, [(x - 66, 96), (x - 30, 76), (x, 86), (x + 30, 76), (x + 66, 96), (x + 30, 102), (x, 98), (x - 30, 102)], True); fs(c, INKC, 5)
    brow(c, l, P["b"], P["a"], 17, 40); eyes(c, l, P["lid"], P["bl"], P.get("p", 0), 44, P.get("py", 0)); nose(c, l, 1.4)
WHO = dict(GMA=grandma, BOY=boy, DAD=dad); SLV = dict(GMA=((.20, .42, .42), (.95, .92, .86)), BOY=((.86, .60, .20), (.76, .50, .14)), DAD=((.46, .16, .20), (.36, .11, .15)))
CUR = dict(sc="a", t=0., T=0.)
def talk(k):
    t = CUR["t"]
    for ln in TL[CUR["sc"]]["lines"]:
        if ln["spk"] == k and ln["start"] <= t < ln["start"] + ln["dur"]: e = ln["env"]; i = min(int((t - ln["start"]) * FPS), len(e) - 1); return (e[i] + e[max(0, i - 1)] + e[min(len(e) - 1, i + 1)]) / 3
    return 0.
def who(c, k, x, y, s, l=0., lid=.42, b=0., a=0., tilt=0., arms=(), **kw):
    T = CUR["T"]; q = dict(GMA=0., BOY=1.7, DAD=3.1)[k]; m = talk(k); ph = (T + q * 1.9) % 3.7; bl = clamp(1 - abs(ph - .09) / .09) if ph < .18 else 0.
    c.save(); c.translate(x, y + 5 * sin(T * 1.9 + q)); c.scale(s, s); c.save(); c.rotate(tilt + .013 * sin(T * 1.3 + q) + .022 * m * sin(T * 7)); c.translate(0, -7 * m)
    WHO[k](c, dict(l=l + .04 * sin(T * .8 + q), m=m, lid=lid, b=b + 7 * m, a=a, bl=bl, **kw)); c.restore()
    for A in arms: arm(c, A[0], 92, *SLV[k], **(A[1] if len(A) > 1 else {}))
    c.restore()
def snowfall(c, n=60):
    x, y, w, h = WIN; c.save(); c.rectangle(x, y, w, h); c.clip(); r = random.Random(9)
    for i in range(n): k = r.uniform(.5, 1.3); X = x + r.random() * w + 14 * sin(CUR["T"] * k + i); Y = y + (r.random() * h + CUR["T"] * 75 * k) % h; ell(c, X, Y, 5 * k, 5 * k); c.set_source_rgba(1, 1, 1, .9); c.fill()
    c.restore()
exec(open(f"{HERE}/{PART}_shots.py").read())
def caption(c, sc, t):
    for ln in TL[sc]["lines"]:
        if ln["start"] - .05 <= t < ln["start"] + ln["dur"] + .3:
            wd = ln["words"]; grp = []; cur = []
            for w in wd:
                cur.append(w)
                nxt = wd.index(w) + 1; last1 = nxt == len(wd) - 1
                if w[0][-1] in ".?!" or (len(cur) >= 5 and not last1): grp.append(cur); cur = []
            if cur: grp.append(cur) if len(cur) > 1 or not grp else grp[-1].extend(cur)
            g = [g for g in grp if g[0][1] - .05 <= t] or grp[:1]; s = " ".join(w[0] for w in g[-1]); ws = s.split(); L = [s] if len(s) < 21 else [" ".join(ws[:-(-len(ws) // 2)]), " ".join(ws[-(-len(ws) // 2):])]
            for i, q in enumerate(L): txt(c, q, 540, 1530 + i * 76, 62, (1, 1, 1), 15)
def frame(sc, t, T):
    CUR.update(sc=sc, t=t, T=T); sh = [s for s in SHOTS[sc] if s[0] <= t][-1]; t0, bgn, blur, camf, draw = sh; ends = [s[0] for s in SHOTS[sc] if s[0] > t0] + [TL[sc]["dur"]]; lt = t - t0; d = ends[0] - t0
    z, cx, cy, sh_ = camf(lt, d); dx = sh_ * sin(T * 61); dy = sh_ * cos(T * 53); M = np.float32([[z, 0, 540 - z * cx + dx], [0, z, 960 - z * cy + dy]]); buf = cv2.warpAffine(bg(bgn, blur), M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    s = cairo.ImageSurface.create_for_data(buf, cairo.FORMAT_RGB24, W, H, W * 4); c = cairo.Context(s); c.save(); c.translate(540 - z * cx + dx, 960 - z * cy + dy); c.scale(z, z)
    if bgn == "kitchen" and not blur: snowfall(c)
    draw(c, lt, d); c.restore(); g = cairo.RadialGradient(540, 820, 640, 540, 960, 1250); g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, .08, .02, .02, .42); c.set_source(g); c.paint(); caption(c, sc, t); s.flush(); return buf[..., :3]
START = {}; _t = 0
for k, s in TL.items(): START[k] = _t; _t += s["dur"]
if __name__ == "__main__":
    if sys.argv[2] == "mids":
        fr = []
        for sc in SHOTS:
            ts = [s[0] for s in SHOTS[sc]] + [TL[sc]["dur"]]; fr += [cv2.resize(frame(sc, a + (b - a) * .6, START[sc] + a + (b - a) * .6), (360, 640), interpolation=cv2.INTER_AREA) for a, b in zip(ts, ts[1:])]
        while len(fr) % 5: fr.append(np.zeros_like(fr[0]))
        cv2.imwrite(f"{HERE}/{PART}/_sheet.png", np.vstack([np.hstack(fr[i:i + 5]) for i in range(0, len(fr), 5)]))
    else:
        for sc in sys.argv[3:] or SHOTS:
            p = f"{HERE}/{PART}/scenes/{sc}.mp4"; tmp = p[:-4] + ".tmp.mp4"; ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "30", "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
            for i in range(TL[sc]["frames"]): ff.stdin.write(cv2.cvtColor(frame(sc, i / FPS, START[sc] + i / FPS), cv2.COLOR_BGR2RGB).tobytes())
            ff.stdin.close(); assert ff.wait() == 0; os.replace(tmp, p)
        json.dump({k: dict(cuts=[s[0] for s in v[1:]], whips=[]) for k, v in SHOTS.items()}, open(f"{HERE}/{PART}/cuts.json", "w")); print("done")
