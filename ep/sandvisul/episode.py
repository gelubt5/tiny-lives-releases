"""ToonEngine episode — Povestea Lucrurilor: "Where does the sandwich come from?" (silueta style, 16:9).
International topic (England): bread + meat eaten for ages -> John Montagu, 4th Earl of Sandwich (London, 1700s)
-> legend of the card table (Grosley, 1770s) -> more likely eaten at his desk while running the navy (First Lord of
the Admiralty) -> Edward Gibbon's diary, 1762, first known use of the word -> first sliced bread, Chillicothe,
Missouri, 1928. English on-screen text. The English Short uses shorts/sandvisul.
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


def bread_slices(ctx, x, y, s=1.0, a=1.0, meat=True, toast=False):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    col = "#c8904a" if toast else "#e8d4a8"
    crust = "#a8743a"
    rect(ctx, -30, -10, 60, 10, col, a)
    rect(ctx, -30, -2, 60, 2, crust, a)
    if meat:
        rect(ctx, -27, -16, 54, 6, "#b85a4a", a)
        rect(ctx, -29, -19, 58, 3, "#6a9a3a", a)
    rect(ctx, -30, -29, 60, 10, col, a)
    rect(ctx, -30, -29, 60, 2, crust, a)
    ctx.restore()


def loaf(ctx, x, y, s=1.0, a=1.0, col="#c8884a"):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    ctx.move_to(-50, 0)
    ctx.line_to(-50, -30)
    ctx.curve_to(-50, -54, 50, -54, 50, -30)
    ctx.line_to(50, 0)
    ctx.close_path()
    ctx.set_source_rgba(*rgb(col), a)
    ctx.fill()
    for k in range(3):
        rect(ctx, -30 + k * 24, -44, 10, 3, "#e8c890", 0.6 * a)
    ctx.restore()


def ham(ctx, x, y, s=1.0, a=1.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, 0.6 * s)
    disc(ctx, 0, -20, 26, "#c8706a", a)
    disc(ctx, 0, -20, 18, "#e0948a", a)
    ctx.restore()
    rect(ctx, x + 18, y - 26, 22, 5, "#e8e4dc", a)


def card_table(ctx, x, now, cards=True):
    rect(ctx, x - 170, -104, 340, 18, "#2e5a3a")
    rect(ctx, x - 170, -88, 340, 8, "#3a2a1e")
    for lx in (x - 156, x + 142):
        rect(ctx, lx, -80, 14, 80, "#3a2a1e")
    if cards:
        for k in range(5):
            ctx.save()
            ctx.translate(x - 90 + k * 40, -108)
            ctx.rotate(-0.2 + 0.1 * k)
            rect(ctx, -10, -4, 20, 4, "#f4f0e8")
            ctx.restore()
        for k in range(4):
            disc(ctx, x + 110 + (k % 2) * 10, -108 - k * 3, 6, "#d8b04a")
    candle(ctx, x - 140, -104, now)
    candle(ctx, x + 150, -104, now)


def desk(ctx, x, now, w=320):
    rect(ctx, x - w / 2, -100, w, 16, "#6a4a30")
    rect(ctx, x - w / 2 + 8, -84, 70, 84, "#5a3e28")
    rect(ctx, x + w / 2 - 78, -84, 70, 84, "#5a3e28")
    for k in range(3):
        rect(ctx, x - w / 2 + 20, -74 + k * 26, 46, 3, "#3a2618")
    # papers + a sea chart
    ctx.save()
    ctx.translate(x - 40, -104)
    ctx.rotate(-0.05)
    rect(ctx, -50, -4, 100, 4, "#efe6d0")
    ctx.restore()
    rect(ctx, x + 30, -108, 70, 8, "#e8dcc0")
    rect(ctx, x + 34, -116, 60, 8, "#efe6d0")
    rect(ctx, x - 120, -130, 4, 26, "#f4f0e8")  # quill
    rect(ctx, x - 124, -106, 14, 6, "#2a2a2a")  # ink pot


def slicer(ctx, x, now, t_on=0.0):
    """1920s bread-slicing machine: a frame with many blades and a loaf being pushed through."""
    rect(ctx, x - 160, -110, 320, 18, "#5a5a62")
    rect(ctx, x - 150, -92, 16, 92, "#3a3a40")
    rect(ctx, x + 134, -92, 16, 92, "#3a3a40")
    rect(ctx, x - 30, -260, 60, 150, "#7a7a84")
    rect(ctx, x - 40, -270, 80, 14, "#4a4a52")
    on = smooth((now - t_on) / 0.3)
    for k in range(9):
        rect(ctx, x - 26 + k * 6.5, -250 + 4 * math.sin(now * 30 + k) * on, 2, 130, "#d8dce0")
    # loaf moving from left into machine, coming out sliced on the right
    p = max(0.0, min(1.0, (now - t_on) / 3.0))
    lx = x - 150 + 60 * p
    if p < 1:
        loaf(ctx, lx, -110, 1.0, 1.0)
    for k in range(int(p * 10)):
        rect(ctx, x + 40 + k * 9, -150, 7, 40, "#e8d4a8")
        rect(ctx, x + 40 + k * 9, -150, 7, 4, "#a8743a")
    disc(ctx, x - 60, -200, 22, "#3a3a40")
    ctx.save()
    ctx.translate(x - 60, -200)
    ctx.rotate(now * 6 * on)
    rect(ctx, -2, -20, 4, 40, "#b8bcc0")
    ctx.restore()


def diary(ctx, x, now, t_write):
    rect(ctx, x - 150, -100, 300, 16, "#5a3e28")
    rect(ctx, x - 136, -84, 16, 84, "#3a2618")
    rect(ctx, x + 120, -84, 16, 84, "#3a2618")
    # open book, tilted toward the viewer
    rect(ctx, x - 70, -112, 140, 10, "#3a2a20")
    rect(ctx, x - 66, -116, 64, 8, "#f0e8d0")
    rect(ctx, x + 2, -116, 64, 8, "#f0e8d0")
    candle(ctx, x + 110, -100, now)


def ham_board(ctx, x, now):
    work_table(ctx, x, 260)
    loaf(ctx, x - 60, -96, 0.9)
    ham(ctx, x + 50, -96, 1.0)


# ------------------------------------------------------------------ backgrounds (screen space)


def bg_today(ctx, now):
    """A bright modern kitchen: pale wall, shelves, a window."""
    grad(ctx, [(0, "#e8e0d0"), (1, "#d8ccb8")], 0, GY)
    rect(ctx, W * 0.62, 90, 300, 220, "#9cc0dc", 0.9)
    rect(ctx, W * 0.62, 90, 300, 220, "#000000", 0.0)
    rect(ctx, W * 0.62 + 146, 90, 8, 220, "#f4f0e8")
    rect(ctx, W * 0.62, 196, 300, 8, "#f4f0e8")
    glow(ctx, W * 0.62 + 150, 200, 260, "#fff1cf", 0.35)
    for k in range(2):
        rect(ctx, 80, 150 + k * 110, 300, 10, "#8a6a4a")
        for j in range(4):
            rect(ctx, 100 + j * 70, 150 + k * 110 - 50, 40, 50, ("#c0302a", "#3a6a8a", "#d8b04a", "#6a8a5a")[(j + k) % 4], 0.8)
    haze(ctx, GY - 200, 100, "#f4ecdc", 0.25)
    rect(ctx, 0, GY - 4, W, H - GY + 4, "#7a6a5a")


def bg_london(ctx, now):
    """London, 1700s: a dome on the skyline, Georgian brick terraces, cobbles."""
    grad(ctx, [(0, "#8aa0b8"), (0.7, "#e4dccc"), (1, "#e4dccc")])
    glow(ctx, W * 0.2, 110, 200, "#fff1cf", 0.4)
    # the great dome on the skyline
    cx, cy = W * 0.7, GY - 380
    rect(ctx, cx - 70, cy, 140, 120, "#8a8a8a", 0.55)
    ctx.arc(cx, cy, 70, math.pi, 2 * math.pi)
    ctx.set_source_rgba(*rgb("#7a8080"), 0.55)
    ctx.fill()
    rect(ctx, cx - 8, cy - 110, 16, 44, "#7a8080", 0.55)
    disc(ctx, cx, cy - 116, 8, "#7a8080", 0.55)
    haze(ctx, GY - 330, 100, "#e8e0d0", 0.35)
    r = random.Random(8)
    x = -10
    while x < W + 10:
        w_ = r.uniform(170, 220)
        h_ = r.uniform(250, 300)
        rect(ctx, x, GY - 60 - h_, w_, h_, r.choice(("#9a5a44", "#8a4a3a", "#a8684e")), 0.95)
        rect(ctx, x, GY - 60 - h_, w_, 14, "#e8e0d0", 0.9)  # cornice
        for j in range(3):
            for k in range(3):
                rect(ctx, x + 24 + k * (w_ - 48) / 3, GY - 60 - h_ + 36 + j * 72, 30, 48, "#e8dcc0", 0.6)
        rect(ctx, x + w_ / 2 - 18, GY - 130, 36, 70, "#2a2a30")
        for q in range(2):
            rect(ctx, x + 20 + q * (w_ - 50), GY - 60 - h_ - 40, 12, 40, "#6a3a2e", 0.95)
        x += w_ + 2
    rect(ctx, 0, GY - 60, W, 60, "#8a8478")
    for i in range(0, W, 30):
        rect(ctx, i, GY - 60, 2, 60, "#000000", 0.1)
    rect(ctx, 0, GY - 4, W, H - GY + 4, "#5a564e")


def bg_cardroom(ctx, now):
    """A London club room at night: dark green panelling, portraits, a chandelier glow."""
    grad(ctx, [(0, "#1e2a24"), (1, "#2e3e32")], 0, GY)
    for i in range(0, W, 160):
        rect(ctx, i + 20, 120, 120, 300, "#26362c")
        rect(ctx, i + 20, 120, 120, 4, "#c8a860", 0.4)
    for x in (260, W - 260):
        rect(ctx, x - 60, 150, 120, 150, "#c8a860", 0.6)
        rect(ctx, x - 52, 158, 104, 134, "#4a3a2e")
        disc(ctx, x, 210, 22, "#8a6a50")
        rect(ctx, x - 28, 236, 56, 50, "#3a2a2a")
    glow(ctx, W * 0.5, 90, 300, "#ffc46b", 0.25)
    for k in range(5):
        disc(ctx, W * 0.5 - 80 + k * 40, 90, 5, "#ffd88a")
    haze(ctx, GY - 200, 100, "#3a3020", 0.25)
    rect(ctx, 0, GY - 4, W, H - GY + 4, "#3a2618")


def bg_admiralty(ctx, now):
    """An office in the Admiralty: tall window with ship masts outside, a big sea chart on the wall."""
    grad(ctx, [(0, "#d8ccb0"), (1, "#c8b898")], 0, GY)
    plaster(ctx, 0, 0, W, GY, "#8a7a5a")
    wx, wy = W * 0.68, 100
    rect(ctx, wx, wy, 260, 300, "#9ab4c8")
    for k in range(3):
        rect(ctx, wx + 40 + k * 80, wy + 60, 4, 240, "#4a3a30")
        rect(ctx, wx + 20 + k * 80, wy + 110, 44, 3, "#4a3a30")
    rect(ctx, wx, wy + 250, 260, 50, "#5a7a8a")
    rect(ctx, wx + 126, wy, 8, 300, "#e8e0d0")
    rect(ctx, wx, wy + 146, 260, 8, "#e8e0d0")
    rect(ctx, wx - 10, wy - 10, 280, 10, "#e8e0d0")
    # sea chart
    rect(ctx, 120, 130, 330, 220, "#e8dcb8")
    ctx.move_to(140, 300)
    ctx.curve_to(200, 200, 300, 260, 340, 170)
    ctx.curve_to(380, 150, 420, 200, 430, 180)
    ctx.set_source_rgba(*rgb("#6a8a5a"), 0.8)
    ctx.set_line_width(5)
    ctx.stroke()
    for k in range(4):
        rect(ctx, 140, 150 + k * 50, 290, 1, "#8a7a5a", 0.5)
    haze(ctx, GY - 200, 100, "#e8dcc0", 0.2)
    rect(ctx, 0, GY - 4, W, H - GY + 4, "#5a3e28")


def bg_study(ctx, now):
    """A writer's study, 1760s: bookshelves, night window, warm candle light."""
    grad(ctx, [(0, "#2a2420"), (1, "#3a3028")], 0, GY)
    r = random.Random(5)
    for sx_ in (60, W - 420):
        rect(ctx, sx_, 90, 360, 420, "#4a3424")
        for j in range(5):
            rect(ctx, sx_, 100 + j * 82, 360, 8, "#2a1e16")
            x = sx_ + 10
            while x < sx_ + 340:
                bw = r.uniform(12, 22)
                rect(ctx, x, 108 + j * 82, bw, 72 - r.uniform(0, 16),
                     r.choice(("#7a2a22", "#2a4a3a", "#6a5a3a", "#3a3a5a", "#8a6a3a")), 0.9)
                x += bw + 2
    rect(ctx, W * 0.5 - 90, 120, 180, 220, "#1a2440")
    disc(ctx, W * 0.5 + 40, 170, 18, "#f0e8c8")
    rect(ctx, W * 0.5 - 2, 120, 4, 220, "#3a2a20")
    glow(ctx, W * 0.5, GY - 150, 360, "#ffc46b", 0.2)
    rect(ctx, 0, GY - 4, W, H - GY + 4, "#3a2618")


