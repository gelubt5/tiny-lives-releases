"""ToonEngine episode — Povestea Lucrurilor: "Where do french fries come from?" (silueta style, 16:9).
International topic (potato from South America 1500s -> the Belgian Meuse legend -> potatoes there only ~1735 ->
Paris street sellers by the 1820s -> Pierre Leclercq; Belgium's national dish). English on-screen text.
python3 episode.py [scene ...] -> out/sc_XX.mp4 (the English Short uses shorts/cartofii-prajiti)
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


def potato(ctx, x, y, s=1.0, a=1.0):
    ctx.save()
    ctx.translate(x, y - 10 * s)
    ctx.scale(1.4 * s, 1.0 * s)
    disc(ctx, 0, 0, 10, "#b8905a", a)
    ctx.restore()
    disc(ctx, x - 4 * s, y - 12 * s, 1.5 * s, "#6a4a2a", a)
    disc(ctx, x + 5 * s, y - 8 * s, 1.5 * s, "#6a4a2a", a)


def potato_plant(ctx, x, now, s=1.0):
    for k in range(5):
        ang = -1.2 + k * 0.6 + 0.05 * math.sin(now * 2 + k)
        ctx.save()
        ctx.translate(x, 0)
        ctx.rotate(ang)
        ctx.scale(s, s)
        ctx.move_to(0, 0)
        ctx.curve_to(-10, -30, 10, -50, 0, -70)
        ctx.curve_to(16, -50, 12, -20, 0, 0)
        ctx.set_source_rgb(*rgb("#4a6a3a"))
        ctx.fill()
        ctx.restore()
    disc(ctx, x + 8, -58 * s, 4, "#e8e0f0")


def frying_pan(ctx, x, now, items=0.0, fishy=False):
    fire(ctx, x, now)
    rect(ctx, x - 60, -86, 120, 14, "#2a2a2a")
    rect(ctx, x + 60, -82, 70, 6, "#2a2a2a")
    rect(ctx, x - 50, -92, 100, 6, "#e8c060", 0.7)  # hot fat
    for i in range(int(5 * items)):
        if fishy:
            ctx.save()
            ctx.translate(x - 36 + i * 18, -96)
            ctx.scale(0.35, 0.35)
            ctx.move_to(-30, 0)
            ctx.curve_to(-10, -16, 16, -14, 26, 0)
            ctx.curve_to(16, 14, -10, 16, -30, 0)
            ctx.line_to(40, -12)
            ctx.line_to(40, 12)
            ctx.close_path()
            ctx.set_source_rgb(*rgb("#e0b04a"))
            ctx.fill()
            ctx.restore()
        else:
            rect(ctx, x - 40 + i * 16, -98, 10, 6, "#e0b04a")
    for k in range(4):  # sizzle bubbles
        disc(ctx, x - 30 + k * 20, -94 - 4 * abs(math.sin(now * 9 + k)), 2.5, "#fff1cf", 0.7)


def fry_stall(ctx, x, now, sign="FRITES", awning="#c0302a", modern=True):
    rect(ctx, x - 150, -130, 300, 130, "#e8e0d0" if modern else "#6a4a32")
    rect(ctx, x - 150, -130, 300, 10, "#8a8a8a" if modern else "#4a3326")
    rect(ctx, x - 140, -280, 10, 150, "#4a4a4a" if modern else "#4a3326")
    rect(ctx, x + 130, -280, 10, 150, "#4a4a4a" if modern else "#4a3326")
    for k in range(6):  # striped awning
        ctx.move_to(x - 160 + k * 53.3, -300)
        ctx.line_to(x - 160 + (k + 1) * 53.3, -300)
        ctx.line_to(x - 160 + (k + 1) * 53.3 + 6, -262)
        ctx.line_to(x - 160 + k * 53.3 + 6, -262)
        ctx.close_path()
        ctx.set_source_rgb(*rgb(awning if k % 2 else "#e8e4dc"))
        ctx.fill()
    rect(ctx, x - 110, -340, 220, 40, "#2a2220")
    text(ctx, sign, x, -320, 26, "#ffd86a", outline=None, font=SERIF, shadow=False)
    for i in range(4):
        fries_cone(ctx, x - 90 + i * 60, -132, 0.7)


# ------------------------------------------------------------------ backgrounds (screen space)


def bg_street_today(ctx, now):
    """A European square today: tall gabled houses, a cloudy bright sky."""
    grad(ctx, [(0, "#8aa4bc"), (0.7, "#e4dccc"), (1, "#e4dccc")])
    glow(ctx, W * 0.75, 110, 200, "#fff1cf", 0.45)
    dutch_houses(ctx, GY - 50, 11)
    haze(ctx, GY - 200, 90, "#e8e4dc", 0.3)
    rect(ctx, 0, GY - 50, W, 50, "#9a9088")
    for i in range(0, W, 30):
        rect(ctx, i, GY - 50, 2, 50, "#000000", 0.12)
    rect(ctx, 0, GY - 4, W, H - GY + 4, "#6a625a")


def bg_andes(ctx, now):
    grad(ctx, [(0, "#7a9ab8"), (0.6, "#e0d4b8"), (1, "#d8c8a0")])
    glow(ctx, W * 0.2, 120, 200, "#fff1cf", 0.5)
    peaks(ctx, GY - 120, "#8a9aa8", 4, 0.8, 260, 400)
    for x in (300, 700, 1050):  # snowy caps
        pass
    haze(ctx, GY - 200, 100, "#e8e0cc", 0.5)
    for k in range(4):  # terraces
        rect(ctx, 0, GY - 120 + k * 22, W, 22, "#8a9a5a" if k % 2 else "#7a8a4a")
        rect(ctx, 0, GY - 120 + k * 22, W, 3, "#5a5a3a", 0.5)
    rect(ctx, 0, GY - 34, W, 34, "#8a7a52")
    rect(ctx, 0, GY - 4, W, H - GY + 4, "#6a5a3a")


def bg_meuse(ctx, now):
    """The Meuse valley in winter: steep wooded cliffs, a frozen river, stone houses."""
    grad(ctx, [(0, "#8a9aae"), (0.7, "#dcdcd8"), (1, "#dcdcd8")])
    ridge(ctx, GY - 200, 90, "#7a8490", 6)
    trees(ctx, GY - 200, "#5a6470", 8, 70, 18, 40)
    haze(ctx, GY - 230, 80, "#e4e6e8", 0.5)
    roofs(ctx, GY - 150, "#6a6058", 14, 0.85)
    for k in range(3):  # frozen river
        rect(ctx, 0, GY - 120 + k * 22, W, 22, "#c8d8e0" if k % 2 else "#d8e4ea")
    for i in range(8):
        rect(ctx, 60 + i * 160, GY - 110 + (i % 3) * 18, 90, 2, "#ffffff", 0.7)
    rect(ctx, 0, GY - 54, W, 54, "#e8ecef")
    rect(ctx, 0, GY - 4, W, H - GY + 4, "#b8c0c8")
    r = random.Random(1)
    for k in range(40):  # falling snow
        x = (r.uniform(0, W) + 20 * math.sin(now + k)) % W
        y = (r.uniform(0, H) + now * r.uniform(20, 50)) % GY
        disc(ctx, x, y, r.uniform(1.5, 3), "#ffffff", 0.7)


def bg_archive(ctx, now):
    """A historian's archive: bookshelves, a lamp, old maps."""
    grad(ctx, [(0, "#3a302a"), (1, "#4e3e30")], 0, GY)
    for k in range(3):
        y = 70 + k * 120
        rect(ctx, 40, y + 90, W - 80, 10, "#2a1e16")
        r = random.Random(k)
        x = 50
        while x < W - 60:
            w_ = r.uniform(14, 26)
            h_ = r.uniform(60, 88)
            rect(ctx, x, y + 90 - h_, w_, h_, r.choice(("#7a3a2a", "#3a4a5a", "#5a5a3a", "#8a6a3a", "#4a2a2a")), 0.9)
            x += w_ + 2
    glow(ctx, W * 0.5, 200, 420, "#ffcf8a", 0.18)
    rect(ctx, 0, GY - 4, W, H - GY + 4, "#2e241e")


