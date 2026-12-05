"""python3 narrator.py <episode_dir> -> <episode_dir>/narrator.mov (1080x820, alpha, 30 fps)
Nea Lucică — the drawn presenter of Povestea Lucrurilor: an old craftsman with a flat cap, round glasses, a big white
moustache and a giant fork used as a pointer. Lip-sync from the narration loudness (nar/nXX.wav placed like build.sh:
scene offset + 0.4 s), blinks, breathing bob, points up at the scene at every scene start, waves at the start/end.
"""
import os, sys, math, wave, subprocess, random
import numpy as np
import cairo

D = os.path.abspath(sys.argv[1])
FPS, WW, HH = 30, 1080, 820
INK = (0.114, 0.102, 0.129)


def dur(f):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f],
                                capture_output=True, text=True).stdout)


scenes = sorted(f for f in os.listdir(os.path.join(D, "out")) if f.startswith("sc_") and f.endswith(".mp4"))
sdur = [dur(os.path.join(D, "out", f)) for f in scenes]
starts = np.cumsum([0] + sdur[:-1])
TOTAL = sum(sdur)
N = int(TOTAL * FPS)
env = np.zeros(N + 2)
for i, st in enumerate(starts):
    w = wave.open(os.path.join(D, "nar", f"n{i:02d}.wav"))
    sr, ch = w.getframerate(), w.getnchannels()
    a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768
    if ch > 1:
        a = a.reshape(-1, ch).mean(1)
    hop = sr // FPS
    for k in range(len(a) // hop):
        fi = int((st + 0.4) * FPS) + k
        if fi < len(env):
            env[fi] = max(env[fi], float(np.sqrt(np.mean(a[k * hop:(k + 1) * hop] ** 2))))
env = np.clip(env / (np.percentile(env[env > 0], 90) + 1e-6), 0, 1.2)
env = np.convolve(env, [0.25, 0.5, 0.25], mode="same")
rng = random.Random(7)
blinks, t = [], 1.5
while t < TOTAL:
    blinks.append(t)
    t += rng.uniform(2.4, 4.2)


def sm(x):
    x = max(0.0, min(1.0, x))
    return x * x * (3 - 2 * x)


def pulse(now, t0, d):
    """0 -> 1 -> 0 over [t0, t0+d] with eased in/out."""
    if now < t0 or now > t0 + d:
        return 0.0
    k = (now - t0) / d
    return sm(k / 0.25) * (1 - sm((k - 0.75) / 0.25))


def fill_stroke(c, col, lw=6):
    c.set_source_rgb(*col)
    c.fill_preserve()
    c.set_source_rgb(*INK)
    c.set_line_width(lw)
    c.stroke()


def hexc(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))


SKIN, SKIN_D = hexc("#f2c9a2"), hexc("#d9a57e")
CAP, CAP_D = hexc("#6b5a48"), hexc("#4e4033")
VEST, SHIRT = hexc("#3f6b55"), hexc("#f1ece2")
MUST = hexc("#f4f1ea")
NOSE = hexc("#e08a78")
FORK = hexc("#c9ced6")


def arm(c, sx, sy, ang, length=170, sleeve=SHIRT, hand=True):
    """Arm from shoulder (sx, sy) at angle ang (radians, 0 = right, -pi/2 = up). Returns hand position."""
    ex, ey = sx + math.cos(ang) * length, sy + math.sin(ang) * length
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(sx, sy)
    c.line_to(ex, ey)
    c.set_source_rgb(*INK)
    c.set_line_width(52)
    c.stroke()
    c.move_to(sx, sy)
    c.line_to(ex, ey)
    c.set_source_rgb(*sleeve)
    c.set_line_width(40)
    c.stroke()
    if hand:
        c.arc(ex, ey, 26, 0, 2 * math.pi)
        fill_stroke(c, SKIN, 5)
    return ex, ey


def draw_fork(c, x, y, ang, s=1.0):
    c.save()
    c.translate(x, y)
    c.rotate(ang + math.pi / 2)
    c.scale(s, s)
    c.rectangle(-8, -170, 16, 220)
    fill_stroke(c, FORK, 5)
    c.rectangle(-34, -200, 68, 30)
    fill_stroke(c, FORK, 5)
    for k in range(4):
        c.rectangle(-34 + k * 18.7, -290, 12, 94)
        fill_stroke(c, FORK, 4)
    c.restore()
    c.arc(x, y, 27, 0, 2 * math.pi)
    fill_stroke(c, SKIN, 5)


