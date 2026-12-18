"""LakuStore.id Reel renderer: 1080x1920, 30fps, white background, logo colors.
Scenes are timed to the existing voiceover (audio is copied from the original mp4)."""
import os, sys, math, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from common import *

W, H, FPS = 1080, 1920, 30
COL = {'O': ORANGE, 'C': CHAR, 'B': BLUE, 'G': GRAY}
FADE = 0.42
EXIT = 0.45

def ease(p):
    p = max(0.0, min(1.0, p)); return 1 - (1 - p) ** 3

class El:
    """RGBA sprite placed at (x,y) that fades in at t0, optional dim keyframes, scene exit applied by scene."""
    def __init__(self, img, x, y, t0, rise=22, dyn=None):
        self.img = img; self.x = x; self.y = y; self.t0 = t0; self.rise = rise
        a = np.asarray(img.convert('RGBA'), dtype=np.uint8)
        self.rgb = a[..., :3].astype(np.float32); self.a = a[..., 3].astype(np.float32) / 255.0
        self.dim = []  # list of (t_from, t_to, level)
        self.h, self.w = a.shape[:2]

    def level(self, t):
        l = 1.0
        for t0, t1, lv in self.dim:
            if t >= t1: l = lv
            elif t > t0: l = 1 + (lv - 1) * (t - t0) / (t1 - t0)
        return l

def blank_bg():
    im = Image.new('RGBA', (W, H), WHITE + (255,))
    paste_circle(im, 960, 330, 330, BTINT + (255,))
    paste_circle(im, 40, 1640, 300, OTINT + (255,))
    paste_circle(im, 940, 1560, 130, BTINT + (255,))
    return np.asarray(im.convert('RGB'), dtype=np.float32)

def card_sprite(w, h, r=34, fill=BTINT, border=None, bw=3, shadow=True):
    pad = 30
    out = Image.new('RGBA', (w + 2 * pad, h + 2 * pad), (0, 0, 0, 0))
    if shadow:
        sh = Image.new('RGBA', out.size, (0, 0, 0, 0))
        ImageDraw.Draw(sh).rounded_rectangle([pad, pad + 8, pad + w, pad + h + 8], r, fill=CHAR + (34,))
        out.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
    out.alpha_composite(rrect(w, h, r, fill=fill + (255,), outline=(border + (255,)) if border else None, width=bw if border else 0), (pad, pad))
    return out, pad

# ---------------- icons ----------------
def icon(kind, d=76, bg=BLUE):
    S = 4; n = d * S
    im = Image.new('RGBA', (n, n), (0, 0, 0, 0)); g = ImageDraw.Draw(im)
    g.ellipse([0, 0, n - 1, n - 1], fill=bg + (255,))
    u = n / 76.0
    wcol = (255, 255, 255, 255)
    lw = int(6 * u)
    def P(*pts): return [(x * u, y * u) for x, y in pts]
    if kind == 'check':
        g.line(P((21, 39), (33, 51), (56, 26)), fill=wcol, width=lw, joint='curve')
    elif kind == 'x':
        g.line(P((26, 26), (50, 50)), fill=wcol, width=lw); g.line(P((50, 26), (26, 50)), fill=wcol, width=lw)
    elif kind == 'store':
        g.polygon(P((20, 32), (24, 20), (52, 20), (56, 32)), fill=wcol)
        g.rectangle([x * u for x in (22, 36, 54, 56)], fill=wcol)
        g.rectangle([x * u for x in (33, 44, 43, 56)], fill=bg + (255,))
    elif kind == 'truck':
        g.rectangle([x * u for x in (16, 26, 45, 48)], fill=wcol)
        g.polygon(P((47, 33), (57, 33), (62, 41), (62, 48), (47, 48)), fill=wcol)
        for cx in (28, 54):
            g.ellipse([x * u for x in (cx - 6, 44, cx + 6, 56)], fill=wcol, outline=bg + (255,), width=int(2.5 * u))
    elif kind == 'card':
        g.rounded_rectangle([x * u for x in (14, 24, 62, 52)], int(5 * u), fill=wcol)
        g.rectangle([x * u for x in (14, 31, 62, 37)], fill=bg + (255,))
        g.rectangle([x * u for x in (20, 43, 33, 47)], fill=bg + (255,))
    elif kind == 'receipt':
        g.polygon(P((24, 16), (52, 16), (52, 60), (46, 55), (41, 60), (36, 55), (31, 60), (24, 55)), fill=wcol)
        for yy in (26, 34, 42): g.rectangle([x * u for x in (29, yy, 47, yy + 3)], fill=bg + (255,))
    elif kind == 'tag':
        g.polygon(P((16, 16), (40, 16), (62, 38), (40, 60), (16, 38)), fill=wcol)
        g.ellipse([x * u for x in (23, 23, 31, 31)], fill=bg + (255,))
    elif kind == 'chart':
        for x0, top in ((20, 40), (34, 28), (48, 18)):
            g.rectangle([x * u for x in (x0, top, x0 + 9, 58)], fill=wcol)
    elif kind.isdigit():
        f = font('Bold', int(40 * S))
        tw = f.getlength(kind)
        g.text(((n - tw) / 2, n / 2 - 27 * S), kind, font=f, fill=CHAR + (255,))
    return im.resize((d, d), Image.LANCZOS)