def bg_paris1820(ctx, now):
    """Paris, 1820s: the Pont Neuf's stone arches over the Seine, stone houses behind."""
    grad(ctx, [(0, "#9aaab8"), (0.7, "#e0d4bc"), (1, "#e0d4bc")])
    paris_row(ctx, GY - 170, "#d0c4aa", 4, a=0.5)
    haze(ctx, GY - 300, 120, "#e4dccc", 0.35)
    for k in range(3):  # the Seine
        rect(ctx, 0, GY - 170 + k * 20, W, 20, "#6a8a9a" if k % 2 else "#7a96a4")
    rect(ctx, 0, GY - 200, W, 34, "#b8ab94")  # bridge deck
    for k in range(6):  # arches
        cx = 60 + k * 240
        ctx.move_to(cx - 100, GY - 110)
        ctx.line_to(cx - 100, GY - 150)
        ctx.curve_to(cx - 100, GY - 175, cx + 100, GY - 175, cx + 100, GY - 150)
        ctx.line_to(cx + 100, GY - 110)
        ctx.close_path()
        ctx.set_source_rgba(*rgb("#4a5a66"), 0.7)
        ctx.fill()
    rect(ctx, 0, GY - 208, W, 10, "#9a8e78")
    text(ctx, "PONT NEUF", W * 0.82, GY - 230, 20, "#2a1a14", outline=None, font=SERIF, shadow=False, a=0.8)
    rect(ctx, 0, GY - 110, W, 110, "#a49a8e")
    for i in range(0, W, 40):
        rect(ctx, i, GY - 110, 2, 110, "#000000", 0.12)
    rect(ctx, 0, GY - 4, W, H - GY + 4, "#7a7066")


