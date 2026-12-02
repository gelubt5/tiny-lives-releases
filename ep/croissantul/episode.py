"""ToonEngine episode — Povestea Lucrurilor: "Where does the croissant come from?" (silueta style, 16:9).
International topic (Austria: the kipferl -> Paris 1838, August Zang -> the 1683 legend -> the 1905 recipe). English on-screen text.
python3 episode.py [scene ...]  -> out/sc_XX.mp4   (the English Short uses shorts/croissantul)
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


def croissant(ctx, x, y, s=1.0, a=1.0, col="#c98a3a", dark="#8a5622", rot=0.0, layers=True):
    """A crescent pastry lying on its side; layers=False draws the plainer, paler kipferl."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(s, s)
    ctx.move_to(-44, -4)
    ctx.curve_to(-30, -40, 30, -40, 44, -4)
    ctx.curve_to(30, -18, -30, -18, -44, -4)
    ctx.close_path()
    ctx.set_source_rgba(*rgb(col), a)
    ctx.fill()
    if layers:
        ctx.set_line_width(2.5)
        ctx.set_source_rgba(*rgb(dark), a)
        for k in (-22, -8, 8, 22):
            ctx.move_to(k * 1.1, -30 + abs(k) * 0.4)
            ctx.curve_to(k * 1.0 - 3, -24, k * 1.0 + 3, -20, k * 0.9, -14 + abs(k) * 0.1)
            ctx.stroke()
    ctx.restore()


def choco(ctx, x, y, s=1.0, a=1.0):
    rect(ctx, x - 34 * s, y - 22 * s, 68 * s, 22 * s, "#c98a3a", a)
    rect(ctx, x - 34 * s, y - 14 * s, 68 * s, 5 * s, "#4a2a1a", a)
    rect(ctx, x - 30 * s, y - 22 * s, 60 * s, 3 * s, "#e0a850", a)


def plate(ctx, x, y, a=1.0, w=90):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(1, 0.25)
    disc(ctx, 0, 0, w / 2, "#e8e4dc", a)
    ctx.restore()


def cup(ctx, x, y, now, a=1.0):
    rect(ctx, x - 14, y - 24, 28, 24, "#e8e4dc", a)
    ctx.set_line_width(4)
    ctx.set_source_rgba(*rgb("#e8e4dc"), a)
    ctx.arc(x + 16, y - 12, 7, -math.pi / 2, math.pi / 2)
    ctx.stroke()
    rect(ctx, x - 12, y - 24, 24, 4, "#4a2a1a", a)


def bistro_table(ctx, x, top=-110):
    ctx.save()
    ctx.translate(x, 0)
    ctx.scale(1, 0.22)
    disc(ctx, 0, top / 0.22, 70, "#8a8a8a")
    ctx.restore()
    rect(ctx, x - 5, top, 10, -top, "#2a2a2a")
    rect(ctx, x - 36, -6, 72, 6, "#2a2a2a")


def oven(ctx, x, now):
    ctx.move_to(x - 150, 0)
    ctx.line_to(x - 150, -150)
    ctx.curve_to(x - 150, -260, x + 150, -260, x + 150, -150)
    ctx.line_to(x + 150, 0)
    ctx.close_path()
    ctx.set_source_rgb(*rgb("#b39c78"))
    ctx.fill()
    ctx.move_to(x - 60, -40)
    ctx.line_to(x - 60, -110)
    ctx.arc(x, -110, 60, math.pi, 2 * math.pi)
    ctx.line_to(x + 60, -40)
    ctx.close_path()
    ctx.set_source_rgb(*rgb("#24120e"))
    ctx.fill()
    glow(ctx, x, -80, 130, "#ff8a2b", 0.5 + 0.1 * math.sin(now * 8))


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


# ------------------------------------------------------------------ backgrounds (screen space)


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


def eiffel(ctx, x, base, h, col, a=1.0):
    ctx.move_to(x - h * 0.22, base)
    ctx.curve_to(x - h * 0.08, base - h * 0.4, x - h * 0.03, base - h * 0.8, x, base - h)
    ctx.curve_to(x + h * 0.03, base - h * 0.8, x + h * 0.08, base - h * 0.4, x + h * 0.22, base)
    ctx.line_to(x + h * 0.12, base)
    ctx.curve_to(x + h * 0.05, base - h * 0.18, x - h * 0.05, base - h * 0.18, x - h * 0.12, base)
    ctx.close_path()
    ctx.set_source_rgba(*rgb(col), a)
    ctx.fill()


