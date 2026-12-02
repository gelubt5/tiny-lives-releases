"""ToonEngine episode — Povestea Lucrurilor: "Where does tea come from?" (silueta style, 16:9).
International topic (China: Shennong legend, Han tomb, Lu Yu -> Amsterdam -> England). English on-screen text.
python3 episode.py [scene ...]  -> out/sc_XX.mp4   (the English Short uses shorts/ceaiul)
"""
import os, sys, math, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, "..", "..")))
import ep2_sarmale as E
from ep2_sarmale import *  # noqa  (helpers: grad, glow, rect, disc, text, ridge, haze, trees, skyline, ...)
from silueta import Figure

E.NAR = os.path.join(HERE, "nar")
OUT = os.path.join(HERE, "out")


class Painted3(E.Painted):
    def draw(self, ctx, W_, H_, cam, gy, now):
        globals()[self.back](ctx, cam, now)
        if self.props:
            ctx.save()
            world(ctx, cam)
            globals()[self.props](ctx, cam, now)
            ctx.restore()


def make3(back, D, zoom=1.3, props=None, vig=0.5, push=0.06, **kw):
    w = Painted3(back, props, vig, **kw)
    sc = Scene(W, H, fps=30, duration=D, world=w, ground_ratio=GR, bubbles=False)
    sc.music = False
    n = int(D / 0.4) + 1
    for i in range(n):
        sc.camera.at(i * 0.4, [Anchor(0.0)], zoom * (1 + push * i * 0.4 / D))
    return sc, w


def label(now, t, big, small, x=W * 0.5, y=60, col="#efd9a0", sub="#f4ecd8", ctx=None, size=54):
    c = smooth((now - t) / 0.5)
    if c:
        text(ctx, big, x, y, size, col, outline=None, font=SERIF, a=c)
        if small:
            text(ctx, small, x, y + 46, 22, sub, outline=None, font=SERIF, a=c)


def swap_label(ctx, now, t_swap, first, second, **kw):
    c = smooth((now - t_swap) / 0.5)
    f = smooth((now - 0.8) / 0.5) * (1 - c)
    if f:
        text(ctx, first[0], kw.get("x", W * 0.5), kw.get("y", 60), kw.get("size", 54), kw.get("col", "#efd9a0"),
             outline=None, font=SERIF, a=f)
        if first[1]:
            text(ctx, first[1], kw.get("x", W * 0.5), kw.get("y", 60) + 46, 22, kw.get("sub", "#f4ecd8"),
                 outline=None, font=SERIF, a=f)
    if c:
        label(now, t_swap, second[0], second[1], ctx=ctx, **kw)


T = {}

