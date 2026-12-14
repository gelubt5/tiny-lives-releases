#!/usr/bin/env python3
"""StoryFrame TOP 5 renderer (cloud version).

Usage:  python3 render.py spec.json out.mp4
Env:    ELEVENLABS_API_KEY   (required)
        SF_VOICE_ID          (optional, default: Liviu Mihai, Romanian)
        SF_WORK              (optional work/cache dir, default ./work)

Spec format = the StoryFrame TOP 5 spec (topic, hook, items[5..1], outro, ...).
Draws a bright vertical 1080x1920 video from code: ElevenLabs voice with
word timestamps, word-by-word captions, synthesized music + SFX, -14 LUFS.
"""
import base64, hashlib, json, math, os, random, subprocess, sys, tarfile, urllib.request
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H, FPS, SR = 1080, 1920, 30, 44100
HERE = os.path.dirname(os.path.abspath(__file__))
WORK = os.environ.get("SF_WORK", os.path.join(os.getcwd(), "work"))
VOICE = os.environ.get("SF_VOICE_ID", "Q1khAM9K4Mi6p5TK0ueC")  # Liviu Mihai (ro)
MODEL = "eleven_multilingual_v2"
FONT_VAR = "/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf"
EMOJI_FALLBACK = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"

# palette per segment: (top colour, bottom colour, accent)
PAL = {
    "hook": ((255, 94, 98), (255, 153, 102), (255, 230, 0)),
    5: ((0, 198, 255), (0, 114, 255), (255, 230, 0)),
    4: ((142, 84, 233), (71, 118, 230), (255, 230, 0)),
    3: ((255, 128, 8), (255, 70, 70), (255, 255, 255)),
    2: ((247, 37, 133), (114, 9, 183), (255, 230, 0)),
    1: ((255, 196, 0), (255, 102, 0), (255, 255, 255)),
    "outro": ((17, 153, 142), (56, 239, 125), (255, 230, 0)),
}
YELLOW = (255, 230, 0)
DARK = (20, 20, 35)


# ---------------------------------------------------------------- helpers
def font(size, weight=900):
    f = ImageFont.truetype(FONT_VAR, size)
    try:
        f.set_variation_by_axes([weight])
    except Exception:
        pass
    return f


def ease_out_back(x):
    x = min(max(x, 0.0), 1.0)
    c1, c3 = 1.70158, 2.70158
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2


def ease_out(x):
    x = min(max(x, 0.0), 1.0)
    return 1 - (1 - x) ** 3


def parse_marked(text):
    """'Un *uriaș* numit' -> [('Un',False),('uriaș',True),('numit',False)]"""
    out, hi = [], False
    for i, part in enumerate(text.split("*")):
        hi = i % 2 == 1
        for w in part.split():
            out.append((w, hi))
    return out


