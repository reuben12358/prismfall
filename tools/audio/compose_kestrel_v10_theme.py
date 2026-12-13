#!/usr/bin/env python3
"""
Pokémon Prismfall v10 — "Battle! Kestrel — Unbound Blade" (Battle - Kestrel Unbound.ogg)

ONE original theme for the whole Kestrel gauntlet (past + present, Fight #1, Fight #2, Aegislash).
Written after Reuben called the v9 GM-stem tracks "soulless" and pointed at GlitchxCity's
Johto Rival v.II remix (the hit "after 0:45"). The reference was measured with
tools/audio/analyze_track_arc.py and its energy arc is copied here, not its notes:

  intro (10.7 s) -> riff section A (full band) -> 8-bar breakdown (no kick / no bass, wide pads,
  Kestrel motif on piano) -> 2-bar riser + snare roll -> half-beat GAP -> DROP at 0:42.7
  (impact, crash, sub back, mono low end, supersaw hook + guitar wall + sidechain pump)
  -> half-time B -> 4-bar build -> DROP 2 a semitone up (F minor) -> C-major pivot back to E minor.

180 BPM, E minor. Loop = bars 8..80 (A .. turnaround), intro plays once.

Production: real acoustic kit one-shots (Red Zeppelin SF2, sequenced + humanised in numpy and layered
with synth kick/snare), PolyBLEP supersaw lead/pads/arp, Reese + sine sub, Karplus-Strong power-chord
guitars through tube amp + 4x12 cab (double-tracked L/R), FluidSynth orchestra (strings, brass, choir,
timpani, piano), noise riser / reverse crash / sub impact FX, kick-keyed sidechain, glue compressor and
look-ahead limiter. Output: 44.1 kHz stereo Ogg q6 with exact LOOPSTART/LOOPLENGTH.
"""
import json
import math
import os
import re
import subprocess
import sys
import zlib

import numpy as np
from scipy import signal
from scipy.ndimage import minimum_filter1d, uniform_filter1d

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import compose_kestrel_v9_ost as v9  # noqa: E402  (shared MIDI writer, amp/cab, halls, encoder)
import render_drum_bank  # noqa: E402

SR = 44100
BPM = 180.0
BEAT = 60.0 / BPM
BAR = 4 * BEAT

SCRATCH = os.path.join(v9.M_DIR, "scratch", "v10_theme")
os.makedirs(SCRATCH, exist_ok=True)
v9.SCRATCH = SCRATCH
DRUM_SF2 = "/usr/share/sounds/sf2/Red_Zeppelin_4_LV2.sf2"
DRUM_BANK = os.path.join(SCRATCH, "rz_bank.npz")
TITLE = "Battle! Kestrel - Unbound Blade"
BASE = "Battle - Kestrel Unbound"

# ---- form (bars) -------------------------------------------------------------------------------
INTRO, A_SEC, BRK, DROP1, B_SEC, BUILD2, DROP2, TURN = (0, 8), (8, 24), (24, 32), (32, 48), (48, 56), (56, 60), (60, 76), (76, 80)
LOOP_START_BAR, LOOP_END_BAR, TOTAL_BARS = 8, 80, 83
TOTAL_BEATS = TOTAL_BARS * 4
TOTAL = int(round(TOTAL_BEATS * BEAT * SR))
GAPS = [(31 * 4 + 2.5, 32 * 4), (59 * 4 + 2.5, 60 * 4)]     # silence before each drop (beats)
DROPS = [32 * 4, 60 * 4]


def S(beat):
    return int(round(beat * BEAT * SR))


NAMES = {"C": 0, "C#": 1, "Db": 1, "D": 2, "D#": 3, "Eb": 3, "E": 4, "F": 5, "F#": 6, "Gb": 6,
         "G": 7, "G#": 8, "Ab": 8, "A": 9, "A#": 10, "Bb": 10, "B": 11}


def N(s):
    if isinstance(s, (int, np.integer)):
        return int(s)
    i = 2 if len(s) > 2 and s[1] in "#b" else 1
    return NAMES[s[:i]] + 12 * (int(s[i:]) + 1)


def hz(m):
    return 440.0 * 2.0 ** ((m - 69) / 12.0)


# ---- harmony -----------------------------------------------------------------------------------
QUAL = {"M": (0, 4, 7), "m": (0, 3, 7), "7": (0, 4, 7, 10), "m7": (0, 3, 7, 10),
        "maj7": (0, 4, 7, 11), "sus4": (0, 5, 7)}


def parse_chord(sym):
    bass = None
    if "/" in sym:
        sym, bass = sym.split("/")
    i = 2 if len(sym) > 1 and sym[1] in "#b" else 1
    root = NAMES[sym[:i]]
    q = sym[i:] or "M"
    pcs = [(root + x) % 12 for x in QUAL[q]]
    return root, pcs, (NAMES[bass] if bass else root), q


PROG = {}


def setprog(start, chords):
    for k, c in enumerate(chords):
        PROG[start + k] = c


DROP_E = ["Em", "C", "D", "B", "Em", "C", "Am", "B"]
DROP_F = ["Fm", "Db", "Eb", "C", "Fm", "Db", "Bbm", "C"]
setprog(0, ["Em", "Em", "Em", "C D", "Em", "Em", "Em", "B"])
setprog(8, ["Em", "Em", "C", "D", "Em", "Em", "Am", "B", "Em", "Em", "C", "D", "Am", "C", "B", "B"])
setprog(24, ["Cmaj7", "G/B", "Am7", "Em", "C", "D", "Bsus4", "B"])
setprog(32, DROP_E + DROP_E)
setprog(48, ["C", "D", "Bm", "Em", "C", "D", "B", "B"])
setprog(56, ["C", "D", "B", "B"])
setprog(60, DROP_F + DROP_F)
setprog(76, ["C", "D", "B7", "B7"])


def chord_events(b0, b1):
    """[(beat, dur, root_pc, pcs, bass_pc, qual)] for bars [b0, b1)."""
    out = []
    for b in range(b0, b1):
        syms = PROG[b].split()
        d = 4.0 / len(syms)
        for k, s in enumerate(syms):
            r, pcs, bpc, q = parse_chord(s)
            out.append((b * 4 + k * d, d, r, pcs, bpc, q))
    return out


