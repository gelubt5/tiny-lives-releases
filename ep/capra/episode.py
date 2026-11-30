"""ToonEngine episode — Povestea Lucrurilor: "De unde vin Capra și Ursul?" (silueta style, 16:9).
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


# ------------------------------------------------------------------ new props: Capra, Ursul, toba
def path(now, keys):
    """keys = [(t, x), ...] -> linearly interpolated (smoothed) x."""
    if now <= keys[0][0]:
        return keys[0][1]
    for (t0, x0), (t1, x1) in zip(keys, keys[1:]):
        if now <= t1:
            return x0 + (x1 - x0) * smooth((now - t0) / max(1e-3, t1 - t0))
    return keys[-1][1]


def fall_amt(now, t_fall=None, t_rise=None):
    if t_fall is None:
        return 0.0
    f = smooth((now - t_fall) / 0.6)
    if t_rise is not None:
        f -= smooth((now - t_rise) / 0.45)
    return max(0.0, f)


PATCH = ("#8e2a22", "#2f4a66", "#c9a24a", "#3f5f4a", "#e5dccb", "#7a4a6e")


def goat(ctx, x, now, s=1.0, face=1, fall=0.0, a=1.0, speed=1.0, clack=True):
    """Masked young man under a mottled cloth, wooden goat head on a pole, clacking jaw."""
    bob = 6 * math.sin(now * 8 * speed) * (1 - abs(fall))
    ctx.save()
    ctx.translate(x, 0)
    ctx.rotate(face * fall * 1.35)
    ctx.scale(face * s, s)
    ctx.translate(0, bob)
    # legs
    for k, lx in enumerate((-22, 12)):
        st = 6 * math.sin(now * 8 * speed + k * math.pi) * (1 - abs(fall))
        ctx.set_line_width(16)
        ctx.set_line_cap(1)
        ctx.set_source_rgba(*rgb("#2a2228"), a)
        ctx.move_to(lx, -70)
        ctx.line_to(lx + st, -6 - bob)
        ctx.stroke()
    # body cloth
    ctx.move_to(-72, -46)
    ctx.curve_to(-92, -150, -50, -222, 10, -222)
    ctx.curve_to(60, -220, 84, -160, 74, -46)
    ctx.close_path()
    ctx.set_source_rgba(*rgb("#8a7a66"), a)
    ctx.fill_preserve()
    ctx.save()
    ctx.clip()
    r = random.Random(7)
    for i in range(22):
        px, py = r.uniform(-80, 80), r.uniform(-220, -50)
        col = PATCH[i % len(PATCH)]
        if i % 2:
            rect(ctx, px, py, r.uniform(16, 30), r.uniform(10, 20), col, 0.85 * a)
        else:
            disc(ctx, px, py, r.uniform(6, 11), col, 0.85 * a)
    for i in range(5):
        rect(ctx, -90, -190 + i * 32, 180, 4, "#e5dccb", 0.35 * a)
    ctx.restore()
    # fringe
    ctx.set_line_width(3)
    ctx.set_source_rgba(*rgb("#5a3e2c"), a)
    for i in range(14):
        fx = -70 + i * 10.5
        sw = 3 * math.sin(now * 9 + i)
        ctx.move_to(fx, -48)
        ctx.line_to(fx + sw, -30)
    ctx.stroke()
    # pole + head
    ctx.set_line_width(8)
    ctx.set_source_rgba(*rgb("#5a3e2c"), a)
    ctx.move_to(24, -205)
    ctx.line_to(58, -248)
    ctx.stroke()
    hx, hy = 60, -262
    # horns
    ctx.set_line_width(8)
    ctx.set_line_cap(1)
    ctx.set_source_rgba(*rgb("#d8cfba"), a)
    for dx in (0, 12):
        ctx.move_to(hx - 6 + dx, hy - 14)
        ctx.curve_to(hx - 16 + dx, hy - 44, hx - 40 + dx, hy - 50, hx - 52 + dx, hy - 30)
    ctx.stroke()
    # ribbons from horns
    for k in range(3):
        bx, by = hx - 46 + k * 6, hy - 32
        fl = 7 * math.sin(now * 6 + k)
        ctx.set_line_width(4)
        ctx.set_source_rgba(*rgb(RIB[k]), a)
        ctx.move_to(bx, by)
        ctx.curve_to(bx - 8 + fl, by + 18, bx - 2 - fl, by + 34, bx - 6 + fl, by + 52)
        ctx.stroke()
    # skull (wood)
    ctx.save()
    ctx.translate(hx, hy)
    ctx.scale(1.35, 0.8)
    disc(ctx, 0, 0, 24, "#6a4e36", a)
    ctx.restore()
    # ear
    ctx.save()
    ctx.translate(hx - 22, hy - 2)
    ctx.rotate(0.5)
    ctx.scale(1.6, 0.6)
    disc(ctx, 0, 0, 9, "#5a3e2c", a)
    ctx.restore()
    # upper jaw
    ctx.move_to(hx + 10, hy - 14)
    ctx.line_to(hx + 66, hy - 2)
    ctx.line_to(hx + 64, hy + 10)
    ctx.line_to(hx + 10, hy + 12)
    ctx.close_path()
    ctx.set_source_rgba(*rgb("#7a5a3e"), a)
    ctx.fill()
    # lower jaw (clacks)
    j = (0.32 * abs(math.sin(now * 9 * speed)) if clack else 0.05) * (1 - abs(fall))
    ctx.save()
    ctx.translate(hx + 12, hy + 12)
    ctx.rotate(j)
    ctx.move_to(0, 0)
    ctx.line_to(50, 0)
    ctx.line_to(46, 9)
    ctx.line_to(0, 10)
    ctx.close_path()
    ctx.set_source_rgba(*rgb("#5a3e2c"), a)
    ctx.fill()
    ctx.move_to(14, 9)
    ctx.line_to(22, 30)
    ctx.line_to(30, 9)
    ctx.close_path()
    ctx.set_source_rgba(*rgb("#e5dccb"), a)
    ctx.fill()
    ctx.restore()
    disc(ctx, hx + 62, hy + 2, 4, "#2a1a14", a)
    disc(ctx, hx + 8, hy - 6, 6, "#f4ecd8", a)
    disc(ctx, hx + 9, hy - 6, 2.5, "#1d1a21", a)
    bell(ctx, hx - 4, hy + 26, 1.2, a, now)
    ctx.restore()


def bear(ctx, x, now, s=1.0, face=1, fall=0.0, a=1.0, speed=1.0, col="#3e2c22"):
    """A young man in a heavy real bear fur, with red tassels."""
    bob = 8 * abs(math.sin(now * 5 * speed)) * (1 - abs(fall))
    ctx.save()
    ctx.translate(x, 0)
    ctx.rotate(face * fall * 1.4)
    ctx.scale(face * s, s)
    ctx.translate(0, -bob)
    for k, lx in enumerate((-30, 26)):
        st = 6 * math.sin(now * 5 * speed + k * math.pi) * (1 - abs(fall))
        ctx.set_line_width(30)
        ctx.set_line_cap(1)
        ctx.set_source_rgba(*rgb(col), a)
        ctx.move_to(lx, -60)
        ctx.line_to(lx + st, -14 + bob)
        ctx.stroke()
    ctx.save()
    ctx.translate(0, -140)
    ctx.scale(0.66, 1.0)
    disc(ctx, 0, 0, 112, col, a)
    ctx.restore()
    # fur strokes
    r = random.Random(4)
    ctx.set_line_width(3)
    ctx.set_source_rgba(*rgb("#5a4232"), a)
    for i in range(70):
        an = r.uniform(0, 2 * math.pi)
        rr = r.uniform(0.3, 1.0)
        px, py = 70 * rr * math.cos(an), -140 + 108 * rr * math.sin(an)
        ctx.move_to(px, py)
        ctx.line_to(px + 6 * math.cos(an), py + 8 * math.sin(an) + 4)
    ctx.stroke()
    # red tassels on the chest
    for k in range(3):
        disc(ctx, 12 + k * 4, -190 + k * 34, 9, "#b03028", a)
    # arms
    sw = 18 * math.sin(now * 5 * speed) * (1 - abs(fall))
    ctx.set_line_width(26)
    ctx.set_source_rgba(*rgb(col), a)
    ctx.move_to(30, -200)
    ctx.line_to(74, -170 - sw)
    ctx.move_to(-30, -200)
    ctx.line_to(-64, -160 + sw)
    ctx.stroke()
    # head
    hx, hy = 14, -262
    for ex in (-18, 34):
        disc(ctx, hx + ex, hy - 34, 15, col, a)
        disc(ctx, hx + ex, hy - 52, 9, "#b03028", a)
    disc(ctx, hx, hy, 42, col, a)
    ctx.save()
    ctx.translate(hx + 38, hy + 10)
    ctx.scale(1.3, 0.85)
    disc(ctx, 0, 0, 18, "#6a4e3a", a)
    ctx.restore()
    disc(ctx, hx + 58, hy + 6, 6, "#1d1a21", a)
    disc(ctx, hx + 16, hy - 10, 6, "#f4ecd8", a)
    disc(ctx, hx + 17, hy - 10, 2.5, "#1d1a21", a)
    ctx.restore()


def toba(ctx, x, y, now, s=1.0, a=1.0):
    """Big folk drum held at the hip, red zig-zag rope."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    rect(ctx, -34, -30, 68, 60, "#c9b89a", a)
    rect(ctx, -36, -32, 72, 7, "#5a3e2c", a)
    rect(ctx, -36, 25, 72, 7, "#5a3e2c", a)
    ctx.set_line_width(3)
    ctx.set_source_rgba(*rgb("#a83028"), a)
    for i in range(5):
        xx = -30 + i * 15
        ctx.move_to(xx, -25)
        ctx.line_to(xx + 7, 25)
        ctx.line_to(xx + 14, -25)
    ctx.stroke()
    hit = abs(math.sin(now * 6))
    ctx.set_line_width(4)
    ctx.set_source_rgba(*rgb("#3a2a1e"), a)
    ctx.move_to(30, -40)
    ctx.line_to(56, -70 + 20 * hit)
    ctx.stroke()
    ctx.restore()


