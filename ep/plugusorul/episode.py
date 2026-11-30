"""ToonEngine episode — Povestea Lucrurilor: "De unde vin Plugușorul și Sorcova?" (silueta style, 16:9).
python3 episode.py [scene ...] [--preview]  -> out/sc_XX.mp4
"""
import os, sys, math, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")))
import ep2_sarmale as E
from ep2_sarmale import *  # noqa  (helpers: grad, glow, rect, disc, text, ridge, haze, plaster, ...)
from silueta import Figure

HERE3 = os.path.dirname(os.path.abspath(__file__))
E.NAR = os.path.join(HERE3, "nar")
OUT = os.path.join(HERE3, "out")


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


def label(now, t, big, small, x=W * 0.84, y=90, col="#efd9a0", sub="#f4ecd8", ctx=None):
    c = smooth((now - t) / 0.5)
    if c:
        text(ctx, big, x, y, 56, col, outline=None, font=SERIF, a=c)
        if small:
            text(ctx, small, x, y + 46, 22, sub, outline=None, font=SERIF, a=c)


def gables(ctx, base, cols, seed=3):
    r = random.Random(seed)
    x = -20
    i = 0
    while x < W + 20:
        w = r.uniform(90, 140)
        h = r.uniform(120, 200)
        col = cols[i % len(cols)]
        rect(ctx, x, base - h, w, h + 10, col)
        ctx.move_to(x - 4, base - h)
        ctx.line_to(x + w / 2, base - h - w * 0.7)
        ctx.line_to(x + w + 4, base - h)
        ctx.close_path()
        ctx.set_source_rgb(*rgb("#3a2a2a"))
        ctx.fill()
        for k in range(2):
            rect(ctx, x + w * 0.22 + k * w * 0.36, base - h + 30, w * 0.2, 34, "#e8c88a", 0.55)
        x += w + 6
        i += 1


def snowfall(ctx, now, n=60, a=0.6):
    r = random.Random(11)
    for _ in range(n):
        sx_ = (r.uniform(0, W) + now * 10) % W
        sy_ = (r.uniform(0, H) + now * r.uniform(25, 45)) % H
        disc(ctx, sx_, sy_, r.uniform(1.2, 2.8), "#ffffff", a)



def colac(ctx, x, y, a=1.0, s=1.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s * 0.55)
    ctx.set_line_width(14)
    ctx.set_source_rgba(*rgb("#b07a3a"), a)
    ctx.arc(0, 0, 26, 0, 2 * math.pi)
    ctx.stroke()
    ctx.set_line_width(4)
    ctx.set_source_rgba(*rgb("#d8a860"), a)
    for k in range(8):
        an = k * math.pi / 4
        ctx.move_to(26 * math.cos(an) - 5, 26 * math.sin(an) - 5)
        ctx.line_to(26 * math.cos(an) + 5, 26 * math.sin(an) + 5)
    ctx.stroke()
    ctx.restore()


def nuts(ctx, x, y, a=1.0):
    for k in range(6):
        disc(ctx, x - 20 + k * 8, y - (k % 2) * 6, 6, "#8a6a3a", a)


def peasant_house(ctx, x, base, w, h, snow=True, lit=0.7):
    plaster(ctx, x, base - h, w, h, "#cfc5b0", int(x) % 7 + 1, 0.12)
    ctx.move_to(x - 20, base - h)
    ctx.line_to(x + w / 2, base - h - w * 0.45)
    ctx.line_to(x + w + 20, base - h)
    ctx.close_path()
    ctx.set_source_rgb(*rgb("#4a3a32"))
    ctx.fill()
    if snow:
        ctx.move_to(x - 20, base - h)
        ctx.line_to(x + w / 2, base - h - w * 0.45)
        ctx.line_to(x + w + 20, base - h)
        ctx.line_to(x + w + 10, base - h + 8)
        ctx.line_to(x + w / 2, base - h - w * 0.45 + 12)
        ctx.line_to(x - 10, base - h + 8)
        ctx.close_path()
        ctx.set_source_rgb(*rgb("#e8eaf0"))
        ctx.fill()
    for k in range(2):
        rect(ctx, x + w * 0.18 + k * w * 0.42, base - h * 0.7, w * 0.22, h * 0.32, "#e8b86a", lit)


