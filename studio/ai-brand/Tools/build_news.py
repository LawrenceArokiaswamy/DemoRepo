"""AI-news Short builder (9:16, 1080x1920, 30 fps). 0 credits.

usage: build_news.py <Raw/<slug> dir> [--preview]      (--preview: 540x960, quick look)

Reads <dir>/script.json (beats: say + shot) and Brand Kit/brand.json, then:
  1. voice    one TTS clip per beat (Kokoro placeholder; later: the owner's cloned voice), joined with short gaps
  2. timings  Whisper word timestamps, mapped back onto the script words
  3. frames   presenter shots (placeholder: still photo with push-ins; later: Higgsfield clone clips)
              and motion-graphic cards (headline, stat, compare, flow, list), badge, progress bar
  4. captions ASS, 1-3 word chunks, active word in the brand colour (Bible E.1 position/safe area)
  5. audio    whoosh/pop SFX on cuts + a synthesised pad bed, mixed with engine/tools/mix.sh (-14 LUFS)
  6. export   Exports/<slug>.mp4 (master, git-ignored) + .srt
Run with the brand venv: /home/user/tools/brand-venv/bin/python (HF_HUB_DISABLE_XET=1 on first run).
"""
import hashlib, json, math, os, re, subprocess, sys
from multiprocessing import Pool
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
BRAND_DIR = os.path.join(HERE, '..', 'Brand Kit')
REPO = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
MIX = os.path.join(REPO, 'studio', 'engine', 'tools', 'mix.sh')
FPS, SR = 30, 24000
GAP, TRANS = 0.22, 6           # silence between beats (s); transition length (frames)

SRC = sys.argv[1].rstrip('/'); PREVIEW = '--preview' in sys.argv
W, H = (540, 960) if PREVIEW else (1080, 1920); K = W / 1080
S = json.load(open(os.path.join(SRC, 'script.json')))
B = json.load(open(os.path.join(BRAND_DIR, 'brand.json')))
BUILD = os.path.join(SRC, 'build'); os.makedirs(BUILD, exist_ok=True)
OUT_DIR = os.path.join(HERE, '..', 'Exports'); os.makedirs(OUT_DIR, exist_ok=True)

def rgb(h): h = h.lstrip('#'); return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
ACC, ACCD, TXT, MUT = rgb(B['accent']), rgb(B['accent_dark']), rgb(B['text']), rgb(B['muted'])
_fc = {}
def font(kind, px):
    k = (kind, int(px * K))
    if k not in _fc: _fc[k] = ImageFont.truetype(B['font_' + kind], max(8, int(px * K)))
    return _fc[k]
def ease(t): t = min(1, max(0, t)); return 1 - (1 - t) ** 3
def ffprobe_dur(p): return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p], capture_output=True, text=True).stdout)

# ---------- 1. voice ----------
def build_voice():
    import soundfile as sf
    pipe = None; clips = []
    for b in S['beats']:
        key = hashlib.md5((b['say'] + B['placeholder_voice'] + str(B['voice_speed'])).encode()).hexdigest()[:10]
        p = os.path.join(BUILD, f'tts_{key}.wav')
        if not os.path.exists(p):
            if pipe is None:
                from kokoro import KPipeline; pipe = KPipeline(lang_code='a')
            a = np.concatenate([x[2] for x in pipe(b['say'], voice=B['placeholder_voice'], speed=B['voice_speed'])])
            sf.write(p, a, SR)
        a, _ = sf.read(p); nz = np.where(np.abs(a) > 0.01)[0]       # trim edge silence
        clips.append(a[max(0, nz[0] - 240):nz[-1] + 480])
    out, t, spans = [], 0.0, []
    for i, a in enumerate(clips):
        spans.append((t, t + len(a) / SR)); out.append(a); t += len(a) / SR
        g = GAP + (0.12 if i == 1 else 0); out.append(np.zeros(int(g * SR))); t += g
    sf.write(os.path.join(BUILD, 'voice.wav'), np.concatenate(out), SR)
    return spans, t