def circ(kind, d=76):
    if kind == 'x': return icon('x', d, bg=ORANGE)
    if kind.isdigit():
        return icon(kind, d, bg=ORANGE)
    return icon(kind, d, bg=BLUE)

# --------------- scene builders (return list of El + exit window) ---------------
def text_sprite(lines, size, weight, color, maxw=None, lh=None, align='left', width=None):
    f = font(weight, size)
    lh = lh or int(size * 1.3)
    ws = [f.getlength(l) for l in lines]
    w = int(width or max(ws)) + 4
    im = Image.new('RGBA', (w, lh * len(lines) + 12), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for i, l in enumerate(lines):
        x = 0 if align == 'left' else (w - ws[i]) / 2
        d.text((x, i * lh), l, font=f, fill=color + (255,))
    return im

def fit(text, weight, size, maxw):
    f = font(weight, size)
    while f.getlength(text) > maxw and size > 24:
        size -= 2; f = font(weight, size)
    return size

def wrap(text, weight, size, maxw):
    return [' '.join(l_w for l_w, _ in ln) for ln in wrap_runs(parse_runs(text), font(weight, size), maxw)] or [text]
    
def hero(start, end, lines, cy=800):
    els = []; lh_list = []
    sizes = []
    for t, c, s in lines:
        s = fit(t, 'Bold', s, 940); sizes.append(s)
    total = sum(int(s * 1.28) for s in sizes) + 50
    y = cy - total // 2
    for (t, c, s), sz in zip(lines, sizes):
        spr = text_sprite([t], sz, 'Bold', COL[c], align='center', width=W)
        els.append(El(spr, 0, y, start)); y += int(sz * 1.28)
    bar = Image.new('RGBA', (130, 12), (0, 0, 0, 0)); ImageDraw.Draw(bar).rounded_rectangle([0, 0, 129, 11], 6, fill=ORANGE + (255,))
    els.append(El(bar, (W - 130) // 2, y + 18, start + 0.5, rise=0))
    return dict(els=els, start=start, end=end)

def list_scene(start, end, header, items, y0=520, hsize=58):
    els = []
    hl = wrap(header, 'Bold', hsize, 900)
    hs = text_sprite(hl, hsize, 'Bold', CHAR, lh=int(hsize * 1.3))
    els.append(El(hs, 90, y0, start))
    y = y0 + len(hl) * int(hsize * 1.3) + 6
    bar = Image.new('RGBA', (80, 10), (0, 0, 0, 0)); ImageDraw.Draw(bar).rounded_rectangle([0, 0, 79, 9], 5, fill=ORANGE + (255,))
    els.append(El(bar, 90, y, start + 0.15, rise=0)); y += 50
    f = font('Medium', 40)
    for kind, text, t in items:
        lines = wrap(text, 'Medium', 40, 900 - 150 - 30)
        h = max(124, 46 + len(lines) * 54)
        spr, pad = card_sprite(900, h, r=30, fill=WHITE, border=LINE, bw=3, shadow=True)
        d = ImageDraw.Draw(spr)
        ic = circ(kind)
        spr.alpha_composite(ic, (pad + 30, pad + (h - 76) // 2))
        ty = pad + (h - len(lines) * 54) // 2 - 3
        for i, l in enumerate(lines): d.text((pad + 144, ty + i * 54), l, font=f, fill=CHAR + (255,))
        els.append(El(spr, 90 - pad, y - pad, t))
        y += h + 26
    return dict(els=els, start=start, end=end)

def flow_scene(start, end, cards, y0=540):
    els = []; y = y0
    for i, (kind, title, sub, t, hl) in enumerate(cards):
        h = 136
        spr, pad = card_sprite(900, h, r=34, fill=BTINT if hl else WHITE, border=BLUE if hl else LINE, bw=4 if hl else 3, shadow=True)
        d = ImageDraw.Draw(spr)
        spr.alpha_composite(icon(kind, 84), (pad + 30, pad + (h - 84) // 2))
        if sub:
            d.text((pad + 142, pad + 26), title, font=font('Bold', 42), fill=CHAR + (255,))
            d.text((pad + 144, pad + 80), sub, font=font('Regular', 30), fill=GRAY + (255,))
        else:
            d.text((pad + 142, pad + 44), title, font=font('Bold', 42), fill=CHAR + (255,))
        els.append(El(spr, 90 - pad, y - pad, t))
        y += h
        if i < len(cards) - 1:
            ar = Image.new('RGBA', (60, 60), (0, 0, 0, 0)); g = ImageDraw.Draw(ar)
            g.line([(30, 10), (30, 46)], fill=BLUE + (255,), width=6); g.line([(14, 32), (30, 48), (46, 32)], fill=BLUE + (255,), width=6, joint='curve')
            els.append(El(ar, (W - 60) // 2, y + 6, t + 0.35, rise=10)); y += 72
    return dict(els=els, start=start, end=end)

def calc_scene(start, end, rows, y0=560):
    """rows: (label, value, t). first row = header style (bold), others operator rows"""
    els = []
    n = len(rows)
    w = 900; rh = 92
    # container card appears with first row
    spr, pad = card_sprite(w, 40 + rh * n + 24, r=34, fill=WHITE, border=LINE, bw=3, shadow=True)
    els.append(El(spr, 90 - pad, y0 - pad, rows[0][2]))
    y = y0 + 30
    for i, (label, value, t) in enumerate(rows):
        r = Image.new('RGBA', (w - 60, rh - 10), (0, 0, 0, 0)); d = ImageDraw.Draw(r)
        fl = font('Bold', 36)
        d.text((10, 20), label, font=fl, fill=CHAR + (255,))
        vw = fl.getlength(value); d.text((w - 60 - vw - 10, 20), value, font=fl, fill=CHAR + (255,))
        if i == 0: d.line([(0, rh - 12), (w - 60, rh - 12)], fill=LINE + (255,), width=2)
        if i > 0:
            bg = rrect(w - 60, rh - 10, 22, fill=OTINT + (255,)); bg.alpha_composite(r); r = bg
        els.append(El(r, 120, y, t)); y += rh
    return dict(els=els, start=start, end=end)

def table_scene(start, end, header, rows, t_header, y0=500):
    els = []; w = 900; rh = 74
    n = len(rows)
    spr, pad = card_sprite(w, 100 + rh * n + 28, r=34, fill=WHITE, border=LINE, bw=3, shadow=True)
    els.append(El(spr, 90 - pad, y0 - pad, t_header))
    h = Image.new('RGBA', (w - 80, 84), (0, 0, 0, 0)); d = ImageDraw.Draw(h)
    d.text((0, 12), header, font=font('Bold', 40), fill=CHAR + (255,)); d.line([(0, 78), (w - 80, 78)], fill=LINE + (255,), width=2)
    els.append(El(h, 130, y0 + 18, t_header + 0.1))
    y = y0 + 106
    for text, t in rows:
        r = Image.new('RGBA', (w - 80, rh - 6), (0, 0, 0, 0)); d = ImageDraw.Draw(r)
        d.text((0, 10), '-', font=font('Bold', 40), fill=ORANGE + (255,))
        d.text((30, 10), text, font=font('Medium', 38), fill=CHAR + (255,))
        d.line([(0, rh - 8), (w - 80, rh - 8)], fill=LINE + (255,), width=2)
        els.append(El(r, 130, y, t)); y += rh
    return dict(els=els, start=start, end=end)

def compare_scene(start, end, boxes, t_swap, y0=500):
    """boxes: [(title,color,kind,items,t_box)] first highlighted then dimmed after t_swap, second inverse"""
    els = []; y = y0
    for bi, (title, col, kind, items, tb) in enumerate(boxes):
        f = font('Medium', 34)
        lines_all = [wrap(it, 'Medium', 34, 900 - 140) for it in items]
        h = 100 + sum(max(60, len(l) * 44) + 24 for l in lines_all) + 14
        spr, pad = card_sprite(900, h, r=34, fill=WHITE, border=col, bw=4, shadow=True)
        d = ImageDraw.Draw(spr)
        d.text((pad + 40, pad + 24), title, font=font('Bold', 46), fill=col + (255,))
        yy = pad + 100
        for lines in lines_all:
            rh = max(60, len(lines) * 44)
            spr.alpha_composite(circ(kind, 56), (pad + 36, yy + (rh - 56) // 2))
            for i, l in enumerate(lines): d.text((pad + 116, yy + (rh - len(lines) * 44) // 2 + i * 44 + 2), l, font=f, fill=CHAR + (255,))
            yy += rh + 24
        el = El(spr, 90 - pad, y - pad, tb)
        els.append(el); y += h + 34
    a, b = els
    a.dim = [(t_swap - 0.3, t_swap + 0.3, 0.38)]
    b.dim = [(start, start + 0.01, 0.38), (t_swap - 0.3, t_swap + 0.3, 1.0)]
    return dict(els=els, start=start, end=end)

def cta_scene(start, text, t_text, t_btn, button='Isi form kontak di lakustore.id', sub='(link di bio)'):
    els = []
    lg = logo(130)
    els.append(El(lg, (W - lg.width) // 2, 700, start))
    lines = wrap(text, 'Bold', 62, 860)
    ts = text_sprite(lines, 62, 'Bold', CHAR, lh=82, align='center', width=W)
    els.append(El(ts, 0, 900, t_text))
    y = 900 + len(lines) * 82 + 50
    f = font('Bold', 36); bw = int(f.getlength(button)) + 110
    btn = Image.new('RGBA', (bw + 60, 200), (0, 0, 0, 0))
    sh = Image.new('RGBA', btn.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle([30, 38, 30 + bw, 38 + 100], 50, fill=ORANGE + (70,))
    btn.alpha_composite(sh.filter(ImageFilter.GaussianBlur(12)))
    btn.alpha_composite(rrect(bw, 100, 50, fill=ORANGE + (255,)), (30, 20))
    ImageDraw.Draw(btn).text((30 + 55, 20 + 24), button, font=f, fill=CHAR + (255,))
    els.append(El(btn, (W - btn.width) // 2, y - 20, t_btn))
    st = text_sprite([sub], 32, 'Regular', GRAY, align='center', width=W)
    els.append(El(st, 0, y + 138, t_btn + 0.15))
    return dict(els=els, start=start, end=None)

def number_scene(start, end, label, target, t_label, t_count0, t_count1, y0=800):
    # dynamic number rendered per frame
    sc = dict(els=[], start=start, end=end)
    lab = text_sprite([label], 40, 'Medium', CHAR, align='center', width=W)
    sc['els'].append(El(lab, 0, y0 + 150, t_label))
    sc['dyn'] = (target, t_count0, t_count1, y0, start)
    return sc

def idr(v):
    return 'Rp' + f'{int(v):,}'.replace(',', '.')

def render(day, spec, src_mp4, out_mp4, tmp_dir='/tmp/reelwork', max_t=None):
    os.makedirs(tmp_dir, exist_ok=True)
    audio = os.path.join(tmp_dir, day + '.m4a')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src_mp4, '-vn', '-c:a', 'copy', audio], check=True)
    dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', src_mp4], capture_output=True, text=True).stdout)
    nframes = int(round(dur * FPS))
    if max_t: nframes = min(nframes, int(max_t * FPS))
    bg = blank_bg()
    top_logo = El(logo(68), (W - logo(68).width) // 2, 170, 0.0, rise=0)
    scenes = spec['scenes']
    cta = [s for s in scenes if s['end'] is None]
    cta_start = cta[0]['start'] if cta else 1e9
    foot = None
    if spec.get('foot'):
        txt, tf0, tf1 = spec['foot']
        fs = text_sprite([txt], 30, 'Regular', GRAY, align='center', width=W)
        foot = (El(fs, 0, 1410, tf0, rise=0), tf1)
    vid = os.path.join(tmp_dir, day + '_v.mp4')
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', vid], stdin=subprocess.PIPE)
    def put(frame, el, t, mult, yoff=0):
        if t < el.t0: return
        p_in = ease((t - el.t0) / FADE)
        a_mult = p_in * mult * el.level(t)
        if a_mult <= 0.002: return
        y = int(el.y + el.rise * (1 - p_in)) + yoff; x = el.x
        x0, y0, x1, y1 = max(x, 0), max(y, 0), min(x + el.w, W), min(y + el.h, H)
        if x1 <= x0 or y1 <= y0: return
        sa = el.a[y0 - y:y1 - y, x0 - x:x1 - x] * a_mult
        srgb = el.rgb[y0 - y:y1 - y, x0 - x:x1 - x]
        roi = frame[y0:y1, x0:x1]
        roi *= (1 - sa[..., None]); roi += srgb * sa[..., None]
    for fi in range(nframes):
        t = fi / FPS
        frame = bg.copy()
        # persistent top logo (fades out at CTA)
        tm = 1.0
        if t > cta_start - 0.3: tm = max(0.0, 1 - (t - (cta_start - 0.3)) / 0.3)
        put(frame, top_logo, t, tm)
        if foot:
            e, tf1 = foot
            m = 1.0 if t < tf1 - 0.4 else max(0.0, (tf1 - t) / 0.4)
            put(frame, e, t, m)
        for s in scenes:
            if t < s['start'] - 0.01: continue
            m = 1.0
            if s['end'] is not None:
                if t > s['end']: continue
                ex = s['end'] - EXIT
                if t > ex: m = max(0.0, (s['end'] - t) / EXIT)
            for el in s['els']: put(frame, el, t, m)
            if 'dyn' in s:
                target, c0, c1, y0, ts = s['dyn']
                if t >= c0:
                    prog = ease((t - c0) / (c1 - c0)); v = target * prog if t < c1 else target
                    num = text_sprite([idr(v)], fit(idr(target), 'Bold', 112, 940), 'Bold', ORANGE, align='center', width=W)
                    ne = El(num, 0, y0, c0); put(frame, ne, t, m)
        p.stdin.write(np.clip(frame, 0, 255).astype(np.uint8).tobytes())
    p.stdin.close(); p.wait()
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', vid, '-i', audio, '-map', '0:v', '-map', '1:a', '-c', 'copy', '-movflags', '+faststart', out_mp4], check=True)
    return out_mp4
