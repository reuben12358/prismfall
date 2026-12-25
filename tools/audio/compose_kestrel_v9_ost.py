#!/usr/bin/env python3
"""
[SUPERSEDED FOR BATTLE THEMES -> see tools/audio/compose_kestrel_v12_reboot.py]
Battle themes ("Battle - Kestrel Echoes.ogg" and "Battle - Kestrel Last Stand.ogg")
were superseded by the single unified "Battle - Kestrel Unbound.ogg" (now rebuilt
from scratch in tools/audio/compose_kestrel_v12_reboot.py). Retained for historical
reference and for "Mood - Kestrel Dawn.ogg" (post-battle dawn theme).

Pokémon Prismfall v9 — Original Kestrel Act V Soundtrack Suite
Composes, renders, mixes, masters, and loop-verifies THREE 100% ORIGINAL
seamless-looping studio themes sharing Kestrel & Morwen's signature leitmotif:

  1. "Battle - Kestrel Echoes.ogg"      (SUPERSEDED by Battle - Kestrel Unbound.ogg)
  2. "Battle - Kestrel Last Stand.ogg"  (SUPERSEDED by Battle - Kestrel Unbound.ogg)
  3. "Mood - Kestrel Dawn.ogg"          (Post-Battle · 76 BPM · D minor -> F major hopeful dawn)

Production Architecture (Zero GM Buzz / Zero Buzzy Sawtooth!):
  - Isolated dry stems rendered via FluidSynth + MuseScore_General_Full.sf3
  - Real Electric Rock/Metal Guitars: Clean & Palm-Muted Guitar stems passed through
    asymmetric dual-stage Tube Preamp + 4x12 Celestion V30 Speaker Cabinet Convolution IR,
    true double-tracked (micro-humanized L/R takes panned 82% L / 82% R)
  - Expressive Singing Lead Guitar & Solo Violin with real MIDI pitch-bend vibrato & slides
  - Modern Punchy Studio Drums: Power Kit + sample-accurate layered studio sub-kick & crack snare
  - Pure Mono Sub-Bass + tube-warmed Picked Bass with musical sidechain ducking on kicks
  - Warm Stereo Velvet-Noise Concert Hall Convolution Reverb + Stereo Dotted-8th Lead Delay
  - Exact folded-tail seamless mkxp-z loop (LOOPSTART / LOOPLENGTH) + EBU R128 mastering
"""
import math
import os
import random
import shutil
import struct
import subprocess
import sys
import wave
import numpy as np
from scipy import signal

SR = 44100
TPQ = 480
SF3 = "/usr/share/sounds/sf3/MuseScore_General_Full.sf3"
if not os.path.exists(SF3):
    SF3 = "/usr/share/sounds/sf2/FluidR3_GM.sf2"

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
M_DIR = os.environ.get("PRISMFALL_AUDIO_SCRATCH", os.path.join(REPO_ROOT, "tmp_audio_scratch"))
SCRATCH = os.path.join(M_DIR, "scratch", "v9_ost")
PREV_DIR = os.path.join(M_DIR, "previews")
REPO_BGM = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "audio", "gemini_cc0", "BGM")
GAME_BGM = os.environ.get("PRISMFALL_GAME_BGM", "")
os.makedirs(SCRATCH, exist_ok=True)
os.makedirs(PREV_DIR, exist_ok=True)

NOTE_MAP = {"C": 0, "C#": 1, "Db": 1, "D": 2, "D#": 3, "Eb": 3, "E": 4,
            "F": 5, "F#": 6, "Gb": 6, "G": 7, "G#": 8, "Ab": 8, "A": 9,
            "A#": 10, "Bb": 10, "B": 11}

def n(val):
    if isinstance(val, (int, float)):
        return int(val)
    s = str(val).strip()
    i = 2 if len(s) >= 3 and s[1] in "#b" else 1
    return (int(s[i:]) + 1) * 12 + NOTE_MAP[s[:i]]

def m2f(midi):
    return 440.0 * (2.0 ** ((midi - 69.0) / 12.0))


# ==============================================================================
# MIDI WRITER (WITH PITCH BEND, CC11 EXPRESSION, BANK SELECT & HUMANIZATION)
# ==============================================================================
def _vlq(val):
    val = max(0, int(val))
    buf = [val & 0x7F]
    val >>= 7
    while val:
        buf.append((val & 0x7F) | 0x80)
        val >>= 7
    buf.reverse()
    return bytes(buf)

class StemBuilder:
    def __init__(self, bpm, total_beats, seed=42):
        self.bpm = float(bpm)
        self.beat_sec = 60.0 / self.bpm
        self.total_beats = float(total_beats)
        self.total_samples = int(round(self.total_beats * self.beat_sec * SR))
        self.rng = random.Random(seed)
        self.events = []  # (tick, order, bytes)

    def _t(self, beat):
        return max(0, int(round(beat * TPQ)))

    def setup(self, ch, prog, bank=0, vol=110, expr=127, pan=64, rev=0, cho=0):
        # Bank select MSB/LSB + Program Change + zero internal synth reverb (we apply studio IR!)
        self.events.append((0, 0, bytes([0xB0 | ch, 0, bank & 0x7F])))
        self.events.append((0, 1, bytes([0xB0 | ch, 32, 0])))
        self.events.append((0, 2, bytes([0xC0 | ch, prog & 0x7F])))
        self.events.append((0, 3, bytes([0xB0 | ch, 7, max(0, min(127, vol))])))
        self.events.append((0, 4, bytes([0xB0 | ch, 11, max(0, min(127, expr))])))
        self.events.append((0, 5, bytes([0xB0 | ch, 10, max(0, min(127, pan))])))
        self.events.append((0, 6, bytes([0xB0 | ch, 91, max(0, min(127, rev))])))
        self.events.append((0, 7, bytes([0xB0 | ch, 93, max(0, min(127, cho))])))
        # Set pitch bend range = +-2 semitones (RPN 0,0)
        self.events.append((0, 8, bytes([0xB0 | ch, 101, 0])))
        self.events.append((0, 9, bytes([0xB0 | ch, 100, 0])))
        self.events.append((0, 10, bytes([0xB0 | ch, 6, 2])))
        self.events.append((0, 11, bytes([0xB0 | ch, 38, 0])))

    def cc(self, ch, beat, ctrl, val):
        self.events.append((self._t(beat), 15, bytes([0xB0 | ch, ctrl & 0x7F, max(0, min(127, int(val)))])))

    def bend(self, ch, beat, semitones):
        # +-2 semitone range -> 8192 +/- 4096 * semitones
        v = int(round(8192 + (semitones / 2.0) * 8191))
        v = max(0, min(16383, v))
        self.events.append((self._t(beat), 18, bytes([0xE0 | ch, v & 0x7F, (v >> 7) & 0x7F])))

    def note(self, ch, beat, dur, pitch, vel=96, jitter_b=0.0, vel_jit=0, vibrato=0.0, slide_from=0.0):
        p = n(pitch)
        b0 = max(0.0, beat + (self.rng.uniform(-jitter_b, jitter_b) if jitter_b > 0 else 0.0))
        v = max(1, min(127, int(round(vel + (self.rng.uniform(-vel_jit, vel_jit) if vel_jit > 0 else 0)))))
        t0 = self._t(b0)
        t1 = max(t0 + 8, self._t(b0 + dur))
        self.events.append((t0, 20, bytes([0x90 | ch, p & 0x7F, v])))
        self.events.append((t1, 10, bytes([0x80 | ch, p & 0x7F, 0])))
        if slide_from != 0.0:
            steps = 6
            s_dur = min(0.18, dur * 0.35)
            for k in range(steps + 1):
                frac = k / steps
                semi = slide_from * ((1.0 - frac) ** 2)
                self.bend(ch, b0 + s_dur * frac, semi)
        if vibrato > 0.0 and dur >= 0.65:
            vib_start = min(0.28, dur * 0.25)
            vib_steps = int(max(6, (dur - vib_start) * 14))
            for k in range(vib_steps + 1):
                bt = b0 + vib_start + (dur - vib_start) * (k / vib_steps)
                ramp = min(1.0, (bt - (b0 + vib_start)) / 0.35)
                semi = math.sin((bt - b0) * self.beat_sec * 2.0 * math.pi * 5.6) * vibrato * ramp
                self.bend(ch, bt, semi)
            self.bend(ch, b0 + dur + 0.01, 0.0)
        elif slide_from != 0.0:
            self.bend(ch, b0 + dur + 0.01, 0.0)

    def chord(self, ch, beat, dur, pitches, vel=90, strum=0.0, jitter_b=0.0, vel_jit=0):
        for i, p in enumerate(pitches):
            self.note(ch, beat + i * strum, max(0.08, dur - i * strum), p, vel=vel, jitter_b=jitter_b, vel_jit=vel_jit)

    def build_midi_bytes(self):
        tempo_us = int(round(60_000_000.0 / self.bpm))
        ev = list(self.events)
        ev.append((0, -1, b"\xFF\x51\x03" + tempo_us.to_bytes(3, "big")))
        end_t = self._t(self.total_beats + 0.5)
        ev.append((end_t, 99, b"\xFF\x2F\x00"))
        ev.sort(key=lambda x: (x[0], x[1]))

        data = bytearray()
        last_t = 0
        for t, _ord, payload in ev:
            dt = max(0, t - last_t)
            data.extend(_vlq(dt))
            data.extend(payload)
            last_t = t

        hdr = b"MThd" + struct.pack(">IHhh", 6, 0, 1, TPQ)
        trk = b"MTrk" + struct.pack(">I", len(data)) + bytes(data)
        return hdr + trk

    def write_midi(self, path):
        raw = self.build_midi_bytes()
        with open(path, "wb") as f:
            f.write(raw)

    def render_dry(self, name, gain=0.85):
        mid_path = os.path.join(SCRATCH, f"{name}.mid")
        wav_path = os.path.join(SCRATCH, f"{name}.wav")
        raw = self.build_midi_bytes()
        cached = False
        if os.path.exists(mid_path) and os.path.exists(wav_path) and os.path.getsize(wav_path) > 100000:
            try:
                with open(mid_path, "rb") as f:
                    if f.read() == raw:
                        cached = True
            except OSError:
                cached = False
        if not cached:
            with open(mid_path, "wb") as f:
                f.write(raw)
            print(f"  [FluidSynth] rendering stem {name}...", flush=True)
            cmd = [
                "fluidsynth", "-ni", "-q",
                "-r", str(SR),
                "-g", f"{gain:.3f}",
                "-R", "0", "-C", "0",  # ZERO stock synth reverb/chorus — we apply studio DSP!
                "-F", wav_path,
                SF3, mid_path,
            ]
            subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        else:
            print(f"  [Cache HIT] reusing stem {name}.wav", flush=True)
        arr = read_wav_stereo(wav_path)
        return pad_or_trim(arr, self.total_samples)


def render_stems_parallel(jobs, max_workers=2):
    from concurrent.futures import ThreadPoolExecutor
    results = {}
    with ThreadPoolExecutor(max_workers=max_workers) as ex:
        futs = {name: ex.submit(builder.render_dry, name, gain) for name, builder, gain in jobs}
        for name, fut in futs.items():
            results[name] = fut.result()
    return results


# ==============================================================================
# STUDIO DSP ENGINE (TUBE AMP + 4x12 CAB IR + VELVET HALL REVERB + DRUM LAYER)
# ==============================================================================
def read_wav_stereo(path):
    with wave.open(path, "rb") as w:
        nch = w.getnchannels()
        sw = w.getsampwidth()
        nf = w.getnframes()
        raw = w.readframes(nf)
    if sw == 2:
        x = np.frombuffer(raw, dtype=np.int16).astype(np.float64) / 32768.0
    elif sw == 4:
        x = np.frombuffer(raw, dtype=np.int32).astype(np.float64) / 2147483648.0
    else:
        raise ValueError(f"Unsupported sample width {sw}")
    if nch == 1:
        return np.stack([x, x], axis=1)
    return x.reshape(-1, nch)[:, :2]

def write_wav_stereo(path, stereo):
    x = np.clip(stereo, -1.0, 1.0)
    pcm = (x * 32767.0).astype(np.int16)
    with wave.open(path, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())

def pad_or_trim(stereo, length):
    if stereo.shape[0] >= length:
        return stereo[:length].copy()
    out = np.zeros((length, 2), dtype=np.float64)
    out[:stereo.shape[0]] = stereo
    return out

def biquad_peaking(fc, q, db_gain):
    A = 10.0 ** (db_gain / 40.0)
    w0 = 2.0 * math.pi * fc / SR
    alpha = math.sin(w0) / (2.0 * q)
    cw = math.cos(w0)
    b = np.array([1 + alpha * A, -2 * cw, 1 - alpha * A], dtype=np.float64)
    a = np.array([1 + alpha / A, -2 * cw, 1 - alpha / A], dtype=np.float64)
    return b / a[0], a / a[0]

