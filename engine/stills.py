"""Illustrated-stills engine (no video AI): AI keyframes + camera motion + particles + captions.
python stills.py <PART> keys [ids]   -> draw keyframes   (PART/shots.py defines SHOTS, REF_DIR, HEADER, HOOK, END_LINES)
python stills.py <PART> sheet        -> contact sheet of keyframes
python stills.py <PART> preview t..  -> full-size frames at times
python stills.py <PART> render       -> PART/scenes/video.mp4 (+ PART/cuts.json for mix2)
SHOTS: (id, scene, cut, refs, prompt, move, fx)   cut: 0.0 | "word" | ("word", line, nth)
move: in | out | left | right | up | down | in_fast | hold        fx: list of names or (name, arg)
"""
import json, subprocess, os, sys, math, random
import cairo, numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
PART = os.path.abspath(sys.argv[1]); MODE = sys.argv[2]
W, H, FPS = 1080, 1920, 30
TL = json.load(open(f"{PART}/timeline.json"))
G = {}; exec(open(f"{PART}/shots.py").read(), G)
SHOTS = G["SHOTS"]; REF_DIR = G.get("REF_DIR", ""); HEADER = G.get("HEADER"); HOOK = G.get("HOOK", []); END_LINES = G.get("END_LINES", [])
HOOK_T = 2.2
st = {}; p = 0
for s in TL: st[s["id"]] = p; p += s["frames"] / FPS
TOTAL = sum(s["frames"] for s in TL)
clamp = lambda x: max(0.0, min(1.0, x))
sm = lambda x: x * x * (3 - 2 * x)
def back_out(x, s=1.7): x -= 1; return x * x * ((s + 1) * x + s) + 1


def wt(sc, w):
    if isinstance(w, (int, float)): return float(w)
    word, li, nth = (w, None, 0) if isinstance(w, str) else w; k = 0
    for i, l in enumerate(next(x for x in TL if x["id"] == sc)["lines"]):
        if li is not None and i != li: continue
        for ww in l["words"]:
            if ww[0].strip(".,!?'\"").lower() == word.lower():
                if k == nth: return ww[1]
                k += 1
    raise KeyError((sc, w))


T0 = [st[s[1]] + wt(s[1], s[2]) for s in SHOTS] + [TOTAL / FPS]
assert all(T0[i] < T0[i + 1] for i in range(len(SHOTS))), [(SHOTS[i][0], T0[i]) for i in range(len(SHOTS)) if T0[i] >= T0[i + 1]]
WORDS = []
for s in TL:
    for ln in s["lines"]:
        ws = ln["words"]
        for i, w in enumerate(ws):
            end = ws[i + 1][1] if i + 1 < len(ws) else w[2] + 0.2
            WORDS.append((st[s["id"]] + w[1], st[s["id"]] + end, w[0], ln["spk"]))
LAST = TL[-1]; END_T = st[LAST["id"]] + LAST["lines"][-1]["words"][0][1] - 0.1 if END_LINES else 1e9
COLS = G.get("COLS", {})

# ---------------------------------------------------------------- keyframes
if MODE == "keys":
    from gimg import img
    from concurrent.futures import ThreadPoolExecutor
    os.makedirs(f"{PART}/key", exist_ok=True); only = set(sys.argv[3:])
    def job(s):
        out = f"{PART}/key/{s[0]}.png"
        if os.path.exists(out) and not only: return s[0], "skip"
        return s[0], img("Full-bleed scene filling the whole frame, no borders. " + s[4], out, refs=[f"{REF_DIR}/{r}.png" for r in s[3]])
    with ThreadPoolExecutor(2) as ex:
        for r in ex.map(job, [s for s in SHOTS if not only or s[0] in only]): print(r, flush=True)
    sys.exit()