def bg_missouri(ctx, now):
    """A small-town Missouri bakery, 1928: brick wall, shelves of loaves, a shop window."""
    grad(ctx, [(0, "#c8a88a"), (1, "#b8987a")], 0, GY)
    for j in range(0, int(GY), 30):
        rect(ctx, 0, j, W, 2, "#000000", 0.06)
        off = 0 if (j // 30) % 2 else 30
        for i in range(off, W, 60):
            rect(ctx, i, j, 2, 30, "#000000", 0.05)
    for k in range(2):
        rect(ctx, 60, 170 + k * 120, 360, 12, "#6a4a30")
        for q in range(4):
            loaf(ctx, 110 + q * 85, 170 + k * 120, 0.7)
    wx = W * 0.64
    rect(ctx, wx, 110, 340, 260, "#a8c4d8", 0.85)
    rect(ctx, wx, 110, 340, 10, "#3a3a3a")
    rect(ctx, wx + 166, 110, 8, 260, "#3a3a3a")
    text(ctx, "BAKERY", wx + 85, 160, 34, "#f4e8c8", outline=None, font=SERIF, shadow=False)
    glow(ctx, W * 0.5, 160, 400, "#fff1cf", 0.2)
    rect(ctx, 0, GY - 4, W, H - GY + 4, "#5a4a3a")


# ------------------------------------------------------------------ scene backgrounds


def bg0(ctx, cam, now):
    bg_today(ctx, now)


def bg1(ctx, cam, now):
    bg_london(ctx, now)
    rect(ctx, W * 0.5 - 320, 22, 640, 104, "#efe6d4", 0.85 * smooth((now - 0.6) / 0.5))
    label(now, 0.6, "LONDON, ENGLAND", "JOHN MONTAGU, 4TH EARL OF SANDWICH", x=W * 0.5, y=60, col="#2a1a14",
          sub="#1d1410", ctx=ctx, size=50)


def bg2(ctx, cam, now):
    bg_cardroom(ctx, now)
    rect(ctx, W * 0.5 - 220, 22, 440, 104, "#1d1612", 0.9 * smooth((now - 0.6) / 0.5))
    label(now, 0.6, "LEGEND SAYS...", "AT THE CARD TABLE", x=W * 0.5, y=60, ctx=ctx, size=50)


def bg3(ctx, cam, now):
    bg_admiralty(ctx, now)
    rect(ctx, W * 0.5 - 300, 22, 600, 104, "#1d1612", 0.9 * smooth((now - 0.6) / 0.5))
    label(now, 0.6, "THE ADMIRALTY", "RUNNING THE BRITISH NAVY", x=W * 0.5, y=60, ctx=ctx, size=50)


def bg4(ctx, cam, now):
    bg_study(ctx, now)
    rect(ctx, W * 0.5 - 260, 22, 520, 104, "#efe6d4", 0.85 * smooth((now - 0.6) / 0.5))
    label(now, 0.6, "1762", "EDWARD GIBBON'S DIARY", x=W * 0.5, y=60, col="#2a1a14", sub="#1d1410",
          ctx=ctx, size=54)


def bg5(ctx, cam, now):
    bg_missouri(ctx, now)
    rect(ctx, W * 0.5 - 360, 22, 720, 104, "#1d1612", 0.9 * smooth((now - 0.6) / 0.5))
    label(now, 0.6, "CHILLICOTHE, MISSOURI, 1928", "THE FIRST SLICED BREAD", x=W * 0.5, y=60, ctx=ctx, size=42)


def bg6(ctx, cam, now):
    bg_today(ctx, now)


# ------------------------------------------------------------------ foregrounds


def fg0(ctx, cam, now):
    work_table(ctx, 120, 260)
    plate(ctx, 120, -96, 1.0, 110)
    bread_slices(ctx, 120, -100, 1.3)


def fg1(ctx, cam, now):
    ham_board(ctx, -300, now)


def fg2(ctx, cam, now):
    card_table(ctx, 40, now)
    k = smooth((now - T.get("snack", 99)) / 0.4)
    if k:
        plate(ctx, 120, -104, k, 80)
        bread_slices(ctx, 120, -106, 0.9, k)


def fg3(ctx, cam, now):
    desk(ctx, 60, now)
    k = smooth((now - T.get("snack", 99)) / 0.4)
    if k:
        bread_slices(ctx, -50, -104, 0.9, k)


def fg4(ctx, cam, now):
    diary(ctx, 0, now, T.get("write", 99))


def fg5(ctx, cam, now):
    slicer(ctx, 60, now, T.get("slice", 99))


def fg6(ctx, cam, now):
    fg0(ctx, cam, now)


def fg_note(ctx, now):
    """Screen-space: the diary page close-up with the famous words."""
    k = smooth((now - T.get("write", 99)) / 0.5) * (1 - smooth((now - T.get("write_end", 99)) / 0.4))
    if not k:
        return
    rect(ctx, W * 0.62 - 280, 160, 560, 230, "#f0e8d0", 0.95 * k)
    for j in range(5):
        rect(ctx, W * 0.62 - 250, 210 + j * 36, 500, 1, "#8a7a5a", 0.4 * k)
    text(ctx, "\"a bit of cold meat,", W * 0.62, 230, 40, "#3a2618", outline=None, font=SERIF, a=k, shadow=False)
    text(ctx, "or a Sandwich\"", W * 0.62, 290, 46, "#3a2618", outline=None, font=SERIF, a=k, shadow=False)
    text(ctx, "Nov. 24, 1762", W * 0.62, 350, 24, "#6a4a30", outline=None, font=SERIF, a=k, shadow=False)


def bg4n(ctx, cam, now):
    bg4(ctx, cam, now)


# ------------------------------------------------------------------ cast (dressed by country and era)


def modern(x, face=1):
    return Fig(x=x, face=face, shirt="#3a6a8a", pants="#2a2a3a", name="Today")


def modern2(x, face=1):
    return Fig(x=x, face=face, shirt="#c07a3a", pants="#3a3a4a", hair="bun", name="Friend")


def earl(x, face=1, tri=True):
    # English nobleman, 1700s: red coat, waistcoat, breeches, powdered wig (+ tricorn outdoors)
    return Fig(x=x, face=face, shirt="#8a2a2a", vest="#d8c08a", pants="#2a2a3a",
               hat2="wigtri" if tri else "wig", hat2_color="#1d1a21", name="Earl")


def gent(x, face=1, coat="#2a4a3a"):
    return Fig(x=x, face=face, shirt=coat, vest="#e8dcc0", pants="#2a2a2a", hat2="wig",
               hat2_color="#1d1a21", name="Gent")


def servant(x, face=1):
    return Fig(x=x, face=face, shirt="#3a3a4a", apron="#f0ece0", pants="#2a2a2a", name="Servant")


def londoner(x, face=1):
    # 18th-century working Londoner: brown coat, cap
    return Fig(x=x, face=face, shirt="#6a5a44", vest="#4a3a2a", pants="#3a3a3a", hat2="cap",
               hat2_color="#4a3a2a", name="Londoner")


def gibbon(x, face=1):
    return Fig(x=x, face=face, shirt="#4a3a5a", vest="#e8dcc0", pants="#2a2a2a", hat2="wig",
               hat2_color="#1d1a21", scale=0.95, name="Gibbon")


def baker(x, face=1):
    # 1920s American baker: white shirt, apron, paper cap
    return Fig(x=x, face=face, shirt="#f0ece4", apron="#f0ece4", pants="#3a3a4a", hat2="paper",
               hat2_color="#f4f0e8", mustache=True, name="Baker")


def shopper(x, face=1):
    return Fig(x=x, face=face, shirt="#5a7a6a", skirt="#6a4a5a", hair="bun", hat2="bonnet",
               hat2_color="#8a5a6a", name="Shopper")


# ------------------------------------------------------------------ scenes


def s0(D):
    T.clear()
    T["shock"] = D * 0.3
    sc, w = make3("bg0", D, 1.3, "fg0", 0.5)
    a = add(sc, modern(-260, 1))
    b = add(sc, modern2(400, -1))
    a.do("eat", 0.3, 1.2)
    b.talk(0.5, 1.2)
    a.feel("surprised", T["shock"], 2.0).do("shock", T["shock"], 1.0)
    w.pop(T["shock"] + 0.1, 2.2, "CARDS?!", E.sx(-260), 170, 64, -0.05, "#ffe7a0")
    a.do("think", D - 2.6, 2.4)
    w.pop(D - 2.5, 2.3, "WHERE DOES THE SANDWICH COME FROM?", W / 2, H - 70, 42, -0.02, "#efd9a0")
    return sc


def s1(D):
    T.clear()
    sc, w = make3("bg1", D, 1.3, "fg1", 0.5)
    p = add(sc, londoner(-140, -1))
    e = add(sc, earl(-1000, 1))
    p.do("eat", 0.5, 1.6).feel("happy", 0.6, 1.8)
    w.pop(0.8, 2.0, "BREAD + MEAT", W * 0.5, H - 80, 54, -0.03, "#ffe7a0")
    e.walk(D * 0.4, 2.0, 220)
    e.do("bow", D * 0.4 + 2.2, 1.2).feel("happy", D * 0.4 + 2.2, 2.0)
    w.pop(D * 0.4 + 2.2, D * 0.6 - 2.6, "THE EARL OF SANDWICH!", W * 0.5, H - 80, 52, 0.03, "#ffe7a0")
    return sc


def s2(D):
    T.clear()
    T["snack"] = D * 0.4
    sc, w = make3("bg2", D, 1.3, "fg2", 0.6)
    a = add(sc, gent(-200, 1))
    e = add(sc, earl(250, -1, tri=False))
    s = add(sc, servant(-1000, 1))
    a.talk(0.4, 1.0)
    e.do("think", 0.5, 1.4)
    s.walk(T["snack"] - 1.6, 1.6, -40).do("offer", T["snack"] - 0.1, 1.0)
    s.walk(T["snack"] + 1.0, 1.6, -1000)
    e.do("eat", T["snack"] + 0.6, 1.6).feel("happy", T["snack"] + 0.6, 2.4)
    w.pop(T["snack"] + 0.8, D - T["snack"] - 1.2, "NO GREASY FINGERS!", W * 0.5, H - 80, 52, -0.03, "#ffe7a0")
    return sc


def s3(D):
    T.clear()
    T["snack"] = D * 0.45
    sc, w = make3("bg3", D, 1.3, "fg3", 0.5)
    e = add(sc, earl(-170, 1, tri=False))
    e.do("stir", 0.4, T["snack"] - 0.6).do("eat", T["snack"] + 0.3, 1.6)
    w.pop(0.9, T["snack"] - 1.2, "SO MUCH WORK!", W * 0.5, H - 80, 54, -0.03, "#ffe7a0")
    e.feel("happy", T["snack"] + 0.4, 2.4)
    w.pop(T["snack"] + 0.4, D - T["snack"] - 0.8, "LUNCH AT THE DESK!", W * 0.5, H - 80, 52, 0.03, "#ffe7a0")
    return sc


def s4(D):
    T.clear()
    T["write"] = D * 0.35
    T["write_end"] = D * 0.82
    sc, w = make3("bg4", D, 1.3, "fg4", 0.6)
    w.note = fg_note
    g = add(sc, gibbon(-330, 1))
    g.do("stir", 0.4, T["write"] - 0.2).do("think", T["write"] + 0.3, 1.4)
    g.feel("happy", T["write"] + 0.4, 2.4)
    w.pop(T["write_end"] + 0.1, D - T["write_end"] - 0.4, "FIRST KNOWN USE!", W * 0.5, H - 80, 54, -0.03,
          "#ffe7a0")
    return sc


def s5(D):
    T.clear()
    T["slice"] = 1.2
    sc, w = make3("bg5", D, 1.3, "fg5", 0.5)
    b = add(sc, baker(-320, 1))
    c = add(sc, shopper(1000, -1))
    b.do("point", 0.6, 1.2)
    w.pop(T["slice"] + 0.8, 2.4, "SLICED BREAD!", W * 0.5, H - 80, 58, -0.03, "#ffe7a0")
    c.walk(D * 0.45, 1.8, 400)
    c.feel("happy", D * 0.45 + 1.9, 2.4).do("clap", D * 0.45 + 2.0, 1.0)
    w.pop(D * 0.45 + 2.0, D * 0.55 - 2.4, "EVEN EASIER!", W * 0.5, H - 80, 56, 0.03, "#ffe7a0")
    return sc


def s6(D):
    T.clear()
    sc, w = make3("bg6", D, 1.3, "fg6", 0.5)
    a = add(sc, modern(-260, 1))
    b = add(sc, modern2(400, -1))
    a.do("shrug", 0.3, 1.6)
    b.do("point", 0.8, 1.4)
    w.pop(0.3, D - 0.5, "CARD TABLE OR DESK?", W / 2, H - 70, 54, -0.02, "#efd9a0")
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