# ------------------------------------------------------------------ scene backgrounds


def bg0(ctx, cam, now):
    bg_street_today(ctx, now)


def bg1(ctx, cam, now):
    bg_andes(ctx, now)
    label(now, 0.6, "1500s", "FROM SOUTH AMERICA TO EUROPE", x=W * 0.5, y=60, col="#2a1a14", sub="#1d1410", ctx=ctx)


def bg2(ctx, cam, now):
    bg_meuse(ctx, now)
    label(now, 0.6, "THE MEUSE VALLEY, 1600s", "A BELGIAN LEGEND", x=W * 0.5, y=60, col="#2a1a14", sub="#1d1410",
          ctx=ctx, size=46)


def bg3(ctx, cam, now):
    bg_archive(ctx, now)
    rect(ctx, W * 0.5 - 260, 22, 520, 104, "#1d1612", 0.9 * smooth((now - 0.6) / 0.5))
    label(now, 0.6, "AROUND 1735", "POTATOES REACH THE REGION", x=W * 0.5, y=60, ctx=ctx)


def bg4(ctx, cam, now):
    bg_paris1820(ctx, now)
    rect(ctx, W * 0.5 - 270, 22, 540, 104, "#efe6d4", 0.85 * smooth((now - 0.6) / 0.5))
    label(now, 0.6, "PARIS, 1820s", "FRIED POTATOES IN PAPER CONES", x=W * 0.5, y=60, col="#2a1a14", sub="#1d1410",
          ctx=ctx)


def bg5(ctx, cam, now):
    bg_archive(ctx, now)
    rect(ctx, W * 0.5 - 260, 22, 520, 104, "#1d1612", 0.9 * smooth((now - 0.6) / 0.5))
    label(now, 0.6, "PIERRE LECLERCQ", "BELGIAN HISTORIAN", x=W * 0.5, y=60, ctx=ctx, size=48)


def bg6(ctx, cam, now):
    bg_street_today(ctx, now)


# ------------------------------------------------------------------ foregrounds


def fg0(ctx, cam, now):
    fry_stall(ctx, 150, now)


def fg1(ctx, cam, now):
    for i in range(4):
        potato_plant(ctx, -60 + i * 110, now, 0.9)
    t = T.get("dig", 99)
    for i in range(5):
        potato(ctx, -40 + i * 40, 0, 1.3, smooth((now - t - i * 0.2) / 0.3))


def fg2(ctx, cam, now):
    frying_pan(ctx, 120, now, smooth((now - T.get("fry", 99)) / 1.2), fishy=True)


def fg3(ctx, cam, now):
    work_table(ctx, 60, 300)
    rect(ctx, -60, -110, 120, 14, "#e8dcc0")  # an old manuscript
    for k in range(4):
        rect(ctx, -50, -106 + k * 3, 100, 1, "#5a4a3a", 0.6)
    t = T.get("stamp", 99)
    stamp(ctx, now, t, "TOO EARLY!", 170, -260)