def bg_paris_cafe(ctx, now):
    """Paris today: a cafe terrace, the Eiffel Tower far away in the morning haze."""
    grad(ctx, [(0, "#8aa0b8"), (0.7, "#e8d8c0"), (1, "#e8d8c0")])
    glow(ctx, W * 0.8, 120, 220, "#fff1cf", 0.5)
    eiffel(ctx, W * 0.5, GY - 200, 240, "#5a5a6a", 0.85)
    rect(ctx, W * 0.5 - 30, GY - 200 - 240 * 0.33, 60, 5, "#5a5a6a", 0.85)
    haze(ctx, GY - 260, 100, "#e8e0d0", 0.4)
    for side in (0, 1):  # cafe facades left and right
        x0 = 0 if side == 0 else W - 380
        rect(ctx, x0, 40, 380, GY - 40, "#d8ccb4")
        for j in range(2):
            for k in range(3):
                rect(ctx, x0 + 40 + k * 110, 70 + j * 110, 50, 74, "#5a6a7a", 0.8)
                rect(ctx, x0 + 34 + k * 110, 140 + j * 110, 62, 4, "#2a2a2a")
        rect(ctx, x0, GY - 200, 380, 200, "#3a4a3a")
        rect(ctx, x0 + 20, GY - 180, 340, 120, "#e8c88a", 0.45)
        for k in range(8):  # striped awning
            ctx.move_to(x0 + k * 47.5, GY - 230)
            ctx.line_to(x0 + (k + 1) * 47.5, GY - 230)
            ctx.line_to(x0 + (k + 1) * 47.5 + 10, GY - 190)
            ctx.line_to(x0 + k * 47.5 + 10, GY - 190)
            ctx.close_path()
            ctx.set_source_rgb(*rgb("#8e2a22" if k % 2 else "#e8e4dc"))
            ctx.fill()
    text(ctx, "CAFÉ", 190, GY - 210, 22, "#2a2220", outline=None, font=SERIF, shadow=False)
    rect(ctx, 0, GY - 40, W, 40, "#9a9088")
    for i in range(0, W, 44):
        rect(ctx, i, GY - 40, 2, 40, "#000000", 0.12)
    rect(ctx, 0, GY - 4, W, H - GY + 4, "#6a625a")


def bg_bakery(ctx, now, sepia=False):
    """An old bakery: plaster, wooden beams, shelves of bread."""
    plaster(ctx, 0, 0, W, GY, "#cbb894", 5, 0.08)
    for x in (0, 420, 840, 1240):
        rect(ctx, x, 0, 40, GY, "#4a3326")
    rect(ctx, 0, 40, W, 26, "#4a3326")
    for k in range(2):  # bread shelves
        rect(ctx, 60, 140 + k * 90, 320, 10, "#5a4030")
        for i in range(6):
            ctx.save()
            ctx.translate(90 + i * 52, 140 + k * 90)
            ctx.scale(1, 0.6)
            disc(ctx, 0, -18, 22, "#b8823e")
            ctx.restore()
    window(ctx, 520, 110, 200, 160, "#a8c0c8", "#e8d8b0", moon=False)
    rect(ctx, 0, GY - 4, W, H - GY + 4, "#4a362a")
    glow(ctx, W * 0.75, GY - 120, 380, "#ff9a4a", 0.18)


def bg_paris1838(ctx, now, moon=0.0):
    grad(ctx, [(0, "#9aaab8"), (0.7, "#e0d4bc"), (1, "#e0d4bc")])
    if moon:
        ctx.save()
        ctx.translate(W * 0.5, 120)
        disc(ctx, 0, 0, 44, "#f6ecc8", moon)
        disc(ctx, 18, -10, 40, "#9aaab8", moon)
        glow(ctx, 0, 0, 90, "#fff1cf", 0.3 * moon)
        ctx.restore()
    paris_row(ctx, GY - 60, "#d0c4aa", 7, a=0.55)
    haze(ctx, GY - 300, 120, "#e4dccc", 0.35)
    rect(ctx, 0, GY - 60, W, 60, "#a49a8e")
    for i in range(0, W, 40):
        rect(ctx, i, GY - 60, 2, 60, "#000000", 0.12)
    rect(ctx, 0, GY - 4, W, H - GY + 4, "#7a7066")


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


