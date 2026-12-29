"""audio_mix.py - synthesize the SFX track (pinned to frames) and the free music bed.

python3 pudding/audio_mix.py <out_dir> [sfx.wav music.wav]
  sfx.wav   : light sound effects, about 3 per second, each pinned to a global 30 fps frame
  music.wav : one original loopable bed, mixed ~20 LU under the narration (voice = -18.0 LUFS, music = -38.0 LUFS)

Needs numpy + the stdlib only. Reads frame numbers from pudding/shots.py (no Blender needed).
"""
import os, re, sys, wave, math
import numpy as np

SR = 48000
FPS = 30.0
DUR = 54.29
N = int(round(SR * DUR))
HERE = os.path.dirname(os.path.abspath(__file__))


def read_wav(name):
    with wave.open(name, "rb") as w:
        assert w.getsampwidth() == 2
        sr = w.getframerate(); ch = w.getnchannels()
        x = np.frombuffer(w.readframes(w.getnframes()), dtype="<i2").astype(np.float32) / 32768.0
    if ch > 1: x = x.reshape(-1, ch).mean(1)
    return x, sr


def resample(x, sr, n):
    if sr == SR and len(x) == n: return x
    t = np.linspace(0, len(x) - 1, n)
    return np.interp(t, np.arange(len(x)), x).astype(np.float32)