def winter_night(ctx, now, houses=True):
    grad(ctx, [(0, "#101830"), (0.7, "#2a3a5a"), (1, "#3a4a66")])
    r = random.Random(3)
    for _ in range(80):
        x, y = r.uniform(0, W), r.uniform(0, GY - 300)
        disc(ctx, x, y, r.uniform(0.8, 2.0), "#f4ecd8", 0.3 + 0.4 * (0.5 + 0.5 * math.sin(now * 2 + x)))
    disc(ctx, W * 0.86, 100, 30, "#f2ead0", 0.9)
    glow(ctx, W * 0.86, 100, 130, "#f2ead0", 0.22)
    ridge(ctx, GY - 190, 40, "#22304a", 14, 0.9)
    trees(ctx, GY - 170, "#1a2638", 6, 60, 26, 60)
    if houses:
        for k, (x, w, h) in enumerate(((40, 200, 140), (330, 170, 120), (820, 210, 150), (1110, 190, 130))):
            peasant_house(ctx, x, GY - 70, w, h)
    haze(ctx, GY - 120, 60, "#4a5a7a", 0.25)
    rect(ctx, 0, GY - 70, W, H - GY + 70, "#c9ccd6")
    rect(ctx, 0, GY - 4, W, H - GY + 4, "#aeb2be")
    snowfall(ctx, now, 50, 0.5)


def fence(ctx, x0, x1):
    for x in range(int(x0), int(x1), 24):
        rect(ctx, x, -90, 14, 90, "#4a3a2e")
        ctx.move_to(x, -90)
        ctx.line_to(x + 7, -100)
        ctx.line_to(x + 14, -90)
        ctx.set_source_rgb(*rgb("#4a3a2e"))
        ctx.fill()
    rect(ctx, x0, -70, x1 - x0, 8, "#3a2a22")
    rect(ctx, x0, -30, x1 - x0, 8, "#3a2a22")




# ------------------------------------------------------------------ new props (world space, y up = negative)
RIB = ("#8e2a22", "#2f4a66", "#c9a24a", "#3f5f4a")


def bell(ctx, x, y, s=1.0, a=1.0, now=0.0):
    sw = 0.25 * math.sin(now * 14 + x)
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(sw)
    ctx.move_to(-7 * s, 0)
    ctx.curve_to(-7 * s, -14 * s, 7 * s, -14 * s, 7 * s, 0)
    ctx.close_path()
    ctx.set_source_rgba(*rgb("#c9a24a"), a)
    ctx.fill()
    disc(ctx, 0, 2 * s, 2.5 * s, "#7a5a22", a)
    ctx.restore()


def plough(ctx, x, s=1.0, now=0.0, a=1.0, ribbons=True):
    """Wooden plough facing right (beam forward), decorated with ribbons and bells."""
    ctx.save()
    ctx.translate(x, 0)
    ctx.scale(s, s)
    wood = "#5a3e2c"
    ctx.set_line_cap(1)
    ctx.set_source_rgba(*rgb(wood), a)
    ctx.set_line_width(10)
    ctx.move_to(-70, -18)          # sole
    ctx.line_to(40, -14)
    ctx.stroke()
    ctx.set_line_width(9)
    ctx.move_to(-60, -18)          # handles
    ctx.line_to(-110, -120)
    ctx.move_to(-40, -18)
    ctx.line_to(-86, -116)
    ctx.stroke()
    ctx.set_line_width(11)
    ctx.move_to(-50, -40)          # beam
    ctx.curve_to(10, -70, 80, -70, 150, -56)
    ctx.stroke()
    ctx.set_line_width(7)
    ctx.move_to(0, -62)            # stilt
    ctx.line_to(10, -16)
    ctx.stroke()
    ctx.move_to(36, -22)           # share (iron)
    ctx.line_to(70, -6)
    ctx.line_to(30, -6)
    ctx.close_path()
    ctx.set_source_rgba(*rgb("#5a5a64"), a)
    ctx.fill()
    if ribbons:
        for k in range(4):
            bx = -10 + k * 40
            by = -64 - 4 * math.sin(k)
            fl = 6 * math.sin(now * 5 + k)
            ctx.set_line_width(4)
            ctx.set_source_rgba(*rgb(RIB[k]), a)
            ctx.move_to(bx, by)
            ctx.curve_to(bx - 6 + fl, by + 16, bx + 6 - fl, by + 28, bx + fl, by + 40)
            ctx.stroke()
            bell(ctx, bx + 18, by + 8, 1.0, a, now)
    ctx.restore()