# ---------- 2. word timings ----------
def word_timings(spans):
    from faster_whisper import WhisperModel
    m = WhisperModel('base.en', device='cpu', compute_type='int8')
    segs, _ = m.transcribe(os.path.join(BUILD, 'voice.wav'), word_timestamps=True)
    ww = [(w.start, w.end) for s in segs for w in s.words]
    words = []
    for (a, b), beat in zip(spans, S['beats']):
        sw = beat['say'].split(); inside = [(s, e) for s, e in ww if a - 0.05 <= (s + e) / 2 <= b + 0.05]
        if len(inside) == len(sw):
            words += [{'w': w, 's': s, 'e': e} for w, (s, e) in zip(sw, inside)]
        else:                                                      # fallback: spread by length
            lo = inside[0][0] if inside else a; hi = inside[-1][1] if inside else b
            L = [len(re.sub(r'\W', '', w)) + 1 for w in sw]; t = lo
            for w, l in zip(sw, L): d = (hi - lo) * l / sum(L); words.append({'w': w, 's': t, 'e': t + d}); t += d
    return words

# ---------- 3. frames ----------
PRES = None; PRES_BLUR = None
def load_presenter():
    global PRES, PRES_BLUR
    im = Image.open(os.path.join(REPO, S['presenter'])).convert('RGB')
    s = max(W * 1.2 / im.width, H * 1.2 / im.height)            # 20% headroom for push-ins
    PRES = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
    bl = PRES.resize((W, H)).filter(ImageFilter.GaussianBlur(28 * K))
    PRES_BLUR = Image.blend(bl, Image.new('RGB', (W, H), rgb(B['bg_top'])), 0.72)

def crop_zoom(img, z, cx=0.5, cy=0.42):
    w, h = W / z * (img.width / (W * 1.2)), H / z * (img.height / (H * 1.2))
    x0 = min(max(0, cx * img.width - w / 2), img.width - w); y0 = min(max(0, cy * img.height - h / 2), img.height - h)
    return img.resize((W, H), Image.BILINEAR, box=(x0, y0, x0 + w, y0 + h))

def wrap(d, text, f, maxw):
    lines, cur = [], ''
    for w in text.split():
        t = (cur + ' ' + w).strip()
        if d.textlength(t, font=f) <= maxw: cur = t
        else: lines.append(cur); cur = w
    return lines + [cur]

def chip(d, x, y, text, f, fill, col, pad=18):
    tw = d.textlength(text, font=f); asc, desc = f.getmetrics()
    d.rounded_rectangle((x, y, x + tw + 2 * pad * K, y + asc + desc + pad * K), radius=12 * K, fill=fill)
    d.text((x + pad * K, y + pad * K / 2), text, font=f, fill=col); return x + tw + 2 * pad * K

PANEL_H = {'headline': 680, 'stat': 620, 'compare': 720, 'flow': 690, 'list': 680}
def card_base(t_in, ty):
    """Blurred presenter backdrop + a glass panel that rises in. Returns (img, draw, panel_top, alpha-ish progress)."""
    im = PRES_BLUR.copy(); d = ImageDraw.Draw(im, 'RGBA'); p = ease(t_in / 0.35)
    # moving grid
    off = (t_in * 40 * K) % (90 * K)
    for gx in np.arange(-off, W, 90 * K): d.line((gx, 0, gx, H), fill=ACC + (14,), width=1)
    for gy in np.arange(-off, H, 90 * K): d.line((0, gy, W, gy), fill=ACC + (14,), width=1)
    top = int(420 * K + (1 - p) * 120 * K)
    d.rounded_rectangle((60 * K, top, W - 60 * K, top + PANEL_H[ty] * K), radius=36 * K, fill=(10, 16, 32, int(215 * p)), outline=ACC + (int(160 * p),), width=max(1, int(3 * K)))
    return im, d, top, p

def draw_source(d, src, p, top, ty):
    if src: d.text((96 * K, top + (PANEL_H[ty] - 60) * K), 'Source: ' + src, font=font('semibold', 30), fill=MUT + (int(255 * p),))