def throw_grain(ctx, x, y, now, t0, dirx=-1, n=26):
    r = random.Random(5)
    for i in range(n):
        tt = now - t0 - (i % 9) * 0.35
        if 0 < tt < 1.4:
            vx = dirx * r.uniform(80, 240)
            vy = r.uniform(-280, -140)
            px = x + vx * tt
            py = y + vy * tt + 320 * tt * tt
            if py < 0:
                disc(ctx, px, py, 3, "#e0c070")


def sun_icon(ctx, x, y, a):
    disc(ctx, x, y, 26, "#e8c060", a)
    ctx.set_line_width(5)
    ctx.set_source_rgba(*rgb("#e8c060"), a)
    for k in range(8):
        an = k * math.pi / 4
        ctx.move_to(x + 34 * math.cos(an), y + 34 * math.sin(an))
        ctx.line_to(x + 46 * math.cos(an), y + 46 * math.sin(an))
    ctx.stroke()


def flake_icon(ctx, x, y, a):
    ctx.set_line_width(5)
    ctx.set_line_cap(1)
    ctx.set_source_rgba(*rgb("#e8eef8"), a)
    for k in range(3):
        an = k * math.pi / 3
        ctx.move_to(x - 30 * math.cos(an), y - 30 * math.sin(an))
        ctx.line_to(x + 30 * math.cos(an), y + 30 * math.sin(an))
    ctx.stroke()


