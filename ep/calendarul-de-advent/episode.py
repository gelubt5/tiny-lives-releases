"""ToonEngine episode — Povestea Lucrurilor: "De unde vine calendarul de Advent?" (silueta style, 16:9).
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


# ------------------------------------------------------------------ backgrounds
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




# ------------------------------------------------------------------ props (world space, y up = negative)
def advcal(ctx, x, y, w, h, now, opened=0, fill="pic", a=1.0, doors=True):
    """Advent calendar: painted snowy village on a board, 4x6 numbered doors; `opened` doors show `fill`."""
    ctx.save()
    ctx.translate(x, y)
    rect(ctx, -w / 2 - 8, -8, w + 16, h + 16, "#5a2a26", a)
    ctx.save()
    ctx.rectangle(-w / 2, 0, w, h)
    ctx.clip()
    grad(ctx, [(0, "#2a3858"), (1, "#7a86a0")], 0, h)
    ctx.restore()
    disc(ctx, w * 0.3, h * 0.18, h * 0.06, "#f2ead0", 0.8 * a)
    r = random.Random(9)
    hx = -w / 2 + 4
    while hx < w / 2 - 20:
        hw = r.uniform(w * 0.12, w * 0.18)
        hh = r.uniform(h * 0.18, h * 0.3)
        hw = min(hw, w / 2 - hx)
        rect(ctx, hx, h - hh, hw, hh, ("#6a4a3a", "#5a5a6a", "#7a5a40")[int(hx) % 3], a)
        ctx.move_to(hx - 3, h - hh)
        ctx.line_to(hx + hw / 2, h - hh - hw * 0.55)
        ctx.line_to(hx + hw + 3, h - hh)
        ctx.close_path()
        ctx.set_source_rgba(*rgb("#e8e6e2"), a)
        ctx.fill()
        rect(ctx, hx + hw * 0.35, h - hh * 0.6, hw * 0.3, hh * 0.25, "#e8c88a", 0.8 * a)
        hx += hw + 3
    rect(ctx, -w / 2, h - 6, w, 6, "#e8e6e2", a)
    if doors:
        cols, rows = 6, 4
        dw, dh = w / cols * 0.62, h / rows * 0.5
        order = [13, 4, 20, 9, 1, 17, 22, 6, 11, 2, 15, 24, 8, 19, 3, 12, 23, 7, 16, 10, 21, 5, 18, 14]
        for k, n in enumerate(order):
            cx = -w / 2 + (k % cols + 0.5) * w / cols
            cy = (k // cols + 0.5) * h / rows * 0.86 + 4
            o = opened >= n if not isinstance(opened, float) else smooth(opened - n + 1)
            if o:
                rect(ctx, cx - dw / 2, cy - dh / 2, dw, dh, "#1e1a1a", a)
                if fill == "choc":
                    rect(ctx, cx - dw * 0.3, cy - dh * 0.3, dw * 0.6, dh * 0.6, "#5a3020", a)
                    rect(ctx, cx - dw * 0.3, cy - dh * 0.3, dw * 0.6, dh * 0.12, "#7a4a30", a)
                elif fill == "pic":
                    disc(ctx, cx, cy, dh * 0.28, "#e8c35a", a)
                # open door flap
                rect(ctx, cx + dw / 2, cy - dh / 2, dw * 0.3, dh, "#d8cfba", a)
            else:
                rect(ctx, cx - dw / 2, cy - dh / 2, dw, dh, "#d8cfba", 0.92 * a)
                text(ctx, str(n), cx, cy, dh * 0.6, "#7a1f1a", outline=None, font=SERIF, a=a, shadow=False)
    ctx.restore()


def chalk_door(ctx, x, now, erased=0):
    rect(ctx, x - 80, -320, 160, 320, "#4a3226")
    rect(ctx, x - 70, -310, 140, 310, "#5a3e2c")
    for yy in (-290, -150):
        rect(ctx, x - 58, yy, 116, 120, "#4e3626")
    disc(ctx, x + 52, -150, 6, "#c9a24a")
    ctx.set_line_width(4)
    for i in range(24):
        if i < erased:
            continue
        px = x - 52 + (i % 8) * 15
        py = -270 + (i // 8) * 40
        ctx.move_to(px, py)
        ctx.line_to(px + 3, py + 28)
        ctx.set_source_rgba(0.95, 0.94, 0.9, 0.85)
        ctx.stroke()


def frame_pic(ctx, x, y, a, col="#c9a24a"):
    if a <= 0:
        return
    rect(ctx, x - 26, y - 32, 52, 64, "#3a2a22", a)
    rect(ctx, x - 20, y - 26, 40, 52, "#d8cfba", a)
    disc(ctx, x, y - 4, 9, col, a)
    rect(ctx, x - 10, y + 8, 20, 10, "#6a4a3a", a)


def cookie(ctx, x, y, a=1.0):
    disc(ctx, x, y, 9, "#b07a3a", a)
    disc(ctx, x - 2, y - 2, 3, "#e0b070", a * 0.8)


def press(ctx, x, now):
    rect(ctx, x - 90, -230, 18, 230, "#2a2a30")
    rect(ctx, x + 72, -230, 18, 230, "#2a2a30")
    rect(ctx, x - 100, -250, 200, 26, "#34343c")
    rect(ctx, x - 90, -110, 180, 20, "#4a3a2a")
    y = -200 + 50 * (0.5 + 0.5 * math.sin(now * 2.4))
    rect(ctx, x - 70, y, 140, 30, "#45454f")
    rect(ctx, x - 6, -250, 12, y + 250, "#5a5a64")
    rect(ctx, x - 60, -124, 120, 12, "#ece4d2")


def shelf(ctx, x, n, now, fill="pic", opened=0, a=1.0):
    rect(ctx, x - 170, -190, 340, 12, "#3a2a22")
    rect(ctx, x - 170, -40, 340, 12, "#3a2a22")
    for k in range(n):
        advcal(ctx, x - 120 + (k % 3) * 120, -180 + (k // 3) * 0 - 0, 100, 76, now, opened, fill, a)


# ------------------------------------------------------------------ foregrounds
def fg_home_cal(ctx, cam, now):
    E.table(ctx, 330, 200)
    E.candle(ctx, 300, -94, now)
    advcal(ctx, 30, -390, 240, 160, now, opened=2 + smooth((now - 3.4) / 0.4), fill="choc")


def fg_chalk(ctx, cam, now):
    chalk_door(ctx, 60, now, erased=int(max(0, now - 1.5) / 1.2))


def fg_candles(ctx, cam, now):
    E.table(ctx, 0, 360, cloth="#c9b893", motif="#3f5f4a")
    for i in range(8):
        cx = -150 + i * 43
        rect(ctx, cx - 4, -124, 8, 30, "#e5dccb")
        lit = smooth((now - 1.0 - i * 0.9) / 0.3)
        if lit:
            glow(ctx, cx, -132, 40, "#ffc46b", 0.35 * lit)
            disc(ctx, cx, -130, 4, "#ffd88a", lit)


def fg_cookies(ctx, cam, now):
    E.table(ctx, 20, 320, cloth="#d9cfba", motif="#8e3a2c")
    rect(ctx, -110, -180, 260, 80, "#b89a6a")
    rect(ctx, -110, -180, 260, 6, "#d8c09a")
    eaten = int(max(0, now - 7.0) / 1.0)
    for i in range(24):
        if i < eaten:
            continue
        cookie(ctx, -96 + (i % 12) * 21, -160 + (i // 12) * 36)


def fg_print(ctx, cam, now):
    press(ctx, -120, now)
    rect(ctx, 150, -150, 8, 150, "#3a2a22")
    rect(ctx, 250, -150, 8, 150, "#3a2a22")
    d = smooth((now - (D_LATE[0])) / 0.6)
    advcal(ctx, 205, -300, 200, 140, now, opened=d * 6.0, fill="pic", doors=d > 0)


def fg_stutt(ctx, cam, now):
    rect(ctx, -60, -200, 360, 200, "#3a2a22")
    rect(ctx, -50, -190, 340, 180, "#4a3a2e")
    c = smooth((now - D_LATE[1] - 0.8) / 0.8)
    if c:
        for k in range(3):
            advcal(ctx, 0 + k * 120, -170, 96, 70, now, 0, "pic", c)
            advcal(ctx, 0 + k * 120, -88, 96, 70, now, 0, "pic", c)
    else:
        rect(ctx, 80, -100, 80, 6, "#ece4d2")


def fg_ike(ctx, cam, now):
    E.table(ctx, 60, 300, cloth="#d9cfba", motif="#3e5f7a")
    rect(ctx, -10, -270, 8, 180, "#3a2a22")
    advcal(ctx, 60, -290, 200, 130, now, opened=1 + smooth((now - 3.0) / 0.5), fill="pic")


def fg_factory(ctx, cam, now):
    rect(ctx, -500, -110, 1000, 18, "#3a3a42")
    for i in range(-480, 500, 60):
        disc(ctx, i, -92, 9, "#22222a")
    for k in range(6):
        x = ((k * 190 + now * 60) % 1140) - 570
        advcal(ctx, x, -200, 120, 84, now, 24, "choc")


def fg_home_end(ctx, cam, now):
    E.table(ctx, 330, 200)
    E.candle(ctx, 300, -94, now)
    advcal(ctx, 30, -390, 240, 160, now, opened=24 if now > 6.6 else 3 + int(now), fill="choc")


# ------------------------------------------------------------------ backgrounds
def bg_germany(ctx, cam, now):
    plaster(ctx, 0, 0, W, GY, "#5a4234", 8, 0.1)
    for i in range(0, W, 220):
        rect(ctx, i, 0, 22, GY, "#3a2a22")
    rect(ctx, 0, 0, W, 36, "#2b201d")
    window(ctx, W - 240, 110, 140, 160, "#1e2a40", "#44557a", snow=1, now=now)
    rect(ctx, 0, GY - 4, W, H - GY + 4, "#3a2a22")
    glow(ctx, W / 2, GY - 120, 480, "#ffb15e", 0.2)
    haze(ctx, GY - 60, 60, "#7a6050", 0.12)
    label(now, 0.8, "SECOLUL XIX", "GERMANIA", x=W * 0.2, y=90, ctx=ctx)


def bg_pictures(ctx, cam, now):
    plaster(ctx, 0, 0, W, GY, "#4e3c34", 6, 0.1)
    rect(ctx, 0, 0, W, 36, "#2b201d")
    rect(ctx, 0, GY - 4, W, H - GY + 4, "#3a2a22")
    for i in range(6):
        frame_pic(ctx, W * 0.22 + i * 120, 180, smooth((now - 1.4 - i * 1.1) / 0.4),
                  ("#c9a24a", "#9e3a2e", "#3e5f7a")[i % 3])
    glow(ctx, W / 2, GY - 120, 480, "#ffb15e", 0.24)


def bg_lang_home(ctx, cam, now):
    plaster(ctx, 0, 0, W, GY, "#4a3a3e", 3, 0.1)
    rect(ctx, 0, 0, W, 36, "#2b201d")
    window(ctx, 120, 120, 150, 170, "#18213a", "#3a4a72", snow=1, now=now)
    rect(ctx, 0, GY - 4, W, H - GY + 4, "#2e221e")
    glow(ctx, W / 2, GY - 120, 500, "#ffb15e", 0.2)
    label(now, 0.8, "SE SPUNE CĂ...", "GERHARD LANG", x=W * 0.72, y=90, ctx=ctx)


def bg_printshop(ctx, cam, now):
    plaster(ctx, 0, 0, W, GY, "#4a4440", 12, 0.1)
    rect(ctx, 0, 0, W, 36, "#24201e")
    for i in range(3):
        rect(ctx, 380 + i * 260, 200, 180, 4, "#2a2622")
        for k in range(4):
            rect(ctx, 390 + i * 260 + k * 42, 204, 28, 40, "#ece4d2", 0.6)
    rect(ctx, 0, GY - 4, W, H - GY + 4, "#2a2422")
    glow(ctx, W / 2, GY - 160, 520, "#ffcf8a", 0.16)
    label(now, 0.8, "MÜNCHEN", "ÎNCEPUT DE 1900", x=W * 0.2, y=90, ctx=ctx)
    label(now, D_LATE[0], "ANII 1920", "", x=W * 0.84, y=90, ctx=ctx)


def bg_stutt(ctx, cam, now):
    t = D_LATE[1]
    grad(ctx, [(0, "#3a4458"), (0.6, "#8a8f9c"), (1, "#b9b2a8")])
    gables(ctx, GY - 60, ["#6a5a5a", "#5a6268", "#7a6a58", "#606a5a"], 8)
    haze(ctx, GY - 120, 80, "#c9c2ba", 0.35)
    rect(ctx, 0, GY - 70, W, H - GY + 70, "#d8d6d2")
    rect(ctx, 0, GY - 4, W, H - GY + 4, "#bdb8b2")
    dark = 1 - smooth((now - t) / 1.0)
    if dark:
        rect(ctx, 0, 0, W, H, "#2a2a30", 0.55 * dark)
    if now > t:
        snowfall(ctx, now)
    label(now, t + 0.4, "1946", "STUTTGART · RICHARD SELLMER", x=W * 0.5, y=80, ctx=ctx)


def bg_usa(ctx, cam, now):
    plaster(ctx, 0, 0, W, GY, "#3e4a50", 5, 0.1)
    rect(ctx, 0, 0, W, 36, "#22282c")
    rect(ctx, 0, GY - 150, W, 8, "#2a3034")
    rect(ctx, 0, GY - 4, W, H - GY + 4, "#2a2422")
    glow(ctx, W / 2, GY - 140, 460, "#ffcf8a", 0.2)
    c = smooth((now - 0.6) / 0.6)
    if c:
        ctx.save()
        ctx.translate(W * 0.2, 130 + 30 * (1 - c))
        ctx.rotate(-0.04)
        rect(ctx, -160, -70, 320, 150, "#ddd3bf", c)
        text(ctx, "NEWS", 0, -46, 30, "#2a2020", outline=None, font=SERIF, a=c, shadow=False)
        rect(ctx, -130, -24, 110, 80, "#5a5550", c)
        disc(ctx, -95, 0, 12, "#2a2626", c)
        disc(ctx, -55, 10, 9, "#2a2626", c)
        for k in range(5):
            rect(ctx, 0, -18 + k * 16, 130, 5, "#7a7268", c)
        ctx.restore()
    label(now, 0.8, "1953", "SUA", x=W * 0.84, y=90, ctx=ctx)


def bg_factory(ctx, cam, now):
    grad(ctx, [(0, "#3a3036"), (1, "#5a4a44")], 0, GY)
    for i in range(0, W, 180):
        rect(ctx, i + 40, 80, 110, 160, "#6a6a74", 0.5)
        rect(ctx, i + 40, 158, 110, 4, "#3a3036")
    rect(ctx, 0, GY - 4, W, H - GY + 4, "#2a2224")
    glow(ctx, W / 2, GY - 160, 520, "#ffcf8a", 0.14)
    haze(ctx, GY - 100, 80, "#8a7a70", 0.2)
    label(now, 0.8, "1971", "CADBURY", x=W * 0.5, y=70, ctx=ctx)


D_LATE = [8.0, 6.0]


# ------------------------------------------------------------------ cast
def lang(x, face=1):
    return Figure(x=x, face=face, hat="beret", shirt="#5a4a3a", belt="#2a2020", vest="#2f4a66", mustache=True,
                  name="Lang")


def mama(x, face=1):
    return Figure(x=x, face=face, shirt="#cfc5b0", skirt="#2f4a66", apron="#d8cfba", hair="bun", scale=0.94,
                  name="Mama")


def baiat(x, face=1, shirt="#9e3a2e"):
    return Figure(x=x, face=face, shirt=shirt, belt="#2a2020", scale=0.7, name="Baiat")


def tata(x, face=1):
    return Figure(x=x, face=face, shirt="#5a4a3a", vest="#3a4a3a", belt="#2a2020", beard=True, name="Tata")


def ike(x, face=1):
    return Figure(x=x, face=face, shirt="#2a2a33", vest="#4a4a55", belt="#2a2020", hair="none", name="Ike")


def sellmer(x, face=1):
    return Figure(x=x, face=face, hat="tophat", shirt="#2a2a33", belt="#5a3a22", mustache=True, name="Sellmer")


def cofetar(x, face=1):
    return Figure(x=x, face=face, hat="chef", shirt="#e5dccb", apron="#d8cfba", belt="#5a3020", name="Cofetar")


# ------------------------------------------------------------------ scenes
def s0(D):
    sc, w = make3("bg_home", D, 1.3, "fg_home_cal", 0.6)
    a, b, c = add(sc, ion(-360)), add(sc, bunica(440, -1)), add(sc, copil(200, -1))
    c.do("raise", 1.0, 1.6)
    c.do("jump", 3.4, 0.55).feel("happy", 3.4, 2.4).talk(3.5, 0.9)
    w.pop(3.6, 2.4, "AM DESCHIS TREI!", E.sx(200) + 40, E.head_y(1.3, 0.7) - 40, 46, 0.06)
    b.do("shrug", 4.4, 1.6)
    a.do("think", 7.0, 3.0).look(7.0, 3.0, 0.3, -0.8)
    w.pop(D - 3.8, 3.6, "DE UNDE VINE CALENDARUL?", W / 2, H - 70, 60, -0.02, "#efd9a0")
    return sc


def s1(D):
    sc, w = make3("bg_germany", D, 1.3, "fg_chalk", 0.55)
    m = add(sc, mama(-300, 1))
    k = add(sc, baiat(190, -1))
    m.do("point", 0.8, 2.0)
    k.do("wave", 1.5, 2.4)
    k.do("jump", 4.6, 0.6).feel("happy", 4.6, 2.4)
    w.pop(4.8, 2.4, "ÎNCĂ O ZI!", E.sx(190) + 30, E.head_y(1.3, 0.7) - 40, 52, 0.05)
    k.do("wave", 7.0, 2.4)
    m.do("clap", 8.0, 1.4).feel("happy", 8.0, 2.0)
    return sc


def s2(D):
    sc, w = make3("bg_pictures", D, 1.3, "fg_candles", 0.55)
    t = add(sc, tata(-330, 1))
    k = add(sc, baiat(320, -1, "#3e5f7a"))
    t.do("offer", 1.0, 3.0)
    k.do("point", 3.0, 2.0)
    k.feel("surprised", D - 4.6, 2.6).do("shock", D - 4.6, 1.8).talk(D - 4.5, 0.9)
    w.pop(D - 4.4, 2.6, "FĂRĂ CIOCOLATĂ?!", E.sx(320) - 40, E.head_y(1.3, 0.7) - 40, 46, -0.05)
    t.do("laugh", D - 3.0, 1.8)
    return sc


def s3(D):
    sc, w = make3("bg_lang_home", D, 1.3, "fg_cookies", 0.6)
    m = add(sc, mama(-300, 1))
    g = add(sc, baiat(250, -1, "#6a5a3a"))
    m.do("offer", 1.2, 3.0).feel("happy", 1.2, 3.0)
    g.feel("happy", 3.6, 2.6).do("raise", 3.6, 1.6)
    w.pop(4.0, 2.4, "CÂTE UNA PE ZI!", W / 2, 330, 50, -0.04)
    g.do("eat", 7.0, 3.0)
    m.do("laugh", 9.4, 1.6)
    return sc


def s4(D):
    D_LATE[0] = D - 6.0
    sc, w = make3("bg_printshop", D, 1.3, "fg_print", 0.55)
    l = add(sc, lang(-360, 1))
    k = add(sc, baiat(420, -1))
    l.do("stir", 1.0, 3.6)
    l.walk(D_LATE[0] - 2.0, 1.6, -40).do("point", D_LATE[0], 2.0)
    k.feel("surprised", D_LATE[0] + 0.6, 2.4).do("jump", D_LATE[0] + 0.8, 0.6)
    w.pop(D_LATE[0] + 0.8, 2.4, "UȘIȚE!", E.sx(420) - 10, E.head_y(1.3, 0.7) - 40, 56, 0.05)
    l.feel("happy", D_LATE[0] + 1.0, 3.0)
    return sc


def s5(D):
    D_LATE[1] = D * 0.42
    sc, w = make3("bg_stutt", D, 1.3, "fg_stutt", 0.55)
    s = add(sc, sellmer(-330, 1))
    s.feel("sad", 0.8, D_LATE[1] - 1.0).do("shrug", 1.4, 1.8)
    w.pop(1.6, 2.6, "HÂRTIE CU PORȚIA!", W * 0.3, 260, 46, -0.04)
    s.do("raise", D_LATE[1] + 1.0, 1.8).feel("happy", D_LATE[1] + 1.0, 4.0)
    k = add(sc, copil(560, -1))
    k.walk(D_LATE[1] + 2.6, 1.6, 420).do("clap", D_LATE[1] + 4.4, 1.4).feel("happy", D_LATE[1] + 4.4, 2.6)
    w.pop(D_LATE[1] + 4.6, 2.4, "S-AU ÎNTORS!", W * 0.74, E.head_y(1.3, 0.7) - 40, 48, 0.05)
    return sc


def s6(D):
    sc, w = make3("bg_usa", D, 1.3, "fg_ike", 0.55)
    p = add(sc, ike(-200, 1))
    k1, k2 = add(sc, baiat(300, -1, "#3e5f7a")), add(sc, baiat(400, -1, "#9e3a2e"))
    p.do("point", 2.8, 2.0).feel("happy", 2.8, 3.0)
    k1.do("jump", 3.4, 0.6).feel("happy", 3.4, 3.0)
    k2.do("clap", 3.8, 1.4)
    w.pop(D - 5.4, 2.8, "S-A FĂCUT MODĂ!", W / 2, 130, 56, -0.03)
    p.do("wave", D - 4.0, 1.8)
    return sc


def s7(D):
    sc, w = make3("bg_factory", D, 1.3, "fg_factory", 0.55)
    c = add(sc, cofetar(-380, 1))
    k = add(sc, copil(380, -1))
    c.do("offer", 1.0, 2.6)
    k.feel("surprised", 2.6, 2.0).do("shock", 2.6, 1.4)
    w.pop(3.0, 2.4, "CIOCOLATĂ!", W / 2, 160, 64, -0.04, "#ffe7a0")
    k.do("eat", 6.0, 2.4).feel("happy", 6.0, 3.0)
    c.do("laugh", 7.0, 1.8)
    return sc


def s8(D):
    sc, w = make3("bg_home", D, 1.3, "fg_home_end", 0.6)
    a, b, c = add(sc, ion(-360)), add(sc, bunica(440, -1)), add(sc, copil(200, -1))
    a.feel("happy", 0.6, 5.0).do("clap", 0.8, 1.4)
    b.do("offer", 1.0, 2.6).feel("happy", 1.0, 3.0)
    c.do("eat", 2.0, 2.0)
    c.do("jump", 6.6, 0.6).feel("happy", 6.6, 3.0)
    w.pop(6.8, 3.0, "CRĂCIUN FERICIT!", W / 2, H - 70, 70, -0.03, "#efd9a0")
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
