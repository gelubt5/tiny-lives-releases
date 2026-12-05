"""ToonEngine episode — Povestea Lucrurilor: "Where does popcorn come from?" (silueta style, 16:9).
International topic (Peru -> USA): corn ~6,700 years old popped on the coast of Peru (Paredones, Huaca Prieta)
-> Charles Cretors steam popcorn machine, Chicago World's Fair 1893 -> 1920s movie palaces refused popcorn
-> Great Depression, 5-10 cents a bag -> theatre snack stands; by 1945 over half of US popcorn eaten at the movies.
English on-screen text. The English Short uses shorts/popcornul.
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

    def draw_foreground(self, ctx, W_, H_, cam, gy, now):
        if getattr(self, "note", None):
            self.note(ctx, now)
        super().draw_foreground(ctx, W_, H_, cam, gy, now)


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
        elif h in ("wig", "wigtri"):
            # 18th-century powdered wig: white top + side curls (+ black tricorn outdoors)
            wc = rgb("#ece8e0")
            ctx.move_to(-26, -8)
            ctx.curve_to(-32, -44, 26, -50, 30, -16)
            ctx.curve_to(18, -26, -6, -24, -18, -6)
            ctx.close_path()
            self._fill(ctx, wc)
            for k in range(2):
                ctx.arc(-24, 2 + k * 12, 7, 0, 2 * math.pi)
                self._fill(ctx, wc)
            ctx.arc(-36, 6, 6, 0, 2 * math.pi)
            self._fill(ctx, wc)
            if h == "wigtri":
                ctx.move_to(-32, -26)
                ctx.curve_to(-30, -58, 34, -58, 36, -26)
                ctx.curve_to(10, -38, -8, -38, -32, -26)
                ctx.close_path()
                self._fill(ctx, c)
                ctx.move_to(-34, -26)
                ctx.line_to(-24, -54)
                ctx.line_to(-12, -34)
                ctx.close_path()
                self._fill(ctx, c)
        elif h == "bonnet":
            ctx.move_to(-22, -6)
            ctx.curve_to(-30, -40, 10, -50, 24, -26)
            ctx.curve_to(10, -30, -6, -24, -14, 0)
            ctx.close_path()
            self._fill(ctx, c)
        ctx.restore()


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






# ------------------------------------------------------------------ props (world space, y up = negative)


def bucket(ctx, x, y, s=1.0, a=1.0):
    """Striped popcorn bucket full of white puffs."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    for k in range(6):
        ctx.move_to(-30 + k * 10, 0)
        ctx.line_to(-36 + k * 12, -70)
        ctx.line_to(-24 + k * 12, -70)
        ctx.line_to(-20 + k * 10, 0)
        ctx.close_path()
        ctx.set_source_rgba(*rgb("#c0302a" if k % 2 == 0 else "#f4f0e8"), a)
        ctx.fill()
    r = random.Random(3)
    for k in range(14):
        disc(ctx, r.uniform(-34, 34), -72 - r.uniform(0, 22), r.uniform(8, 12), "#fbf4dc", a)
        disc(ctx, r.uniform(-30, 30), -74 - r.uniform(0, 18), 4, "#e8c870", 0.6 * a)
    ctx.restore()


def puffs(ctx, x, y, now, t0, n=10, spread=60, a=1.0, seed=1):
    """Kernels popping up out of a pot/kettle from time t0 (looping)."""
    if now < t0:
        return
    r = random.Random(seed)
    for k in range(n):
        ph = r.uniform(0, 1)
        dur = r.uniform(0.7, 1.1)
        p = ((now - t0) / dur + ph) % 1.0
        vx = r.uniform(-spread, spread)
        px = x + vx * p
        py = y - 140 * p + 180 * p * p
        disc(ctx, px, py, 7 + 3 * math.sin(k), "#fbf4dc", a * min(1, (1 - p) * 3))


