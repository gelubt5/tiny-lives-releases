"""ToonEngine episode — Povestea Lucrurilor: "De unde vine furculița?" (silueta style, 16:9 scenes, Romanian text).
Byzantium (table fork already in use) -> Venice, 1004: a Byzantine noblewoman marries the doge's son and eats with a
golden fork -> clergy scandalised, Peter Damian calls it vanity -> 1533 Catherine de Medici takes silver forks to
France -> early 1600s Thomas Coryat brings the habit to England and is mocked -> the fork on every table.
Rendered into a vertical Romanian Short with the drawn narrator Nea Lucică (narrator.py + build_vertical.sh).
"""
import os, sys, math, random, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
TK = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, TK)
sys.path.insert(0, os.path.join(TK, "engine"))
import ep2_sarmale as E
from ep2_sarmale import *  # noqa
from silueta import Figure

_spec = importlib.util.spec_from_file_location("ep_sandvis", os.path.join(TK, "ep", "sandvisul", "episode.py"))
SV = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(SV)

HERE = os.path.dirname(os.path.abspath(__file__))
E.NAR = os.path.join(HERE, "nar")
OUT = os.path.join(HERE, "out")
T = {}


class Painted4(E.Painted):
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


def make4(back, D, zoom=1.3, props=None, vig=0.5, push=0.06, **kw):
    w = Painted4(back, props, vig, **kw)
    sc = Scene(W, H, fps=30, duration=D, world=w, ground_ratio=GR, bubbles=False)
    sc.music = False
    n = int(D / 0.4) + 1
    for i in range(n):
        sc.camera.at(i * 0.4, [Anchor(0.0)], zoom * (1 + push * i * 0.4 / D))
    return sc, w


label = SV.label


def plate_label(ctx, now, big, small, w_=600, dark=True, t=0.6, size=50):
    rect(ctx, W * 0.5 - w_ / 2, 22, w_, 104, "#1d1612" if dark else "#efe6d4", (0.9 if dark else 0.85) * smooth((now - t) / 0.5))
    if dark:
        label(now, t, big, small, x=W * 0.5, y=60, ctx=ctx, size=size)
    else:
        label(now, t, big, small, x=W * 0.5, y=60, col="#2a1a14", sub="#1d1410", ctx=ctx, size=size)


class Fig2(SV.Fig):
    """Extra headwear: veil (Byzantine bride: veil + small gold crown), hood (monk), french (Renaissance French hood),
    byz (Byzantine round cap)."""

    def _draw_head(self, ctx, now, feel, fw, talk):
        h = self.hat2
        if h not in ("veil", "hood", "french", "byz"):
            return super()._draw_head(ctx, now, feel, fw, talk)
        self.hat2 = None
        super()._draw_head(ctx, now, feel, fw, talk)
        self.hat2 = h
        ctx.save()
        ctx.translate(4, -34)
        c = rgb(self.hat2_color)
        if h == "veil":
            ctx.move_to(-30, -18)
            ctx.curve_to(-40, 10, -44, 40, -40, 70)
            ctx.line_to(-24, 66)
            ctx.curve_to(-26, 30, -18, 0, -8, -16)
            ctx.close_path()
            self._fill(ctx, rgb("#f2ece0"))
            for k in range(5):
                ctx.move_to(-22 + k * 10, -22)
                ctx.line_to(-17 + k * 10, -36)
                ctx.line_to(-12 + k * 10, -22)
                ctx.close_path()
                self._fill(ctx, rgb("#e0b84a"))
            ctx.rectangle(-24, -24, 50, 6)
            self._fill(ctx, rgb("#e0b84a"))
        elif h == "hood":
            ctx.move_to(-30, 20)
            ctx.curve_to(-40, -40, 30, -52, 34, -10)
            ctx.curve_to(20, -26, -4, -24, -14, 6)
            ctx.close_path()
            self._fill(ctx, c)
        elif h == "french":
            ctx.move_to(-28, 8)
            ctx.curve_to(-30, -40, 26, -46, 28, -14)
            ctx.curve_to(14, -24, -6, -22, -16, 6)
            ctx.close_path()
            self._fill(ctx, c)
            ctx.move_to(-26, -10)
            ctx.curve_to(-20, -34, 18, -38, 24, -18)
            ctx.set_line_width(4)
            ctx.set_source_rgb(*rgb("#e8d48a"))
            ctx.stroke()
        elif h == "byz":
            ctx.move_to(-22, -18)
            ctx.curve_to(-24, -46, 22, -48, 24, -18)
            ctx.close_path()
            self._fill(ctx, c)
            ctx.rectangle(-24, -22, 50, 6)
            self._fill(ctx, rgb("#e0b84a"))
        ctx.restore()