def bg_vienna(ctx, now):
    """Old Vienna at dusk: St. Stephen's tall spire over the roofs."""
    grad(ctx, [(0, "#4a4a6a"), (0.6, "#c8a088"), (1, "#c8a088")])
    glow(ctx, W * 0.3, GY - 200, 240, "#ffd9a0", 0.5)
    x = W * 0.66
    ctx.move_to(x - 40, GY - 160)
    ctx.line_to(x - 22, GY - 470)
    ctx.line_to(x, GY - 560)
    ctx.line_to(x + 22, GY - 470)
    ctx.line_to(x + 40, GY - 160)
    ctx.close_path()
    ctx.set_source_rgb(*rgb("#5a4a52"))
    ctx.fill()
    rect(ctx, x - 160, GY - 260, 320, 120, "#5a4a52")
    ctx.move_to(x - 170, GY - 260)
    ctx.line_to(x, GY - 340)
    ctx.line_to(x + 170, GY - 260)
    ctx.close_path()
    ctx.set_source_rgb(*rgb("#4a3e46"))
    ctx.fill()
    roofs(ctx, GY - 100, "#6a5058", 12, 0.85)
    haze(ctx, GY - 140, 80, "#c8a088", 0.4)
    roofs(ctx, GY - 30, "#3f2c38", 4)
    rect(ctx, 0, GY - 4, W, H - GY + 4, "#3f2e2c")


# ------------------------------------------------------------------ scene backgrounds


def bg0(ctx, cam, now):
    bg_paris_cafe(ctx, now)


def bg1(ctx, cam, now):
    bg_bakery(ctx, now)
    label(now, 0.6, "AUSTRIA, 1200s", "THE KIPFERL", x=W * 0.5, y=330, col="#2a1a14", sub="#1d1410", ctx=ctx,
          size=46)


def bg2(ctx, cam, now):
    bg_paris1838(ctx, now)
    label(now, 0.6, "PARIS, 1838", "AUGUST ZANG", x=W * 0.5, y=60, col="#2a1a14", sub="#1d1410", ctx=ctx)


def bg3(ctx, cam, now):
    t = T.get("moon", 99)
    bg_paris1838(ctx, now, smooth((now - t) / 0.8))
    if now > t:
        text(ctx, "CROISSANT = CRESCENT", W * 0.5, 210, 40, "#2a1a14", outline=None, font=SERIF,
             a=smooth((now - t - 0.4) / 0.5))


def bg4(ctx, cam, now):
    bg_vienna(ctx, now)
    label(now, 0.6, "VIENNA, 1683", "A FAMOUS LEGEND", x=W * 0.28, y=60, ctx=ctx)


def bg5(ctx, cam, now):
    bg_bakery(ctx, now)
    label(now, 0.6, "1905", "THE EARLIEST KNOWN RECIPE", x=W * 0.5, y=305, col="#2a1a14", sub="#1d1410", ctx=ctx,
          size=50)


def bg6(ctx, cam, now):
    bg_paris_cafe(ctx, now)


# ------------------------------------------------------------------ foregrounds


def fg0(ctx, cam, now):
    bistro_table(ctx, 30)
    plate(ctx, 10, -112)
    t = T.get("bite", 99)
    if now < t:
        croissant(ctx, 10, -112, 0.9)
    cup(ctx, 70, -112, now)


def fg1(ctx, cam, now):
    oven(ctx, 300, now)
    work_table(ctx, -60, 320)
    for i in range(5):
        croissant(ctx, -170 + i * 52, -96, 0.7, col="#c8984a", layers=False,
                  a=smooth((now - 1.0 - i * 0.25) / 0.4))


