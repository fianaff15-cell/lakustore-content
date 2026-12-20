"""LakuStore.id Reel renderer v2 (fast cut, hook on frame 0, music bed + pops).
Usage: python3 reels_v2.py <spec_name> <vo.mp3> <out.mp4>
Beats are aligned to the voiceover: speech segments are found by silence detection,
then each beat is mapped by character share and snapped to the nearest gap."""
import sys, os, re, subprocess, math, json
import numpy as np, cv2
from PIL import Image, ImageDraw
from common import ORANGE, BLUE, WHITE, CHAR, GRAY, OTINT, BTINT, font, logo

W, H, FPS, SR = 1080, 1920, 30, 44100
TEMPO = 1.06
RED = (220, 64, 52)
GREEN = (34, 160, 90)

# ---------------- audio ----------------
def sh(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)

def prep_vo(src, dst):
    # tighten gaps to <=0.14s, slight speed-up, loudness -14 LUFS
    af = "atempo=%s,loudnorm=I=-14:TP=-1.5:LRA=7" % TEMPO
    r = sh(['ffmpeg', '-v', 'error', '-y', '-i', src, '-af', af, '-ar', str(SR), '-ac', '1', dst])
    if r.returncode: raise SystemExit(r.stderr)
    import wave
    with wave.open(dst) as w: return w.getnframes() / w.getframerate()

def gaps(wav):
    r = sh(['ffmpeg', '-i', wav, '-af', 'silencedetect=n=-38dB:d=0.06', '-f', 'null', '-'])
    s = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', r.stderr)]
    e = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', r.stderr)]
    return [(a + b) / 2 for a, b in zip(s, e)]

def music_bed(dur, path, bpm=104):
    n = int((dur + 0.5) * SR); t = np.arange(n) / SR
    out = np.zeros(n, np.float32)
    beat = 60.0 / bpm
    # soft pad: two chords alternating every 2 bars (C major 7 / A minor 7)
    chords = [[261.6, 329.6, 392.0, 493.9], [220.0, 261.6, 329.6, 392.0]]
    bar = beat * 4
    for i, f in enumerate([c for c in chords]):
        pass
    for k in range(int(dur / (bar * 2)) + 2):
        ch = chords[k % 2]; t0 = k * bar * 2; i0 = int(t0 * SR); i1 = min(n, int((t0 + bar * 2) * SR))
        if i0 >= n: break
        tt = t[i0:i1] - t0
        env = np.minimum(1, tt / 0.4) * np.minimum(1, (bar * 2 - tt) / 0.4)
        for f in ch:
            out[i0:i1] += 0.05 * env * (np.sin(2 * np.pi * f * tt) + 0.3 * np.sin(2 * np.pi * 2 * f * tt))
    # kick on every beat, hat on off-beats
    for k in range(int(dur / beat) + 1):
        i0 = int(k * beat * SR); L = int(0.18 * SR)
        if i0 + L < n:
            tt = np.arange(L) / SR
            out[i0:i0 + L] += 0.5 * np.sin(2 * np.pi * (50 + 90 * np.exp(-tt * 30)) * tt) * np.exp(-tt * 18)
        j0 = int((k + 0.5) * beat * SR); L2 = int(0.05 * SR)
        if j0 + L2 < n:
            out[j0:j0 + L2] += 0.06 * np.random.randn(L2) * np.exp(-np.arange(L2) / SR * 80)
    fade = np.minimum(1, np.minimum(t / 0.3, (dur + 0.5 - t) / 0.8)).astype(np.float32)
    out *= np.clip(fade, 0, 1)
    write_wav(path, out / max(1e-6, np.abs(out).max()) * 0.9)

def pop(path):
    L = int(0.09 * SR); tt = np.arange(L) / SR
    s = np.sin(2 * np.pi * (900 - 500 * tt / 0.09) * tt) * np.exp(-tt * 45)
    write_wav(path, (s * 0.9).astype(np.float32))

