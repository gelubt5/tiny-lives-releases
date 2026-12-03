"""ToonEngine episode — Povestea Lucrurilor: "Where does ice cream come from?" (silueta style, 16:9).
International topic (Persian sharbat with snow ~400 BC -> Tang China iced milk, Marco Polo legend doubted ->
ice + salt freezing, Europe 1500s -> Naples 1694, Antonio Latini's milk sorbet -> 1843 Nancy Johnson's
hand-cranked freezer). English on-screen text. The English Short uses shorts/inghetata.
"""
import os, sys, math, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, "..", "..")))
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



def paris_row(ctx, base, col="#d8ccb4", seed=2, shop=None, a=1.0):
    """Paris stone buildings: tall windows, iron balconies, grey roofs."""
    r = random.Random(seed)
    x = -20
    i = 0
    while x < W + 20:
        w_ = r.uniform(200, 260)
        h_ = r.uniform(380, 440)
        rect(ctx, x, base - h_, w_, h_, col, a)
        rect(ctx, x, base - h_ - 50, w_, 50, "#6a7080", a)  # mansard roof
        for k in range(3):
            rect(ctx, x + 30 + k * (w_ - 60) / 3, base - h_ - 40, 26, 30, "#4a5060", a)
        for j in range(3):
            for k in range(3):
                wx = x + 26 + k * (w_ - 52) / 3
                wy = base - h_ + 30 + j * 90
                rect(ctx, wx, wy, 34, 56, "#5a6a7a", 0.8 * a)
                rect(ctx, wx - 6, wy + 50, 46, 4, "#2a2a2a", a)  # balcony rail
        rect(ctx, x + w_ - 4, base - h_, 4, h_, "#000000", 0.15 * a)
        x += w_
        i += 1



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

SCOOPS = ("#f4d8e0", "#f0e6c8", "#8a5a3a", "#c8e0b0", "#f4c8a0")


def cone(ctx, x, y, s=1.0, a=1.0, n=2, seed=0):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    ctx.move_to(-16, -40)
    ctx.line_to(16, -40)
    ctx.line_to(0, 10)
    ctx.close_path()
    ctx.set_source_rgba(*rgb("#d8a860"), a)
    ctx.fill()
    for k in range(3):
        rect(ctx, -12 + k * 8, -38, 1.5, 34 - k * 6, "#a87838", 0.6 * a)
    for k in range(n):
        disc(ctx, 0, -50 - k * 20, 17, SCOOPS[(seed + k) % len(SCOOPS)], a)
    ctx.restore()


def bowl(ctx, x, y, s=1.0, a=1.0, fill=None, col="#8a6a8a"):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    if fill:
        disc(ctx, 0, -22, 22, fill, a)
    ctx.move_to(-32, -24)
    ctx.curve_to(-30, 4, 30, 4, 32, -24)
    ctx.close_path()
    ctx.set_source_rgba(*rgb(col), a)
    ctx.fill()
    rect(ctx, -12, -2, 24, 4, col, a)
    ctx.restore()


def snow_pile(ctx, x, w=160, h=70, a=1.0):
    ctx.move_to(x - w / 2, 0)
    ctx.curve_to(x - w / 3, -h, x + w / 3, -h, x + w / 2, 0)
    ctx.close_path()
    ctx.set_source_rgba(*rgb("#eef4f8"), a)
    ctx.fill()
    for k in range(5):
        disc(ctx, x - w / 3 + k * w / 6, -h * 0.5 + 6 * math.sin(k), 3, "#ffffff", 0.8 * a)


def fruit_jar(ctx, x, y, col, s=1.0):
    rect(ctx, x - 14 * s, y - 40 * s, 28 * s, 40 * s, "#c8b890", 0.9)
    rect(ctx, x - 12 * s, y - 30 * s, 24 * s, 28 * s, col)
    rect(ctx, x - 16 * s, y - 46 * s, 32 * s, 8 * s, "#6a4a32")