def ox(ctx, x, now, s=1.0, col="#7a6a5a", walk=0.0, a=1.0):
    """Muted ox silhouette facing right; `walk` animates the legs."""
    ctx.save()
    ctx.translate(x, 0)
    ctx.scale(s, s)
    ph = now * 6 * walk
    for k, lx in enumerate((-70, -50, 50, 70)):
        sw = 10 * math.sin(ph + k * 1.6) * walk
        ctx.set_line_width(14)
        ctx.set_line_cap(1)
        ctx.set_source_rgba(*rgb("#4a3e34" if k % 2 else col), a)
        ctx.move_to(lx, -70)
        ctx.line_to(lx + sw, -4)
        ctx.stroke()
    ctx.save()
    ctx.translate(0, -100)
    ctx.scale(1.0, 0.5)
    disc(ctx, 0, 0, 92, col, a)
    ctx.restore()
    disc(ctx, 80, -112, 34, col, a)            # shoulder hump
    ctx.save()
    ctx.translate(118, -98 + 2 * math.sin(ph))
    ctx.rotate(0.35)
    ctx.scale(1.0, 0.7)
    disc(ctx, 0, 0, 26, col, a)                # head
    ctx.restore()
    disc(ctx, 138, -86, 11, "#5a4a40", a)      # muzzle
    disc(ctx, 116, -106, 3.5, "#f4ecd8", a)    # eye
    ctx.set_line_width(5)
    ctx.set_source_rgba(*rgb("#e5dccb"), a)
    ctx.move_to(104, -116)
    ctx.curve_to(92, -136, 104, -146, 118, -144)
    ctx.stroke()
    ctx.set_line_width(4)
    ctx.set_source_rgba(*rgb(col), a)
    ctx.move_to(-90, -110)
    ctx.curve_to(-110, -90, -104, -60, -100, -50)
    ctx.stroke()
    ctx.restore()


def buhai(ctx, x, y=0.0, now=0.0, a=1.0):
    """Friction drum: small barrel, skin on top, a tuft of horse hair."""
    rect(ctx, x - 30, y - 60, 60, 60, "#6a4a30", a)
    for k in (-50, -20):
        rect(ctx, x - 32, y + k, 64, 5, "#3a2a1e", a)
    ctx.save()
    ctx.translate(x, y - 60)
    ctx.scale(1, 0.3)
    disc(ctx, 0, 0, 31, "#d8cfba", a)
    ctx.restore()
    ctx.set_line_width(2)
    ctx.set_source_rgba(*rgb("#2a2020"), a)
    for k in range(7):
        sw = 4 * math.sin(now * 8 + k)
        ctx.move_to(x - 3 + k, y - 60)
        ctx.line_to(x - 6 + k * 2 + sw, y - 110)
    ctx.stroke()


