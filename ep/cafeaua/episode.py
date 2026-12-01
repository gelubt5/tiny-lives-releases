"""ToonEngine episode — Povestea Lucrurilor: "Where does coffee come from?" (silueta style, 16:9).
International topic (Ethiopia -> Yemen -> Mecca / Istanbul -> London). English on-screen text.
python3 episode.py [scene ...]  -> out/sc_XX.mp4   (the English Short uses shorts/cafeaua)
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

# ------------------------------------------------------------------ props (world space, y up = negative)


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


def bench(ctx, x, w, h=80, col="#4a3326", top="#5a4030"):
    rect(ctx, x - w / 2, -h, w, 14, top)
    rect(ctx, x - w / 2 + 10, -h, 12, h, col)
    rect(ctx, x + w / 2 - 22, -h, 12, h, col)




def goat(ctx, x, now, s=1.0, face=1, hop=0.0, col="#8a7a6a", a=1.0, t0=0.0, period=0.9):
    """A real goat (not a costume). `hop` 0..1 = how energetic: legs kick and the goat jumps."""
    ph = ((now - t0) % period) / period
    jump = 90 * 4 * ph * (1 - ph) * hop
    ctx.save()
    ctx.translate(x, -jump)
    ctx.scale(face * s, s)
    ctx.rotate(-0.25 * hop * math.sin(ph * math.pi * 2))
    kick = 18 * hop * math.sin(ph * math.pi * 2)
    ctx.set_line_cap(1)
    for k, (lx, sg) in enumerate(((-38, 1), (-24, -1), (30, 1), (44, -1))):
        ctx.set_line_width(8)
        ctx.set_source_rgba(*rgb("#3a3028" if k % 2 else col), a)
        ctx.move_to(lx, -60)
        ctx.line_to(lx + sg * kick * 0.6, -2)
        ctx.stroke()
    ctx.save()
    ctx.translate(0, -76)
    ctx.scale(1.0, 0.48)
    disc(ctx, 0, 0, 58, col, a)
    ctx.restore()
    ctx.set_line_width(14)
    ctx.set_source_rgba(*rgb(col), a)
    ctx.move_to(40, -84)
    ctx.line_to(62, -120)
    ctx.stroke()
    ctx.save()
    ctx.translate(72, -124)
    ctx.rotate(0.5)
    ctx.scale(1.0, 0.62)
    disc(ctx, 0, 0, 20, col, a)
    ctx.restore()
    ctx.set_line_width(5)
    ctx.set_source_rgba(*rgb("#3a3028"), a)
    ctx.move_to(62, -138)
    ctx.curve_to(52, -160, 40, -162, 34, -150)  # horn
    ctx.stroke()
    ctx.set_line_width(4)
    ctx.set_source_rgba(*rgb(col), a)
    ctx.move_to(60, -130)
    ctx.line_to(46, -122)  # ear
    ctx.stroke()
    ctx.move_to(82, -110)
    ctx.line_to(80, -94)  # beard
    ctx.line_to(76, -110)
    ctx.set_source_rgba(*rgb("#3a3028"), a)
    ctx.fill()
    disc(ctx, 72, -130, 3.2, "#f4ecd8", a)
    ctx.set_line_width(6)
    ctx.set_source_rgba(*rgb(col), a)
    ctx.move_to(-54, -84)
    ctx.line_to(-66, -100 - 6 * math.sin(now * 9))
    ctx.stroke()
    ctx.restore()


def coffee_bush(ctx, x, now, s=1.0, a=1.0, berries=True, seed=1):
    r = random.Random(seed)
    ctx.save()
    ctx.translate(x, 0)
    ctx.scale(s, s)
    ctx.set_line_width(8)
    ctx.set_source_rgba(*rgb("#3a2a22"), a)
    ctx.move_to(0, 0)
    ctx.line_to(0, -60)
    ctx.stroke()
    sw = 2 * math.sin(now * 0.9 + x)
    for dx, dy, rr, c in ((-40, -90, 46, "#2f4a32"), (40, -96, 48, "#3a5a3a"), (0, -140, 52, "#34523a"),
                          (-20, -190, 34, "#2f4a32"), (26, -176, 36, "#3d6040")):
        disc(ctx, dx + sw, dy, rr, c, a)
    if berries:
        for i in range(16):
            bx, by = r.uniform(-60, 60), r.uniform(-200, -70)
            disc(ctx, bx + sw, by, 6, "#b8302a" if i % 3 else "#d84a2a", a)
    ctx.restore()


def finjan(ctx, x, y, a=1.0, s=1.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    ctx.move_to(-12, -18)
    ctx.line_to(12, -18)
    ctx.line_to(8, 0)
    ctx.line_to(-8, 0)
    ctx.close_path()
    ctx.set_source_rgba(*rgb("#e8dcc0"), a)
    ctx.fill()
    rect(ctx, -11, -18, 22, 4, "#3a2418", a)
    rect(ctx, -11, -10, 22, 3, "#2f4a66", 0.7 * a)
    ctx.restore()


def dallah(ctx, x, y, now, a=1.0, s=1.0, steam=True):
    """Arabic coffee pot: round body, tall lid, long spout."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    ctx.move_to(-28, 0)
    ctx.curve_to(-40, -30, -26, -50, -14, -60)
    ctx.line_to(14, -60)
    ctx.curve_to(26, -50, 40, -30, 28, 0)
    ctx.close_path()
    ctx.set_source_rgba(*rgb("#b08a4a"), a)
    ctx.fill()
    rect(ctx, -14, -80, 28, 22, "#c9a24a", a)
    ctx.move_to(-10, -80)
    ctx.line_to(0, -104)
    ctx.line_to(10, -80)
    ctx.close_path()
    ctx.set_source_rgba(*rgb("#c9a24a"), a)
    ctx.fill()
    ctx.set_line_width(7)
    ctx.set_line_cap(1)
    ctx.set_source_rgba(*rgb("#b08a4a"), a)
    ctx.move_to(24, -40)
    ctx.curve_to(44, -50, 50, -70, 66, -82)
    ctx.stroke()
    ctx.set_line_width(5)
    ctx.move_to(-28, -56)
    ctx.curve_to(-54, -50, -54, -16, -30, -12)
    ctx.stroke()
    if steam:
        ctx.set_line_width(3)
        for k in range(2):
            ph = now * 2 + k * 2
            ctx.set_source_rgba(1, 1, 1, 0.25 * a)
            ctx.move_to(66 + k * 6, -90)
            ctx.curve_to(60 + 6 * math.sin(ph), -110, 74 - 6 * math.sin(ph), -126, 66, -146)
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