def biquad_shelf(fc, db_gain, kind="high", slope=0.8):
    A = 10.0 ** (db_gain / 40.0)
    w0 = 2.0 * math.pi * fc / SR
    cw = math.cos(w0)
    sw = math.sin(w0)
    alpha = sw / 2.0 * math.sqrt((A + 1.0 / A) * (1.0 / slope - 1.0) + 2.0)
    sq = 2.0 * math.sqrt(A) * alpha
    if kind == "high":
        b = np.array([A * ((A + 1) + (A - 1) * cw + sq),
                      -2 * A * ((A - 1) + (A + 1) * cw),
                      A * ((A + 1) + (A - 1) * cw - sq)])
        a = np.array([(A + 1) - (A - 1) * cw + sq,
                      2 * ((A - 1) - (A + 1) * cw),
                      (A + 1) - (A - 1) * cw - sq])
    else:
        b = np.array([A * ((A + 1) - (A - 1) * cw + sq),
                      2 * A * ((A - 1) - (A + 1) * cw),
                      A * ((A + 1) - (A - 1) * cw - sq)])
        a = np.array([(A + 1) + (A - 1) * cw + sq,
                      -2 * ((A - 1) + (A + 1) * cw),
                      (A + 1) + (A - 1) * cw - sq])
    return b / a[0], a / a[0]

def apply_filter(stereo, b, a):
    out = np.empty_like(stereo)
    out[:, 0] = signal.lfilter(b, a, stereo[:, 0])
    out[:, 1] = signal.lfilter(b, a, stereo[:, 1])
    return out

def apply_sos(stereo, sos):
    out = np.empty_like(stereo)
    out[:, 0] = signal.sosfilt(sos, stereo[:, 0])
    out[:, 1] = signal.sosfilt(sos, stereo[:, 1])
    return out

def hpf(stereo, fc, order=2):
    sos = signal.butter(order, fc / (SR * 0.5), btype="highpass", output="sos")
    return apply_sos(stereo, sos)

def lpf(stereo, fc, order=2):
    sos = signal.butter(order, fc / (SR * 0.5), btype="lowpass", output="sos")
    return apply_sos(stereo, sos)

def eq_peak(stereo, fc, q, db):
    b, a = biquad_peaking(fc, q, db)
    return apply_filter(stereo, b, a)

def eq_shelf(stereo, fc, db, kind="high"):
    b, a = biquad_shelf(fc, db, kind=kind)
    return apply_filter(stereo, b, a)

def build_celestion_4x12_ir():
    """Realistic 4x12 Celestion Vintage 30 guitar speaker cabinet IR (kills 100% of digital fizz!)."""
    n_ir = 1024
    imp = np.zeros(n_ir, dtype=np.float64)
    imp[0] = 1.0
    # Steep cabinet high-pass (speaker enclosure cutoff @ 92 Hz)
    imp = signal.sosfilt(signal.butter(4, 92.0 / (SR * 0.5), btype="highpass", output="sos"), imp)
    # Steep 4x12 speaker cone rolloff above 4.6 kHz (THE secret to zero buzz!)
    imp = signal.sosfilt(signal.butter(6, 4650.0 / (SR * 0.5), btype="lowpass", output="sos"), imp)
    # Classic V30 cabinet resonances: woody low thump, warm mid-notch, biting rock upper-mid presence
    for fc, q, db in [(135.0, 1.4, +3.8), (460.0, 1.1, -4.0), (1150.0, 1.3, +2.0), (2450.0, 1.8, +4.8), (3700.0, 2.2, -2.5)]:
        b, a = biquad_peaking(fc, q, db)
        imp = signal.lfilter(b, a, imp)
    # Tiny cabinet box early reflections (0.6 ms & 1.3 ms) for organic 3D mic'd speaker feel
    out = imp.copy()
    for d_ms, g in [(0.55, -0.18), (1.22, 0.11), (2.10, -0.06)]:
        d = int(round(d_ms * 0.001 * SR))
        if d < n_ir:
            out[d:] += g * imp[:-d]
    # Normalize RMS energy
    out /= (np.sqrt(np.sum(out ** 2)) + 1e-12)
    return out

CAB_IR = build_celestion_4x12_ir()

def tube_guitar_amp(dry_mono_or_stereo, drive=9.5, lead=False, pan=0.0):
    """Dual-stage asymmetric Tube Preamp + 4x12 Celestion V30 Speaker Cabinet Convolution!"""
    if dry_mono_or_stereo.ndim == 2:
        x = 0.5 * (dry_mono_or_stereo[:, 0] + dry_mono_or_stereo[:, 1])
    else:
        x = dry_mono_or_stereo.copy()
    # 1. Pre-amp tightening (Tube Screamer style: cut sub mud before gain, push 850 Hz!)
    x = signal.sosfilt(signal.butter(2, (140.0 if not lead else 160.0) / (SR * 0.5), btype="highpass", output="sos"), x)
    b, a = biquad_peaking(880.0 if not lead else 1150.0, 1.1, +5.0 if not lead else +6.5)
    x = signal.lfilter(b, a, x)
    # Normalize input RMS so amp responds consistently across quiet/loud passages
    rms = np.sqrt(np.mean(x ** 2)) + 1e-9
    x = x * (0.18 / rms)
    # 2. Tube Preamp Stage 1 (asymmetric even+odd harmonics = rich warm tube crunch!)
    bias = 0.16
    x = np.tanh(drive * x + bias) - math.tanh(bias)
    # Inter-stage gentle high-cut to avoid aliasing fizz before Stage 2
    x = signal.sosfilt(signal.butter(2, 5200.0 / (SR * 0.5), btype="lowpass", output="sos"), x)
    # 3. Power Amp Stage 2 (warm symmetric saturation)
    x = np.tanh((2.2 if not lead else 2.8) * x)
    # 4. Convolve with 4x12 Celestion V30 Speaker Cabinet IR!
    x = signal.oaconvolve(x, CAB_IR, mode="full")[:len(x)]
    # 5. Final studio polish
    if lead:
        b, a = biquad_peaking(2600.0, 1.6, +3.2)
        x = signal.lfilter(b, a, x)
    else:
        b, a = biquad_peaking(220.0, 1.2, +1.5)
        x = signal.lfilter(b, a, x)
    # Equal-power stereo pan (-1.0 = L, +1.0 = R)
    ang = (pan + 1.0) * 0.25 * math.pi
    return np.stack([x * math.cos(ang), x * math.sin(ang)], axis=1)

def build_hall_ir(rt60=1.65, predelay_ms=16.0, damp_hz=4200.0, seed=101):
    """Lush, smooth stereo Velvet-Noise Concert Hall Convolution IR (zero metallic ringing!)."""
    rng = np.random.default_rng(seed)
    n_ir = int(round((rt60 + 0.15) * SR))
    pre = int(round(predelay_ms * 0.001 * SR))
    t = np.arange(n_ir) / float(SR)
    env = np.exp(-6.907755 * t / max(0.1, rt60))
    # Smooth early fade-in to avoid clicky metallic slap
    fade = np.minimum(1.0, t / 0.025)
    env *= fade
    ir = np.zeros((n_ir, 2), dtype=np.float64)
    for ch in range(2):
        # High-density velvet noise (2400 pulses/sec) -> silky acoustic hall tail
        noise = rng.standard_normal(n_ir)
        # Dual-band decay: highs decay twice as fast as warm lows (real wood/stone acoustics!)
        lo = signal.sosfilt(signal.butter(2, damp_hz / (SR * 0.5), btype="lowpass", output="sos"), noise)
        hi = noise - lo
        env_hi = np.exp(-6.907755 * t / max(0.08, rt60 * 0.42)) * fade
        tail = lo * env + 0.35 * hi * env_hi
        tail = signal.sosfilt(signal.butter(2, 140.0 / (SR * 0.5), btype="highpass", output="sos"), tail)
        if pre < n_ir:
            ir[pre:, ch] = tail[:n_ir - pre]
    ir /= (np.sqrt(np.mean(np.sum(ir ** 2, axis=0))) + 1e-12)
    return ir

HALL_BATTLE = build_hall_ir(rt60=1.45, predelay_ms=14.0, damp_hz=4100.0, seed=101)
HALL_ROOM   = build_hall_ir(rt60=0.65, predelay_ms=6.0,  damp_hz=5200.0, seed=202)
HALL_DAWN   = build_hall_ir(rt60=2.35, predelay_ms=22.0, damp_hz=3600.0, seed=303)

def convolve_reverb(stereo, ir, wet=0.22):
    L = signal.oaconvolve(stereo[:, 0], ir[:, 0], mode="full")[:stereo.shape[0]]
    R = signal.oaconvolve(stereo[:, 1], ir[:, 1], mode="full")[:stereo.shape[0]]
    return stereo + wet * np.stack([L, R], axis=1)

def stereo_pingpong_delay(stereo, delay_sec, feedback=0.28, wet=0.20, lpf_hz=3400.0):
    d = max(1, int(round(delay_sec * SR)))
    n_s = stereo.shape[0]
    out = np.zeros_like(stereo)
    cur_l = stereo[:, 0].copy()
    cur_r = stereo[:, 1].copy()
    sos = signal.butter(2, lpf_hz / (SR * 0.5), btype="lowpass", output="sos")
    g = 1.0
    for tap in range(1, 6):
        g *= feedback
        off = tap * d
        if off >= n_s:
            break
        cur_l = signal.sosfilt(sos, cur_l)
        cur_r = signal.sosfilt(sos, cur_r)
        if tap % 2 == 1:
            out[off:, 0] += g * cur_r[:-off]
            out[off:, 1] += g * cur_l[:-off]
        else:
            out[off:, 0] += g * cur_l[:-off]
            out[off:, 1] += g * cur_r[:-off]
    return stereo + wet * out

def widen_stereo(stereo, width=1.18):
    mid = 0.5 * (stereo[:, 0] + stereo[:, 1])
    side = 0.5 * (stereo[:, 0] - stereo[:, 1]) * width
    return np.stack([mid + side, mid - side], axis=1)

# --- Sample-accurate Studio Drum Layers + Clean Sub-Bass + Silky Pad ---
def synth_kick_layer(total_samples, kick_beats, beat_sec, gain=0.72):
    out = np.zeros((total_samples, 2), dtype=np.float64)
    dur_s = int(0.24 * SR)
    t = np.arange(dur_s) / float(SR)
    # Fast pitch sweep 145 Hz -> 46 Hz + tight click transient
    freq = 46.0 + 105.0 * np.exp(-t / 0.022)
    phase = 2.0 * math.pi * np.cumsum(freq) / SR
    body = np.sin(phase) * np.exp(-t / 0.088)
    click = np.sin(2.0 * math.pi * 2400.0 * t) * np.exp(-t / 0.004) * 0.30
    k_wave = np.tanh((body + click) * 1.45) * 0.85
    k_wave *= np.minimum(1.0, t / 0.0015)
    for b, vel in kick_beats:
        idx = int(round(b * beat_sec * SR))
        if idx >= total_samples:
            continue
        end = min(total_samples, idx + dur_s)
        amp = gain * (vel / 127.0)
        seg = k_wave[:end - idx] * amp
        out[idx:end, 0] += seg
        out[idx:end, 1] += seg
    return out

def synth_snare_layer(total_samples, snare_beats, beat_sec, gain=0.45):
    rng = np.random.default_rng(77)
    out = np.zeros((total_samples, 2), dtype=np.float64)
    dur_s = int(0.19 * SR)
    t = np.arange(dur_s) / float(SR)
    # Punchy 195 Hz shell + crisp bandpass wire crack
    f = 185.0 + 95.0 * np.exp(-t / 0.014)
    body = np.sin(2.0 * math.pi * np.cumsum(f) / SR) * np.exp(-t / 0.052) * 0.72
    noise = rng.standard_normal(dur_s)
    wire = signal.sosfilt(signal.butter(2, [1100.0 / (SR * 0.5), 7500.0 / (SR * 0.5)], btype="bandpass", output="sos"), noise)
    wire *= np.exp(-t / 0.068) * 0.85
    s_wave = np.tanh((body + wire) * 1.35) * 0.80
    s_wave *= np.minimum(1.0, t / 0.001)
    for b, vel in snare_beats:
        idx = int(round(b * beat_sec * SR))
        if idx >= total_samples:
            continue
        end = min(total_samples, idx + dur_s)
        amp = gain * (vel / 127.0)
        seg = s_wave[:end - idx] * amp
        out[idx:end, 0] += seg
        out[idx:end, 1] += seg
    return out

def synth_pure_sub(total_samples, sub_notes, beat_sec, gain=0.42):
    """Rock-solid mono studio sub-bass (clean sine + warm 2nd harmonic, zero mud!)."""
    out = np.zeros((total_samples, 2), dtype=np.float64)
    for b, dur, pitch, vel in sub_notes:
        idx = int(round(b * beat_sec * SR))
        n_s = int(round(dur * beat_sec * SR))
        if idx >= total_samples or n_s < 32:
            continue
        end = min(total_samples, idx + n_s)
        m = end - idx
        t = np.arange(m) / float(SR)
        f = m2f(n(pitch))
        w = (0.86 * np.sin(2.0 * math.pi * f * t) + 0.18 * np.sin(4.0 * math.pi * f * t))
        atk = np.minimum(1.0, t / 0.010)
        rel = np.minimum(1.0, (m - np.arange(m)) / max(1.0, 0.022 * SR))
        seg = w * atk * rel * gain * (vel / 127.0)
        out[idx:end, 0] += seg
        out[idx:end, 1] += seg
    return out