def bucket(ctx, x, now, cold=0.0, crank=False):
    """Wooden bucket packed with ice and salt, a metal can in the middle."""
    rect(ctx, x - 70, -120, 140, 120, "#8a6a44")
    for k in range(3):
        rect(ctx, x - 74, -110 + k * 44, 148, 8, "#4a4a4a")
    for k in range(9):  # ice cubes
        rect(ctx, x - 64 + (k % 3) * 18, -142 + (k // 3) * 8, 14, 14, "#d8eef8", 0.95)
        rect(ctx, x + 18 + (k % 3) * 16, -142 + (k // 3) * 8, 14, 14, "#d8eef8", 0.95)
    rect(ctx, x - 20, -170, 40, 60, "#a8b0b8")
    rect(ctx, x - 20, -170, 40, 6, "#7a8088")
    if cold:
        for k in range(4):
            disc(ctx, x - 50 + k * 34, -160 - 20 * cold - 6 * math.sin(now * 3 + k), 3, "#ffffff", 0.8 * cold)
    if crank:
        ang = now * 4.0
        rect(ctx, x - 4, -200, 8, 32, "#3a3a3a")
        cx, cy = x, -200
        ex, ey = cx + 30 * math.cos(ang), cy + 12 * math.sin(ang)
        ctx.set_line_width(7)
        ctx.set_source_rgb(*rgb("#3a3a3a"))
        ctx.move_to(cx, cy)
        ctx.line_to(ex, ey)
        ctx.stroke()
        disc(ctx, ex, ey - 8, 6, "#8a3a2a")


def salt_sack(ctx, x, now, pour=0.0):
    rect(ctx, x - 30, -70, 60, 70, "#e0d4b8")
    text(ctx, "SALT", x, -36, 20, "#5a3a2a", outline=None, font=SERIF, shadow=False)
    if pour:
        for k in range(10):
            yy = -80 - ((now * 160 + k * 18) % 90)
            disc(ctx, x + 70 + 4 * math.sin(k), yy + 100, 2.2, "#ffffff", 0.9 * pour)


def thermo(ctx, x, y, lvl, a=1.0):
    rect(ctx, x - 8, y - 160, 16, 160, "#e8e4dc", a)
    disc(ctx, x, y + 6, 16, "#3a6ac8", a)
    h = 140 * lvl
    rect(ctx, x - 4, y - h, 8, h, "#3a6ac8", a)


def book(ctx, x, y, a=1.0, open_=1.0):
    ctx.save()
    ctx.translate(x, y)
    rect(ctx, -70, -10, 140, 12, "#6a2a22", a)
    w_ = 66 * open_
    rect(ctx, -w_, -14, w_, 8, "#efe6d4", a)
    rect(ctx, 0, -14, w_, 8, "#e8dcc0", a)
    ctx.restore()


def gelato_cart(ctx, x, now, sign="GELATO"):
    rect(ctx, x - 140, -140, 280, 140, "#e8e0d0")
    for k in range(5):
        disc(ctx, x - 110 + k * 55, -150, 22, SCOOPS[k], 1)
        rect(ctx, x - 132 + k * 55, -150, 44, 10, "#c8c0b0")
    rect(ctx, x - 140, -140, 280, 8, "#8a8a8a")
    rect(ctx, x - 130, -300, 8, 150, "#4a4a4a")
    rect(ctx, x + 122, -300, 8, 150, "#4a4a4a")
    for k in range(6):
        ctx.move_to(x - 150 + k * 50, -320)
        ctx.line_to(x - 150 + (k + 1) * 50, -320)
        ctx.line_to(x - 150 + (k + 1) * 50 + 6, -284)
        ctx.line_to(x - 150 + k * 50 + 6, -284)
        ctx.close_path()
        ctx.set_source_rgb(*rgb("#2a7a4a" if k % 2 else "#e8e4dc"))
        ctx.fill()
    rect(ctx, x - 100, -360, 200, 40, "#2a2220")
    text(ctx, sign, x, -340, 26, "#ffd86a", outline=None, font=SERIF, shadow=False)
    disc(ctx, x - 100, -10, 22, "#3a2a22")
    disc(ctx, x + 100, -10, 22, "#3a2a22")


# ------------------------------------------------------------------ backgrounds (screen space)


def italy_row(ctx, base, seed=5, a=1.0):
    """Italian street: ochre and terracotta houses, green shutters, flat tiled roofs."""
    r = random.Random(seed)
    cols = ("#d8a060", "#c87a50", "#e0b878", "#b8684a", "#e8c890")
    x = -20
    i = 0
    while x < W + 20:
        w_ = r.uniform(170, 230)
        h_ = r.uniform(300, 380)
        rect(ctx, x, base - h_, w_, h_, cols[i % len(cols)], a)
        rect(ctx, x - 6, base - h_ - 14, w_ + 12, 14, "#8a4a32", a)
        for j in range(3):
            for k in range(3):
                wx = x + 22 + k * (w_ - 44) / 3
                wy = base - h_ + 30 + j * 86
                rect(ctx, wx, wy, 30, 50, "#3a3a3a", 0.7 * a)
                rect(ctx, wx - 10, wy, 9, 50, "#3a6a4a", a)
                rect(ctx, wx + 31, wy, 9, 50, "#3a6a4a", a)
        x += w_
        i += 1


def bg_gelateria(ctx, now):
    grad(ctx, [(0, "#7aa4c8"), (0.7, "#f0e0c4"), (1, "#f0e0c4")])
    glow(ctx, W * 0.78, 100, 220, "#fff1cf", 0.5)
    italy_row(ctx, GY - 40, 7)
    haze(ctx, GY - 200, 90, "#f4e8d4", 0.25)
    rect(ctx, 0, GY - 40, W, 40, "#b8a88e")
    for i in range(0, W, 34):
        rect(ctx, i, GY - 40, 2, 40, "#000000", 0.12)
    rect(ctx, 0, GY - 4, W, H - GY + 4, "#8a7a66")


def bg_persia(ctx, now):
    """Ancient Persia: dry plain, snowy Zagros peaks, a palace terrace with columns."""
    grad(ctx, [(0, "#8ab0cc"), (0.6, "#ecdcbc"), (1, "#e0c89c")])
    glow(ctx, W * 0.2, 110, 200, "#fff1cf", 0.55)
    peaks(ctx, GY - 150, "#9aa4b0", 9, 0.85, 220, 360)
    r = random.Random(3)
    x = -40
    while x < W:  # snow caps
        x += r.uniform(140, 220)
    haze(ctx, GY - 230, 110, "#f0e4cc", 0.55)
    rect(ctx, 0, GY - 180, W, 30, "#c8b08a")  # terrace
    for k in range(9):  # columns of the palace
        cx = 40 + k * 150
        rect(ctx, cx, GY - 420, 26, 240, "#d8c4a0", 0.85)
        rect(ctx, cx - 12, GY - 432, 50, 16, "#a8946e", 0.85)
    rect(ctx, 0, GY - 446, W, 18, "#a8946e", 0.8)
    rect(ctx, 0, GY - 150, W, 150, "#d0b88a")
    rect(ctx, 0, GY - 4, W, H - GY + 4, "#9a8460")


def pagoda(ctx, x, base, s=1.0, col="#7a3a2a", a=1.0):
    for k in range(4):
        w_ = (180 - k * 34) * s
        y = base - k * 70 * s
        rect(ctx, x - w_ * 0.36, y - 60 * s, w_ * 0.72, 60 * s, "#c8a878", a)
        ctx.move_to(x - w_ * 0.62, y - 54 * s)
        ctx.curve_to(x - w_ * 0.4, y - 66 * s, x - w_ * 0.2, y - 80 * s, x, y - 82 * s)
        ctx.curve_to(x + w_ * 0.2, y - 80 * s, x + w_ * 0.4, y - 66 * s, x + w_ * 0.62, y - 54 * s)
        ctx.close_path()
        ctx.set_source_rgba(*rgb(col), a)
        ctx.fill()
    rect(ctx, x - 3 * s, base - 4 * 70 * s - 50 * s, 6 * s, 50 * s, col, a)


def bg_tang(ctx, now):
    """Tang China: misty mountains, a pagoda, a courtyard with red pillars."""
    grad(ctx, [(0, "#a8b8b0"), (0.65, "#ece4cc"), (1, "#e4d8b8")])
    peaks(ctx, GY - 180, "#9aa89e", 21, 0.7, 200, 380)
    haze(ctx, GY - 260, 120, "#eee8d4", 0.6)
    pagoda(ctx, W * 0.82, GY - 120, 1.1, "#5a3a32", 0.9)
    trees(ctx, GY - 140, "#6a7a62", 5, 40, 20, 50)
    rect(ctx, 0, GY - 140, W, 20, "#7a2a22")  # courtyard wall
    for k in range(7):
        rect(ctx, 60 + k * 200, GY - 140, 16, 120, "#a8302a")
    rect(ctx, 0, GY - 30, W, 30, "#b8a888")
    rect(ctx, 0, GY - 4, W, H - GY + 4, "#7a6c58")


def bg_workshop(ctx, now):
    """A stone cellar kitchen of the 1500s: arches, shelves of jars, a small window."""
    grad(ctx, [(0, "#4a3e34"), (1, "#5e4c3c")], 0, GY)
    for k in range(4):
        cx = 160 + k * 320
        ctx.move_to(cx - 140, GY)
        ctx.line_to(cx - 140, 220)
        ctx.curve_to(cx - 140, 90, cx + 140, 90, cx + 140, 220)
        ctx.line_to(cx + 140, GY)
        ctx.close_path()
        ctx.set_source_rgba(*rgb("#3a3028"), 0.7)
        ctx.fill()
    rect(ctx, 960, 230, 260, 8, "#2a1e16")
    for k in range(6):
        rect(ctx, 972 + k * 42, 192, 26, 38, ("#8a6a4a", "#6a7a5a", "#9a7a5a")[k % 3], 0.9)
    glow(ctx, W * 0.5, 240, 380, "#ffcf8a", 0.16)
    rect(ctx, 0, GY - 4, W, H - GY + 4, "#3a2e24")


def vesuvius(ctx, base, a=1.0):
    ctx.move_to(W * 0.45, base)
    ctx.curve_to(W * 0.58, base - 140, W * 0.64, base - 230, W * 0.70, base - 240)
    ctx.line_to(W * 0.76, base - 232)
    ctx.curve_to(W * 0.82, base - 210, W * 0.9, base - 120, W * 1.05, base)
    ctx.close_path()
    ctx.set_source_rgba(*rgb("#8a8a9a"), a)
    ctx.fill()


def bg_naples(ctx, now):
    """Naples, 1690s: the bay, Vesuvius, a baroque palace balcony."""
    grad(ctx, [(0, "#7aa0c4"), (0.6, "#f0dcc0"), (1, "#f0dcc0")])
    glow(ctx, W * 0.25, 100, 220, "#fff1cf", 0.5)
    vesuvius(ctx, GY - 200, 0.8)
    haze(ctx, GY - 260, 80, "#f0e4d0", 0.45)
    for k in range(3):  # the bay
        rect(ctx, 0, GY - 200 + k * 18, W, 18, "#5a8aa8" if k % 2 else "#6a9ab4")
    for k in range(4):  # little boats
        bx = 200 + k * 260
        ctx.move_to(bx - 26, GY - 180)
        ctx.line_to(bx + 26, GY - 180)
        ctx.line_to(bx + 18, GY - 170)
        ctx.line_to(bx - 18, GY - 170)
        ctx.close_path()
        ctx.set_source_rgba(*rgb("#4a3a2e"), 0.8)
        ctx.fill()
        ctx.move_to(bx, GY - 214)
        ctx.line_to(bx, GY - 182)
        ctx.line_to(bx + 18, GY - 186)
        ctx.close_path()
        ctx.set_source_rgba(*rgb("#f0e8d8"), 0.8)
        ctx.fill()
    rect(ctx, 0, GY - 146, W, 12, "#d8c4a4")  # balustrade
    for k in range(40):
        rect(ctx, 8 + k * 33, GY - 134, 12, 44, "#d0bc9a")
    rect(ctx, 0, GY - 90, W, 90, "#c8b08e")
    for i in range(0, W, 60):
        rect(ctx, i, GY - 90, 2, 90, "#000000", 0.1)
    rect(ctx, 0, GY - 4, W, H - GY + 4, "#8a765e")


def bg_america(ctx, now):
    """Philadelphia, 1840s: red-brick row houses, a wooden kitchen porch."""
    grad(ctx, [(0, "#8aa8c0"), (0.7, "#e8dcc8"), (1, "#e8dcc8")])
    r = random.Random(8)
    x = -10
    while x < W + 10:
        w_ = r.uniform(150, 190)
        h_ = r.uniform(280, 340)
        rect(ctx, x, GY - 60 - h_, w_, h_, r.choice(("#9a4a3a", "#8a4232", "#a8584a")), 0.85)
        rect(ctx, x, GY - 60 - h_ - 10, w_, 10, "#4a3a3a", 0.85)
        for j in range(3):
            for k in range(2):
                rect(ctx, x + 30 + k * (w_ - 80), GY - 60 - h_ + 30 + j * 80, 26, 46, "#e8e0cc", 0.6)
        x += w_ + 4
    haze(ctx, GY - 220, 90, "#ece4d4", 0.3)
    rect(ctx, 0, GY - 60, W, 60, "#8a6a4a")
    for i in range(0, W, 26):
        rect(ctx, i, GY - 60, 2, 60, "#000000", 0.15)
    rect(ctx, 0, GY - 4, W, H - GY + 4, "#5a4632")


# ------------------------------------------------------------------ scene backgrounds


def bg0(ctx, cam, now):
    bg_gelateria(ctx, now)


def bg1(ctx, cam, now):
    bg_persia(ctx, now)
    label(now, 0.6, "PERSIA, c. 400 BC", "SHARBAT: FRUIT SYRUP + SNOW", x=W * 0.5, y=60, col="#2a1a14",
          sub="#1d1410", ctx=ctx, size=50)


def bg2(ctx, cam, now):
    bg_tang(ctx, now)
    label(now, 0.6, "TANG DYNASTY CHINA", "ICED BUFFALO MILK", x=W * 0.5, y=60, col="#2a1a14", sub="#1d1410",
          ctx=ctx, size=50)


def bg3(ctx, cam, now):
    bg_workshop(ctx, now)
    rect(ctx, W * 0.5 - 260, 22, 520, 104, "#1d1612", 0.9 * smooth((now - 0.6) / 0.5))
    label(now, 0.6, "1500s", "THE ICE-AND-SALT TRICK REACHES EUROPE", x=W * 0.5, y=60, ctx=ctx)


def bg4(ctx, cam, now):
    bg_naples(ctx, now)
    rect(ctx, W * 0.5 - 260, 22, 520, 104, "#efe6d4", 0.85 * smooth((now - 0.6) / 0.5))
    label(now, 0.6, "NAPLES, 1694", "ANTONIO LATINI'S MILK SORBET", x=W * 0.5, y=60, col="#2a1a14",
          sub="#1d1410", ctx=ctx)


def bg5(ctx, cam, now):
    bg_america(ctx, now)
    rect(ctx, W * 0.5 - 260, 22, 520, 104, "#efe6d4", 0.85 * smooth((now - 0.6) / 0.5))
    label(now, 0.6, "USA, 1843", "NANCY JOHNSON'S ICE CREAM MAKER", x=W * 0.5, y=60, col="#2a1a14",
          sub="#1d1410", ctx=ctx)


def bg6(ctx, cam, now):
    bg_gelateria(ctx, now)


# ------------------------------------------------------------------ foregrounds


def fg0(ctx, cam, now):
    gelato_cart(ctx, 160, now)


def fg1(ctx, cam, now):
    snow_pile(ctx, 120, 170, 80)
    work_table(ctx, 320, 200)
    fruit_jar(ctx, 270, -96, "#a8202a")
    fruit_jar(ctx, 320, -96, "#e8b84a")
    fruit_jar(ctx, 370, -96, "#c84a6a")
    k = smooth((now - T.get("pour", 99)) / 1.0)
    bowl(ctx, 40, -6, 1.0, 1.0, "#eef4f8" if k < 0.5 else "#d86a7a")


def fg2(ctx, cam, now):
    work_table(ctx, 0, 260)
    bowl(ctx, -40, -96, 1.0, 1.0, "#f4f0e4", "#3a6a8a")
    bowl(ctx, 50, -96, 0.8, 1.0, "#f4f0e4", "#3a6a8a")
    stamp(ctx, now, T.get("stamp", 99), "DOUBTFUL!", 260, -300)


def fg3(ctx, cam, now):
    t = T.get("salt", 99)
    bucket(ctx, 60, now, smooth((now - t - 0.8) / 1.0))
    salt_sack(ctx, -110, now, smooth((now - t) / 0.4) * (1 - smooth((now - t - 1.6) / 0.4)))
    thermo(ctx, 260, -40, 0.8 - 0.6 * smooth((now - t - 0.4) / 1.6))


def fg4(ctx, cam, now):
    work_table(ctx, 120, 280)
    book(ctx, 60, -96, 1.0, smooth((now - 0.6) / 0.8))
    t = T.get("sorbet", 99)
    for i in range(3):
        bowl(ctx, 150 + i * 50, -96, 0.6, smooth((now - t - i * 0.3) / 0.3), "#f4ecdc", "#c8b890")


def fg5(ctx, cam, now):
    bucket(ctx, 40, now, 1.0, crank=True)
    t = T.get("bowls", 99)
    work_table(ctx, 300, 200)
    for i in range(3):
        bowl(ctx, 250 + i * 50, -96, 0.6, smooth((now - t - i * 0.3) / 0.3), SCOOPS[i], "#e8e4dc")


def fg6(ctx, cam, now):
    gelato_cart(ctx, 160, now)


# ------------------------------------------------------------------ cast (dressed by country and era)


def tourist(x, face=1):
    return Fig(x=x, face=face, shirt="#4a7a6a", pants="#2a3a4a", hat2="cap", hat2_color="#3a5a8a", name="Tourist")


def gelataio(x, face=1):
    return Fig(x=x, face=face, shirt="#e8e4dc", apron="#2a7a4a", pants="#2a2a3a", hat2="paper",
               hat2_color="#f4f0e8", mustache=True, name="Gelataio")


def persian(x, face=1):
    # ancient Persian: long belted robe, tall felt cap, beard
    return Fig(x=x, face=face, shirt="#6a3a6a", band="#d8b04a", belt="#d8b04a", skirt="#5a2a5a",
               hat="turban", hat_color="#e8dcc0", beard=True, name="Persian")


def tang_cook(x, face=1):
    # Tang dynasty: wide-sleeved robe, sash, black cap
    return Fig(x=x, face=face, shirt="#3a6a8a", band="#e8d8a0", belt="#a8302a", skirt="#2a4a6a",
               hat2="cap", hat2_color="#1d1a21", name="TangCook")


def marco(x, face=1):
    # Venetian merchant: red long coat, cap
    return Fig(x=x, face=face, shirt="#8a2a22", band="#d8b04a", skirt="#6a1e1a", hat="beret",
               hat_color="#3a2a22", beard=True, name="Marco")


def cellar_cook(x, face=1):
    return Fig(x=x, face=face, shirt="#8a7a5a", vest="#5a4a3a", apron="#d8ccb0", pants="#4a3a2a",
               hat2="cap", hat2_color="#5a4a3a", name="Cook")


def latini(x, face=1):
    # Neapolitan steward 1690s: long coat, cravat, tricorn hat
    return Fig(x=x, face=face, shirt="#e8e4dc", band="#e8e4dc", vest="#4a2a3a", pants="#2a2228",
               hat2="tricorn", hat2_color="#1d1a21", name="Latini")


def lady_guest(x, face=1):
    return Fig(x=x, face=face, shirt="#8a5a7a", skirt="#6a3a5a", hair="bun", hat2="bonnet",
               hat2_color="#f0ece0", scale=0.95, name="Guest")


def nancy(x, face=1):
    # American woman, 1840s: long dress, apron, bonnet
    return Fig(x=x, face=face, shirt="#5a6a8a", skirt="#3a4a6a", apron="#f0ece0", hair="bun", hat2="bonnet",
               hat2_color="#f0ece0", scale=0.95, name="Nancy")


def kid(x, face=1):
    return Fig(x=x, face=face, shirt="#a8584a", pants="#4a3a2a", scale=0.72, name="Kid")


# ------------------------------------------------------------------ scenes


def s0(D):
    T.clear()
    T["shock"] = D * 0.3
    sc, w = make3("bg0", D, 1.3, "fg0", 0.55)
    a = add(sc, tourist(-280, 1))
    b = add(sc, gelataio(400, -1))
    a.do("eat", 0.3, 1.2)
    b.talk(0.6, 1.2).do("offer", 0.6, 1.2)
    a.feel("surprised", T["shock"], 2.0).do("shock", T["shock"], 1.0)
    w.pop(T["shock"] + 0.1, 2.2, "OLDER THAN YOU THINK!", W * 0.27, 80, 50, -0.04, "#ffe7a0")
    a.do("think", D - 2.4, 2.2)
    w.pop(D - 2.3, 2.2, "WHERE DOES ICE CREAM COME FROM?", W / 2, H - 70, 44, -0.02, "#efd9a0")
    return sc


def s1(D):
    T.clear()
    T["pour"] = D * 0.3
    sc, w = make3("bg1", D, 1.3, "fg1", 0.55)
    p = add(sc, persian(-260, 1))
    p.do("stir", 0.6, 1.6).do("offer", T["pour"], 1.6)
    w.pop(T["pour"] + 0.2, 2.2, "SYRUP + SNOW!", W * 0.5, H - 80, 56, -0.03, "#ffe7a0")
    p.do("eat", D * 0.62, 1.4).feel("happy", D * 0.62, 2.4)
    w.pop(D * 0.62 + 0.4, D * 0.38 - 0.6, "SHERBET! SORBET!", W * 0.5, H - 80, 54, 0.03, "#ffe7a0")
    return sc


def s2(D):
    T.clear()
    T["stamp"] = D * 0.7
    sc, w = make3("bg2", D, 1.3, "fg2", 0.55)
    c = add(sc, tang_cook(-200, 1))
    m = add(sc, marco(-900, 1))
    c.do("offer", 0.6, 1.6).feel("happy", 0.6, 1.8)
    w.pop(0.9, 1.8, "ICED MILK!", E.sx(-200), 190, 48, -0.05, "#ffe7a0")
    m.walk(D * 0.36, 1.4, -400)
    w.pop(D * 0.4, 2.2, "LEGEND SAYS... MARCO POLO?", W * 0.5, H - 80, 46, -0.02, "#efd9a0")
    m.do("raise", D * 0.4 + 1.4, 1.2)
    c.do("shrug", T["stamp"], 1.4)
    return sc


def s3(D):
    T.clear()
    T["salt"] = D * 0.2
    sc, w = make3("bg3", D, 1.3, "fg3", 0.55)
    k = add(sc, cellar_cook(-330, 1))
    k.do("stir", 0.4, 1.4).do("point", T["salt"] + 0.4, 1.4)
    w.pop(T["salt"] + 0.6, 2.4, "ICE + SALT = COLDER!", W * 0.5, H - 80, 54, -0.03, "#ffe7a0")
    k.feel("surprised", D * 0.62, 2.0).do("shock", D * 0.62, 1.0)
    w.pop(D * 0.64, D * 0.36 - 0.5, "FROZEN CREAM!", W * 0.5, H - 80, 56, 0.03, "#ffe7a0")
    return sc


def s4(D):
    T.clear()
    T["sorbet"] = D * 0.4
    sc, w = make3("bg4", D, 1.3, "fg4", 0.55)
    l = add(sc, latini(-120, 1))
    g = add(sc, lady_guest(-900, 1))
    l.do("think", 0.4, 1.6).talk(1.6, 1.6)
    w.pop(1.0, 2.2, "MILK SORBET!", E.sx(-120), 190, 48, -0.05, "#ffe7a0")
    g.walk(T["sorbet"] - 0.6, 1.6, -380)
    g.do("eat", T["sorbet"] + 1.2, 1.4).feel("happy", T["sorbet"] + 1.2, 2.6)
    w.pop(T["sorbet"] + 1.4, D - T["sorbet"] - 1.8, "ITALY FALLS IN LOVE!", W * 0.5, H - 80, 52, 0.03,
          "#ffe7a0")
    return sc


def s5(D):
    T.clear()
    T["bowls"] = D * 0.5
    sc, w = make3("bg5", D, 1.3, "fg5", 0.55)
    n = add(sc, nancy(-120, 1))
    c = add(sc, kid(-900, 1))
    n.do("stir", 0.3, D * 0.45)
    w.pop(0.8, 2.2, "CRANK! CRANK!", E.sx(-120), 190, 50, -0.05, "#ffe7a0")
    c.walk(T["bowls"] - 0.8, 1.6, -380)
    c.do("raise", T["bowls"] + 1.0, 1.2).feel("happy", T["bowls"] + 0.8, 2.6)
    n.feel("happy", T["bowls"], 2.4)
    w.pop(T["bowls"] + 0.4, D - T["bowls"] - 0.8, "ICE CREAM FOR EVERYONE!", W * 0.5, H - 80, 48, 0.02,
          "#ffe7a0")
    return sc


def s6(D):
    T.clear()
    sc, w = make3("bg6", D, 1.3, "fg6", 0.55)
    a = add(sc, tourist(-280, 1))
    b = add(sc, gelataio(400, -1))
    a.do("shrug", 0.3, 1.6)
    b.do("point", 0.8, 1.4)
    w.pop(0.3, D - 0.5, "PERSIA, CHINA OR ITALY?", W / 2, H - 70, 50, -0.02, "#efd9a0")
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