def zzz(ctx, x, y, now, a=1.0):
    for k in range(3):
        ph = (now * 0.8 + k / 3) % 1
        text(ctx, "Z", x + 20 * ph + k * 4, y - 50 * ph, 20 + 10 * ph, "#f4ecd8", outline="#1d1a21", a=a * (1 - ph))


def gables(ctx, base, cols, seed=3):
    r = random.Random(seed)
    x = -20
    i = 0
    while x < W + 20:
        w = r.uniform(90, 140)
        h = r.uniform(140, 220)
        col = cols[i % len(cols)]
        rect(ctx, x, base - h, w, h + 10, col)
        for k in range(3):  # timber frame
            rect(ctx, x + k * w / 2 - 3, base - h, 6, h, "#3a2a22", 0.8)
        rect(ctx, x, base - h * 0.55, w, 6, "#3a2a22", 0.8)
        ctx.move_to(x - 4, base - h)
        ctx.line_to(x + w / 2, base - h - w * 0.7)
        ctx.line_to(x + w + 4, base - h)
        ctx.close_path()
        ctx.set_source_rgb(*rgb("#3a2a2a"))
        ctx.fill()
        for k in range(2):
            rect(ctx, x + w * 0.18 + k * w * 0.42, base - h + 26, w * 0.2, 30, "#e8c88a", 0.5)
        x += w + 4
        i += 1


# ------------------------------------------------------------------ backgrounds (screen space)