def sorcova(ctx, x, y, s=1.0, a=1.0, ang=0.0, twig=False):
    """Stick decorated with colourful paper flowers (or the original green twig)."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(s, s)
    ctx.set_line_cap(1)
    ctx.set_line_width(6)
    ctx.set_source_rgba(*rgb("#6a4a30" if not twig else "#5a4a30"), a)
    ctx.move_to(0, 0)
    ctx.line_to(0, -120)
    ctx.stroke()
    if twig:
        for k in range(7):
            yy = -40 - k * 12
            sd = 1 if k % 2 else -1
            ctx.save()
            ctx.translate(sd * 8, yy)
            ctx.rotate(sd * 0.7)
            ctx.scale(1.0, 0.45)
            disc(ctx, sd * 6, 0, 10, "#6a8a4a", a)
            ctx.restore()
        disc(ctx, 0, -124, 6, "#7a9a56", a)
    else:
        cols = ("#c94a4a", "#d8a83a", "#4a6a9e", "#e5dccb", "#7a4a8e", "#4a8a5a")
        for k in range(9):
            fx = (k % 3 - 1) * 16
            fy = -100 - (k // 3) * 16 + (k % 2) * 4
            disc(ctx, fx, fy, 11, cols[k % len(cols)], a)
            disc(ctx, fx, fy, 3.5, "#f4ecd8", 0.8 * a)
        for k in range(3):
            ctx.set_line_width(3)
            ctx.set_source_rgba(*rgb(RIB[k]), a)
            ctx.move_to(-10 + k * 10, -78)
            ctx.line_to(-14 + k * 12, -40)
            ctx.stroke()
    ctx.restore()


def apple(ctx, x, y, a=1.0):
    disc(ctx, x, y, 11, "#a83a2a", a)
    disc(ctx, x - 3, y - 4, 3, "#e08a6a", 0.6 * a)
    rect(ctx, x - 1, y - 16, 2, 6, "#3a2a1e", a)


def bread(ctx, x, y, a=1.0, s=1.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s * 0.6)
    disc(ctx, 0, 0, 40, "#a8703a", a)
    disc(ctx, -6, -6, 30, "#c08848", a)
    ctx.restore()
    for k in range(3):
        rect(ctx, x - 18 + k * 14, y - 12, 8, 3, "#e0b070", 0.8 * a)


def whip_crack(ctx, x, y, t, now):
    k = (now - t) / 0.35
    if 0 < k < 1:
        ctx.set_line_width(3)
        ctx.set_source_rgba(1, 0.95, 0.8, 1 - k)
        for i in range(6):
            an = i * math.pi / 3
            ctx.move_to(x + 10 * math.cos(an), y + 10 * math.sin(an))
            ctx.line_to(x + (20 + 30 * k) * math.cos(an), y + (20 + 30 * k) * math.sin(an))
        ctx.stroke()


GRAIN_T = [2.0]


def grains(ctx, x, y, now, t0, n=26):
    r = random.Random(5)
    for i in range(n):
        tt = now - t0 - (i % 9) * 0.35
        if 0 < tt < 1.4:
            vx = r.uniform(80, 220)
            vy = r.uniform(-260, -120)
            px = x + vx * tt
            py = y + vy * tt + 320 * tt * tt
            if py < 0:
                disc(ctx, px, py, 3, "#e0c070")


# ------------------------------------------------------------------ foregrounds
def fg_home_eve(ctx, cam, now):
    E.table(ctx, 250, 240)
    colac(ctx, 220, -100)
    nuts(ctx, 300, -94)
    E.candle(ctx, 150, -94, now)


def fg_street_plough(ctx, cam, now):
    x = -620 + now * 70
    plough(ctx, x, 0.55, now)


def fg_oxen(ctx, cam, now):
    t = D_LATE[0]
    c = 1 - smooth((now - t) / 0.6)
    if c:
        x = -560 + min(now, t) * 70
        plough(ctx, x - 40, 1.0, now, c)
        ctx.set_line_width(5)
        ctx.set_source_rgba(*rgb("#3a2a1e"), c)
        ctx.move_to(x + 100, -56)
        ctx.line_to(x + 160, -100)
        ctx.stroke()
        ox(ctx, x + 230, now, 0.9, "#7a6a5a", 1.0, c)
        ox(ctx, x + 250, now + 0.4, 0.9, "#8a7a68", 1.0, c * 0.85)
    d = smooth((now - t - 0.4) / 0.6)
    if d:
        plough(ctx, 150, 0.6, now, d)
        buhai(ctx, -40, 0, now, d)


SEASON = [0.0]


def fg_field(ctx, cam, now):
    seg = SEASON[0]
    st = min(4, int(now / seg))
    # furrows
    for k in range(5):
        rect(ctx, -520, -8 - k * 3, 1040, 2, "#3a2a1e", 0.5)
    if st == 0:
        x = -400 + (now / seg) * 500
        plough(ctx, x, 0.9, now, ribbons=False)
        ox(ctx, x + 250, now, 0.85, "#7a6a5a", 1.0)
    if st >= 2:
        g = smooth((now - 2 * seg) / 1.0)
        hcol = "#6a8a4a" if st == 2 else "#c9a24a"
        hh = 40 + 50 * (st >= 3)
        for i in range(-500, 520, 26):
            ctx.set_line_width(3)
            ctx.set_source_rgba(*rgb(hcol), g)
            ctx.move_to(i, 0)
            ctx.line_to(i + 4, -hh * g)
            ctx.stroke()
            if st >= 3:
                disc(ctx, i + 4, -hh * g - 6, 5, "#d8b860", g)
    if st >= 4:
        bread(ctx, 330, -60, smooth((now - 4 * seg) / 0.6), 1.6)


def fg_gifts2(ctx, cam, now):
    fence(ctx, 180, 470)
    plough(ctx, -120, 0.55, now)
    a = smooth((now - 3.0) / 0.5)
    rect(ctx, 200, -150, 180, 10, "#3a2a22", a)
    colac(ctx, 230, -166, smooth((now - 3.6) / 0.5), 0.7)
    apple(ctx, 290, -160, smooth((now - 4.2) / 0.5))
    apple(ctx, 314, -160, smooth((now - 4.4) / 0.5))
    nuts(ctx, 358, -156, smooth((now - 4.8) / 0.5))
    for k in range(3):
        disc(ctx, 230 + k * 16, -190, 7, "#d4a63a", smooth((now - 5.4 - k * 0.2) / 0.4))


def fg_seed(ctx, cam, now):
    E.table(ctx, 330, 200)
    E.candle(ctx, 300, -94, now)
    grains(ctx, -150, -150, now, 2.2)
    grains(ctx, -150, -150, now, 5.0)


def fg_sorcova(ctx, cam, now):
    E.table(ctx, -330, 200)
    colac(ctx, -360, -100)


def fg_twig(ctx, cam, now):
    a = smooth((now - 1.4) / 0.6)
    b = smooth((now - 5.0) / 0.8)
    sorcova(ctx, -60, -40, 2.0, a * (1 - b), twig=True)
    sorcova(ctx, -60, -40, 2.0, b)


def fg_home_end(ctx, cam, now):
    E.table(ctx, 250, 240)
    colac(ctx, 200, -100)
    apple(ctx, 270, -104)
    nuts(ctx, 330, -94)
    E.candle(ctx, 150, -94, now)
    plough(ctx, -60, 0.45, now)


# ------------------------------------------------------------------ backgrounds
def bg_home_eve(ctx, cam, now):
    E.bg_home(ctx, cam, now)
    label(now, 0.8, "31 DECEMBRIE", "SEARA", x=W * 0.5, y=56, ctx=ctx)


def bg_street2(ctx, cam, now):
    winter_night(ctx, now)
    label(now, 0.8, "PLUGUȘOR", "= PLUG MIC", x=W * 0.5, y=70, ctx=ctx)


def bg_oldvillage(ctx, cam, now):
    grad(ctx, [(0, "#7a8ea0"), (0.7, "#cfc8bc"), (1, "#d8d4cc")])
    glow(ctx, W * 0.2, 110, 200, "#fff1cf", 0.4)
    ridge(ctx, GY - 170, 50, "#8a94a0", 5, 0.7)
    trees(ctx, GY - 150, "#5a6470", 4, 60, 20, 44)
    for x, w_, h_ in ((60, 220, 140), (980, 220, 150)):
        peasant_house(ctx, x, GY - 70, w_, h_, lit=0.35)
    haze(ctx, GY - 120, 60, "#e8e4dc", 0.4)
    rect(ctx, 0, GY - 70, W, H - GY + 70, "#dcdad6")
    rect(ctx, 0, GY - 4, W, H - GY + 4, "#c4c0ba")
    t = D_LATE[0]
    c = smooth((now - t) / 0.5)
    f = smooth((now - 0.8) / 0.5) * (1 - c)
    if f:
        text(ctx, "PE VREMURI", W * 0.5, 60, 56, "#efd9a0", outline=None, font=SERIF, a=f)
        text(ctx, "PLUG ADEVĂRAT, TRAS DE BOI", W * 0.5, 106, 22, "#f4ecd8", outline=None, font=SERIF, a=f)
    if c:
        label(now, t, "MAI TÂRZIU", "BUHAIUL", x=W * 0.5, y=60, ctx=ctx)


def bg_field(ctx, cam, now):
    seg = SEASON[0]
    st = min(4, int(now / seg))
    skies = [("#8fa0b0", "#d8cdb4"), ("#9ab0c0", "#e0d6b8"), ("#8fb0c4", "#e4dcb0"),
             ("#a0b0b8", "#ecd49a"), ("#a8a0a0", "#e8c890")]
    top, bot = skies[st]
    grad(ctx, [(0, top), (0.7, bot), (1, bot)])
    glow(ctx, W * 0.8, 110, 220, "#fff1cf", 0.5)
    ridge(ctx, GY - 150, 50, "#8f9a88", 5, 0.7)
    haze(ctx, GY - 120, 60, "#e8dcc0", 0.5)
    ridge(ctx, GY - 80, 30, "#6e7f62", 9)
    trees(ctx, GY - 78, "#55664a", 2, 70, 16, 34)
    rect(ctx, 0, GY - 4, W, H - GY + 4, "#5a4632")
    names = [("ARĂ", "BĂDICA TRAIAN"), ("SEAMĂNĂ", "GRÂU"), ("CREȘTE", ""), ("SECERĂ", "LA HAMBAR"), ("PÂINE CALDĂ!", "")]
    big, small = names[st]
    label(now, st * seg + 0.2, big, small, x=W * 0.5, y=70, ctx=ctx)


def bg_gate2(ctx, cam, now):
    winter_night(ctx, now, houses=False)
    peasant_house(ctx, W * 0.66, GY - 70, 360, 220)


def bg_morning(ctx, cam, now):
    plaster(ctx, 0, 0, W, GY, "#5a4a42", 4, 0.12)
    for bx in (0, 300, 980):
        rect(ctx, bx, 0, 34, GY, "#2b201d")
    rect(ctx, 0, 0, W, 40, "#2b201d")
    window(ctx, W / 2 - 80, 110, 160, 170, "#8aa0c0", "#dfe4ea", moon=False, snow=1, now=now)
    E.stergar(ctx, 110, 118, 110, 28)
    E.stergar(ctx, 1060, 200, 34, 160)
    rect(ctx, 0, GY - 4, W, H - GY + 4, "#3a2a24")
    glow(ctx, W / 2, 200, 420, "#fff1cf", 0.16)
    label(now, 0.8, "1 IANUARIE", "DIMINEAȚA", x=W * 0.5, y=56, ctx=ctx)


def bg_name(ctx, cam, now):
    grad(ctx, [(0, "#3b3647"), (0.55, "#7a6a70"), (0.85, "#a08a7a")])
    glow(ctx, W * 0.5, GY - 60, 430, "#ffdca0", 0.35)
    ridge(ctx, GY - 120, 40, "#5c4a5c", 4, 0.8)
    haze(ctx, GY - 90, 60, "#a08a8a", 0.4)
    ridge(ctx, GY - 50, 30, "#4d3a40", 9)
    rect(ctx, 0, GY - 4, W, H - GY + 4, "#3a2a2a")
    a = smooth((now - 1.4) / 0.6)
    if a:
        text(ctx, "SUROV", W * 0.72, 150, 92, "#efd9a0", outline=None, font=SERIF, a=a)
        text(ctx, "= verde, crud", W * 0.72, 222, 38, "#f4ecd8", outline=None, font=SERIF, a=smooth((now - 2.4) / 0.5))
    b = smooth((now - D_LATE[1]) / 0.5)
    if b:
        text(ctx, "SOROK = 40 ?", W * 0.72, 330, 48, "#e9b9a0", outline=None, font=SERIF, a=b)


D_LATE = [6.0, 10.0]


# ------------------------------------------------------------------ cast
def flacau(x, face=1, vest="#3a2a22", leader=False, name="Flacau"):
    return Figure(x=x, face=face, shirt=IE, band="#8e2a22", belt="#8e2a22", vest=vest, hat="cusma",
                  hat_color="#1e1a18" if not leader else "#5a4a3a", mustache=leader, name=name)


def mos(x, face=1):
    return Figure(x=x, face=face, shirt=IE, vest="#2a2228", belt="#8e2a22", hat="cusma", beard=True, mustache=True,
                  name="Batran")


def baiat(x, face=1, vest="#3a2a22"):
    return Figure(x=x, face=face, shirt=IE, band="#8e2a22", belt="#8e2a22", vest=vest, hat="cusma",
                  scale=0.72, name="Baiat")


def fata(x, face=1):
    return Figure(x=x, face=face, shirt=IE, band="#2f4a66", skirt="#8e2a22", apron="#2a2228",
                  hat="basma", hat_color="#c9a24a", hair="bun", scale=0.7, name="Fata")


def traian(x, face=1):
    return Figure(x=x, face=face, shirt=IE, band="#8e2a22", belt="#8e2a22", vest="#5a4a3a", hat="clop",
                  mustache=True, name="Traian")


# ------------------------------------------------------------------ scenes
def s0(D):
    sc, w = make3("bg_home_eve", D, 1.3, "fg_home_eve", 0.6)
    a, b, c = add(sc, ion(-360)), add(sc, bunica(440, -1)), add(sc, copil(-60, 1))
    a.feel("surprised", 1.6, 2.0).look(1.6, 2.0, -0.6, 0.0)
    c.do("jump", 2.0, 0.55).feel("happy", 2.0, 2.4)
    w.pop(2.2, 1.0, "POC!", 200, 300, 64, 0.1, "#ffe7a0")
    w.pop(4.4, 2.6, "AHO, AHO!", W * 0.5, 250, 66, -0.04)
    b.do("clap", 4.6, 1.4).feel("happy", 4.6, 2.4)
    a.do("think", 7.4, 3.0).look(7.4, 3.0, 0.3, -0.8)
    w.pop(D - 4.0, 3.8, "DE UNDE VIN?", W / 2, H - 70, 60, -0.02, "#efd9a0")
    return sc


def s1(D):
    sc, w = make3("bg_street2", D, 1.3, "fg_street_plough", 0.55)
    xs = [-500, -580, -660, -740]
    figs = [add(sc, baiat(xs[0], 1)), add(sc, fata(xs[1], 1)), add(sc, flacau(xs[2], 1, leader=True)),
            add(sc, flacau(xs[3], 1, vest="#2f4a66"))]
    for i, f in enumerate(figs):
        f.walk(0.3, D - 1.8, xs[i] + 820)
    figs[2].do("raise", 3.0, 1.4).talk(3.0, 1.2)
    figs[0].do("wave", 4.0, 1.6)
    w.pop(D - 3.4, 3.0, "DIN CASĂ ÎN CASĂ!", W / 2, 240, 52, -0.04)
    return sc


def s2(D):
    D_LATE[0] = D * 0.6
    sc, w = make3("bg_oldvillage", D, 1.3, "fg_oxen", 0.55)
    f = add(sc, flacau(-640, 1, leader=True))
    f.walk(0.2, D_LATE[0] - 0.2, -640 + (D_LATE[0]) * 70)
    w.pop(D_LATE[0] + 1.2, 2.4, "MUUU!", E.sx(90), 190, 70, 0.05, "#ffe7a0")
    k = add(sc, baiat(-720, 1))
    k.walk(D_LATE[0] + 0.2, 1.6, -330).do("stir", D_LATE[0] + 2.0, 2.4)
    return sc


def s3(D):
    SEASON[0] = D / 5.0
    sc, w = make3("bg_field", D, 1.3, "fg_field", 0.5)
    t = add(sc, traian(-470, 1))
    seg = SEASON[0]
    t.walk(0.2, seg - 0.3, 60)
    t.walk(seg, 0.6, -200).do("offer", seg + 0.7, seg - 1.0)
    t.do("point", 2 * seg + 0.3, 1.6)
    t.do("stir", 3 * seg + 0.2, seg - 0.6)
    t.feel("happy", 4 * seg, seg).do("clap", 4 * seg + 0.3, 1.4)
    return sc


def s4(D):
    sc, w = make3("bg_gate2", D, 1.3, "fg_gifts2", 0.55)
    k1, k2, k3 = add(sc, baiat(-380, 1)), add(sc, fata(-300, 1)), add(sc, flacau(-220, 1, leader=True))
    g = add(sc, bunica(430, -1))
    k3.do("raise", 0.8, 1.6).talk(0.8, 1.4)
    g.do("offer", 3.0, 3.0).feel("happy", 3.0, 3.0)
    k1.do("jump", 4.0, 0.6).feel("happy", 4.0, 2.4)
    k2.do("clap", 4.4, 1.4)
    w.pop(D - 5.2, 4.6, "LA ANUL ȘI LA MULȚI ANI!", W / 2, 150, 54, -0.03, "#efd9a0")
    return sc


def s5(D):
    sc, w = make3("bg_morning", D, 1.3, "fg_seed", 0.55)
    k = add(sc, baiat(-260, 1))
    g = add(sc, bunica(420, -1))
    k.do("offer", 2.0, 1.0).do("offer", 4.8, 1.0)
    w.pop(2.6, 2.6, "SEMĂNATUL!", W * 0.5, 250, 56, -0.04)
    g.feel("happy", 3.0, 3.0).do("laugh", 3.4, 1.6)
    g.do("point", D - 4.6, 2.0)
    return sc


def s6(D):
    sc, w = make3("bg_morning", D, 1.3, "fg_sorcova6", 0.55)
    k = add(sc, fata(-120, 1))
    g = add(sc, ion(140, -1))
    b = add(sc, bunica(400, -1))
    k.do("point", 3.0, 1.2).do("point", 4.6, 1.2)
    g.feel("happy", 3.2, 3.0)
    w.pop(5.6, 3.4, "SĂ TRĂIȚI, SĂ-MBĂTRÂNIȚI!", W / 2, H - 70, 54, -0.03, "#efd9a0")
    b.do("clap", 6.0, 1.4).feel("happy", 6.0, 3.0)
    g.do("laugh", 9.0, 1.6)
    return sc


def fg_sorcova6(ctx, cam, now):
    tap = 0.0
    for t0 in (3.0, 4.6):
        k = (now - t0) / 1.2
        if 0 < k < 1:
            tap = max(tap, math.sin(k * math.pi))
    sorcova(ctx, -70, -110, 1.0, 1.0, 0.25 + 0.55 * tap)


def s7(D):
    D_LATE[1] = D * 0.66
    sc, w = make3("bg_name", D, 1.3, "fg_twig", 0.55)
    p = add(sc, mos(-380, 1))
    p.do("point", 1.6, 2.4)
    p.do("think", D_LATE[1], 2.6)
    return sc


def s8(D):
    sc, w = make3("bg_home_eve", D, 1.3, "fg_home_end", 0.6)
    a, b, c = add(sc, ion(-360)), add(sc, bunica(440, -1)), add(sc, fata(-200, 1))
    a.feel("happy", 0.6, 5.0).do("clap", 0.8, 1.4)
    b.do("offer", 1.0, 2.6).feel("happy", 1.0, 3.0)
    c.do("jump", 5.0, 0.6).feel("happy", 5.0, 3.0)
    w.pop(5.4, 3.4, "LA MULȚI ANI!", W / 2, H - 70, 70, -0.03, "#efd9a0")
    a.talk(D - 4.0, 1.0)
    b.do("wave", D - 3.0, 2.0)
    return sc


SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8]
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