def fg4(ctx, cam, now):
    rect(ctx, 0, -110, 260, 110, "#6a4a32")  # a street seller's cart
    disc(ctx, 30, -10, 30, "#3a2a22")
    disc(ctx, 230, -10, 30, "#3a2a22")
    frying_pan(ctx, 130, now, 1.0)
    t = T.get("cones", 99)
    for i in range(3):
        fries_cone(ctx, 30 + i * 30, -112, 0.55, smooth((now - t - i * 0.3) / 0.3), "#d8ccb0")


def fg5(ctx, cam, now):
    work_table(ctx, 120, 300)
    for i in range(3):
        fries_cone(ctx, 60 + i * 50, -98, 0.6)
    t = T.get("flag", 99)
    k = smooth((now - t) / 0.5)
    if k:  # Belgium's colours: black, yellow, red
        for j, c in enumerate(("#1d1a21", "#f0c81a", "#c8202a")):
            rect(ctx, 230 + j * 22, -230, 22, 64, c, k)
        rect(ctx, 226, -230, 4, 134, "#4a3326", k)


def fg6(ctx, cam, now):
    fry_stall(ctx, 150, now)


# ------------------------------------------------------------------ cast (dressed by country and era)


def tourist(x, face=1):
    return Fig(x=x, face=face, shirt="#4a7a6a", pants="#2a3a4a", hat2="cap", hat2_color="#3a5a8a", name="Tourist")


def fry_seller(x, face=1):
    return Fig(x=x, face=face, shirt="#e8e4dc", apron="#c0302a", pants="#2a2a3a", hat2="paper",
               hat2_color="#f4f0e8", name="Seller")


def andean(x, face=1):
    # Andean farmer: red-striped poncho-coloured shirt, knitted cap
    return Fig(x=x, face=face, shirt="#a8342a", band="#e8c84a", belt="#3a6a8a", pants="#4a3a2a", hat2="cap",
               hat2_color="#d8a83a", name="Andean")


def spaniard(x, face=1):
    # 1500s Spanish explorer: dark doublet with a white collar, tall hat
    return Fig(x=x, face=face, shirt="#e8e4dc", band="#e8e4dc", vest="#5a2a2a", pants="#3a2a2a", hat="tophat",
               hat_color="#3a2a22", beard=True, name="Spaniard")


def villager(x, face=1):
    # 1600s villager of the Low Countries: woollen coat, flat cap, apron
    return Fig(x=x, face=face, shirt="#8a7a5a", vest="#5a4a3a", apron="#d8ccb0", pants="#4a3a2a", hat2="cap",
               hat2_color="#5a4a3a", name="Villager")


def historian(x, face=1):
    return Fig(x=x, face=face, shirt="#a8a090", vest="#5a4a3a", pants="#3a3a3a", hair="tuft", beard=True,
               name="Historian")


def paris_seller(x, face=1):
    # Paris street seller, 1820s: dress, shawl colour, white cap
    return Fig(x=x, face=face, shirt="#7a5a4a", skirt="#4a5a6a", apron="#e8e4dc", hair="bun", hat2="bonnet",
               hat2_color="#f0ece0", scale=0.95, name="ParisSeller")


def paris_man(x, face=1):
    return Fig(x=x, face=face, shirt="#e8e4dc", vest="#3a4a5a", pants="#3a3a3a", hat="tophat", hat_color="#2a2228",
               name="Gentleman")


# ------------------------------------------------------------------ scenes


def s0(D):
    T.clear()
    T["shock"] = D * 0.28
    sc, w = make3("bg0", D, 1.3, "fg0", 0.55)
    a = add(sc, tourist(-260, 1))
    b = add(sc, fry_seller(380, -1))
    a.do("eat", 0.3, 1.2)
    b.talk(0.6, 1.2).do("shrug", 0.6, 1.2)
    a.feel("surprised", T["shock"], 2.2).do("shock", T["shock"], 1.2)
    w.pop(T["shock"] + 0.1, 2.4, "NOT FRENCH?!", E.sx(-260), 170, 62, -0.05, "#ffe7a0")
    a.do("think", D - 2.9, 2.7)
    w.pop(D - 2.6, 2.5, "WHERE DO FRIES COME FROM?", W / 2, H - 70, 48, -0.02, "#efd9a0")
    return sc