def fg2(ctx, cam, now):
    # Zang's shop front
    rect(ctx, -60, -330, 420, 330, "#5a2a2a")
    rect(ctx, -40, -280, 190, 150, "#e8c88a", 0.6)
    for i in range(4):
        croissant(ctx, -10 + i * 42, -140, 0.45, col="#d8b070", layers=False)
    rect(ctx, 210, -220, 110, 220, "#2a1a18")
    rect(ctx, -70, -350, 440, 40, "#2a2228")
    text(ctx, "BOULANGERIE VIENNOISE", 150, -330, 20, "#efd9a0", outline=None, font=SERIF, shadow=False)
    text(ctx, "92 RUE DE RICHELIEU", 150, -300, 12, "#efd9a0", outline=None, font=SERIF, shadow=False, a=0.8)


def fg3(ctx, cam, now):
    work_table(ctx, 0, 300)
    t = T.get("copy", 99)
    for i in range(5):
        croissant(ctx, -110 + i * 55, -96, 0.6, a=smooth((now - t - i * 0.25) / 0.4))


def fg4(ctx, cam, now):
    t = T.get("stamp", 99)
    stamp(ctx, now, t, "NO PROOF!", 170, -240)


def fg5(ctx, cam, now):
    oven(ctx, 330, now)
    work_table(ctx, -20, 340)
    t = T.get("layers", 99)
    k = smooth((now - t) / 0.6)
    rect(ctx, -150, -110, 120, 14, "#e8d8a8")  # dough sheet
    if k:  # layer diagram: dough and butter, folded again and again
        for j in range(int(2 + 8 * k)):
            rect(ctx, 20, -110 - j * 6, 140, 5, "#e8d8a8" if j % 2 == 0 else "#f0d050")
    t2 = T.get("bake", 99)
    for i in range(3):
        croissant(ctx, 40 + i * 50, -96, 0.55, a=smooth((now - t2 - i * 0.25) / 0.4))


def fg6(ctx, cam, now):
    bistro_table(ctx, 30)
    plate(ctx, -10, -112)
    croissant(ctx, -10, -112, 0.8)
    plate(ctx, 80, -112, w=80)
    choco(ctx, 80, -112, 0.8)


# ------------------------------------------------------------------ cast (dress by country and era)


def parisienne(x, face=1):
    return Figure(x=x, face=face, shirt="#e8e4dc", vest="#2a3a5a", pants="#2a2a3a", hair="bun", hat="beret",
                  hat_color="#8e2a22", name="Parisienne")


def waiter(x, face=1):
    return Figure(x=x, face=face, shirt="#e8e4dc", vest="#1d1a21", apron="#e8e4dc", pants="#1d1a21", mustache=True,
                  name="Waiter")


def baker(x, face=1, apron="#e8e4dc", shirt="#c8b89a"):
    return Figure(x=x, face=face, shirt=shirt, apron=apron, pants="#4a3a2a", hat="chef", hat_color="#e8e4dc",
                  mustache=True, name="Baker")


def zang(x, face=1):
    # Austrian officer turned baker: dark blue coat with a gold band, top hat
    return Figure(x=x, face=face, shirt="#e8e4dc", vest="#2f3f66", band="#c9a24a", belt="#c9a24a",
                  pants="#2a2a3a", hat="tophat", hat_color="#1d1a21", mustache=True, name="Zang")


def paris1838(x, face=1, coat="#5a3a3a", lady=False):
    if lady:
        return Figure(x=x, face=face, shirt="#d8c8b0", skirt="#6a7a5a", vest="#6a7a5a", hair="bun", scale=0.95,
                      name="Lady")
    return Figure(x=x, face=face, shirt="#e8e4dc", vest=coat, pants="#3a3a3a", hat="tophat", hat_color="#2a2228",
                  name="Gentleman")


def historian(x, face=1):
    return Figure(x=x, face=face, shirt="#a8a090", vest="#5a4a3a", pants="#3a3a3a", hair="tuft", beard=True,
                  name="Historian")


# ------------------------------------------------------------------ scenes


def s0(D):
    T.clear()
    T["bite"] = 1.6
    T["shock"] = D * 0.32
    sc, w = make3("bg0", D, 1.3, "fg0", 0.55)
    a = add(sc, parisienne(-200, 1))
    b = add(sc, waiter(300, -1))
    a.do("eat", 0.8, 1.2).feel("happy", 1.2, 1.4)
    b.do("shrug", T["shock"] - 0.4, 1.4).talk(T["shock"] - 0.4, 1.2)
    a.feel("surprised", T["shock"], 2.4).do("shock", T["shock"], 1.2)
    w.pop(T["shock"] + 0.2, 2.6, "NOT FRENCH?!", E.sx(-200), 170, 60, -0.05, "#ffe7a0")
    a.do("think", D - 3.2, 3.0)
    w.pop(D - 2.6, 2.5, "WHERE DOES IT COME FROM?", W / 2, H - 70, 50, -0.02, "#efd9a0")
    return sc