def frame(c, now, fi):
    c.set_operator(cairo.OPERATOR_CLEAR)
    c.paint()
    c.set_operator(cairo.OPERATOR_OVER)
    e = float(env[min(fi, len(env) - 1)])
    talking = e > 0.08
    bob = math.sin(now * 2.2) * 5 + (math.sin(now * 9) * 4 * e)
    cx, base = 520, HH + 10
    # which gesture: point up at each scene start, wave at the start and end
    pt = max((pulse(now, st + 0.15, 2.4) for st in starts), default=0)
    wave_a = max(pulse(now, 0.1, 2.6), pulse(now, TOTAL - 3.6, 3.2))
    # --- lectern (front plaque drawn later)
    # --- body
    by = base - 330 + bob * 0.4
    c.move_to(cx - 170, base)
    c.curve_to(cx - 175, by + 120, cx - 140, by, cx, by)
    c.curve_to(cx + 140, by, cx + 175, by + 120, cx + 170, base)
    c.close_path()
    fill_stroke(c, SHIRT, 7)
    # vest panels
    for sgn in (-1, 1):
        c.move_to(cx + sgn * 30, by + 10)
        c.curve_to(cx + sgn * 120, by + 20, cx + sgn * 160, by + 140, cx + sgn * 168, base)
        c.line_to(cx + sgn * 30, base)
        c.close_path()
        fill_stroke(c, VEST, 6)
    for k in range(3):
        c.arc(cx + 42, by + 90 + k * 70, 7, 0, 2 * math.pi)
        fill_stroke(c, hexc("#e0b84a"), 3)
    # left arm (viewer's left): wave
    la = math.radians(115) + (math.radians(-200) + 0.35 * math.sin(now * 10)) * wave_a
    arm(c, cx - 130, by + 60, la, 160)
    # right arm: holds the giant fork; points it up toward the scene
    ra = math.radians(60) + (math.radians(-62) - math.radians(60) + 0.06 * math.sin(now * 3)) * pt
    hx, hy = arm(c, cx + 130, by + 60, ra, 160, hand=False)
    draw_fork(c, hx, hy, -math.pi / 2 * (1 - pt) + (ra - 0.25) * pt, 0.8)
    # --- neck + head
    hy0 = by - 150 + bob
    c.rectangle(cx - 34, by - 50 + bob * 0.5, 68, 60)
    fill_stroke(c, SKIN_D, 5)
    tilt = 0.05 * math.sin(now * 1.3) + 0.08 * pt
    c.save()
    c.translate(cx, hy0)
    c.rotate(tilt)
    sq = 1 + 0.03 * e
    c.scale(1 / sq, sq)
    # ears
    for sgn in (-1, 1):
        c.arc(sgn * 128, 20, 30, 0, 2 * math.pi)
        fill_stroke(c, SKIN, 5)
    # head
    c.save()
    c.scale(1.0, 1.08)
    c.arc(0, 0, 130, 0, 2 * math.pi)
    c.restore()
    fill_stroke(c, SKIN, 7)
    # cheeks
    for sgn in (-1, 1):
        c.arc(sgn * 78, 50, 26, 0, 2 * math.pi)
        c.set_source_rgba(0.93, 0.55, 0.5, 0.35)
        c.fill()
    # cap (flat cap) with brim and a button
    c.move_to(-138, -40)
    c.curve_to(-150, -170, 130, -190, 142, -60)
    c.curve_to(60, -84, -60, -80, -138, -40)
    c.close_path()
    fill_stroke(c, CAP, 7)
    c.move_to(-60, -70)
    c.curve_to(10, -96, 120, -98, 196, -64)
    c.curve_to(150, -44, 40, -44, -40, -56)
    c.close_path()
    fill_stroke(c, CAP_D, 6)
    c.arc(0, -150, 9, 0, 2 * math.pi)
    fill_stroke(c, CAP_D, 4)
    # brows
    lift = 10 * pt + 8 * e
    for sgn in (-1, 1):
        c.move_to(sgn * 82, -28 - lift)
        c.curve_to(sgn * 60, -46 - lift, sgn * 30, -44 - lift, sgn * 18, -30 - lift)
        c.set_source_rgb(*MUST)
        c.set_line_width(16)
        c.stroke()
    # eyes behind round glasses
    blink = max((pulse(now, b, 0.18) for b in blinks), default=0)
    look_x = 6 * math.sin(now * 0.7) + 8 * pt
    look_y = -14 * pt
    for sgn in (-1, 1):
        ex = sgn * 50
        c.save()
        c.translate(ex, 4)
        c.scale(1, max(0.08, 1 - blink))
        c.arc(0, 0, 30, 0, 2 * math.pi)
        c.restore()
        fill_stroke(c, (1, 1, 1), 4)
        if blink < 0.6:
            c.arc(ex + look_x, 6 + look_y, 13, 0, 2 * math.pi)
            c.set_source_rgb(*INK)
            c.fill()
            c.arc(ex + look_x + 4, 1 + look_y, 4, 0, 2 * math.pi)
            c.set_source_rgb(1, 1, 1)
            c.fill()
        c.arc(ex, 4, 40, 0, 2 * math.pi)
        c.set_source_rgb(*INK)
        c.set_line_width(7)
        c.stroke()
    c.move_to(-10, 0)
    c.curve_to(-4, -8, 4, -8, 10, 0)
    c.set_line_width(6)
    c.stroke()
    # mouth (opens with the voice), drawn under the moustache
    mo = 6 + 46 * min(e, 1.1)
    c.save()
    c.translate(0, 98)
    c.scale(1, mo / 40)
    c.arc(0, 0, 40, 0, 2 * math.pi)
    c.restore()
    fill_stroke(c, hexc("#5a1e22"), 5)
    if mo > 20:
        c.save()
        c.translate(0, 98 + mo * 0.45)
        c.scale(1, 0.4)
        c.arc(0, 0, 22, 0, 2 * math.pi)
        c.restore()
        c.set_source_rgb(*hexc("#e0707a"))
        c.fill()
    # moustache (bounces a little when talking)
    mb = 3 * math.sin(now * 14) * e
    for sgn in (-1, 1):
        c.move_to(0, 64 + mb)
        c.curve_to(sgn * 40, 46 + mb, sgn * 104, 52 + mb, sgn * 126, 92 + mb)
        c.curve_to(sgn * 96, 84 + mb, sgn * 60, 98 + mb, 0, 84 + mb)
        c.close_path()
        fill_stroke(c, MUST, 6)
    # nose
    c.save()
    c.scale(1.0, 0.9)
    c.arc(0, 52, 30, 0, 2 * math.pi)
    c.restore()
    fill_stroke(c, NOSE, 6)
    c.restore()
    # --- name plaque
    k = sm(now / 0.6) * (1 - sm((now - 6.0) / 0.6)) + sm((now - (TOTAL - 4.0)) / 0.6)
    if k > 0.01:
        c.save()
        c.translate(cx, base - 70)
        c.rectangle(-210, -40, 420, 80)
        c.set_source_rgba(0.114, 0.086, 0.07, 0.92 * min(k, 1))
        c.fill()
        c.select_font_face("Cinzel", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
        c.set_font_size(46)
        s = "NEA LUCICĂ"
        xb, yb, tw, th, _, _ = c.text_extents(s)
        c.move_to(-tw / 2 - xb, 16)
        c.set_source_rgba(0.94, 0.85, 0.63, min(k, 1))
        c.show_text(s)
        c.restore()


surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, WW, HH)
ctx = cairo.Context(surf)
out = os.path.join(D, "narrator.mov")
p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{WW}x{HH}",
                      "-r", str(FPS), "-i", "-", "-c:v", "qtrle", "-pix_fmt", "argb", out], stdin=subprocess.PIPE)
for fi in range(N):
    frame(ctx, fi / FPS, fi)
    surf.flush()
    p.stdin.write(bytes(surf.get_data()))
    if fi in (15, 60, 200):
        surf.write_to_png(os.path.join(D, "out", f"nar_{fi}.png"))
p.stdin.close()
p.wait()
print("narrator ok", N, "frames")
