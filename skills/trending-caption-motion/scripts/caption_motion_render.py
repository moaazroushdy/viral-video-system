#!/usr/bin/env python3
"""Clean motion-graphics caption renderer (trending-caption-motion style 4).

Word-by-word reveal inside 2-3 word groups on a translucent glass pill,
meaning word in emotion-arc accent, animated counter pill + progress bar.
Arabic RTL words-only (PIL/raqm shaping, direction="rtl").

Usage:
  caption_motion_render.py --input clean_master.mp4 --output final_motion.mp4
  caption_motion_render.py --input upscaled.mp4 --output final_upscaled.mp4
Input may be any 9:16 size (360x640 clean master or 1080x1920 AI upscale);
output is always 1080x1920. Audio: dialogue from input + soft pad music
(synthesized, ducked) + loudnorm -14 LUFS, matching the film package.
Groups/timings below are the Nour glass-barrier film (Whisper word times,
script spelling); edit GROUPS/COUNTERS for another film.
"""
import argparse, math, os, struct, subprocess, sys, wave
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H, FPS = 1080, 1920, 24
FONT = "/usr/share/fonts/truetype/noto/NotoSansArabic-Black.ttf"
RED = (255, 59, 48); GOLD = (255, 170, 60); TEAL = (46, 196, 182); WHITE = (255, 255, 255)
CAP_Y = 1160          # caption pill centre (60%H), block ends <=1240
CAP_SIZE = 92         # Arabic 8.5%W
CNT_Y = 310           # counter pill centre, top safe zone
POP = 0.14            # word pop seconds
PILL_IN = 0.16

# groups: (start, end, [(word, word_start, accent_color_or_None), ...]) RTL logical order
GROUPS = [
 (0.05, 1.20, [("بتخسر", 0.10, RED), ("العميل", 0.62, None)]),
 (1.20, 3.05, [("عشان", 1.20, None), ("بتتكلم", 1.58, RED), ("قبل ما تسمع؟", 2.12, None)]),
 (4.30, 5.15, [("مش", 4.30, None), ("فاضي!", 4.48, RED)]),
 (5.94, 8.15, [("الرغي", 5.94, None), ("بيبني", 6.80, None), ("حاجز", 7.16, RED)]),
 (9.84, 11.84, [("أول مهارة:", 9.84, GOLD), ("اسأل", 11.00, None), ("واسمع", 11.44, None)]),
 (11.84, 12.80, [("وجع", 11.84, GOLD), ("العميل", 12.10, None)]),
 (12.80, 14.46, [("أنا بجد", 12.80, None), ("تعبت", 13.40, None), ("من المشكلة", 13.72, GOLD)]),
 (14.46, 16.16, [("ومش لاقي", 14.46, None), ("حل", 15.12, GOLD)]),
 (16.16, 18.38, [("تاني مهارة:", 16.16, GOLD), ("بيع", 17.50, None), ("النتيجة", 17.70, GOLD)]),
 (18.38, 19.60, [("مش", 18.38, None), ("المواصفات!", 18.54, GOLD)]),
 (20.90, 23.30, [("تالت مهارة:", 20.90, GOLD), ("ورّيه", 22.64, None), ("الدليل", 22.86, GOLD)]),
 (23.30, 25.08, [("قدام عينه", 23.30, None), ("قبل الوعد", 24.02, GOLD)]),
 (25.08, 27.38, [("العقل بيشوف", 25.08, None), ("الدليل", 26.52, GOLD)]),
 (27.38, 28.80, [("فيفتح", 27.38, None), ("قلبه", 27.92, GOLD)]),
 (31.18, 33.54, [("بس", 31.18, None), ("غالي!", 32.36, RED)]),
 (33.54, 35.45, [("رابع مهارة:", 33.54, TEAL), ("ما تجادلش!", 34.70, TEAL)]),
 (35.60, 38.14, [("قارن السعر", 35.60, None), ("بتكلفة المشكلة", 36.58, TEAL)]),
 (38.14, 40.10, [("الحاجز", 38.14, None), ("هيتكسر", 38.70, TEAL)]),
 (41.04, 43.76, [("خامس مهارة:", 41.04, TEAL), ("اقفل", 42.56, None), ("باختيار بسيط", 42.86, None)]),
 (43.76, 45.54, [("بدون", 43.76, None), ("ضغط!", 44.06, TEAL)]),
 (45.54, 47.60, [("البيع مش", 45.54, None), ("إقناع بالقوة", 46.40, None)]),
 (47.78, 50.00, [("البيع فهم", 47.78, GOLD), ("وترتيب صح", 48.84, None)]),
]
# counters: (start, label, percent, accent)
COUNTERS = [
 (0.0, "ثقة العميل", 10, RED),
 (10.0, "اكتشاف الألم", 40, GOLD),
 (20.0, "إثبات الدليل", 70, GOLD),
 (30.0, "حل الاعتراض", 90, TEAL),
 (40.0, "تم الإغلاق", 100, TEAL),
]
QUESTION = (45.5, 50.0, [("أنهي مهارة", None), ("بتنقصك؟", GOLD)])
AR_DIGITS = str.maketrans("0123456789", "٠١٢٣٤٥٦٧٨٩")