def write_wav(path, x):
    import wave
    x16 = (np.clip(x, -1, 1) * 32767).astype(np.int16)
    with wave.open(path, 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(x16.tobytes())

# ---------------- drawing ----------------
def text_img(lines, maxw=940, gap=14):
    """lines: list of (text, size, color, weight). Returns RGBA tight image, centered lines."""
    rows = []
    for txt, size, col, wt in lines:
        f = font(wt, size)
        while f.getlength(txt) > maxw and size > 30:
            size -= 4; f = font(wt, size)
        bb = f.getbbox(txt)
        rows.append((txt, f, col, bb, size))
    w = max(r[1].getlength(r[0]) for r in rows) + 20
    h = sum(r[4] * 1.18 for r in rows) + gap * (len(rows) - 1) + 20
    im = Image.new('RGBA', (int(w), int(h)), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    y = 6
    for txt, f, col, bb, size in rows:
        x = (w - f.getlength(txt)) / 2
        d.text((x, y), txt, font=f, fill=col + (255,))
        y += size * 1.18 + gap
    return im

def badge(kind, d=92):
    S = 4; n = d * S
    im = Image.new('RGBA', (n, n), (0, 0, 0, 0)); g = ImageDraw.Draw(im)
    col = RED if kind == 'x' else GREEN
    g.ellipse([0, 0, n - 1, n - 1], fill=col + (255,))
    lw = int(n * 0.1)
    if kind == 'x':
        a, b = n * 0.3, n * 0.7
        g.line([(a, a), (b, b)], fill='white', width=lw); g.line([(a, b), (b, a)], fill='white', width=lw)
    else:
        g.line([(n * .27, n * .52), (n * .43, n * .68), (n * .74, n * .33)], fill='white', width=lw, joint='curve')
    return im.resize((d, d), Image.LANCZOS)

def phone_card(title, lines, accent):
    """A simple phone-notification style card."""
    w, h = 920, 170 + 96 * len(lines)
    im = Image.new('RGBA', (w + 40, h + 40), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([24, 30, w + 16, h + 36], 44, fill=(0, 0, 0, 28))
    d.rounded_rectangle([20, 20, w + 20, h + 20], 44, fill=WHITE + (255,), outline=accent + (255,), width=5)
    d.text((70, 50), title, font=font('Bold', 54), fill=accent + (255,))
    y = 140
    for ln in lines:
        d.ellipse([72, y + 26, 102, y + 56], fill=accent + (255,))
        lf = font('Bold', 68)
        while lf.getlength(ln) > w - 150: lf = font('Bold', lf.size - 4)
        d.text((130, y), ln, font=lf, fill=CHAR + (255,)); y += 96
    return im

class Beat:
    def __init__(self, items, sfx=True, bg=WHITE):
        self.items = items  # list of (img, cx, cy, t_offset)
        self.sfx = sfx; self.bg = bg

def compose(base, items, t_rel):
    frame = base.copy()
    for img, cx, cy, toff in items:
        tt = t_rel - toff
        if tt < 0: continue
        p = min(1.0, tt / 0.16)
        s = 0.86 + 0.14 * (1 - (1 - p) ** 3) + 0.05 * math.sin(min(1, tt / 0.26) * math.pi) * (1 if p >= 1 else 0)
        a = np.asarray(img, dtype=np.uint8)
        hh, ww = a.shape[:2]
        nw, nh = max(1, int(ww * s)), max(1, int(hh * s))
        a = cv2.resize(a, (nw, nh), interpolation=cv2.INTER_LINEAR)
        x0, y0 = int(cx - nw / 2), int(cy - nh / 2)
        X0, Y0, X1, Y1 = max(0, x0), max(0, y0), min(W, x0 + nw), min(H, y0 + nh)
        if X1 <= X0 or Y1 <= Y0: continue
        sub = a[Y0 - y0:Y1 - y0, X0 - x0:X1 - x0]
        al = (sub[..., 3:4].astype(np.uint16) * int(255 * p)) // 255
        roi = frame[Y0:Y1, X0:X1].astype(np.uint16)
        frame[Y0:Y1, X0:X1] = ((sub[..., :3].astype(np.uint16) * al + roi * (255 - al)) // 255).astype(np.uint8)
    return frame

def base_frame(tint=None, foot=None):
    im = Image.new('RGB', (W, H), WHITE)
    d = ImageDraw.Draw(im)
    if tint:
        d.rectangle([0, 0, W, H], fill=tint)
    if foot:
        f = font('Medium', 30); d.text(((W - f.getlength(foot)) / 2, 1560), foot, font=f, fill=GRAY)
    lg = logo(54)
    im.paste(lg, ((W - lg.width) // 2, 120), lg)
    return np.asarray(im, dtype=np.uint8).copy()


def render(spec, vo_src, out, wd='/tmp/v2work'):
    global TEMPO
    TEMPO = spec.get('tempo', 1.06)
    os.makedirs(wd, exist_ok=True)
    vo = f'{wd}/vo.wav'
    vdur = prep_vo(vo_src, vo)
    tp = TEMPO
    timeline = []
    for wt, b in spec['beats']:
        st = 0.0 if wt == 0 else max(0, wt / tp - 0.06)
        items = [(img, cx, cy, 0.0 if aw is None else max(0.0, (aw - wt) / tp)) for img, cx, cy, aw in b.items]
        timeline.append((st, Beat(items, b.sfx, b.bg)))
    t_end = vdur + 0.15
    end = spec['end']; end_len = spec.get('end_len', 2.2)
    timeline.append((t_end, Beat([(img, cx, cy, aw or 0.0) for img, cx, cy, aw in end.items], end.sfx, end.bg)))
    total = t_end + end_len
    print('vo', round(vdur, 2), 'starts', [round(s, 2) for s, _ in timeline], 'total', round(total, 2))
    foot = spec.get('foot'); bases = {}
    def get_base(tint, f):
        k = (tint or 'w', f)
        if k not in bases: bases[k] = base_frame(tint, f)
        return bases[k]
    nf = int(total * FPS)
    vid = f'{wd}/v.mp4'
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-pix_fmt', 'yuv420p', vid], stdin=subprocess.PIPE)
    for fi in range(nf):
        t = fi / FPS
        idx = max(i for i, (s, _) in enumerate(timeline) if s <= t + 1e-6)
        s, b = timeline[idx]
        f = foot if idx < len(timeline) - 1 else None
        base = get_base(b.bg if b.bg != WHITE else None, f)
        frame = compose(base, b.items, t - s if idx else max(0.2, t - s))
        p.stdin.write(frame.tobytes())
    p.stdin.close(); p.wait()
    mus = f'{wd}/m.wav'; music_bed(total, mus)
    pp = f'{wd}/pop.wav'; pop(pp)
    cuts = [s for (s, b) in timeline[1:] if b.sfx]
    inputs = ['-i', vid, '-i', vo, '-i', mus] + sum([['-i', pp] for _ in cuts], [])
    fc = '[2:a]volume=0.16[m];'; pops = ''
    for i, c in enumerate(cuts):
        ms = int(c * 1000)
        fc += f'[{3 + i}:a]adelay={ms}|{ms},volume=0.35[p{i}];'; pops += f'[p{i}]'
    fc += f'[1:a][m]{pops}amix=inputs={2 + len(cuts)}:normalize=0:duration=longest,atrim=0:{total:.3f},loudnorm=I=-14:TP=-1.5[a]'
    r = sh(['ffmpeg', '-v', 'error', '-y'] + inputs + ['-filter_complex', fc, '-map', '0:v', '-map', '[a]',
            '-c:v', 'copy', '-c:a', 'aac', '-b:a', '160k', '-ar', '44100', '-movflags', '+faststart', '-t', f'{total:.3f}', out])
    if r.returncode: raise SystemExit(r.stderr)
    return out

if __name__ == '__main__':
    import specs_v2
    render(specs_v2.SPECS[sys.argv[1]](), sys.argv[2], sys.argv[3], wd='/tmp/v2_' + sys.argv[1])
    print('done', sys.argv[3])