def s1(D):
    T.clear()
    T["dig"] = 1.0
    sc, w = make3("bg1", D, 1.3, "fg1", 0.55)
    f = add(sc, andean(-120, 1))
    s = add(sc, spaniard(-900, 1))
    f.do("stir", 0.6, 1.6).do("offer", 2.4, 1.6)
    w.pop(1.6, 2.0, "POTATOES!", W * 0.5, H - 80, 58, -0.03, "#ffe7a0")
    s.walk(D * 0.45, 1.4, -360)
    s.feel("surprised", D * 0.45 + 1.4, 1.6).do("point", D * 0.45 + 1.5, 1.4)
    w.pop(D * 0.45 + 1.6, 2.2, "TO EUROPE!", W * 0.5, 210, 52, 0.05)
    return sc


def s2(D):
    T.clear()
    T["fry"] = D * 0.4
    sc, w = make3("bg2", D, 1.3, "fg2", 0.55)
    v = add(sc, villager(-300, 1))
    w.pop(0.8, 2.6, "LEGEND SAYS...", W * 0.5, H - 80, 54, -0.03, "#efd9a0")
    v.do("shrug", 0.8, 1.6).feel("sad", 0.8, 1.8)
    w.pop(1.2, 2.2, "NO FISH TODAY!", E.sx(-300), 200, 44, -0.05)
    v.do("stir", T["fry"], 2.4).feel("happy", T["fry"] + 1.6, 2.6)
    w.pop(T["fry"] + 1.4, 2.6, "POTATO FISH!", W * 0.5, H - 80, 56, 0.03, "#ffe7a0")
    return sc


def s3(D):
    T.clear()
    T["stamp"] = D * 0.5
    sc, w = make3("bg3", D, 1.3, "fg3", 0.55)
    h = add(sc, historian(-330, 1))
    h.do("think", 0.4, 1.8)
    h.do("shake", T["stamp"] + 0.1, 1.4).do("shrug", T["stamp"] + 1.4, 1.4)
    return sc


def s4(D):
    T.clear()
    T["cones"] = D * 0.35
    sc, w = make3("bg4", D, 1.3, "fg4", 0.55)
    s = add(sc, paris_seller(-80, 1))
    m = add(sc, paris_man(-900, 1))
    s.do("stir", 0.4, 2.0).do("offer", T["cones"] + 0.6, 1.8)
    w.pop(1.2, 2.2, "HOT FRIES!", E.sx(-80), 190, 50, -0.05, "#ffe7a0")
    m.walk(0.8, 1.8, -380)
    m.do("eat", T["cones"] + 1.6, 1.4).feel("happy", T["cones"] + 1.6, 2.4)
    w.pop(T["cones"] + 1.8, 2.4, "DELICIOUS!", W * 0.5, H - 80, 56, 0.03, "#ffe7a0")
    return sc


def s5(D):
    T.clear()
    T["flag"] = D * 0.55
    sc, w = make3("bg5", D, 1.3, "fg5", 0.55)
    h = add(sc, historian(-330, 1))
    h.do("point", 0.6, 1.6).talk(0.6, 1.8)
    w.pop(0.9, T["flag"] - 1.0, "BORN IN PARIS!", W * 0.5, H - 80, 56, -0.03, "#ffe7a0")
    h.feel("happy", T["flag"], 2.4).do("raise", T["flag"] + 0.2, 1.4)
    w.pop(T["flag"] + 0.3, D - T["flag"] - 0.4, "BELGIUM'S NATIONAL DISH!", W * 0.5, H - 80, 50, 0.02, "#ffe7a0")
    return sc


def s6(D):
    T.clear()
    sc, w = make3("bg6", D, 1.3, "fg6", 0.55)
    a = add(sc, tourist(-260, 1))
    b = add(sc, fry_seller(380, -1))
    a.do("shrug", 0.3, 1.6)
    b.do("point", 0.8, 1.4)
    w.pop(0.3, D - 0.5, "FRENCH OR BELGIAN?", W / 2, H - 70, 54, -0.02, "#efd9a0")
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