def chord_at(beat):
    b = int(beat // 4)
    if b not in PROG:
        return None
    for ev in chord_events(b, b + 1):
        if ev[0] <= beat < ev[0] + ev[1] + 1e-9:
            return ev
    return None


def low_note(pc, lo):
    """lowest midi note with pitch class pc that is >= lo"""
    m = lo + ((pc - lo) % 12)
    return m


def voice_lead(pcs, prev, lo=52, hi=76):
    cands = []
    base = [low_note(p, lo) for p in pcs]
    # all inversions inside range
    for rot in range(len(pcs)):
        v = sorted(base)
        for _ in range(rot):
            v = v[1:] + [v[0] + 12]
        for sh in (-12, 0, 12):
            w = [x + sh for x in v]
            if min(w) >= lo - 2 and max(w) <= hi + 2:
                cands.append(w)
    if not cands:
        cands = [sorted(base)]
    if prev is None:
        return min(cands, key=lambda w: abs(np.mean(w) - (lo + hi) / 2))
    return min(cands, key=lambda w: sum(min(abs(a - b) for b in prev) for a in w))


# ---- melodies (bar offset, beat, dur, note) ----------------------------------------------------
HOOK = [
    (0, 0, .5, "E5"), (0, .5, .5, "F#5"), (0, 1, 1, "G5"), (0, 2, .5, "B5"), (0, 2.5, 1.5, "A5"),
    (1, 0, .5, "G5"), (1, .5, .5, "F#5"), (1, 1, 1, "E5"), (1, 2, .5, "G5"), (1, 2.5, .5, "E5"), (1, 3, 1, "C5"),
    (2, 0, .5, "D5"), (2, .5, .5, "E5"), (2, 1, 1, "F#5"), (2, 2, .5, "A5"), (2, 2.5, 1.5, "D6"),
    (3, 0, .5, "B5"), (3, .5, .5, "C6"), (3, 1, .5, "B5"), (3, 1.5, .5, "A5"), (3, 2, .5, "G5"), (3, 2.5, .5, "F#5"), (3, 3, 1, "D#5"),
    (4, 0, .5, "E5"), (4, .5, .5, "F#5"), (4, 1, 1, "G5"), (4, 2, .5, "B5"), (4, 2.5, 1.5, "A5"),
    (5, 0, .5, "G5"), (5, .5, .5, "A5"), (5, 1, 1, "B5"), (5, 2, .5, "C6"), (5, 2.5, 1.5, "B5"),
    (6, 0, .5, "A5"), (6, .5, .5, "B5"), (6, 1, 1, "C6"), (6, 2, .5, "E6"), (6, 2.5, .5, "D6"), (6, 3, 1, "C6"),
    (7, 0, 1.5, "D#6"), (7, 1.5, .5, "E6"), (7, 2, 2, "F#6"),
]
HOOK_END = HOOK[:-3] + [(7, 0, 1, "F#6"), (7, 1, 1, "D#6"), (7, 2, 2, "B5")]

VERSE = [
    (0, 0, 1.5, "B4"), (0, 1.5, .5, "A4"), (0, 2, 1, "G4"), (0, 3, 1, "E4"),
    (1, 0, .5, "F#4"), (1, .5, .5, "G4"), (1, 1, .5, "A4"), (1, 1.5, 2.5, "B4"),
    (2, 0, 1.5, "C5"), (2, 1.5, .5, "B4"), (2, 2, 1, "G4"), (2, 3, 1, "E4"),
    (3, 0, .5, "F#4"), (3, .5, .5, "G4"), (3, 1, .5, "A4"), (3, 1.5, 1.5, "D5"), (3, 3, 1, "A4"),
    (4, 0, 1.5, "B4"), (4, 1.5, .5, "A4"), (4, 2, 1, "G4"), (4, 3, .5, "B4"), (4, 3.5, .5, "E5"),
    (5, 0, 2, "E5"), (5, 2, .5, "D5"), (5, 2.5, .5, "B4"), (5, 3, 1, "G4"),
    (6, 0, 1.5, "A4"), (6, 1.5, .5, "B4"), (6, 2, 1, "C5"), (6, 3, 1, "E5"),
    (7, 0, 2, "D#5"), (7, 2, 1, "F#5"), (7, 3, 1, "B4"),
]
VERSE_2 = VERSE[:17] + [
    (4, 0, 1.5, "C5"), (4, 1.5, .5, "B4"), (4, 2, 1, "A4"), (4, 3, 1, "E5"),        # Am
    (5, 0, 1.5, "G5"), (5, 1.5, .5, "F#5"), (5, 2, 1, "E5"), (5, 3, 1, "C5"),       # C
    (6, 0, 4, "B4"),                                                                # B
    (7, 0, 2, "D#5"), (7, 2, 2, "F#5"),                                             # B
]
# Kestrel's v9 leitmotif (E-B-C-B-A-G-F#-G-B), slowed for the breakdown
BRK_MOTIF = [
    (0, 0, 1, "E5"), (0, 1, 1, "B5"), (0, 2, 2, "C6"),
    (1, 0, 1, "B5"), (1, 1, 1, "A5"), (1, 2, 2, "G5"),
    (2, 0, 1.5, "F#5"), (2, 1.5, .5, "G5"), (2, 2, 2, "B5"),
    (3, 0, 4, "E5"),
    (4, 0, 1, "E5"), (4, 1, 1, "B5"), (4, 2, 2, "C6"),
    (5, 0, 1, "D6"), (5, 1, 1, "C6"), (5, 2, 2, "A5"),
    (6, 0, 4, "B5"),
]
B_MELODY = [
    (0, 0, 3, "G5"), (0, 3, 1, "E5"),
    (1, 0, 3, "F#5"), (1, 3, 1, "A5"),
    (2, 0, 3, "B5"), (2, 3, .5, "A5"), (2, 3.5, .5, "F#5"),
    (3, 0, 4, "G5"),
    (4, 0, 3, "C6"), (4, 3, 1, "B5"),
    (5, 0, 3, "A5"), (5, 3, 1, "D6"),
    (6, 0, 4, "D#6"),
    (7, 0, 2, "F#6"), (7, 2, 2, "D#6"),
]


def place(mel, bar0, transpose=0):
    return [(bar0 * 4 + b * 4 + x, d, N(nm) + transpose) for (b, x, d, nm) in mel]


# ---- DSP primitives -----------------------------------------------------------------------------
def blep_saw(freqs, phase0=0.0):
    dt = freqs / SR
    ph = (phase0 + np.cumsum(dt)) % 1.0
    y = 2.0 * ph - 1.0
    m = ph < dt
    t = ph[m] / dt[m]
    y[m] -= t + t - t * t - 1.0
    m = ph > 1.0 - dt
    t = (ph[m] - 1.0) / dt[m]
    y[m] -= t * t + t + t + 1.0
    return y


def pitch_curve(n_s, m, prev=None, glide=0.0, vib=0.0, vib_rate=5.6, vib_delay=0.22):
    t = np.arange(n_s) / SR
    semis = np.full(n_s, float(m))
    if prev is not None and glide > 0:
        semis += (prev - m) * np.exp(-t / glide)
    if vib > 0:
        ramp = np.clip((t - vib_delay) / 0.35, 0.0, 1.0)
        semis += vib * ramp * np.sin(2 * np.pi * vib_rate * t)
    return 440.0 * 2.0 ** ((semis - 69.0) / 12.0)


def env_adsr(gate_s, a, d, s, r):
    g = max(1, gate_s)
    rs = max(1, int(r * SR))
    t = np.arange(g) / SR
    e = np.where(t < a, t / max(a, 1e-6), s + (1 - s) * np.exp(-(t - a) / max(d, 1e-6)))
    last = e[-1]
    rel = last * np.exp(-np.arange(rs) / SR / (r / 4.0))
    rel *= np.linspace(1.0, 0.0, rs)
    return np.concatenate([e, rel])


def add(buf, idx, seg):
    if idx >= buf.shape[0]:
        return
    if idx < 0:
        seg = seg[-idx:]
        idx = 0
    e = min(buf.shape[0], idx + seg.shape[0])
    buf[idx:e] += seg[:e - idx]


def pan_gains(p):
    a = (p + 1.0) * 0.25 * math.pi
    return math.cos(a), math.sin(a)


def sos_lp(fc, order=2):
    return signal.butter(order, min(fc, SR * 0.45) / (SR / 2), btype="lowpass", output="sos")


def sos_hp(fc, order=2):
    return signal.butter(order, fc / (SR / 2), btype="highpass", output="sos")


def filt(x, sos):
    return signal.sosfilt(sos, x, axis=0)


def sweep_lp(x, fc_curve, block=512):
    """time-varying 2nd-order low-pass (fc per sample, applied blockwise with carried state)."""
    y = np.zeros_like(x)
    zi = None
    for s in range(0, x.shape[0], block):
        e = min(x.shape[0], s + block)
        fc = float(np.clip(fc_curve[s], 40.0, SR * 0.45))
        sos = sos_lp(fc)
        if zi is None:
            zi = np.zeros((sos.shape[0], 2, x.shape[1]))
        y[s:e], zi = signal.sosfilt(sos, x[s:e], axis=0, zi=zi)
    return y


def gap_mask():
    m = np.ones(TOTAL)
    f = int(0.008 * SR)
    for g0, g1 in GAPS:
        a, b = S(g0), S(g1)
        m[a:b] = 0.0
        m[a - f:a] = np.minimum(m[a - f:a], np.linspace(1, 0, f))
    return m[:, None]


def rms_db(x, a=None, b=None):
    seg = x[a:b] if a is not None else x
    return 20 * np.log10(np.sqrt(np.mean(seg ** 2)) + 1e-12)


def norm_to(x, target_db, a, b):
    cur = rms_db(x, a, b)
    return x * 10 ** ((target_db - cur) / 20.0)


# ---- synth voices ------------------------------------------------------------------------------
RNG = np.random.default_rng(1806)


def supersaw_note(m, dur_b, voices=7, detune=16.0, prev=None, glide=0.0, vib=0.0, adsr=(0.004, 0.15, 0.78, 0.09),
                  spread=0.85, sub_oct=0.0, bright=1.0):
    gate = S(dur_b)
    env = env_adsr(gate, *adsr)
    n_s = env.shape[0]
    fr = pitch_curve(n_s, m, prev, glide, vib)
    out = np.zeros((n_s, 2))
    offs = np.linspace(-1.0, 1.0, voices)
    for k, o in enumerate(offs):
        cents = detune * o * (0.6 + 0.4 * abs(o))
        y = blep_saw(fr * 2 ** (cents / 1200.0), RNG.random())
        w = 1.0 if k == voices // 2 else 0.72
        gl, gr = pan_gains(o * spread)
        out[:, 0] += y * w * gl
        out[:, 1] += y * w * gr
    out /= voices * 0.62
    if sub_oct > 0:
        y = blep_saw(fr * 0.5, RNG.random()) * sub_oct
        out += y[:, None] * 0.7
    return out * env[:, None]


def pluck_note(m, dur_b, decay=0.16, bright_tau=0.04):
    gate = S(dur_b)
    n_s = gate + int(0.05 * SR)
    t = np.arange(n_s) / SR
    fr = np.full(n_s, hz(m))
    a = blep_saw(fr * 2 ** (-7 / 1200), RNG.random())
    b = blep_saw(fr * 2 ** (7 / 1200), RNG.random())
    raw = np.stack([a, b], axis=1)
    dark = filt(raw, sos_lp(1800))
    env = np.exp(-t / decay) * np.minimum(1, t / 0.002)
    env[gate:] *= np.linspace(1, 0, n_s - gate)
    bright = np.exp(-t / bright_tau)[:, None]
    return (dark * (1 - bright) + raw * bright) * env[:, None]


def ks_string(freq, dur_s, decay, bright, amp, rng):
    """Karplus-Strong plucked string, vectorised one period at a time."""
    Np = max(2, int(round(SR / freq - 0.5)))
    L = max(Np + 2, int(dur_s * SR))
    y = np.zeros(L + Np)
    exc = rng.uniform(-1, 1, Np)
    exc = signal.lfilter([bright], [1, -(1 - bright)], exc)
    y[:Np] = exc * amp
    for s in range(Np, L + Np, Np):
        prev = y[s - Np:s]
        pm1 = np.empty(Np)
        pm1[0] = y[s - Np - 1] if s - Np - 1 >= 0 else 0.0
        pm1[1:] = y[s - Np:s - 1]
        blk = decay * 0.5 * (prev + pm1)
        e = min(s + Np, L + Np)
        y[s:e] = blk[:e - s]
    return y[:L]


def power_chord_di(root_m, dur_b, mute, vel, rng, strings=(0, 7, 12)):
    dur_s = dur_b * BEAT
    ring = dur_s + (0.03 if mute else 0.12)
    out = None
    for k, iv in enumerate(strings):
        st = ks_string(hz(root_m + iv), ring, 0.985 if mute else 0.9985, 0.35 if mute else 0.6, vel, rng)
        off = int((0.004 * k + rng.uniform(0, 0.002)) * SR)
        st = np.concatenate([np.zeros(off), st])[:len(st)]
        out = st if out is None else out[:len(st)] + st[:len(out)]
    t = np.arange(len(out)) / SR
    if mute:
        out *= np.exp(-t / 0.085)
    g = int(dur_s * SR)
    if g < len(out):
        rl = len(out) - g
        out[g:] *= np.linspace(1, 0, rl)
    return out


# ---- FluidSynth orchestra -----------------------------------------------------------------------
class Orch:
    def __init__(self):
        self.st = {name: v9.StemBuilder(BPM, TOTAL_BEATS, seed=zlib.crc32(name.encode()) & 0xFFFF) for name in
                   ("strings", "stacc", "brass", "choir", "timp", "piano")}
        self.st["strings"].setup(0, 48, vol=112, expr=110)
        self.st["strings"].setup(1, 49, vol=100, expr=110)
        self.st["stacc"].setup(0, 48, vol=118)
        self.st["brass"].setup(0, 61, vol=116)
        self.st["brass"].setup(1, 57, vol=104)
        self.st["choir"].setup(0, 52, vol=112)
        self.st["timp"].setup(0, 47, vol=120)
        self.st["piano"].setup(0, 0, vol=118)

    def render(self):
        jobs = [(f"v10_{k}", b, 0.7) for k, b in self.st.items()]
        res = v9.render_stems_parallel(jobs, max_workers=2)
        return {k[4:]: v9.pad_or_trim(v, TOTAL) for k, v in res.items()}


# ---- drums --------------------------------------------------------------------------------------
class Drums:
    LAYERS = (60, 90, 120)
    GROUP = {36: "kick", 38: "snare", 40: "snare", 37: "snare", 42: "hats", 44: "hats", 46: "hats",
             41: "toms", 43: "toms", 45: "toms", 47: "toms", 48: "toms", 50: "toms",
             49: "cym", 57: "cym", 51: "ride", 53: "ride", 55: "cym", 52: "cym", 59: "ride"}

    def __init__(self):
        if not os.path.exists(DRUM_BANK):
            render_drum_bank.render_bank(DRUM_SF2, DRUM_BANK,
                                         [36, 37, 38, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 55, 57, 59])
        z = np.load(DRUM_BANK)
        self.bank = {k: z[k].astype(np.float64) for k in z.files}
        self.bus = {g: np.zeros((TOTAL, 2)) for g in set(self.GROUP.values())}
        self.kicks = []            # beats, for sidechain + synth kick
        self.snares = []
        self.rng = np.random.default_rng(77)

    def hit(self, note, beat, vel=100, jitter=0.004):
        lay = min(self.LAYERS, key=lambda L: abs(L - vel) if L >= vel else 999 + vel - L)
        smp = self.bank.get(f"n{note}_v{lay}")
        if smp is None or len(smp) == 0:
            return
        amp = (vel / lay) ** 1.3
        j = self.rng.normal(0, jitter) if jitter else 0.0
        idx = S(beat) + int(j * SR)
        if note == 36:
            self.kicks.append((beat, vel))
            idx = S(beat)
        if note == 38:
            self.snares.append((beat, vel))
        add(self.bus[self.GROUP[note]], idx, smp * amp)

    def roll(self, b0, b1, v0, v1, steps):
        """snare roll from beat b0 to b1; steps = [(until_beat, interval)]"""
        b = b0
        for until, iv in steps:
            while b < until - 1e-6 and b < b1 - 1e-6:
                v = v0 + (v1 - v0) * (b - b0) / max(1e-6, (b1 - b0))
                self.hit(38, b, int(v), jitter=0.002)
                b += iv


def synth_kick(total, kicks, gain=1.0, long=False):
    out = np.zeros(total)
    dur = int((0.42 if long else 0.30) * SR)
    t = np.arange(dur) / SR
    fr = 48.0 + 120.0 * np.exp(-t / 0.028)
    body = np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.exp(-t / (0.16 if long else 0.10))
    click = np.random.default_rng(3).standard_normal(dur) * np.exp(-t / 0.0025) * 0.25
    k = np.tanh((body + click) * 1.6) * np.minimum(1, t / 0.001)
    for b, v in kicks:
        add(out, S(b), k * gain * (v / 127.0))
    return np.stack([out, out], axis=1)


def synth_snare(total, snares, gain=1.0):
    rng = np.random.default_rng(11)
    out = np.zeros(total)
    dur = int(0.22 * SR)
    t = np.arange(dur) / SR
    body = np.sin(2 * np.pi * np.cumsum(190 + 80 * np.exp(-t / 0.012)) / SR) * np.exp(-t / 0.05)
    nz = signal.sosfilt(signal.butter(2, [1500 / (SR / 2), 9000 / (SR / 2)], btype="band", output="sos"),
                        rng.standard_normal(dur)) * np.exp(-t / 0.09)
    s = np.tanh((0.6 * body + 1.1 * nz) * 1.4)
    for b, v in snares:
        add(out, S(b), s * gain * (v / 127.0) ** 1.5)
    return np.stack([out, out], axis=1)


# ---- composition ---------------------------------------------------------------------------------
def compose():
    D = Drums()
    O = Orch()
    lead = np.zeros((TOTAL, 2))      # drop supersaw hook
    vlead = np.zeros((TOTAL, 2))     # verse saw lead
    pads = np.zeros((TOTAL, 2))
    pads_brk = np.zeros((TOTAL, 2))
    arp = np.zeros((TOTAL, 2))
    reese = np.zeros((TOTAL, 2))
    sub = np.zeros((TOTAL, 2))
    gtrL = np.zeros(TOTAL)
    gtrR = np.zeros(TOTAL)
    fx = np.zeros((TOTAL, 2))
    rngL, rngR = np.random.default_rng(5), np.random.default_rng(9)

    # ---------- helpers ----------
    def play_lead(buf, notes, kind="ss", vel=1.0, oct_double=False):
        prev, prev_end = None, -9
        for (b, d, m) in notes:
            legato = abs(b - prev_end) < 0.02
            if kind == "ss":
                seg = supersaw_note(m, d * 0.96, voices=7, detune=17, prev=prev if legato else None, glide=0.028,
                                    vib=0.22 if d >= 1.0 else 0.0, sub_oct=0.0)
                if oct_double:
                    seg = seg + 0.45 * supersaw_note(m - 12, d * 0.96, voices=5, detune=12)
            else:
                seg = supersaw_note(m, d * 0.98, voices=2, detune=6, prev=prev if legato else None, glide=0.04,
                                    vib=0.3 if d >= 1.0 else 0.0, adsr=(0.008, 0.2, 0.85, 0.12), spread=0.3)
            add(buf, S(b), seg * vel)
            prev, prev_end = m, b + d

    def play_pads(buf, b0, b1, lo=52, hi=74, adsr=(0.03, 0.4, 0.85, 0.35), vel=1.0, voices=7, detune=24):
        prev = None
        for (b, d, r, pcs, bpc, q) in chord_events(b0, b1):
            v = voice_lead(pcs, prev, lo, hi)
            prev = v
            for m in v:
                add(buf, S(b), vel * supersaw_note(m, d, voices=voices, detune=detune, adsr=adsr, spread=1.0) / len(v) * 1.6)

    def bass_line(b0, b1, pattern="8ths", vel=1.0):
        for (b, d, r, pcs, bpc, q) in chord_events(b0, b1):
            root = low_note(bpc, 28)
            if pattern == "8ths":
                steps = [(b + x * 0.5, 0.46) for x in range(int(d * 2))]
            elif pattern == "gallop":
                steps = []
                for q_ in range(int(d)):
                    steps += [(b + q_, 0.46), (b + q_ + 0.5, 0.22), (b + q_ + 0.75, 0.22)]
            elif pattern == "half":
                steps = [(b, d * 0.95)]
            else:
                steps = [(b, 1.9), (b + 2.5, 1.4)] if d >= 4 else [(b, d * 0.95)]
            for k, (sb, sd) in enumerate(steps):
                m = root
                gate = S(sd)
                n_s = gate + int(0.02 * SR)
                t = np.arange(n_s) / SR
                e = np.minimum(1, t / 0.003)
                e[gate:] *= np.linspace(1, 0, n_s - gate)
                f0 = np.full(n_s, hz(m + 12))
                rs = (blep_saw(f0 * 2 ** (-11 / 1200), RNG.random()) + blep_saw(f0 * 2 ** (11 / 1200), RNG.random())
                      + 0.6 * blep_saw(f0 * 0.5, RNG.random()))
                add(reese, S(sb), np.stack([rs, rs], 1) * (e * vel * 0.5)[:, None])
                sn = np.sin(2 * np.pi * hz(m) * t)
                add(sub, S(sb), np.stack([sn, sn], 1) * (e * vel)[:, None])

    def guitars(b0, b1, style, vel=0.9, mute_override=None):
        for (b, d, r, pcs, bpc, q) in chord_events(b0, b1):
            root = low_note(r, 40)
            minor_third = 3 in [((p - r) % 12) for p in pcs]
            steps = []
            if style == "gallop":
                for q_ in range(int(d)):
                    steps += [(b + q_, 0.45, True), (b + q_ + 0.5, 0.23, True), (b + q_ + 0.75, 0.23, True)]
                steps[0] = (b, 0.9, False)
            elif style == "wall8":
                steps = [(b + x * 0.5, 0.48, False) for x in range(int(d * 2))]
            elif style == "chug16":
                steps = [(b + x * 0.25, 0.23, True) for x in range(int(d * 4))]
                steps[0] = (b, 0.48, False)
            elif style == "sustain":
                steps = [(b, d * 0.98, False)]
            elif style == "half":
                steps = [(b, 1.9, False), (b + 2.5, 0.23, True), (b + 2.75, 0.23, True), (b + 3, 0.95, False)] if d >= 4 else [(b, d, False)]
            for (sb, sd, mute) in steps:
                if mute_override is not None:
                    mute = mute_override
                strs = (0, 7, 12) if not mute else (0, 7)
                for buf, rg, jit in ((gtrL, rngL, 0.0), (gtrR, rngR, 0.006)):
                    di = power_chord_di(root, sd, mute, vel * (0.9 if mute else 1.0), rg, strs)
                    add(buf, S(sb) + int(rg.uniform(-jit, jit) * SR), di)

    def arp16(b0, b1, vel=1.0, octs=(64, 88)):
        for (b, d, r, pcs, bpc, q) in chord_events(b0, b1):
            tones = sorted({low_note(p, octs[0]) for p in pcs} | {low_note(p, octs[0]) + 12 for p in pcs})
            seq = tones + tones[-2:0:-1]
            for k in range(int(d * 4)):
                m = seq[k % len(seq)]
                add(arp, S(b + k * 0.25), pluck_note(m, 0.24) * vel * (1.0 if k % 4 == 0 else 0.75))

    def strings_chords(b0, b1, ch=0, lo=55, hi=79, vel=84, dur_scale=1.0, oct_bass=True):
        prev = None
        for (b, d, r, pcs, bpc, q) in chord_events(b0, b1):
            v = voice_lead(pcs, prev, lo, hi)
            prev = v
            for m in v:
                O.st["strings"].note(ch, b, d * dur_scale, m, vel=vel, vel_jit=6)
            if oct_bass:
                O.st["strings"].note(ch, b, d * dur_scale, low_note(bpc, 40), vel=vel, vel_jit=6)

    def brass_stabs(b0, b1, vel=100, hits=(0.0,)):
        prev = None
        for (b, d, r, pcs, bpc, q) in chord_events(b0, b1):
            v = voice_lead(pcs, prev, 55, 74)
            prev = v
            for h in hits:
                if h < d:
                    for m in v:
                        O.st["brass"].note(0, b + h, 0.45, m, vel=vel, vel_jit=5)
                    O.st["brass"].note(1, b + h, 0.45, low_note(bpc, 40), vel=vel, vel_jit=5)

    def rock_beat(b0, b1, crash_every=4, fill_every=8, kick=(0, 1.5, 2), snare=(1, 3), hat="8ths", vel=1.0):
        for bar in range(b0, b1):
            k = bar - b0
            base = bar * 4
            fill = fill_every and (k % fill_every == fill_every - 1)
            if crash_every and k % crash_every == 0:
                D.hit(49 if (k // crash_every) % 2 == 0 else 57, base, 118)
            for x in kick:
                if fill and x >= 2:
                    continue
                D.hit(36, base + x, int(112 * vel))
            for x in snare:
                if fill and x >= 2:
                    continue
                D.hit(38, base + x, int((118 if x in (1, 3) else 96) * vel))
            if hat == "8ths":
                for x in range(8):
                    if fill and x >= 4:
                        continue
                    D.hit(42, base + x * 0.5, 92 if x % 2 == 0 else 70)
            elif hat == "ride":
                for x in range(8):
                    D.hit(51 if x % 2 else 53, base + x * 0.5, 96 if x % 2 == 0 else 74)
            elif hat == "crashride":
                for x in range(4):
                    if fill and x >= 2:
                        continue
                    if not (x == 0 and crash_every and k % crash_every == 0):
                        D.hit(49 if x % 2 == 0 else 57, base + x, 92)
                    D.hit(46, base + x + 0.5, 80)
            if fill:
                toms = [50, 50, 48, 48, 47, 45, 43, 41]
                for i, tn in enumerate(toms):
                    D.hit(tn if i % 2 == 0 else 38, base + 2 + i * 0.25, 100 + i * 3)
                D.hit(36, base + 2, 110)
                D.hit(36, base + 3, 110)

    # ================= INTRO (bars 0-7) =================
    # bars 0-1: chromatic cascade (strings staccato + pluck), timpani roll, reverse swell into bar 2
    for g in range(8):
        start = N("E6") - g
        for k in range(4):
            bt = g * 1.0 + k * 0.25
            m = start - k
            O.st["stacc"].note(0, bt, 0.22, m, vel=92 + g * 3)
            O.st["stacc"].note(0, bt, 0.22, m - 12, vel=86 + g * 3)
            add(arp, S(bt), pluck_note(m, 0.22) * 0.9)
    for k in range(32):
        O.st["timp"].note(0, k * 0.25, 0.25, N("E2"), vel=50 + k * 2)
    # bars 2-3: unison stabs
    stab_hits = [(8, "Em"), (8.75, "Em"), (9.5, "Em"), (10.5, "Em"), (11, "Em"), (12, "C"), (13.5, "C"), (14, "D"), (15, "D"), (15.5, "D")]
    for (bt, sym) in stab_hits:
        r, pcs, bpc, q = parse_chord(sym)
        v = voice_lead(pcs, None, 55, 74)
        for m in v + [low_note(r, 43)]:
            O.st["brass"].note(0, bt, 0.4, m, vel=118)
            O.st["stacc"].note(0, bt, 0.3, m + 12, vel=110)
        O.st["brass"].note(1, bt, 0.4, low_note(r, 40), vel=118)
        O.st["timp"].note(0, bt, 0.5, low_note(r, 40), vel=120)
        D.hit(36, bt, 120)
        D.hit(49 if bt in (8, 12) else 57, bt, 112) if bt in (8, 12, 14) else D.hit(41, bt, 115)
        for buf, rg in ((gtrL, rngL), (gtrR, rngR)):
            add(buf, S(bt), power_chord_di(low_note(r, 40), 0.45, False, 1.0, rg))
        bass_hit = low_note(r, 28)
        n_s = S(0.45)
        t = np.arange(n_s) / SR
        add(sub, S(bt), np.stack([np.sin(2 * np.pi * hz(bass_hit) * t)] * 2, 1) * np.exp(-t / 0.2)[:, None])
    # bars 4-7: riff build
    guitars(16, 24, "gallop", 0.95)
    bass_line(16, 24, "gallop", 0.9)
    arp16(16, 24, 0.7)
    for bar in (4, 5):
        for x in range(8):
            D.hit(41 if x % 2 == 0 else 43, bar * 4 + x * 0.5, 96 + x * 2)
        D.hit(36, bar * 4, 115)
        D.hit(36, bar * 4 + 2, 108)
    rock_beat(6, 8, crash_every=2, fill_every=2)
    strings_chords(16, 24, vel=78)

    # ================= A (bars 8-23) =================
    a0 = A_SEC[0]
    guitars(a0, a0 + 16, "gallop", 0.95)
    bass_line(a0, a0 + 16, "gallop", 0.95)
    rock_beat(a0, a0 + 16)
    play_lead(vlead, place(VERSE, a0), kind="mono", vel=0.9)
    play_lead(vlead, place(VERSE_2, a0 + 8), kind="mono", vel=0.95)
    for (b, d, m) in place(VERSE, a0) + place(VERSE_2, a0 + 8):
        O.st["brass"].note(0, b, d * 0.95, m, vel=96, vel_jit=6, vibrato=0.12)
        O.st["brass"].note(1, b, d * 0.95, m - 12, vel=88, vel_jit=6)
    arp16(a0 + 8, a0 + 16, 0.55)
    strings_chords(a0, a0 + 16, vel=74)
    play_pads(pads, a0, a0 + 16, vel=0.55)

    # ================= BREAKDOWN (bars 24-31) =================
    k0 = BRK[0]
    play_pads(pads_brk, k0, k0 + 8, lo=48, hi=76, adsr=(0.6, 0.8, 0.9, 1.2), vel=1.0, voices=7, detune=30)
    for (b, d, m) in place(BRK_MOTIF, k0):
        O.st["piano"].note(0, b, d * 1.1, m, vel=84, vel_jit=6)
        O.st["piano"].note(0, b, d * 1.1, m - 12, vel=70, vel_jit=6)
        if b >= (k0 + 4) * 4:
            O.st["strings"].note(1, b, d, m, vel=80, vel_jit=4)
    for (b, d, r, pcs, bpc, q) in chord_events(k0, k0 + 8):
        O.st["piano"].note(0, b, d, low_note(bpc, 36), vel=66)
        O.st["piano"].note(0, b + 2, 2, low_note(bpc, 36) + 7, vel=58)
        O.st["choir"].note(0, b, d, low_note(pcs[1 if len(pcs) > 1 else 0], 60), vel=70)
        O.st["choir"].note(0, b, d, low_note(r, 55), vel=66)
    # riser bars 30-31: kick quarters -> 8ths, snare 8ths -> 16ths -> 32nds, timpani roll
    for x in range(4):
        D.hit(36, 30 * 4 + x, 100 + x * 4)
    for x in range(5):
        D.hit(36, 31 * 4 + x * 0.5, 112)
    D.roll(30 * 4, 31 * 4 + 2.5, 60, 124, [(30 * 4 + 2, 0.5), (31 * 4, 0.25), (31 * 4 + 1.5, 0.125), (31 * 4 + 2.5, 0.0625)])
    for k in range(int(2.5 * 8 + 32)):
        bt = 30 * 4 + k * 0.125
        if bt >= 31 * 4 + 2.5:
            break
        O.st["timp"].note(0, bt, 0.125, N("B2"), vel=int(40 + 80 * (bt - 120) / 6.5))
    riser(fx, 30 * 4 - 4, 31 * 4 + 2.5)
    rev_crash(fx, D, DROPS[0], 1.5)

    # ================= DROP 1 (bars 32-47) =================
    def drop(b0, transpose, intensity=1.0):
        hook = place(HOOK, b0, transpose) + place(HOOK_END, b0 + 8, transpose)
        play_lead(lead, hook, kind="ss", vel=1.0, oct_double=True)
        for (b, d, m) in hook:
            O.st["strings"].note(1, b, d, m, vel=100, vel_jit=5)
            O.st["strings"].note(1, b, d, m - 12, vel=92, vel_jit=5)
        guitars(b0, b0 + 16, "wall8", 1.0)
        bass_line(b0, b0 + 16, "8ths", 1.0)
        play_pads(pads, b0, b0 + 16, vel=1.0)
        strings_chords(b0, b0 + 16, vel=92)
        brass_stabs(b0, b0 + 16, vel=110, hits=(0.0, 1.5))
        rock_beat(b0, b0 + 16, crash_every=4, fill_every=8, kick=(0, 1.5, 2, 3.5) if intensity > 1 else (0, 1.5, 2),
                  hat="crashride")
        for (b, d, r, pcs, bpc, q) in chord_events(b0, b0 + 16):
            O.st["choir"].note(0, b, d, low_note(pcs[0], 60), vel=int(78 * intensity))
            O.st["choir"].note(0, b, d, low_note(pcs[-1] if len(pcs) > 2 else pcs[0], 64), vel=int(74 * intensity))
        impact(fx, D, b0 * 4)
        O.st["timp"].note(0, b0 * 4, 1.0, low_note(parse_chord(PROG[b0])[0], 40), vel=127)

    drop(DROP1[0], 0, 1.0)

    # ================= B (half-time, bars 48-55) =================
    s0 = B_SEC[0]
    guitars(s0, s0 + 8, "half", 1.0)
    bass_line(s0, s0 + 8, "half2", 1.0)
    for bar in range(s0, s0 + 8):
        base = bar * 4
        if (bar - s0) % 4 == 0:
            D.hit(57, base, 115)
        D.hit(36, base, 118)
        D.hit(36, base + 2.5, 104)
        D.hit(38, base + 2, 122)
        for x in range(8):
            D.hit(51 if x % 2 else 53, base + x * 0.5, 90 if x % 2 == 0 else 70)
    for k in range(4):
        D.hit([50, 48, 45, 41][k], (s0 + 7) * 4 + 2 + k * 0.5, 110)
    mel = place(B_MELODY, s0)
    play_lead(vlead, mel, kind="mono", vel=0.85)
    for (b, d, m) in mel:
        O.st["strings"].note(1, b, d, m, vel=104, vel_jit=4)
        O.st["strings"].note(1, b, d, m - 12, vel=98, vel_jit=4)
        O.st["brass"].note(1, b, d, m - 24, vel=92)
    strings_chords(s0, s0 + 8, vel=88)
    play_pads(pads, s0, s0 + 8, vel=0.8)
    for (b, d, r, pcs, bpc, q) in chord_events(s0, s0 + 8):
        O.st["choir"].note(0, b, d, low_note(pcs[0], 57), vel=80)
        O.st["choir"].note(0, b, d, low_note(pcs[1], 62), vel=78)

    # ================= BUILD 2 (bars 56-59) =================
    u0 = BUILD2[0]
    play_pads(pads_brk, u0, u0 + 4, lo=52, hi=76, adsr=(0.2, 0.5, 0.9, 0.6), vel=0.9, detune=28)
    arp16(u0, u0 + 4, 0.7, octs=(66, 90))
    strings_chords(u0, u0 + 4, vel=90, oct_bass=False)
    for bar in range(u0, u0 + 2):
        for x in range(4):
            D.hit(36, bar * 4 + x, 108)
    for x in range(8):
        D.hit(36, (u0 + 2) * 4 + x * 0.5, 112)
    for x in range(5):
        D.hit(36, (u0 + 3) * 4 + x * 0.5, 116)
    D.roll(u0 * 4, (u0 + 3) * 4 + 2.5, 56, 126,
           [(u0 * 4 + 4, 1.0), ((u0 + 1) * 4 + 4, 0.5), ((u0 + 2) * 4 + 4, 0.25), ((u0 + 3) * 4 + 1.5, 0.125), ((u0 + 3) * 4 + 2.5, 0.0625)])
    for k in range(int(14.5 * 8)):
        bt = u0 * 4 + k * 0.125
        if bt >= (u0 + 3) * 4 + 2.5:
            break
        O.st["timp"].note(0, bt, 0.125, N("B2"), vel=int(40 + 85 * (bt - u0 * 4) / 14.5))
    for (b, d, m) in place([(0, 0, 4, "B4"), (1, 0, 4, "C5"), (2, 0, 2, "D#5"), (2, 2, 2, "F#5"), (3, 0, 2.5, "B5")], u0):
        O.st["brass"].note(0, b, d, m, vel=100)
        O.st["choir"].note(0, b, d, m, vel=84)
    riser(fx, u0 * 4, (u0 + 3) * 4 + 2.5)
    rev_crash(fx, D, DROPS[1], 1.5)

    # ================= DROP 2 (F minor, bars 60-75) =================
    drop(DROP2[0], 1, 1.25)
    arp16(DROP2[0], DROP2[0] + 16, 0.6, octs=(69, 93))
    for bar in (DROP2[0] + 6, DROP2[0] + 14):          # double-kick climaxes
        for x in range(16):
            D.hit(36, bar * 4 + x * 0.25, 92 + (x % 2) * 10)

    # ================= TURNAROUND (bars 76-79) -> loops to A =================
    t0 = TURN[0]
    turn_hits = [(t0 * 4, "C"), (t0 * 4 + 1.5, "C"), (t0 * 4 + 3, "C"), (t0 * 4 + 4, "D"), (t0 * 4 + 5.5, "D"), (t0 * 4 + 7, "D")]
    for (bt, sym) in turn_hits:
        r, pcs, bpc, q = parse_chord(sym)
        for m in voice_lead(pcs, None, 55, 74):
            O.st["brass"].note(0, bt, 0.45, m, vel=116)
            O.st["stacc"].note(0, bt, 0.3, m + 12, vel=104)
        O.st["brass"].note(1, bt, 0.45, low_note(r, 40), vel=116)
        D.hit(36, bt, 120)
        D.hit(57 if bt == t0 * 4 else 41, bt, 112)
    guitars(t0, t0 + 2, "chug16", 0.9)
    guitars(t0 + 2, t0 + 4, "gallop", 0.95)
    bass_line(t0, t0 + 2, "8ths", 0.9)
    bass_line(t0 + 2, t0 + 4, "gallop", 0.95)
    rock_beat(t0 + 2, t0 + 4, crash_every=2, fill_every=2)
    strings_chords(t0, t0 + 4, vel=90)
    play_pads(pads, t0, t0 + 4, vel=0.7)
    for k in range(16):           # rising run into the loop point (mirror of the intro cascade)
        m = N("B4") + [0, 2, 3, 5, 7, 8, 10, 11, 12, 14, 15, 17, 19, 20, 22, 23][k]
        O.st["stacc"].note(0, (t0 + 3) * 4 + k * 0.25, 0.22, m, vel=90 + k * 2)
        add(arp, S((t0 + 3) * 4 + k * 0.25), pluck_note(m, 0.22) * 0.8)
    for (b, d, m) in place([(0, 0, 4, "E5"), (1, 0, 4, "F#5"), (2, 0, 4, "D#5"), (3, 0, 4, "F#5")], t0):
        play_lead(vlead, [(b, d, m)], kind="mono", vel=0.8)
        O.st["strings"].note(1, b, d, m, vel=96)

    # ---- render & mix ----
    orch = O.render()
    return dict(D=D, orch=orch, lead=lead, vlead=vlead, pads=pads, pads_brk=pads_brk, arp=arp,
                reese=reese, sub=sub, gtrL=gtrL, gtrR=gtrR, fx=fx)


def riser(fx, b0, b1):
    a, b = S(b0), S(b1)
    n_s = b - a
    t = np.linspace(0, 1, n_s)
    noise = RNG.standard_normal((n_s, 2))
    fc = 300 * (9000 / 300) ** (t ** 1.6)
    nz = sweep_lp(filt(noise, sos_hp(250)), np.concatenate([fc, fc[-1:]]))
    amp = (t ** 2.2)[:, None]
    fr = 110.0 * 2 ** (t * 2.0)      # two-octave pitch climb
    saw = blep_saw(fr) * 0.25 + blep_saw(fr * 1.5) * 0.15
    up = filt(np.stack([saw, saw], 1), sos_hp(200))
    add(fx, a, nz * amp * 0.5 + up * amp * 0.35)


def rev_crash(fx, D, drop_beat, len_b):
    smp = D.bank["n49_v120"][::-1]
    n_s = S(len_b)
    smp = smp[-n_s:] if len(smp) >= n_s else smp
    e = np.linspace(0, 1, len(smp)) ** 2
    add(fx, S(drop_beat) - len(smp), smp * e[:, None] * 1.4)
    # reverse "suck" sub into the drop
    t = np.arange(n_s) / SR
    sweep = np.sin(2 * np.pi * np.cumsum(30 + 40 * (t / t[-1])) / SR) * (t / t[-1]) ** 3
    add(fx, S(drop_beat) - n_s, np.stack([sweep, sweep], 1) * 0.5)


def impact(fx, D, beat):
    n_s = int(1.6 * SR)
    t = np.arange(n_s) / SR
    boom = np.sin(2 * np.pi * np.cumsum(32 + 38 * np.exp(-t / 0.15)) / SR) * np.exp(-t / 0.7)
    burst = filt(RNG.standard_normal(n_s), sos_lp(2500)) * np.exp(-t / 0.12) * 0.5
    add(fx, S(beat), np.stack([boom + burst, boom + burst * 0.9], 1) * 0.9)
    D.hit(49, beat, 127, jitter=0)
    D.hit(57, beat, 127, jitter=0)


# ---- mixing & mastering ------------------------------------------------------------------------
def sidechain(kicks, depth, rel=0.16):
    env = np.ones(TOTAL)
    rs = int(rel * SR)
    t = np.arange(rs) / SR
    curve = 1 - depth * (1 - (t / rel) ** 0.7)
    for b, v in kicks:
        i = S(b)
        e = min(TOTAL, i + rs)
        env[i:e] = np.minimum(env[i:e], curve[:e - i])
    return env[:, None]


def compressor(x, thr_db, ratio, tau=0.03, makeup_db=0.0, knee=6.0):
    lvl = np.max(np.abs(x), axis=1) ** 2
    a = math.exp(-1.0 / (tau * SR))
    env = signal.lfilter([1 - a], [1, -a], lvl)
    edb = 10 * np.log10(env + 1e-12)
    over = edb - thr_db
    gr = np.where(over <= -knee / 2, 0.0,
                  np.where(over >= knee / 2, over * (1 - 1 / ratio), (1 - 1 / ratio) * (over + knee / 2) ** 2 / (2 * knee)))
    return x * (10 ** ((-gr + makeup_db) / 20.0))[:, None]


def limiter(x, ceiling_db=-1.2, look=0.002, rel=0.09):
    c = 10 ** (ceiling_db / 20.0)
    pk = np.max(np.abs(x), axis=1)
    g = np.minimum(1.0, c / (pk + 1e-12))
    L = max(1, int(look * SR))
    gmin = minimum_filter1d(g, size=2 * L + 1)
    gsm = uniform_filter1d(gmin, size=2 * L + 1)
    a = math.exp(-1.0 / (rel * SR))
    slow = signal.lfilter([1 - a], [1, -a], gsm, zi=[gsm[0] * a])[0]
    gf = np.minimum(gsm, slow)
    return np.clip(x * gf[:, None], -c, c)


def lufs(x):
    p = os.path.join(SCRATCH, "_lufs.wav")
    v9.write_wav_stereo(p, x)
    r = subprocess.run(["ffmpeg", "-nostats", "-i", p, "-af", "ebur128=framelog=quiet", "-f", "null", "-"],
                       capture_output=True, text=True)
    m = re.findall(r"I:\s+(-?[\d.]+) LUFS", r.stderr)
    return float(m[-1])


def mix(P, target_lufs=-11.5):
    D = P["D"]
    o = P["orch"]
    ref_a, ref_b = S(DROP1[0] * 4), S(DROP1[1] * 4)
    mask = gap_mask()

    # drums
    kick = D.bus["kick"] + 0.0
    kick = filt(kick, sos_hp(35))
    kick = norm_to(kick, -19, ref_a, ref_b) + norm_to(synth_kick(TOTAL, D.kicks, 1.0, long=True), -18, ref_a, ref_b)
    snare = D.bus["snare"] + norm_to(synth_snare(TOTAL, D.snares), rms_db(D.bus["snare"], ref_a, ref_b) - 5, ref_a, ref_b)
    snare = v9.eq_peak(filt(snare, sos_hp(120)), 200, 1.0, +2.5)
    snare = norm_to(snare, -18.5, ref_a, ref_b)
    toms = norm_to(D.bus["toms"], -26, S(A_SEC[0] * 4), S(A_SEC[1] * 4))
    cym = norm_to(filt(D.bus["cym"], sos_hp(300)), -24, ref_a, ref_b)
    hats = norm_to(filt(D.bus["hats"], sos_hp(400)), -28, ref_a, ref_b)
    ride = norm_to(filt(D.bus["ride"], sos_hp(300)), -27, S(B_SEC[0] * 4), S(B_SEC[1] * 4))
    drums = kick + snare + toms + cym * 1.0 + hats + ride
    crush = compressor(drums, -30, 6.0, tau=0.008)
    drums = drums + 0.35 * norm_to(crush, rms_db(drums, ref_a, ref_b), ref_a, ref_b)
    drums = v9.convolve_reverb(drums, v9.HALL_ROOM, wet=0.10) + 0.12 * v9.convolve_reverb(snare, v9.HALL_BATTLE, wet=1.0) - 0.12 * snare

    sc_hard = sidechain(D.kicks, 0.55)
    sc_mid = sidechain(D.kicks, 0.30)
    sc_soft = sidechain(D.kicks, 0.14)
    sc_sub = sidechain(D.kicks, 0.85, rel=0.12)

    # bass
    reese = filt(np.tanh(P["reese"] * 1.8), sos_lp(900, 4))
    reese = filt(reese, sos_hp(70))
    sub = filt(P["sub"], sos_lp(110, 4))
    reese = norm_to(reese, -21, ref_a, ref_b) * sc_mid
    sub = norm_to(sub, -18, ref_a, ref_b) * sc_sub

    # guitars (double-tracked, hard L/R)
    gL = v9.tube_guitar_amp(P["gtrL"], drive=13.0, pan=-0.85)
    gR = v9.tube_guitar_amp(P["gtrR"], drive=13.0, pan=+0.85)
    gtr = norm_to(gL + gR, -18.5, ref_a, ref_b) * sc_soft

    # synths
    lead = filt(P["lead"], sos_hp(180))
    lead = filt(lead, sos_lp(9000))
    lead = v9.eq_peak(lead, 2800, 1.0, +2.0)
    lead = norm_to(lead, -18.0, ref_a, ref_b)
    lead = v9.stereo_pingpong_delay(lead, 0.75 * BEAT, feedback=0.3, wet=0.18, lpf_hz=4500) * sidechain(D.kicks, 0.10)
    vlead = filt(filt(P["vlead"], sos_hp(160)), sos_lp(6500))
    vlead = norm_to(vlead, -20.5, S(A_SEC[0] * 4), S(A_SEC[1] * 4))
    vlead = v9.stereo_pingpong_delay(vlead, 0.75 * BEAT, feedback=0.25, wet=0.15, lpf_hz=4000)
    pads = filt(filt(P["pads"], sos_hp(200)), sos_lp(5000))
    pads = norm_to(pads, -24, ref_a, ref_b) * sc_hard
    brk_curve = np.full(TOTAL + 1, 6000.0)
    a, b = S(BRK[0] * 4), S(BRK[1] * 4)
    brk_curve[a:b] = 500 * (7000 / 500) ** (np.linspace(0, 1, b - a) ** 1.4)
    a2, b2 = S(BUILD2[0] * 4), S(BUILD2[1] * 4)
    brk_curve[a2:b2] = 900 * (7000 / 900) ** np.linspace(0, 1, b2 - a2)
    pads_brk = sweep_lp(filt(P["pads_brk"], sos_hp(120)), brk_curve)
    pads_brk = norm_to(pads_brk, -21, S(BRK[0] * 4), S(BRK[1] * 4))
    pads_brk = v9.widen_stereo(pads_brk, 1.5)
    arp = filt(P["arp"], sos_hp(300))
    arp = norm_to(arp, -26, S(DROP2[0] * 4), S(DROP2[1] * 4)) * sc_mid
    arp = v9.stereo_pingpong_delay(arp, 0.75 * BEAT, feedback=0.35, wet=0.3, lpf_hz=5000)

    # orchestra
    strings = norm_to(filt(o["strings"], sos_hp(90)), -23, ref_a, ref_b) * sc_soft
    stacc = norm_to(filt(o["stacc"], sos_hp(120)), -21, 0, S(16 * 4))
    brass = norm_to(filt(o["brass"], sos_hp(70)), -22, ref_a, ref_b)
    choir = norm_to(filt(o["choir"], sos_hp(150)), -27, ref_a, ref_b) * sc_soft
    timp = norm_to(o["timp"], -24, 0, S(16 * 4))
    piano = norm_to(filt(o["piano"], sos_hp(60)), -21, S(BRK[0] * 4), S(BRK[1] * 4))
    fx = norm_to(P["fx"], -20, S(30 * 4), S(33 * 4))

    music = (reese + sub + gtr + lead + vlead + pads + pads_brk + arp + strings + stacc + brass + choir + timp + piano)
    send = (lead * 0.7 + vlead + pads + pads_brk + arp * 0.5 + strings + stacc + brass + choir + piano)
    music = music + 0.22 * (v9.convolve_reverb(send, v9.HALL_BATTLE, wet=1.0) - send)
    drums = drums * mask
    music = music * mask
    mixd = drums + music + fx

    # master bus
    mixd = filt(mixd, sos_hp(28))
    mixd = v9.eq_shelf(mixd, 9000, +1.5, kind="high")
    mixd = compressor(mixd, -16, 2.2, tau=0.05)
    # mono-ise lows below 140 Hz (punchy, club-safe drop)
    lo = filt(mixd, sos_lp(140, 4))
    lo_m = lo.mean(axis=1, keepdims=True)
    mixd = mixd - lo + np.repeat(lo_m, 2, axis=1)
    pre = mixd / (np.max(np.abs(mixd)) + 1e-9) * 0.5
    gain_db = 6.0
    for _ in range(3):
        out = limiter(pre * 10 ** (gain_db / 20), -1.3)
        L = lufs(out[:S(LOOP_END_BAR * 4)])
        print(f"  [LOUD] gain {gain_db:+.2f} dB -> {L:.2f} LUFS", flush=True)
        if abs(L - target_lufs) < 0.25:
            break
        gain_db += (target_lufs - L)
    stems = dict(drums=drums, bass=reese + sub, gtr=gtr, lead=lead, vlead=vlead, pads=pads + pads_brk, arp=arp,
                 orch=strings + stacc + brass + choir + timp + piano, fx=fx)
    return out, stems, L


def spectrogram_png(x, path, title=""):
    from PIL import Image, ImageDraw
    mono = x.mean(axis=1)
    f, t, Z = signal.spectrogram(mono, SR, nperseg=2048, noverlap=1024)
    Z = 10 * np.log10(Z + 1e-12)
    # log-frequency rows 30 Hz .. 16 kHz
    rows = 300
    fl = np.geomspace(30, 16000, rows)
    idx = np.clip(np.searchsorted(f, fl), 0, len(f) - 1)
    img = Z[idx][::-1]
    img = np.clip((img - (img.max() - 90)) / 90, 0, 1)
    cols = 1300
    ci = np.linspace(0, img.shape[1] - 1, cols).astype(int)
    img = img[:, ci]
    rgb = np.stack([img ** 0.6 * 255, img ** 1.5 * 200, (1 - img) * img * 4 * 120], axis=2).astype(np.uint8)
    im = Image.fromarray(rgb).resize((cols, rows * 2))
    # RMS lane
    w = int(0.25 * SR)
    r = np.array([rms_db(x, i, i + w) for i in range(0, len(x) - w, w)])
    lane = Image.new("RGB", (cols, 160), (12, 12, 16))
    dr = ImageDraw.Draw(lane)
    for k in range(len(r) - 1):
        x0 = int(k / len(r) * cols)
        x1 = int((k + 1) / len(r) * cols)
        y0 = int(160 - (r[k] + 40) / 40 * 160)
        y1 = int(160 - (r[k + 1] + 40) / 40 * 160)
        dr.line([(x0, y0), (x1, y1)], fill=(120, 220, 255), width=2)
    for db in (-10, -20, -30):
        y = int(160 - (db + 40) / 40 * 160)
        dr.line([(0, y), (cols, y)], fill=(60, 60, 70))
        dr.text((4, y - 11), f"{db} dB", fill=(160, 160, 170))
    full = Image.new("RGB", (cols, rows * 2 + 160 + 24), (0, 0, 0))
    full.paste(im, (0, 24))
    full.paste(lane, (0, rows * 2 + 24))
    d2 = ImageDraw.Draw(full)
    d2.text((6, 4), title, fill=(255, 255, 255))
    dur = len(x) / SR
    for s_ in range(0, int(dur) + 1, 10):
        xx = int(s_ / dur * cols)
        d2.line([(xx, 24), (xx, rows * 2 + 24 + 160)], fill=(80, 80, 80))
        d2.text((xx + 2, 12), f"{s_}s", fill=(200, 200, 200))
    for bar, lab in [(8, "LOOP/A"), (24, "BRK"), (32, "DROP"), (48, "B"), (56, "BUILD"), (60, "DROP2"), (76, "TURN"), (80, "END")]:
        xx = int(bar * BAR / dur * cols)
        d2.line([(xx, 24), (xx, rows * 2 + 24 + 160)], fill=(255, 80, 80))
        d2.text((xx + 2, 26), lab, fill=(255, 120, 120))
    full.save(path)


def main():
    P = compose()
    out, stems, L = mix(P)
    ls = S(LOOP_START_BAR * 4)
    le = S(LOOP_END_BAR * 4)
    v9.write_wav_stereo(os.path.join(SCRATCH, f"{BASE}_premaster.wav"), out)
    for k, v in stems.items():
        v9.write_wav_stereo(os.path.join(SCRATCH, f"stem_{k}.wav"), v / (np.max(np.abs(v)) + 1e-9) * 0.9)
    folded = v9.fold_loop_tail(out, ls, le - ls)
    folded = limiter(folded, -1.3)
    v9.TRACK_META[BASE] = TITLE
    res = v9.finalize_and_encode(v9.pad_or_trim(folded, le), ls, le - ls, TITLE, BASE,
                                 {"input_i": f"{L:.2f}"}, target_lufs=L)
    spectrogram_png(folded, os.path.join(SCRATCH, "v10_spectrogram.png"), f"{TITLE}  |  {BPM:.0f} BPM  |  loop bars 8-80")
    print("DONE", res, flush=True)


if __name__ == "__main__":
    main()