def book(ctx, x, y, a=1.0, s=1.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    for sd in (-1, 1):
        ctx.move_to(0, 0)
        ctx.curve_to(sd * 30, -10, sd * 60, -8, sd * 80, 0)
        ctx.line_to(sd * 80, -90)
        ctx.curve_to(sd * 60, -98, sd * 30, -100, 0, -90)
        ctx.close_path()
        ctx.set_source_rgba(*rgb("#e8dcc0"), a)
        ctx.fill()
        ctx.set_line_width(2)
        ctx.set_source_rgba(*rgb("#7a6a5a"), 0.6 * a)
        for i in range(6):
            yy = -76 + i * 11
            ctx.move_to(sd * 12, yy)
            ctx.line_to(sd * 68, yy)
        ctx.stroke()
    rect(ctx, -2, -92, 4, 92, "#8e2a22", a)
    ctx.restore()


# ------------------------------------------------------------------ timing slots (set per scene)
T = {}


# ------------------------------------------------------------------ foregrounds
def fg0(ctx, cam, now):
    E.table(ctx, -330, 200)
    colac(ctx, -360, -100)
    nuts(ctx, -280, -94)
    E.candle(ctx, -420, -94, now)
    goat(ctx, path(now, [(2.4, 640), (4.6, 300)]), now, 1.0, -1, speed=1.0 if now > 2.4 else 0.0)


def fg1(ctx, cam, now):
    goat(ctx, 20 + 30 * math.sin(now * 0.9), now, 1.15, 1 if math.sin(now * 0.45) > 0 else -1)
    toba(ctx, -245, -110, now)


def fg2(ctx, cam, now):
    goat(ctx, -200, now, 1.1, 1, speed=0.8)


def fg3(ctx, cam, now):
    t = T.get("late", 99)
    c = 1 - smooth((now - t) / 0.5)
    if c:
        goat(ctx, 160 + 25 * math.sin(now), now, 1.0, -1, a=c)
    b = smooth((now - t - 0.3) / 0.6)
    if b:
        book(ctx, 170, -150, b, 1.5)


def fg4(ctx, cam, now):
    goat(ctx, -120, now, 1.0, 1, speed=0.6 if now < T.get("late", 99) else 1.3)


def fg5(ctx, cam, now):
    goat(ctx, -150 + 20 * math.sin(now * 1.2), now, 1.05, 1)
    throw_grain(ctx, 270, -200, now, 2.2, -1)
    throw_grain(ctx, 270, -200, now, 4.4, -1)
    t = T.get("late", 99)
    s_ = smooth((now - t) / 0.4)
    if s_:
        on = int((now - t) / 1.0) % 2 == 0
        if on:
            sun_icon(ctx, -150, -420, s_)
        else:
            flake_icon(ctx, -150, -420, s_)


def fg6(ctx, cam, now):
    bear(ctx, -80, now, 1.0, 1)
    bear(ctx, 160, now + 0.4, 0.92, -1, col="#4a3626")
    toba(ctx, -330, -110, now)
    toba(ctx, 365, -110, now + 0.3, -1)


def fg7(ctx, cam, now):
    tf, tr = T["fall"], T["rise"]
    sp = 1.0 if now < tr else 1.6
    goat(ctx, -230, now, 1.0, 1, -fall_amt(now, tf, tr), speed=sp)
    bear(ctx, 210, now, 0.95, -1, -fall_amt(now, tf + 0.3, tr + 0.2), speed=sp)


def fg8(ctx, cam, now):
    E.table(ctx, -330, 200)
    colac(ctx, -360, -100)
    apple(ctx, -290, -104)
    E.candle(ctx, -420, -94, now)
    goat(ctx, 230, now, 0.95, -1)
    bear(ctx, 400, now, 0.9, -1)


# ------------------------------------------------------------------ backgrounds
def bg0(ctx, cam, now):
    E.bg_home(ctx, cam, now)
    label(now, 0.8, "31 DECEMBRIE", "SEARA", x=W * 0.5, y=56, ctx=ctx)


def bg1(ctx, cam, now):
    winter_night(ctx, now)
    t = T.get("late", 99)
    c = smooth((now - t) / 0.4)
    f = smooth((now - 0.8) / 0.5) * (1 - c)
    if f:
        text(ctx, "CAPRA", W * 0.5, 60, 56, "#efd9a0", outline=None, font=SERIF, a=f)
        text(ctx, "FĂLCI DE LEMN", W * 0.5, 106, 22, "#f4ecd8", outline=None, font=SERIF, a=f)
    if c:
        label(now, t, "COJOC", "ÎNTORS PE DOS", x=W * 0.5, y=60, ctx=ctx)


NAMES = [("ȚURCĂ", "ALBA"), ("CERB", "HUNEDOARA"), ("BORIȚĂ", "SUDUL ARDEALULUI"), ("BREZAIE", "MUNTENIA, OLTENIA")]


def bg2(ctx, cam, now):
    grad(ctx, [(0, "#3b3647"), (0.55, "#7a6a70"), (0.85, "#a08a7a")])
    glow(ctx, W * 0.35, GY - 60, 430, "#ffdca0", 0.35)
    ridge(ctx, GY - 120, 40, "#5c4a5c", 4, 0.8)
    haze(ctx, GY - 90, 60, "#a08a8a", 0.4)
    ridge(ctx, GY - 50, 30, "#4d3a40", 9)
    rect(ctx, 0, GY - 4, W, H - GY + 4, "#3a2a2a")
    for i, (big, small) in enumerate(NAMES):
        a = smooth((now - T["names"][i]) / 0.5)
        if a:
            y = 110 + i * 118
            text(ctx, big, W * 0.74, y, 54, "#efd9a0", outline=None, font=SERIF, a=a)
            text(ctx, small, W * 0.74, y + 42, 22, "#f4ecd8", outline=None, font=SERIF, a=a)


def bg3(ctx, cam, now):
    grad(ctx, [(0, "#7a8ea0"), (0.7, "#cfc8bc"), (1, "#d8d4cc")])
    glow(ctx, W * 0.2, 110, 200, "#fff1cf", 0.4)
    ridge(ctx, GY - 170, 50, "#8a94a0", 5, 0.7)
    gables(ctx, GY - 60, ("#a89a88", "#b8a690", "#9a8c7c", "#c0b098"), seed=5)
    haze(ctx, GY - 120, 70, "#e8e4dc", 0.45)
    rect(ctx, 0, GY - 60, W, H - GY + 60, "#dcdad6")
    rect(ctx, 0, GY - 4, W, H - GY + 4, "#c4c0ba")
    t = T.get("late", 99)
    c = smooth((now - t) / 0.5)
    f = smooth((now - 0.8) / 0.5) * (1 - c)
    if f:
        text(ctx, "IAȘI, 1656", W * 0.5, 60, 56, "#5a3e2c", outline=None, font=SERIF, a=f)
        text(ctx, "UN SOL SUEDEZ", W * 0.5, 106, 22, "#3a2a22", outline=None, font=SERIF, a=f)
    if c:
        label(now, t, "DIMITRIE CANTEMIR", "DESCRIEREA MOLDOVEI", x=W * 0.5, y=60, col="#5a3e2c", sub="#3a2a22", ctx=ctx)


def bg_gatecap(ctx, cam, now):
    winter_night(ctx, now, houses=False)
    peasant_house(ctx, W * 0.66, GY - 70, 360, 220)


def bg6(ctx, cam, now):
    winter_night(ctx, now)
    label(now, 0.8, "COMĂNEȘTI", "VALEA TROTUȘULUI", x=W * 0.5, y=60, ctx=ctx)


def bg7(ctx, cam, now):
    winter_night(ctx, now)
    t = T.get("late", 99)
    label(now, t, "ANUL NOU!", "ANUL VECHI PLEACĂ", x=W * 0.5, y=60, ctx=ctx)


def bg8(ctx, cam, now):
    E.bg_home(ctx, cam, now)


# ------------------------------------------------------------------ cast
def flacau(x, face=1, vest="#3a2a22", leader=False, name="Flacau"):
    return Figure(x=x, face=face, shirt=IE, band="#8e2a22", belt="#8e2a22", vest=vest, hat="cusma",
                  hat_color="#1e1a18" if not leader else "#5a4a3a", mustache=leader, name=name)


def mos(x, face=1, vest="#2a2228"):
    return Figure(x=x, face=face, shirt=IE, vest=vest, belt="#8e2a22", hat="cusma", beard=True, mustache=True,
                  name="Batran")


def baiat(x, face=1, vest="#3a2a22"):
    return Figure(x=x, face=face, shirt=IE, band="#8e2a22", belt="#8e2a22", vest=vest, hat="cusma",
                  scale=0.72, name="Baiat")


def fata(x, face=1):
    return Figure(x=x, face=face, shirt=IE, band="#2f4a66", skirt="#8e2a22", apron="#2a2228",
                  hat="basma", hat_color="#c9a24a", hair="bun", scale=0.7, name="Fata")


def suedez(x, face=1):
    return Figure(x=x, face=face, shirt="#d6cdb9", vest="#2f4a66", belt="#c9a24a", pants="#2a2a3a", hat="clop",
                  hat_color="#2a2228", mustache=True, name="Sol")


# ------------------------------------------------------------------ scenes
def s0(D):
    sc, w = make3("bg0", D, 1.3, "fg0", 0.6)
    a, c = add(sc, ion(-140, 1)), add(sc, copil(40, 1))
    a.feel("surprised", 2.6, 2.2).look(2.6, 2.0, 0.6, 0.0)
    c.do("jump", 4.6, 0.55).feel("happy", 4.6, 2.6)
    w.pop(3.0, 2.2, "CLANȚ! CLANȚ!", E.sx(300), 150, 60, 0.08, "#ffe7a0")
    w.pop(5.6, 2.4, "TOBE! FLUIERE!", W * 0.3, 150, 52, -0.04)
    a.do("think", 9.0, 3.0).look(9.0, 3.0, 0.3, -0.8)
    w.pop(D - 4.0, 3.8, "DE UNDE VIN?", W / 2, H - 70, 60, -0.02, "#efd9a0")
    return sc


def s1(D):
    T["late"] = D * 0.42
    sc, w = make3("bg1", D, 1.3, "fg1", 0.55)
    d = add(sc, flacau(-300, 1, vest="#2f4a66"))
    l = add(sc, flacau(-420, 1, leader=True))
    k = add(sc, baiat(330, -1))
    f = add(sc, fata(420, -1))
    d.do("stir", 0.5, D - 1.0)
    l.do("raise", 1.0, 1.4)
    w.pop(2.6, 2.0, "CLANȚ!", E.sx(110), 170, 64, 0.06, "#ffe7a0")
    k.do("jump", 3.2, 0.6).feel("happy", 3.2, 3.0)
    f.do("clap", 3.6, 2.0)
    w.pop(D * 0.72, 3.2, "LĂUTARI!", E.sx(-340), 150, 54, -0.05)
    return sc


def s2(D):
    T["names"] = [1.4, D * 0.32, D * 0.5, D * 0.68]
    sc, w = make3("bg2", D, 1.3, "fg2", 0.55)
    p = add(sc, mos(-430, 1))
    p.do("point", 1.4, 2.0).do("point", D * 0.5, 1.6)
    p.feel("happy", D * 0.68, 2.4)
    w.pop(D - 2.6, 2.4, "PESTRIȚĂ!", E.sx(-160), 150, 54, -0.05)
    return sc


def s3(D):
    T["late"] = D * 0.5
    sc, w = make3("bg3", D, 1.3, "fg3", 0.5)
    s = add(sc, suedez(-620, 1))
    s.walk(0.3, 3.0, -260)
    s.feel("surprised", 3.4, 2.0).do("point", 3.8, 1.6)
    w.pop(4.0, 2.4, "INTERESANT!", E.sx(-260), 140, 52, -0.04)
    c = add(sc, mos(-640, 1, vest="#5a2a2a"))
    c.walk(T["late"], 1.6, -420)
    s.walk(T["late"] - 0.8, 1.2, -110)
    c.do("raise", T["late"] + 1.0, 1.6).talk(T["late"] + 1.0, 2.0)
    return sc


def s4(D):
    T["late"] = D * 0.55
    sc, w = make3("bg_gatecap", D, 1.3, "fg4", 0.55)
    g = add(sc, mos(330, -1, vest="#1e1a18"))
    k1, b = add(sc, baiat(-330, 1)), add(sc, bunica(-440, 1))
    g.feel("angry", 1.0, 3.0).do("fist", 1.2, 1.2)
    w.pop(1.4, 2.6, "JOC PĂGÂN?!", E.sx(330), 150, 54, 0.04)
    k1.do("jump", T["late"], 0.6).feel("happy", T["late"], 3.0)
    b.do("clap", T["late"] + 0.2, 1.6).feel("happy", T["late"], 3.0)
    w.pop(T["late"] + 0.3, 3.4, "O IUBIM!", E.sx(-360), 190, 60, -0.04, "#efd9a0")
    return sc


def s5(D):
    T["late"] = D * 0.62
    sc, w = make3("bg_gatecap", D, 1.3, "fg5", 0.55)
    b = add(sc, bunica(300, -1))
    k = add(sc, baiat(-420, 1))
    b.do("offer", 2.0, 1.0).do("offer", 4.2, 1.0).feel("happy", 2.0, 4.0)
    w.pop(2.6, 2.6, "BELȘUG!", W * 0.62, 230, 58, -0.04, "#efd9a0")
    k.feel("surprised", T["late"], 2.0)
    w.pop(T["late"] + 0.6, 3.0, "GHICEȘTE VREMEA?", W * 0.62, 110, 50, -0.03)
    return sc


def s6(D):
    sc, w = make3("bg6", D, 1.3, "fg6", 0.55)
    d1 = add(sc, flacau(-420, 1, vest="#2f4a66"))
    d2 = add(sc, flacau(430, -1))
    d1.do("stir", 0.5, D - 1.0)
    d2.do("stir", 0.7, D - 1.0)
    w.pop(3.0, 2.4, "BUM! BUM!", W * 0.5, 240, 64, 0.05, "#ffe7a0")
    w.pop(D * 0.52, 3.0, "50-60 KG!", E.sx(40), 170, 62, -0.04, "#efd9a0")
    w.pop(D * 0.8, 2.6, "TREMURĂ GEAMURILE!", W * 0.5, 240, 46, 0.03)
    return sc


def s7(D):
    T["fall"], T["rise"], T["late"] = 3.0, D * 0.5, D * 0.62
    sc, w = make3("bg7", D, 1.3, "fg7", 0.55)
    k = add(sc, fata(20, 1))
    k.feel("sad", 3.6, 2.6)
    w.pop(3.8, 2.2, "VAI!", E.sx(20), 210, 64, -0.05)
    k.do("jump", T["rise"] + 0.4, 0.6).feel("happy", T["rise"] + 0.4, 3.0)
    w.pop(T["rise"] + 0.5, 2.6, "TRĂIEȘTE!", W * 0.5, H - 80, 64, 0.04, "#ffe7a0")
    return sc


def s8(D):
    sc, w = make3("bg8", D, 1.3, "fg8", 0.6)
    a, b, c = add(sc, ion(-190, 1)), add(sc, bunica(-70, 1)), add(sc, copil(50, 1))
    a.feel("happy", 0.6, 5.0).do("clap", 0.8, 1.4)
    b.feel("happy", 1.0, 3.0).do("wave", 1.0, 2.0)
    c.do("jump", 4.8, 0.6).feel("happy", 4.8, 3.0)
    w.pop(5.2, 3.4, "LA MULȚI ANI!", W / 2, 130, 70, -0.03, "#efd9a0")
    w.pop(D - 4.0, 3.8, "CAPRA SAU URSUL?", W / 2, H - 70, 58, -0.02, "#efd9a0")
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