def s1(D):
    T.clear()
    sc, w = make3("bg1", D, 1.3, "fg1", 0.55)
    b = add(sc, baker(-380, 1, "#e8e4dc", "#8a6a4a"))
    b.do("stir", 0.6, 2.4).feel("happy", 3.0, 2.4)
    w.pop(D * 0.5, 2.6, "KIPFERL!", W * 0.5, H - 80, 58, -0.03, "#ffe7a0")
    return sc


def s2(D):
    T.clear()
    sc, w = make3("bg2", D, 1.3, "fg2", 0.55)
    z = add(sc, zang(-420, 1))
    z.walk(0.6, 1.8, -160).do("wave", 2.6, 1.6).talk(2.6, 1.6)
    w.pop(3.2, 2.6, "FRESH FROM VIENNA!", W * 0.5, H - 80, 52, -0.03, "#ffe7a0")
    a = add(sc, paris1838(-900, 1))
    a.walk(D * 0.62, 1.8, -360)
    a.feel("happy", D * 0.62 + 2.0, 2.0)
    return sc


def s3(D):
    T.clear()
    T["copy"] = D * 0.3
    T["moon"] = D * 0.55
    sc, w = make3("bg3", D, 1.3, "fg3", 0.55)
    a = add(sc, paris1838(-400, 1, lady=True))
    b1 = add(sc, baker(330, -1))
    a.do("eat", 0.4, 1.4).feel("happy", 1.2, 2.0)
    w.pop(0.8, 2.0, "DELICIOUS!", E.sx(-400), 180, 48, -0.05, "#ffe7a0")
    b1.do("point", T["copy"], 1.4).talk(T["copy"], 1.4)
    w.pop(T["copy"] + 0.4, 2.0, "LET'S COPY IT!", E.sx(120), 230, 44, 0.05)
    b1.feel("happy", T["moon"] + 0.6, 2.4).do("raise", T["moon"] + 0.6, 1.6)
    w.pop(T["moon"] + 1.2, 2.6, "CROISSANT!", W * 0.5, H - 80, 60, -0.03, "#ffe7a0")
    return sc


def s4(D):
    T.clear()
    T["stamp"] = D * 0.58
    sc, w = make3("bg4", D, 1.3, "fg4", 0.55)
    w.pop(0.8, T["stamp"] - 0.9, "LEGEND SAYS...", W * 0.5, H - 80, 54, -0.03, "#efd9a0")
    h = add(sc, historian(-900, 1))
    h.walk(T["stamp"] - 1.6, 1.4, -300)
    h.do("shake", T["stamp"] + 0.1, 1.4).do("shrug", T["stamp"] + 1.4, 1.6)
    return sc


def s5(D):
    T.clear()
    T["layers"] = D * 0.25
    T["bake"] = D * 0.62
    sc, w = make3("bg5", D, 1.3, "fg5", 0.55)
    b = add(sc, baker(-330, 1))
    b.do("stir", 0.4, 2.4)
    w.pop(T["layers"] + 0.4, 2.4, "BUTTER + DOUGH!", E.sx(-330), 210, 44, -0.05)
    b.feel("happy", T["bake"], 2.4).do("raise", T["bake"] + 0.2, 1.4)
    w.pop(T["bake"] + 0.3, 2.6, "FLAKY LAYERS!", W * 0.5, H - 80, 56, 0.03, "#ffe7a0")
    return sc


def s6(D):
    T.clear()
    sc, w = make3("bg6", D, 1.3, "fg6", 0.55)
    a = add(sc, parisienne(-220, 1))
    b = add(sc, waiter(300, -1))
    a.do("shrug", 0.4, 1.6)
    b.do("point", 1.0, 1.4)
    w.pop(0.3, D - 0.5, "PLAIN OR CHOCOLATE?", W / 2, H - 70, 54, -0.02, "#efd9a0")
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