# ------------------------------------------------------------------ props (world space)


def fork(ctx, x, y, s=1.0, col="#e0b84a", a=1.0, rot=0.0, tines=2):
    """A table fork standing upright (tines up). y is the bottom of the handle."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(s, s)
    ctx.set_source_rgba(*rgb(col), a)
    ctx.rectangle(-3, -60, 6, 60)
    ctx.fill()
    ctx.arc(0, -4, 5, 0, 2 * math.pi)
    ctx.fill()
    span = 10 if tines == 2 else 14
    ctx.rectangle(-span - 3, -70, 2 * span + 6, 10)
    ctx.fill()
    for k in range(tines):
        tx = -span + k * (2 * span / (tines - 1))
        ctx.rectangle(tx - 2, -104, 4, 36)
        ctx.fill()
    ctx.restore()


def feast_table(ctx, x, now, w=420, gold=False):
    rect(ctx, x - w / 2, -100, w, 16, "#f0e8d4")
    rect(ctx, x - w / 2, -84, w, 22, "#d8ccb0")
    for lx in (x - w / 2 + 14, x + w / 2 - 28):
        rect(ctx, lx, -62, 14, 62, "#4a3326")
    for k in range(3):
        SV.plate(ctx, x - w / 3 + k * w / 3, -100, 1.0, 70)
    disc(ctx, x - 40, -110, 12, "#b85a3a")
    disc(ctx, x + 60, -108, 10, "#8a9a4a")
    candle(ctx, x - w / 2 + 30, -100, now)
    candle(ctx, x + w / 2 - 30, -100, now)


def byz_table(ctx, x, now):
    rect(ctx, x - 160, -100, 320, 16, "#7a2a3a")
    rect(ctx, x - 160, -100, 320, 4, "#e0b84a")
    rect(ctx, x - 146, -84, 14, 84, "#4a2a20")
    rect(ctx, x + 132, -84, 14, 84, "#4a2a20")
    SV.plate(ctx, x - 70, -100, 1.0, 70)
    SV.plate(ctx, x + 70, -100, 1.0, 70)
    disc(ctx, x + 70, -106, 10, "#b8603a")
    fork(ctx, x - 70, -104, 0.55, "#e0b84a")


def monk_desk(ctx, x, now):
    rect(ctx, x - 140, -100, 280, 16, "#5a3e28")
    rect(ctx, x - 128, -84, 16, 84, "#3a2618")
    rect(ctx, x + 112, -84, 16, 84, "#3a2618")
    rect(ctx, x - 70, -112, 140, 10, "#3a2a20")
    rect(ctx, x - 66, -116, 64, 8, "#f0e8d0")
    rect(ctx, x + 2, -116, 64, 8, "#f0e8d0")
    rect(ctx, x + 80, -140, 4, 30, "#f4f0e8")
    rect(ctx, x + 76, -108, 14, 6, "#2a2a2a")
    candle(ctx, x - 110, -100, now)


def silver_box(ctx, x, now, t_open):
    rect(ctx, x - 150, -100, 300, 16, "#6a4a30")
    rect(ctx, x - 138, -84, 14, 84, "#3a2618")
    rect(ctx, x + 124, -84, 14, 84, "#3a2618")
    rect(ctx, x - 70, -140, 140, 40, "#7a2a2a")
    rect(ctx, x - 70, -140, 140, 4, "#e0b84a")
    k = smooth((now - t_open) / 0.6)
    for j in range(5):
        fork(ctx, x - 48 + j * 24, -140, 0.5 * k + 0.001, "#d8dce4", k, tines=3)
    if k:
        glow(ctx, *_scr(x, -170), 90, "#ffffff", 0.0)


def _scr(x, y):
    return x, y


def pizza_table(ctx, x, now):
    SV.work_table(ctx, x, 300)
    SV.plate(ctx, x, -96, 1.0, 130)
    ctx.save()
    ctx.translate(x, -100)
    ctx.scale(1, 0.28)
    disc(ctx, 0, 0, 56, "#d8a050")
    disc(ctx, 0, 0, 48, "#c8402a")
    for a_ in range(6):
        disc(ctx, 26 * math.cos(a_), 26 * math.sin(a_), 7, "#f0e0a0")
    ctx.restore()
    fork(ctx, x + 100, -96, 0.6, "#c8ccd4", tines=4)


# ------------------------------------------------------------------ backgrounds (screen space)


def bg_byzantium(ctx, now):
    """Constantinople, a golden hall: mosaic gold walls, arches open onto a great dome."""
    grad(ctx, [(0, "#6a4a2a"), (1, "#8a6a3a")], 0, GY)
    ctx.set_source_rgba(*rgb("#f0d080"), 0.10)
    for j in range(0, int(GY), 26):
        for i in range(0, W, 26):
            ctx.rectangle(i + (13 if (j // 26) % 2 else 0), j, 11, 11)
    ctx.fill()
    for x in (110, W * 0.5 - 110, W - 330):
        ctx.save()
        ctx.move_to(x, 400)
        ctx.line_to(x, 210)
        ctx.arc(x + 110, 210, 110, math.pi, 2 * math.pi)
        ctx.line_to(x + 220, 400)
        ctx.close_path()
        ctx.clip()
        grad(ctx, [(0, "#9ab8c8"), (1, "#ecd4a8")], 90, 400)
        cx = W * 0.5
        ctx.arc(cx, 330, 120, math.pi, 2 * math.pi)
        ctx.set_source_rgba(*rgb("#9a8a7a"), 0.85)
        ctx.fill()
        rect(ctx, cx - 160, 330, 320, 80, "#8a7a6a", 0.85)
        for k in (-1, 1):
            rect(ctx, cx + k * 230 - 8, 190, 16, 220, "#8a7a6a", 0.75)
        SV.roofs(ctx, 380, "#7a6a62", 11 + int(x))
        ctx.restore()
        rect(ctx, x - 8, 200, 8, 210, "#e0b84a", 0.6)
        rect(ctx, x + 220, 200, 8, 210, "#e0b84a", 0.6)
    glow(ctx, W / 2, 120, 380, "#ffd88a", 0.25)
    haze(ctx, GY - 180, 100, "#e8c890", 0.18)
    rect(ctx, 0, GY - 4, W, H - GY + 4, "#4a3020")


def bg_venice(ctx, now):
    """Venice: coloured palazzi with pointed arched windows over a canal, a gondola gliding by."""
    grad(ctx, [(0, "#8ab0c8"), (0.75, "#f0dcc0"), (1, "#f0dcc0")])
    glow(ctx, W * 0.8, 110, 220, "#fff1cf", 0.4)
    # campanile in the distance
    rect(ctx, W * 0.12, 90, 50, 260, "#b07a5a", 0.6)
    ctx.move_to(W * 0.12 - 4, 90)
    ctx.line_to(W * 0.12 + 25, 40)
    ctx.line_to(W * 0.12 + 54, 90)
    ctx.close_path()
    ctx.set_source_rgba(*rgb("#7a8a6a"), 0.6)
    ctx.fill()
    haze(ctx, 300, 90, "#f0e0c8", 0.3)
    r = random.Random(14)
    x = -10
    cols = ("#d89a6a", "#c8705a", "#e8c88a", "#b8a08a", "#d8b0a0")
    while x < W + 10:
        w_ = r.uniform(170, 230)
        h_ = r.uniform(230, 300)
        base = GY - 120
        rect(ctx, x, base - h_, w_, h_, r.choice(cols), 0.97)
        rect(ctx, x, base - h_, w_, 10, "#f0e8dc", 0.9)
        for j in range(2):
            for k in range(3):
                wx = x + 22 + k * (w_ - 44) / 3
                wy = base - h_ + 40 + j * 100
                ctx.move_to(wx, wy + 60)
                ctx.line_to(wx, wy + 14)
                ctx.line_to(wx + 15, wy)
                ctx.line_to(wx + 30, wy + 14)
                ctx.line_to(wx + 30, wy + 60)
                ctx.close_path()
                ctx.set_source_rgba(*rgb("#3a2a2a"), 0.7)
                ctx.fill()
        x += w_ + 4
    # canal
    ctx.save()
    ctx.rectangle(0, GY - 120, W, 90)
    ctx.clip()
    grad(ctx, [(0, "#4a7a8a"), (1, "#2e5a6a")], GY - 120, GY - 30)
    ctx.restore()
    for k in range(10):
        yy = GY - 110 + k * 8
        rect(ctx, (k * 97 + now * 30) % W, yy, 80, 2, "#cfe4ea", 0.35)
    gx = (now * 40) % (W + 300) - 200
    ctx.move_to(gx, GY - 70)
    ctx.curve_to(gx + 40, GY - 52, gx + 160, GY - 52, gx + 200, GY - 80)
    ctx.line_to(gx + 196, GY - 66)
    ctx.curve_to(gx + 150, GY - 46, gx + 40, GY - 46, gx, GY - 70)
    ctx.set_source_rgb(*rgb("#1d1a21"))
    ctx.fill()
    rect(ctx, 0, GY - 30, W, 30, "#b8a890")
    rect(ctx, 0, GY - 4, W, H - GY + 4, "#7a6a5a")


def bg_cell(ctx, now):
    """A monastery cell: stone blocks, a round-arched window, candle light."""
    grad(ctx, [(0, "#3a3a40"), (1, "#4a4a4e")], 0, GY)
    for j in range(0, int(GY), 44):
        off = 0 if (j // 44) % 2 else 50
        for i in range(-50 + off, W, 100):
            rect(ctx, i + 2, j + 2, 96, 40, "#5a5a5e", 0.35)
    wx = W * 0.62
    ctx.save()
    ctx.move_to(wx, 330)
    ctx.line_to(wx, 190)
    ctx.arc(wx + 60, 190, 60, math.pi, 2 * math.pi)
    ctx.line_to(wx + 120, 330)
    ctx.close_path()
    ctx.clip()
    grad(ctx, [(0, "#8ab0c8"), (1, "#d8c8a8")], 120, 330)
    ridge(ctx, 320, 30, "#6a7a6a", 5)
    ctx.restore()
    glow(ctx, W * 0.35, GY - 160, 340, "#ffc46b", 0.22)
    rect(ctx, 0, GY - 4, W, H - GY + 4, "#3a3430")


def bg_chateau(ctx, now):
    """A French royal château, 1500s: pale stone, slate cone roofs, a courtyard."""
    grad(ctx, [(0, "#9ab8d0"), (0.7, "#ece0cc"), (1, "#ece0cc")])
    glow(ctx, W * 0.25, 110, 200, "#fff1cf", 0.4)
    trees(ctx, GY - 230, "#7a8a6a", 21, 70, 30, 60, 0.6)
    cx = W * 0.5
    rect(ctx, cx - 360, GY - 400, 720, 340, "#e8dcc4")
    for k in range(7):
        for j in range(2):
            rect(ctx, cx - 320 + k * 100, GY - 360 + j * 130, 40, 80, "#4a5a6a", 0.8)
    ctx.move_to(cx - 380, GY - 400)
    ctx.line_to(cx - 330, GY - 470)
    ctx.line_to(cx + 330, GY - 470)
    ctx.line_to(cx + 380, GY - 400)
    ctx.close_path()
    ctx.set_source_rgb(*rgb("#4a5260"))
    ctx.fill()
    for tx in (cx - 430, cx + 430):
        rect(ctx, tx - 60, GY - 440, 120, 380, "#e0d4bc")
        ctx.move_to(tx - 70, GY - 440)
        ctx.line_to(tx, GY - 560)
        ctx.line_to(tx + 70, GY - 440)
        ctx.close_path()
        ctx.set_source_rgb(*rgb("#4a5260"))
        ctx.fill()
        rect(ctx, tx - 16, GY - 380, 32, 70, "#4a5a6a", 0.8)
    rect(ctx, cx - 50, GY - 170, 100, 110, "#3a2a20")
    haze(ctx, GY - 200, 100, "#f0e6d4", 0.25)
    rect(ctx, 0, GY - 60, W, 60, "#c8b898")
    rect(ctx, 0, GY - 4, W, H - GY + 4, "#7a6a54")


def bg_tudor(ctx, now):
    """An English town street, early 1600s: half-timbered houses with overhanging upper floors."""
    grad(ctx, [(0, "#9aa8b8"), (0.7, "#e4dccc"), (1, "#e4dccc")])
    glow(ctx, W * 0.75, 110, 200, "#fff1cf", 0.35)
    r = random.Random(31)
    x = -10
    while x < W + 10:
        w_ = r.uniform(180, 230)
        base = GY - 60
        rect(ctx, x, base - 170, w_, 170, "#efe6d0")
        rect(ctx, x - 10, base - 330, w_ + 20, 160, "#f2ead6")
        for bx in range(0, int(w_) + 1, int(w_ / 4)):
            rect(ctx, x + bx - 4, base - 170, 8, 170, "#3a2a20")
            rect(ctx, x - 10 + bx - 4, base - 330, 8, 160, "#3a2a20")
        rect(ctx, x - 10, base - 176, w_ + 20, 10, "#3a2a20")
        rect(ctx, x - 10, base - 334, w_ + 20, 8, "#3a2a20")
        ctx.move_to(x - 20, base - 330)
        ctx.line_to(x + w_ / 2, base - 330 - 90)
        ctx.line_to(x + w_ + 20, base - 330)
        ctx.close_path()
        ctx.set_source_rgb(*rgb("#6a4a3a"))
        ctx.fill()
        rect(ctx, x + 30, base - 290, 40, 50, "#4a5a6a", 0.7)
        rect(ctx, x + w_ - 80, base - 290, 40, 50, "#4a5a6a", 0.7)
        rect(ctx, x + w_ / 2 - 20, base - 90, 40, 90, "#4a3020")
        x += w_ + 24
    rect(ctx, 0, GY - 60, W, 60, "#8a8478")
    rect(ctx, 0, GY - 4, W, H - GY + 4, "#5a564e")


# ------------------------------------------------------------------ scene backgrounds + props


def bg0(ctx, cam, now):
    SV.bg_today(ctx, now)


def bg1(ctx, cam, now):
    bg_byzantium(ctx, now)
    rect(ctx, W * 0.5 - 330, 22, 660, 104, "#1d1612", 0.9 * smooth((now - 0.8) / 0.5))
    SV.swap_label(ctx, now, T.get("swap", 99), ("EUROPA, ANUL 1000", "SE MÂNCA CU MÂNA"), ("CONSTANTINOPOL", "IMPERIUL BIZANTIN"),
                  x=W * 0.5, y=60, size=50)


def bg2(ctx, cam, now):
    bg_venice(ctx, now)
    plate_label(ctx, now, "VENEȚIA, 1004", "NUNTA CU FIUL DOGELUI", 560, dark=False)


def bg3(ctx, cam, now):
    bg_cell(ctx, now)
    plate_label(ctx, now, "PETRU DAMIAN", "CĂLUGĂR ȘI SCRIITOR", 520)


def bg4(ctx, cam, now):
    bg_chateau(ctx, now)
    plate_label(ctx, now, "FRANȚA, 1533", "CATERINA DE MEDICI", 520, dark=False)


def bg5(ctx, cam, now):
    bg_tudor(ctx, now)
    plate_label(ctx, now, "ANGLIA, ANII 1600", "THOMAS CORYAT", 560, dark=False)


def bg6(ctx, cam, now):
    SV.bg_today(ctx, now)


def fg0(ctx, cam, now):
    SV.work_table(ctx, 80, 300)
    SV.plate(ctx, 30, -96, 1.0, 100)
    SV.plate(ctx, 150, -96, 1.0, 100)
    fork(ctx, 210, -96, 0.6, "#c8ccd4", tines=4)


def fg1(ctx, cam, now):
    byz_table(ctx, 230, now)
    SV.work_table(ctx, -260, 220)
    SV.loaf(ctx, -260, -96, 0.8)


def fg2(ctx, cam, now):
    feast_table(ctx, 30, now)
    k = smooth((now - T.get("gold", 99)) / 0.4)
    if k:
        glow(ctx, 30, -150, 120, "#ffd88a", 0.5 * k)
        fork(ctx, 30, -104, 0.8, "#f0c84a", k)


def fg3(ctx, cam, now):
    monk_desk(ctx, -60, now)


def fg4(ctx, cam, now):
    silver_box(ctx, 160, now, T.get("open", 99))


def fg5(ctx, cam, now):
    SV.work_table(ctx, 0, 240)
    SV.plate(ctx, 0, -96, 1.0, 90)
    fork(ctx, 50, -96, 0.6, "#c8ccd4", tines=2)


def fg6(ctx, cam, now):
    pizza_table(ctx, 60, now)


def note_fork(ctx, now):
    """Screen-space close-up card: the golden two-tined fork."""
    k = smooth((now - T.get("card", 99)) / 0.4) * (1 - smooth((now - T.get("card_end", 99)) / 0.4))
    if not k:
        return
    cx, cy = W * 0.8, 260
    rect(ctx, cx - 120, cy - 150, 240, 300, "#f0e8d0", 0.95 * k)
    rect(ctx, cx - 120, cy - 150, 240, 300, "#000000", 0.0)
    glow(ctx, cx, cy - 20, 140, "#ffd88a", 0.5 * k)
    fork(ctx, cx, cy + 110, 2.0, "#d8a830", k)
    text(ctx, "AUR!", cx, cy + 126, 34, "#7a4a10", outline=None, font=SERIF, a=k, shadow=False)


def note_damian(ctx, now):
    k = smooth((now - T.get("write", 99)) / 0.5) * (1 - smooth((now - T.get("write_end", 99)) / 0.4))
    if not k:
        return
    cx = W * 0.3
    rect(ctx, cx - 230, 170, 460, 170, "#f0e8d0", 0.95 * k)
    for j in range(3):
        rect(ctx, cx - 200, 220 + j * 36, 400, 1, "#8a7a5a", 0.4 * k)
    text(ctx, "„O DEȘERTĂCIUNE!”", cx, 240, 40, "#3a2618", outline=None, font=SERIF, a=k, shadow=False)
    text(ctx, "— Petru Damian", cx, 300, 26, "#6a4a30", outline=None, font=SERIF, a=k, shadow=False)


# ------------------------------------------------------------------ cast


def azi(x, face=1):
    return Fig2(x=x, face=face, shirt="#3a6a8a", pants="#2a2a3a", name="Azi")


def azi2(x, face=1):
    return Fig2(x=x, face=face, shirt="#c07a3a", pants="#3a3a4a", hair="bun", name="Prietena")


def apusean(x, face=1):
    # Western European around the year 1000: simple tunic, hood
    return Fig2(x=x, face=face, shirt="#7a6a4a", belt="#3a2a1a", pants="#4a3a2a", hat2="hood",
                hat2_color="#5a4a32", beard=True, name="Apusean")


def bizantin(x, face=1):
    # Byzantine nobleman: purple-red robe with gold band, round cap
    return Fig2(x=x, face=face, shirt="#6a2a5a", band="#e0b84a", skirt="#6a2a5a", pants="#3a2a3a",
                hat2="byz", hat2_color="#6a2a5a", beard=True, name="Bizantin")


def mireasa(x, face=1):
    return Fig2(x=x, face=face, shirt="#8a2a4a", band="#e0b84a", skirt="#8a2a4a", hair="bun", hat2="veil",
                hat2_color="#f2ece0", name="Mireasa")


def mire(x, face=1):
    # Venetian nobleman: long red robe, cap
    return Fig2(x=x, face=face, shirt="#a8302a", skirt="#a8302a", pants="#2a2a2a", hat2="cap",
                hat2_color="#7a1a1a", name="Mire")


def oaspete(x, face=1, col="#3a5a6a"):
    return Fig2(x=x, face=face, shirt=col, belt="#2a2a2a", pants="#2a2a3a", hat2="cap", hat2_color="#2a2a2a",
                beard=True, name="Oaspete")


def calugar(x, face=1):
    return Fig2(x=x, face=face, shirt="#4a4a4e", skirt="#4a4a4e", pants="#3a3a3e", belt="#e8dcc0", hat2="hood",
                hat2_color="#3a3a3e", beard=True, name="Damian")


def preot(x, face=1):
    return Fig2(x=x, face=face, shirt="#2a2a30", skirt="#2a2a30", pants="#2a2a30", beard=True, name="Preot")


def caterina(x, face=1):
    return Fig2(x=x, face=face, shirt="#2a2a3a", vest="#b8a060", skirt="#2a2a3a", hair="bun", hat2="french",
                hat2_color="#1d1a21", name="Caterina")


def paj(x, face=1):
    return Fig2(x=x, face=face, shirt="#2a4a7a", pants="#b8a060", scale=0.9, name="Paj")


def coryat(x, face=1):
    # English traveller, early 1600s: doublet, ruff-white collar look via vest, tall hat
    return Fig2(x=x, face=face, shirt="#4a3a2a", vest="#e8e0d0", pants="#2a2a2a", beard=True,
                hat="tophat", hat_color="#1d1a21", name="Coryat")


def englez(x, face=1, col="#6a5a44"):
    return Fig2(x=x, face=face, shirt=col, vest="#4a3a2a", pants="#3a3a3a", hat2="cap", hat2_color="#4a3a2a",
                name="Englez")


# ------------------------------------------------------------------ scenes


def s0(D):
    T.clear()
    T["shock"] = D * 0.32
    sc, w = make4("bg0", D, 1.3, "fg0", 0.5)
    a = add(sc, azi(-260, 1))
    b = add(sc, azi2(420, -1))
    a.do("eat", 0.3, 1.2)
    b.talk(0.5, 1.2)
    a.feel("surprised", T["shock"], 2.0).do("raise", T["shock"], 1.0)
    w.pop(T["shock"] + 0.1, 2.2, "SCANDAL?!", E.sx(-260), 170, 64, -0.05, "#ffe7a0")
    a.do("think", D - 2.6, 2.4)
    w.pop(D - 2.6, 2.4, "DE UNDE VINE FURCULIȚA?", W / 2, H - 70, 46, -0.02, "#efd9a0")
    return sc


def s1(D):
    T.clear()
    T["swap"] = D * 0.48
    sc, w = make4("bg1", D, 1.3, "fg1", 0.5)
    a = add(sc, apusean(-330, 1))
    b = add(sc, bizantin(330, -1))
    a.do("eat", 0.6, 1.6).feel("happy", 0.6, 2.0)
    w.pop(0.9, T["swap"] - 1.2, "CU MÂNA!", W * 0.5, H - 80, 58, -0.03, "#ffe7a0")
    b.do("eat", T["swap"] + 0.5, 1.6).feel("happy", T["swap"] + 0.6, 2.4)
    a.feel("surprised", T["swap"] + 1.0, 2.0)
    w.pop(T["swap"] + 0.6, D - T["swap"] - 1.0, "CU FURCULIȚA!", W * 0.5, H - 80, 58, 0.03, "#ffe7a0")
    return sc


def s2(D):
    T.clear()
    T["gold"] = D * 0.55
    T["card"] = T["gold"] + 0.3
    T["card_end"] = D - 0.6
    sc, w = make4("bg2", D, 1.3, "fg2", 0.5)
    w.note = note_fork
    m = add(sc, mire(-420, 1))
    br = add(sc, mireasa(-1000, 1))
    g = add(sc, oaspete(420, -1))
    br.walk(0.4, 2.0, -250)
    m.feel("happy", 0.8, 2.0)
    br.feel("happy", 2.6, 2.0).do("raise", T["gold"] - 0.2, 1.4)
    g.feel("surprised", T["gold"] + 0.3, 2.4).do("shake", T["gold"] + 0.5, 1.2)
    w.pop(1.2, T["gold"] - 1.8, "NUNTĂ MARE!", W * 0.5, H - 80, 54, -0.03, "#ffe7a0")
    w.pop(T["gold"] + 0.2, D - T["gold"] - 0.7, "O FURCULIȚĂ DE AUR!", W * 0.42, H - 80, 52, 0.03, "#ffe7a0")
    return sc


def s3(D):
    T.clear()
    T["write"] = D * 0.5
    T["write_end"] = D - 0.6
    sc, w = make4("bg3", D, 1.3, "fg3", 0.6)
    w.note = note_damian
    p = add(sc, preot(380, -1))
    c = add(sc, calugar(-250, 1))
    p.feel("surprised", 0.4, 2.4).do("shake", 0.6, 1.4).talk(0.6, 2.0)
    w.pop(0.8, T["write"] - 1.1, "AVEM DEGETE!", W * 0.62, 190, 58, 0.04, "#ffe7a0")
    c.do("stir", T["write"] - 0.6, 2.0).do("nod", T["write"] + 1.6, 1.0)
    w.pop(T["write"] + 0.6, D - T["write"] - 1.1, "DEȘERTĂCIUNE!", W * 0.5, H - 80, 56, -0.03, "#ffe7a0")
    return sc


def s4(D):
    T.clear()
    T["open"] = D * 0.55
    sc, w = make4("bg4", D, 1.3, "fg4", 0.5)
    c = add(sc, caterina(-1000, 1))
    p = add(sc, paj(-1150, 1))
    w.pop(0.9, 2.2, "DIN ITALIA ÎN FRANȚA!", W * 0.5, H - 80, 54, -0.03, "#ffe7a0")
    c.walk(0.6, 2.6, -170)
    p.walk(0.8, 2.6, -330)
    c.feel("happy", 3.4, 2.0).do("wave", 3.4, 1.2)
    p.do("bow", T["open"] - 0.4, 1.0)
    c.do("raise", T["open"], 1.4).feel("happy", T["open"], 2.4)
    w.pop(T["open"] + 0.4, D - T["open"] - 0.9, "FURCULIȚE DE ARGINT!", W * 0.5, H - 80, 52, 0.03, "#ffe7a0")
    return sc


def s5(D):
    T.clear()
    T["laugh"] = D * 0.38
    T["win"] = D * 0.68
    sc, w = make4("bg5", D, 1.3, "fg5", 0.5)
    c = add(sc, coryat(-120, 1))
    e1 = add(sc, englez(-1000, 1))
    e2 = add(sc, englez(1000, -1, "#5a6a4a"))
    c.do("eat", 0.6, 1.8).feel("happy", 0.6, 2.2)
    e1.walk(1.0, 1.8, -380)
    e2.walk(1.2, 1.8, 330)
    e1.do("laugh", T["laugh"], 2.2).feel("happy", T["laugh"], 2.4)
    e2.do("laugh", T["laugh"] + 0.2, 2.2).feel("happy", T["laugh"], 2.4)
    w.pop(T["laugh"] + 0.1, T["win"] - T["laugh"] - 0.4, "HA-HA-HA!", W * 0.5, 200, 64, 0.04, "#ffe7a0")
    e1.do("eat", T["win"] + 0.3, 1.6)
    e2.do("nod", T["win"] + 0.5, 1.2)
    c.do("clap", T["win"] + 0.4, 1.2)
    w.pop(T["win"] + 0.3, D - T["win"] - 0.8, "TOATĂ EUROPA!", W * 0.5, H - 80, 56, -0.03, "#ffe7a0")
    return sc


def s6(D):
    T.clear()
    sc, w = make4("bg6", D, 1.3, "fg6", 0.5)
    a = add(sc, azi(-280, 1))
    b = add(sc, azi2(420, -1))
    a.do("think", 0.3, 1.6)
    b.do("raise", 0.8, 1.4)
    w.pop(0.4, D - 0.6, "CU MÂNA SAU CU FURCULIȚA?", W / 2, H - 70, 46, -0.02, "#efd9a0")
    return sc


SCENES = [s0, s1, s2, s3, s4, s5, s6]
if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    idx = [int(a) for a in sys.argv[1:] if a.isdigit()] or range(len(SCENES))
    for i in idx:
        D = E.nar_len(i) + 0.75
        sc = SCENES[i](D)
        n = int(D * 30)
        sc.render(os.path.join(OUT, f"sc_{i:02d}.mp4"), workers=2,
                  preview_png={f: os.path.join(OUT, f"p{i:02d}_{k}.png") for k, f in enumerate((45, n // 2, int(n * 0.8)))})
        print("scene", i, "ok", round(D, 2))