def cob(ctx, x, y, s=1.0, a=1.0, rot=0.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(s, s)
    ctx.save()
    ctx.scale(1, 0.32)
    disc(ctx, 0, 0, 34, "#d8a838", a)
    ctx.restore()
    for k in range(-3, 4):
        disc(ctx, k * 8, -2, 3, "#8a4a2a", 0.5 * a)
        disc(ctx, k * 8 + 4, 4, 3, "#e8c060", 0.7 * a)
    ctx.move_to(30, 0)
    ctx.line_to(56, -10)
    ctx.line_to(52, 8)
    ctx.close_path()
    ctx.set_source_rgba(*rgb("#9aa060"), a)
    ctx.fill()
    ctx.restore()


def clay_pot(ctx, x, now, t_pop):
    # fire
    for k in range(5):
        f = 0.6 + 0.4 * math.sin(now * 9 + k * 1.7)
        ctx.move_to(x - 40 + k * 20, 0)
        ctx.line_to(x - 30 + k * 20, -30 * f - 10)
        ctx.line_to(x - 20 + k * 20, 0)
        ctx.close_path()
        ctx.set_source_rgba(*rgb("#e8902a"), 0.9)
        ctx.fill()
    glow(ctx, x, -20, 90, "#ffb04a", 0.35)
    for k in (-1, 1):
        rect(ctx, x + k * 50 - 4, -60, 8, 60, "#5a4636")
    ctx.save()
    ctx.translate(x, -70)
    ctx.scale(1, 0.75)
    disc(ctx, 0, 0, 52, "#9a5a3a")
    ctx.restore()
    rect(ctx, x - 44, -112, 88, 14, "#8a4a2e")
    puffs(ctx, x, -112, now, t_pop, 9, 70, seed=4)
    for k in range(3):
        cob(ctx, x - 190 + k * 30, -6 - k * 4, 0.9, rot=0.1 * k)


def wagon(ctx, x, now):
    """Cretors-style red popcorn wagon, 1890s: glass case, brass trim, big wheels, a little steam engine."""
    for wx in (x - 110, x + 110):
        ctx.set_line_width(6)
        ctx.set_source_rgba(*rgb("#3a2a22"), 1)
        ctx.arc(wx, -46, 44, 0, 2 * math.pi)
        ctx.stroke()
        for k in range(8):
            ang = k * math.pi / 4 + now * 0.2
            ctx.move_to(wx, -46)
            ctx.line_to(wx + 44 * math.cos(ang), -46 + 44 * math.sin(ang))
            ctx.set_line_width(3)
            ctx.stroke()
    rect(ctx, x - 170, -150, 340, 70, "#a82a24")
    rect(ctx, x - 170, -150, 340, 6, "#d8b04a")
    rect(ctx, x - 170, -86, 340, 6, "#d8b04a")
    # glass case with popcorn
    rect(ctx, x - 150, -290, 300, 140, "#cfe0e4", 0.55)
    rect(ctx, x - 150, -200, 300, 50, "#fbf4dc", 0.95)
    r = random.Random(9)
    for k in range(30):
        disc(ctx, x - 140 + r.uniform(0, 280), -200 - r.uniform(0, 14), r.uniform(5, 8), "#fbf4dc")
    for xx in (x - 150, x - 2, x + 146):
        rect(ctx, xx, -290, 4, 140, "#d8b04a")
    rect(ctx, x - 160, -300, 320, 12, "#a82a24")
    rect(ctx, x - 160, -304, 320, 4, "#d8b04a")
    # kettle inside + popping
    disc(ctx, x + 70, -240, 24, "#8a8a90")
    puffs(ctx, x + 70, -262, now, 0.0, 6, 40, seed=7)
    # steam engine chimney
    rect(ctx, x - 100, -340, 14, 40, "#3a3a40")
    for k in range(4):
        p = (now * 0.6 + k * 0.25) % 1
        disc(ctx, x - 93 + 20 * p, -350 - 80 * p, 10 + 14 * p, "#f4f0e8", 0.5 * (1 - p))


def ushers_rope(ctx, x):
    for px in (x - 120, x + 120):
        rect(ctx, px - 5, -90, 10, 90, "#d8b04a")
        disc(ctx, px, -94, 9, "#d8b04a")
    ctx.move_to(x - 120, -84)
    ctx.curve_to(x - 60, -40, x + 60, -40, x + 120, -84)
    ctx.set_line_width(8)
    ctx.set_source_rgba(*rgb("#8a1a22"), 1)
    ctx.stroke()


def cart(ctx, x, now):
    """1930s street popcorn cart with a kettle and paper bags."""
    for wx in (x - 60, x + 60):
        disc(ctx, wx, -26, 26, "#2a2a2e")
        disc(ctx, wx, -26, 8, "#8a8a90")
    rect(ctx, x - 90, -110, 180, 70, "#e8dcb8")
    rect(ctx, x - 90, -110, 180, 8, "#a82a24")
    rect(ctx, x - 70, -210, 140, 100, "#cfe0e4", 0.5)
    rect(ctx, x - 74, -214, 148, 8, "#a82a24")
    disc(ctx, x, -160, 20, "#8a8a90")
    puffs(ctx, x, -180, now, 0.0, 6, 36, seed=11)
    for k in range(3):
        rect(ctx, x + 100 + k * 26, -132, 20, 30, "#f4f0e8")
        rect(ctx, x + 100 + k * 26, -132, 20, 5, "#a82a24")
        disc(ctx, x + 110 + k * 26, -136, 6, "#fbf4dc")


def stand(ctx, x, now):
    """1940s theatre concession stand with a glass popcorn machine."""
    rect(ctx, x - 230, -120, 460, 120, "#7a2a2a")
    rect(ctx, x - 230, -124, 460, 10, "#d8b04a")
    for k in range(6):
        rect(ctx, x - 210 + k * 76, -100, 56, 80, "#5a1e1e")
    # machine on the counter
    rect(ctx, x - 40, -300, 170, 176, "#cfe0e4", 0.55)
    rect(ctx, x - 46, -306, 182, 12, "#a82a24")
    rect(ctx, x - 40, -170, 170, 46, "#fbf4dc", 0.95)
    disc(ctx, x + 45, -250, 22, "#8a8a90")
    puffs(ctx, x + 45, -270, now, 0.0, 8, 50, seed=5)
    for k in range(3):
        bucket(ctx, x - 170 + k * 50, -124, 0.55)


def tv_table(ctx, x):
    rect(ctx, x - 120, -80, 240, 14, "#6a4a30")
    rect(ctx, x - 110, -66, 12, 66, "#4a3326")
    rect(ctx, x + 98, -66, 12, 66, "#4a3326")
    bucket(ctx, x, -80, 1.0)


# ------------------------------------------------------------------ backgrounds (screen space)


def bg_room(ctx, now):
    """Movie night at home today: dusky wall, a TV glowing, a lamp."""
    grad(ctx, [(0, "#3a3a4e"), (1, "#4a4658")], 0, GY)
    plaster(ctx, 0, 0, W, GY, "#20202a")
    rect(ctx, W * 0.5 - 230, 110, 460, 260, "#1a1a20")
    f = 0.85 + 0.15 * math.sin(now * 3.0)
    rect(ctx, W * 0.5 - 216, 122, 432, 236, "#6aa0c8", f)
    glow(ctx, W * 0.5, 240, 420, "#9ac8ff", 0.25)
    rect(ctx, 120, 200, 8, 300, "#2a2a30")
    ctx.move_to(84, 200)
    ctx.line_to(164, 200)
    ctx.line_to(144, 150)
    ctx.line_to(104, 150)
    ctx.close_path()
    ctx.set_source_rgba(*rgb("#e8c890"), 1)
    ctx.fill()
    glow(ctx, 124, 200, 200, "#ffd88a", 0.3)
    haze(ctx, GY - 160, 100, "#2a2a38", 0.3)
    rect(ctx, 0, GY - 4, W, H - GY + 4, "#5a4a44")


def bg_peru(ctx, now):
    """The dry coast of Peru: pale sky, the Pacific, sand, an adobe mound."""
    grad(ctx, [(0, "#9cb8c8"), (0.62, "#efe2c8"), (1, "#efe2c8")])
    glow(ctx, W * 0.8, 120, 220, "#fff1cf", 0.5)
    rect(ctx, 0, GY - 230, W, 40, "#6a90a4", 0.8)
    for k in range(6):
        rect(ctx, (k * 230 + now * 20) % (W + 200) - 100, GY - 214, 80, 3, "#e8f0f0", 0.5)
    ridge(ctx, GY - 170, 30, "#d8c098", seed=5)
    # adobe mound (huaca)
    ctx.move_to(W * 0.62, GY - 120)
    ctx.line_to(W * 0.68, GY - 300)
    ctx.line_to(W * 0.86, GY - 300)
    ctx.line_to(W * 0.94, GY - 120)
    ctx.close_path()
    ctx.set_source_rgba(*rgb("#b8946a"), 0.9)
    ctx.fill()
    for k in range(4):
        rect(ctx, W * 0.66 + k * 6, GY - 300 + k * 45, W * 0.24 - k * 10, 3, "#8a6a4a", 0.4)
    haze(ctx, GY - 260, 120, "#efe2c8", 0.4)
    ridge(ctx, GY - 90, 20, "#c8a878", seed=9)
    rect(ctx, 0, GY - 4, W, H - GY + 4, "#a8865a")


def bg_fair(ctx, now):
    """Chicago 1893: the 'White City' — white columned halls, a dome, the first Ferris wheel."""
    grad(ctx, [(0, "#8ab0d0"), (0.7, "#e8e4d8"), (1, "#e8e4d8")])
    glow(ctx, W * 0.25, 100, 220, "#fff1cf", 0.4)
    # Ferris wheel
    cx, cy, R = W * 0.84, GY - 330, 190
    ctx.set_line_width(4)
    ctx.set_source_rgba(*rgb("#6a7480"), 0.7)
    ctx.arc(cx, cy, R, 0, 2 * math.pi)
    ctx.stroke()
    for k in range(12):
        ang = k * math.pi / 6 + now * 0.08
        ctx.move_to(cx, cy)
        ctx.line_to(cx + R * math.cos(ang), cy + R * math.sin(ang))
        ctx.set_line_width(2)
        ctx.stroke()
        rect(ctx, cx + R * math.cos(ang) - 10, cy + R * math.sin(ang), 20, 14, "#a83a2a", 0.7)
    ctx.move_to(cx - 90, GY - 60)
    ctx.line_to(cx, cy)
    ctx.line_to(cx + 90, GY - 60)
    ctx.set_line_width(6)
    ctx.stroke()
    haze(ctx, GY - 360, 120, "#e8e4d8", 0.3)
    # white halls
    for hx, hw in ((-20, 420), (420, 380)):
        rect(ctx, hx, GY - 300, hw, 240, "#f4f0e6")
        rect(ctx, hx - 10, GY - 316, hw + 20, 20, "#e0dacc")
        ctx.move_to(hx + hw * 0.3, GY - 316)
        ctx.line_to(hx + hw * 0.5, GY - 380)
        ctx.line_to(hx + hw * 0.7, GY - 316)
        ctx.close_path()
        ctx.set_source_rgba(*rgb("#e8e2d4"), 1)
        ctx.fill()
        for k in range(int(hw / 40)):
            rect(ctx, hx + 14 + k * 40, GY - 290, 12, 220, "#d8d0c0")
    ctx.arc(W * 0.33, GY - 380, 70, math.pi, 2 * math.pi)
    ctx.set_source_rgba(*rgb("#d8c890"), 1)
    ctx.fill()
    rect(ctx, 0, GY - 60, W, 60, "#c8bca8")
    rect(ctx, 0, GY - 4, W, H - GY + 4, "#8a8070")


def bg_movie_palace(ctx, now):
    """A fancy 1920s movie palace: red velvet curtains, gilded arch, flickering silver screen."""
    grad(ctx, [(0, "#2a1418"), (1, "#3a1e20")], 0, GY)
    rect(ctx, W * 0.5 - 330, 60, 660, 360, "#c8a050")
    rect(ctx, W * 0.5 - 310, 80, 620, 330, "#2a1418")
    f = 0.75 + 0.25 * math.sin(now * 13) * math.sin(now * 5.3)
    rect(ctx, W * 0.5 - 250, 110, 500, 270, "#d8dcd8", f)
    glow(ctx, W * 0.5, 240, 400, "#e8f0ff", 0.18)
    for side in (-1, 1):
        x0 = W * 0.5 + side * 250
        for k in range(5):
            rect(ctx, x0 + side * (k * 14) - (60 if side < 0 else 0), 80, 60, 330, ("#8a1a22", "#a02028")[k % 2], 0.95)
    rect(ctx, W * 0.5 - 330, 60, 660, 40, "#a01e26")
    for k in range(3):
        disc(ctx, 200 + k * 440, 60, 18, "#ffd88a", 0.6)
        glow(ctx, 200 + k * 440, 60, 90, "#ffd88a", 0.25)
    haze(ctx, GY - 160, 100, "#3a1e20", 0.3)
    rect(ctx, 0, GY - 4, W, H - GY + 4, "#5a1a20")


def bg_marquee(ctx, now):
    """A city street outside a cinema at night, 1930s: brick, marquee with chasing bulbs."""
    grad(ctx, [(0, "#1a2038"), (1, "#2a2a40")], 0, GY)
    for k in range(30):
        disc(ctx, (k * 157) % W, (k * 89) % 160 + 10, 1.5, "#f4f0e8", 0.6)
    rect(ctx, 140, 60, W - 280, GY - 60, "#6a3a30")
    for j in range(60, int(GY), 26):
        rect(ctx, 140, j, W - 280, 2, "#000000", 0.12)
    rect(ctx, 240, 140, W - 480, 100, "#1d1a21")
    rect(ctx, 240, 140, W - 480, 6, "#d8b04a")
    rect(ctx, 240, 234, W - 480, 6, "#d8b04a")
    text(ctx, "NOW SHOWING", W * 0.5, 190, 50, "#ffe7a0", outline=None, font=SERIF, shadow=False)
    for k in range(34):
        on = (k + int(now * 8)) % 3 == 0
        disc(ctx, 250 + k * ((W - 500) / 33), 134, 5, "#ffd88a", 1.0 if on else 0.35)
        disc(ctx, 250 + k * ((W - 500) / 33), 246, 5, "#ffd88a", 0.35 if on else 1.0)
    glow(ctx, W * 0.5, 190, 420, "#ffc46b", 0.25)
    rect(ctx, W * 0.5 - 90, GY - 200, 180, 200, "#2a1a14")
    glow(ctx, W * 0.5, GY - 100, 160, "#ffc46b", 0.25)
    rect(ctx, 0, GY - 30, W, 30, "#4a4650")
    rect(ctx, 0, GY - 4, W, H - GY + 4, "#3a3640")


def bg_lobby(ctx, now):
    """A 1940s cinema lobby: warm wallpaper, framed movie posters, sconces."""
    grad(ctx, [(0, "#8a4a3a"), (1, "#7a3e30")], 0, GY)
    for i in range(0, W, 40):
        rect(ctx, i, 0, 2, GY, "#000000", 0.06)
    for k, x in enumerate((80, W - 300)):
        rect(ctx, x, 110, 220, 300, "#d8b04a")
        rect(ctx, x + 10, 120, 200, 280, ("#2a4a6a", "#4a2a4a")[k])
        disc(ctx, x + 110, 220, 50, ("#e8c070", "#e88060")[k], 0.7)
        rect(ctx, x + 30, 330, 160, 14, "#f4f0e8", 0.7)
        rect(ctx, x + 50, 356, 120, 8, "#f4f0e8", 0.5)
    for x in (360, W - 360):
        glow(ctx, x, 150, 120, "#ffd88a", 0.35)
        disc(ctx, x, 150, 10, "#ffe7a0")
    haze(ctx, GY - 160, 100, "#8a4a3a", 0.25)
    rect(ctx, 0, GY - 4, W, H - GY + 4, "#5a1e22")
    for i in range(0, W, 60):
        disc(ctx, i + 30, GY + 40, 8, "#d8b04a", 0.3)


# ------------------------------------------------------------------ scene backgrounds


def bg0(ctx, cam, now):
    bg_room(ctx, now)


def bg1(ctx, cam, now):
    bg_peru(ctx, now)
    rect(ctx, W * 0.5 - 330, 22, 660, 104, "#efe6d4", 0.85 * smooth((now - 0.6) / 0.5))
    label(now, 0.6, "PERU, 6,700 YEARS AGO", "PAREDONES & HUACA PRIETA", x=W * 0.5, y=60, col="#2a1a14",
          sub="#1d1410", ctx=ctx, size=46)


def bg2(ctx, cam, now):
    bg_fair(ctx, now)
    rect(ctx, W * 0.5 - 340, 22, 680, 104, "#1d1612", 0.85 * smooth((now - 0.6) / 0.5))
    label(now, 0.6, "CHICAGO, 1893", "THE WORLD'S FAIR", x=W * 0.5, y=60, ctx=ctx, size=50)


def bg3(ctx, cam, now):
    bg_movie_palace(ctx, now)
    rect(ctx, W * 0.5 - 300, 22, 600, 104, "#1d1612", 0.9 * smooth((now - 0.6) / 0.5))
    label(now, 0.6, "THE 1920s", "FANCY MOVIE PALACES", x=W * 0.5, y=60, ctx=ctx, size=50)


def bg4(ctx, cam, now):
    bg_marquee(ctx, now)
    rect(ctx, W * 0.5 - 320, 22, 640, 104, "#efe6d4", 0.85 * smooth((now - 0.6) / 0.5))
    label(now, 0.6, "THE 1930s", "THE GREAT DEPRESSION", x=W * 0.5, y=60, col="#2a1a14", sub="#1d1410",
          ctx=ctx, size=50)


def bg5(ctx, cam, now):
    bg_lobby(ctx, now)
    rect(ctx, W * 0.5 - 340, 22, 680, 104, "#1d1612", 0.9 * smooth((now - 0.6) / 0.5))
    label(now, 0.6, "USA, 1945", "OVER HALF OF ALL POPCORN", x=W * 0.5, y=60, ctx=ctx, size=50)


def bg6(ctx, cam, now):
    bg_room(ctx, now)


# ------------------------------------------------------------------ foregrounds


def fg0(ctx, cam, now):
    tv_table(ctx, 60)


def fg1(ctx, cam, now):
    clay_pot(ctx, 40, now, T.get("pop", 99))


def fg2(ctx, cam, now):
    wagon(ctx, 150, now)


def fg3(ctx, cam, now):
    ushers_rope(ctx, 40)


def fg4(ctx, cam, now):
    cart(ctx, -60, now)


def fg5(ctx, cam, now):
    stand(ctx, 60, now)


def fg6(ctx, cam, now):
    fg0(ctx, cam, now)


# ------------------------------------------------------------------ cast (dressed by country and era)


def modern(x, face=1):
    return Fig(x=x, face=face, shirt="#3a6a8a", pants="#2a2a3a", name="Today")


def modern2(x, face=1):
    return Fig(x=x, face=face, shirt="#c07a3a", pants="#3a3a4a", hair="bun", name="Friend")


def andean(x, face=1):
    # ancient Peruvian coast: woven cotton tunic with a bright band, bare legs
    return Fig(x=x, face=face, shirt="#a8583a", band="#e8c070", belt="#5a3a6a", name="Fisher")


def andean2(x, face=1):
    return Fig(x=x, face=face, shirt="#d8b890", band="#a8382a", skirt="#5a6a8a", hair="bun", name="Cook")


def cretors(x, face=1):
    # 1890s American inventor: dark suit, waistcoat, top hat, moustache
    return Fig(x=x, face=face, shirt="#2a2a3a", vest="#c8b890", pants="#2a2a3a", hat="tophat",
               hat_color="#1d1a21", mustache=True, name="Cretors")


def lady1890(x, face=1):
    return Fig(x=x, face=face, shirt="#6a3a4a", skirt="#4a2a3a", hair="bun", hat2="bonnet",
               hat2_color="#c8a8a8", name="Lady")


def gent1890(x, face=1):
    return Fig(x=x, face=face, shirt="#5a5a4a", vest="#8a7a5a", pants="#3a3a3a", hat2="cap",
               hat2_color="#3a3226", mustache=True, name="Visitor")


def owner(x, face=1):
    # 1920s-40s theatre owner: tuxedo, bow-tie white shirt front
    return Fig(x=x, face=face, shirt="#1d1a21", vest="#f0ece4", pants="#1d1a21", mustache=True, name="Owner")


def flapper(x, face=1):
    return Fig(x=x, face=face, shirt="#3a6a6a", skirt="#3a6a6a", hair="bun", hat2="bonnet",
               hat2_color="#1d3a3a", name="Patron")


def vendor(x, face=1):
    return Fig(x=x, face=face, shirt="#e8e0d0", apron="#f4f0e8", pants="#3a3a4a", hat2="paper",
               hat2_color="#f4f0e8", name="Vendor")


def worker30(x, face=1):
    return Fig(x=x, face=face, shirt="#6a5a44", pants="#3a3a44", hat2="cap", hat2_color="#3a3226", name="Worker")


def kid30(x, face=1):
    return Fig(x=x, face=face, shirt="#a8583a", pants="#3a3a44", scale=0.7, name="Kid")


# ------------------------------------------------------------------ scenes


def s0(D):
    T.clear()
    T["shock"] = D * 0.32
    sc, w = make3("bg0", D, 1.3, "fg0", 0.5)
    a = add(sc, modern(-260, 1))
    b = add(sc, modern2(390, -1))
    a.do("eat", 0.3, 1.3)
    b.talk(0.5, 1.2)
    a.feel("surprised", T["shock"], 2.0).do("shock", T["shock"], 1.0)
    w.pop(T["shock"] + 0.1, 2.2, "BANNED?!", E.sx(-260), 170, 66, -0.05, "#ffe7a0")
    a.do("think", D - 2.6, 2.4)
    w.pop(D - 2.5, 2.3, "WHERE DOES POPCORN COME FROM?", W / 2, H - 70, 44, -0.02, "#efd9a0")
    return sc


def s1(D):
    T.clear()
    T["pop"] = D * 0.3
    sc, w = make3("bg1", D, 1.3, "fg1", 0.5)
    a = add(sc, andean(-110, 1))
    b = add(sc, andean2(270, -1))
    a.do("stir", 0.4, T["pop"] - 0.2)
    a.feel("surprised", T["pop"], 1.6).do("shock", T["pop"], 0.8)
    w.pop(T["pop"] + 0.1, 2.0, "POP! POP!", W * 0.5, H - 80, 60, -0.04, "#ffe7a0")
    b.do("clap", T["pop"] + 0.6, 1.2).feel("happy", T["pop"] + 0.6, 2.4)
    a.do("eat", T["pop"] + 2.4, 1.6).feel("happy", T["pop"] + 2.4, 2.0)
    w.pop(T["pop"] + 2.4, D - T["pop"] - 2.8, "ANCIENT POPCORN!", W * 0.5, H - 80, 54, 0.03, "#ffe7a0")
    return sc


def s2(D):
    T.clear()
    sc, w = make3("bg2", D, 1.3, "fg2", 0.5)
    c = add(sc, cretors(-150, 1))
    l_ = add(sc, lady1890(-1000, 1))
    g = add(sc, gent1890(-1080, 1))
    c.do("point", 0.6, 1.4).talk(0.6, 1.6)
    w.pop(0.9, 2.2, "STEAM POWERED!", W * 0.5, H - 80, 54, -0.03, "#ffe7a0")
    l_.walk(D * 0.35, 2.0, -420)
    g.walk(D * 0.35 + 0.3, 2.0, -330)
    l_.do("eat", D * 0.35 + 2.3, 1.6).feel("happy", D * 0.35 + 2.3, 2.4)
    g.feel("happy", D * 0.35 + 2.4, 2.4).do("clap", D * 0.35 + 2.5, 1.0)
    w.pop(D * 0.35 + 2.3, D * 0.65 - 2.7, "HOT BUTTERED POPCORN!", W * 0.5, H - 80, 50, 0.03, "#ffe7a0")
    return sc


def s3(D):
    T.clear()
    sc, w = make3("bg3", D, 1.3, "fg3", 0.6)
    o = add(sc, owner(-300, 1))
    p = add(sc, flapper(330, -1))
    p.do("eat", 0.6, 1.2)
    o.feel("angry", 1.0, 2.2).do("shake", 1.0, 1.4)
    w.pop(1.1, D * 0.5 - 1.2, "NO CRUMBS! NO CRUNCH!", W * 0.5, H - 80, 52, -0.03, "#ffe7a0")
    p.feel("sad", D * 0.5, 2.0)
    o.do("point", D * 0.5, 1.4)
    w.pop(D * 0.5 + 0.1, D * 0.5 - 0.6, "NO POPCORN!", W * 0.5, H - 80, 62, 0.03, "#ff9a7a")
    return sc


def s4(D):
    T.clear()
    sc, w = make3("bg4", D, 1.3, "fg4", 0.55)
    v = add(sc, vendor(-260, 1))
    m = add(sc, worker30(1000, -1))
    k = add(sc, kid30(1080, -1))
    v.do("wave", 0.4, 1.4).talk(0.4, 1.6)
    w.pop(0.8, D * 0.45 - 0.8, "5 CENTS A BAG!", W * 0.5, H - 80, 58, -0.03, "#ffe7a0")
    m.walk(D * 0.3, 1.8, 190)
    k.walk(D * 0.3 + 0.2, 1.8, 300)
    m.do("eat", D * 0.3 + 2.2, 1.4).feel("happy", D * 0.3 + 2.2, 2.4)
    k.feel("happy", D * 0.3 + 2.3, 2.4).do("hop", D * 0.3 + 2.4, 0.8)
    w.pop(D * 0.5, D * 0.5 - 0.5, "A TREAT FOR EVERYONE!", W * 0.5, H - 80, 50, 0.03, "#ffe7a0")
    return sc


def s5(D):
    T.clear()
    sc, w = make3("bg5", D, 1.3, "fg5", 0.55)
    o = add(sc, owner(390, -1))
    p = add(sc, flapper(-1000, 1))
    m = add(sc, worker30(-1080, 1))
    o.feel("happy", 0.4, 2.0).do("wave", 0.5, 1.2)
    w.pop(0.9, D * 0.45 - 0.9, "THE SNACK STAND!", W * 0.5, H - 80, 54, -0.03, "#ffe7a0")
    p.walk(D * 0.3, 1.8, -330)
    m.walk(D * 0.3 + 0.3, 1.8, -440)
    p.do("eat", D * 0.3 + 2.2, 1.4).feel("happy", D * 0.3 + 2.2, 2.4)
    o.do("clap", D * 0.5, 1.0)
    w.pop(D * 0.5, D * 0.5 - 0.5, "EATEN AT THE MOVIES!", W * 0.5, H - 80, 52, 0.03, "#ffe7a0")
    return sc


def s6(D):
    T.clear()
    sc, w = make3("bg6", D, 1.3, "fg6", 0.5)
    a = add(sc, modern(-260, 1))
    b = add(sc, modern2(390, -1))
    a.do("shrug", 0.3, 1.6)
    b.do("point", 0.8, 1.4)
    w.pop(0.3, D - 0.5, "SALTY, BUTTERY OR SWEET?", W / 2, H - 70, 50, -0.02, "#efd9a0")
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
