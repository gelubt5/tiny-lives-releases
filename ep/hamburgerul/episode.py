"""ToonEngine episode — Povestea Lucrurilor: "Where does the hamburger come from?" (silueta style, 16:9).
International topic (Hamburg, Germany: chopped beef, the Hamburg steak brought to America by German immigrants
in the 1800s -> the 1885 "Hamburger Charlie" story at a Wisconsin fair -> Louis' Lunch, New Haven, credited by
the Library of Congress -> White Castle, Wichita, 1921, Walter Anderson's bun). English on-screen text.
The English Short uses shorts/hamburgerul.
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


def burger(ctx, x, y, s=1.0, a=1.0, bun=True):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    if bun:
        rect(ctx, -30, -10, 60, 10, "#c8884a", a)
    rect(ctx, -32, -20, 64, 10, "#5a3022", a)  # patty
    rect(ctx, -34, -24, 68, 4, "#6a9a3a", a)  # lettuce
    if bun:
        ctx.move_to(-32, -24)
        ctx.curve_to(-30, -50, 30, -50, 32, -24)
        ctx.close_path()
        ctx.set_source_rgba(*rgb("#d8984a"), a)
        ctx.fill()
        for k in range(4):
            disc(ctx, -16 + k * 10, -38 + (k % 2) * 4, 1.6, "#f4ecd8", a)
    ctx.restore()


def bread_slices(ctx, x, y, s=1.0, a=1.0, toast=False, meat=True):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    col = "#c8904a" if toast else "#e8d4a8"
    rect(ctx, -30, -10, 60, 10, col, a)
    if meat:
        rect(ctx, -26, -18, 52, 8, "#5a3022", a)
    rect(ctx, -30, -28, 60, 10, col, a)
    ctx.restore()


def meatball(ctx, x, y, r=10, a=1.0):
    disc(ctx, x, y - r, r, "#6a3a26", a)
    disc(ctx, x - r * 0.3, y - r * 1.3, r * 0.3, "#8a5a3a", a)


def chop_board(ctx, x, now, chop=0.0):
    work_table(ctx, x, 260)
    rect(ctx, x - 80, -104, 160, 8, "#c8a878")
    for k in range(6):
        disc(ctx, x - 50 + k * 18, -108 - 2 * math.sin(k * 2.1), 6, "#a8443a")
    if chop:
        h = 30 * abs(math.sin(now * 9))
        rect(ctx, x + 40, -150 - h, 6, 40, "#4a3326", chop)
        rect(ctx, x + 20, -124 - h, 46, 18, "#c8ccd0", chop)


def ship(ctx, x, y, s=1.0, a=1.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    ctx.move_to(-140, 0)
    ctx.line_to(140, 0)
    ctx.line_to(110, 40)
    ctx.line_to(-120, 40)
    ctx.close_path()
    ctx.set_source_rgba(*rgb("#2a2a30"), a)
    ctx.fill()
    rect(ctx, -90, -40, 170, 40, "#e8e4dc", a)
    for k in range(6):
        disc(ctx, -70 + k * 28, -20, 5, "#3a4a5a", a)
    rect(ctx, -40, -100, 26, 60, "#b8302a", a)
    rect(ctx, 20, -100, 26, 60, "#b8302a", a)
    rect(ctx, -40, -100, 26, 10, "#1d1a21", a)
    rect(ctx, 20, -100, 26, 10, "#1d1a21", a)
    ctx.restore()


def fair_stand(ctx, x, now):
    rect(ctx, x - 120, -110, 240, 110, "#8a6a44")
    rect(ctx, x - 120, -110, 240, 10, "#5a4030")
    rect(ctx, x - 112, -260, 8, 150, "#5a4030")
    rect(ctx, x + 104, -260, 8, 150, "#5a4030")
    for k in range(5):
        ctx.move_to(x - 130 + k * 52, -280)
        ctx.line_to(x - 130 + (k + 1) * 52, -280)
        ctx.line_to(x - 130 + (k + 0.5) * 52, -248)
        ctx.close_path()
        ctx.set_source_rgb(*rgb("#c0302a" if k % 2 else "#e8e4dc"))
        ctx.fill()
    rect(ctx, x - 130, -290, 260, 12, "#3a5a8a")


def lunch_wagon(ctx, x, now):
    """A small horse-drawn lunch wagon of the 1890s."""
    rect(ctx, x - 170, -260, 340, 220, "#7a2a22")
    rect(ctx, x - 180, -272, 360, 16, "#3a2220")
    rect(ctx, x - 150, -230, 120, 90, "#f0dca0", 0.85)  # serving window, lit
    rect(ctx, x + 10, -230, 120, 90, "#f0dca0", 0.85)
    rect(ctx, x - 160, -140, 320, 10, "#d8b04a")
    text(ctx, "LUNCH", x, -100, 30, "#f0d890", outline=None, font=SERIF, shadow=False)
    for wx in (x - 120, x + 120):
        disc(ctx, wx, -34, 34, "#2a1e16")
        disc(ctx, wx, -34, 8, "#8a6a44")


def castle_building(ctx, x, now):
    """A small white castle-shaped burger stand (Wichita, 1921)."""
    rect(ctx, x - 150, -230, 300, 230, "#f0ece4")
    for k in range(7):
        rect(ctx, x - 150 + k * 46, -256, 24, 26, "#f0ece4")
    rect(ctx, x - 40, -300, 80, 70, "#f0ece4")
    for k in range(3):
        rect(ctx, x - 40 + k * 32, -318, 16, 18, "#f0ece4")
    rect(ctx, x - 120, -180, 80, 70, "#e8c878", 0.8)
    rect(ctx, x + 40, -180, 80, 70, "#e8c878", 0.8)
    rect(ctx, x - 26, -110, 52, 110, "#3a4a5a")
    rect(ctx, x - 150, -4, 300, 4, "#000000", 0.2)


def griddle(ctx, x, now, n=4, a=1.0):
    rect(ctx, x + 120, -100, 120, 10, "#8a6a44")
    rect(ctx, x + 226, -90, 10, 90, "#4a3326")
    rect(ctx, x - 110, -100, 220, 14, "#2a2a2a")
    rect(ctx, x - 100, -86, 14, 86, "#3a3a3a")
    rect(ctx, x + 86, -86, 14, 86, "#3a3a3a")
    for i in range(n):
        rect(ctx, x - 90 + i * 48, -108, 36, 8, "#5a3022", a)
    for k in range(5):
        y = -118 - ((now * 30 + k * 13) % 50)
        disc(ctx, x - 80 + k * 40, y, 5, "#e8e4dc", 0.25)


def bun(ctx, x, y, s=1.0, a=1.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    rect(ctx, -30, -10, 60, 10, "#c8884a", a)
    ctx.move_to(-32, -14)
    ctx.curve_to(-30, -44, 30, -44, 32, -14)
    ctx.close_path()
    ctx.set_source_rgba(*rgb("#d8984a"), a)
    ctx.fill()
    ctx.restore()


# ------------------------------------------------------------------ backgrounds (screen space)


def diner_row(ctx, base):
    """American street: brick shops, a chrome diner with a long window."""
    r = random.Random(4)
    x = -10
    while x < W + 10:
        w_ = r.uniform(180, 240)
        h_ = r.uniform(260, 340)
        rect(ctx, x, base - h_, w_, h_, r.choice(("#9a4a3a", "#7a5a4a", "#8a3a32", "#6a6a72")), 0.9)
        rect(ctx, x, base - h_, w_, 12, "#3a2a2a", 0.9)
        for j in range(2):
            for k in range(3):
                rect(ctx, x + 22 + k * (w_ - 44) / 3, base - h_ + 34 + j * 80, 32, 50, "#e8dcc0", 0.55)
        x += w_ + 4


def bg_diner(ctx, now):
    grad(ctx, [(0, "#7a9cc0"), (0.7, "#ecdcc4"), (1, "#ecdcc4")])
    glow(ctx, W * 0.8, 100, 220, "#fff1cf", 0.5)
    diner_row(ctx, GY - 40)
    haze(ctx, GY - 200, 90, "#f0e4d0", 0.25)
    rect(ctx, 0, GY - 40, W, 40, "#a8a098")
    for i in range(0, W, 60):
        rect(ctx, i, GY - 40, 2, 40, "#000000", 0.12)
    rect(ctx, 0, GY - 4, W, H - GY + 4, "#5a5a5e")


def bg_hamburg(ctx, now):
    """Hamburg harbour, 1800s: brick warehouses with gables, church spires, the Elbe with ships."""
    grad(ctx, [(0, "#8a9cb0"), (0.7, "#e0dcd0"), (1, "#e0dcd0")])
    for k, x in enumerate((180, 560, 980)):  # spires
        rect(ctx, x - 16, GY - 470, 32, 220, "#5a6a6a", 0.6)
        ctx.move_to(x - 18, GY - 470)
        ctx.line_to(x, GY - 560)
        ctx.line_to(x + 18, GY - 470)
        ctx.close_path()
        ctx.set_source_rgba(*rgb("#4a7a6a"), 0.6)
        ctx.fill()
    roofs(ctx, GY - 250, "#8a4a3a", 21, 0.75)
    haze(ctx, GY - 300, 100, "#e4e0d6", 0.4)
    for k in range(3):  # the Elbe
        rect(ctx, 0, GY - 200 + k * 20, W, 20, "#5a7a8a" if k % 2 else "#6a8a98")
    ship(ctx, W * 0.78, GY - 190, 0.8, 0.85)
    rect(ctx, 0, GY - 140, W, 140, "#9a8e80")
    for i in range(0, W, 46):
        rect(ctx, i, GY - 140, 2, 140, "#000000", 0.1)
    rect(ctx, 0, GY - 4, W, H - GY + 4, "#6a6054")


def bg_fair(ctx, now):
    """A Wisconsin county fair, 1885: green fields, white tents, flags, a barn."""
    grad(ctx, [(0, "#7aa8cc"), (0.6, "#ecdcc0"), (1, "#c8d0a0")])
    glow(ctx, W * 0.25, 100, 200, "#fff1cf", 0.5)
    ridge(ctx, GY - 160, 50, "#7a9a6a", 12)
    trees(ctx, GY - 160, "#4a6a4a", 9, 40, 24, 54)
    rect(ctx, W * 0.72, GY - 330, 200, 170, "#9a3a2a", 0.9)  # barn
    ctx.move_to(W * 0.72 - 14, GY - 330)
    ctx.line_to(W * 0.72 + 100, GY - 400)
    ctx.line_to(W * 0.72 + 214, GY - 330)
    ctx.close_path()
    ctx.set_source_rgba(*rgb("#5a2a22"), 0.9)
    ctx.fill()
    for k, x in enumerate((140, 420)):  # tents
        ctx.move_to(x - 110, GY - 160)
        ctx.line_to(x, GY - 300)
        ctx.line_to(x + 110, GY - 160)
        ctx.close_path()
        ctx.set_source_rgba(*rgb("#efe8d8"), 0.9)
        ctx.fill()
        rect(ctx, x - 2, GY - 330, 4, 32, "#4a3326")
        rect(ctx, x + 2, GY - 330, 24, 14, "#c0302a" if k else "#3a5a8a")
    haze(ctx, GY - 200, 90, "#eee8d4", 0.3)
    rect(ctx, 0, GY - 160, W, 160, "#9aa86a")
    rect(ctx, 0, GY - 4, W, H - GY + 4, "#6a7a4a")


def bg_newhaven(ctx, now):
    """New Haven, around 1900: red-brick buildings, gas street lamps, dusk."""
    grad(ctx, [(0, "#4a5a7a"), (0.7, "#d8b890"), (1, "#d8b890")])
    diner_row(ctx, GY - 50)
    haze(ctx, GY - 220, 90, "#e0c8a0", 0.3)
    for x in (120, 1160):
        rect(ctx, x - 4, GY - 290, 8, 240, "#2a2a2a")
        rect(ctx, x - 16, GY - 310, 32, 26, "#2a2a2a")
        glow(ctx, x, GY - 298, 60, "#ffd890", 0.5)
    rect(ctx, 0, GY - 50, W, 50, "#8a7a6a")
    rect(ctx, 0, GY - 4, W, H - GY + 4, "#5a4e44")


def bg_wichita(ctx, now):
    """Wichita, Kansas, 1920s: flat prairie town, wide sky, a water tower, telegraph poles."""
    grad(ctx, [(0, "#78a4cc"), (0.7, "#f0e0c0"), (1, "#f0e0c0")])
    glow(ctx, W * 0.15, 90, 220, "#fff1cf", 0.55)
    rect(ctx, W * 0.86, GY - 360, 90, 60, "#8a8a8a", 0.7)  # water tower
    for dx in (8, 74):
        rect(ctx, W * 0.86 + dx, GY - 300, 6, 160, "#6a6a6a", 0.7)
    r = random.Random(6)
    x = -10
    while x < W * 0.8:
        w_ = r.uniform(110, 170)
        h_ = r.uniform(110, 200)
        rect(ctx, x, GY - 140 - h_, w_, h_, r.choice(("#b8a088", "#a88a70", "#c8b49a")), 0.75)
        rect(ctx, x, GY - 140 - h_, w_, 8, "#6a5a4a", 0.75)
        x += w_ + r.uniform(10, 40)
    for k in range(6):
        rect(ctx, 80 + k * 230, GY - 330, 5, 190, "#5a4a3a", 0.6)
        rect(ctx, 66 + k * 230, GY - 324, 34, 4, "#5a4a3a", 0.6)
    haze(ctx, GY - 200, 80, "#f4e8d0", 0.35)
    rect(ctx, 0, GY - 140, W, 140, "#c8b490")
    rect(ctx, 0, GY - 4, W, H - GY + 4, "#8a765a")


def bg_kitchen(ctx, now):
    """Inside the 1920s burger stand: white tiles, a menu board."""
    grad(ctx, [(0, "#e8e4da"), (1, "#d8d2c4")], 0, GY)
    for i in range(0, W, 40):
        rect(ctx, i, 0, 2, GY, "#000000", 0.05)
    for j in range(0, int(GY), 40):
        rect(ctx, 0, j, W, 2, "#000000", 0.05)
    rect(ctx, 0, GY - 260, W, 14, "#3a4a5a")
    glow(ctx, W * 0.5, 200, 400, "#fff1cf", 0.2)
    rect(ctx, 0, GY - 4, W, H - GY + 4, "#4a4a50")


# ------------------------------------------------------------------ scene backgrounds


def bg0(ctx, cam, now):
    bg_diner(ctx, now)


def bg1(ctx, cam, now):
    bg_hamburg(ctx, now)
    rect(ctx, W * 0.5 - 260, 22, 520, 104, "#efe6d4", 0.85 * smooth((now - 0.6) / 0.5))
    label(now, 0.6, "HAMBURG, GERMANY", "THE HAMBURG STEAK, 1800s", x=W * 0.5, y=60, col="#2a1a14",
          sub="#1d1410", ctx=ctx, size=48)


def bg2(ctx, cam, now):
    bg_fair(ctx, now)
    rect(ctx, W * 0.5 - 270, 22, 540, 104, "#efe6d4", 0.85 * smooth((now - 0.6) / 0.5))
    label(now, 0.6, "WISCONSIN, 1885", "ONE STORY SAYS...", x=W * 0.5, y=60, col="#2a1a14", sub="#1d1410",
          ctx=ctx)


def bg3(ctx, cam, now):
    bg_newhaven(ctx, now)
    rect(ctx, W * 0.5 - 280, 22, 560, 104, "#1d1612", 0.9 * smooth((now - 0.6) / 0.5))
    label(now, 0.6, "NEW HAVEN, CONNECTICUT", "LOUIS' LUNCH", x=W * 0.5, y=60, ctx=ctx, size=44)


def bg4(ctx, cam, now):
    bg_wichita(ctx, now)
    rect(ctx, W * 0.5 - 260, 22, 520, 104, "#efe6d4", 0.85 * smooth((now - 0.6) / 0.5))
    label(now, 0.6, "WICHITA, KANSAS, 1921", "WHITE CASTLE OPENS", x=W * 0.5, y=60, col="#2a1a14",
          sub="#1d1410", ctx=ctx, size=46)


def bg5(ctx, cam, now):
    bg_kitchen(ctx, now)
    rect(ctx, W * 0.5 - 260, 22, 520, 104, "#1d1612", 0.9 * smooth((now - 0.6) / 0.5))
    label(now, 0.6, "WALTER ANDERSON", "A BUN THAT HOLDS THE PATTY", x=W * 0.5, y=60, ctx=ctx, size=48)


def bg6(ctx, cam, now):
    bg_diner(ctx, now)


# ------------------------------------------------------------------ foregrounds


def fg0(ctx, cam, now):
    work_table(ctx, 120, 260)
    burger(ctx, 80, -96, 1.2)
    burger(ctx, 170, -96, 1.0)


def fg1(ctx, cam, now):
    chop_board(ctx, 60, now, smooth((now - 0.5) / 0.3) * (1 - smooth((now - T.get("done", 99)) / 0.3)))
    k = smooth((now - T.get("done", 99)) / 0.4)
    if k:
        rect(ctx, 20, -112, 80, 10, "#5a3022", k)  # the steak


def fg2(ctx, cam, now):
    fair_stand(ctx, 140, now)
    t = T.get("squash", 99)
    k = smooth((now - t) / 0.4)
    if k < 1:
        meatball(ctx, 140, -112, 12, 1 - k)
    if k:
        bread_slices(ctx, 140, -110, 1.1, k)


def fg3(ctx, cam, now):
    lunch_wagon(ctx, 190, now)
    t = T.get("toast", 99)
    for i in range(2):
        bread_slices(ctx, 120 + i * 70, -142, 0.8, smooth((now - t - i * 0.3) / 0.3), toast=True)


def fg4(ctx, cam, now):
    castle_building(ctx, 200, now)


def fg5(ctx, cam, now):
    griddle(ctx, 140, now)
    t = T.get("bun", 99)
    k = smooth((now - t) / 0.5)
    t2 = T.get("burger", 99)
    k2 = smooth((now - t2) / 0.5)
    if k * (1 - k2):
        bun(ctx, 300, -100, 1.5, k * (1 - k2))
    if k2:
        burger(ctx, 300, -100, 1.6, k2)


def fg6(ctx, cam, now):
    work_table(ctx, 120, 260)
    burger(ctx, 80, -96, 1.2)
    burger(ctx, 170, -96, 1.0)


# ------------------------------------------------------------------ cast (dressed by country and era)


def tourist(x, face=1):
    return Fig(x=x, face=face, shirt="#4a7a6a", pants="#2a3a4a", hat2="cap", hat2_color="#3a5a8a", name="Tourist")


def cook(x, face=1):
    return Fig(x=x, face=face, shirt="#e8e4dc", apron="#c0302a", pants="#2a2a3a", hat2="paper",
               hat2_color="#f4f0e8", name="Cook")


def butcher(x, face=1):
    # Hamburg butcher, 1800s: striped shirt, long white apron, flat cap, moustache
    return Fig(x=x, face=face, shirt="#8a9ab0", apron="#f0ece0", pants="#3a3a3a", hat2="cap",
               hat2_color="#3a3a3a", mustache=True, name="Butcher")


def emigrant(x, face=1):
    return Fig(x=x, face=face, shirt="#6a5a4a", vest="#3a3a3a", pants="#4a4038", hat="tophat",
               hat_color="#2a2228", beard=True, name="Emigrant")


def charlie(x, face=1):
    # 1880s Midwestern teen vendor: shirt sleeves, braces colour, flat cap
    return Fig(x=x, face=face, shirt="#e8e0cc", vest="#5a4a3a", pants="#4a4a5a", hat2="cap",
               hat2_color="#6a5a3a", scale=0.9, name="Charlie")


def farmer(x, face=1):
    return Fig(x=x, face=face, shirt="#8a4a3a", pants="#3a4a6a", hat="clop", hat_color="#c8a860",
               beard=True, name="Farmer")


def louis(x, face=1):
    # New Haven lunch man, ~1900: white shirt, apron, moustache
    return Fig(x=x, face=face, shirt="#f0ece0", apron="#f0ece0", vest="#3a3a3a", pants="#2a2a2a",
               mustache=True, name="Louis")


def worker(x, face=1):
    return Fig(x=x, face=face, shirt="#5a6a8a", pants="#3a3a3a", hat2="cap", hat2_color="#3a3a3a",
               name="Worker")


def walter(x, face=1):
    # 1920s fry cook: white jacket, paper cap
    return Fig(x=x, face=face, shirt="#f4f0e8", apron="#f4f0e8", pants="#2a2a3a", hat2="paper",
               hat2_color="#f4f0e8", name="Walter")


def customer20(x, face=1):
    return Fig(x=x, face=face, shirt="#7a6a5a", vest="#4a3a3a", pants="#3a3a3a", hat="beret",
               hat_color="#3a3a3a", name="Customer")


# ------------------------------------------------------------------ scenes


def s0(D):
    T.clear()
    T["shock"] = D * 0.25
    sc, w = make3("bg0", D, 1.3, "fg0", 0.55)
    a = add(sc, tourist(-280, 1))
    b = add(sc, cook(400, -1))
    a.do("eat", 0.2, 1.0)
    b.talk(0.4, 1.0).do("shrug", 0.4, 1.0)
    a.feel("surprised", T["shock"], 2.0).do("shock", T["shock"], 1.0)
    w.pop(T["shock"] + 0.1, 2.0, "NO HAM?!", E.sx(-280), 160, 62, -0.05, "#ffe7a0")
    w.pop(T["shock"] + 1.2, 1.8, "A CITY!", W * 0.62, 150, 56, 0.05, "#ffe7a0")
    a.do("think", D - 2.4, 2.2)
    w.pop(D - 2.3, 2.2, "WHERE DO BURGERS COME FROM?", W / 2, H - 70, 46, -0.02, "#efd9a0")
    return sc


def s1(D):
    T.clear()
    T["done"] = D * 0.35
    sc, w = make3("bg1", D, 1.3, "fg1", 0.55)
    b = add(sc, butcher(-130, 1))
    e = add(sc, emigrant(-900, 1))
    b.do("stir", 0.4, T["done"] - 0.4).do("offer", T["done"] + 0.2, 1.6)
    w.pop(T["done"] + 0.3, 2.2, "HAMBURG STEAK!", W * 0.5, H - 80, 54, -0.03, "#ffe7a0")
    e.walk(D * 0.5, 1.6, -380)
    e.do("point", D * 0.5 + 1.8, 1.4).feel("happy", D * 0.5 + 1.8, 2.2)
    w.pop(D * 0.5 + 1.9, D * 0.5 - 2.3, "TO AMERICA!", W * 0.5, H - 80, 56, 0.03, "#ffe7a0")
    return sc


def s2(D):
    T.clear()
    T["squash"] = D * 0.45
    sc, w = make3("bg2", D, 1.3, "fg2", 0.55)
    c = add(sc, charlie(10, 1))
    f = add(sc, farmer(-380, 1))
    c.do("think", 0.6, 1.6).do("clap", T["squash"] - 0.2, 0.8)
    w.pop(T["squash"], 1.6, "SQUASH!", W * 0.3, 210, 60, -0.05, "#ffe7a0")
    f.do("eat", T["squash"] + 1.2, 1.4).feel("happy", T["squash"] + 1.2, 2.4)
    w.pop(T["squash"] + 1.4, D - T["squash"] - 1.8, "HAMBURGER CHARLIE!", W * 0.5, H - 80, 52, 0.03,
          "#ffe7a0")
    return sc


def s3(D):
    T.clear()
    T["toast"] = D * 0.35
    sc, w = make3("bg3", D, 1.3, "fg3", 0.55)
    l = add(sc, louis(-60, 1))
    k = add(sc, worker(-900, 1))
    l.do("stir", 0.4, 1.6).do("offer", T["toast"] + 0.4, 1.4)
    k.walk(0.6, 1.8, -380)
    w.pop(T["toast"] + 0.4, 2.2, "ON TOAST!", W * 0.5, H - 80, 58, -0.03, "#ffe7a0")
    k.do("eat", T["toast"] + 1.8, 1.4).feel("happy", T["toast"] + 1.8, 2.4)
    w.pop(T["toast"] + 2.8, D - T["toast"] - 3.2, "ONE OF THE FIRST!", W * 0.5, H - 80, 52, 0.03, "#ffe7a0")
    return sc


def s4(D):
    T.clear()
    sc, w = make3("bg4", D, 1.3, "fg4", 0.55)
    a = add(sc, customer20(-900, 1))
    b = add(sc, worker(-1000, 1))
    a.walk(0.4, 2.0, -260)
    b.walk(0.9, 2.0, -380)
    a.do("point", 2.6, 1.4)
    w.pop(2.6, 2.4, "FAST FOOD!", W * 0.5, H - 80, 58, -0.03, "#ffe7a0")
    b.feel("happy", D * 0.6, 2.4).do("raise", D * 0.6, 1.2)
    w.pop(D * 0.62, D * 0.38 - 0.5, "THE FIRST BURGER CHAIN!", W * 0.5, H - 80, 50, 0.02, "#ffe7a0")
    return sc


def s5(D):
    T.clear()
    T["bun"] = 1.0
    T["burger"] = D * 0.55
    sc, w = make3("bg5", D, 1.3, "fg5", 0.55)
    a = add(sc, walter(-200, 1))
    a.do("stir", 0.3, 1.2).do("point", T["bun"] + 0.3, 1.4)
    w.pop(T["bun"] + 0.4, 2.0, "A STRONGER BUN!", W * 0.5, H - 80, 54, -0.03, "#ffe7a0")
    a.feel("happy", T["burger"], 2.4).do("raise", T["burger"] + 0.2, 1.2)
    w.pop(T["burger"] + 0.3, D - T["burger"] - 0.7, "THE MODERN BURGER!", W * 0.5, H - 80, 52, 0.02, "#ffe7a0")
    return sc


def s6(D):
    T.clear()
    sc, w = make3("bg6", D, 1.3, "fg6", 0.55)
    a = add(sc, tourist(-280, 1))
    b = add(sc, cook(400, -1))
    a.do("shrug", 0.3, 1.6)
    b.do("point", 0.8, 1.4)
    w.pop(0.3, D - 0.5, "GERMAN OR AMERICAN?", W / 2, H - 70, 54, -0.02, "#efd9a0")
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
