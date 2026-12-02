"""ToonEngine episode — Povestea Lucrurilor: "Where does ketchup come from?" (silueta style, 16:9).
International topic (southern China ke-tsiap fish sauce -> 1600s sailors -> England 1727 -> Philadelphia 1812 James Mease -> Heinz 1876).
English on-screen text. python3 episode.py [scene ...] -> out/sc_XX.mp4 (the English Short uses shorts/ketchupul)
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


class Fig(Figure):
    """Figure with extra hats for international casts: cone (Asian straw hat), tricorn, cap (flat cap),
    paper (diner paper hat), bonnet (woman's cap)."""

    def __init__(self, *a, hat2=None, hat2_color="#b8955a", **k):
        super().__init__(*a, **k)
        self.hat2, self.hat2_color = hat2, hat2_color

    def _draw_head(self, ctx, now, feel, fw, talk):
        super()._draw_head(ctx, now, feel, fw, talk)
        if not self.hat2:
            return
        ctx.save()
        ctx.translate(4, -34)
        c = rgb(self.hat2_color)
        h = self.hat2
        if h == "cone":
            ctx.move_to(-46, -14)
            ctx.line_to(2, -54)
            ctx.line_to(50, -14)
            ctx.curve_to(20, -20, -16, -20, -46, -14)
            ctx.close_path()
            self._fill(ctx, c)
        elif h == "tricorn":
            ctx.move_to(-32, -18)
            ctx.curve_to(-30, -50, 34, -50, 36, -18)
            ctx.curve_to(10, -30, -8, -30, -32, -18)
            ctx.close_path()
            self._fill(ctx, c)
            ctx.move_to(-34, -18)
            ctx.line_to(-24, -46)
            ctx.line_to(-12, -26)
            ctx.close_path()
            self._fill(ctx, c)
        elif h == "cap":
            ctx.move_to(-20, -18)
            ctx.curve_to(-22, -40, 18, -42, 24, -24)
            ctx.line_to(38, -20)
            ctx.line_to(24, -16)
            ctx.close_path()
            self._fill(ctx, c)
        elif h == "paper":
            ctx.move_to(-20, -20)
            ctx.line_to(-14, -40)
            ctx.line_to(22, -40)
            ctx.line_to(24, -20)
            ctx.close_path()
            self._fill(ctx, c)
        elif h == "bonnet":
            ctx.move_to(-22, -6)
            ctx.curve_to(-30, -40, 10, -50, 24, -26)
            ctx.curve_to(10, -30, -6, -24, -14, 0)
            ctx.close_path()
            self._fill(ctx, c)
        ctx.restore()


def fries_cone(ctx, x, y, s=1.0, a=1.0, paper="#e8e0c8"):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    for k in range(7):
        rect(ctx, -22 + k * 6.5, -62 + (k * 7) % 12, 6, 40, "#e8b84a" if k % 2 else "#d8a83a", a)
    ctx.move_to(-28, -30)
    ctx.line_to(28, -30)
    ctx.line_to(0, 26)
    ctx.close_path()
    ctx.set_source_rgba(*rgb(paper), a)
    ctx.fill()
    ctx.restore()


def ketchup_bottle(ctx, x, y, s=1.0, a=1.0, glass=False):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    body = "#b8261e"
    ctx.move_to(-16, 0)
    ctx.line_to(-16, -46)
    ctx.curve_to(-16, -60, -6, -64, -6, -78)
    ctx.line_to(6, -78)
    ctx.curve_to(6, -64, 16, -60, 16, -46)
    ctx.line_to(16, 0)
    ctx.close_path()
    ctx.set_source_rgba(*rgb(body), a)
    ctx.fill()
    if glass:
        rect(ctx, -10, -60, 4, 50, "#ffffff", 0.35 * a)
    rect(ctx, -7, -88, 14, 10, "#e8e4dc", a)
    rect(ctx, -14, -38, 28, 18, "#e8e4dc", 0.9 * a)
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


def plate(ctx, x, y, a=1.0, w=90):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(1, 0.25)
    disc(ctx, 0, 0, w / 2, "#e8e4dc", a)
    ctx.restore()


def work_table(ctx, x, w=300):
    rect(ctx, x - w / 2, -96, w, 16, "#8a6a44")
    rect(ctx, x - w / 2 + 10, -80, 14, 80, "#4a3326")
    rect(ctx, x + w / 2 - 24, -80, 14, 80, "#4a3326")


def stamp(ctx, now, t, s_, x, y, col="#c0302a"):
    k = smooth((now - t) / 0.25)
    if not k:
        return
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(-0.12)
    sc_ = 1.6 - 0.6 * k
    ctx.scale(sc_, sc_)
    ctx.set_line_width(6)
    ctx.set_source_rgba(*rgb(col), k)
    ctx.rectangle(-170, -46, 340, 92)
    ctx.stroke()
    text(ctx, s_, 0, 0, 64, col, outline=None, a=k, shadow=False)
    ctx.restore()


def roofs(ctx, base, col, seed, a=1.0):
    """European town roofline: houses with steep pitched roofs and chimneys."""
    r = random.Random(seed)
    x = -30
    while x < W + 30:
        w_ = r.uniform(70, 120)
        h_ = r.uniform(60, 130)
        ctx.move_to(x, base + 40)
        ctx.line_to(x, base - h_)
        ctx.line_to(x + w_ / 2, base - h_ - w_ * 0.55)
        ctx.line_to(x + w_, base - h_)
        ctx.line_to(x + w_, base + 40)
        ctx.close_path()
        ctx.set_source_rgba(*rgb(col), a)
        ctx.fill()
        if r.random() < 0.5:
            rect(ctx, x + w_ * 0.7, base - h_ - w_ * 0.45, 10, 30, col, a)
        x += w_ + r.uniform(-10, 6)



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



# ------------------------------------------------------------------ props (world space, y up = negative)


def diner_counter(ctx, x=0, w=700):
    rect(ctx, x - w / 2, -118, w, 16, "#c8ccd0")
    rect(ctx, x - w / 2, -102, w, 102, "#8e2a22")
    for k in range(int(w / 40)):
        rect(ctx, x - w / 2 + k * 40, -102, 2, 102, "#000000", 0.15)
    rect(ctx, x - w / 2, -40, w, 6, "#c8ccd0", 0.8)


def fish(ctx, x, y, s=1.0, a=1.0, col="#9aa8a8"):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    ctx.move_to(-30, 0)
    ctx.curve_to(-10, -16, 16, -14, 26, 0)
    ctx.curve_to(16, 14, -10, 16, -30, 0)
    ctx.close_path()
    ctx.set_source_rgba(*rgb(col), a)
    ctx.fill()
    ctx.move_to(24, 0)
    ctx.line_to(40, -12)
    ctx.line_to(40, 12)
    ctx.close_path()
    ctx.fill()
    disc(ctx, -18, -3, 2.5, "#1d1a21", a)
    ctx.restore()


def drying_rack(ctx, x, now):
    rect(ctx, x - 130, -180, 8, 180, "#5a4030")
    rect(ctx, x + 122, -180, 8, 180, "#5a4030")
    rect(ctx, x - 140, -184, 280, 8, "#5a4030")
    for k in range(6):
        sw = 0.08 * math.sin(now * 2 + k)
        ctx.save()
        ctx.translate(x - 105 + k * 42, -176)
        ctx.rotate(math.pi / 2 + sw)
        fish(ctx, 26, 0, 0.7)
        ctx.restore()


def mushroom(ctx, x, y, s=1.0, a=1.0):
    rect(ctx, x - 5 * s, y - 18 * s, 10 * s, 18 * s, "#e8dcc0", a)
    ctx.save()
    ctx.translate(x, y - 18 * s)
    ctx.scale(1, 0.6)
    ctx.arc(0, 0, 16 * s, math.pi, 2 * math.pi)
    ctx.restore()
    ctx.set_source_rgba(*rgb("#8a6a4a"), a)
    ctx.fill()


def walnut(ctx, x, y, a=1.0):
    disc(ctx, x, y - 10, 10, "#8a6a3a", a)
    rect(ctx, x - 1, y - 20, 2, 20, "#5a4020", a)


def tomato(ctx, x, y, s=1.0, a=1.0):
    disc(ctx, x, y - 14 * s, 14 * s, "#c8321e", a)
    disc(ctx, x - 5 * s, y - 19 * s, 4 * s, "#ffffff", 0.25 * a)
    rect(ctx, x - 6 * s, y - 30 * s, 12 * s, 4 * s, "#4a7a3a", a)


def book(ctx, x, y, a=1.0, open_=1.0):
    rect(ctx, x - 70, y - 10, 140, 10, "#5a2a22", a)
    rect(ctx, x - 66, y - 16, 64, 8, "#efe4c8", a)
    rect(ctx, x + 2, y - 16, 64, 8, "#efe4c8", a)


def crate_bottles(ctx, x, now, n=6, t0=0.0, glass=True):
    rect(ctx, x - n * 20, -40, n * 40, 40, "#7a5a32")
    rect(ctx, x - n * 20, -22, n * 40, 4, "#4a3a22")
    for i in range(n):
        ketchup_bottle(ctx, x - n * 20 + 20 + i * 40, -40, 0.8, smooth((now - t0 - i * 0.15) / 0.3), glass)


# ------------------------------------------------------------------ backgrounds (screen space)


def bg_diner(ctx, now):
    """An American diner today: checker floor, chrome, a neon sign and a big window."""
    grad(ctx, [(0, "#3a4a52"), (1, "#5a6a6a")], 0, GY)
    rect(ctx, 0, 0, W, 40, "#2a2a30")
    rect(ctx, 760, 70, 430, 230, "#2a2a32")  # window to the street
    ctx.save()
    ctx.rectangle(772, 82, 406, 206)
    ctx.clip()
    grad(ctx, [(0, "#8aa0b8"), (1, "#e8d0a8")], 82, 288)
    for k in range(10):
        hh = 60 + (k * 53) % 120
        rect(ctx, 772 + k * 42, 288 - hh, 36, hh, "#6a6a78", 0.8)
        for j in range(int(hh / 24)):
            rect(ctx, 780 + k * 42, 288 - hh + 8 + j * 24, 6, 10, "#ffe0a0", 0.5)
    ctx.restore()
    rect(ctx, 972, 70, 8, 230, "#2a2a32")
    glow(ctx, 330, 130, 160, "#ff5a6a", 0.25 + 0.05 * math.sin(now * 9))
    text(ctx, "DINER", 330, 130, 64, "#ff8a9a", outline="#7a1a2a", font=SERIF, shadow=False)
    rect(ctx, 0, GY - 210, W, 10, "#c8ccd0")
    for k in range(0, W, 60):  # checker floor strip
        rect(ctx, k, GY - 30, 30, 15, "#e8e4dc")
        rect(ctx, k + 30, GY - 15, 30, 15, "#e8e4dc")
        rect(ctx, k + 30, GY - 30, 30, 15, "#2a2a2a")
        rect(ctx, k, GY - 15, 30, 15, "#2a2a2a")
    rect(ctx, 0, GY - 4, W, H - GY + 4, "#2a2a2a")
    glow(ctx, W * 0.5, 60, 500, "#fff1cf", 0.12)


def bg_china_coast(ctx, now):
    """Southern China by the sea: misty hills, a pavilion, a fishing village shore."""
    grad(ctx, [(0, "#8aa0a0"), (0.6, "#e0d8bc"), (1, "#d8d0b0")])
    glow(ctx, W * 0.8, 120, 200, "#fff1cf", 0.6)
    peaks(ctx, GY - 200, "#9aa8a2", 2, 0.7, 160, 260)
    haze(ctx, GY - 220, 90, "#e4e0cc", 0.55)
    pavilion(ctx, W * 0.82, GY - 170, 0.55)
    for k in range(4):  # sea band
        rect(ctx, 0, GY - 170 + k * 22, W, 22, "#6a8a8e" if k % 2 else "#7a9a9a")
        for i in range(10):
            xx = ((i * 140 + now * 30 + k * 50) % (W + 40)) - 20
            rect(ctx, xx, GY - 162 + k * 22, 36, 2, "#eef2ee", 0.4)
    rect(ctx, 0, GY - 82, W, 82, "#b8a47a")
    rect(ctx, 0, GY - 4, W, H - GY + 4, "#8a7a56")


def bg_harbor(ctx, now):
    bg_sea2(ctx, now)
    peaks(ctx, GY - 220, "#7a9488", 9, 0.6, 60, 110)
    haze(ctx, GY - 230, 40, "#d8cfb4", 0.4)
    rect(ctx, 0, GY - 70, W, 70, "#6a5040")  # wooden pier
    for i in range(0, W, 40):
        rect(ctx, i, GY - 70, 3, 70, "#000000", 0.18)


def bg_english_kitchen(ctx, now):
    """An 18th-century English kitchen: plaster, beams, a big hearth, copper pans."""
    plaster(ctx, 0, 0, W, GY, "#cbb894", 9, 0.08)
    for x in (0, 460, 900):
        rect(ctx, x, 0, 34, GY, "#4a3326")
    rect(ctx, 0, 36, W, 24, "#4a3326")
    for k in range(4):  # copper pans
        disc(ctx, 560 + k * 70, 150, 26, "#b8743a")
        rect(ctx, 556 + k * 70, 96, 8, 30, "#6a4a2a")
    window(ctx, 120, 100, 180, 150, "#a8c0c8", "#e8d8b0", moon=False)
    rect(ctx, 0, GY - 4, W, H - GY + 4, "#4a362a")
    glow(ctx, W * 0.82, GY - 120, 360, "#ff9a4a", 0.18)


def brick_row(ctx, base, seed=5, a=1.0):
    """Federal-style brick row houses (Philadelphia): white trim, shutters, stoops."""
    r = random.Random(seed)
    x = -20
    while x < W + 20:
        w_ = r.uniform(170, 210)
        h_ = r.uniform(320, 380)
        rect(ctx, x, base - h_, w_, h_, r.choice(("#9a4a36", "#8a4232", "#a5523a")), a)
        rect(ctx, x, base - h_, w_, 12, "#e8e4dc", a)
        for j in range(3):
            for k in range(3):
                wx = x + 22 + k * (w_ - 44) / 3
                wy = base - h_ + 34 + j * 96
                rect(ctx, wx - 8, wy, 8, 52, "#2a3a30", a)
                rect(ctx, wx, wy, 34, 52, "#c8d0d0", 0.75 * a)
                rect(ctx, wx + 34, wy, 8, 52, "#2a3a30", a)
                rect(ctx, wx - 2, wy - 4, 38, 4, "#e8e4dc", a)
        rect(ctx, x + w_ - 3, base - h_, 3, h_, "#000000", 0.18 * a)
        x += w_


def bg_philly(ctx, now):
    grad(ctx, [(0, "#8aa4bc"), (0.7, "#e8dcc4"), (1, "#e8dcc4")])
    glow(ctx, W * 0.15, 100, 200, "#fff1cf", 0.5)
    brick_row(ctx, GY - 60, 3, 0.6)
    haze(ctx, GY - 260, 120, "#e8e0d0", 0.35)
    rect(ctx, 0, GY - 60, W, 60, "#a49a8e")
    for i in range(0, W, 40):
        rect(ctx, i, GY - 60, 2, 60, "#000000", 0.12)
    rect(ctx, 0, GY - 4, W, H - GY + 4, "#7a7066")


def bg_factory(ctx, now):
    """A late-1800s bottling works: brick walls, tall windows, shelves of bottles."""
    plaster(ctx, 0, 0, W, GY, "#9a5a44", 3, 0.1)
    for i in range(0, W, 30):
        rect(ctx, 0, i * 0.8, W, 2, "#000000", 0.06)
    for k in range(3):
        x = 120 + k * 380
        rect(ctx, x, 60, 140, 220, "#2a2a2a")
        ctx.save()
        ctx.rectangle(x + 8, 68, 124, 204)
        ctx.clip()
        grad(ctx, [(0, "#c8d0d0"), (1, "#e8dcc0")], 68, 272)
        ctx.restore()
        rect(ctx, x + 66, 60, 8, 220, "#2a2a2a")
        rect(ctx, x, 166, 140, 6, "#2a2a2a")
    for row in range(2):  # shelves of bottles
        y = 330 + row * 70
        rect(ctx, 0, y, W, 8, "#4a3326")
        for i in range(30):
            ketchup_bottle(ctx, 20 + i * 44, y, 0.55, 0.85, True)
    rect(ctx, 0, GY - 4, W, H - GY + 4, "#3a2a24")
    glow(ctx, W * 0.5, 160, 520, "#fff1cf", 0.12)


# ------------------------------------------------------------------ scene backgrounds


def bg0(ctx, cam, now):
    bg_diner(ctx, now)


def bg1(ctx, cam, now):
    bg_china_coast(ctx, now)
    label(now, 0.6, "SOUTHERN CHINA", "KE-TSIAP: A FERMENTED FISH SAUCE", x=W * 0.5, y=60, col="#2a1a14",
          sub="#1d1410", ctx=ctx, size=50)


def bg2(ctx, cam, now):
    bg_harbor(ctx, now)
    label(now, 0.6, "1600s", "FROM ASIA TO EUROPE", x=W * 0.5, y=60, col="#2a1a14", sub="#1d1410", ctx=ctx)


def bg3(ctx, cam, now):
    bg_english_kitchen(ctx, now)
    label(now, 0.6, "ENGLAND, 1727", "THE COMPLEAT HOUSEWIFE", x=W * 0.53, y=300, col="#2a1a14", sub="#1d1410",
          ctx=ctx, size=46)


def bg4(ctx, cam, now):
    bg_philly(ctx, now)
    label(now, 0.6, "PHILADELPHIA, 1812", "JAMES MEASE", x=W * 0.5, y=60, col="#2a1a14", sub="#1d1410", ctx=ctx,
          size=50)


def bg5(ctx, cam, now):
    bg_factory(ctx, now)
    rect(ctx, W * 0.5 - 250, 22, 500, 108, "#2a1a14", 0.85 * smooth((now - 0.6) / 0.5))
    label(now, 0.6, "1876", "HEINZ TOMATO KETCHUP", x=W * 0.5, y=60, ctx=ctx)


def bg6(ctx, cam, now):
    bg_diner(ctx, now)


# ------------------------------------------------------------------ foregrounds


def fg0(ctx, cam, now):
    diner_counter(ctx, 0, 760)
    plate(ctx, -40, -120, w=100)
    for k in range(6):
        rect(ctx, -70 + k * 10, -132 + (k % 2) * 3, 8, 14, "#e0b040")
    ketchup_bottle(ctx, 40, -118, 0.9)


def fg1(ctx, cam, now):
    drying_rack(ctx, 250, now)
    for i in range(3):
        jar(ctx, -150 + i * 70, 0, 1.0, 0.9)
    t = T.get("fish", 99)
    k = smooth((now - t) / 0.5)
    if k:
        fish(ctx, -80, -96 - 20 * k, 0.9, k)


def fg2(ctx, cam, now):
    ship(ctx, 150, -40, now, 1.0, 1.1)
    for i in range(2):
        jar(ctx, -40 + i * 60, 0, 1.0, 0.75)


def fg3(ctx, cam, now):
    fire(ctx, 360, now)
    work_table(ctx, 0, 360)
    t = T.get("items", 99)
    for i in range(3):
        fish(ctx, -140 + i * 34, -104, 0.5, smooth((now - t - i * 0.15) / 0.3))
    for i in range(3):
        mushroom(ctx, -20 + i * 30, -96, 0.9, smooth((now - t - 0.6 - i * 0.15) / 0.3))
    for i in range(2):
        walnut(ctx, 80 + i * 26, -96, smooth((now - t - 1.1 - i * 0.15) / 0.3))
    t2 = T.get("book", 99)
    book(ctx, 120, -96, smooth((now - t2) / 0.4))


def fg4(ctx, cam, now):
    work_table(ctx, 120, 320)
    for i in range(5):
        tomato(ctx, 20 + i * 36, -96)
    t = T.get("bottle", 99)
    k = smooth((now - t) / 0.5)
    if k:
        ketchup_bottle(ctx, 240, -96, 0.9, k, True)


def fg5(ctx, cam, now):
    crate_bottles(ctx, 150, now, 6, T.get("crate", 99))


def fg6(ctx, cam, now):
    diner_counter(ctx, 0, 760)
    plate(ctx, -40, -120, w=100)
    for k in range(6):
        rect(ctx, -70 + k * 10, -132 + (k % 2) * 3, 8, 14, "#e0b040")
    ketchup_bottle(ctx, 40, -118, 0.9)


# ------------------------------------------------------------------ cast (dressed by country and era)


def customer(x, face=1):
    return Fig(x=x, face=face, shirt="#4a6a9a", pants="#2a3a5a", hat2="cap", hat2_color="#8e2a22", name="Customer")


def cook(x, face=1):
    return Fig(x=x, face=face, shirt="#e8e4dc", apron="#e8e4dc", pants="#3a3a3a", hat2="paper",
               hat2_color="#f4f0e8", mustache=True, name="Cook")


def china_cook(x, face=1):
    # southern Chinese fisherman-cook: plain indigo jacket and trousers, conical straw hat
    return Fig(x=x, face=face, shirt="#3a4a6a", pants="#2a3448", belt="#2a2220", hat2="cone",
               hat2_color="#c9a868", name="ChinaCook")


def sailor(x, face=1, coat="#3a3a4a"):
    # 1600s European sailor: loose shirt, short coat, tricorn
    return Fig(x=x, face=face, shirt="#e8dcc0", vest=coat, pants="#5a4a3a", hat2="tricorn",
               hat2_color="#5a4530", mustache=True, name="Sailor")


def english_cook(x, face=1):
    return Fig(x=x, face=face, shirt="#8a6a5a", skirt="#5a4a5a", apron="#e8e4dc", hair="bun", hat2="bonnet",
               hat2_color="#f0ece0", scale=0.95, name="EnglishCook")


def mease(x, face=1):
    # Philadelphia scientist, 1812: dark tailcoat, white cravat, top hat
    return Fig(x=x, face=face, shirt="#e8e4dc", band="#e8e4dc", vest="#2a2a3a", pants="#4a4a52", hat="tophat",
               hat_color="#1d1a21", name="Mease")


def worker(x, face=1, shirt="#8a8a7a"):
    return Fig(x=x, face=face, shirt=shirt, apron="#d8d0c0", pants="#3a3a3a", hat2="cap", hat2_color="#3a3a3a",
               mustache=True, name="Worker")


# ------------------------------------------------------------------ scenes


def s0(D):
    T.clear()
    T["shock"] = D * 0.22
    sc, w = make3("bg0", D, 1.3, "fg0", 0.55)
    a = add(sc, customer(-260, 1))
    b = add(sc, cook(300, -1))
    a.do("eat", 0.3, 1.0)
    b.talk(0.4, 1.0).do("point", 0.4, 1.0)
    a.feel("surprised", T["shock"], 2.2).do("shock", T["shock"], 1.2)
    w.pop(T["shock"] + 0.1, 2.4, "FROM FISH?!", W * 0.5, 250, 66, -0.05, "#ffe7a0")
    a.do("think", D - 2.8, 2.6)
    w.pop(D - 2.5, 2.4, "WHERE DOES KETCHUP COME FROM?", W / 2, H - 70, 46, -0.02, "#efd9a0")
    return sc


def s1(D):
    T.clear()
    T["fish"] = D * 0.25
    sc, w = make3("bg1", D, 1.3, "fg1", 0.55)
    c = add(sc, china_cook(-380, 1))
    c.do("stir", 0.6, 2.6).feel("happy", D * 0.55, 2.4).do("offer", D * 0.55, 1.6)
    w.pop(D * 0.5, 2.6, "FISH SAUCE!", W * 0.5, H - 80, 58, -0.03, "#ffe7a0")
    return sc


def s2(D):
    T.clear()
    sc, w = make3("bg2", D, 1.3, "fg2", 0.55)
    a = add(sc, sailor(-420, 1))
    b = add(sc, sailor(-900, 1, "#5a3a2a"))
    a.walk(0.4, 1.6, -260).do("eat", 2.2, 1.2).feel("happy", 3.0, 2.0)
    b.walk(0.8, 1.8, -400)
    b.do("point", D * 0.55, 1.6).talk(D * 0.55, 1.4)
    w.pop(D * 0.55, 2.6, "LET'S TAKE IT HOME!", W * 0.5, H - 80, 52, -0.03, "#ffe7a0")
    return sc


def s3(D):
    T.clear()
    T["items"] = 0.8
    T["book"] = D * 0.6
    sc, w = make3("bg3", D, 1.3, "fg3", 0.55)
    c = add(sc, english_cook(-330, 1))
    c.do("stir", 0.6, 2.4)
    w.pop(1.0, 1.6, "ANCHOVIES!", E.sx(-140), 230, 40, -0.06)
    w.pop(2.0, 1.6, "MUSHROOMS!", E.sx(0), 230, 40, 0.05)
    w.pop(3.0, 1.6, "WALNUTS!", E.sx(100), 230, 40, -0.04)
    c.feel("happy", T["book"], 2.6).do("raise", T["book"] + 0.2, 1.4)
    w.pop(T["book"] + 0.3, 2.6, "A RECIPE IN PRINT!", W * 0.5, H - 80, 52, -0.02, "#ffe7a0")
    return sc


def s4(D):
    T.clear()
    T["bottle"] = D * 0.55
    sc, w = make3("bg4", D, 1.3, "fg4", 0.55)
    m = add(sc, mease(-420, 1))
    m.walk(0.3, 1.4, -200).do("think", 1.8, 1.8)
    w.pop(2.0, 2.0, "TOMATOES!", E.sx(80), 230, 50, -0.05, "#ffe7a0")
    m.feel("happy", T["bottle"], 2.6).do("raise", T["bottle"] + 0.2, 1.4)
    w.pop(T["bottle"] + 0.4, 2.6, "TOMATO KETCHUP!", W * 0.5, H - 80, 56, 0.03, "#ffe7a0")
    return sc


def s5(D):
    T.clear()
    T["crate"] = 0.6
    sc, w = make3("bg5", D, 1.3, "fg5", 0.55)
    a = add(sc, worker(-330, 1))
    b = add(sc, worker(-160, 1, "#6a7a8a"))
    a.do("offer", 0.6, 1.8)
    b.do("clap", 1.6, 1.2).feel("happy", 1.6, 2.4)
    w.pop(D * 0.45, 2.6, "IN GLASS BOTTLES!", W * 0.5, H - 80, 54, -0.03, "#ffe7a0")
    return sc


def s6(D):
    T.clear()
    sc, w = make3("bg6", D, 1.3, "fg6", 0.55)
    a = add(sc, customer(-260, 1))
    b = add(sc, cook(300, -1))
    a.do("shrug", 0.3, 1.6)
    b.do("point", 0.8, 1.4)
    w.pop(0.3, D - 0.5, "KETCHUP ON FRIES?", W / 2, H - 70, 54, -0.02, "#efd9a0")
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