def synth_silky_supersaw_pad(total_samples, chord_events, beat_sec, gain=0.14):
    """Fast vectorized silky warm analog pad (zero harsh aliasing, 25x faster than harmonic loops!)."""
    out = np.zeros((total_samples, 2), dtype=np.float64)
    detunes_l = (-0.13, +0.06)
    detunes_r = (-0.07, +0.14)
    for b, dur, pitches, vel in chord_events:
        idx = int(round(b * beat_sec * SR))
        n_s = int(round(dur * beat_sec * SR))
        if idx >= total_samples or n_s < 64:
            continue
        end = min(total_samples, idx + n_s)
        m = end - idx
        t = np.arange(m, dtype=np.float64) / float(SR)
        env = np.minimum(1.0, t / 0.045) * np.minimum(1.0, (m - np.arange(m, dtype=np.float64)) / max(1.0, 0.06 * SR))
        acc_l = np.zeros(m, dtype=np.float64)
        acc_r = np.zeros(m, dtype=np.float64)
        for p in pitches:
            f0 = m2f(n(p))
            for d in detunes_l:
                ph = (f0 * (2.0 ** (d / 12.0)) * t) % 1.0
                # Soft triangle-saw hybrid (warm even+odd harmonics, silky smooth after LPF!)
                acc_l += (2.0 * ph - 1.0) * 0.65 + np.sin(2.0 * math.pi * ph) * 0.55
            for d in detunes_r:
                ph = (f0 * (2.0 ** (d / 12.0)) * t + 0.31) % 1.0
                acc_r += (2.0 * ph - 1.0) * 0.65 + np.sin(2.0 * math.pi * ph) * 0.55
        norm = 1.0 / max(1.0, len(pitches) * 2.0 * 1.4)
        amp = gain * (vel / 127.0) * norm
        out[idx:end, 0] += acc_l * env * amp
        out[idx:end, 1] += acc_r * env * amp
    out = hpf(out, 190.0)
    out = lpf(out, 2750.0, order=4)
    return out

def make_sidechain_env(total_samples, kick_beats, beat_sec, depth=0.30, release_sec=0.115):
    env = np.ones(total_samples, dtype=np.float64)
    rel_s = int(round(release_sec * SR))
    t = np.arange(rel_s) / float(SR)
    curve = 1.0 - depth * np.exp(-t / (release_sec * 0.38))
    for b, _vel in kick_beats:
        idx = int(round(b * beat_sec * SR))
        if idx >= total_samples:
            continue
        end = min(total_samples, idx + rel_s)
        env[idx:end] = np.minimum(env[idx:end], curve[:end - idx])
    return env[:, None]

def fold_loop_tail(stereo, loop_start_s, loop_len_s):
    """Sample-accurate folded reverb/decay tail for 0.000000 mkxp-z loop seam!"""
    loop_end_s = loop_start_s + loop_len_s
    out = stereo[:loop_end_s].copy()
    if stereo.shape[0] > loop_end_s:
        tail = stereo[loop_end_s:]
        n_tail = min(tail.shape[0], loop_len_s)
        # Smoothly taper the very end of the tail so it hits 0 cleanly
        fade_len = min(int(0.25 * SR), n_tail)
        taper = np.ones(n_tail, dtype=np.float64)
        taper[-fade_len:] = np.linspace(1.0, 0.0, fade_len)
        out[loop_start_s:loop_start_s + n_tail] += tail[:n_tail] * taper[:, None]
    # Micro 64-sample linear crossfade at exact boundary only if tiny DC step exists
    return out