def bg_cafe(ctx, now, awake=False):
    """Today: a small modern coffee bar, morning light."""
    grad(ctx, [(0, "#3a3036"), (1, "#4a3c3a")], 0, GY)
    for i in range(0, W, 48):
        rect(ctx, i, 0, 2, GY - 170, "#000000", 0.08)
    rect(ctx, 90, 70, 330, 190, "#23201f")  # chalkboard
    rect(ctx, 90, 70, 330, 8, "#6a4a30")
    text(ctx, "COFFEE", 255, 120, 40, "#e8e4dc", outline=None, font=SERIF, a=0.85)
    for k, (s_, p) in enumerate((("ESPRESSO", "2"), ("LATTE", "3"), ("CAPPUCCINO", "3"))):
        text(ctx, s_, 200, 170 + k * 30, 16, "#e8e4dc", outline=None, font=SERIF, a=0.7)
        text(ctx, p, 380, 170 + k * 30, 16, "#e8e4dc", outline=None, font=SERIF, a=0.7)
    rect(ctx, 840, 80, 300, 220, "#2a2a32")  # window, sunrise
    ctx.save()
    ctx.rectangle(852, 92, 276, 196)
    ctx.clip()
    grad(ctx, [(0, "#7a8aa8"), (1, "#f0b880")], 92, 288)
    glow(ctx, 990, 280, 90, "#ffe0a0", 0.8)
    for k in range(9):
        hh = 30 + (k * 37) % 80
        rect(ctx, 852 + k * 32, 288 - hh, 26, hh, "#5a5060", 0.8)
    ctx.restore()
    rect(ctx, 986, 80, 8, 220, "#2a2a32")
    rect(ctx, 0, GY - 160, W, 14, "#8a6a4a")  # bar counter
    rect(ctx, 0, GY - 146, W, 142, "#3a2a26")
    for i in range(0, W, 120):
        rect(ctx, i + 4, GY - 136, 112, 122, "#43302a")
    rect(ctx, 0, GY - 4, W, H - GY + 4, "#2a2020")
    glow(ctx, W * 0.75, 200, 420, "#ffcf9a", 0.22 if awake else 0.12)


def bg_highlands(ctx, now):
    grad(ctx, [(0, "#6a8aa0"), (0.6, "#d8d0b0"), (1, "#c8c09a")])
    glow(ctx, W * 0.8, 120, 220, "#fff1cf", 0.6)
    ridge(ctx, GY - 260, 80, "#7a8e86", 3, 0.75)
    haze(ctx, GY - 230, 80, "#dcd8c4", 0.5)
    ridge(ctx, GY - 170, 60, "#5e7a5a", 6, 0.9)
    for k in range(4):  # terraces
        rect(ctx, 0, GY - 150 + k * 26, W, 3, "#4a6040", 0.5)
    trees(ctx, GY - 110, "#46603e", 4, 40, 20, 50)
    haze(ctx, GY - 110, 50, "#dcd8c4", 0.3)
    rect(ctx, 0, GY - 40, W, 40, "#6a7a48")
    rect(ctx, 0, GY - 4, W, H - GY + 4, "#56603a")