def write_wav(name, x):
    x = np.clip(x, -1.0, 1.0)
    pcm = (x * 32767.0).astype("<i2")
    with wave.open(name, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(pcm.tobytes())


# ---------- shot & beat parsing (pure text, no bpy) ----------
def parse_shots():
    src = open(os.path.join(HERE, "shots.py"), encoding="utf-8").read()
    shots = []
    for m in re.finditer(r'shot\(id="(\w+)", set="(\w+)", f0=(\d+), f1=(\d+)', src):
        sid, st, f0, f1 = m.group(1), m.group(2), int(m.group(3)), int(m.group(4))
        start = m.end()
        nxt = src.find('\nshot(id=', start)
        blk = src[start:nxt if nxt > 0 else len(src)]
        beats = []
        for a in re.finditer(r'A\("(\w+)",[^[]*\[(.*?)\]\)', blk, re.S):
            ch = a.group(1); fr = [int(v) for v in re.findall(r'\((\d+), "', a.group(2))]
            if fr: beats.append((ch, fr))
        shots.append(dict(id=sid, set=st, f0=f0, f1=f1, beats=beats))
    return shots


# ---------- tiny synth toolbox ----------
def env_exp(n, tau):
    return np.exp(-np.arange(n) / (SR * tau)).astype(np.float32)


def tone(freq, dur, tau=0.06, harm=(1.0, 0.35, 0.12), glide=0.0, shape="sine"):
    n = int(SR * dur); t = np.arange(n) / SR
    f = freq * (1.0 + glide * t / max(dur, 1e-3))
    ph = 2 * np.pi * np.cumsum(f) / SR
    if shape == "sine":
        y = np.sin(ph)
    else:
        y = sum(np.sin(ph * (2 * i + 1)) / (2 * i + 1) for i in range(3))
    for i, a in enumerate(harm):
        if i == 0: continue
        y = y + a * np.sin(ph * (i + 1))
    return (y * env_exp(n, tau)).astype(np.float32)


def noise(n, rng):
    return rng.standard_normal(n).astype(np.float32)


def lowpass(x, cutoff):
    a = math.exp(-2 * math.pi * cutoff / SR)
    y = np.empty_like(x); acc = 0.0
    for i in range(len(x)):
        acc = (1 - a) * x[i] + a * acc; y[i] = acc
    return y


def highpass(x, cutoff):
    return x - lowpass(x, cutoff)


def bandpass_fft(x, lo, hi):
    n = len(x); X = np.fft.rfft(x); f = np.fft.rfftfreq(n, 1 / SR)
    w = np.exp(-((np.log(np.maximum(f, 1.0) / math.sqrt(lo * hi)) / (math.log(hi / lo) * 0.6)) ** 2))
    return np.fft.irfft(X * w, n).astype(np.float32)


def add(buf, t, y, gain=1.0, pan=0.0):
    i = int(round(t * SR))
    if i >= N: return
    y = y[: N - i]
    l = gain * math.sqrt(0.5 * (1 - pan)); r = gain * math.sqrt(0.5 * (1 + pan))
    buf[i:i + len(y), 0] += y * l * 1.414
    buf[i:i + len(y), 1] += y * r * 1.414


def make_sfx(shots):
    rng = np.random.default_rng(1999)
    buf = np.zeros((N, 2), dtype=np.float32)
    cues = []

    def pop(t, gain=0.16, pan=0.0, freq=None, kind="pop"):
        f = freq or float(rng.uniform(520, 860))
        if kind == "pop":
            y = tone(f, 0.09, tau=0.028, harm=(1.0, 0.25, 0.0), glide=-0.25)
        elif kind == "tick":
            y = tone(f * 2.2, 0.035, tau=0.009, harm=(1.0, 0.5, 0.2))
        elif kind == "clink":
            a1 = tone(2450 + rng.uniform(-150, 150), 0.16, tau=0.035, harm=(1.0, 0.0, 0.0)) * 0.6
            a2 = tone(3720 + rng.uniform(-200, 200), 0.16, tau=0.022, harm=(1.0, 0.0, 0.0)) * 0.4
            y = a1 + a2
        elif kind == "boing":
            y = tone(300, 0.22, tau=0.09, harm=(1.0, 0.3, 0.0), glide=0.9)
        elif kind == "ding":
            y = tone(1318, 0.7, tau=0.22, harm=(1.0, 0.0, 0.0)) + 0.5 * tone(1976, 0.7, tau=0.16, harm=(1.0, 0.0, 0.0))
        elif kind == "whoosh":
            n = int(SR * 0.30); x = noise(n, rng)
            x = bandpass_fft(x, 350, 3200)
            tt = np.linspace(0, 1, n)
            y = x * (np.sin(np.pi * tt) ** 1.6) * 0.55
            gain *= 0.9
        elif kind == "cheer":
            n = int(SR * 0.55); x = noise(n, rng)
            x = bandpass_fft(x, 700, 2600)
            tt = np.linspace(0, 1, n)
            y = x * (np.sin(np.pi * tt) ** 0.8) * 0.5
            y = y + 0.4 * np.sin(2 * np.pi * np.cumsum(420 + 500 * tt) / SR) * np.sin(np.pi * tt) ** 2
        elif kind == "ha":
            n = int(SR * 0.13); tt = np.arange(n) / SR
            f0 = 165 + 25 * rng.uniform(-1, 1)
            src = sum(np.sin(2 * np.pi * f0 * k * tt) / k for k in range(1, 9))
            y = bandpass_fft(src.astype(np.float32), 500, 1500) * np.exp(-tt / 0.045) * 0.6
        add(buf, t, y, gain=gain, pan=pan)
        cues.append((t, kind))

    shots_by_id = {s["id"]: s for s in shots}
    for s in shots:
        sid, f0, f1, st = s["id"], s["f0"], s["f1"], s["set"]
        t0 = (f0 - 1) / FPS; t1 = (f1) / FPS
        # cut-in whoosh on every shot
        pop(t0 + 0.01, gain=0.10, kind="whoosh", pan=0.0)
        # main two actors' pose beats -> rounded pops/ticks, thinned to ~3 cues/s
        main = sorted(s["beats"], key=lambda b: -len(b[1]))[:2]
        beat_frames = {}
        for ch, fr in main:
            for i, f in enumerate(fr):
                if f in (0,): continue
                pan = -0.22 if ch in ("engineer", "charity1", "charity2") else 0.22
                beat_frames.setdefault(f, []).append((ch, pan))
        frs = sorted(beat_frames)
        gap = 12 if len(frs) > (f1 - f0) * 0.26 else 9
        last = -999
        for f in frs:
            if f - last < gap: continue
            last = f
            ch, pan = beat_frames[f][0]
            kind = "pop" if (len(cues) % 3) else "tick"
            pop(t0 + f / FPS, gain=0.15 if kind == "pop" else 0.11, pan=pan, kind=kind)
        # set-specific accents
        if st == "market" or sid in ("S1", "S13"):
            n_c = 5 if sid != "S13" else 3
            for k in range(n_c):
                t = t0 + (4 + k * 16 + rng.integers(-2, 3)) / FPS
                if t < t1: pop(t, gain=0.10, pan=float(rng.uniform(-0.5, 0.5)), kind="clink")
        if sid == "S10a":
            pop(t0 + 10 / FPS, gain=0.16, pan=0.1, kind="ding")
            pop(t0 + 96 / FPS, gain=0.14, pan=-0.1, kind="ding")
        if sid in ("S12", "S10b"):
            for f in (24, 80, 120):
                if f < f1 - f0: pop(t0 + f / FPS, gain=0.11, pan=0.05, kind="cheer")
        if sid == "S13":
            for f in (92, 102, 112, 122):
                pop(t0 + f / FPS, gain=0.11, pan=-0.15, kind="boing")
        if sid == "S1":
            for f in (14, 52, 76, 104):
                if f < f1 - f0: pop(t0 + f / FPS, gain=0.10, pan=0.2, kind="boing")
        if sid in ("S6", "S7"):
            base = 62 if sid == "S6" else 0
            for k in range(10 if sid == "S7" else 4):
                t = t0 + (base + k * 9) / FPS
                if t < t1: pop(t, gain=0.075, pan=float(rng.uniform(-0.4, 0.4)), kind="ha")
    return buf, cues


# ---------- music bed ----------
NOTE = {n: 440.0 * 2 ** ((i - 9) / 12.0) for i, n in enumerate(
    ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"])}


def nf(name, octv):
    return NOTE[name] * 2 ** (octv - 4)


def pluck(freq, dur=0.5, tau=0.16, bright=1.0):
    n = int(SR * dur); t = np.arange(n) / SR
    y = np.sin(2 * np.pi * freq * t) + 0.42 * bright * np.sin(2 * np.pi * 2 * freq * t) * np.exp(-t / 0.05) \
        + 0.18 * bright * np.sin(2 * np.pi * 4 * freq * t) * np.exp(-t / 0.025)
    att = np.minimum(1.0, t / 0.004)
    return (y * att * np.exp(-t / tau)).astype(np.float32)


def make_music():
    rng = np.random.default_rng(7)
    buf = np.zeros((N, 2), dtype=np.float32)
    bpm = 122.0; beat = 60.0 / bpm; bar = 4 * beat
    prog = [("C", "E", "G", "A"), ("G", "D", "G", "B"), ("A", "E", "A", "C"), ("F", "C", "F", "A")]
    bass = ["C", "G", "A", "F"]
    nbars = int(DUR / bar) + 1
    for b in range(nbars):
        t_bar = b * bar
        root, third, fifth, top = prog[b % 4]
        octv = 3 if root in ("C", "A") else 2
        # bass on beats 1 and 3
        for k, pos in ((0, 0.0), (4, 2 * beat)):
            y = pluck(nf(bass[b % 4], 2), 0.45, tau=0.20, bright=0.4) * 0.55
            add(buf, t_bar + pos, y, gain=0.22, pan=0.0)
        # arpeggio in 8th notes (marimba-ish)
        pat = [third, fifth, top, fifth, root, fifth, top, fifth]
        for i, nm in enumerate(pat):
            t = t_bar + i * beat / 2
            o = 5 if i % 4 in (1, 3) else 4
            pan = -0.35 + 0.7 * ((i * 3) % 4) / 3.0
            y = pluck(nf(nm, o if nm not in ("C", "F", "A") else 4), 0.42, tau=0.13, bright=0.9)
            add(buf, t, y, gain=0.10 if i % 2 else 0.13, pan=pan)
        # soft offbeat shaker
        for i in range(8):
            t = t_bar + i * beat / 2 + beat / 4
            n = int(SR * 0.05); x = highpass(noise(n, rng), 5000) * env_exp(n, 0.012)
            add(buf, t, x, gain=0.018, pan=0.25)
        # bar-end wooden knock
        y = tone(330, 0.08, tau=0.02, harm=(1.0, 0.2, 0.0))
        add(buf, t_bar + 4 * beat - beat / 2, y, gain=0.05, pan=-0.2)
    return buf


VOICE_LUFS = -18.0
MUSIC_LUFS = -38.0  # 20 LU under voice


def measure_lufs(path):
    import subprocess
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", path, "-af", "ebur128", "-f", "null", "-"],
                       capture_output=True, text=True)
    m = re.findall(r"I:\s+(-?[\d.]+) LUFS", r.stderr)
    return float(m[-1]) if m else None


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "/tmp/opencode/audio"
    sfx_name = os.path.join(out, sys.argv[2] if len(sys.argv) > 2 else "sfx.wav")
    mus_name = os.path.join(out, sys.argv[3] if len(sys.argv) > 3 else "music.wav")
    os.makedirs(out, exist_ok=True)
    shots = parse_shots()
    sfx, cues = make_sfx(shots)
    write_wav(sfx_name, sfx)
    mus = make_music()
    write_wav(mus_name, mus)
    # calibrate music to MUSIC_LUFS using ffmpeg's integrated loudness (if ffmpeg exists)
    try:
        v_l = measure_lufs(os.path.join(HERE, "..", "assets", "voice.wav"))
        m_l = measure_lufs(mus_name)
        if v_l is not None and m_l is not None:
            # voice.wav is mono; in the final stereo mix it reads ~+3 LU hotter, so target 20 LU under that
            g = 10 ** (((v_l + 3.0 - 20.0) - m_l) / 20.0)
            write_wav(mus_name, (mus * g).astype(np.float32))
            print("music gain x%.4f  voice %.1f LUFS  music %.1f LUFS" % (g, v_l, measure_lufs(mus_name)), flush=True)
    except Exception as e:
        print("loudness calibration skipped:", e, flush=True)
    # report cue density
    per_s = len(cues) / DUR
    print("SFX cues %d (%.2f per second); music %.1fs" % (len(cues), per_s, len(mus) / SR), flush=True)
    by = {}
    for t, k in cues: by[k] = by.get(k, 0) + 1
    print("cue kinds:", ", ".join("%s=%d" % kv for kv in sorted(by.items())), flush=True)


if __name__ == "__main__":
    main()
