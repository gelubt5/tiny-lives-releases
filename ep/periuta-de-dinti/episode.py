"""ToonEngine episode — Povestea Lucrurilor: "Where does the toothbrush come from?" (silueta style, 16:9).
International topic (China -> England -> USA): chew sticks (~3000 BC) -> first bristle toothbrush, China 1498
(hog bristles, bone/bamboo handle) -> William Addis, Newgate prison 1770 (legend: bone + bristles), first
mass-produced toothbrush ~1780, company today "Wisdom" -> DuPont nylon bristles 1938.
English on-screen text. The English Short uses shorts/periuta-de-dinti.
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


def brush(ctx, x, y, s=1.0, a=1.0, handle="#e8e4dc", bristle="#f4f0e8", rot=0.0):
    """A toothbrush lying/standing: handle + a tuft block of bristles."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(s, s)
    rect(ctx, -60, -6, 120, 10, handle, a)
    for k in range(6):
        rect(ctx, 28 + k * 5, -22, 3, 16, bristle, a)
    ctx.restore()


def twig(ctx, x, y, s=1.0, a=1.0, rot=0.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(s, s)
    rect(ctx, -50, -3, 90, 6, "#7a5a3a", a)
    for k in range(5):
        ctx.move_to(40, 0)
        ctx.line_to(56, -8 + k * 4)
        ctx.set_line_width(2)
        ctx.set_source_rgba(*rgb("#c8a878"), a)
        ctx.stroke()
    ctx.restore()


def sink(ctx, x):
    rect(ctx, x - 120, -110, 240, 20, "#f0f0ec")
    ctx.move_to(x - 110, -90)
    ctx.curve_to(x - 100, -40, x + 100, -40, x + 110, -90)
    ctx.close_path()
    ctx.set_source_rgba(*rgb("#e4e4e0"), 1)
    ctx.fill()
    rect(ctx, x - 20, -60, 40, 60, "#d8d8d4")
    rect(ctx, x - 6, -140, 12, 30, "#b8bcc4")
    rect(ctx, x - 6, -140, 34, 10, "#b8bcc4")
    # cup with brushes
    rect(ctx, x + 70, -150, 34, 40, "#6a9ac0")
    brush(ctx, x + 80, -170, 0.5, rot=-1.3, handle="#3a8ac0")
    brush(ctx, x + 94, -168, 0.5, rot=-1.7, handle="#e86a6a")


def mud_wall(ctx, x):
    rect(ctx, x - 160, -70, 320, 70, "#b8946a")
    for k in range(4):
        rect(ctx, x - 160, -70 + k * 18, 320, 2, "#8a6a4a", 0.4)
    for k in range(4):
        twig(ctx, x - 110 + k * 60, -78, 0.8, rot=0.1 * (k - 2))


def craft_table(ctx, x, now, t_show):
    rect(ctx, x - 170, -100, 340, 16, "#7a3a2a")
    rect(ctx, x - 160, -84, 14, 84, "#4a2418")
    rect(ctx, x + 146, -84, 14, 84, "#4a2418")
    # bamboo canes + finished brushes
    for k in range(3):
        rect(ctx, x - 150 + k * 8, -104, 6, -1, "#a8b060")
        rect(ctx, x - 150, -108 - k * 6, 120, 5, "#a8b060")
    k = smooth((now - t_show) / 0.4)
    for j in range(3):
        brush(ctx, x + 60 + j * 10, -112 - j * 12, 0.9, handle="#c8b070", bristle="#3a2a22", a=max(0.3, k))
    # a bundle of dark hog bristles
    for j in range(10):
        rect(ctx, x - 10 + j * 3, -130, 2, 26, "#2a2a2a")


def cell(ctx, x, now, t_bone, t_brush):
    # straw bed + bench
    rect(ctx, x - 300, -40, 200, 40, "#c8a860")
    for k in range(20):
        rect(ctx, x - 300 + k * 10, -46 + (k % 3) * 3, 8, 3, "#a88a40")
    rect(ctx, x - 60, -70, 160, 12, "#5a4636")
    rect(ctx, x - 50, -58, 10, 58, "#4a3626")
    rect(ctx, x + 80, -58, 10, 58, "#4a3626")
    # plate with leftover bone
    k = smooth((now - t_bone) / 0.4)
    ctx.save()
    ctx.translate(x + 20, -72)
    ctx.scale(1, 0.25)
    disc(ctx, 0, 0, 40, "#a8a8a0", 1)
    ctx.restore()
    if k and now < t_brush:
        rect(ctx, x, -84, 50, 8, "#f0ead8", k)
        disc(ctx, x, -80, 7, "#f0ead8", k)
        disc(ctx, x + 50, -80, 7, "#f0ead8", k)
    b = smooth((now - t_brush) / 0.4)
    if b:
        brush(ctx, x + 20, -84, 1.1, handle="#f0ead8", bristle="#3a2a22", a=b)


def broom(ctx, x, a=1.0):
    rect(ctx, x - 3, -200, 6, 170, "#7a5a3a", a)
    ctx.move_to(x - 26, 0)
    ctx.line_to(x - 8, -40)
    ctx.line_to(x + 8, -40)
    ctx.line_to(x + 26, 0)
    ctx.close_path()
    ctx.set_source_rgba(*rgb("#c8a860"), a)
    ctx.fill()


def workshop(ctx, x, now):
    rect(ctx, x - 200, -100, 400, 16, "#6a4a30")
    rect(ctx, x - 190, -84, 14, 84, "#4a3326")
    rect(ctx, x + 176, -84, 14, 84, "#4a3326")
    for j in range(8):
        brush(ctx, x - 150 + j * 40, -104, 0.5, handle="#f0ead8", bristle="#3a2a22", rot=-0.2)
    # crates
    for k in range(2):
        rect(ctx, x + 230, -70 - k * 70, 110, 66, "#8a6a44")
        rect(ctx, x + 230, -70 - k * 70, 110, 4, "#5a4030")
        text(ctx, "ADDIS", x + 285, -40 - k * 70, 22, "#3a2618", outline=None, font=SERIF, shadow=False)


def lab_bench(ctx, x, now, t_nylon):
    rect(ctx, x - 210, -100, 420, 16, "#2a2a2e")
    rect(ctx, x - 200, -84, 120, 84, "#e8e4dc")
    rect(ctx, x + 80, -84, 120, 84, "#e8e4dc")
    for k, col in enumerate(("#6ac0a0", "#c0a0e0", "#e8c060")):
        fx = x - 170 + k * 60
        ctx.move_to(fx - 18, -100)
        ctx.line_to(fx - 6, -140)
        ctx.line_to(fx - 6, -170)
        ctx.line_to(fx + 6, -170)
        ctx.line_to(fx + 6, -140)
        ctx.line_to(fx + 18, -100)
        ctx.close_path()
        ctx.set_source_rgba(*rgb("#d8e8f0"), 0.7)
        ctx.fill()
        rect(ctx, fx - 14, -116, 28, 14, col, 0.8)
    # spool of nylon thread
    disc(ctx, x + 60, -126, 24, "#f4f4f8")
    disc(ctx, x + 60, -126, 8, "#8a8a90")
    k = smooth((now - t_nylon) / 0.5)
    if k:
        brush(ctx, x + 160, -110, 1.2, handle="#3a8ac0", bristle="#f8f8ff", a=k)
        glow(ctx, x + 180, -126, 60, "#ffffff", 0.4 * k)


# ------------------------------------------------------------------ backgrounds (screen space)


def bg_bath(ctx, now):
    """A bright modern bathroom: tiles, mirror, a small window."""
    grad(ctx, [(0, "#dfe8ec"), (1, "#cfd8dc")], 0, GY)
    for j in range(0, int(GY), 48):
        rect(ctx, 0, j, W, 2, "#a8b4bc", 0.5)
    for i in range(0, W, 48):
        rect(ctx, i, 0, 2, GY, "#a8b4bc", 0.5)
    rect(ctx, W * 0.5 - 170, 100, 340, 260, "#9aa4aa")
    rect(ctx, W * 0.5 - 160, 110, 320, 240, "#c8dce8")
    ctx.move_to(W * 0.5 - 120, 130)
    ctx.line_to(W * 0.5 - 60, 130)
    ctx.line_to(W * 0.5 - 140, 250)
    ctx.close_path()
    ctx.set_source_rgba(1, 1, 1, 0.35)
    ctx.fill()
    rect(ctx, W - 230, 90, 140, 120, "#a8d0ec")
    glow(ctx, W - 160, 150, 220, "#fff1cf", 0.3)
    haze(ctx, GY - 160, 100, "#eef4f6", 0.25)
    rect(ctx, 0, GY - 4, W, H - GY + 4, "#8a9aa4")


def bg_ancient(ctx, now):
    """An ancient river valley: warm sky, date palms, flat-roofed mud-brick houses."""
    grad(ctx, [(0, "#d8a878"), (0.65, "#f0dcb8"), (1, "#f0dcb8")])
    glow(ctx, W * 0.75, 150, 240, "#fff1cf", 0.5)
    ridge(ctx, GY - 200, 24, "#c8a07a", seed=2, a=0.6)
    rect(ctx, 0, GY - 170, W, 26, "#7a9aa0", 0.7)
    haze(ctx, GY - 230, 100, "#f0dcb8", 0.4)
    r = random.Random(4)
    for k in range(6):
        px = 80 + k * 230 + r.uniform(-30, 30)
        ph = r.uniform(170, 240)
        ctx.move_to(px, GY - 60)
        ctx.curve_to(px + 10, GY - 60 - ph * 0.5, px - 6, GY - 60 - ph * 0.8, px + 8, GY - 60 - ph)
        ctx.set_line_width(9)
        ctx.set_source_rgba(*rgb("#6a5034"), 0.85)
        ctx.stroke()
        for j in range(6):
            ang = j * math.pi / 3 + 0.3
            ctx.move_to(px + 8, GY - 60 - ph)
            ctx.curve_to(px + 8 + 40 * math.cos(ang), GY - 60 - ph - 30,
                         px + 8 + 70 * math.cos(ang), GY - 60 - ph + 10 + 20 * abs(math.sin(ang)),
                         px + 8 + 80 * math.cos(ang), GY - 60 - ph + 40)
            ctx.set_line_width(7)
            ctx.set_source_rgba(*rgb("#4a6a3a"), 0.85)
            ctx.stroke()
    for k, (hx, hw, hh) in enumerate(((140, 200, 130), (W - 420, 240, 150))):
        rect(ctx, hx, GY - 60 - hh, hw, hh, "#c8a07a")
        rect(ctx, hx - 6, GY - 66 - hh, hw + 12, 10, "#b08a64")
        rect(ctx, hx + hw * 0.4, GY - 60 - 70, 40, 70, "#4a3424")
    rect(ctx, 0, GY - 60, W, 60, "#d8b88a")
    rect(ctx, 0, GY - 4, W, H - GY + 4, "#b08a5a")


def bg_ming(ctx, now):
    """China, Ming dynasty: red walls, curved grey-tiled roofs, a pine and misty hills."""
    grad(ctx, [(0, "#b8c8c0"), (0.7, "#ece4d0"), (1, "#ece4d0")])
    ridge(ctx, GY - 300, 60, "#8aa098", seed=6, a=0.6)
    haze(ctx, GY - 320, 120, "#ece4d0", 0.5)
    for k, (rx, rw) in enumerate(((-40, 560), (W - 520, 580))):
        rect(ctx, rx, GY - 280, rw, 220, "#a8382a")
        for j in range(int(rw / 70)):
            rect(ctx, rx + 30 + j * 70, GY - 280, 14, 220, "#7a2418")
        ctx.move_to(rx - 50, GY - 270)
        ctx.curve_to(rx + 40, GY - 290, rx + 80, GY - 330, rx + 120, GY - 360)
        ctx.line_to(rx + rw - 120, GY - 360)
        ctx.curve_to(rx + rw - 80, GY - 330, rx + rw - 40, GY - 290, rx + rw + 50, GY - 270)
        ctx.close_path()
        ctx.set_source_rgba(*rgb("#4a5058"), 1)
        ctx.fill()
        for j in range(int(rw / 24)):
            rect(ctx, rx + 120 + j * 24 * (rw - 240) / rw, GY - 356, 3, 40, "#2a3038", 0.5)
        rect(ctx, rx + rw / 2 - 50, GY - 200, 100, 140, "#3a1a14")
    # pine
    px = W * 0.5
    rect(ctx, px - 8, GY - 300, 16, 240, "#4a3424")
    for j in range(4):
        ctx.save()
        ctx.translate(px + (-1) ** j * 40, GY - 300 + j * 40)
        ctx.scale(1, 0.35)
        disc(ctx, 0, 0, 80, "#3a5a3a", 0.9)
        ctx.restore()
    for k in (W * 0.32, W * 0.68):
        disc(ctx, k, GY - 240, 18, "#e8a040", 0.9)
        glow(ctx, k, GY - 240, 60, "#ffc46b", 0.3)
    rect(ctx, 0, GY - 60, W, 60, "#b8ac98")
    rect(ctx, 0, GY - 4, W, H - GY + 4, "#7a7064")


def bg_newgate(ctx, now):
    """A cell in Newgate prison, London, 1770: big grey stones, a barred window with a shaft of light."""
    grad(ctx, [(0, "#4a4a50"), (1, "#3a3a40")], 0, GY)
    r = random.Random(12)
    for j in range(0, int(GY), 60):
        off = 0 if (j // 60) % 2 else 50
        for i in range(-50 + off, W, 100):
            rect(ctx, i + 2, j + 2, 96, 56, r.choice(("#56565c", "#4e4e54", "#5c5a5e")))
    wx, wy = W * 0.62, 110
    rect(ctx, wx, wy, 180, 140, "#a8b8c8")
    for k in range(5):
        rect(ctx, wx + 18 + k * 34, wy, 8, 140, "#2a2a2e")
    ctx.move_to(wx, wy + 140)
    ctx.line_to(wx + 180, wy + 140)
    ctx.line_to(wx - 60, GY)
    ctx.line_to(wx - 340, GY)
    ctx.close_path()
    ctx.set_source_rgba(1, 0.95, 0.8, 0.10)
    ctx.fill()
    haze(ctx, GY - 160, 100, "#3a3a40", 0.3)
    rect(ctx, 0, GY - 4, W, H - GY + 4, "#2e2e32")


def bg_workshop(ctx, now):
    """A London workshop, 1780s: timber beams, shelves of brushes, a window onto brick houses."""
    grad(ctx, [(0, "#c8b090"), (1, "#b8a080")], 0, GY)
    plaster(ctx, 0, 0, W, GY, "#6a5a40")
    for i in (0, W * 0.33, W * 0.66, W - 30):
        rect(ctx, i, 0, 30, GY, "#5a4030")
    rect(ctx, 0, 60, W, 26, "#5a4030")
    for k in range(3):
        rect(ctx, 80, 170 + k * 100, 300, 10, "#5a4030")
        for j in range(9):
            brush(ctx, 100 + j * 32, 168 + k * 100, 0.3, handle="#f0ead8", bristle="#3a2a22", rot=-1.5)
    wx = W * 0.6
    rect(ctx, wx, 140, 260, 220, "#a8bcc8")
    ctx.save()
    ctx.rectangle(wx, 140, 260, 220)
    ctx.clip()
    roofs(ctx, 330, "#8a5a44", 3, 0.8)
    ctx.restore()
    rect(ctx, wx + 126, 140, 8, 220, "#3a2a20")
    rect(ctx, wx, 246, 260, 8, "#3a2a20")
    glow(ctx, wx + 130, 250, 260, "#fff1cf", 0.3)
    haze(ctx, GY - 160, 100, "#c8b090", 0.25)
    rect(ctx, 0, GY - 4, W, H - GY + 4, "#5a4030")


def bg_lab(ctx, now):
    """An American chemistry lab, 1938: white tiles, shelves of bottles, big windows."""
    grad(ctx, [(0, "#e8ece8"), (1, "#d8dcd8")], 0, GY)
    for j in range(int(GY * 0.55), int(GY), 30):
        rect(ctx, 0, j, W, 2, "#a8b0a8", 0.6)
    for i in range(0, W, 30):
        rect(ctx, i, int(GY * 0.55), 2, GY - int(GY * 0.55), "#a8b0a8", 0.6)
    for k in range(2):
        rect(ctx, 70, 140 + k * 90, 340, 10, "#5a5a60")
        for j in range(8):
            col = ("#8ac0a0", "#c0a060", "#a0a0d0", "#d08a6a")[j % 4]
            rect(ctx, 86 + j * 40, 100 + k * 90, 24, 40, col, 0.8)
    for k in range(2):
        rect(ctx, W * 0.56 + k * 200, 90, 170, 230, "#b8d4e4")
        rect(ctx, W * 0.56 + k * 200 + 81, 90, 8, 230, "#5a5a60")
        rect(ctx, W * 0.56 + k * 200, 200, 170, 8, "#5a5a60")
    glow(ctx, W * 0.7, 200, 300, "#fff8e8", 0.3)
    haze(ctx, GY - 160, 100, "#e8ece8", 0.25)
    rect(ctx, 0, GY - 4, W, H - GY + 4, "#5a5e5a")


# ------------------------------------------------------------------ scene backgrounds


def bg0(ctx, cam, now):
    bg_bath(ctx, now)


def bg1(ctx, cam, now):
    bg_ancient(ctx, now)
    rect(ctx, W * 0.5 - 320, 22, 640, 104, "#efe6d4", 0.85 * smooth((now - 0.6) / 0.5))
    label(now, 0.6, "5,000 YEARS AGO", "CHEW STICKS", x=W * 0.5, y=60, col="#2a1a14", sub="#1d1410",
          ctx=ctx, size=50)


def bg2(ctx, cam, now):
    bg_ming(ctx, now)
    rect(ctx, W * 0.5 - 340, 22, 680, 104, "#1d1612", 0.85 * smooth((now - 0.6) / 0.5))
    label(now, 0.6, "CHINA, 1498", "THE FIRST BRISTLE TOOTHBRUSH", x=W * 0.5, y=60, ctx=ctx, size=50)


def bg3(ctx, cam, now):
    bg_newgate(ctx, now)
    rect(ctx, W * 0.5 - 320, 22, 640, 104, "#efe6d4", 0.85 * smooth((now - 0.6) / 0.5))
    label(now, 0.6, "LONDON, 1770", "NEWGATE PRISON", x=W * 0.5, y=60, col="#2a1a14", sub="#1d1410",
          ctx=ctx, size=50)


def bg4(ctx, cam, now):
    bg_workshop(ctx, now)
    rect(ctx, W * 0.5 - 340, 22, 680, 104, "#1d1612", 0.9 * smooth((now - 0.6) / 0.5))
    label(now, 0.6, "WILLIAM ADDIS", "MASS-PRODUCED TOOTHBRUSHES", x=W * 0.5, y=60, ctx=ctx, size=50)


def bg5(ctx, cam, now):
    bg_lab(ctx, now)
    rect(ctx, W * 0.5 - 320, 22, 640, 104, "#1d1612", 0.9 * smooth((now - 0.6) / 0.5))
    label(now, 0.6, "USA, 1938", "DUPONT NYLON BRISTLES", x=W * 0.5, y=60, ctx=ctx, size=50)


def bg6(ctx, cam, now):
    bg_bath(ctx, now)


# ------------------------------------------------------------------ foregrounds


def fg0(ctx, cam, now):
    sink(ctx, 60)


def fg1(ctx, cam, now):
    mud_wall(ctx, 40)


def fg2(ctx, cam, now):
    craft_table(ctx, 40, now, T.get("show", 99))


def fg3(ctx, cam, now):
    cell(ctx, 40, now, T.get("bone", 99), T.get("brush", 99))


def fg4(ctx, cam, now):
    workshop(ctx, -40, now)


def fg5(ctx, cam, now):
    lab_bench(ctx, 0, now, T.get("nylon", 99))


def fg6(ctx, cam, now):
    fg0(ctx, cam, now)


# ------------------------------------------------------------------ cast (dressed by country and era)


def modern(x, face=1):
    return Fig(x=x, face=face, shirt="#3a6a8a", pants="#2a2a3a", name="Today")


def modern2(x, face=1):
    return Fig(x=x, face=face, shirt="#c07a3a", pants="#3a3a4a", hair="bun", name="Friend")


def ancient(x, face=1):
    # simple ancient linen tunic and sash
    return Fig(x=x, face=face, shirt="#e8dcc0", skirt="#e8dcc0", belt="#8a4a2a", name="Villager")


def ancient2(x, face=1):
    return Fig(x=x, face=face, shirt="#c8905a", skirt="#a86a3a", band="#3a5a7a", hair="bun", name="Villager2")


def ming(x, face=1, robe="#3a5a8a"):
    # Ming-era robe (long, belted), hair in a top-knot bun
    return Fig(x=x, face=face, shirt=robe, skirt=robe, belt="#d8b04a", hair="bun", name="Artisan")


def addis(x, face=1, coat=False):
    if coat:  # free and prosperous: coat, waistcoat, wig
        return Fig(x=x, face=face, shirt="#2a4a6a", vest="#e8dcc0", pants="#2a2a2a", hat2="wig",
                   hat2_color="#1d1a21", name="Addis")
    return Fig(x=x, face=face, shirt="#d8d0bc", vest="#6a5a44", pants="#4a4038", name="Addis")


def guard(x, face=1):
    return Fig(x=x, face=face, shirt="#3a3a4a", vest="#6a5a44", pants="#2a2a2a", hat2="tricorn",
               hat2_color="#1d1a21", mustache=True, name="Guard")


def worker(x, face=1):
    return Fig(x=x, face=face, shirt="#e8e0d0", apron="#8a6a44", pants="#3a3a3a", hat2="cap",
               hat2_color="#4a3a2a", name="Worker")


def chemist(x, face=1):
    # 1930s American chemist: white lab coat, tie
    return Fig(x=x, face=face, shirt="#f4f4f0", vest="#3a4a6a", pants="#3a3a44", name="Chemist")


# ------------------------------------------------------------------ scenes


def s0(D):
    T.clear()
    T["shock"] = D * 0.35
    sc, w = make3("bg0", D, 1.3, "fg0", 0.5)
    a = add(sc, modern(-260, 1))
    b = add(sc, modern2(390, -1))
    a.do("stir", 0.3, 1.4)
    b.talk(0.5, 1.2)
    a.feel("surprised", T["shock"], 2.0).do("shock", T["shock"], 1.0)
    w.pop(T["shock"] + 0.1, 2.0, "A JAIL?!", E.sx(-260), 170, 66, -0.05, "#ffe7a0")
    a.do("think", D - 2.6, 2.4)
    w.pop(D - 2.5, 2.3, "WHERE DOES THE TOOTHBRUSH COME FROM?", W / 2, H - 70, 40, -0.02, "#efd9a0")
    return sc


def s1(D):
    T.clear()
    sc, w = make3("bg1", D, 1.3, "fg1", 0.5)
    a = add(sc, ancient(-280, 1))
    b = add(sc, ancient2(330, -1))
    a.do("eat", 0.5, 2.4).feel("happy", 0.8, 2.4)
    w.pop(0.9, D * 0.5 - 0.9, "CHEW STICKS!", W * 0.5, H - 80, 58, -0.03, "#ffe7a0")
    b.do("eat", D * 0.5, 2.0).feel("happy", D * 0.5, 2.4)
    w.pop(D * 0.5, D * 0.5 - 0.5, "TWIGS WITH FRAYED ENDS!", W * 0.5, H - 80, 50, 0.03, "#ffe7a0")
    return sc


def s2(D):
    T.clear()
    T["show"] = D * 0.4
    sc, w = make3("bg2", D, 1.3, "fg2", 0.5)
    a = add(sc, ming(-300, 1))
    b = add(sc, ming(360, -1, robe="#6a4a6a"))
    a.do("stir", 0.4, T["show"] - 0.4).do("offer", T["show"], 1.4)
    w.pop(0.9, T["show"] - 1.0, "HOG BRISTLES!", W * 0.5, H - 80, 58, -0.03, "#ffe7a0")
    b.feel("surprised", T["show"] + 0.2, 1.4).feel("happy", T["show"] + 1.6, 2.4)
    b.do("clap", T["show"] + 1.6, 1.0)
    w.pop(T["show"] + 0.6, D - T["show"] - 1.0, "BONE OR BAMBOO HANDLE!", W * 0.5, H - 80, 50, 0.03, "#ffe7a0")
    return sc


def s3(D):
    T.clear()
    T["bone"] = D * 0.25
    T["brush"] = D * 0.62
    sc, w = make3("bg3", D, 1.3, "fg3", 0.6)
    a = add(sc, addis(-140, 1))
    g = add(sc, guard(380, -1))
    a.do("think", 0.4, 1.6)
    w.pop(0.6, T["bone"] - 0.4, "LEGEND SAYS...", W * 0.5, H - 80, 54, -0.03, "#efd9a0")
    a.do("stir", T["bone"] + 0.2, T["brush"] - T["bone"] - 0.4)
    w.pop(T["bone"] + 0.3, T["brush"] - T["bone"] - 0.6, "A LEFTOVER BONE...", W * 0.5, H - 80, 52, 0.03, "#ffe7a0")
    g.do("offer", T["brush"] - 1.4, 1.2)
    a.feel("happy", T["brush"], 2.6).do("raise", T["brush"] + 0.1, 1.2)
    w.pop(T["brush"] + 0.1, D - T["brush"] - 0.5, "+ BRISTLES = BRUSH!", W * 0.5, H - 80, 56, -0.03, "#ffe7a0")
    return sc


def s4(D):
    T.clear()
    sc, w = make3("bg4", D, 1.3, "fg4", 0.5)
    a = add(sc, addis(-360, 1, coat=True))
    k1 = add(sc, worker(400, -1))
    a.do("point", 0.5, 1.4).feel("happy", 0.5, 2.4)
    k1.do("stir", 0.6, D * 0.5)
    w.pop(0.9, D * 0.5 - 0.9, "MASS-PRODUCED!", W * 0.5, H - 80, 58, -0.03, "#ffe7a0")
    a.do("clap", D * 0.5, 1.0)
    w.pop(D * 0.5, D * 0.5 - 0.5, "STILL MADE TODAY: WISDOM", W * 0.5, H - 80, 48, 0.03, "#ffe7a0")
    return sc


def s5(D):
    T.clear()
    T["nylon"] = D * 0.4
    sc, w = make3("bg5", D, 1.3, "fg5", 0.5)
    c = add(sc, chemist(-330, 1))
    c.do("stir", 0.4, T["nylon"] - 0.4).do("raise", T["nylon"], 1.2)
    c.feel("happy", T["nylon"], 3.0)
    w.pop(T["nylon"] + 0.1, 2.2, "NYLON!", W * 0.5, H - 80, 66, -0.03, "#ffe7a0")
    w.pop(T["nylon"] + 2.4, D - T["nylon"] - 2.8, "THE MODERN TOOTHBRUSH!", W * 0.5, H - 80, 50, 0.03, "#ffe7a0")
    return sc


def s6(D):
    T.clear()
    sc, w = make3("bg6", D, 1.3, "fg6", 0.5)
    a = add(sc, modern(-260, 1))
    b = add(sc, modern2(390, -1))
    a.do("shrug", 0.3, 1.6)
    b.do("point", 0.8, 1.4)
    w.pop(0.3, D - 0.5, "TWIGS, BRISTLES OR NYLON?", W / 2, H - 70, 50, -0.02, "#efd9a0")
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
