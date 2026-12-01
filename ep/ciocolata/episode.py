"""ToonEngine episode — Povestea Lucrurilor: "Where does chocolate come from?" (silueta style, 16:9).
International topic (Mexico / Mesoamerica -> Spain -> Netherlands -> England). English on-screen text.
python3 episode.py [scene ...]  -> out/sc_XX.mp4   (the English Short uses shorts/ciocolata)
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


def bar(ctx, x, y, a=1.0, s=1.0, ang=0.0, wrapper=True):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(s, s)
    rect(ctx, -40, -14, 80, 28, "#4a2a1c", a)
    for i in range(4):
        for j in range(2):
            rect(ctx, -36 + i * 19, -10 + j * 12, 15, 9, "#5e3a26", a)
    if wrapper:
        rect(ctx, 4, -16, 40, 32, "#c9a24a", a)
        rect(ctx, 4, -16, 40, 6, "#e0c070", a)
    ctx.restore()


def pod(ctx, x, y, a=1.0, s=1.0, col="#c9882a", ang=0.3):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(s * 0.55, s)
    disc(ctx, 0, 0, 22, col, a)
    ctx.restore()
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.set_line_width(1.5)
    ctx.set_source_rgba(0, 0, 0, 0.25 * a)
    for k in (-6, 0, 6):
        ctx.move_to(k * s, -20 * s)
        ctx.line_to(k * s, 20 * s)
    ctx.stroke()
    ctx.restore()


def cacao_tree(ctx, x, now, s=1.0, a=1.0):
    ctx.save()
    ctx.translate(x, 0)
    ctx.scale(s, s)
    ctx.set_line_cap(1)
    ctx.set_line_width(18)
    ctx.set_source_rgba(*rgb("#3a2a22"), a)
    ctx.move_to(0, 0)
    ctx.curve_to(-6, -80, 8, -150, 0, -220)
    ctx.stroke()
    ctx.set_line_width(8)
    for dx, dy in ((-70, -250), (80, -260), (-40, -300), (40, -310)):
        ctx.move_to(0, -180)
        ctx.line_to(dx, dy)
    ctx.stroke()
    sw = 3 * math.sin(now * 0.8)
    for dx, dy, r_, c in ((-60, -280, 70, "#3d5a3a"), (60, -290, 75, "#466a40"), (0, -330, 80, "#3a5636"),
                          (-90, -240, 50, "#4e7046"), (95, -240, 52, "#3d5a3a")):
        disc(ctx, dx + sw, dy, r_, c, a)
    # pods grow straight from the trunk (cauliflory)
    for k, (dx, dy, c) in enumerate(((10, -80, "#c9882a"), (-10, -120, "#b8662a"), (12, -150, "#d8a83a"),
                                     (-12, -175, "#a8442a"))):
        pod(ctx, dx, dy, a, 1.0, c, 0.25 if k % 2 else -0.25)
    ctx.restore()


def clay_pot(ctx, x, y=0.0, s=1.0, a=1.0, col="#9a5a3a", stripe="#e0c8a0"):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    ctx.move_to(-22, -70)
    ctx.curve_to(-60, -60, -52, -4, -24, 0)
    ctx.line_to(24, 0)
    ctx.curve_to(52, -4, 60, -60, 22, -70)
    ctx.close_path()
    ctx.set_source_rgba(*rgb(col), a)
    ctx.fill()
    rect(ctx, -24, -80, 48, 12, col, a)
    for yy in (-50, -38):
        rect(ctx, -42, yy, 84, 4, stripe, 0.7 * a)
    ctx.restore()


def tall_cup(ctx, x, y, s=1.0, a=1.0, col="#b06a3a"):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    ctx.move_to(-20, -70)
    ctx.line_to(20, -70)
    ctx.line_to(16, 0)
    ctx.line_to(-16, 0)
    ctx.close_path()
    ctx.set_source_rgba(*rgb(col), a)
    ctx.fill()
    for yy in (-58, -18):
        rect(ctx, -19, yy, 38, 5, "#2a1a14", 0.6 * a)
    rect(ctx, -12, -42, 24, 10, "#e0c8a0", 0.6 * a)
    ctx.restore()


def pour(ctx, x0, y0, x1, y1, now, a=1.0, col="#5a3420"):
    ctx.set_line_width(7)
    ctx.set_line_cap(1)
    ctx.set_source_rgba(*rgb(col), a)
    wob = 3 * math.sin(now * 20)
    ctx.move_to(x0, y0)
    ctx.curve_to(x0 + 10 + wob, (y0 + y1) / 2, x1 - wob, (y0 + y1) / 2, x1, y1)
    ctx.stroke()


def froth(ctx, x, y, now, a=1.0):
    r = random.Random(4)
    for i in range(14):
        bx = x + r.uniform(-22, 22)
        by = y - r.uniform(0, 26) - 4 * math.sin(now * 5 + i)
        disc(ctx, bx, by, r.uniform(4, 8), "#d8b890", 0.85 * a)


def chili(ctx, x, y, a=1.0, ang=0.4):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.move_to(0, 0)
    ctx.curve_to(10, -6, 34, -4, 46, 10)
    ctx.curve_to(30, 4, 10, 8, 0, 8)
    ctx.close_path()
    ctx.set_source_rgba(*rgb("#b8302a"), a)
    ctx.fill()
    rect(ctx, -8, 0, 9, 5, "#4a7a3a", a)
    ctx.restore()


def beans(ctx, x, y, n=8, a=1.0, spread=36, seed=2):
    r = random.Random(seed)
    for i in range(n):
        bx, by = x + r.uniform(-spread, spread), y - r.uniform(0, spread * 0.4)
        ctx.save()
        ctx.translate(bx, by)
        ctx.rotate(r.uniform(0, 3))
        ctx.scale(1, 0.6)
        disc(ctx, 0, 0, 7, "#5a3422", a)
        ctx.restore()


def flying_beans(ctx, x0, x1, y, now, t0, n=6, a=1.0):
    for i in range(n):
        k = (now - t0 - i * 0.25) / 0.8
        if 0 < k < 1:
            bx = x0 + (x1 - x0) * k
            by = y - 60 * 4 * k * (1 - k)
            ctx.save()
            ctx.translate(bx, by)
            ctx.scale(1, 0.6)
            disc(ctx, 0, 0, 7, "#5a3422", a)
            ctx.restore()


def basket(ctx, x, y=0.0, col="#a88050", fill=None, a=1.0, s=1.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    ctx.move_to(-40, -40)
    ctx.line_to(40, -40)
    ctx.line_to(30, 0)
    ctx.line_to(-30, 0)
    ctx.close_path()
    ctx.set_source_rgba(*rgb(col), a)
    ctx.fill()
    for yy in (-30, -18, -6):
        rect(ctx, -36, yy, 72, 3, "#6a4a2a", 0.6 * a)
    if fill == "corn":
        for k in range(4):
            ctx.save()
            ctx.translate(-24 + k * 16, -48)
            ctx.rotate(0.2 * (k - 1.5))
            ctx.scale(0.45, 1)
            disc(ctx, 0, 0, 16, "#e0b040", a)
            ctx.restore()
    elif fill == "beans":
        beans(ctx, 0, -40, 14, a, 30)
    elif fill == "tomato":
        for k in range(4):
            disc(ctx, -22 + k * 15, -44 - (k % 2) * 6, 10, "#b8442a", a)
    ctx.restore()


def ship(ctx, x, now, s=1.0, a=1.0):
    ctx.save()
    ctx.translate(x, 6 * math.sin(now * 1.4))
    ctx.scale(s, s)
    ctx.rotate(0.03 * math.sin(now * 1.1))
    ctx.move_to(-140, -40)
    ctx.line_to(150, -40)
    ctx.line_to(110, 10)
    ctx.line_to(-110, 10)
    ctx.close_path()
    ctx.set_source_rgba(*rgb("#4a3022"), a)
    ctx.fill()
    rect(ctx, -150, -70, 50, 32, "#4a3022", a)
    for mx, mh in ((-60, 230), (40, 260)):
        rect(ctx, mx - 3, -40 - mh, 6, mh, "#3a2a1e", a)
        ctx.move_to(mx - 60, -40 - mh + 30)
        ctx.curve_to(mx - 40 + 10 * math.sin(now), -40 - mh * 0.6, mx + 50, -40 - mh * 0.6, mx + 60, -40 - mh + 30)
        ctx.line_to(mx + 54, -80)
        ctx.line_to(mx - 54, -80)
        ctx.close_path()
        ctx.set_source_rgba(*rgb("#e8dcc0"), 0.95 * a)
        ctx.fill()
        rect(ctx, mx - 8, -40 - mh * 0.55, 16, 30, "#8e2a22", 0.8 * a)
    ctx.restore()


def press(ctx, x, now, a=1.0, t0=0.0):
    """19th-century screw press squeezing cocoa: frame, screw, wheel, cocoa butter dripping."""
    rot = max(0.0, now - t0) * 1.4
    down = 12 * (0.5 - 0.5 * math.cos(rot))
    rect(ctx, x - 80, -20, 160, 20, "#3a3a44", a)
    rect(ctx, x - 70, -230, 16, 210, "#4a4a56", a)
    rect(ctx, x + 54, -230, 16, 210, "#4a4a56", a)
    rect(ctx, x - 80, -246, 160, 22, "#3a3a44", a)
    rect(ctx, x - 5, -246, 10, 120 + down, "#7a7a86", a)
    rect(ctx, x - 50, -126 + down, 100, 18, "#5a5a66", a)
    rect(ctx, x - 44, -100, 88, 60, "#5e3a26", a)  # cocoa mass
    ctx.save()
    ctx.translate(x, -262)
    ctx.scale(1, 0.25)
    ctx.set_line_width(8)
    ctx.set_source_rgba(*rgb("#2a2a32"), a)
    ctx.arc(0, 0, 70, 0, 2 * math.pi)
    ctx.stroke()
    for k in range(4):
        an = rot + k * math.pi / 2
        ctx.move_to(0, 0)
        ctx.line_to(70 * math.cos(an), 70 * math.sin(an))
    ctx.stroke()
    ctx.restore()
    for k in range(3):
        yy = -40 + ((now * 40 + k * 12) % 36)
        disc(ctx, x - 20 + k * 20, yy, 4, "#e8d090", 0.9 * a)
    disc(ctx, x, -6, 26, "#d8c080", 0.0)


def powder_tin(ctx, x, y, a=1.0):
    rect(ctx, x - 26, y - 64, 52, 64, "#8e2a22", a)
    rect(ctx, x - 28, y - 70, 56, 10, "#c9a24a", a)
    rect(ctx, x - 20, y - 46, 40, 20, "#e8dcc0", a)
    text(ctx, "COCOA", x, y - 36, 11, "#3a2a22", outline=None, font=SERIF, a=a, shadow=False)


def bench(ctx, x, w, h=80, col="#4a3326", top="#5a4030"):
    rect(ctx, x - w / 2, -h, w, 14, top)
    rect(ctx, x - w / 2 + 10, -h, 12, h, col)
    rect(ctx, x + w / 2 - 22, -h, 12, h, col)


# ------------------------------------------------------------------ backgrounds (screen space)


def bg_room(ctx, now):
    """Today: a cosy modern kitchen."""
    grad(ctx, [(0, "#4a4a56"), (1, "#5a5560")], 0, GY)
    for i in range(0, W, 64):
        rect(ctx, i, 0, 2, GY - 160, "#000000", 0.08)
    # window with city
    rect(ctx, 820, 90, 300, 220, "#2a2a32")
    ctx.save()
    ctx.rectangle(832, 102, 276, 196)
    ctx.clip()
    grad(ctx, [(0, "#3a5a7a"), (1, "#c99a7a")], 102, 298)
    for k in range(9):
        hh = 40 + (k * 37) % 90
        rect(ctx, 832 + k * 32, 298 - hh, 26, hh, "#3a3a4a", 0.8)
        for j in range(3):
            rect(ctx, 838 + k * 32, 298 - hh + 10 + j * 22, 6, 8, "#f0d090", 0.6)
    ctx.restore()
    rect(ctx, 966, 90, 8, 220, "#2a2a32")
    # shelves and counter
    rect(ctx, 120, 150, 300, 10, "#3a2c26")
    for k, c in enumerate(("#8e2a22", "#c9a24a", "#2f4a66", "#3f5f4a", "#e5dccb")):
        rect(ctx, 140 + k * 52, 108, 34, 42, c, 0.85)
    rect(ctx, 0, GY - 150, W, 12, "#6a5a52")
    rect(ctx, 0, GY - 138, W, 134, "#3a3036")
    for i in range(0, W, 160):
        rect(ctx, i + 6, GY - 128, 148, 114, "#433840")
        rect(ctx, i + 70, GY - 80, 20, 4, "#9a8a7a")
    rect(ctx, 0, GY - 4, W, H - GY + 4, "#2a2228")
    glow(ctx, W * 0.5, GY - 200, 520, "#ffcf9a", 0.16)


def bg_jungle(ctx, now, temple=False, mound=False):
    grad(ctx, [(0, "#3e5a5a"), (0.6, "#9aa88a"), (1, "#b8b08a")])
    glow(ctx, W * 0.75, 140, 240, "#fff1cf", 0.5)
    ridge(ctx, GY - 200, 60, "#6a7e6a", 3, 0.7)
    haze(ctx, GY - 170, 80, "#c8ccb0", 0.45)
    if mound:  # Olmec earthen mound
        ctx.move_to(W * 0.62, GY - 60)
        ctx.curve_to(W * 0.7, GY - 230, W * 0.86, GY - 230, W * 0.94, GY - 60)
        ctx.close_path()
        ctx.set_source_rgba(*rgb("#7a7a5a"), 0.8)
        ctx.fill()
    if temple:  # Maya stepped pyramid
        cx, base = W * 0.76, GY - 50
        for k in range(6):
            w_ = 380 - k * 54
            rect(ctx, cx - w_ / 2, base - (k + 1) * 46, w_, 48, "#8a8670" if k % 2 else "#7e7a64")
        rect(ctx, cx - 50, base - 6 * 46 - 70, 100, 70, "#6e6a56")
        rect(ctx, cx - 16, base - 6 * 46 - 50, 32, 50, "#3a3a30")
        rect(ctx, cx - 30, base - 6 * 46, 60, 6 * 46, "#6e6a56", 0.6)
        haze(ctx, GY - 140, 70, "#c8ccb0", 0.35)
    trees(ctx, GY - 60, "#4a6040", 8, 70, 30, 70, 0.9)
    for k in range(7):  # palm fronds silhouettes
        px = 60 + k * 190
        ctx.save()
        ctx.translate(px, GY - 120 - (k % 3) * 30)
        ctx.set_source_rgba(*rgb("#34483a"), 0.85)
        for f in range(6):
            ctx.save()
            ctx.rotate(-2.6 + f * 0.95)
            ctx.scale(1, 0.22)
            disc(ctx, 60, 0, 60, "#34483a", 0.85)
            ctx.restore()
        ctx.restore()
    rect(ctx, 0, GY - 30, W, 30, "#5a6a40")
    rect(ctx, 0, GY - 4, W, H - GY + 4, "#4a4630")


def bg_lake_city(ctx, now):
    """Tenochtitlan: city on a lake, twin temple, volcanoes."""
    grad(ctx, [(0, "#4a6a8a"), (0.6, "#d8c8a8"), (1, "#e0caa0")])
    glow(ctx, W * 0.2, 120, 200, "#fff1cf", 0.6)
    for vx, vh in ((W * 0.2, 230), (W * 0.42, 190)):
        ctx.move_to(vx - 220, GY - 140)
        ctx.line_to(vx - 30, GY - 140 - vh)
        ctx.line_to(vx + 30, GY - 140 - vh)
        ctx.line_to(vx + 220, GY - 140)
        ctx.close_path()
        ctx.set_source_rgba(*rgb("#8a92a0"), 0.75)
        ctx.fill()
        disc(ctx, vx, GY - 140 - vh, 34, "#e8eef0", 0.6)
    haze(ctx, GY - 160, 60, "#e0d8c8", 0.5)
    rect(ctx, 0, GY - 150, W, 40, "#7a9aa8", 0.9)  # lake
    for k in range(10):
        rect(ctx, 40 + k * 125, GY - 172, 90, 28, "#b8a080")  # houses
    cx, base = W * 0.68, GY - 150
    for k in range(5):
        w_ = 260 - k * 44
        rect(ctx, cx - w_ / 2, base - (k + 1) * 30, w_, 32, "#c8b898" if k % 2 else "#bca88a")
    for dx, col in ((-34, "#8e2a22"), (34, "#2f4a66")):
        rect(ctx, cx + dx - 26, base - 150 - 50, 52, 50, col)
    haze(ctx, GY - 140, 40, "#e0d8c8", 0.3)
    rect(ctx, 0, GY - 110, W, 110, "#9a8466")
    rect(ctx, 0, GY - 4, W, H - GY + 4, "#7a6448")


def bg_spain(ctx, now):
    """Spanish royal court: arches, tiles, a glimpse of the harbour."""
    grad(ctx, [(0, "#5a3a3a"), (1, "#3a2828")], 0, GY)
    for x in (110, 520, 930):
        ctx.save()
        ctx.move_to(x, GY - 60)
        ctx.line_to(x, 210)
        ctx.arc(x + 120, 210, 120, math.pi, 2 * math.pi)
        ctx.line_to(x + 240, GY - 60)
        ctx.close_path()
        ctx.clip()
        grad(ctx, [(0, "#8ab0c8"), (0.7, "#e8d8b8")], 90, GY - 60)
        rect(ctx, x, GY - 140, 240, 80, "#5a7a96")
        skyline(ctx, GY - 140, "#a89080", 3 + x, 0.6)
        ctx.restore()
        ctx.set_line_width(10)
        ctx.set_source_rgb(*rgb("#c9a24a"))
        ctx.arc(x + 120, 210, 120, math.pi, 2 * math.pi)
        ctx.stroke()
    for i in range(0, W, 40):  # tiled dado
        rect(ctx, i, GY - 60, 38, 56, "#2f4a66" if (i // 40) % 2 else "#c9a24a", 0.55)
    rect(ctx, 0, GY - 4, W, H - GY + 4, "#5a3a2a")
    glow(ctx, W / 2, GY - 120, 500, "#ffd9a0", 0.18)


def bg_workshop(ctx, now):
    """19th-century workshop / factory: brick wall, tall windows, chimneys outside."""
    grad(ctx, [(0, "#4a3a36"), (1, "#5a463e")], 0, GY)
    r = random.Random(8)
    for j in range(0, int(GY), 22):
        off = 0 if (j // 22) % 2 else 30
        for i in range(-30 + off, W, 60):
            rect(ctx, i, j, 56, 19, "#6a4a3e" if r.random() < 0.5 else "#5e4238", 0.6)
    for x in (140, 1000):
        rect(ctx, x, 120, 150, 250, "#2a2a30")
        ctx.save()
        ctx.rectangle(x + 8, 128, 134, 234)
        ctx.clip()
        grad(ctx, [(0, "#8a96a6"), (1, "#c8c0b0")], 128, 362)
        for k in range(3):
            rect(ctx, x + 20 + k * 40, 200, 22, 162, "#6a6a72")
            for s_ in range(3):
                disc(ctx, x + 31 + k * 40 + 10 * math.sin(now + s_), 190 - s_ * 26 - (now * 12 % 26), 12 + s_ * 4,
                     "#d0ccc8", 0.4)
        ctx.restore()
        rect(ctx, x + 72, 120, 6, 250, "#2a2a30")
        rect(ctx, x, 240, 150, 6, "#2a2a30")
    rect(ctx, 0, GY - 4, W, H - GY + 4, "#3a2e2a")
    glow(ctx, W / 2, GY - 160, 480, "#ffcf8a", 0.16)


# ------------------------------------------------------------------ scene backgrounds


def bg0(ctx, cam, now):
    bg_room(ctx, now)


def bg1(ctx, cam, now):
    bg_jungle(ctx, now, mound=True)
    label(now, 0.8, "MEXICO, 1500 B.C.", "THE OLMECS", x=W * 0.5, y=60, ctx=ctx)


def bg2(ctx, cam, now):
    bg_jungle(ctx, now, temple=True)
    label(now, 0.8, "THE MAYA", "A BITTER, FROTHY DRINK", x=W * 0.34, y=60, ctx=ctx)


def bg3(ctx, cam, now):
    bg_lake_city(ctx, now)
    label(now, 0.8, "THE AZTECS", "TENOCHTITLAN", x=W * 0.3, y=60, ctx=ctx)


def bg4(ctx, cam, now):
    bg_spain(ctx, now)
    label(now, 0.8, "SPAIN, 1500s", "", x=W * 0.5, y=60, ctx=ctx)


def bg5(ctx, cam, now):
    bg_workshop(ctx, now)
    swap_label(ctx, now, T.get("late", 99), ("1828", "VAN HOUTEN, NETHERLANDS"), ("1847", "FRY & SONS, ENGLAND"),
               x=W * 0.5, y=60)


def bg6(ctx, cam, now):
    bg_room(ctx, now)


# ------------------------------------------------------------------ foregrounds


def counter_table(ctx, x, w):
    rect(ctx, x - w / 2, -96, w, 14, "#6a5a52")
    rect(ctx, x - w / 2 + 14, -82, 14, 82, "#3a2e2a")
    rect(ctx, x + w / 2 - 28, -82, 14, 82, "#3a2e2a")


def fg0(ctx, cam, now):
    counter_table(ctx, 260, 260)
    mug(ctx, 220, -96, now)
    bar(ctx, 300, -110, 1.0, 1.0, -0.1)
    t = T.get("coin", 99)
    k = smooth((now - t) / 0.4)
    if k:
        for i in range(5):
            ctx.save()
            ctx.translate(250 + i * 22 - 44, -330 - 10 * math.sin(now * 3 + i))
            ctx.scale(1, 0.6)
            disc(ctx, 0, 0, 10 * k, "#5a3422")
            ctx.restore()


def fg1(ctx, cam, now):
    cacao_tree(ctx, 300, now, 1.0)
    clay_pot(ctx, -300, 0, 1.0)
    clay_pot(ctx, -380, 0, 0.7, a=1.0, col="#8a4a30")
    t = T.get("glow", 99)
    k = smooth((now - t) / 0.6)
    if k:
        glow_ = 0.35 + 0.15 * math.sin(now * 5)
        ctx.save()
        ctx.set_source_rgba(1, 0.85, 0.5, glow_ * k)
        ctx.arc(-300, -60, 70, 0, 2 * math.pi)
        ctx.fill()
        ctx.restore()


def fg2(ctx, cam, now):
    tall_cup(ctx, -20, -110, 1.0)
    tall_cup(ctx, 120, 0, 1.1, col="#9a5a3a")
    bench(ctx, 50, 260, 110, "#4a3a2a", "#5a4a36")
    if now > 1.2:
        pour(ctx, -10, -176, 118, -84, now)
    froth(ctx, 120, -84, now, smooth((now - 2.0) / 1.0))
    t = T.get("chili", 99)
    k = smooth((now - t) / 0.4)
    if k:
        chili(ctx, 200, -118, k, 0.3)
        chili(ctx, 225, -112, k, -0.2)


def fg3(ctx, cam, now):
    basket(ctx, 260, 0, fill="corn")
    basket(ctx, 360, 0, fill="tomato", col="#9a7448")
    basket(ctx, -260, 0, fill="beans", col="#b08858")
    t = T.get("pay", 99)
    flying_beans(ctx, -150, 120, -170, now, t, 6)
    flying_beans(ctx, -150, 120, -170, now, t + 2.2, 6)


def fg4(ctx, cam, now):
    t = T.get("late", 99)
    c = 1 - smooth((now - t) / 0.5)
    rect(ctx, -110, -110, 220, 14, "#6a3a22")
    rect(ctx, -96, -96, 14, 96, "#4a2a1a")
    rect(ctx, 82, -96, 14, 96, "#4a2a1a")
    mug(ctx, -40, -110, now, "#e8dcc0")
    k = smooth((now - t) / 0.5)
    if k:  # sugar bowl + cinnamon sticks
        ctx.save()
        ctx.translate(40, -110)
        ctx.scale(1, 0.6)
        disc(ctx, 0, -20, 30, "#e8e4dc", k)
        ctx.restore()
        disc(ctx, 40, -132, 20, "#ffffff", k)
        for j in range(2):
            rect(ctx, 76 + j * 10, -150, 6, 40, "#8a4a2a", k)
    if c:
        beans(ctx, 30, -116, 9, c, 30)


def fg5(ctx, cam, now):
    t = T.get("late", 99)
    c = 1 - smooth((now - t) / 0.5)
    k = smooth((now - t - 0.2) / 0.6)
    if c:
        press(ctx, 140, now, c, 1.0)
        powder_tin(ctx, 300, 0, c)
    if k:
        rect(ctx, -10, -100, 380, 14, "#5a4030", k)
        rect(ctx, 0, -86, 14, 86, "#3a2a22", k)
        rect(ctx, 346, -86, 14, 86, "#3a2a22", k)
        for j in range(4):
            bar(ctx, 60 + j * 80, -116, k, 0.8, 0.0, wrapper=(j % 2 == 0))
        b = smooth((now - t - 2.2) / 0.5)
        if b:
            bar(ctx, 180, -330 - 8 * math.sin(now * 2), b, 1.8, -0.08)
            glow_k = 0.3 * b
            ctx.save()
            ctx.set_source_rgba(1, 0.9, 0.6, glow_k)
            ctx.arc(180, -330, 110, 0, 2 * math.pi)
            ctx.fill()
            ctx.restore()
            bar(ctx, 180, -330 - 8 * math.sin(now * 2), b, 1.8, -0.08)


def fg6(ctx, cam, now):
    counter_table(ctx, 0, 300)
    mug(ctx, -60, -96, now)
    bar(ctx, 60, -110, 1.0, 1.0, 0.1)


# ------------------------------------------------------------------ cast (dress by country and era)


def kid(x, face=1):
    return Figure(x=x, face=face, shirt="#c9883a", pants="#2f4a66", scale=0.72, hair="tuft", name="Kid")


def mom(x, face=1):
    return Figure(x=x, face=face, shirt="#5a7a8a", pants="#3a3a4a", hair="bun", name="Mom")


def olmec(x, face=1, scale=1.0):
    # bare-chested farmer with a white cotton loincloth and a headband
    return Figure(x=x, face=face, belt="#e8dcc0", pants=None, band=None, hat="beret", hat_color="#e8dcc0",
                  scale=scale, name="Olmec")


def maya(x, face=1, noble=False):
    return Figure(x=x, face=face, shirt="#e8dcc0" if noble else None, band="#2f7a6a", belt="#c94a2a",
                  hat="turban", hat_color="#2f7a6a" if noble else "#c9a24a", name="Maya")


def aztec(x, face=1, cloak="#2f7a6a"):
    return Figure(x=x, face=face, shirt="#e8dcc0", vest=cloak, belt="#c94a2a", hat="beret", hat_color="#c94a2a",
                  name="Aztec")


def aztec_woman(x, face=1):
    return Figure(x=x, face=face, shirt="#e8dcc0", band="#c94a2a", skirt="#e8dcc0", apron="#2f4a66", hair="bun",
                  scale=0.95, name="Vendor")


def spaniard(x, face=1, col="#2a2228"):
    return Figure(x=x, face=face, shirt="#e8e4dc", vest=col, belt="#c9a24a", pants="#2a2228", hat="beret",
                  hat_color="#1d1a21", mustache=True, beard=True, name="Spaniard")


def lady(x, face=1):
    return Figure(x=x, face=face, shirt="#e8e4dc", skirt="#6e2420", apron=None, vest="#6e2420", hair="bun",
                  scale=0.95, name="Lady")


def chemist(x, face=1):
    return Figure(x=x, face=face, shirt="#e8e4dc", vest="#2f3a4a", pants="#2a2a3a", hat="tophat",
                  hat_color="#1d1a21", mustache=True, name="VanHouten")


def worker(x, face=1, cap="#e8e4dc"):
    return Figure(x=x, face=face, shirt="#d6cdb9", apron="#e8e4dc", pants="#3a3a44", hat="chef", hat_color=cap,
                  name="Worker")


# ------------------------------------------------------------------ scenes


def s0(D):
    T.clear()
    T["coin"] = D * 0.35
    sc, w = make3("bg0", D, 1.3, "fg0", 0.55)
    m, k = add(sc, mom(-300, 1)), add(sc, kid(40, 1))
    k.do("eat", 0.8, 1.6).feel("happy", 0.8, 2.0)
    w.pop(1.6, 2.0, "YUM!", E.sx(40), 220, 56, -0.06)
    m.feel("surprised", D * 0.2, 1.8).do("shock", D * 0.2, 1.0)
    w.pop(D * 0.22, 2.0, "BITTER?!", W * 0.28, 150, 60, 0.05, "#ffe7a0")
    k.feel("surprised", T["coin"], 2.0).look(T["coin"], 2.0, 0.6, -0.6)
    w.pop(T["coin"] + 0.2, 2.2, "MONEY?!", W * 0.7, 120, 64, -0.05, "#ffe7a0")
    m.do("think", D - 4.2, 3.4)
    w.pop(D - 3.8, 3.6, "WHERE DOES IT COME FROM?", W / 2, H - 70, 52, -0.02, "#efd9a0")
    return sc


def s1(D):
    T.clear()
    T["glow"] = D * 0.5
    sc, w = make3("bg1", D, 1.3, "fg1", 0.55)
    a = add(sc, olmec(80, 1))
    a.walk(0.4, 2.0, -120).do("point", 2.6, 1.6)
    a.turn(D * 0.45, -1).do("stir", D * 0.45, 2.4)
    b = add(sc, olmec(-200, 1, 0.75))
    b.do("wave", 1.2, 1.4)
    w.pop(2.8, 2.2, "CACAO!", E.sx(300), 140, 60, -0.05, "#ffe7a0")
    w.pop(T["glow"] + 0.4, 2.6, "TRACES IN THE POTS!", W * 0.3, H - 90, 46, 0.03)
    return sc


def s2(D):
    T.clear()
    T["chili"] = D * 0.55
    sc, w = make3("bg2", D, 1.3, "fg2", 0.55)
    a = add(sc, maya(-90, 1, noble=False))
    a.do("offer", 0.8, D * 0.45)
    b = add(sc, maya(300, -1, noble=True))
    b.feel("happy", D * 0.35, 2.0)
    w.pop(2.2, 2.2, "FROTH!", E.sx(120), 260, 56, -0.06)
    b.do("point", T["chili"], 1.6)
    w.pop(T["chili"] + 0.3, 2.2, "CHILI!", E.sx(220), 230, 58, 0.06, "#ff9a7a")
    b.feel("surprised", D - 3.0, 2.0)
    w.pop(D - 2.8, 2.6, "NO SUGAR!", W * 0.5, H - 80, 60, -0.03, "#ffe7a0")
    return sc


def s3(D):
    T.clear()
    T["pay"] = 1.6
    sc, w = make3("bg3", D, 1.3, "fg3", 0.55)
    buyer = add(sc, aztec(-190, 1))
    vend = add(sc, aztec_woman(170, -1))
    buyer.do("offer", 1.2, 1.4).talk(1.0, 1.4)
    vend.feel("happy", 2.6, 2.0).do("offer", 3.0, 1.2)
    buyer.do("offer", 3.4, 1.4)
    w.pop(2.4, 2.4, "CACAO = MONEY!", W * 0.5, 150, 58, -0.04, "#ffe7a0")
    buyer.feel("happy", D * 0.6, 2.4).do("clap", D * 0.62, 1.2)
    w.pop(D * 0.62, 2.4, "CORN? DEAL!", W * 0.68, H - 80, 50, 0.04)
    return sc


def s4(D):
    T.clear()
    T["late"] = D * 0.45
    sc, w = make3("bg4", D, 1.3, "fg4", 0.55)
    a = add(sc, spaniard(-260, 1))
    b = add(sc, lady(260, -1))
    a.do("eat", 0.8, 1.4).feel("angry", 1.0, 2.0)
    w.pop(1.4, 2.0, "TOO BITTER!", E.sx(-260), 190, 50, -0.06)
    b.walk(T["late"] - 0.8, 1.0, 180).do("offer", T["late"], 1.6)
    w.pop(T["late"] + 0.4, 2.2, "SUGAR!", E.sx(60), 170, 60, 0.05, "#ffe7a0")
    w.pop(T["late"] + 2.4, 2.0, "CINNAMON!", E.sx(120), 230, 46, -0.04)
    a.do("eat", D * 0.7, 1.4).feel("happy", D * 0.72, 2.4)
    w.pop(D - 2.6, 2.4, "MUCH BETTER!", W * 0.5, H - 80, 58, -0.03, "#efd9a0")
    return sc


def s5(D):
    T.clear()
    T["late"] = D * 0.42
    sc, w = make3("bg5", D, 1.3, "fg5", 0.55)
    a = add(sc, chemist(-150, 1))
    a.do("point", 1.2, 1.6).feel("happy", 3.0, 2.0)
    w.pop(2.0, 2.2, "COCOA POWDER!", E.sx(250), 180, 48, -0.05)
    a.walk(T["late"] - 0.9, 1.0, -680)
    b = add(sc, worker(-680, 1))
    b.walk(T["late"] + 0.1, 1.6, -170).do("raise", T["late"] + 2.4, 1.6).feel("happy", T["late"] + 2.4, 2.4)
    w.pop(T["late"] + 2.6, 2.6, "THE FIRST BAR!", W * 0.5, H - 80, 58, -0.03, "#ffe7a0")
    return sc


def s6(D):
    T.clear()
    sc, w = make3("bg6", D, 1.3, "fg6", 0.55)
    k = add(sc, kid(-240, 1))
    m = add(sc, mom(240, -1))
    k.do("point", 0.8, 1.4).talk(0.8, 1.4)
    m.feel("happy", 1.2, 2.0)
    w.pop(1.0, 2.2, "DRINK?", E.sx(-60), 200, 58, -0.06, "#ffe7a0")
    w.pop(2.4, 2.2, "OR BAR?", E.sx(60), 260, 58, 0.06, "#ffe7a0")
    k.do("jump", D - 3.6, 0.6).feel("happy", D - 3.6, 3.0)
    w.pop(D - 3.4, 3.2, "TELL ME BELOW!", W / 2, H - 70, 54, -0.02, "#efd9a0")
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