def mug(ctx, x, y, now, col="#8e3a2c", steam=True, a=1.0, s=1.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    rect(ctx, -18, -40, 36, 40, col, a)
    ctx.set_line_width(5)
    ctx.set_source_rgba(*rgb(col), a)
    ctx.arc(20, -22, 10, -math.pi / 2, math.pi / 2)
    ctx.stroke()
    rect(ctx, -16, -40, 32, 6, "#4a2a1a", a)
    if steam:
        ctx.set_line_width(3)
        for k in range(3):
            ph = now * 2 + k * 2.1
            ctx.set_source_rgba(1, 1, 1, 0.25 * a)
            ctx.move_to(-10 + k * 10, -46)
            ctx.curve_to(-16 + k * 10 + 6 * math.sin(ph), -62, -4 + k * 10 - 6 * math.sin(ph), -76,
                         -10 + k * 10, -92)
            ctx.stroke()
    ctx.restore()


def fire(ctx, x, now, a=1.0):
    for k in range(3):
        rect(ctx, x - 40 + k * 26, -10, 34, 10, "#4a3020", a)
    for k in range(5):
        fl = 10 * math.sin(now * 11 + k * 1.7)
        ctx.move_to(x - 30 + k * 15, -8)
        ctx.curve_to(x - 34 + k * 15, -40 - fl, x - 20 + k * 15, -50 - fl, x - 22 + k * 15, -70 - fl)
        ctx.curve_to(x - 14 + k * 15, -46, x - 12 + k * 15, -30, x - 16 + k * 15, -8)
        ctx.close_path()
        ctx.set_source_rgba(1.0, 0.55 + 0.1 * (k % 2), 0.2, 0.85 * a)
        ctx.fill()
    glow(ctx, x, -40, 120, "#ff9a4a", 0.25 * a)


def lamp(ctx, x, y, now, a=1.0):
    ctx.set_line_width(2)
    ctx.set_source_rgba(*rgb("#2a2020"), a)
    ctx.move_to(x, y - 80)
    ctx.line_to(x, y - 20)
    ctx.stroke()
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(1, 1.3)
    disc(ctx, 0, 0, 18, "#c9a24a", a)
    ctx.restore()
    glow(ctx, x, y, 70, "#ffcf7a", (0.35 + 0.05 * math.sin(now * 7)) * a)



# ------------------------------------------------------------------ props (world space, y up = negative)


def teapot(ctx, x, y, now, col="#7a4a36", a=1.0, s=1.0, steam=True):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    ctx.save()
    ctx.translate(0, -26)
    ctx.scale(1.0, 0.72)
    disc(ctx, 0, 0, 34, col, a)
    ctx.restore()
    rect(ctx, -14, -56, 28, 8, col, a)
    disc(ctx, 0, -60, 6, col, a)
    ctx.set_line_width(7)
    ctx.set_line_cap(1)
    ctx.set_source_rgba(*rgb(col), a)
    ctx.move_to(28, -30)
    ctx.curve_to(44, -36, 50, -48, 58, -56)  # spout
    ctx.stroke()
    ctx.set_line_width(5)
    ctx.arc(-38, -28, 13, math.pi * 0.5, math.pi * 1.5)  # handle
    ctx.stroke()
    if steam:
        ctx.set_line_width(3)
        for k in range(2):
            ph = now * 2 + k * 2
            ctx.set_source_rgba(1, 1, 1, 0.25 * a)
            ctx.move_to(58 + k * 6, -62)
            ctx.curve_to(52 + 6 * math.sin(ph), -80, 66 - 6 * math.sin(ph), -96, 58, -114)
            ctx.stroke()
    ctx.restore()


def bowl(ctx, x, y, a=1.0, s=1.0, col="#e8e4dc"):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    ctx.move_to(-16, -16)
    ctx.curve_to(-14, 2, 14, 2, 16, -16)
    ctx.close_path()
    ctx.set_source_rgba(*rgb(col), a)
    ctx.fill()
    rect(ctx, -15, -17, 30, 3, "#7a8a3a", a)
    ctx.restore()


def tea_bush(ctx, x, now, s=1.0, a=1.0, seed=1):
    r = random.Random(seed)
    ctx.save()
    ctx.translate(x, 0)
    ctx.scale(s, s)
    sw = 2 * math.sin(now * 0.9 + x)
    for dx, dy, rr, c in ((-50, -50, 46, "#2f4a32"), (50, -56, 48, "#3a5a3a"), (0, -96, 56, "#34523a"),
                          (-36, -120, 36, "#3d6040"), (34, -126, 38, "#2f4a32")):
        disc(ctx, dx + sw, dy, rr, c, a)
    for i in range(22):  # bright young leaves on top
        bx, by = r.uniform(-70, 70), r.uniform(-160, -60)
        leaf(ctx, bx + sw, by, r.uniform(0, 6.28), 1.0, "#7aa04a", a)
    ctx.restore()


def leaf(ctx, x, y, rot, s=1.0, col="#7aa04a", a=1.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(s, s)
    ctx.move_to(-10, 0)
    ctx.curve_to(-4, -7, 4, -7, 10, 0)
    ctx.curve_to(4, 7, -4, 7, -10, 0)
    ctx.set_source_rgba(*rgb(col), a)
    ctx.fill()
    ctx.restore()


def flying_leaves(ctx, now, t0, x0, x1, y1, n=6, a=1.0):
    for k in range(n):
        p = smooth((now - t0 - k * 0.18) / 1.6)
        if p <= 0:
            continue
        x = x0 + (x1 - x0) * p + 20 * math.sin(k)
        y = -170 - 120 * math.sin(p * math.pi) * (1 - 0.4 * (k % 2)) + (y1 + 170) * p
        leaf(ctx, x, y, now * 4 + k, 1.3, "#7aa04a", a * (1 - 0.6 * smooth((now - t0 - 2.2 - k * 0.18) / 0.5)))


def jar(ctx, x, y, a=1.0, s=1.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    ctx.move_to(-22, 0)
    ctx.curve_to(-40, -30, -30, -60, -14, -66)
    ctx.line_to(14, -66)
    ctx.curve_to(30, -60, 40, -30, 22, 0)
    ctx.close_path()
    ctx.set_source_rgba(*rgb("#8a6a4a"), a)
    ctx.fill()
    rect(ctx, -16, -74, 32, 10, "#6a4a32", a)
    ctx.restore()


def scroll(ctx, x, y, w, h, a=1.0, title=None):
    rect(ctx, x - w / 2, y, w, h, "#e8dcc0", a)
    rect(ctx, x - w / 2 - 8, y - 6, w + 16, 10, "#6a3a22", a)
    rect(ctx, x - w / 2 - 8, y + h - 4, w + 16, 10, "#6a3a22", a)
    for k in range(5):  # brush lines
        rect(ctx, x - w / 2 + 16 + k * (w - 32) / 5, y + 18, 5, h - 36, "#2a2220", 0.55 * a)


def ship(ctx, x, y, now, a=1.0, s=1.0):
    ctx.save()
    ctx.translate(x, y + 3 * math.sin(now * 2))
    ctx.rotate(0.02 * math.sin(now * 1.6))
    ctx.scale(s, s)
    ctx.move_to(-120, -40)
    ctx.line_to(120, -40)
    ctx.line_to(140, -80)
    ctx.line_to(100, -40)
    ctx.line_to(80, 0)
    ctx.line_to(-90, 0)
    ctx.line_to(-130, -70)
    ctx.close_path()
    ctx.set_source_rgba(*rgb("#4a3022"), a)
    ctx.fill()
    rect(ctx, -110, -46, 220, 6, "#c9a24a", a)
    for mx, mh in ((-50, 200), (30, 230), (90, 150)):
        rect(ctx, mx - 3, -40 - mh, 6, mh, "#3a2a22", a)
        ctx.move_to(mx - 44, -40 - mh + 30)
        ctx.curve_to(mx - 10, -40 - mh + 50, mx - 10, -40 - mh * 0.4, mx - 44, -40 - mh * 0.35)
        ctx.line_to(mx + 44, -40 - mh * 0.35)
        ctx.curve_to(mx + 10, -40 - mh * 0.4, mx + 10, -40 - mh + 50, mx + 44, -40 - mh + 30)
        ctx.close_path()
        ctx.set_source_rgba(*rgb("#e8dcc0"), 0.92 * a)
        ctx.fill()
    rect(ctx, 30, -290, 30, 14, "#c0502a", a)  # flag
    ctx.restore()


def chest(ctx, x, a=1.0, open_=0.0, lab="TEA"):
    rect(ctx, x - 40, -50, 80, 50, "#6a4a2a", a)
    rect(ctx, x - 40, -30, 80, 4, "#3a2a1a", a)
    text(ctx, lab, x, -14, 16, "#efd9a0", outline=None, font=SERIF, a=a, shadow=False)
    ctx.save()
    ctx.translate(x - 40, -50)
    ctx.rotate(-1.2 * open_)
    rect(ctx, 0, -12, 80, 12, "#7a5a32", a)
    ctx.restore()
    if open_ > 0.3:
        for k in range(6):
            leaf(ctx, x - 25 + k * 10, -56, k, 1.0, "#5a7a3a", a)


def chandelier(ctx, x, y, now, a=1.0):
    ctx.set_line_width(2)
    ctx.set_source_rgba(*rgb("#2a2020"), a)
    ctx.move_to(x, 0)
    ctx.line_to(x, y)
    ctx.stroke()
    rect(ctx, x - 50, y, 100, 6, "#c9a24a", a)
    for k in range(5):
        cx = x - 44 + k * 22
        rect(ctx, cx - 2, y - 14, 4, 14, "#f4ecd8", a)
        glow(ctx, cx, y - 18, 26, "#ffcf7a", (0.5 + 0.1 * math.sin(now * 8 + k)) * a)


# ------------------------------------------------------------------ backgrounds (screen space)


def bg_teahouse(ctx, now):
    """Today: a cosy cafe counter with a tea menu."""
    grad(ctx, [(0, "#34383a"), (1, "#45463e")], 0, GY)
    for i in range(0, W, 48):
        rect(ctx, i, 0, 2, GY - 170, "#000000", 0.08)
    rect(ctx, 90, 70, 330, 190, "#23201f")
    rect(ctx, 90, 70, 330, 8, "#6a4a30")
    text(ctx, "TEA", 255, 120, 40, "#e8e4dc", outline=None, font=SERIF, a=0.85)
    for k, s_ in enumerate(("GREEN", "BLACK", "OOLONG")):
        text(ctx, s_, 255, 170 + k * 30, 16, "#e8e4dc", outline=None, font=SERIF, a=0.7)
    rect(ctx, 840, 80, 300, 220, "#2a2a32")
    ctx.save()
    ctx.rectangle(852, 92, 276, 196)
    ctx.clip()
    grad(ctx, [(0, "#8a9ab0"), (1, "#e8c8a0")], 92, 288)
    glow(ctx, 990, 280, 90, "#ffe0a0", 0.7)
    for k in range(9):
        hh = 30 + (k * 37) % 80
        rect(ctx, 852 + k * 32, 288 - hh, 26, hh, "#5a5a66", 0.8)
    ctx.restore()
    rect(ctx, 986, 80, 8, 220, "#2a2a32")
    rect(ctx, 0, GY - 160, W, 14, "#7a6a4a")
    rect(ctx, 0, GY - 146, W, 142, "#33302a")
    for i in range(0, W, 120):
        rect(ctx, i + 4, GY - 136, 112, 122, "#3d3a30")
    rect(ctx, 0, GY - 4, W, H - GY + 4, "#2a2622")
    glow(ctx, W * 0.75, 200, 420, "#ffcf9a", 0.14)


def peaks(ctx, base, col, seed, a=1.0, hmin=120, hmax=260):
    r = random.Random(seed)
    x = -60
    while x < W + 60:
        w_ = r.uniform(90, 160)
        h_ = r.uniform(hmin, hmax)
        ctx.move_to(x, base)
        ctx.curve_to(x + w_ * 0.05, base - h_ * 0.9, x + w_ * 0.25, base - h_, x + w_ * 0.5, base - h_)
        ctx.curve_to(x + w_ * 0.75, base - h_, x + w_ * 0.95, base - h_ * 0.9, x + w_, base)
        ctx.close_path()
        ctx.set_source_rgba(*rgb(col), a)
        ctx.fill()
        x += w_ * r.uniform(0.6, 0.9)


def pavilion(ctx, x, base, s=1.0, col="#6e2a22", roof="#2a2a30"):
    ctx.save()
    ctx.translate(x, base)
    ctx.scale(s, s)
    rect(ctx, -70, -14, 140, 14, "#8a7a6a")
    for px in (-56, 46):
        rect(ctx, px, -110, 10, 96, col)
    ctx.move_to(-110, -100)
    ctx.curve_to(-70, -112, -50, -150, 0, -160)
    ctx.curve_to(50, -150, 70, -112, 110, -100)
    ctx.curve_to(80, -118, -80, -118, -110, -100)
    ctx.set_source_rgb(*rgb(roof))
    ctx.fill()
    ctx.restore()


def bg_china(ctx, now):
    grad(ctx, [(0, "#8aa0a0"), (0.6, "#e0d8bc"), (1, "#d8d0b0")])
    glow(ctx, W * 0.78, 120, 200, "#fff1cf", 0.6)
    peaks(ctx, GY - 160, "#9aa8a2", 2, 0.7, 180, 300)
    haze(ctx, GY - 200, 90, "#e4e0cc", 0.55)
    peaks(ctx, GY - 90, "#6e8a78", 5, 0.9, 120, 220)
    haze(ctx, GY - 110, 60, "#e4e0cc", 0.35)
    pavilion(ctx, W * 0.6, GY - 80, 0.7)
    trees(ctx, GY - 50, "#4a6444", 4, 30, 16, 40)
    rect(ctx, 0, GY - 50, W, 50, "#7a8a58")
    rect(ctx, 0, GY - 4, W, H - GY + 4, "#5e6a42")


def bg_tomb(ctx, now):
    """An archaeological dig: earth walls, ropes, work lamps."""
    grad(ctx, [(0, "#3a2e28"), (1, "#5a4434")], 0, GY)
    for k in range(7):
        rect(ctx, 0, 60 + k * 70, W, 3, "#2a201a", 0.5)
    r = random.Random(4)
    for _ in range(60):
        disc(ctx, r.uniform(0, W), r.uniform(40, GY - 60), r.uniform(2, 6), "#6a5444", 0.5)
    for x in (200, 640, 1080):
        ctx.set_line_width(2)
        ctx.set_source_rgba(*rgb("#d8c8a0"), 0.6)
        ctx.move_to(x - 120, 40)
        ctx.curve_to(x - 40, 80, x + 40, 80, x + 120, 40)
        ctx.stroke()
        glow(ctx, x, 70, 120, "#ffe0a0", 0.25 + 0.03 * math.sin(now * 6 + x))
        disc(ctx, x, 66, 8, "#fff1cf", 0.9)
    rect(ctx, 0, GY - 30, W, 30, "#6a5040")
    rect(ctx, 0, GY - 4, W, H - GY + 4, "#4a3628")


def bg_study(ctx, now):
    """A Tang-era scholar's room: red pillars, a round moon window on misty mountains."""
    plaster(ctx, 0, 0, W, GY, "#d8c8a8", 7, 0.07)
    ctx.save()
    ctx.arc(W * 0.5, 265, 140, 0, 2 * math.pi)
    ctx.clip()
    grad(ctx, [(0, "#9ab0b0"), (1, "#e8dcc0")], 80, 380)
    peaks(ctx, 380, "#7a9488", 8, 0.9, 120, 200)
    haze(ctx, 330, 50, "#eae4d0", 0.5)
    ctx.restore()
    ctx.set_line_width(14)
    ctx.set_source_rgb(*rgb("#4a2a22"))
    ctx.arc(W * 0.5, 265, 140, 0, 2 * math.pi)
    ctx.stroke()
    for x in (90, W - 130):
        rect(ctx, x, 0, 40, GY, "#7a2a22")
    rect(ctx, 0, 0, W, 30, "#3a2a24")
    rect(ctx, 0, GY - 60, W, 60, "#5a4030")
    rect(ctx, 0, GY - 4, W, H - GY + 4, "#3a2a22")
    glow(ctx, W * 0.5, GY - 200, 420, "#ffcf8a", 0.15)


def bg_sea2(ctx, now):
    grad(ctx, [(0, "#5a7a9a"), (0.55, "#d8cfb4"), (1, "#d8cfb4")])
    glow(ctx, W * 0.5, GY - 260, 260, "#fff1cf", 0.5)
    for k in range(9):
        rect(ctx, 0, GY - 220 + k * 25, W, 25, "#3a6a8a" if k % 2 else "#4a7a96")
        for i in range(12):
            xx = ((i * 110 + now * 40 + k * 30) % (W + 40)) - 20
            rect(ctx, xx, GY - 210 + k * 25, 30, 3, "#e8eef0", 0.4)
    rect(ctx, 0, GY - 4, W, H - GY + 4, "#2e4a60")


def dutch_houses(ctx, base, seed=3):
    r = random.Random(seed)
    cols = ("#7a3a2a", "#5a3a2e", "#8a5a3a", "#4a3a3a", "#9a6a4a")
    x = -10
    i = 0
    while x < W + 20:
        w_ = r.uniform(80, 110)
        h_ = r.uniform(200, 280)
        col = cols[i % len(cols)]
        rect(ctx, x, base - h_, w_, h_, col)
        st = w_ / 6  # stepped gable
        for k in range(3):
            rect(ctx, x + k * st, base - h_ - (k + 1) * 22, w_ - 2 * k * st, 22, col)
        for j in range(3):
            for q in range(2):
                rect(ctx, x + 14 + q * (w_ - 44), base - h_ + 20 + j * 62, 16, 34, "#e8dcc0", 0.55)
        x += w_ + 2
        i += 1


def bg_amsterdam(ctx, now):
    grad(ctx, [(0, "#7a8ea8"), (0.7, "#d8d4c4"), (1, "#d8d4c4")])
    glow(ctx, W * 0.2, 110, 200, "#fff1cf", 0.35)
    dutch_houses(ctx, GY - 120, 6)
    haze(ctx, GY - 200, 70, "#e8e4dc", 0.25)
    for k in range(4):  # canal
        rect(ctx, 0, GY - 120 + k * 16, W, 16, "#3a5a6a" if k % 2 else "#46687a")
        for i in range(9):
            xx = ((i * 150 + now * 24 + k * 40) % (W + 40)) - 20
            rect(ctx, xx, GY - 114 + k * 16, 40, 2, "#e8eef0", 0.35)
    rect(ctx, 0, GY - 56, W, 56, "#8a7a6a")
    for i in range(0, W, 36):
        rect(ctx, i, GY - 56, 2, 56, "#000000", 0.12)
    rect(ctx, 0, GY - 4, W, H - GY + 4, "#6a5a4e")


def bg_court(ctx, now):
    """An English palace hall: wood panels, tall windows, portraits."""
    grad(ctx, [(0, "#3a2a2a"), (1, "#4a3430")], 0, GY)
    for x in (60, 1040):
        rect(ctx, x, 60, 180, 330, "#2a2228")
        ctx.save()
        ctx.rectangle(x + 10, 70, 160, 310)
        ctx.clip()
        grad(ctx, [(0, "#9ab0c4"), (1, "#e8dcc0")], 70, 380)
        trees(ctx, 380, "#6a8a6a", 2 + x, 10, 30, 70)
        ctx.restore()
        for k in range(3):
            rect(ctx, x + 10, 70 + k * 104, 160, 3, "#2a2228")
        rect(ctx, x + 88, 70, 4, 310, "#2a2228")
    for x in (380, 760):  # portraits
        rect(ctx, x, 110, 140, 170, "#c9a24a")
        rect(ctx, x + 10, 120, 120, 150, "#3a3436")
        disc(ctx, x + 70, 180, 26, "#6a5a50")
        rect(ctx, x + 36, 206, 68, 64, "#5a2a2a")
    for i in range(0, W, 80):
        rect(ctx, i, GY - 170, 76, 166, "#5a3a2a")
        rect(ctx, i + 8, GY - 160, 60, 146, "#4a3024")
    rect(ctx, 0, GY - 4, W, H - GY + 4, "#2e2228")
    glow(ctx, W / 2, 200, 480, "#ffcf8a", 0.18)


# ------------------------------------------------------------------ scene backgrounds


def bg0(ctx, cam, now):
    bg_teahouse(ctx, now)


def bg1(ctx, cam, now):
    bg_china(ctx, now)
    label(now, 0.8, "CHINA", "THE LEGEND OF SHENNONG", x=W * 0.5, y=60, col="#3a2a22", sub="#2a2220", ctx=ctx)


def bg2(ctx, cam, now):
    t = T.get("late", 99)
    if now < t:
        bg_china(ctx, now)
        label(now, 0.4, "LEGEND SAYS...", "", x=W * 0.5, y=60, col="#3a2a22", ctx=ctx)
    else:
        bg_tomb(ctx, now)
        label(now, t, "XI'AN, CHINA", "THE TOMB OF EMPEROR JING", x=W * 0.5, y=150, ctx=ctx)


def bg3(ctx, cam, now):
    bg_study(ctx, now)
    label(now, 0.8, "TANG DYNASTY, 700s", "THE SCHOLAR LU YU", x=W * 0.5, y=40, col="#2a1a14", sub="#1d1410",
          ctx=ctx, size=46)


def bg4(ctx, cam, now):
    t = T.get("late", 99)
    if now < t:
        bg_sea2(ctx, now)
        text(ctx, "CHINA", 110, 90, 30, "#3a2a22", outline=None, font=SERIF, a=smooth((now - 0.4) / 0.5))
        text(ctx, "AMSTERDAM", W - 150, 90, 30, "#3a2a22", outline=None, font=SERIF, a=smooth((now - 0.4) / 0.5))
    else:
        bg_amsterdam(ctx, now)
        label(now, t, "AMSTERDAM", "EARLY 1600s", x=W * 0.5, y=60, col="#2a2220", sub="#2a2220", ctx=ctx)


def bg5(ctx, cam, now):
    bg_court(ctx, now)
    label(now, 0.8, "ENGLAND, 1662", "CATHERINE OF BRAGANZA", x=W * 0.5, y=50, ctx=ctx, size=48)


def bg6(ctx, cam, now):
    bg_teahouse(ctx, now)


# ------------------------------------------------------------------ foregrounds


def fg0(ctx, cam, now):
    teapot(ctx, -40, -146, now, "#5a6a4a")
    bowl(ctx, 40, -146)


def fg1(ctx, cam, now):
    tea_bush(ctx, -380, now, 1.1, seed=2)
    tea_bush(ctx, -230, now, 0.8, seed=5)
    fire(ctx, 180, now)
    pot(ctx, 180, -40, now, 0.8)
    t = T.get("wind", 99)
    if now > t - 0.6:
        for k in range(6):  # wind lines
            p = ((now - t) * 0.9 + k / 6) % 1
            rect(ctx, -500 + 900 * p, -300 + k * 30, 70, 3, "#ffffff", 0.25 * smooth((now - t + 0.6) / 0.5))
    flying_leaves(ctx, now, t, -300, 180, -110)


def fg2(ctx, cam, now):
    t = T.get("late", 99)
    if now < t:
        tea_bush(ctx, -380, now, 1.0, seed=2)
        fire(ctx, 180, now)
        pot(ctx, 180, -40, now, 0.8)
    else:
        rect(ctx, -140, -60, 280, 60, "#6a5040")
        k = smooth((now - t - 0.6) / 0.6)
        jar(ctx, 0, -60, 1.0, 1.1)
        if k:
            glow(ctx, 0, -110, 120, "#ffe0a0", 0.35 * k)
            for i in range(7):
                leaf(ctx, -30 + i * 10, -150 - 8 * math.sin(i), i, 1.0, "#3a4a2a", k)


def fg3(ctx, cam, now):
    rect(ctx, -60, -90, 360, 16, "#4a2a1e")  # low desk
    for x in (-50, 280):
        rect(ctx, x, -76, 12, 76, "#3a2218")
    teapot(ctx, 30, -90, now, "#7a4a36", s=0.7)
    bowl(ctx, 90, -90, s=0.8)
    t = T.get("scroll", 99)
    k = smooth((now - t) / 0.8)
    if k:
        ctx.save()
        ctx.translate(250, -330)
        scroll(ctx, 0, 0, 150, 200 * k, a=1.0)
        ctx.restore()


def fg4(ctx, cam, now):
    t = T.get("late", 99)
    if now < t:
        p = smooth((now - 0.4) / max(0.1, t - 0.8))
        ship(ctx, -380 + 760 * p, -40, now, 1.0, 0.9)
    else:
        for i, x in enumerate((60, 160, 260)):
            chest(ctx, x, 1.0, smooth((now - t - 1.2 - i * 0.3) / 0.6))


def fg5(ctx, cam, now):
    chandelier(ctx, -260, -440, now)
    chandelier(ctx, 260, -440, now)
    rect(ctx, -120, -90, 240, 14, "#e8e4dc")  # tea table
    rect(ctx, -100, -76, 10, 76, "#3a2a22")
    rect(ctx, 90, -76, 10, 76, "#3a2a22")
    teapot(ctx, -40, -90, now, "#e8e4dc", s=0.7)
    bowl(ctx, 40, -90, s=0.8)


def fg6(ctx, cam, now):
    teapot(ctx, -60, -146, now, "#5a6a4a")
    bowl(ctx, 10, -146)
    mug(ctx, 90, -146, now, "#8e3a2c")


# ------------------------------------------------------------------ cast (dress by country and era)


def drinker(x, face=1):
    return Figure(x=x, face=face, shirt="#7a6a8a", pants="#3a3a4a", name="Drinker")


def barista(x, face=1):
    return Figure(x=x, face=face, shirt="#e8e4dc", apron="#3a4a3a", pants="#2a2a3a", hair="bun", scale=0.95,
                  name="Barista")


def shennong(x, face=1):
    # legendary Chinese ruler: long yellow robe, hair in a topknot, long beard
    return Figure(x=x, face=face, shirt="#c9a24a", skirt="#b08a3a", belt="#6e2a22", hair="bun", beard=True,
                  name="Shennong")


def digger(x, face=1, shirt="#a89a6a"):
    return Figure(x=x, face=face, shirt=shirt, pants="#4a4a3a", hat="clop", hat_color="#c9b080", scale=0.95,
                  name="Archaeologist")


def luyu(x, face=1):
    return Figure(x=x, face=face, shirt="#5a6a7a", skirt="#4a5a6a", belt="#2a2a30", hair="bun", beard=True,
                  name="LuYu")


def dutch(x, face=1, coat="#2a2228"):
    return Figure(x=x, face=face, shirt="#e8e4dc", band="#e8e4dc", vest=coat, pants="#2a2228", hat="tophat",
                  hat_color="#1d1a21", mustache=True, name="Merchant")


def catherine(x, face=1):
    return Figure(x=x, face=face, shirt="#d8c8b0", skirt="#4a6a8a", vest="#4a6a8a", hair="bun", hat="crown",
                  hat_color="#c9a24a", scale=0.95, name="Catherine")


def charles(x, face=1):
    return Figure(x=x, face=face, shirt="#e8e4dc", vest="#6e2420", pants="#2a2228", hat="crown",
                  hat_color="#c9a24a", mustache=True, name="Charles")


# ------------------------------------------------------------------ scenes


def s0(D):
    T.clear()
    T["acc"] = D * 0.3
    sc, w = make3("bg0", D, 1.3, "fg0", 0.55)
    a = add(sc, drinker(-220, 1))
    b = add(sc, barista(320, -1))
    b.do("offer", 0.6, 1.6)
    a.do("eat", 1.2, 1.2)
    a.feel("surprised", T["acc"], 2.4).do("shock", T["acc"], 1.2)
    w.pop(T["acc"] + 0.2, 2.6, "AN ACCIDENT?!", W * 0.5, 150, 60, 0.04, "#ffe7a0")
    a.do("think", D - 3.4, 3.0)
    w.pop(D - 2.6, 2.5, "WHERE DOES TEA COME FROM?", W / 2, H - 70, 50, -0.02, "#efd9a0")
    return sc


def s1(D):
    T.clear()
    T["wind"] = D * 0.45
    sc, w = make3("bg1", D, 1.3, "fg1", 0.55)
    s = add(sc, shennong(380, -1))
    s.do("stir", 1.0, 2.4)
    w.pop(T["wind"] + 0.2, 2.0, "WHOOSH!", W * 0.32, 200, 58, -0.08, "#ffe7a0")
    s.feel("surprised", T["wind"] + 1.6, 2.6).do("point", T["wind"] + 1.8, 1.6)
    w.pop(T["wind"] + 2.2, 2.4, "LEAVES?!", W * 0.62, H - 80, 54, 0.03)
    return sc


def s2(D):
    T.clear()
    T["late"] = D * 0.38
    sc, w = make3("bg2", D, 1.3, "fg2", 0.55)
    s = add(sc, shennong(380, -1))
    s.do("eat", 0.4, 1.4).feel("happy", 1.4, T["late"] - 1.6)
    w.pop(1.4, 1.6, "MMM!", E.sx(380), 190, 56, -0.06, "#ffe7a0")
    s.walk(T["late"] - 0.1, 0.2, 2000)  # leaves the stage at the cut
    a = add(sc, digger(-900, 1))
    b = add(sc, digger(900, -1, "#8a8a6a"))
    a.walk(T["late"] - 0.05, 0.1, -280)
    b.walk(T["late"] - 0.05, 0.1, 280)
    a.do("point", T["late"] + 0.8, 1.6)
    b.feel("surprised", T["late"] + 1.0, 2.4).do("shock", T["late"] + 1.0, 1.0)
    w.pop(T["late"] + 1.6, 3.0, "OVER 2,000 YEARS OLD!", W * 0.5, H - 80, 50, -0.03, "#ffe7a0")
    return sc


def s3(D):
    T.clear()
    T["scroll"] = D * 0.35
    sc, w = make3("bg3", D, 1.3, "fg3", 0.55)
    l = add(sc, luyu(-200, 1))
    l.do("stir", 0.8, 2.0).do("raise", T["scroll"] + 0.6, 1.6)
    l.feel("happy", T["scroll"] + 0.6, 3.0)
    w.pop(T["scroll"] + 1.0, 3.2, "THE CLASSIC OF TEA", W * 0.5, H - 80, 52, -0.02, "#ffe7a0")
    return sc


def s4(D):
    T.clear()
    T["late"] = D * 0.42
    sc, w = make3("bg4", D, 1.3, "fg4", 0.55)
    a = add(sc, dutch(-900, 1))
    b = add(sc, dutch(-900, 1, "#3a3a4a"))
    a.walk(T["late"] - 0.05, 0.1, -320)
    b.walk(T["late"] - 0.05, 0.1, -180)
    w.pop(1.2, 2.2, "ALL THE WAY TO EUROPE!", W * 0.5, H - 80, 48, -0.03, "#ffe7a0")
    a.do("point", T["late"] + 1.4, 1.4)
    b.do("eat", T["late"] + 2.4, 1.4).feel("happy", T["late"] + 3.2, 2.0)
    w.pop(T["late"] + 1.6, 2.2, "TEA FROM CHINA!", W * 0.76, 330, 50, 0.04)
    w.pop(D - 2.4, 2.2, "FIRST TASTE!", W * 0.5, H - 80, 54, -0.03, "#ffe7a0")
    return sc


def s5(D):
    T.clear()
    sc, w = make3("bg5", D, 1.3, "fg5", 0.55)
    c = add(sc, catherine(-260, 1))
    k = add(sc, charles(280, -1))
    c.do("offer", 1.0, 1.8).talk(1.0, 1.4)
    w.pop(1.4, 2.4, "TEA, ANYONE?", E.sx(-260), 175, 48, -0.05, "#ffe7a0")
    k.do("eat", 3.2, 1.4).feel("happy", 4.0, 2.4)
    w.pop(D * 0.62, 2.8, "SO FASHIONABLE!", W * 0.5, H - 80, 54, 0.03, "#efd9a0")
    return sc


def s6(D):
    T.clear()
    sc, w = make3("bg6", D, 1.3, "fg6", 0.55)
    a = add(sc, drinker(-240, 1))
    b = add(sc, barista(330, -1))
    a.do("shrug", 0.4, 1.6)
    b.do("point", 1.0, 1.4)
    w.pop(0.3, D - 0.5, "TEAM TEA OR TEAM COFFEE?", W / 2, H - 70, 50, -0.02, "#efd9a0")
    return sc


SCENES = [s0, s1, s2, s3, s4, s5, s6]
if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    idx = [int(a) for a in sys.argv[1:] if a.isdigit()] or range(len(SCENES))
    for i in idx:
        D = E.nar_len(i) + E.PAD + 0.4
        sc = SCENES[i](D)
        n = int(D * 30)
        sc.render(os.path.join(OUT, f"sc_{i:02d}.mp4"), workers=2,
                  preview_png={f: os.path.join(OUT, f"p{i:02d}_{k}.png") for k, f in enumerate((45, n // 2, int(n * 0.75)))})
        print("scene", i, "ok", round(D, 2))