def ease_out_back(x):
    c = 1.70158
    return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2

def ease_out(x):
    return 1 - (1 - x) ** 3

def word_sprite(text, size, color, alpha=255):
    f = ImageFont.truetype(FONT, size)
    d0 = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    b = d0.textbbox((0, 0), text, font=f, direction="rtl", language="ar")
    pad = 14
    img = Image.new("RGBA", (b[2] - b[0] + pad * 2, b[3] - b[1] + pad * 2), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.text((pad - b[0], pad - b[1]), text, font=f, fill=color + (alpha,),
           direction="rtl", language="ar")
    return img

class Group:
    """Pre-rendered word sprites + fixed RTL layout inside a glass pill."""
    def __init__(self, words, size=CAP_SIZE):
        self.words = words
        while size > 56:
            self.sprites = []
            for text, _, accent in words:
                self.sprites.append({
                    "dim": word_sprite(text, size, WHITE, 115),
                    "on": word_sprite(text, size, accent or WHITE, 255),
                })
            self.gap = int(size * 0.30)
            self.tw = sum(s["on"].width for s in self.sprites) + self.gap * (len(words) - 1)
            if self.tw <= 760:
                break
            size -= 6
        self.size = size
        self.th = max(s["on"].height for s in self.sprites)
        # x positions: first logical word rightmost
        self.xs = []
        x = (W + self.tw) // 2
        for s in self.sprites:
            x -= s["on"].width
            self.xs.append(x)
            x -= self.gap
        pad_x, pad_y = int(size * 0.42), int(size * 0.20)
        self.pill_w, self.pill_h = self.tw + pad_x * 2, self.th + pad_y * 2
        self.pill = self._make_pill(self.pill_w, self.pill_h)

    @staticmethod
    def _make_pill(w, h):
        img = Image.new("RGBA", (w + 40, h + 40), (0, 0, 0, 0))
        shadow = Image.new("RGBA", img.size, (0, 0, 0, 0))
        ImageDraw.Draw(shadow).rounded_rectangle(
            [20, 26, 20 + w, 26 + h], radius=h // 2, fill=(0, 0, 0, 110))
        img.alpha_composite(shadow.filter(ImageFilter.GaussianBlur(12)))
        d = ImageDraw.Draw(img)
        d.rounded_rectangle([20, 20, 20 + w, 20 + h], radius=h // 2,
                            fill=(10, 12, 20, 118), outline=(255, 255, 255, 34), width=2)
        return img

    def draw(self, frame, t, start, y_center=CAP_Y):
        p = min(1.0, max(0.0, (t - start) / PILL_IN))
        scale = 0.96 + 0.04 * ease_out(p)
        pill = self.pill
        if scale < 0.999:
            pill = pill.resize((int(pill.width * scale), int(pill.height * scale)),
                               Image.LANCZOS)
        if p < 1:
            a = pill.split()[3].point(lambda v: int(v * p))
            pill = pill.copy(); pill.putalpha(a)
        frame.alpha_composite(pill, ((W - pill.width) // 2, y_center - pill.height // 2))
        for (text, ws, accent), spr, x in zip(self.words, self.sprites, self.xs):
            if t < ws:
                s = spr["dim"]; dy = 0
            else:
                q = min(1.0, (t - ws) / POP)
                sc = 1.10 - 0.10 * ease_out_back(q) if q < 1 else 1.0
                dy = int(16 * (1 - ease_out(q)))
                s = spr["on"]
                if sc != 1.0:
                    s = s.resize((int(s.width * sc), int(s.height * sc)), Image.LANCZOS)
                    x = x - (s.width - spr["on"].width) // 2
                if q < 1:
                    a = s.split()[3].point(lambda v: int(v * (0.35 + 0.65 * q)))
                    s = s.copy(); s.putalpha(a)
            frame.alpha_composite(s, (x, y_center - s.height // 2 + dy))

def counter_frame(t):
    """Animated counter pill + progress bar as RGBA overlay (full frame)."""
    idx = max(i for i, c in enumerate(COUNTERS) if t >= c[0])
    start, label, pct, accent = COUNTERS[idx]
    prev = COUNTERS[idx - 1][2] if idx else 0
    q = ease_out(min(1.0, (t - start) / 1.1)) if idx else 1.0
    shown = round(prev + (pct - prev) * q)
    pop = 1.08 - 0.08 * ease_out_back(min(1.0, (t - start) / 0.16)) if idx else 1.0
    text = f"{label}: {str(shown).translate(AR_DIGITS)}٪"
    spr = word_sprite(text, 58, WHITE)
    # accent percent: redraw percent token over the left side (RTL end)
    pct_spr = word_sprite(f"{str(shown).translate(AR_DIGITS)}٪", 58, accent)
    pad_x, pad_y = 34, 14
    pw, ph = spr.width + pad_x * 2, spr.height + pad_y * 2
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    pill = Group._make_pill(pw, ph)
    if pop != 1.0:
        pill = pill.resize((int(pill.width * pop), int(pill.height * pop)), Image.LANCZOS)
    layer.alpha_composite(pill, ((W - pill.width) // 2, CNT_Y - pill.height // 2))
    tx = (W - spr.width) // 2
    layer.alpha_composite(spr, (tx, CNT_Y - spr.height // 2))
    layer.alpha_composite(pct_spr, (tx, CNT_Y - pct_spr.height // 2))
    # progress bar
    bw, bh, by = 620, 10, CNT_Y + ph // 2 + 26
    d = ImageDraw.Draw(layer)
    d.rounded_rectangle([(W - bw) // 2, by, (W + bw) // 2, by + bh], radius=5,
                        fill=(255, 255, 255, 46))
    fill_w = int(bw * (prev + (pct - prev) * q) / 100)
    if fill_w > bh:
        d.rounded_rectangle([(W - bw) // 2, by, (W - bw) // 2 + fill_w, by + bh],
                            radius=5, fill=accent + (235,))
    return layer

def make_music(path, dur=50.0):
    sr = 48000
    chords = [(220, 261.6, 329.6), (174.6, 220, 261.6), (196, 246.9, 293.7), (164.8, 196, 246.9)]
    with wave.open(path, "wb") as wf:
        wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(sr)
        frames = bytearray()
        for n in range(int(sr * dur)):
            t = n / sr; ch = chords[int(t // 5) % 4]
            env = min(1, t / 1.5) * min(1, (dur - t) / 2)
            v = sum(math.sin(2 * math.pi * f * t) for f in ch) / 3
            v += 0.3 * math.sin(2 * math.pi * ch[0] * 2 * t)
            frames += struct.pack("<h", int(32767 * 0.05 * env * v))
        wf.writeframes(bytes(frames))

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", required=True)
    ap.add_argument("--output", required=True)
    ap.add_argument("--duration", type=float, default=50.0)
    args = ap.parse_args()
    dur = args.duration
    groups = [(s, e, Group([(w, ws, a) for w, ws, a in words])) for s, e, words in GROUPS]
    question = Group([(w, QUESTION[0], a) for w, a in QUESTION[2]], size=80)

    dec = subprocess.Popen(
        ["ffmpeg", "-v", "error", "-i", args.input,
         "-vf", f"scale={W}:{H}:flags=lanczos,setsar=1,fps={FPS}",
         "-f", "rawvideo", "-pix_fmt", "rgba", "-"],
        stdout=subprocess.PIPE)
    music = os.path.join(os.path.dirname(os.path.abspath(args.output)), "work_motion_music.wav")
    make_music(music, dur)
    enc = subprocess.Popen(
        ["ffmpeg", "-y", "-v", "error",
         "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
         "-i", args.input, "-i", music,
         "-filter_complex",
         "[1:a]atrim=0:%g[dlg];[2:a]volume=0.5[mus];"
         "[dlg][mus]amix=inputs=2:duration=first:dropout_transition=0,"
         "volume=enable='between(t,8.3,9.7)':volume=0,"
         "loudnorm=I=-14:TP=-1.5:LRA=11[a]" % dur,
         "-map", "0:v", "-map", "[a]", "-t", str(dur),
         "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", "-preset", "medium",
         "-c:a", "aac", "-b:a", "160k", args.output],
        stdin=subprocess.PIPE)
    frame_bytes = W * H * 4
    n = 0
    while True:
        raw = dec.stdout.read(frame_bytes)
        if len(raw) < frame_bytes:
            break
        t = n / FPS
        frame = Image.frombytes("RGBA", (W, H), raw)
        frame.alpha_composite(counter_frame(t), (0, 0))
        for s, e, g in groups:
            if s <= t < e:
                g.draw(frame, t, s)
                break
        if QUESTION[0] <= t < QUESTION[1]:
            question.draw(frame, t, QUESTION[0], y_center=470)
        enc.stdin.write(frame.tobytes())
        n += 1
    dec.wait(); enc.stdin.close(); enc.wait()
    print(f"rendered {n} frames -> {args.output}")
    if enc.returncode != 0:
        sys.exit(enc.returncode)

if __name__ == "__main__":
    main()