def render_shot(shot, t_in, dur, beat_idx):
    ty = shot['type']
    if ty == 'presenter':
        z0 = 1.0 if shot.get('frame') == 'wide' else 1.18
        n = max(1, int(dur // 1.8))                                   # sub-cut every ~1.8 s
        k = min(n - 1, int(t_in / (dur / n))); z = z0 + (0.12 if k % 2 else 0) + 0.03 * (t_in % (dur / n)) / (dur / n)
        return crop_zoom(PRES, z)
    im, d, top, p = card_base(t_in, ty); x = 110 * K
    if ty == 'headline':
        chip(d, x, top + 60 * K, shot['kicker'], font('black', 40), ACC + (int(255 * p),), TXT)
        f = font('black', 92); y = top + 170 * K
        for i, ln in enumerate(wrap(d, shot['headline'], f, W - 2 * x)):
            q = ease((t_in - 0.15 - 0.08 * i) / 0.3); d.text((x, y + (1 - q) * 30 * K), ln, font=f, fill=TXT + (int(255 * q),)); y += 108 * K
    elif ty == 'stat':
        v = shot['value']; q = ease((t_in - 0.1) / 0.7)
        txt = f"{shot.get('prefix', '')}{round(v * q)}{shot.get('suffix', '')}" if isinstance(v, (int, float)) else v
        f = font('black', 230 if len(txt) < 6 else 150); tw = d.textlength(txt, font=f)
        d.text(((W - tw) / 2, top + 90 * K), txt, font=f, fill=ACC + (int(255 * p),))
        y = top + 400 * K
        for ln in wrap(d, shot['label'], font('bold', 46), W - 2 * x):
            lw = d.textlength(ln, font=font('bold', 46)); d.text(((W - lw) / 2, y), ln, font=font('bold', 46), fill=TXT + (int(255 * ease((t_in - 0.4) / 0.3)),)); y += 58 * K
        draw_source(d, shot.get('source'), p, top, ty)
    elif ty == 'compare':
        d.text((x, top + 60 * K), shot['label'], font=font('bold', 48), fill=TXT + (int(255 * p),))
        for i, (val, lab, col) in enumerate(((shot['before'], shot['before_label'], MUT), (shot['after'], shot['after_label'], ACC))):
            q = ease((t_in - 0.2 - 0.7 * i) / 0.35); y = top + (150 + 250 * i) * K
            d.text((x + (1 - q) * 40 * K, y), lab.upper(), font=font('semibold', 36), fill=MUT + (int(255 * q),))
            d.text((x + (1 - q) * 40 * K, y + 48 * K), val, font=font('black', 130), fill=col + (int(255 * q),))
        q = ease((t_in - 0.75) / 0.3); d.text((W - x - 70 * K, top + 300 * K), '↓', font=font('black', 90), fill=ACC + (int(255 * q),))
        draw_source(d, shot.get('source'), p, top, ty)
    elif ty == 'flow':
        for i, (lab, col) in enumerate(((shot['from'], MUT), (shot['to'], ACC))):
            q = ease((t_in - 0.1 - 0.6 * i) / 0.35); y = top + (90 + 300 * i) * K
            d.rounded_rectangle((x, y, W - x, y + 170 * K), radius=24 * K, outline=col + (int(255 * q),), width=max(1, int(5 * K)), fill=col + (int(40 * q),))
            for j, ln in enumerate(wrap(d, lab, font('black', 56), W - 2 * x - 60 * K)[:2]):
                d.text((x + 30 * K, y + (30 + 62 * j) * K), ln, font=font('black', 56), fill=TXT + (int(255 * q),))
        q = ease((t_in - 0.45) / 0.3); ay = top + 275 * K
        d.text((W / 2 - 30 * K, ay), '↓', font=font('black', 90), fill=ACC + (int(255 * q),))
        q = ease((t_in - 1.2) / 0.3); d.text((x, top + 590 * K), shot.get('note', ''), font=font('semibold', 40), fill=MUT + (int(255 * q),))
    elif ty == 'list':
        d.text((x, top + 60 * K), shot['title'].upper(), font=font('black', 52), fill=ACC + (int(255 * p),))
        step = max(0.25, (dur - 0.6) / len(shot['items']))
        for i, it in enumerate(shot['items']):
            q = ease((t_in - 0.25 - step * i) / 0.25); y = top + (170 + 120 * i) * K
            d.ellipse((x, y + 22 * K, x + 30 * K, y + 52 * K), fill=ACC + (int(255 * q),))
            d.text((x + 60 * K + (1 - q) * 40 * K, y), it, font=font('black', 66), fill=TXT + (int(255 * q),))
    z = 1.0 + min(0.14, 0.015 * t_in)                                                # slow push so cards never sit still
    zw, zh = int(W * z), int(H * z)
    return im.resize((zw, zh), Image.BILINEAR).crop(((zw - W) // 2, (zh - H) // 2, (zw - W) // 2 + W, (zh - H) // 2 + H))

def overlays(im, t, total):
    d = ImageDraw.Draw(im, 'RGBA')
    d.rectangle((0, 196 * K, W, 204 * K), fill=(255, 255, 255, 40))                 # progress bar (below top UI)
    d.rectangle((0, 196 * K, W * t / total, 204 * K), fill=ACC + (255,))
    x = chip(d, 60 * K, 226 * K, B['name'], font('black', 36), ACC + (235,), TXT, pad=16)
    d.text((x + 18 * K, 238 * K), S.get('date_label', ''), font=font('bold', 30), fill=TXT + (220,))
    return im

def frame(i):
    t = i / FPS; bi = max(j for j, (a, _) in enumerate(SHOTS) if a <= t + 1e-6)
    a, b = SHOTS[bi]; beat = S['beats'][bi]
    im = render_shot(beat['shot'], t - a, b - a, bi)
    if bi > 0 and t - a < TRANS / FPS:                                              # punchy scale-in transition
        q = ease((t - a) * FPS / TRANS); z = 1.10 - 0.10 * q
        cur = im.resize((int(W * z), int(H * z)), Image.BILINEAR).crop((int((W * z - W) / 2), int((H * z - H) / 2), int((W * z - W) / 2) + W, int((H * z - H) / 2) + H))
        pa, pb = SHOTS[bi - 1]; prev = render_shot(S['beats'][bi - 1]['shot'], pb - pa, pb - pa, bi - 1)
        im = Image.blend(prev, cur, q)
    return overlays(im, t, TOTAL).tobytes()

# ---------- 4. captions ----------
def ass_time(t): t = max(0, t); return f"{int(t // 3600)}:{int(t % 3600 // 60):02d}:{t % 60:05.2f}"
def captions(words):
    acc = '&H00%02X%02X%02X' % (ACC[2], ACC[1], ACC[0])
    hdr = f"""[Script Info]\nScriptType: v4.00+\nPlayResX: {W}\nPlayResY: {H}\nWrapStyle: 0\n\n[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,{B['caption_font']},{int(92 * K)},&H00FFFFFF,&H00FFFFFF,&H00000000,&H96000000,-1,0,0,0,100,100,0,0,1,{6 * K:.1f},{3 * K:.1f},2,{int(80 * K)},{int(140 * K)},{int(640 * K)},1

[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n"""
    chunks, cur = [], []
    for w in words:
        cur.append(w)
        if len(cur) == 3 or re.search(r'[.,?!]$', w['w']) or len(' '.join(x['w'] for x in cur)) > 16: chunks.append(cur); cur = []
    if cur: chunks.append(cur)
    ev, srt = [], []
    for ci, ch in enumerate(chunks):
        end_chunk = min(ch[-1]['e'] + 0.15, chunks[ci + 1][0]['s'] if ci + 1 < len(chunks) else ch[-1]['e'] + 0.4)
        for wi, w in enumerate(ch):
            s = w['s']; e = ch[wi + 1]['s'] if wi + 1 < len(ch) else end_chunk
            txt = ' '.join((f"{{\\c{acc}}}{x['w'].upper()}{{\\c&H00FFFFFF&}}" if j == wi else x['w'].upper()) for j, x in enumerate(ch))
            pop = r'{\fscx112\fscy112\t(0,90,\fscx100\fscy100)}' if wi == 0 else ''
            ev.append(f"Dialogue: 0,{ass_time(s)},{ass_time(e)},Cap,,0,0,0,,{pop}{txt}")
        srt.append((ch[0]['s'], end_chunk, ' '.join(x['w'] for x in ch)))
    open(os.path.join(BUILD, 'captions.ass'), 'w').write(hdr + '\n'.join(ev) + '\n')
    st = lambda t: f"{int(t // 3600):02d}:{int(t % 3600 // 60):02d}:{int(t % 60):02d},{int(t % 1 * 1000):03d}"
    return '\n'.join(f"{i + 1}\n{st(a)} --> {st(b)}\n{x}\n" for i, (a, b, x) in enumerate(srt))

# ---------- 5. audio ----------
def sfx_and_bed(total):
    sr = 48000; n = int(total * sr); sfx = np.zeros(n); rng = np.random.default_rng(7)
    def whoosh(t0, d=0.35):
        m = int(d * sr); x = rng.standard_normal(m); env = np.sin(np.linspace(0, np.pi, m)) ** 2
        f = np.cumsum(np.linspace(0.02, 0.25, m)); x = np.convolve(x, np.ones(6) / 6, 'same') * env * (0.5 + 0.5 * np.sin(f))
        i = int(t0 * sr); sfx[i:i + m] += 0.10 * x[:max(0, n - i)]
    def pop(t0):
        m = int(0.09 * sr); tt = np.arange(m) / sr; x = np.sin(2 * np.pi * (900 - 5000 * tt) * tt) * np.exp(-tt * 45)
        i = int(t0 * sr); sfx[i:i + m] += 0.16 * x[:max(0, n - i)]
    for i, (a, _) in enumerate(SHOTS):
        if i: whoosh(max(0, a - 0.12))
        if S['beats'][i]['shot']['type'] in ('stat', 'compare', 'headline'): pop(a + 0.15)
    import soundfile as sf
    sf.write(os.path.join(BUILD, 'sfx.wav'), np.stack([sfx, sfx], 1), sr)
    # original synth bed: slow minor-ish pad + soft pulse (no licence issues)
    t = np.arange(n) / sr; bed = np.zeros(n)
    for f0 in (110, 164.8, 196, 246.9): bed += np.sin(2 * np.pi * f0 * t + 0.3 * np.sin(2 * np.pi * 0.11 * t)) * 0.15
    beat = (t * 2) % 1; bed += np.sin(2 * np.pi * 55 * t) * np.exp(-beat * 9) * 0.5
    bed *= np.minimum(1, t / 1.5)
    sf.write(os.path.join(BUILD, 'bed.wav'), np.stack([bed, bed], 1) * 0.3, sr)

# ---------- main ----------
if __name__ == '__main__':
    spans, TOTAL0 = build_voice()
    words = word_timings(spans); print(f'voice {TOTAL0:.1f}s, {len(words)} words')
    TOTAL = TOTAL0 + 0.6
    SHOTS = [(0.0 if i == 0 else spans[i][0] - 0.06, spans[i + 1][0] - 0.06 if i + 1 < len(spans) else TOTAL) for i in range(len(spans))]
    srt = captions(words)
    load_presenter()
    nf = int(TOTAL * FPS); tag = '_preview' if PREVIEW else ''
    silent = os.path.join(BUILD, f'video{tag}.mp4')
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                            '-vf', f"ass={os.path.join(BUILD, 'captions.ass')}", '-c:v', 'libx264', '-crf', '24' if PREVIEW else '18',
                            '-preset', 'veryfast' if PREVIEW else 'slow', '-pix_fmt', 'yuv420p', silent], stdin=subprocess.PIPE)
    with Pool(os.cpu_count()) as pool:
        for k, fb in enumerate(pool.imap(frame, range(nf), chunksize=8)):
            enc.stdin.write(fb)
            if k % 300 == 0: print(f'frame {k}/{nf}', flush=True)
    enc.stdin.close(); enc.wait()
    sfx_and_bed(TOTAL)
    subprocess.run(['bash', MIX, BUILD, os.path.join(BUILD, 'voice.wav'), '0', os.path.join(BUILD, 'bed.wav'), '-30', f'{TOTAL:.2f}'], check=True)
    out = os.path.join(OUT_DIR, S['slug'] + tag + '.mp4')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', silent, '-i', os.path.join(BUILD, 'mix.wav'), '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k',
                    '-ar', '48000', '-shortest', '-movflags', '+faststart', out], check=True)
    open(os.path.join(OUT_DIR, S['slug'] + '.srt'), 'w').write(srt)
    print('wrote', out)