def master_and_export(stereo, loop_start_s, loop_len_s, title, filename_base, target_lufs=-14.0):
    raw_wav = os.path.join(SCRATCH, f"{filename_base}_raw.wav")
    master_wav = os.path.join(SCRATCH, f"{filename_base}_master.wav")
    repo_ogg = os.path.join(REPO_BGM, f"{filename_base}.ogg")
    game_ogg = os.path.join(GAME_BGM, f"{filename_base}.ogg")
    prev_mp3 = os.path.join(PREV_DIR, f"{filename_base.replace(' ', '_').replace('-', '')}.mp3")
    wrap_mp3 = os.path.join(SCRATCH, f"{filename_base.replace(' ', '_')}_wrap18s.mp3")

    # Fold reverb/sustain tail into LOOPSTART!
    folded = fold_loop_tail(stereo, loop_start_s, loop_len_s)
    # Gentle analog bus glue (soft peak catch at -1.2 dB before ffmpeg loudnorm)
    pk = np.max(np.abs(folded)) + 1e-12
    if pk > 0.92:
        folded = folded * (0.92 / pk)
    write_wav_stereo(raw_wav, folded)

    # 2-pass FFmpeg EBU R128 mastering (preserves exact sample count & dynamics!)
    p1 = subprocess.run([
        "ffmpeg", "-y", "-i", raw_wav,
        "-af", f"loudnorm=I={target_lufs}:TP=-1.5:LRA=8:print_format=json",
        "-f", "null", "-"
    ], capture_output=True, text=True, check=True)
    import json, re
    m = re.search(r"\{[^{}]+\}", p1.stderr, re.S)
    stats = json.loads(m.group(0))
    af = (
        f"loudnorm=I={target_lufs}:TP=-1.5:LRA=8:linear=true"
        f":measured_I={stats['input_i']}:measured_TP={stats['input_tp']}"
        f":measured_LRA={stats['input_lra']}:measured_thresh={stats['input_thresh']}"
        f":offset={stats['target_offset']}"
    )
    subprocess.run([
        "ffmpeg", "-y", "-i", raw_wav, "-af", af,
        "-ar", str(SR), "-ac", "2", "-c:a", "pcm_s16le", master_wav
    ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    # Verify exact post-master sample length
    m_arr = read_wav_stereo(master_wav)
    exact_len = loop_start_s + loop_len_s
    m_arr = pad_or_trim(m_arr, exact_len)
    return finalize_and_encode(m_arr, loop_start_s, loop_len_s, title, filename_base, stats, target_lufs)


TRACK_META = {
    "Battle - Kestrel Echoes": "Battle! Kestrel (Echoes)",
    "Battle - Kestrel Last Stand": "Battle! Unbound Blade Kestrel (Last Stand)",
    "Mood - Kestrel Dawn": "Kestrel's Dawn (Quiet After the Storm)",
}


def smooth_loop_seam(m_arr, loop_start_s, loop_len_s, n=512):
    """mkxp-z jumps from sample LE-1 straight to LS. Equal-power crossfade the last n samples
    before LE toward audio[LS-n:LS] so sample LE-1 is the true predecessor of LS (no tick)."""
    le = loop_start_s + loop_len_s
    n = min(n, loop_start_s, loop_len_s // 4)
    if n < 16:
        return m_arr
    out = m_arr.copy()
    t = np.linspace(0.0, 1.0, n)[:, None]
    fo, fi = np.cos(t * np.pi / 2), np.sin(t * np.pi / 2)
    out[le - n:le] = m_arr[le - n:le] * fo + m_arr[loop_start_s - n:loop_start_s] * fi
    return out


def true_peak_guard(m_arr, ceiling_dbtp=-2.0):
    """4x-oversampled true-peak estimate; scale down if above ceiling (leaves headroom for Vorbis overshoot)."""
    up = signal.resample_poly(m_arr, 4, 1, axis=0)
    tp = float(np.max(np.abs(up))) + 1e-12
    tp_db = 20 * np.log10(tp)
    if tp_db > ceiling_dbtp:
        m_arr = m_arr * (10 ** ((ceiling_dbtp - tp_db) / 20.0))
    return m_arr, tp_db


def finalize_and_encode(m_arr, loop_start_s, loop_len_s, title, filename_base, stats=None, target_lufs=-14.0):
    master_wav = os.path.join(SCRATCH, f"{filename_base}_master.wav")
    repo_ogg = os.path.join(REPO_BGM, f"{filename_base}.ogg")
    game_ogg = os.path.join(GAME_BGM, f"{filename_base}.ogg")
    prev_mp3 = os.path.join(PREV_DIR, f"{filename_base.replace(' ', '_').replace('-', '')}.mp3")
    wrap_mp3 = os.path.join(SCRATCH, f"{filename_base.replace(' ', '_')}_wrap18s.mp3")
    exact_len = loop_start_s + loop_len_s
    m_arr = smooth_loop_seam(m_arr, loop_start_s, loop_len_s)
    m_arr, tp_before = true_peak_guard(m_arr)
    write_wav_stereo(master_wav, m_arr)
    if stats is None:
        stats = {"input_i": "n/a (remaster)"}
    print(f"  [MASTER] {filename_base}: true-peak before guard {tp_before:.2f} dBTP -> ceiling -2.0 dBTP; seam xfade 512 smp")

    # Encode 44.1 kHz Stereo Ogg Vorbis q6 with EXACT mkxp-z LOOPSTART & LOOPLENGTH tags!
    for dst in (repo_ogg, game_ogg):
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        subprocess.run([
            "ffmpeg", "-y", "-i", master_wav,
            "-c:a", "libvorbis", "-q:a", "6", "-ar", str(SR), "-ac", "2",
            "-metadata", f"TITLE={title}",
            "-metadata", "ARTIST=Pokemon Prismfall Original OST",
            "-metadata", f"LOOPSTART={loop_start_s}",
            "-metadata", f"LOOPLENGTH={loop_len_s}",
            dst
        ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    # Byte-identical repo/engine copies
    import shutil as _sh
    _sh.copy2(repo_ogg, game_ogg)

    # Export studio MP3 preview + 18s raw post-Vorbis mkxp-z hard-jump wrap proof!
    subprocess.run([
        "ffmpeg", "-y", "-i", repo_ogg, "-c:a", "libmp3lame", "-b:a", "192k", prev_mp3
    ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    # Decode Vorbis back to PCM and simulate EXACT mkxp-z hard sample jump (9s before LOOPEND -> 9s from LOOPSTART)
    dec_wav = os.path.join(SCRATCH, f"{filename_base}_dec.wav")
    subprocess.run([
        "ffmpeg", "-y", "-i", repo_ogg, "-ar", str(SR), "-ac", "2", "-c:a", "pcm_s16le", dec_wav
    ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    dec = read_wav_stereo(dec_wav)
    win = int(9.0 * SR)
    end_idx = min(dec.shape[0], loop_start_s + loop_len_s)
    pre_seg = dec[max(0, end_idx - win):end_idx]
    post_seg = dec[loop_start_s:min(dec.shape[0], loop_start_s + win)]
    seam_diff = float(np.max(np.abs(pre_seg[-1] - post_seg[0])))
    wrap = np.concatenate([pre_seg, post_seg], axis=0)
    wrap_wav = os.path.join(SCRATCH, f"{filename_base}_wrap.wav")
    write_wav_stereo(wrap_wav, wrap)
    subprocess.run([
        "ffmpeg", "-y", "-i", wrap_wav, "-c:a", "libmp3lame", "-b:a", "192k", wrap_mp3
    ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    # Spectral balance audit
    mono = 0.5 * (dec[:, 0] + dec[:, 1])
    freqs, psd = signal.welch(mono, SR, nperseg=8192)
    tot = np.sum(psd) + 1e-12
    band = lambda lo, hi: 100.0 * np.sum(psd[(freqs >= lo) & (freqs < hi)]) / tot
    print(f"[EXPORTED] {filename_base}.ogg | dur={exact_len/SR:.2f}s | LOOPSTART={loop_start_s} ({loop_start_s/SR:.2f}s) "
          f"LOOPLENGTH={loop_len_s} ({loop_len_s/SR:.2f}s) | seam_diff={seam_diff:.5f}")
    print(f"           Spectrum: Sub={band(20,90):.1f}% Bass={band(90,250):.1f}% Mid={band(250,2000):.1f}% "
          f"Hi={band(2000,6000):.1f}% Air={band(6000,20000):.1f}% | LUFS_in={stats['input_i']} -> target={target_lufs}")
    return repo_ogg, prev_mp3, wrap_mp3


# ==============================================================================
# TRACK 1: "Battle - Kestrel Echoes" (Fight #1 · 162 BPM · E Minor Rival Duel)
#   Intro (4 bars) + Loop (64 bars: A 16 + B 16 + C 16 + D 16) + Tail (4 bars)
#   Signature Kestrel Leitmotif in E minor (E - B - C - B - A - G - F# - G - B)
# ==============================================================================
def build_track1_echoes():
    bpm = 162.0
    beat_sec = 60.0 / bpm
    intro_bars, loop_bars, tail_bars = 4, 64, 4
    total_bars = intro_bars + loop_bars + tail_bars
    total_beats = total_bars * 4.0
    loop_start_s = int(round(intro_bars * 4.0 * beat_sec * SR))
    loop_len_s   = int(round(loop_bars * 4.0 * beat_sec * SR))

    gtr_l = StemBuilder(bpm, total_beats, seed=11)
    gtr_r = StemBuilder(bpm, total_beats, seed=12)
    lead_g = StemBuilder(bpm, total_beats, seed=13)
    piano = StemBuilder(bpm, total_beats, seed=14)
    strings = StemBuilder(bpm, total_beats, seed=15)
    violin = StemBuilder(bpm, total_beats, seed=16)
    brass = StemBuilder(bpm, total_beats, seed=17)
    bass = StemBuilder(bpm, total_beats, seed=18)
    drums = StemBuilder(bpm, total_beats, seed=19)

    gtr_l.setup(0, 27, vol=115)   # Clean Guitar -> Tube Amp + V30 Cab L
    gtr_l.setup(1, 28, vol=118)   # Palm Muted Guitar -> Tube Amp + V30 Cab L
    gtr_r.setup(0, 27, vol=115)
    gtr_r.setup(1, 28, vol=118)
    lead_g.setup(0, 27, vol=118)  # Singing Lead Guitar -> High-Gain Lead Amp
    piano.setup(0, 0, vol=108)    # Concert Grand Piano
    strings.setup(0, 48, vol=104) # Strings Fast
    strings.setup(1, 49, vol=102) # Strings Slow
    strings.setup(2, 42, vol=108) # Cello
    violin.setup(0, 40, vol=114)  # Solo Violin
    brass.setup(0, 60, vol=108)   # French Horns
    brass.setup(1, 61, vol=104)   # Brass Section
    bass.setup(0, 34, vol=116)    # Picked Bass
    drums.setup(9, 16, bank=128, vol=118)  # Power Kit
    drums.setup(1, 47, vol=110)            # Timpani

    kick_hits, snare_hits, sub_notes, pad_chords = [], [], [], []

    # Harmonic blueprint (root, chord_tones_mid, power_fifths, bass_midi)
    CH = {
        "Em":  ("E2",  ["E3","G3","B3","E4"],  ["E2","B2","E3"],  "E1"),
        "C":   ("C2",  ["C3","E3","G3","C4"],  ["C2","G2","C3"],  "C2"),
        "D":   ("D2",  ["D3","F#3","A3","D4"], ["D2","A2","D3"],  "D2"),
        "Bm":  ("B1",  ["B2","D3","F#3","B3"], ["B1","F#2","B2"], "B1"),
        "Am":  ("A1",  ["A2","C3","E3","A3"],  ["A1","E2","A2"],  "A1"),
        "B7":  ("B1",  ["B2","D#3","F#3","A3"],["B1","F#2","B2"], "B1"),
        "G":   ("G1",  ["G2","B2","D3","G3"],  ["G1","D2","G2"],  "G1"),
        "C#m": ("C#2", ["C#3","E3","G#3","C#4"],["C#2","G#2","C#3"],"C#2"),
        "A":   ("A1",  ["A2","C#3","E3","A3"], ["A1","E2","A2"],  "A1"),
        "B":   ("B1",  ["B2","D#3","F#3","B3"],["B1","F#2","B2"], "B1"),
        "G#7": ("G#1", ["G#2","C3","D#3","F#3"],["G#1","D#2","G#2"],"G#1"),
        "F#m": ("F#1", ["F#2","A2","C#3","F#3"],["F#1","C#2","F#2"],"F#1"),
    }

    prog_intro = ["Em", "Em", "C", "B7"]
    prog_A = ["Em","Em","C","D",  "Bm","Em","Am","B7",
              "Em","Em","C","D",  "G","C","Am","B7"]
    prog_B = ["C","D","Bm","Em",  "Am","Bm","C","D",
              "C","D","Bm","Em",  "Am","C","D","B7"]
    prog_C = ["C#m","C#m","A","B", "G#7","C#m","F#m","G#7",
              "C#m","A","B","G#7", "A","F#m","B7","B7"]
    prog_D = ["Em","Em","C","D",  "Bm","Em","Am","B7",
              "Em","C","D","G",   "Am","C","Am","B7"]
    # Tail = first 4 bars of Section A so reverb & guitar ring fold into LOOPSTART seamlessly!
    all_chords = prog_intro + prog_A + prog_B + prog_C + prog_D + prog_A[:tail_bars]

    def add_rock_drums(bar, intensity=1, fill=False, halftime=False):
        b0 = bar * 4.0
        if halftime:
            drums.note(9, b0, 0.25, 36, 112); kick_hits.append((b0, 112))
            drums.note(9, b0 + 2.0, 0.25, 38, 116); snare_hits.append((b0 + 2.0, 116))
            for k in range(4):
                drums.note(9, b0 + k, 0.2, 42, 76 if k % 2 == 0 else 62)
            return
        # Crash on section/phrase starts
        if bar % 4 == 0:
            drums.note(9, b0, 1.5, 49 if bar % 8 == 0 else 57, 115)
        hat = 46 if intensity >= 2 else 42
        for e in range(8):
            drums.note(9, b0 + e * 0.5, 0.2, hat, 88 if e % 2 == 0 else 66)
        # Driving rival-rock kick pattern
        k_pat = [0.0, 0.5, 1.5, 2.5, 3.5] if intensity >= 2 else [0.0, 1.5, 2.5]
        for ko in k_pat:
            drums.note(9, b0 + ko, 0.25, 36, 116); kick_hits.append((b0 + ko, 116))
        for so in [1.0, 3.0]:
            drums.note(9, b0 + so, 0.25, 38, 118); snare_hits.append((b0 + so, 118))
        if fill:
            toms = [50, 48, 47, 45, 43, 41]
            for i, tm in enumerate(toms):
                drums.note(9, b0 + 2.5 + i * 0.25, 0.25, tm, 102 + i * 3)
            drums.note(9, b0 + 3.75, 0.25, 38, 122); snare_hits.append((b0 + 3.75, 122))

    # Rhythm guitars, bass, piano ostinato, strings & drums across all bars
    for bar, cname in enumerate(all_chords):
        b0 = bar * 4.0
        root, mid, pwr, sub_r = CH[cname]
        in_tail = bar >= (intro_bars + loop_bars)

        if bar < 4:  # INTRO
            # Urgent ticking E-minor 16th-note piano ostinato + muted guitar chugs!
            arp = [mid[0], mid[1], mid[2], mid[3], mid[2], mid[1], mid[3], mid[2]]
            for s in range(16):
                piano.note(0, b0 + s * 0.25, 0.22, arp[s % len(arp)], 88 if s % 4 == 0 else 70, jitter_b=0.008)
            for e in range(8):
                vel = 112 if e in (0, 3, 6) else 84
                gtr_l.chord(1, b0 + e * 0.5, 0.32, pwr, vel=vel, jitter_b=0.012)
                gtr_r.chord(1, b0 + e * 0.5, 0.32, pwr, vel=vel, jitter_b=0.015)
            bass.note(0, b0, 3.8, root, 104)
            sub_notes.append((b0, 3.8, sub_r, 98))
            if bar == 3:
                for s in range(8):
                    drums.note(9, b0 + 2.0 + s * 0.25, 0.2, 38 if s < 4 else 45, 92 + s * 4)
                    if s < 4:
                        snare_hits.append((b0 + 2.0 + s * 0.25, 92 + s * 4))
            else:
                drums.note(9, b0, 0.25, 36, 104); kick_hits.append((b0, 104))
                drums.note(9, b0 + 2.0, 0.25, 36, 104); kick_hits.append((b0 + 2.0, 104))
            continue

        sec_bar = bar - 4
        if in_tail:
            sec = "A"
            sb = sec_bar - loop_bars
        elif sec_bar < 16:
            sec, sb = "A", sec_bar
        elif sec_bar < 32:
            sec, sb = "B", sec_bar - 16
        elif sec_bar < 48:
            sec, sb = "C", sec_bar - 32
        else:
            sec, sb = "D", sec_bar - 48

        # Section-specific rhythm arrangement
        if sec in ("A", "B", "D"):
            inten = 2 if sec == "D" else 1
            add_rock_drums(bar, intensity=inten, fill=(sb in (7, 15)))
            # Driving syncopated rhythm guitar (open power chords + palm-muted chugs!)
            for e in range(8):
                is_open = e in (0, 3, 6) or (sec == "D" and e in (0, 2, 4, 6))
                ch_g = 0 if is_open else 1
                dur_g = 0.65 if is_open else 0.30
                vel_g = 114 if is_open else 88
                gtr_l.chord(ch_g, b0 + e * 0.5, dur_g, pwr, vel=vel_g, jitter_b=0.012, vel_jit=4)
                gtr_r.chord(ch_g, b0 + e * 0.5, dur_g, pwr, vel=vel_g, jitter_b=0.015, vel_jit=4)
            # Pumping 8th-note picked bass + clean mono sub
            for e in range(8):
                b_note = n(root) + (12 if (e == 7 and sb % 2 == 1) else 0)
                bass.note(0, b0 + e * 0.5, 0.42, b_note, 114 if e % 2 == 0 else 94)
            sub_notes.append((b0, 1.9, sub_r, 112))
            sub_notes.append((b0 + 2.0, 1.9, sub_r, 106))
            # Racing concert piano arpeggio sparkle
            arp = [mid[0], mid[2], mid[1], mid[3], mid[2], mid[3], mid[1], mid[2]]
            step_n = 16 if sec != "B" else 8
            step_d = 4.0 / step_n
            for s in range(step_n):
                piano.note(0, b0 + s * step_d, step_d * 0.92, n(arp[s % 8]) + (12 if sec == "B" else 0),
                           86 if s % 4 == 0 else 68, jitter_b=0.008)
            # Lush orchestral strings bed
            strings.chord(0 if sec == "D" else 1, b0, 3.9, [n(x) + 12 for x in mid[:3]], vel=86 if sec != "D" else 98)
            if sec == "D":
                pad_chords.append((b0, 3.9, mid[:3], 88))
                # Heroic French horn counter-hits
                brass.chord(0, b0, 1.5, [n(mid[0]) + 12, n(mid[2]) + 12], vel=100)
                if sb % 2 == 1:
                    brass.chord(1, b0 + 2.5, 1.2, [n(mid[1]) + 12, n(mid[3]) + 12], vel=96)
        else:
            # SECTION C: Fractured Timeline Bridge (Bars 0-7 half-time tense cello/piano -> Bars 8-15 war-drum build!)
            if sb < 8:
                add_rock_drums(bar, halftime=True)
                # Haunted ticking piano + deep cello drone
                for s in range(8):
                    piano.note(0, b0 + s * 0.5, 0.45, n(mid[s % 4]) + 12, 84 if s % 2 == 0 else 66, jitter_b=0.01)
                strings.note(2, b0, 3.85, n(root) + 12, 106)
                strings.chord(1, b0, 3.85, [n(x) + 12 for x in mid[:3]], vel=76)
                sub_notes.append((b0, 3.8, sub_r, 92))
            else:
                # Rising intensity build!
                add_rock_drums(bar, intensity=2, fill=(sb == 15))
                drums.note(1, b0, 0.6, n(root), 116)
                drums.note(1, b0 + 2.0, 0.6, n(root), 112)
                for e in range(8):
                    gtr_l.chord(1 if sb < 12 else 0, b0 + e * 0.5, 0.35 if sb < 12 else 0.55, pwr, vel=96 + (sb - 8) * 3, jitter_b=0.012)
                    gtr_r.chord(1 if sb < 12 else 0, b0 + e * 0.5, 0.35 if sb < 12 else 0.55, pwr, vel=96 + (sb - 8) * 3, jitter_b=0.015)
                    bass.note(0, b0 + e * 0.5, 0.42, root, 108)
                sub_notes.append((b0, 3.8, sub_r, 112))
                for s in range(16):
                    strings.note(0, b0 + s * 0.25, 0.22, n(mid[s % 3]) + 12, 82 + (sb - 8) * 4)
                if sb >= 12:
                    brass.chord(0, b0, 3.6, [n(mid[0]) + 12, n(mid[2]) + 12], vel=104)

    # ---- MELODY COMPOSITIONS (SINGING VIOLIN + LEAD GUITAR WITH REAL VIBRATO/SLIDES!) ----
    def play_melody(start_bar, phrase, use_violin=True, use_lead=True, octave_v=0, octave_g=0, vel=112):
        b_base = start_bar * 4.0
        for rel_b, dur, pitch, slide in phrase:
            p = n(pitch)
            if use_violin:
                violin.note(0, b_base + rel_b, dur * 0.96, p + octave_v, vel=vel, vibrato=0.14 if dur >= 1.0 else 0.0, slide_from=slide)
            if use_lead:
                lead_g.note(0, b_base + rel_b, dur * 0.95, p + octave_g, vel=vel, vibrato=0.18 if dur >= 1.0 else 0.0, slide_from=slide)

    # Kestrel's Iconic E-Minor Leitmotif — Section A (16 bars)
    mel_A = [
        # Bars 0-3 (Em - Em - C - D): Rising Fifth into Tragic b6 Sigh!
        (0.0, 1.5, "E5", -2.0), (1.5, 0.5, "G5", 0.0), (2.0, 1.0, "B5", 0.0), (3.0, 1.0, "C6", 0.0),
        (4.0, 1.5, "B5", 0.0),  (5.5, 0.5, "A5", 0.0), (6.0, 1.0, "G5", 0.0), (7.0, 1.0, "F#5", 0.0),
        (8.0, 1.5, "G5", 0.0),  (9.5, 0.5, "A5", 0.0), (10.0, 1.5, "B5", 0.0),(11.5, 0.5, "G5", 0.0),
        (12.0, 2.5, "A5", 0.0), (14.5, 0.5, "B5", 0.0),(15.0, 1.0, "F#5", 0.0),
        # Bars 4-7 (Bm - Em - Am - B7): Oath Answer!
        (16.0, 1.5, "D5", 0.0), (17.5, 0.5, "F#5", 0.0),(18.0, 1.5, "B5", 0.0),(19.5, 0.5, "A5", 0.0),
        (20.0, 1.5, "G5", 0.0), (21.5, 0.5, "F#5", 0.0),(22.0, 2.0, "E5", 0.0),
        (24.0, 1.0, "C5", 0.0), (25.0, 1.0, "E5", 0.0), (26.0, 1.0, "A5", 0.0),(27.0, 1.0, "G5", 0.0),
        (28.0, 3.0, "F#5", -1.0),(31.0, 0.5, "G5", 0.0),(31.5, 0.5, "A5", 0.0),
        # Bars 8-11 (Em - Em - C - D): Soaring High Octave Peak!
        (32.0, 1.5, "B5", -2.0),(33.5, 0.5, "C6", 0.0), (34.0, 1.0, "D6", 0.0),(35.0, 1.0, "E6", 0.0),
        (36.0, 1.5, "D6", 0.0), (37.5, 0.5, "C6", 0.0), (38.0, 1.0, "B5", 0.0),(39.0, 1.0, "A5", 0.0),
        (40.0, 1.5, "G5", 0.0), (41.5, 0.5, "A5", 0.0), (42.0, 1.0, "B5", 0.0),(43.0, 1.0, "C6", 0.0),
        (44.0, 3.0, "D6", -2.0),(47.0, 1.0, "A5", 0.0),
        # Bars 12-15 (G - C - Am - B7): Proud Cadence!
        (48.0, 1.5, "B5", 0.0), (49.5, 0.5, "D6", 0.0), (50.0, 2.0, "G6", -2.0),
        (52.0, 1.5, "E6", 0.0), (53.5, 0.5, "D6", 0.0), (54.0, 2.0, "C6", 0.0),
        (56.0, 1.0, "A5", 0.0), (57.0, 1.0, "B5", 0.0), (58.0, 1.0, "C6", 0.0),(59.0, 1.0, "A5", 0.0),
        (60.0, 3.0, "B5", 0.0), (63.0, 0.5, "A5", 0.0), (63.5, 0.5, "F#5", 0.0),
    ]

    # Section B: Bittersweet Wayfarer Meadow Memory (G Major / E Minor Lift, 16 bars)
    mel_B = [
        (0.0, 2.0, "G5", -2.0), (2.0, 1.0, "A5", 0.0), (3.0, 1.0, "B5", 0.0),
        (4.0, 2.5, "A5", 0.0),  (6.5, 0.5, "G5", 0.0), (7.0, 1.0, "F#5", 0.0),
        (8.0, 1.5, "F#5", 0.0), (9.5, 0.5, "G5", 0.0), (10.0, 2.0, "D5", 0.0),
        (12.0, 3.0, "E5", 0.0), (15.0, 1.0, "G5", 0.0),
        (16.0, 1.5, "A5", 0.0), (17.5, 0.5, "B5", 0.0),(18.0, 1.5, "C6", 0.0),(19.5, 0.5, "B5", 0.0),
        (20.0, 1.5, "B5", 0.0), (21.5, 0.5, "A5", 0.0),(22.0, 2.0, "F#5", 0.0),
        (24.0, 1.5, "G5", 0.0), (25.5, 0.5, "A5", 0.0),(26.0, 1.0, "B5", 0.0),(27.0, 1.0, "C6", 0.0),
        (28.0, 3.5, "D6", -2.0),(31.5, 0.5, "C6", 0.0),
        # Repeat an octave/ornamented with emotional lift
        (32.0, 2.0, "E6", 0.0), (34.0, 1.0, "D6", 0.0),(35.0, 1.0, "C6", 0.0),
        (36.0, 2.5, "D6", 0.0), (38.5, 0.5, "C6", 0.0),(39.0, 1.0, "B5", 0.0),
        (40.0, 1.5, "B5", 0.0), (41.5, 0.5, "A5", 0.0),(42.0, 2.0, "F#5", 0.0),
        (44.0, 3.0, "G5", 0.0), (47.0, 1.0, "B5", 0.0),
        (48.0, 1.5, "C6", 0.0), (49.5, 0.5, "D6", 0.0),(50.0, 2.0, "E6", 0.0),
        (52.0, 1.5, "C6", 0.0), (53.5, 0.5, "B5", 0.0),(54.0, 2.0, "A5", 0.0),
        (56.0, 2.0, "A5", 0.0), (58.0, 2.0, "D6", 0.0),
        (60.0, 3.5, "B5", -1.0),
    ]

    # Section C: Fractured Timeline Bridge (C#m — Cello -> Rising Violin/Guitar)
    mel_C1 = [
        (0.0, 3.0, "C#5", 0.0), (3.0, 1.0, "E5", 0.0),
        (4.0, 3.0, "G#5", 0.0), (7.0, 1.0, "F#5", 0.0),
        (8.0, 2.0, "E5", 0.0),  (10.0, 2.0, "C#5", 0.0),
        (12.0, 3.5, "D#5", 0.0),
        (16.0, 2.0, "C5", 0.0), (18.0, 2.0, "D#5", 0.0),
        (20.0, 3.0, "E5", 0.0), (23.0, 1.0, "G#5", 0.0),
        (24.0, 2.0, "A5", 0.0), (26.0, 2.0, "F#5", 0.0),
        (28.0, 3.5, "G#5", 0.0),
    ]
    mel_C2 = [
        (0.0, 1.5, "G#5", -2.0),(1.5, 0.5, "A5", 0.0), (2.0, 2.0, "B5", 0.0),
        (4.0, 1.5, "A5", 0.0),  (5.5, 0.5, "G#5", 0.0),(6.0, 2.0, "E5", 0.0),
        (8.0, 1.5, "F#5", 0.0), (9.5, 0.5, "G#5", 0.0),(10.0, 2.0, "B5", 0.0),
        (12.0, 3.5, "C6", -1.0),
        (16.0, 1.5, "C#6", 0.0),(17.5, 0.5, "B5", 0.0),(18.0, 2.0, "A5", 0.0),
        (20.0, 1.5, "A5", 0.0), (21.5, 0.5, "G#5", 0.0),(22.0, 2.0, "F#5", 0.0),
        (24.0, 2.0, "B5", -2.0),(26.0, 2.0, "D#6", 0.0),
        (28.0, 3.5, "F#6", -2.0),
    ]

    play_melody(4,  mel_A, use_violin=True,  use_lead=True,  octave_v=0, octave_g=-12, vel=114)
    play_melody(20, mel_B, use_violin=True,  use_lead=True,  octave_v=0, octave_g=-12, vel=110)
    play_melody(36, mel_C1, use_violin=True, use_lead=False, octave_v=-12, vel=106)
    play_melody(44, mel_C2, use_violin=True, use_lead=True,  octave_v=0, octave_g=-12, vel=116)
    play_melody(52, mel_A, use_violin=True,  use_lead=True,  octave_v=0, octave_g=0,   vel=120)
    # Tail carries the opening 4 bars of mel_A seamlessly!
    play_melody(68, [x for x in mel_A if x[0] < 16.0], use_violin=True, use_lead=True, octave_v=0, octave_g=-12, vel=114)

    print("Rendering Track 1 (Battle - Kestrel Echoes) isolated stems...", flush=True)
    st = render_stems_parallel([
        ("t1_gl",  gtr_l,  0.90), ("t1_gr",  gtr_r,  0.90), ("t1_lg",  lead_g, 0.90),
        ("t1_pno", piano,  0.85), ("t1_str", strings,0.85), ("t1_vln", violin, 0.90),
        ("t1_brs", brass,  0.85), ("t1_bas", bass,   0.95), ("t1_drm", drums,  0.95),
    ])
    s_gl = tube_guitar_amp(st["t1_gl"], drive=8.2, lead=False, pan=-0.82)
    s_gr = tube_guitar_amp(st["t1_gr"], drive=8.6, lead=False, pan=+0.82)
    s_lg = tube_guitar_amp(st["t1_lg"], drive=11.5, lead=True, pan=+0.16)
    s_lg = stereo_pingpong_delay(s_lg, beat_sec * 0.75, feedback=0.28, wet=0.22)
    s_lg = convolve_reverb(s_lg, HALL_BATTLE, wet=0.22)

    s_pno = convolve_reverb(eq_peak(hpf(st["t1_pno"], 115.0), 3200.0, 1.2, +2.5), HALL_BATTLE, wet=0.24)
    s_str = convolve_reverb(widen_stereo(hpf(st["t1_str"], 130.0), 1.22), HALL_BATTLE, wet=0.30)
    s_vln = convolve_reverb(eq_peak(hpf(st["t1_vln"], 210.0), 2800.0, 1.3, +2.0), HALL_BATTLE, wet=0.28)
    s_vln = np.stack([s_vln[:, 0] * 1.12, s_vln[:, 1] * 0.88], axis=1)  # Slight left-center opposite lead guitar
    s_brs = convolve_reverb(hpf(st["t1_brs"], 140.0), HALL_BATTLE, wet=0.26)
    s_bas = lpf(hpf(st["t1_bas"], 55.0), 2400.0)
    s_bas = np.tanh(s_bas * 1.65) * 0.72  # Subtle warm rock bass growl!
    s_drm = convolve_reverb(hpf(st["t1_drm"], 75.0), HALL_ROOM, wet=0.14)

    n_tot = gtr_l.total_samples
    s_kick = synth_kick_layer(n_tot, kick_hits, beat_sec, gain=0.72)
    s_snr  = convolve_reverb(synth_snare_layer(n_tot, snare_hits, beat_sec, gain=0.42), HALL_ROOM, wet=0.14)
    s_sub  = synth_pure_sub(n_tot, sub_notes, beat_sec, gain=0.46)
    s_pad  = convolve_reverb(synth_silky_supersaw_pad(n_tot, pad_chords, beat_sec, gain=0.14), HALL_BATTLE, wet=0.28)
    sc = make_sidechain_env(n_tot, kick_hits, beat_sec, depth=0.26, release_sec=0.105)

    mix = (
        0.40 * (s_gl + s_gr)
        + 0.42 * s_lg
        + 0.56 * s_vln
        + 0.50 * s_pno
        + 0.46 * s_str * sc
        + 0.42 * s_brs
        + 0.62 * s_bas * sc
        + 0.88 * s_sub * sc
        + 0.68 * s_drm
        + 0.82 * s_kick
        + 0.66 * s_snr
        + 0.48 * s_pad * sc
    )
    # Mastering tone sculpt: warm punchy low-end, smooth mids, zero harsh fizz
    mix = hpf(mix, 28.0)
    mix = eq_shelf(mix, 95.0, +2.2, kind="low")
    mix = eq_peak(mix, 420.0, 1.0, -1.5)
    mix = eq_shelf(mix, 7500.0, +1.5, kind="high")
    return master_and_export(mix, loop_start_s, loop_len_s,
                             "Battle! Kestrel (Echoes)", "Battle - Kestrel Echoes", target_lufs=-14.0)


# ==============================================================================
# TRACK 2: "Battle - Kestrel Last Stand" (Fight #2 · 172 BPM · D Minor Climax!)
#   Intro (8 bars: piano arps + church bell + build)
#   + Loop (64 bars: A 16 Dm + B 16 Fm Lift + C 16 Half-Time Morwen Oath & War Drums + D 16 Final Climax!)
#   + Tail (4 bars folded seamlessly into LOOPSTART)
# ==============================================================================
def build_track2_last_stand():
    bpm = 172.0
    beat_sec = 60.0 / bpm
    intro_bars, loop_bars, tail_bars = 8, 64, 4
    total_bars = intro_bars + loop_bars + tail_bars
    total_beats = total_bars * 4.0
    loop_start_s = int(round(intro_bars * 4.0 * beat_sec * SR))
    loop_len_s   = int(round(loop_bars * 4.0 * beat_sec * SR))

    gtr_l = StemBuilder(bpm, total_beats, seed=21)
    gtr_r = StemBuilder(bpm, total_beats, seed=22)
    lead_g = StemBuilder(bpm, total_beats, seed=23)
    piano = StemBuilder(bpm, total_beats, seed=24)
    strings = StemBuilder(bpm, total_beats, seed=25)
    violin = StemBuilder(bpm, total_beats, seed=26)
    choir = StemBuilder(bpm, total_beats, seed=27)
    brass = StemBuilder(bpm, total_beats, seed=28)
    bass = StemBuilder(bpm, total_beats, seed=29)
    drums = StemBuilder(bpm, total_beats, seed=30)

    gtr_l.setup(0, 27, vol=118); gtr_l.setup(1, 28, vol=120)
    gtr_r.setup(0, 27, vol=118); gtr_r.setup(1, 28, vol=120)
    lead_g.setup(0, 27, vol=120)
    piano.setup(0, 0, vol=112)
    strings.setup(0, 48, vol=108); strings.setup(1, 49, vol=106); strings.setup(2, 42, vol=112); strings.setup(3, 44, vol=104)
    violin.setup(0, 40, vol=116)
    choir.setup(0, 52, vol=112)     # Choir Aahs
    choir.setup(1, 14, bank=8, vol=118)  # Church Bell
    brass.setup(0, 60, vol=112); brass.setup(1, 61, vol=110)
    bass.setup(0, 34, vol=118)
    drums.setup(9, 16, bank=128, vol=120)
    drums.setup(1, 47, vol=116)            # Timpani
    drums.setup(2, 116, bank=8, vol=122)   # Concert Bass Drum / War Drum

    kick_hits, snare_hits, sub_notes, pad_chords = [], [], [], []

    CH = {
        "Dm":  ("D2",  ["D3","F3","A3","D4"],  ["D2","A2","D3"],  "D1"),
        "Bb":  ("Bb1", ["Bb2","D3","F3","Bb3"],["Bb1","F2","Bb2"],"Bb1"),
        "C":   ("C2",  ["C3","E3","G3","C4"],  ["C2","G2","C3"],  "C2"),
        "Am":  ("A1",  ["A2","C3","E3","A3"],  ["A1","E2","A2"],  "A1"),
        "Gm":  ("G1",  ["G2","Bb2","D3","G3"], ["G1","D2","G2"],  "G1"),
        "A7":  ("A1",  ["A2","C#3","E3","G3"], ["A1","E2","A2"],  "A1"),
        "F":   ("F1",  ["F2","A2","C3","F3"],  ["F1","C2","F2"],  "F1"),
        "Fm":  ("F1",  ["F2","Ab2","C3","F3"], ["F1","C2","F2"],  "F1"),
        "Db":  ("Db2", ["Db3","F3","Ab3","Db4"],["Db2","Ab2","Db3"],"Db2"),
        "Eb":  ("Eb2", ["Eb3","G3","Bb3","Eb4"],["Eb2","Bb2","Eb3"],"Eb2"),
        "Cm":  ("C2",  ["C3","Eb3","G3","C4"], ["C2","G2","C3"],  "C2"),
        "Bbm": ("Bb1", ["Bb2","Db3","F3","Bb3"],["Bb1","F2","Bb2"],"Bb1"),
        "C7":  ("C2",  ["C3","E3","G3","Bb3"], ["C2","G2","C3"],  "C2"),
        "Eb_m":("Eb2", ["Eb3","G3","Bb3","Eb4"],["Eb2","Bb2","Eb3"],"Eb2"),
    }

    prog_intro = ["Dm","Dm","Bb","C",  "Dm","Bb","Gm","A7"]
    prog_A = ["Dm","Dm","Bb","C",   "Am","Dm","Gm","A7",
              "Dm","Dm","Bb","C",   "F","Bb","Gm","A7"]
    prog_B = ["Fm","Fm","Db","Eb",  "Cm","Fm","Bbm","C7",
              "Fm","Db","Eb","Cm",  "Bbm","Db","Eb","C7"]
    prog_C = ["Bb","C","Dm","F",    "Gm","A7","Dm","Dm",
              "Bb","C","Dm","Bb",   "Gm","Gm","A7","A7"]
    prog_D = ["Dm","Dm","Bb","C",   "Am","Dm","Gm","A7",
              "Dm","Bb","C","F",    "Gm","Bb","Gm","A7"]
    all_chords = prog_intro + prog_A + prog_B + prog_C + prog_D + prog_A[:tail_bars]

    def add_metal_drums(bar, intensity=2, fill=False, double_kick=False):
        b0 = bar * 4.0
        if bar % 4 == 0:
            drums.note(9, b0, 1.6, 49 if bar % 8 == 0 else 57, 120)
        hat = 51 if intensity >= 3 else 46
        for e in range(8):
            drums.note(9, b0 + e * 0.5, 0.2, hat, 92 if e % 2 == 0 else 72)
        if double_kick:
            for s in range(16):
                if s % 2 == 0 or s in (1, 3, 9, 11):
                    drums.note(9, b0 + s * 0.25, 0.2, 36, 118 if s % 4 == 0 else 104)
                    kick_hits.append((b0 + s * 0.25, 118 if s % 4 == 0 else 104))
        else:
            for ko in [0.0, 0.5, 1.5, 2.0, 2.5, 3.5]:
                drums.note(9, b0 + ko, 0.22, 36, 118); kick_hits.append((b0 + ko, 118))
        for so in [1.0, 3.0]:
            drums.note(9, b0 + so, 0.25, 38, 122); snare_hits.append((b0 + so, 122))
        if fill:
            toms = [50, 48, 47, 45, 43, 41, 38, 38]
            for i, tm in enumerate(toms):
                drums.note(9, b0 + 2.0 + i * 0.25, 0.22, tm, 108 + i * 2)
                if tm == 38:
                    snare_hits.append((b0 + 2.0 + i * 0.25, 118))

    for bar, cname in enumerate(all_chords):
        b0 = bar * 4.0
        root, mid, pwr, sub_r = CH[cname]
        in_tail = bar >= (intro_bars + loop_bars)

        if bar < 8:  # HAUNTING VOLO/CYNTHIA PIANO + CATHEDRAL BELL + RISER INTRO!
            arp = [mid[0], mid[1], mid[2], mid[3], mid[2], mid[3], mid[1], mid[2]]
            for s in range(16):
                oct_shift = 12 if (bar >= 4 and s % 4 == 0) else 0
                piano.note(0, b0 + s * 0.25, 0.24, n(arp[s % 8]) + oct_shift, 96 if s % 4 == 0 else 74, jitter_b=0.006)
            if bar in (0, 4):
                choir.note(1, b0, 3.8, "D4", 118)  # Deep cathedral bell!
                drums.note(2, b0, 1.5, "D2", 118)
                kick_hits.append((b0, 114))
            strings.chord(3, b0, 3.9, [n(x) + 12 for x in mid[:3]], vel=68 + bar * 6)
            sub_notes.append((b0, 3.85, sub_r, 94 + bar * 3))
            if bar >= 4:
                choir.chord(0, b0, 3.85, [n(x) + 12 for x in mid[:3]], vel=78 + (bar - 4) * 10)
                for e in range(8):
                    gtr_l.chord(1, b0 + e * 0.5, 0.28, pwr, vel=84 + (bar - 4) * 9, jitter_b=0.01)
                    gtr_r.chord(1, b0 + e * 0.5, 0.28, pwr, vel=84 + (bar - 4) * 9, jitter_b=0.014)
            if bar == 7:
                for s in range(16):
                    drums.note(9, b0 + s * 0.25, 0.2, 38 if s < 10 else [48,47,45,43,41,38][s-10], 86 + s * 2)
                    if s < 10 or s == 15:
                        snare_hits.append((b0 + s * 0.25, 92 + s * 2))
            continue

        sec_bar = bar - 8
        if in_tail:
            sec, sb = "A", sec_bar - loop_bars
        elif sec_bar < 16:
            sec, sb = "A", sec_bar
        elif sec_bar < 32:
            sec, sb = "B", sec_bar - 16
        elif sec_bar < 48:
            sec, sb = "C", sec_bar - 32
        else:
            sec, sb = "D", sec_bar - 48

        if sec in ("A", "B", "D"):
            dk = (sec == "D") or (sec == "A" and sb >= 8)
            add_metal_drums(bar, intensity=3 if sec == "D" else 2, fill=(sb in (7, 15)), double_kick=dk)
            # Massive galloping/chugging symphonic-metal guitars!
            for s in range(8):
                is_open = (s in (0, 3, 6)) or (sec == "D" and s in (0, 2, 4, 6))
                ch_g = 0 if is_open else 1
                dur_g = 0.62 if is_open else 0.28
                vel_g = 118 if is_open else 94
                gtr_l.chord(ch_g, b0 + s * 0.5, dur_g, pwr, vel=vel_g, jitter_b=0.011, vel_jit=4)
                gtr_r.chord(ch_g, b0 + s * 0.5, dur_g, pwr, vel=vel_g, jitter_b=0.014, vel_jit=4)
            # Relentless 8th-note growling bass + deep sidechained sub
            for e in range(8):
                bn = n(root) + (12 if (e == 7 and sb % 2 == 1) else 0)
                bass.note(0, b0 + e * 0.5, 0.42, bn, 118 if e % 2 == 0 else 98)
            sub_notes.append((b0, 1.9, sub_r, 118))
            sub_notes.append((b0 + 2.0, 1.9, sub_r, 112))
            # Blistering Volo-style 16th-note concert piano cascade!
            arp = [mid[0], mid[1], mid[2], mid[3], mid[2], mid[1], mid[3], mid[2]]
            for s in range(16):
                piano.note(0, b0 + s * 0.25, 0.22, n(arp[s % 8]) + 12, 86 if s % 4 == 0 else 66, jitter_b=0.006)
            # Soaring dark choir + symphonic strings + silky supersaw sheen!
            strings.chord(0, b0, 3.9, [n(x) + 12 for x in mid[:3]], vel=94 if sec != "D" else 108)
            choir.chord(0, b0, 3.85, [n(x) + 12 for x in mid[:3]], vel=92 if sec != "D" else 112)
            pad_chords.append((b0, 3.9, mid[:3], 86 if sec != "D" else 104))
            # Heroic French horn & brass stabs
            if sec in ("B", "D") or sb >= 8:
                brass.chord(0, b0, 1.8, [n(mid[0]) + 12, n(mid[2]) + 12], vel=106)
                if sb % 2 == 1:
                    brass.chord(1, b0 + 2.0, 1.4, [n(mid[1]) + 12, n(mid[3]) + 12], vel=104)
            if sec == "D" and sb in (0, 8):
                choir.note(1, b0, 3.5, "D4", 116)
        else:
            # SECTION C: MORWEN'S OATH (Bars 0-11 Heartbreaking Half-Time -> Bars 12-15 War-Drum Eruption!)
            if sb < 12:
                # Half-time pulse with tender piano, weeping cello & cathedral choir!
                if sb % 2 == 0:
                    drums.note(2, b0, 1.4, "D2", 104); kick_hits.append((b0, 102))
                for s in range(8):
                    piano.note(0, b0 + s * 0.5, 0.48, n(mid[s % 4]) + 12, 86 if s % 2 == 0 else 68, jitter_b=0.012)
                strings.note(2, b0, 3.85, n(root) + 12, 110)
                strings.chord(1, b0, 3.85, [n(x) + 12 for x in mid[:3]], vel=86)
                choir.chord(0, b0, 3.85, [n(x) + 12 for x in mid[:3]], vel=84)
                sub_notes.append((b0, 3.85, sub_r, 96))
                if sb >= 8:
                    # Subtle palm-muted swell returning!
                    for e in range(8):
                        gtr_l.chord(1, b0 + e * 0.5, 0.30, pwr, vel=80 + (sb - 8) * 8, jitter_b=0.012)
                        gtr_r.chord(1, b0 + e * 0.5, 0.30, pwr, vel=80 + (sb - 8) * 8, jitter_b=0.014)
                    drums.note(9, b0 + 2.0, 0.25, 38, 104); snare_hits.append((b0 + 2.0, 104))
            else:
                # Bars 12-15: COLOSSAL WAR-DRUM IMPACTS + TREMOLO + SCREAMING BUILD!
                for beat_i in range(4):
                    drums.note(2, b0 + beat_i, 0.8, "D2", 122)
                    drums.note(1, b0 + beat_i, 0.6, n(root), 118)
                    kick_hits.append((b0 + beat_i, 122))
                if sb == 15:
                    for s in range(16):
                        drums.note(9, b0 + s * 0.25, 0.2, 38 if s < 12 else [48,45,43,38][s-12], 96 + s * 2)
                        snare_hits.append((b0 + s * 0.25, 102 + s))
                else:
                    drums.note(9, b0 + 1.0, 0.25, 38, 118); snare_hits.append((b0 + 1.0, 118))
                    drums.note(9, b0 + 3.0, 0.25, 38, 120); snare_hits.append((b0 + 3.0, 120))
                for e in range(8):
                    gtr_l.chord(0, b0 + e * 0.5, 0.45, pwr, vel=112 + (sb - 12) * 3, jitter_b=0.01)
                    gtr_r.chord(0, b0 + e * 0.5, 0.45, pwr, vel=112 + (sb - 12) * 3, jitter_b=0.013)
                    bass.note(0, b0 + e * 0.5, 0.45, root, 118)
                sub_notes.append((b0, 3.85, sub_r, 120))
                for s in range(16):
                    strings.note(3, b0 + s * 0.25, 0.24, n(mid[s % 3]) + 12, 96 + (sb - 12) * 6)
                brass.chord(1, b0, 3.7, [n(x) + 12 for x in mid[:3]], vel=114)
                choir.chord(0, b0, 3.8, [n(x) + 12 for x in mid[:3]], vel=112)

    # ---- UNFORGETTABLE ORIGINAL MELODIES (LEITMOTIF UNLEASHED IN D MINOR & F MINOR!) ----
    def play_mel(start_bar, phrase, use_v=True, use_g=True, ov=0, og=-12, vel=116, harm_third=False):
        b_base = start_bar * 4.0
        for rel_b, dur, pitch, slide in phrase:
            p = n(pitch)
            if use_v:
                violin.note(0, b_base + rel_b, dur * 0.96, p + ov, vel=vel, vibrato=0.16 if dur >= 1.0 else 0.0, slide_from=slide)
            if use_g:
                lead_g.note(0, b_base + rel_b, dur * 0.95, p + og, vel=vel, vibrato=0.22 if dur >= 1.0 else 0.0, slide_from=slide)
                if harm_third:
                    # Epic Iron Maiden / Pokémon Climax twin-lead harmony!
                    lead_g.note(0, b_base + rel_b, dur * 0.92, p + og - 5, vel=int(vel * 0.78))

    # Section A: Unbound Blade Main Theme (D minor — ferocious transformation of Kestrel's leitmotif!)
    mel_A = [
        # Bars 0-3 (Dm - Dm - Bb - C)
        (0.0, 1.5, "D5", -2.0), (1.5, 0.5, "F5", 0.0), (2.0, 1.0, "A5", 0.0), (3.0, 1.0, "Bb5", 0.0),
        (4.0, 1.5, "A5", 0.0),  (5.5, 0.5, "G5", 0.0), (6.0, 1.0, "F5", 0.0), (7.0, 1.0, "E5", 0.0),
        (8.0, 1.5, "F5", 0.0),  (9.5, 0.5, "G5", 0.0), (10.0, 1.5, "A5", 0.0),(11.5, 0.5, "F5", 0.0),
        (12.0, 2.5, "G5", 0.0), (14.5, 0.5, "A5", 0.0),(15.0, 1.0, "E5", 0.0),
        # Bars 4-7 (Am - Dm - Gm - A7)
        (16.0, 1.5, "C5", 0.0), (17.5, 0.5, "E5", 0.0),(18.0, 1.5, "A5", 0.0),(19.5, 0.5, "G5", 0.0),
        (20.0, 1.5, "F5", 0.0), (21.5, 0.5, "E5", 0.0),(22.0, 2.0, "D5", 0.0),
        (24.0, 1.0, "Bb4", 0.0),(25.0, 1.0, "D5", 0.0),(26.0, 1.0, "G5", 0.0),(27.0, 1.0, "F5", 0.0),
        (28.0, 3.0, "E5", -1.0),(31.0, 0.5, "F5", 0.0),(31.5, 0.5, "G5", 0.0),
        # Bars 8-11 (Dm - Dm - Bb - C): High Octave Shred!
        (32.0, 1.5, "A5", -2.0),(33.5, 0.5, "Bb5", 0.0),(34.0, 1.0, "C6", 0.0),(35.0, 1.0, "D6", 0.0),
        (36.0, 1.5, "C6", 0.0), (37.5, 0.5, "Bb5", 0.0),(38.0, 1.0, "A5", 0.0),(39.0, 1.0, "G5", 0.0),
        (40.0, 1.5, "F5", 0.0), (41.5, 0.5, "G5", 0.0), (42.0, 1.0, "A5", 0.0),(43.0, 1.0, "Bb5", 0.0),
        (44.0, 3.0, "C6", -2.0),(47.0, 1.0, "G5", 0.0),
        # Bars 12-15 (F - Bb - Gm - A7): Blazing Peak!
        (48.0, 1.5, "A5", 0.0), (49.5, 0.5, "C6", 0.0), (50.0, 2.0, "F6", -2.0),
        (52.0, 1.5, "D6", 0.0), (53.5, 0.5, "C6", 0.0), (54.0, 2.0, "Bb5", 0.0),
        (56.0, 1.0, "G5", 0.0), (57.0, 1.0, "A5", 0.0), (58.0, 1.0, "Bb5", 0.0),(59.0, 1.0, "G5", 0.0),
        (60.0, 3.0, "A5", -2.0),(63.0, 0.5, "G5", 0.0), (63.5, 0.5, "E5", 0.0),
    ]

    # Section B: Six Megas Ascendant (Modulation UP to F Minor — soaring heroism!)
    mel_B = [
        (0.0, 1.5, "F5", -2.0), (1.5, 0.5, "Ab5", 0.0),(2.0, 1.0, "C6", 0.0), (3.0, 1.0, "Db6", 0.0),
        (4.0, 1.5, "C6", 0.0),  (5.5, 0.5, "Bb5", 0.0),(6.0, 1.0, "Ab5", 0.0),(7.0, 1.0, "G5", 0.0),
        (8.0, 1.5, "Ab5", 0.0), (9.5, 0.5, "Bb5", 0.0),(10.0, 1.5, "C6", 0.0),(11.5, 0.5, "Ab5", 0.0),
        (12.0, 2.5, "Bb5", 0.0),(14.5, 0.5, "C6", 0.0),(15.0, 1.0, "G5", 0.0),
        (16.0, 1.5, "Eb5", 0.0),(17.5, 0.5, "G5", 0.0),(18.0, 1.5, "C6", 0.0),(19.5, 0.5, "Bb5", 0.0),
        (20.0, 1.5, "Ab5", 0.0),(21.5, 0.5, "G5", 0.0),(22.0, 2.0, "F5", 0.0),
        (24.0, 1.0, "Db5", 0.0),(25.0, 1.0, "F5", 0.0),(26.0, 1.0, "Bb5", 0.0),(27.0, 1.0, "Ab5", 0.0),
        (28.0, 3.0, "G5", -1.0),(31.0, 1.0, "C6", 0.0),
        # Rapid Violin/Guitar climax duel!
        (32.0, 1.0, "C6", 0.0), (33.0, 0.5, "Db6", 0.0),(33.5, 0.5, "C6", 0.0),(34.0, 1.0, "Bb5", 0.0),(35.0, 1.0, "Ab5", 0.0),
        (36.0, 2.0, "Db6", -2.0),(38.0, 1.0, "C6", 0.0),(39.0, 1.0, "Bb5", 0.0),
        (40.0, 2.0, "Eb6", -2.0),(42.0, 1.0, "Db6", 0.0),(43.0, 1.0, "C6", 0.0),
        (44.0, 3.0, "C6", 0.0), (47.0, 1.0, "Bb5", 0.0),
        (48.0, 1.5, "Db6", 0.0),(49.5, 0.5, "C6", 0.0), (50.0, 2.0, "Bb5", 0.0),
        (52.0, 1.5, "F6", -2.0),(53.5, 0.5, "Eb6", 0.0),(54.0, 2.0, "Db6", 0.0),
        (56.0, 2.0, "Eb6", 0.0),(58.0, 2.0, "G6", -2.0),
        (60.0, 3.5, "E6", -1.0),
    ]

    # Section C: Morwen's Oath (Emotional Core -> Screaming War-Drum Ascent!)
    mel_C1 = [
        (0.0, 3.0, "F5", 0.0),  (3.0, 1.0, "G5", 0.0),
        (4.0, 3.0, "A5", 0.0),  (7.0, 1.0, "G5", 0.0),
        (8.0, 3.0, "F5", 0.0),  (11.0, 1.0, "E5", 0.0),
        (12.0, 3.5, "C5", 0.0),
        (16.0, 2.0, "D5", 0.0), (18.0, 2.0, "G5", 0.0),
        (20.0, 2.5, "E5", 0.0), (22.5, 1.5, "C#5", 0.0),
        (24.0, 6.0, "D5", 0.0), (30.0, 2.0, "A5", 0.0),
        (32.0, 3.0, "Bb5", 0.0),(35.0, 1.0, "A5", 0.0),
        (36.0, 3.0, "G5", 0.0), (39.0, 1.0, "F5", 0.0),
        (40.0, 3.0, "A5", 0.0), (43.0, 1.0, "D6", 0.0),
        (44.0, 3.5, "Bb5", 0.0),
    ]
    mel_C2 = [
        (0.0, 2.0, "G5", -2.0), (2.0, 2.0, "Bb5", 0.0),
        (4.0, 2.0, "D6", -2.0), (6.0, 2.0, "F6", 0.0),
        (8.0, 3.0, "E6", -2.0), (11.0, 1.0, "F6", 0.0),
        (12.0, 3.5, "A6", -2.0),
    ]

    play_mel(8,  mel_A, use_v=True, use_g=True, ov=0, og=-12, vel=118)
    play_mel(24, mel_B, use_v=True, use_g=True, ov=0, og=-12, vel=118)
    play_mel(40, mel_C1, use_v=True, use_g=False, ov=-12, vel=108)
    play_mel(52, mel_C2, use_v=True, use_g=True, ov=0, og=-12, vel=122)
    # Section D: MAXIMUM TWIN-LEAD + VIOLIN CLIMAX!
    play_mel(56, mel_A, use_v=True, use_g=True, ov=0, og=0, vel=124, harm_third=True)
    # Tail carries the opening 4 bars of mel_A cleanly!
    play_mel(72, [x for x in mel_A if x[0] < 16.0], use_v=True, use_g=True, ov=0, og=-12, vel=118)

    print("Rendering Track 2 (Battle - Kestrel Last Stand) isolated stems...", flush=True)
    st = render_stems_parallel([
        ("t2_gl",  gtr_l,  0.90), ("t2_gr",  gtr_r,  0.90), ("t2_lg",  lead_g, 0.90),
        ("t2_pno", piano,  0.85), ("t2_str", strings,0.85), ("t2_vln", violin, 0.90),
        ("t2_chr", choir,  0.85), ("t2_brs", brass,  0.85), ("t2_bas", bass,   0.95),
        ("t2_drm", drums,  0.95),
    ])
    s_gl = tube_guitar_amp(st["t2_gl"], drive=10.5, lead=False, pan=-0.84)
    s_gr = tube_guitar_amp(st["t2_gr"], drive=11.0, lead=False, pan=+0.84)
    s_lg = tube_guitar_amp(st["t2_lg"], drive=13.0, lead=True, pan=+0.18)
    s_lg = stereo_pingpong_delay(s_lg, beat_sec * 0.75, feedback=0.30, wet=0.24)
    s_lg = convolve_reverb(s_lg, HALL_BATTLE, wet=0.24)

    s_pno = convolve_reverb(eq_peak(hpf(st["t2_pno"], 115.0), 3400.0, 1.2, +2.8), HALL_BATTLE, wet=0.26)
    s_str = convolve_reverb(widen_stereo(hpf(st["t2_str"], 125.0), 1.24), HALL_BATTLE, wet=0.32)
    s_vln = convolve_reverb(eq_peak(hpf(st["t2_vln"], 210.0), 2900.0, 1.3, +2.2), HALL_BATTLE, wet=0.28)
    s_vln = np.stack([s_vln[:, 0] * 1.14, s_vln[:, 1] * 0.86], axis=1)
    s_chr = convolve_reverb(widen_stereo(hpf(st["t2_chr"], 180.0), 1.25), HALL_DAWN, wet=0.36)
    s_brs = convolve_reverb(hpf(st["t2_brs"], 140.0), HALL_BATTLE, wet=0.28)
    s_bas = lpf(hpf(st["t2_bas"], 55.0), 2500.0)
    s_bas = np.tanh(s_bas * 1.75) * 0.74
    s_drm = convolve_reverb(hpf(st["t2_drm"], 65.0), HALL_ROOM, wet=0.16)

    n_tot = gtr_l.total_samples
    s_kick = synth_kick_layer(n_tot, kick_hits, beat_sec, gain=0.76)
    s_snr  = convolve_reverb(synth_snare_layer(n_tot, snare_hits, beat_sec, gain=0.45), HALL_ROOM, wet=0.15)
    s_sub  = synth_pure_sub(n_tot, sub_notes, beat_sec, gain=0.50)
    s_pad  = convolve_reverb(synth_silky_supersaw_pad(n_tot, pad_chords, beat_sec, gain=0.15), HALL_BATTLE, wet=0.30)
    sc = make_sidechain_env(n_tot, kick_hits, beat_sec, depth=0.28, release_sec=0.105)

    mix = (
        0.42 * (s_gl + s_gr)
        + 0.44 * s_lg
        + 0.56 * s_vln
        + 0.50 * s_pno
        + 0.44 * s_str * sc
        + 0.46 * s_chr * sc
        + 0.42 * s_brs
        + 0.62 * s_bas * sc
        + 0.92 * s_sub * sc
        + 0.68 * s_drm
        + 0.84 * s_kick
        + 0.68 * s_snr
        + 0.48 * s_pad * sc
    )
    mix = hpf(mix, 28.0)
    mix = eq_shelf(mix, 95.0, +2.4, kind="low")
    mix = eq_peak(mix, 420.0, 1.0, -1.6)
    mix = eq_shelf(mix, 7500.0, +1.5, kind="high")
    return master_and_export(mix, loop_start_s, loop_len_s,
                             "Battle! Unbound Blade Kestrel (Last Stand)", "Battle - Kestrel Last Stand", target_lufs=-14.0)


# ==============================================================================
# TRACK 3: "Mood - Kestrel Dawn" (Post-Battle · 76 BPM · Somber -> Hopeful F Major)
#   Intro (4 bars) + Loop (24 bars: A 8 Tender Cello + B 8 F Major Hope + C 8 Duet Peace)
#   + Tail (4 bars folded seamlessly into LOOPSTART)
# ==============================================================================
def build_track3_dawn():
    bpm = 76.0
    beat_sec = 60.0 / bpm
    intro_bars, loop_bars, tail_bars = 4, 24, 4
    total_bars = intro_bars + loop_bars + tail_bars
    total_beats = total_bars * 4.0
    loop_start_s = int(round(intro_bars * 4.0 * beat_sec * SR))
    loop_len_s   = int(round(loop_bars * 4.0 * beat_sec * SR))

    piano   = StemBuilder(bpm, total_beats, seed=31)
    cello   = StemBuilder(bpm, total_beats, seed=32)
    violin  = StemBuilder(bpm, total_beats, seed=33)
    strings = StemBuilder(bpm, total_beats, seed=34)
    harp    = StemBuilder(bpm, total_beats, seed=35)

    piano.setup(0, 0, bank=8, vol=106)   # Mellow Grand Piano!
    cello.setup(0, 42, vol=110)          # Legato Solo Cello
    violin.setup(0, 40, bank=8, vol=104) # Slow Expressive Violin
    strings.setup(0, 49, vol=94)         # Strings Slow (lush warm quartet pad)
    harp.setup(0, 46, vol=96)            # Concert Harp
    harp.setup(1, 8, vol=90)             # Celesta water-light sparkle!

    CH = {
        "Dm9":   (["D2","A2"], ["D3","E3","F3","A3","C4"]),
        "Bbmaj7":(["Bb1","F2"],["Bb2","D3","F3","A3","D4"]),
        "Fadd9": (["F2","C3"], ["F3","G3","A3","C4","F4"]),
        "C/E":   (["E2","C3"], ["E3","G3","C4","E4","G4"]),
        "Gm7":   (["G2","D3"], ["G3","Bb3","D4","F4","G4"]),
        "Dm/F":  (["F2","A2"], ["D3","F3","A3","D4","F4"]),
        "Eb":    (["Eb2","Bb2"],["Eb3","G3","Bb3","D4","G4"]),
        "A7sus4":(["A1","E2"], ["A2","D3","E3","G3","C#4"]),
        "C":     (["C2","G2"], ["C3","E3","G3","C4","E4"]),
        "Am7":   (["A1","E2"], ["A2","C3","E3","G3","C4"]),
        "Dm7":   (["D2","A2"], ["D3","F3","A3","C4","F4"]),
        "F/A":   (["A1","F2"], ["A2","C3","F3","A3","C4"]),
        "Csus4": (["C2","G2"], ["C3","F3","G3","C4","E4"]),
        "A7/C#": (["C#2","A2"],["C#3","E3","G3","A3","E4"]),
    }

    prog_intro = ["Dm9", "Bbmaj7", "Fadd9", "C/E"]
    prog_A = ["Dm9", "Bbmaj7", "Fadd9", "C/E",    "Gm7", "Dm/F", "Eb", "A7sus4"]
    prog_B = ["Bbmaj7", "C", "Am7", "Dm7",        "Gm7", "F/A", "Bbmaj7", "Csus4"]
    prog_C = ["Fadd9", "C/E", "Dm7", "Bbmaj7",    "Gm7", "Csus4", "Am7", "A7/C#"]
    all_chords = prog_intro + prog_A + prog_B + prog_C + prog_A[:tail_bars]

    for bar, cname in enumerate(all_chords):
        b0 = bar * 4.0
        lh, rh = CH[cname]
        in_tail = bar >= (intro_bars + loop_bars)
        sec_bar = bar - 4
        if bar < 4:
            sec, sb = "I", bar
        elif in_tail:
            sec, sb = "A", sec_bar - loop_bars
        elif sec_bar < 8:
            sec, sb = "A", sec_bar
        elif sec_bar < 16:
            sec, sb = "B", sec_bar - 8
        else:
            sec, sb = "C", sec_bar - 16

        # Sustain pedal cleanly re-pedaled on every bar (warm piano resonance, zero mud!)
        piano.cc(0, b0, 64, 0)
        piano.cc(0, b0 + 0.06, 64, 127)
        # Expressive tender left-hand bass + rolling broken right-hand arpeggio
        piano.note(0, b0, 3.6, lh[0], 72 if sec in ("I","A") else 80, jitter_b=0.015, vel_jit=4)
        piano.note(0, b0 + 0.5, 3.2, lh[1], 66 if sec in ("I","A") else 74, jitter_b=0.015, vel_jit=4)
        arp_beats = [1.0, 1.5, 2.0, 2.5, 3.0, 3.5]
        for i, ab in enumerate(arp_beats):
            v = (70 if i in (0, 3) else 60) + (8 if sec == "C" else 0)
            piano.note(0, b0 + ab, 1.6, rh[i % len(rh)], v, jitter_b=0.018, vel_jit=5)

        # Gentle harp ripples on Intro, B & C
        if sec in ("I", "B", "C") and sb % 2 == 0:
            for i, p in enumerate(rh[:4]):
                harp.note(0, b0 + i * 0.25, 2.8, n(p) + 12, 66 + i * 3, jitter_b=0.01)
        # Delicate celesta water-glints in hopeful B & C
        if sec in ("B", "C"):
            harp.note(1, b0 + 2.0, 1.8, n(rh[3]) + 12, 64, jitter_b=0.012)
            if sb % 2 == 1:
                harp.note(1, b0 + 3.0, 1.5, n(rh[4]) + 12, 58, jitter_b=0.012)

        # Warm breathing string quartet pad blooming in B & C!
        if sec in ("B", "C"):
            s_vel = 68 if sec == "B" else 82
            strings.chord(0, b0, 3.9, rh[:3], vel=s_vel, strum=0.04)
            # Gentle CC11 swell across each bar
            strings.cc(0, b0, 11, 88)
            strings.cc(0, b0 + 2.0, 11, 118)
            strings.cc(0, b0 + 3.7, 11, 96)

    # ---- EXPRESSIVE CELLO & VIOLIN LEITMOTIF RESOLUTION ----
    # Section A (Bars 4..11): Solo Cello tenderly quoting Kestrel's exact leitmotif!
    cello_A = [
        (0.0, 1.5, "D3", 0.0), (1.5, 0.5, "F3", 0.0), (2.0, 1.0, "A3", 0.0), (3.0, 1.0, "Bb3", 0.0),
        (4.0, 2.0, "A3", 0.0), (6.0, 1.0, "G3", 0.0), (7.0, 1.0, "F3", 0.0),
        (8.0, 2.0, "G3", 0.0), (10.0, 2.0, "A3", 0.0),
        (12.0, 3.5, "G3", 0.0),
        (16.0, 1.5, "Bb3", 0.0),(17.5, 0.5, "A3", 0.0),(18.0, 2.0, "G3", 0.0),
        (20.0, 2.0, "F3", 0.0), (22.0, 1.0, "E3", 0.0),(23.0, 1.0, "D3", 0.0),
        (24.0, 2.5, "G3", 0.0), (26.5, 1.5, "F3", 0.0),
        (28.0, 3.5, "E3", 0.0),
    ]
    for rel_b, dur, pitch, _ in cello_A:
        cello.note(0, 4.0 * 4 + rel_b, dur * 0.96, pitch, vel=94, vibrato=0.14 if dur >= 1.5 else 0.0)
    # Also fold opening 4 bars of cello_A into Tail!
    for rel_b, dur, pitch, _ in [x for x in cello_A if x[0] < 16.0]:
        cello.note(0, 28.0 * 4 + rel_b, dur * 0.96, pitch, vel=94, vibrato=0.14 if dur >= 1.5 else 0.0)

    # Section B (Bars 12..19): Hopeful F Major Bloom — Solo Violin lifts into warm dawn!
    violin_B = [
        (0.0, 2.0, "A4", 0.0),  (2.0, 1.0, "Bb4", 0.0), (3.0, 1.0, "C5", 0.0),
        (4.0, 2.5, "G4", 0.0),  (6.5, 0.5, "A4", 0.0),  (7.0, 1.0, "C5", 0.0),
        (8.0, 2.0, "E5", 0.0),  (10.0, 1.0, "D5", 0.0), (11.0, 1.0, "C5", 0.0),
        (12.0, 3.5, "A4", 0.0),
        (16.0, 1.5, "Bb4", 0.0),(17.5, 0.5, "C5", 0.0), (18.0, 2.0, "D5", 0.0),
        (20.0, 2.0, "C5", 0.0), (22.0, 1.0, "A4", 0.0), (23.0, 1.0, "F4", 0.0),
        (24.0, 2.5, "G4", 0.0), (26.5, 1.5, "A4", 0.0),
        (28.0, 3.5, "G4", 0.0),
    ]
    for rel_b, dur, pitch, _ in violin_B:
        violin.note(0, 12.0 * 4 + rel_b, dur * 0.96, pitch, vel=92, vibrato=0.13 if dur >= 1.5 else 0.0)

    # Section C (Bars 20..27): Warm Violin + Cello Cathartic Duet -> peaceful sigh back to Dm9!
    violin_C = [
        (0.0, 2.0, "C5", 0.0),  (2.0, 1.0, "D5", 0.0),  (3.0, 1.0, "F5", 0.0),
        (4.0, 2.5, "E5", 0.0),  (6.5, 0.5, "D5", 0.0),  (7.0, 1.0, "C5", 0.0),
        (8.0, 2.0, "D5", 0.0),  (10.0, 1.0, "C5", 0.0), (11.0, 1.0, "A4", 0.0),
        (12.0, 3.5, "A4", 0.0),
        (16.0, 2.0, "Bb4", 0.0),(18.0, 1.0, "C5", 0.0), (19.0, 1.0, "D5", 0.0),
        (20.0, 3.0, "C5", 0.0), (23.0, 1.0, "G4", 0.0),
        (24.0, 2.5, "A4", 0.0), (26.5, 1.5, "G4", 0.0),
        (28.0, 3.5, "E4", 0.0),
    ]
    cello_C = [
        (0.0, 4.0, "A3", 0.0),  (4.0, 4.0, "G3", 0.0),
        (8.0, 4.0, "F3", 0.0),  (12.0, 4.0, "F3", 0.0),
        (16.0, 4.0, "G3", 0.0), (20.0, 4.0, "E3", 0.0),
        (24.0, 4.0, "E3", 0.0), (28.0, 3.8, "C#3", 0.0),
    ]
    for rel_b, dur, pitch, _ in violin_C:
        violin.note(0, 20.0 * 4 + rel_b, dur * 0.96, pitch, vel=96, vibrato=0.14 if dur >= 1.5 else 0.0)
    for rel_b, dur, pitch, _ in cello_C:
        cello.note(0, 20.0 * 4 + rel_b, dur * 0.96, pitch, vel=88, vibrato=0.10)

    print("Rendering Track 3 (Mood - Kestrel Dawn) isolated stems...", flush=True)
    st = render_stems_parallel([
        ("t3_pno", piano,  0.85), ("t3_cel", cello,  0.88), ("t3_vln", violin, 0.85),
        ("t3_str", strings,0.82), ("t3_hrp", harp,   0.85),
    ])
    s_pno = convolve_reverb(eq_shelf(hpf(st["t3_pno"], 55.0), 4500.0, -1.5, kind="high"), HALL_DAWN, wet=0.34)
    s_cel = convolve_reverb(eq_peak(hpf(st["t3_cel"], 75.0), 320.0, 1.2, +2.0), HALL_DAWN, wet=0.38)
    s_vln = convolve_reverb(eq_peak(hpf(st["t3_vln"], 180.0), 2600.0, 1.3, -1.0), HALL_DAWN, wet=0.40)
    s_str = convolve_reverb(widen_stereo(hpf(st["t3_str"], 110.0), 1.26), HALL_DAWN, wet=0.44)
    s_hrp = convolve_reverb(hpf(st["t3_hrp"], 180.0), HALL_DAWN, wet=0.42)

    # Gentle stereo placement (cello warm center-left, violin warm center-right)
    s_cel = np.stack([s_cel[:, 0] * 1.12, s_cel[:, 1] * 0.88], axis=1)
    s_vln = np.stack([s_vln[:, 0] * 0.88, s_vln[:, 1] * 1.12], axis=1)

    mix = (
        0.72 * s_pno
        + 0.64 * s_cel
        + 0.56 * s_vln
        + 0.44 * s_str
        + 0.44 * s_hrp
    )
    mix = hpf(mix, 40.0)
    mix = eq_shelf(mix, 180.0, -2.5, kind="low")     # tame cello/piano low-mid mud
    mix = eq_peak(mix, 320.0, 1.0, -2.0)             # boxiness
    mix = eq_peak(mix, 2800.0, 0.9, +3.0)            # piano/violin presence
    mix = eq_shelf(mix, 6000.0, +4.5, kind="high")   # air / celesta shimmer
    return master_and_export(mix, loop_start_s, loop_len_s,
                             "Kestrel's Dawn (Quiet After the Storm)", "Mood - Kestrel Dawn", target_lufs=-15.5)


def remaster_existing(base, target_lufs):
    """Re-finalize an existing post-loudnorm master WAV (seam xfade + TP guard) without re-mixing."""
    import subprocess as _sp, json as _js
    ogg = os.path.join(REPO_BGM, f"{base}.ogg")
    j = _js.loads(_sp.run(["ffprobe", "-v", "quiet", "-print_format", "json", "-show_streams", ogg],
                          capture_output=True, text=True).stdout)
    t = {k.upper(): v for s_ in j["streams"] for k, v in s_.get("tags", {}).items()}
    ls, ll = int(t["LOOPSTART"]), int(t["LOOPLENGTH"])
    m_arr = pad_or_trim(read_wav_stereo(os.path.join(SCRATCH, f"{base}_master.wav")), ls + ll)
    return finalize_and_encode(m_arr, ls, ll, TRACK_META[base], base, None, target_lufs)


if __name__ == "__main__":
    if "--remaster" in sys.argv:
        for b in [a for a in sys.argv[1:] if a != "--remaster"]:
            remaster_existing(b, -15.5 if "Dawn" in b else -14.0)
        sys.exit(0)
    allow_sup = "--allow-superseded" in sys.argv
    args = [a for a in sys.argv[1:] if a != "--allow-superseded"]
    which = args if args else ["3"]
    if ("1" in which or "2" in which) and not allow_sup:
        raise SystemExit(
            "Tracks 1 (Battle - Kestrel Echoes) and 2 (Battle - Kestrel Last Stand) are SUPERSEDED "
            "and deleted from the game (see tools/audio/compose_kestrel_v12_reboot.py). "
            "Run without args for Track 3 (Mood - Kestrel Dawn) only, or pass --allow-superseded."
        )
    if "1" in which:
        build_track1_echoes()
    if "2" in which:
        build_track2_last_stand()
    if "3" in which:
        build_track3_dawn()
    print("ALL REQUESTED V9 ORIGINAL TRACKS COMPLETE!")