if MODE == "sheet":
    from PIL import Image
    w, h, cols = 170, 302, 9
    S = Image.new("RGB", (cols * w, ((len(SHOTS) + cols - 1) // cols) * h), "white")
    for i, s in enumerate(SHOTS):
        try: S.paste(Image.open(f"{PART}/key/{s[0]}.png").convert("RGB").resize((w, h)), ((i % cols) * w, (i // cols) * h))
        except Exception: pass
    S.save(f"{PART}/_keys.png"); sys.exit()

# ---------------------------------------------------------------- drawing
IMGS = {}
def surf_of(sid):
    if sid not in IMGS: IMGS[sid] = cairo.ImageSurface.create_from_png(f"{PART}/key/{sid}.png")
    return IMGS[sid]

MOVES = {"in": ((1.04, 0, 0), (1.17, 0, 0)), "out": ((1.17, 0, 0), (1.04, 0, 0)), "left": ((1.13, 55, 0), (1.13, -55, 0)),
         "right": ((1.13, -55, 0), (1.13, 55, 0)), "up": ((1.13, 0, 90), (1.13, 0, -90)), "down": ((1.13, 0, -90), (1.13, 0, 90)),
         "in_fast": ((1.0, 0, 0), (1.26, 0, 0)), "hold": ((1.07, -12, 0), (1.09, 12, 0))}


def fxname(f): return f[0] if isinstance(f, tuple) else f
def fxarg(fx, name, default=None):
    for f in fx:
        if isinstance(f, tuple) and f[0] == name: return f[1]
    return default


def particles(ctx, t, kind, seed):
    rnd = random.Random(seed)
    if kind == "dust":
        for i in range(60):
            x = (rnd.random() * W + 18 * t * (rnd.random() - 0.5) * 3) % W; y = (rnd.random() * H - 25 * t * (0.3 + rnd.random())) % H
            r = 2 + 4 * rnd.random(); a = 0.25 + 0.35 * abs(math.sin(t * 1.3 + i))
            ctx.arc(x, y, r, 0, 6.283); ctx.set_source_rgba(1, 0.93, 0.75, a); ctx.fill()
    elif kind == "rain":
        ctx.set_line_width(2.2)
        for i in range(140):
            x = (rnd.random() * W * 1.2 - 140 * t * 6 * (0.8 + rnd.random() * 0.4)) % (W * 1.2); y = (rnd.random() * H + 2200 * t * (0.8 + 0.4 * rnd.random())) % H
            ctx.move_to(x, y); ctx.line_to(x - 12, y + 55); ctx.set_source_rgba(0.8, 0.85, 1, 0.35); ctx.stroke()
    elif kind == "leaves":
        for i in range(22):
            sp = 0.5 + rnd.random(); x = (rnd.random() * W + 60 * math.sin(t * sp + i) + 40 * t) % W; y = (rnd.random() * H + 110 * t * sp) % H
            ctx.save(); ctx.translate(x, y); ctx.rotate(t * sp * 2 + i); ctx.scale(1, 0.5)
            ctx.arc(0, 0, 11 + 6 * rnd.random(), 0, 6.283); ctx.restore()
            ctx.set_source_rgba(*[(0.85, 0.45, 0.15), (0.9, 0.65, 0.2), (0.7, 0.3, 0.15)][i % 3], 0.85); ctx.fill()
    elif kind == "snow":
        for i in range(120):
            x = (rnd.random() * W + 30 * math.sin(t + i)) % W; y = (rnd.random() * H + 140 * t * (0.5 + rnd.random())) % H
            ctx.arc(x, y, 2 + 3 * rnd.random(), 0, 6.283); ctx.set_source_rgba(1, 1, 1, 0.8); ctx.fill()


def phone_msg(ctx, lt, sender, lines, y=760):
    """phone screen with incoming messages popping in"""
    ctx.save(); ctx.translate(540, y)
    a = back_out(clamp(lt / 0.35)); ctx.scale(a, a)
    ctx.rectangle(-W, -H, 2 * W, 2 * H); ctx.set_source_rgba(0, 0, 0, 0.25); ctx.fill()
    def rr(x, y_, w, h, r):
        ctx.new_sub_path(); ctx.arc(x + w - r, y_ + r, r, -1.571, 0); ctx.arc(x + w - r, y_ + h - r, r, 0, 1.571)
        ctx.arc(x + r, y_ + h - r, r, 1.571, 3.142); ctx.arc(x + r, y_ + r, r, 3.142, 4.712); ctx.close_path()
    rr(-330, -520, 660, 1040, 70); ctx.set_source_rgb(0.08, 0.08, 0.1); ctx.fill()
    rr(-305, -495, 610, 990, 52); ctx.set_source_rgb(0.95, 0.95, 0.97); ctx.fill()
    ctx.rectangle(-305, -470, 610, 120); ctx.set_source_rgb(0.9, 0.9, 0.93); ctx.fill()
    ctx.select_font_face("Poppins", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    ctx.arc(0, -430, 34, 0, 6.283); ctx.set_source_rgb(0.55, 0.55, 0.6); ctx.fill()
    ctx.set_font_size(36); e = ctx.text_extents(sender[:1]); ctx.move_to(-e.width / 2 - e.x_bearing, -417); ctx.set_source_rgb(1, 1, 1); ctx.show_text(sender[:1])
    ctx.set_font_size(40); e = ctx.text_extents(sender); ctx.move_to(-e.width / 2, -362); ctx.set_source_rgb(0.15, 0.15, 0.2); ctx.show_text(sender)
    yy = -290
    for i, (t0, txt) in enumerate(lines):
        if lt < t0: continue
        b = back_out(clamp((lt - t0) / 0.25))
        ctx.save(); ctx.translate(-280, yy); ctx.scale(b, b)
        ctx.set_font_size(54); words = txt.split(); rows = [""]
        for w_ in words:
            if ctx.text_extents((rows[-1] + " " + w_).strip()).width > 470: rows.append(w_)
            else: rows[-1] = (rows[-1] + " " + w_).strip()
        hh = 40 + 66 * len(rows); ww = max(ctx.text_extents(r).width for r in rows) + 60
        rr(0, 0, ww, hh, 30); ctx.set_source_rgb(0.86, 0.86, 0.9); ctx.fill()
        for k, r in enumerate(rows): ctx.move_to(30, 76 + 66 * k); ctx.set_source_rgb(0.08, 0.08, 0.1); ctx.show_text(r)
        ctx.restore(); yy += hh + 26
    ctx.restore()


def big_text(ctx, s_, y, size, col, stroke=22):
    ctx.save(); ctx.select_font_face("Poppins", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(size)
    e = ctx.text_extents(s_); k = min(1.0, 980 / max(1, e.x_advance)); ctx.translate(540, y); ctx.scale(k, k)
    ctx.new_path(); ctx.move_to(-e.x_advance / 2, size * 0.35); ctx.text_path(s_)
    ctx.set_source_rgb(0, 0, 0); ctx.set_line_width(stroke); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke_preserve()
    ctx.set_source_rgb(*col); ctx.fill(); ctx.restore()


def header(ctx):
    if not HEADER: return
    ctx.save(); ctx.select_font_face("Poppins", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(30)
    a, b = HEADER; ea, eb = ctx.text_extents(a), ctx.text_extents(b)
    wa, wb = ea.x_advance + 44, eb.x_advance + 36; x0 = 540 - (wa + wb + 12) / 2; y0 = 60
    for x, w_, txt, bg, fg in ((x0, wa, a, (0, 0, 0, 0.55), (1, 1, 1)), (x0 + wa + 12, wb, b, (0.85, 0.12, 0.15, 0.95), (1, 1, 1))):
        r = 26; ctx.new_sub_path(); ctx.arc(x + w_ - r, y0 + r, r, -1.571, 1.571); ctx.arc(x + r, y0 + r, r, 1.571, 4.712); ctx.close_path()
        ctx.set_source_rgba(*bg); ctx.fill(); ctx.move_to(x + 20 if txt == a else x + 18, y0 + 37); ctx.set_source_rgb(*fg); ctx.show_text(txt)
    ctx.restore()


def frame(ctx, t):
    k = max(i for i in range(len(SHOTS)) if T0[i] <= t + 1e-6)
    sid, sc, cut, refs, prompt, move, fx = SHOTS[k]
    d = T0[k + 1] - T0[k]; lt = t - T0[k]; u = sm(clamp(lt / max(0.1, d)))
    if move == "in_fast": u = 1 - (1 - clamp(lt / max(0.1, d))) ** 3
    (z0, x0, y0), (z1, x1, y1) = MOVES[move]
    z = z0 + (z1 - z0) * u; dx = x0 + (x1 - x0) * u; dy = y0 + (y1 - y0) * u
    names = [fxname(f) for f in fx]
    if "shake" in names: dx += 7 * math.sin(lt * 37) + 4 * math.sin(lt * 23); dy += 6 * math.cos(lt * 31)
    else: dx += 2.5 * math.sin(lt * 1.7 + k); dy += 2.0 * math.cos(lt * 1.3 + k)     # gentle handheld drift
    img = surf_of(sid); s = max(W / img.get_width(), H / img.get_height()) * z
    ctx.save(); ctx.translate(W / 2 + dx, H / 2 + dy); ctx.scale(s, s); ctx.translate(-img.get_width() / 2, -img.get_height() / 2)
    ctx.set_source_surface(img, 0, 0); ctx.get_source().set_filter(cairo.FILTER_GOOD); ctx.paint(); ctx.restore()
    for f in ("dust", "rain", "leaves", "snow"):
        if f in names: particles(ctx, t, f, hash(sid) % 1000)
    if "flicker" in names:
        fl = 0.25 * (1 if (int(t * 13) % 7 == 0 or int(t * 9) % 11 == 0) else 0); ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(0, 0, 0, fl); ctx.fill()
    if "warm" in names:
        g = cairo.RadialGradient(540, 700, 50, 540, 700, 1300); g.add_color_stop_rgba(0, 1, 0.8, 0.5, 0.18); g.add_color_stop_rgba(1, 1, 0.6, 0.3, 0)
        ctx.set_source(g); ctx.paint()
    if "dark" in names: ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(0, 0, 0.05, 0.3); ctx.fill()
    if "flash" in names and lt < 0.35: ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(1, 1, 1, 1 - lt / 0.35); ctx.fill()
    pm = fxarg(fx, "msg")
    if pm: phone_msg(ctx, lt, pm[0], pm[1])
    # vignette + grain-ish
    g = cairo.RadialGradient(540, 960, 600, 540, 960, 1250); g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, 0.45)
    ctx.set_source(g); ctx.paint()
    # captions
    if t < END_T and t >= HOOK_T - 0.2:
        cur = next((w for w in WORDS if w[0] - 0.04 <= t < w[1]), None)
        if cur:
            word = cur[2].upper().strip(",.?!"); pp = back_out(clamp((t - cur[0] + 0.04) / 0.1))
            ctx.save(); ctx.select_font_face("Poppins", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(104)
            e = ctx.text_extents(word); kk = min(1.0, 940 / max(1, e.x_advance)) * (0.75 + 0.25 * pp)
            ctx.translate(540, 1390); ctx.scale(kk, kk)
            ctx.new_path(); ctx.move_to(-e.x_advance / 2, 8); ctx.text_path(word); ctx.set_source_rgba(0, 0, 0, 0.5); ctx.fill()
            ctx.new_path(); ctx.move_to(-e.x_advance / 2, 0); ctx.text_path(word)
            ctx.set_source_rgb(0, 0, 0); ctx.set_line_width(18); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke_preserve()
            ctx.set_source_rgb(*COLS.get(cur[3], (1, 1, 1))); ctx.fill(); ctx.restore()
    header(ctx)
    if t < HOOK_T and HOOK:
        a = 1 - clamp((t - HOOK_T + 0.25) / 0.25)
        ctx.save(); ctx.push_group(); ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(0, 0, 0, 0.4); ctx.fill()
        for i, (s_, col) in enumerate(HOOK):
            pp = back_out(clamp((t - 0.08 * i) / 0.22)); y = 760 + i * 150
            ctx.save(); ctx.translate(540, y); ctx.scale(pp, pp); ctx.rotate(-0.03); ctx.translate(-540, -y); big_text(ctx, s_, y, 118, col, 26); ctx.restore()
        ctx.pop_group_to_source(); ctx.paint_with_alpha(a); ctx.restore()
    if t >= END_T:
        u = clamp((t - END_T) / 0.4); ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(0, 0, 0, 0.55 * u); ctx.fill()
        ys = [800, 910, 1080, 1160]
        for i, (s_, size, col) in enumerate(END_LINES):
            pp = back_out(clamp((t - END_T - 0.12 * i) / 0.3))
            if pp <= 0: continue
            y = ys[i]; ctx.save(); ctx.translate(540, y); ctx.scale(pp, pp); ctx.translate(-540, -y); big_text(ctx, s_, y, size, col, 18); ctx.restore()


surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
if MODE == "preview":
    os.makedirs(f"{PART}/preview", exist_ok=True)
    for a in sys.argv[3:]:
        ctx = cairo.Context(surf); ctx.set_source_rgb(0, 0, 0); ctx.paint(); frame(ctx, float(a)); surf.write_to_png(f"{PART}/preview/t{float(a):06.2f}.png")
    sys.exit()
if MODE == "render":
    os.makedirs(f"{PART}/scenes", exist_ok=True)
    enc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                            "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", f"{PART}/scenes/video.tmp.mp4"], stdin=subprocess.PIPE)
    for i in range(TOTAL):
        ctx = cairo.Context(surf); ctx.set_source_rgb(0, 0, 0); ctx.paint(); frame(ctx, i / FPS); surf.flush()
        enc.stdin.write(bytes(surf.get_data()))
    enc.stdin.close(); assert enc.wait() == 0
    os.replace(f"{PART}/scenes/video.tmp.mp4", f"{PART}/scenes/video.mp4")
    cuts = {s["id"]: {"cuts": [], "whips": []} for s in TL}
    for t in T0[1:-1]:
        sc = max((s["id"] for s in TL if st[s["id"]] <= t + 1e-6), key=lambda k: st[k])
        cuts[sc]["cuts"].append(round(t - st[sc], 3))
    json.dump(cuts, open(f"{PART}/cuts.json", "w")); print("rendered", TOTAL)