def bg_yemen(ctx, now):
    """Night in the Yemeni mountains: tower houses with lit windows, stars."""
    grad(ctx, [(0, "#121a30"), (0.7, "#3a3a5a"), (1, "#5a4a5a")])
    r = random.Random(3)
    for _ in range(80):
        x, y = r.uniform(0, W), r.uniform(0, GY - 300)
        disc(ctx, x, y, r.uniform(0.8, 2.0), "#f4ecd8", 0.3 + 0.4 * (0.5 + 0.5 * math.sin(now * 2 + x)))
    ctx.save()
    ctx.translate(W * 0.15, 100)
    disc(ctx, 0, 0, 28, "#f2ead0", 0.9)
    disc(ctx, 10, -6, 24, "#121a30", 1.0)  # crescent
    ctx.restore()
    ridge(ctx, GY - 230, 70, "#2a2a40", 7, 0.95)
    r = random.Random(9)
    x = 560
    while x < W + 40:  # tower houses on the ridge
        w_, h_ = r.uniform(60, 90), r.uniform(150, 240)
        rect(ctx, x, GY - 120 - h_, w_, h_, "#6a5240")
        rect(ctx, x, GY - 120 - h_, w_, 8, "#e8dcc0", 0.8)
        for j in range(int(h_ // 46)):
            for i in range(2):
                rect(ctx, x + 12 + i * (w_ - 36), GY - 120 - h_ + 24 + j * 46, 12, 18, "#ffcf7a",
                     0.5 + 0.3 * math.sin(now * 3 + i + j))
                ctx.set_source_rgba(*rgb("#e8dcc0"), 0.7)
                ctx.arc(x + 18 + i * (w_ - 36), GY - 120 - h_ + 24 + j * 46, 6, math.pi, 2 * math.pi)
                ctx.fill()
        x += w_ + r.uniform(10, 40)
    haze(ctx, GY - 130, 60, "#5a4a6a", 0.35)
    rect(ctx, 0, GY - 120, W, 120, "#3a3036")
    rect(ctx, 0, GY - 4, W, H - GY + 4, "#2e2628")


def bg_sea(ctx, now):
    grad(ctx, [(0, "#4a6a8a"), (0.55, "#e0c8a0"), (1, "#e0c8a0")])
    glow(ctx, W * 0.5, GY - 240, 260, "#fff1cf", 0.6)
    rect(ctx, 0, GY - 200, 260, 200, "#7a8a5a")
    rect(ctx, W - 260, GY - 200, 260, 200, "#a88a60")
    for k in range(8):
        rect(ctx, 260, GY - 200 + k * 25, W - 520, 25, "#3a6a8a" if k % 2 else "#4a7a96")
        for i in range(10):
            xx = 280 + ((i * 80 + now * 40 + k * 30) % (W - 560))
            rect(ctx, xx, GY - 190 + k * 25, 30, 3, "#e8eef0", 0.4)
    rect(ctx, 0, GY - 4, W, H - GY + 4, "#5a4a3a")


def bg_coffeehouse(ctx, now):
    """Interior of an Ottoman-era coffeehouse: arches, rugs, a window on domes and minarets."""
    grad(ctx, [(0, "#3a2a2a"), (1, "#4a3430")], 0, GY)
    for x in (100, 520, 940):
        ctx.save()
        ctx.move_to(x, GY - 80)
        ctx.line_to(x, 230)
        ctx.arc(x + 120, 230, 120, math.pi, 2 * math.pi)
        ctx.line_to(x + 240, GY - 80)
        ctx.close_path()
        ctx.clip()
        grad(ctx, [(0, "#d8a070"), (1, "#f0d8a8")], 110, GY - 80)
        skyline(ctx, GY - 150, "#8a6a6a", 5 + x, 0.75)
        skyline(ctx, GY - 100, "#6a4e54", 2 + x)
        ctx.restore()
        ctx.set_line_width(12)
        ctx.set_source_rgb(*rgb("#2f4a66"))
        ctx.arc(x + 120, 230, 120, math.pi, 2 * math.pi)
        ctx.stroke()
    for i in range(0, W, 30):
        rect(ctx, i, GY - 80, 28, 76, "#8e2a22" if (i // 30) % 2 else "#c9a24a", 0.5)
    rect(ctx, 0, GY - 4, W, H - GY + 4, "#3a2a24")
    glow(ctx, W / 2, GY - 150, 520, "#ffcf8a", 0.2)


def bg_london(ctx, now):
    grad(ctx, [(0, "#7a8a9a"), (0.7, "#cfc8bc"), (1, "#d8d4cc")])
    glow(ctx, W * 0.2, 110, 200, "#fff1cf", 0.3)
    ridge(ctx, GY - 200, 40, "#8a94a0", 5, 0.6)
    gables(ctx, GY - 60, ("#a89a88", "#b8a690", "#9a8c7c", "#c0b098"), seed=5)
    haze(ctx, GY - 130, 70, "#e8e4dc", 0.45)
    rect(ctx, 0, GY - 60, W, H - GY + 60, "#9a948c")
    for i in range(0, W, 40):
        rect(ctx, i, GY - 60, 2, 60, "#000000", 0.12)
    rect(ctx, 0, GY - 4, W, H - GY + 4, "#7a746c")


# ------------------------------------------------------------------ scene backgrounds


def bg0(ctx, cam, now):
    bg_cafe(ctx, now)


def bg1(ctx, cam, now):
    bg_highlands(ctx, now)
    label(now, 0.8, "ETHIOPIA", "THE KAFFA HIGHLANDS", x=W * 0.3, y=60, ctx=ctx)


def bg2(ctx, cam, now):
    bg_highlands(ctx, now)
    label(now, 0.6, "LEGEND SAYS...", "", x=W * 0.5, y=60, ctx=ctx)


def bg3(ctx, cam, now):
    t = T.get("late", 99)
    if now < t:
        bg_sea(ctx, now)
        text(ctx, "RED SEA", W * 0.5, GY - 240, 54, "#efd9a0", outline=None, font=SERIF, a=smooth((now - 0.4) / 0.5))
        text(ctx, "ETHIOPIA", 130, GY - 240, 22, "#3a2a22", outline=None, font=SERIF, a=smooth((now - 0.6) / 0.5))
        text(ctx, "YEMEN", W - 130, GY - 240, 22, "#3a2a22", outline=None, font=SERIF, a=smooth((now - 0.6) / 0.5))
    else:
        bg_yemen(ctx, now)
        label(now, t, "YEMEN", "SUFI MONKS", x=W * 0.5, y=60, ctx=ctx)


def bg4(ctx, cam, now):
    bg_coffeehouse(ctx, now)
    swap_label(ctx, now, T.get("late", 99), ("MECCA, 1400s", "THE FIRST COFFEEHOUSES"),
               ("CONSTANTINOPLE, 1500s", "TODAY'S ISTANBUL"), x=W * 0.5, y=60)


def bg5(ctx, cam, now):
    bg_london(ctx, now)
    label(now, 0.8, "LONDON, 1652", "PASQUA ROSÉE", x=W * 0.5, y=60, col="#3a2a22", sub="#2a2220", ctx=ctx)


def bg6(ctx, cam, now):
    bg_cafe(ctx, now, awake=True)


# ------------------------------------------------------------------ foregrounds


def fg0(ctx, cam, now):
    mug(ctx, -40, -146, now, "#e8e4dc")
    t = T.get("goats", 99)
    k = smooth((now - t) / 0.4) * (1 - smooth((now - t - 3.2) / 0.4))
    if k:
        goat(ctx, 110, now, 0.8, -1, 1.0, a=k, t0=t)
        goat(ctx, 250, now, 0.7, -1, 1.0, "#a89a86", a=k, t0=t + 0.3)
    if now < T.get("wake", 99):
        zzz(ctx, -230, -310, now)


def fg1(ctx, cam, now):
    for i, (x, s_) in enumerate(((-380, 0.9), (-200, 1.1), (200, 1.0), (360, 0.85))):
        coffee_bush(ctx, x, now, s_, seed=i + 1)
    t = T.get("zoom", 99)
    k = smooth((now - t) / 0.5)
    if k:  # cherries glow
        glow(ctx, -200, -140, 140, "#ff7a5a", 0.25 * k)


def fg2(ctx, cam, now):
    coffee_bush(ctx, 330, now, 1.0, seed=4)
    t = T.get("dance", 99)
    hop = smooth((now - t) / 0.6)
    for i, (x, c, s_) in enumerate(((60, "#8a7a6a", 0.9), (170, "#a89a86", 0.75), (-30, "#5a4a3e", 0.8))):
        goat(ctx, x, now, s_, 1 if i % 2 == 0 else -1, hop, c, t0=t + i * 0.3, period=0.8 + 0.1 * i)


def fg3(ctx, cam, now):
    t = T.get("late", 99)
    if now < t:
        ctx.save()
        ctx.translate(-380 + 760 * smooth((now - 0.6) / max(0.1, t - 1.0)), -120)
        ctx.scale(0.5, 0.5)
        dallah(ctx, 0, 0, now, 1.0, 1.0, steam=False)
        ctx.restore()
    else:
        fire(ctx, 0, now)
        dallah(ctx, 0, -60, now, 1.0, 0.9)
        for k in range(3):
            finjan(ctx, -120 + k * 30, -4)


def fg4(ctx, cam, now):
    rect(ctx, -170, -20, 340, 20, "#8e2a22")
    rect(ctx, -170, -20, 340, 4, "#c9a24a")
    dallah(ctx, 0, -20, now, 1.0, 0.8)
    for k in range(4):
        finjan(ctx, -110 + k * 70 + (40 if k > 1 else 0), -20)
    for x in (-420, 420):
        lamp(ctx, x, -380, now)


def fg5(ctx, cam, now):
    # coffeehouse front with a hanging sign
    rect(ctx, 120, -300, 340, 300, "#5a4030")
    rect(ctx, 150, -270, 110, 120, "#e8c88a", 0.6)
    rect(ctx, 320, -200, 90, 200, "#3a2a22")
    rect(ctx, 110, -310, 360, 14, "#3a2a22")
    rect(ctx, 90, -360, 8, 60, "#2a2020")
    rect(ctx, 30, -360, 70, 6, "#2a2020")
    sw = 0.06 * math.sin(now * 1.5)
    ctx.save()
    ctx.translate(60, -354)
    ctx.rotate(sw)
    rect(ctx, -46, 10, 92, 52, "#2f4a66")
    text(ctx, "COFFEE", 0, 36, 16, "#efd9a0", outline=None, font=SERIF, shadow=False)
    ctx.restore()
    t = T.get("more", 99)
    k = smooth((now - t) / 0.6)
    if k:
        ctx.save()
        ctx.translate(-360, -340)
        rect(ctx, -40, 10, 80, 44, "#8e2a22", k)
        text(ctx, "COFFEE", 0, 32, 14, "#efd9a0", outline=None, font=SERIF, a=k, shadow=False)
        ctx.restore()


def fg6(ctx, cam, now):
    mug(ctx, -40, -146, now, "#e8e4dc")
    mug(ctx, 60, -146, now, "#8e3a2c")


# ------------------------------------------------------------------ cast (dress by country and era)


def sleepy(x, face=1):
    return Figure(x=x, face=face, shirt="#5a7a8a", pants="#3a3a4a", name="Sleepy")


def barista(x, face=1):
    return Figure(x=x, face=face, shirt="#e8e4dc", apron="#3a2a22", pants="#2a2a3a", hair="bun", scale=0.95,
                  name="Barista")


def kaldi(x, face=1):
    # Ethiopian herder: white cotton wrap (gabi), simple belt, bare head
    return Figure(x=x, face=face, shirt="#ece6d6", vest="#ece6d6", band="#8e2a22", belt="#8e2a22", pants="#ece6d6",
                  name="Kaldi")


def monk(x, face=1, scale=1.0):
    return Figure(x=x, face=face, shirt="#e8e4dc", skirt="#e8e4dc", vest="#6a5a4a", belt="#3f5f4a", hat="turban",
                  hat_color="#e8e4dc", beard=True, scale=scale, name="Monk")


def ottoman(x, face=1, hat="turban", vest="#2f4a66", col="#e8dcc0"):
    return Figure(x=x, face=face, shirt="#cfc5b0", vest=vest, belt="#8e2a22", hat=hat, hat_color=col,
                  mustache=True, name="Guest")


def londoner(x, face=1, coat="#2a2228"):
    return Figure(x=x, face=face, shirt="#e8e4dc", vest=coat, pants="#2a2228", hat="tophat", hat_color="#1d1a21",
                  name="Londoner")


def rosee(x, face=1):
    return Figure(x=x, face=face, shirt="#e8e4dc", vest="#6e2420", apron="#e8e4dc", pants="#2a2228", hair="tuft",
                  mustache=True, name="Rosee")


# ------------------------------------------------------------------ scenes


def s0(D):
    T.clear()
    T["goats"] = D * 0.26
    T["wake"] = D * 0.26
    sc, w = make3("bg0", D, 1.3, "fg0", 0.55)
    a = add(sc, sleepy(-200, 1))
    b = add(sc, barista(400, -1))
    a.feel("sad", 0.4, T["goats"] - 0.6)
    w.pop(0.5, 1.5, "SO SLEEPY...", E.sx(-40), 190, 46, -0.05)
    b.do("offer", 1.4, 1.6)
    a.feel("surprised", T["goats"], 2.6).do("shock", T["goats"], 1.2)
    w.pop(T["goats"] + 0.2, 2.6, "DANCING GOATS?!", W * 0.62, 140, 58, 0.05, "#ffe7a0")
    a.do("think", D - 4.0, 3.2)
    w.pop(D - 2.5, 2.4, "WHERE DOES IT COME FROM?", W / 2, H - 70, 52, -0.02, "#efd9a0")
    return sc


def s1(D):
    T.clear()
    T["zoom"] = D * 0.45
    sc, w = make3("bg1", D, 1.3, "fg1", 0.55)
    w.pop(1.6, 2.2, "WILD COFFEE!", W * 0.72, 140, 56, -0.04, "#ffe7a0")
    w.pop(T["zoom"] + 0.3, 2.4, "RED CHERRIES!", W * 0.5, H - 80, 52, 0.03)
    return sc


def s2(D):
    T.clear()
    T["dance"] = D * 0.3
    sc, w = make3("bg2", D, 1.3, "fg2", 0.55)
    k = add(sc, kaldi(-300, 1))
    k.do("point", T["dance"] + 0.4, 1.4).feel("surprised", T["dance"] + 0.4, 2.4)
    w.pop(T["dance"] + 0.3, 2.0, "BOING!", E.sx(90), 220, 56, -0.08, "#ffe7a0")
    w.pop(T["dance"] + 1.6, 2.0, "BOING!", E.sx(180), 260, 50, 0.08, "#ffe7a0")
    k.do("shrug", D * 0.7, 1.6)
    w.pop(D * 0.66, 2.6, "RED BERRIES?", W * 0.5, H - 80, 54, -0.03)
    return sc


def s3(D):
    T.clear()
    T["late"] = D * 0.36
    sc, w = make3("bg3", D, 1.3, "fg3", 0.55)
    a = add(sc, monk(-680, 1))
    b = add(sc, monk(700, -1, 0.95))
    a.walk(T["late"] - 0.2, 1.4, -260)
    b.walk(T["late"] - 0.2, 1.4, 260)
    a.do("raise", T["late"] + 2.4, 2.0)
    b.do("offer", T["late"] + 1.2, 1.6)
    a.feel("happy", T["late"] + 4.0, 2.0)
    w.pop(T["late"] + 2.6, 2.6, "STAY AWAKE!", W * 0.5, H - 80, 56, -0.03, "#ffe7a0")
    w.pop(D - 2.2, 2.0, "ALL NIGHT!", E.sx(260), 200, 46, 0.05)
    return sc


def s4(D):
    T.clear()
    T["late"] = D * 0.42
    sc, w = make3("bg4", D, 1.3, "fg4", 0.55)
    a = add(sc, ottoman(-300, 1))
    b = add(sc, ottoman(280, -1, "fez", "#3f5f4a", "#8e2a22"))
    a.do("eat", 1.0, 1.4).talk(2.4, 1.6)
    b.feel("happy", 2.6, 2.0).do("laugh", 2.6, 1.2)
    w.pop(1.8, 2.2, "COFFEEHOUSES!", W * 0.5, 160, 54, -0.04, "#ffe7a0")
    c = add(sc, ottoman(-640, 1, "turban", "#6e2420", "#c9a24a"))
    c.walk(T["late"] + 0.2, 1.8, -170)
    b.do("wave", T["late"] + 1.2, 1.4)
    w.pop(T["late"] + 1.8, 2.4, "SIT DOWN, FRIEND!", W * 0.62, H - 80, 46, 0.03)
    return sc


def s5(D):
    T.clear()
    T["more"] = D * 0.62
    sc, w = make3("bg5", D, 1.3, "fg5", 0.55)
    r = add(sc, rosee(110, -1))
    r.do("wave", 0.8, 1.6).talk(0.8, 1.6)
    a = add(sc, londoner(-640, 1))
    a.walk(1.0, 1.8, -200)
    b = add(sc, londoner(-760, 1, "#3f3a4a"))
    b.walk(T["more"] - 1.0, 2.0, -330)
    w.pop(2.0, 2.6, "THE FIRST IN LONDON!", W * 0.5, H - 80, 48, -0.04, "#ffe7a0")
    a.feel("happy", 3.2, 2.0)
    w.pop(T["more"] + 0.4, 2.6, "MANY MORE!", W * 0.5, H - 80, 56, 0.03, "#efd9a0")
    return sc


def s6(D):
    T.clear()
    sc, w = make3("bg6", D, 1.3, "fg6", 0.55)
    a = add(sc, sleepy(-220, 1))
    b = add(sc, barista(320, -1))
    a.do("eat", 0.6, 1.4).feel("happy", 1.6, 3.0)
    w.pop(1.4, 2.2, "AWAKE!", E.sx(-220), 180, 58, -0.06, "#ffe7a0")
    b.do("point", 2.6, 1.4)
    a.do("jump", D - 3.2, 0.6)
    w.pop(D - 3.4, 3.2, "COFFEE OR NOT?", W / 2, H - 70, 54, -0.02, "#efd9a0")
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