def text_block(marked, size, maxw, accent, color=(255, 255, 255), stroke=10, hl_box=True):
    """Render wrapped centred text with highlighted words. Returns RGBA image."""
    f = font(size)
    space = f.getlength(" ")
    lines, cur, curw = [], [], 0
    for w, hi in marked:
        ww = f.getlength(w)
        if cur and curw + space + ww > maxw:
            lines.append(cur); cur, curw = [], 0
        cur.append((w, hi, ww)); curw += (space if len(cur) > 1 else 0) + ww
    if cur:
        lines.append(cur)
    lh = int(size * 1.18)
    img = Image.new("RGBA", (maxw + 80, lh * len(lines) + 60), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    for li, line in enumerate(lines):
        lw = sum(x[2] for x in line) + space * (len(line) - 1)
        x = (img.width - lw) / 2
        y = 30 + li * lh
        for w, hi, ww in line:
            if hi and hl_box:
                pad = int(size * 0.14)
                d.rounded_rectangle([x - pad, y + size * 0.08, x + ww + pad, y + size * 1.12],
                                    radius=int(size * 0.2), fill=accent + (255,))
                d.text((x, y), w, font=f, fill=DARK)
            else:
                d.text((x, y), w, font=f, fill=(accent if hi else color),
                       stroke_width=stroke, stroke_fill=DARK)
            x += ww + space
    return img


def shadowed(img, off=12, blur=14, alpha=110):
    a = img.split()[-1]
    size = (img.width + 2 * blur, img.height + 2 * blur)
    m = Image.new("L", size, 0)
    m.paste(a, (blur, blur))
    m = m.filter(ImageFilter.GaussianBlur(blur)).point(lambda v: v * alpha // 255)
    sh = Image.new("RGBA", size, (0, 0, 0, 0))
    sh.putalpha(m)
    out = Image.new("RGBA", (size[0], size[1] + off), (0, 0, 0, 0))
    out.alpha_composite(sh, (0, off))
    out.alpha_composite(img, (blur, blur))
    return out


# ---------------------------------------------------------------- emoji
_TW = None


def twemoji_dir():
    global _TW
    if _TW:
        return _TW
    d = os.path.join(WORK, "twemoji")
    pkg = os.path.join(d, "package")
    if not os.path.isdir(pkg):
        os.makedirs(d, exist_ok=True)
        try:
            subprocess.run(["npm", "pack", "@twemoji/svg@15.0.0", "--silent"], cwd=d, check=True,
                           stdout=subprocess.DEVNULL)
            with tarfile.open(os.path.join(d, "twemoji-svg-15.0.0.tgz")) as t:
                t.extractall(d, filter="data")
        except Exception as e:
            print("twemoji unavailable:", e)
    _TW = pkg
    return pkg


_EMO = {}


def emoji_img(ch, size):
    key = (ch, size)
    if key in _EMO:
        return _EMO[key]
    pkg = twemoji_dir()
    cps = [f"{ord(c):x}" for c in ch]
    names = ["-".join(cps), "-".join(c for c in cps if c != "fe0f")]
    img = None
    for n in names:
        p = os.path.join(pkg, n + ".svg")
        if os.path.exists(p):
            png = os.path.join(WORK, f"emo_{n}_{size}.png")
            if not os.path.exists(png):
                subprocess.run(["rsvg-convert", "-w", str(size), "-h", str(size), p, "-o", png], check=True)
            img = Image.open(png).convert("RGBA")
            break
    if img is None:  # fallback: Noto colour bitmap, scaled
        f = ImageFont.truetype(EMOJI_FALLBACK, 109)
        tmp = Image.new("RGBA", (160, 160), (0, 0, 0, 0))
        ImageDraw.Draw(tmp).text((10, 10), ch, font=f, embedded_color=True)
        bb = tmp.getbbox() or (0, 0, 160, 160)
        img = tmp.crop(bb).resize((size, size), Image.LANCZOS)
    _EMO[key] = img
    return img


# ---------------------------------------------------------------- TTS
def tts(text, idx):
    key = os.environ.get("ELEVENLABS_API_KEY")
    h = hashlib.sha1(f"{VOICE}|{MODEL}|1.15|{text}".encode()).hexdigest()[:16]
    mp3 = os.path.join(WORK, f"tts_{h}.mp3")
    js = os.path.join(WORK, f"tts_{h}.json")
    if not os.path.exists(js):
        if not key:
            sys.exit("ELEVENLABS_API_KEY missing")
        body = json.dumps({"text": text, "model_id": MODEL,
                           "voice_settings": {"stability": 0.45, "similarity_boost": 0.8,
                                              "style": 0.35, "use_speaker_boost": True, "speed": 1.15}}).encode()
        req = urllib.request.Request(
            f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE}/with-timestamps?output_format=mp3_44100_128",
            data=body, headers={"xi-api-key": key, "Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                d = json.load(r)
        except urllib.error.HTTPError as e:
            sys.exit(f"ElevenLabs error {e.code}: {e.read().decode()[:400]}")
        open(mp3, "wb").write(base64.b64decode(d["audio_base64"]))
        json.dump(d.get("alignment") or d.get("normalized_alignment"), open(js, "w"))
    al = json.load(open(js))
    wav = subprocess.run(["ffmpeg", "-v", "error", "-i", mp3, "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"],
                         capture_output=True, check=True).stdout
    audio = np.frombuffer(wav, dtype=np.float32).copy()
    # words from char alignment
    words, cur, st, en = [], "", None, 0
    for c, s, e in zip(al["characters"], al["character_start_times_seconds"], al["character_end_times_seconds"]):
        if c.isspace():
            if cur:
                words.append((cur, st, en)); cur, st = "", None
        else:
            if st is None:
                st = s
            cur += c; en = e
    if cur:
        words.append((cur, st, en))
    return audio, words


# ---------------------------------------------------------------- audio bed
def synth_music(dur, bpm=112):
    n = int(dur * SR) + SR
    t = np.arange(n) / SR
    out = np.zeros(n, np.float32)
    beat = 60 / bpm
    chords = [(261.63, 329.63, 392.0), (196.0, 246.94, 293.66), (220.0, 261.63, 329.63), (174.61, 220.0, 261.63)]
    bar = beat * 4
    for bi in range(int(dur / bar) + 2):
        ch = chords[bi % 4]
        s0 = int(bi * bar * SR); s1 = min(n, int((bi + 1) * bar * SR))
        if s0 >= n:
            break
        tt = t[s0:s1] - t[s0]
        env = np.minimum(1, tt / 0.08) * np.exp(-tt * 0.35)
        pad = sum(np.sin(2 * np.pi * f * tt) + 0.5 * np.sin(2 * np.pi * f * 2.003 * tt) for f in ch)
        out[s0:s1] += (0.05 * env * pad).astype(np.float32)
        # bass
        out[s0:s1] += (0.12 * np.sin(2 * np.pi * ch[0] / 2 * tt) * np.minimum(1, tt / 0.02)).astype(np.float32)
        # arpeggio eighths
        for k in range(8):
            a = s0 + int(k * beat / 2 * SR)
            if a >= n:
                break
            L = min(int(0.25 * SR), n - a)
            ta = np.arange(L) / SR
            f = ch[k % 3] * 2
            out[a:a + L] += (0.045 * np.exp(-ta * 14) * (np.sin(2 * np.pi * f * ta) + 0.3 * np.sin(4 * np.pi * f * ta))).astype(np.float32)
    rng = np.random.default_rng(1)
    for k in range(int(dur / beat) + 2):
        a = int(k * beat * SR)
        if a >= n:
            break
        L = min(int(0.3 * SR), n - a); ta = np.arange(L) / SR
        kick = np.sin(2 * np.pi * (50 + 90 * np.exp(-ta * 30)) * ta) * np.exp(-ta * 11)
        out[a:a + L] += (0.35 * kick).astype(np.float32)
        h = a + int(beat / 2 * SR)
        if h < n:
            L = min(int(0.05 * SR), n - h)
            nz = rng.standard_normal(L); nz = np.diff(nz, prepend=0)
            out[h:h + L] += (0.05 * nz * np.exp(-np.arange(L) / SR * 80)).astype(np.float32)
    return out


def whoosh():
    L = int(0.45 * SR); ta = np.arange(L) / SR
    nz = np.random.default_rng(2).standard_normal(L)
    nz = np.convolve(nz, np.ones(6) / 6, mode="same")
    env = np.sin(np.pi * ta / ta[-1]) ** 2
    return (0.25 * nz * env).astype(np.float32)


def pop():
    L = int(0.18 * SR); ta = np.arange(L) / SR
    f = 700 + 900 * ta / ta[-1]
    return (0.3 * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-ta * 22)).astype(np.float32)


# ---------------------------------------------------------------- scenes
class Seg:
    pass


def gradient(c1, c2):
    y = np.linspace(0, 1, H)[:, None, None]
    a = np.array(c1)[None, None, :] * (1 - y) + np.array(c2)[None, None, :] * y
    a = np.broadcast_to(a, (H, W, 3)).astype(np.uint8)
    return Image.fromarray(a, "RGB")


def build_segments(spec):
    segs = []
    h = spec["hook"]
    s = Seg(); s.kind = "hook"; s.say = h["say"]; s.data = h; segs.append(s)
    for it in sorted(spec["items"], key=lambda x: -x["rank"]):
        s = Seg(); s.kind = it["rank"]; s.say = it["say"]; s.data = it; segs.append(s)
    o = spec["outro"]
    s = Seg(); s.kind = "outro"; s.say = o["say"]; s.data = o; segs.append(s)
    return segs


def prepare_layers(s, spec):
    c1, c2, acc = PAL[s.kind]
    s.acc = acc
    bg = gradient(c1, c2).convert("RGBA")
    # faint diagonal stripes (drawn on an overlay so the alpha blends)
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    for k in range(-H, W + H, 160):
        d.line([(k, 0), (k + H, H)], fill=(255, 255, 255, 22), width=46)
    bg.alpha_composite(ov)
    # soft vignette glow behind the centre
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(glow).ellipse([W / 2 - 520, 380, W / 2 + 520, 1060], fill=(255, 255, 255, 60))
    bg.alpha_composite(glow.filter(ImageFilter.GaussianBlur(120)))
    if isinstance(s.kind, int):
        wm = font(900).getbbox(str(s.kind))
        wmimg = Image.new("RGBA", (wm[2] + 40, wm[3] + 40), (0, 0, 0, 0))
        ImageDraw.Draw(wmimg).text((20, 0), str(s.kind), font=font(900), fill=(255, 255, 255, 34))
        bg.alpha_composite(wmimg, (W - wmimg.width + 120, H - wmimg.height - 220))
    s.bg = bg.convert("RGB")
    s.bubbles = [(random.Random(i * 7 + hash(str(s.kind)) % 100).uniform(0, W),
                  random.Random(i * 13).uniform(0, H), random.Random(i * 3).uniform(30, 90),
                  random.Random(i * 5).uniform(20, 60)) for i in range(9)]
    s.bub_sprite = {}
    D = s.data
    if s.kind == "hook":
        s.l_top = shadowed(text_block([("TOP", False), ("5", True)], 190, 900, YELLOW))
        s.l_head = shadowed(text_block(parse_marked(D["text"]), 96, 960, YELLOW))
        s.l_badge = pill(D.get("badge", ""), 58, DARK, YELLOW)
        s.emojis = D.get("emoji", [])[:3]
    elif s.kind == "outro":
        s.l_head = shadowed(text_block(parse_marked(D["text"]), 100, 960, YELLOW))
        s.l_badge = pill("Urmărește @StoryFrameRO", 52, (255, 255, 255), (230, 33, 23))
        s.l_sub = shadowed(text_block([("Scrie", False), ("în", False), ("comentarii", True)], 64, 960, YELLOW))
        s.emojis = D.get("emoji", ["👇", "💬"])[:3]
    else:
        s.l_rank = shadowed(rank_badge(s.kind, acc))
        s.l_head = shadowed(text_block(parse_marked(D["headline"]), 92, 980, YELLOW))
        s.l_stat = shadowed(stat_card(D.get("stat", ""), D.get("stat_label", ""), PAL[s.kind][1]), off=10, blur=10)
        s.emojis = D.get("emoji", [])[:3]
    s.l_prog = progress(s.kind)


def pill(text, size, bg, fg):
    f = font(size)
    w = int(f.getlength(text)) + size * 2
    h = int(size * 1.7)
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([0, 0, w - 1, h - 1], radius=h // 2, fill=bg + (255,))
    d.text((w / 2, h / 2), text, font=f, fill=fg, anchor="mm")
    return shadowed(img, off=8, blur=10)


def rank_badge(r, acc):
    f = font(250)
    txt = f"#{r}"
    tw = f.getlength(txt)
    img = Image.new("RGBA", (int(tw) + 120, 320), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.text((60, 10), txt, font=f, fill=(255, 255, 255), stroke_width=16, stroke_fill=DARK)
    return img


def stat_card(stat, label, col):
    w, h = 880, 250
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([0, 0, w - 1, h - 1], radius=48, fill=(255, 255, 255, 255))
    d.rounded_rectangle([0, 0, 26, h - 1], radius=13, fill=col + (255,))
    fs = 120
    while font(fs).getlength(stat) > w - 100 and fs > 60:
        fs -= 6
    d.text((w / 2 + 10, 95), stat, font=font(fs), fill=col, anchor="mm")
    fl = 44
    while font(fl, 700).getlength(label) > w - 80 and fl > 28:
        fl -= 2
    d.text((w / 2 + 10, 200), label, font=font(fl, 700), fill=(60, 60, 80), anchor="mm")
    return img


def progress(kind):
    img = Image.new("RGBA", (5 * 96 + 40, 110), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    f = font(46)
    for i, r in enumerate([5, 4, 3, 2, 1]):
        cx = 20 + i * 96 + 43; cy = 55
        done = isinstance(kind, int) and r > kind or kind == "outro"
        active = kind == r
        if active:
            d.ellipse([cx - 46, cy - 46, cx + 46, cy + 46], fill=YELLOW + (255,), outline=DARK, width=6)
            d.text((cx, cy), str(r), font=f, fill=DARK, anchor="mm")
        else:
            d.ellipse([cx - 36, cy - 36, cx + 36, cy + 36],
                      fill=(255, 255, 255, 230 if done else 70), outline=(255, 255, 255, 255), width=4)
            d.text((cx, cy), str(r), font=font(38),
                   fill=DARK if done else (255, 255, 255), anchor="mm")
    return img


def paste_c(frame, img, cx, cy, scale=1.0, alpha=1.0, rot=0.0):
    if scale <= 0.01 or alpha <= 0.01:
        return
    if abs(scale - 1) > 0.01:
        img = img.resize((max(1, int(img.width * scale)), max(1, int(img.height * scale))), Image.BILINEAR)
    if rot:
        img = img.rotate(rot, resample=Image.BILINEAR, expand=True)
    if alpha < 0.99:
        a = img.split()[-1].point(lambda v: int(v * alpha))
        img = img.copy(); img.putalpha(a)
    frame.alpha_composite(img, (int(cx - img.width / 2), int(cy - img.height / 2)))


def caption_layer(words, t, acc):
    """words: list of (word, st, en) local seconds; show chunk of up to 3 words."""
    if not words:
        return None
    chunks, cur = [], []
    for w in words:
        cur.append(w)
        if len(cur) == 3 or len(" ".join(x[0] for x in cur)) > 16 or w[0][-1] in ".,!?:":
            chunks.append(cur); cur = []
    if cur:
        chunks.append(cur)
    ch = None
    for c in chunks:
        if t >= c[0][1] - 0.05 and t <= c[-1][2] + 0.25:
            ch = c
    if ch is None:
        return None
    marked = [(w[0], w[1] - 0.03 <= t <= w[2] + 0.05) for w in ch]
    key = tuple(marked)
    if key not in _CAP:
        _CAP[key] = text_block(marked, 76, 1000, YELLOW, hl_box=False, stroke=9)
    return _CAP[key]


_CAP = {}


def draw_frame(s, t, frame_prev=None):
    fr = s.bg.copy().convert("RGBA")
    dur = s.dur
    # floating bubbles
    for i, (x0, y0, r, sp) in enumerate(s.bubbles):
        y = (y0 - t * sp * 3) % (H + 200) - 100
        x = x0 + 30 * math.sin(t * 0.8 + i)
        key = int(r)
        if key not in s.bub_sprite:
            b = Image.new("RGBA", (key * 2, key * 2), (0, 0, 0, 0))
            ImageDraw.Draw(b).ellipse([0, 0, key * 2 - 1, key * 2 - 1], fill=(255, 255, 255, 40))
            s.bub_sprite[key] = b
        fr.alpha_composite(s.bub_sprite[key], (int(x - key), int(y - key)))
    paste_c(fr, s.l_prog, W / 2, 150, 1.0)
    bob = math.sin(t * 3.2) * 14
    if s.kind == "hook":
        paste_c(fr, s.l_top, W / 2, 420, ease_out_back(t / 0.45))
        em = s.emojis
        for i, e in enumerate(em):
            sc = ease_out_back((t - 0.15 - 0.12 * i) / 0.4)
            xs = [W / 2 - 300, W / 2 + 300, W / 2][i] if len(em) > 1 else W / 2
            paste_c(fr, emoji_img(e, 220), xs, 690 + bob * (1 if i % 2 else -1), sc, rot=8 * math.sin(t * 2 + i))
        k = ease_out((t - 0.3) / 0.4)
        paste_c(fr, s.l_head, W / 2, 1010 + 60 * (1 - k), 1.0, k)
        paste_c(fr, s.l_badge, W / 2, 1250, ease_out_back((t - 0.7) / 0.4))
    elif s.kind == "outro":
        k = ease_out((t - 0.1) / 0.4)
        paste_c(fr, s.l_head, W / 2, 560 + 60 * (1 - k), 1.0, k)
        for i, e in enumerate(s.emojis):
            sc = ease_out_back((t - 0.3 - 0.15 * i) / 0.4)
            paste_c(fr, emoji_img(e, 230), W / 2 + (i - (len(s.emojis) - 1) / 2) * 280,
                    870 + bob * (1 if i % 2 else -1), sc)
        paste_c(fr, s.l_sub, W / 2, 1090, 1.0, ease_out((t - 0.6) / 0.4))
        pulse = 1 + 0.05 * math.sin(t * 6) if t > 1.2 else ease_out_back((t - 0.8) / 0.4)
        paste_c(fr, s.l_badge, W / 2, 1250, pulse)
    else:
        paste_c(fr, s.l_rank, W / 2, 370, ease_out_back(t / 0.4), rot=-6 * (1 - ease_out(t / 0.5)))
        em = s.emojis
        if em:
            sc = ease_out_back((t - 0.15) / 0.45)
            paste_c(fr, emoji_img(em[0], 330), W / 2, 700 + bob, sc, rot=5 * math.sin(t * 2.2))
            for i, e in enumerate(em[1:3]):
                ang = t * 1.4 + i * math.pi
                paste_c(fr, emoji_img(e, 150), W / 2 + 290 * math.cos(ang) * (1 if i == 0 else -1),
                        700 + 70 * math.sin(ang), ease_out_back((t - 0.4 - 0.1 * i) / 0.4))
        k = ease_out((t - 0.3) / 0.4)
        paste_c(fr, s.l_head, W / 2, 1000 + 70 * (1 - k), 1.0, k)
        st = s.stat_t
        paste_c(fr, s.l_stat, W / 2, 1230, ease_out_back((t - st) / 0.4))
    cap = caption_layer(s.words, t, s.acc)
    if cap is not None:
        paste_c(fr, cap, W / 2, 1470)
    # slide-in transition over previous segment's last frame
    if frame_prev is not None and t < 0.28:
        k = ease_out(t / 0.28)
        out = frame_prev.copy()
        off = int(W * (1 - k))
        out.paste(fr.crop((0, 0, W - off, H)), (off, 0))
        return out
    return fr


# ---------------------------------------------------------------- main
def main(spec_path, out_path):
    os.makedirs(WORK, exist_ok=True)
    spec = json.load(open(spec_path, encoding="utf-8"))
    segs = build_segments(spec)
    gap = 0.12
    for i, s in enumerate(segs):
        s.audio, s.words = tts(s.say, i)
        s.voice_dur = len(s.audio) / SR
        lead = 0.1
        s.lead = lead
        s.words = [(w, a + lead, b + lead) for w, a, b in s.words]
        tail = 1.4 if s.kind == "outro" else gap
        s.dur = lead + s.voice_dur + tail
        # stat reveal: when the first word containing a digit-like number word is spoken, else 1.0 s
        s.stat_t = 1.0
        if isinstance(s.kind, int) and len(s.words) > 3:
            s.stat_t = min(max(s.words[2][1], 0.8), 2.2)
        prepare_layers(s, spec)
    total = sum(s.dur for s in segs)
    print(f"segments: {[round(s.dur, 2) for s in segs]}  total {total:.1f}s")

    # ---- audio
    n = int(total * SR) + SR
    voice = np.zeros(n, np.float32); sfx = np.zeros(n, np.float32)
    duck = np.ones(n, np.float32)
    t0 = 0.0
    for s in segs:
        a = int((t0 + s.lead) * SR)
        voice[a:a + len(s.audio)] += s.audio
        d0, d1 = max(0, a - int(0.1 * SR)), min(n, a + len(s.audio) + int(0.1 * SR))
        duck[d0:d1] = 0.32
        w = whoosh(); b = int(t0 * SR); sfx[b:b + len(w)] += w[: n - b]
        if isinstance(s.kind, int):
            p = pop(); b = int((t0 + s.stat_t) * SR); sfx[b:b + len(p)] += p[: n - b]
        s.start = t0
        t0 += s.dur
    duck = np.convolve(duck, np.ones(int(0.12 * SR)) / int(0.12 * SR), mode="same").astype(np.float32)
    music = synth_music(total)[:n]
    music = music / (np.abs(music).max() + 1e-6) * 0.22
    mix = voice + music * duck + sfx * 0.6
    fade = int(1.0 * SR); end = int(total * SR)
    mix[end - fade:end] *= np.linspace(1, 0, fade)
    mix = mix[:end]
    raw = os.path.join(WORK, "mix_raw.wav")
    pcm = (np.clip(mix / max(1.0, np.abs(mix).max()), -1, 1) * 32767).astype(np.int16)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "s16le", "-ar", str(SR), "-ac", "1", "-i", "-",
                    "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", str(SR), "-ac", "2", raw],
                   input=pcm.tobytes(), check=True)

    # ---- video
    vid = os.path.join(WORK, "video_only.mp4")
    enc = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
                            "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast",
                            "-crf", "20", "-pix_fmt", "yuv420p", vid], stdin=subprocess.PIPE)
    nframes = int(round(total * FPS))
    prev_last = None
    si = 0
    for fi in range(nframes):
        t = fi / FPS
        while si < len(segs) - 1 and t >= segs[si].start + segs[si].dur:
            prev_last = last
            si += 1
        s = segs[si]
        lt = t - s.start
        fr = draw_frame(s, lt, prev_last if si > 0 else None)
        last = fr
        enc.stdin.write(fr.convert("RGB").tobytes())
        if fi % 150 == 0:
            print(f"  frame {fi}/{nframes}", flush=True)
    enc.stdin.close(); enc.wait()
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", vid, "-i", raw, "-c:v", "copy", "-c:a", "aac",
                    "-b:a", "192k", "-shortest", "-movflags", "+faststart", out_path], check=True)
    # thumbnail / check frames
    print(json.dumps({"ok": True, "out": out_path, "duration": round(total, 1)}))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
