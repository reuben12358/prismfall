#!/usr/bin/env python3
"""
Pokémon Prismfall v11 — "Battle! Kestrel — Unbound Blade" (Battle - Kestrel Unbound.ogg)

Upgraded from v10 based on Reuben's feedback + forensic 6-track GlitchxCity benchmark
(Silver v.II, Corbeau Z-A, Rogue Mega, Rogue Mega Rayquaza, Gladion, Legends Z-A Rival):

1. FULL-LENGTH EPIC FORM (176 BPM, 140 bars = 190.9s / 3:11; Loop Bars 16..140 = 169.1s / 2:49):
   - Intro (Bars 0-15, 0:00-0:21.8): Atmospheric piano/harp arp + clock tension + Poké Ball throw/snap
     + blade unsheathe -> rising Reese pulse & tom build.
   - Section A — Verse 1 (Bars 16-31, 0:21.8-0:43.6, LOOPSTART): Tight controlled driving duel motif.
   - Pre-Drop Breakdown & Chasm (Bars 32-39, 0:43.6-0:54.5): Sub drops away (-40+ dB), piano + violin
     leitmotif + rhythmic non-vocal Pokémon soundbytes (Shiny chime, Stat Up, Sword Unsheathe + Ball click)
     inside a razor silence chasm.
   - Section B — DROP 1 (Bars 40-55, 0:54.5-1:16.4) + B2 Wave (Bars 56-63, 1:16.4-1:27.3): Full-band
     explosion in E minor, sidechained sub+reese, lush wide pads, warm cohesive hook, counter-melody wave.
   - Section C — Verse 2 / Rival Duel (Bars 64-79, 1:27.3-1:49.1): Fresh G-major/modal duel harmony with
     guitar-vs-violin call-and-response + Battle Recall / Send-out / Sword Parry rhythmic cues.
   - Section D — Extended Bridge / Wayfarer Meadow Memory (Bars 80-99, 1:49.1-2:16.4):
     12-bar emotional breakdown quoting Wayfarer Meadow Memory motif on piano & solo violin + layered
     rhythmic non-vocal game soundbytes (Ring Glass Harmonic, Poké Ball click/cursor, Shiny sparkle,
     Battle Recall, subtle Aegislash metallic shield clang) -> 8-bar massive riser + Stat Up + blade chasm.
   - Section E — DROP 2 CLIMAX (+2 semitones = F# minor, Bars 100-123, 2:16.4-2:49.1):
     Glass Shatter impact, full octave lead + counter-melody + war-drum double-kicks + overdrive finale.
   - Section F — Turnaround Bridge (Bars 124-139, 2:49.1-3:10.9): High-energy modulation F#m -> Em +
     Poké Ball throw/click pivot + rising scale run seamlessly wrapping into LOOPSTART (Bar 16).

2. BALANCED GLITCHXCITY-CALIBER MIX (fixes v10's +2.6 dB Mid / +2.2 dB Pres spikes & buried pads/choir):
   - Dedicated per-stem EQ carving so drums, mono sub, warm reese, carved L/R guitars, smooth lead,
     wide pads, piano, strings, brass, choir, arp, and non-vocal game soundbytes each own their pocket.
   - True macro-dynamics (Verse -2 dB, Breakdowns -9 to -12 dB, Drop 2 +0.9 dB), cohesive glue
     compression (Crest ~10-11 dB), wide stereo field (~0.55-0.70), target -13.1 LUFS, peak <= -1.5 dBFS.

3. 100% NON-VOCAL GAME SOUNDBYTES ONLY (zero spoken voice/text!).
"""
import json
import math
import os
import re
import shutil
import subprocess
import sys
import zlib

import numpy as np
from PIL import Image, ImageDraw
from scipy import signal
from scipy.ndimage import minimum_filter1d, uniform_filter1d

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import compose_kestrel_v9_ost as v9  # noqa: E402
import render_drum_bank  # noqa: E402

SR = 44100
BPM = 176.0
BEAT = 60.0 / BPM
BAR = 4.0 * BEAT

M_DIR = v9.M_DIR
SCRATCH = os.path.join(M_DIR, "scratch", "v11_theme")
PREV_DIR = os.path.join(M_DIR, "previews")
REPO_BGM = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "audio", "gemini_cc0", "BGM")
GAME_BGM = os.environ.get("PRISMFALL_GAME_BGM", "")
GAME_SE = os.environ.get("PRISMFALL_GAME_SE", "")
CC0_SE = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "audio", "gemini_cc0", "SE")
os.makedirs(SCRATCH, exist_ok=True)
os.makedirs(PREV_DIR, exist_ok=True)
v9.SCRATCH = SCRATCH

DRUM_SF2 = "/usr/share/sounds/sf2/Red_Zeppelin_4_LV2.sf2"
DRUM_BANK = os.path.join(M_DIR, "scratch", "v10_theme", "rz_bank.npz")
if not os.path.exists(DRUM_BANK):
    DRUM_BANK = os.path.join(SCRATCH, "rz_bank.npz")

TITLE = "Battle! Kestrel - Unbound Blade"
BASE = "Battle - Kestrel Unbound"

# ---- EPIC 140-BAR FORM (190.91s @ 176 BPM; Loop = Bars 16..140 = 169.09s) ----------------------
INTRO   = (0, 16)
VERSE1  = (16, 32)
BRK1    = (32, 40)
DROP1   = (40, 56)
DROP1B  = (56, 64)
VERSE2  = (64, 80)
BRIDGE  = (80, 92)
BUILD2  = (92, 100)
DROP2   = (100, 116)
DROP2B  = (116, 124)
TURN    = (124, 140)

LOOP_START_BAR = 16
LOOP_END_BAR = 140
TOTAL_BARS = 144  # 4 tail bars folded smoothly into LOOPSTART
TOTAL_BEATS = TOTAL_BARS * 4
TOTAL = int(round(TOTAL_BEATS * BEAT * SR))

# Razor silence chasms (beats) right before Drop 1 (bar 40) and Drop 2 (bar 100)
GAPS = [
    (39 * 4 + 2.25, 40 * 4),
    (99 * 4 + 2.25, 100 * 4),
]
DROPS = [40 * 4, 100 * 4]


def S(beat):
    return int(round(beat * BEAT * SR))


NAMES = {
    "C": 0, "C#": 1, "Db": 1, "D": 2, "D#": 3, "Eb": 3, "E": 4, "F": 5,
    "F#": 6, "Gb": 6, "G": 7, "G#": 8, "Ab": 8, "A": 9, "A#": 10, "Bb": 10, "B": 11,
}


def N(s):
    if isinstance(s, (int, np.integer)):
        return int(s)
    i = 2 if len(s) > 2 and s[1] in "#b" else 1
    return NAMES[s[:i]] + 12 * (int(s[i:]) + 1)


def hz(m):
    return 440.0 * 2.0 ** ((m - 69.0) / 12.0)


# ---- HARMONY -----------------------------------------------------------------------------------
QUAL = {
    "M": (0, 4, 7), "m": (0, 3, 7), "7": (0, 4, 7, 10), "m7": (0, 3, 7, 10),
    "maj7": (0, 4, 7, 11), "sus4": (0, 5, 7), "6": (0, 4, 7, 9),
}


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


DROP_EM = ["Em", "C", "D", "B", "Em", "C", "Am", "B"]
DROP_FSM = ["F#m", "D", "E", "C#", "F#m", "D", "Bm", "C#"]  # +2 semitones climax!

# Intro (bars 0-15)
setprog(0, [
    "Em", "Em", "C", "D", "Em", "Em", "Am", "B",
    "Em", "Em", "C", "D", "Am", "C", "Bsus4", "B",
])
# Section A — Verse 1 (bars 16-31)
setprog(16, [
    "Em", "Em", "C", "D", "Em", "Em", "Am", "B",
    "Em", "Em", "C", "D", "Am", "C", "B", "B",
])
# Pre-Drop Breakdown (bars 32-39)
setprog(32, ["Cmaj7", "G/B", "Am7", "Em", "C", "D", "Bsus4", "B"])
# Section B — Drop 1 (bars 40-55) + B2 Wave (bars 56-63)
setprog(40, DROP_EM + DROP_EM)
setprog(56, ["C", "D", "Em", "G/B", "C", "D", "B", "B"])
# Section C — Verse 2 / Rival Duel (bars 64-79)
setprog(64, [
    "G", "D/F#", "Em", "Bm", "C", "G/B", "Am", "B7",
    "C", "D", "Em", "Bm", "C", "D", "Bsus4", "B",
])
# Section D — Extended Bridge / Wayfarer Meadow Memory (bars 80-91)
setprog(80, [
    "Cmaj7", "D6", "Bm7", "Em7",
    "Am7", "D", "Gmaj7", "G",
    "Cmaj7", "D", "Em", "C#7",
])
# Build 2 into +2 Semitone Key-Up F# Minor (bars 92-99)
setprog(92, ["D", "E", "C#sus4", "C#", "D", "E", "C#7", "C#7"])
# Section E — Drop 2 Climax in F# minor (bars 100-115) + E2 Overdrive Finale (bars 116-123)
setprog(100, DROP_FSM + DROP_FSM)
setprog(116, ["D", "E", "F#m", "A/C#", "D", "E", "C#", "C#"])
# Section F — Turnaround Bridge modulating F#m -> Em back to LOOPSTART (bars 124-139)
setprog(124, [
    "D", "E", "F#m", "D",
    "C", "D", "Em", "Em",
    "Am", "C", "Bsus4", "B",
    "Em", "C", "D", "B7",
])


def chord_events(b0, b1):
    out = []
    for b in range(b0, b1):
        syms = PROG[b].split()
        d = 4.0 / len(syms)
        for k, s in enumerate(syms):
            r, pcs, bpc, q = parse_chord(s)
            out.append((b * 4 + k * d, d, r, pcs, bpc, q))
    return out


def low_note(pc, lo):
    return lo + ((pc - lo) % 12)


def voice_lead(pcs, prev, lo=52, hi=76):
    cands = []
    base = [low_note(p, lo) for p in pcs]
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


# ---- MELODIES ----------------------------------------------------------------------------------
# Main Unbound Blade Hook (E minor; transposed +2 for F# minor Drop 2)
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

# Soaring counter-melody wave for B2 & E2 (8 bars)
WAVE_MEL = [
    (0, 0, 1.5, "G5"), (0, 1.5, .5, "A5"), (0, 2, 1, "B5"), (0, 3, 1, "C6"),
    (1, 0, 1.5, "D6"), (1, 1.5, .5, "C6"), (1, 2, 1, "B5"), (1, 3, 1, "A5"),
    (2, 0, 1.5, "B5"), (2, 1.5, .5, "E6"), (2, 2, 2, "G6"),
    (3, 0, 1.5, "F#6"), (3, 1.5, .5, "E6"), (3, 2, 1, "D6"), (3, 3, 1, "B5"),
    (4, 0, 1.5, "C6"), (4, 1.5, .5, "D6"), (4, 2, 1, "E6"), (4, 3, 1, "G6"),
    (5, 0, 1.5, "F#6"), (5, 1.5, .5, "E6"), (5, 2, 1, "D6"), (5, 3, 1, "A5"),
    (6, 0, 2, "B5"), (6, 2, 2, "D#6"),
    (7, 0, 2, "F#6"), (7, 2, 2, "B5"),
]

# Tight Verse 1 motif
VERSE_1A = [
    (0, 0, 1.5, "B4"), (0, 1.5, .5, "A4"), (0, 2, 1, "G4"), (0, 3, 1, "E4"),
    (1, 0, .5, "F#4"), (1, .5, .5, "G4"), (1, 1, .5, "A4"), (1, 1.5, 2.5, "B4"),
    (2, 0, 1.5, "C5"), (2, 1.5, .5, "B4"), (2, 2, 1, "G4"), (2, 3, 1, "E4"),
    (3, 0, .5, "F#4"), (3, .5, .5, "G4"), (3, 1, .5, "A4"), (3, 1.5, 1.5, "D5"), (3, 3, 1, "A4"),
    (4, 0, 1.5, "B4"), (4, 1.5, .5, "A4"), (4, 2, 1, "G4"), (4, 3, .5, "B4"), (4, 3.5, .5, "E5"),
    (5, 0, 2, "E5"), (5, 2, .5, "D5"), (5, 2.5, .5, "B4"), (5, 3, 1, "G4"),
    (6, 0, 1.5, "A4"), (6, 1.5, .5, "B4"), (6, 2, 1, "C5"), (6, 3, 1, "E5"),
    (7, 0, 2, "D#5"), (7, 2, 1, "F#5"), (7, 3, 1, "B4"),
]
VERSE_1B = VERSE_1A[:17] + [
    (4, 0, 1.5, "C5"), (4, 1.5, .5, "B4"), (4, 2, 1, "A4"), (4, 3, 1, "E5"),
    (5, 0, 1.5, "G5"), (5, 1.5, .5, "F#5"), (5, 2, 1, "E5"), (5, 3, 1, "C5"),
    (6, 0, 3, "B4"), (6, 3, 1, "D#5"),
    (7, 0, 2, "F#5"), (7, 2, 2, "B5"),
]

# Pre-Drop Breakdown Kestrel Leitmotif (E-B-C-B-A-G-F#-G-B)
BRK_MOTIF = [
    (0, 0, 1, "E5"), (0, 1, 1, "B5"), (0, 2, 2, "C6"),
    (1, 0, 1, "B5"), (1, 1, 1, "A5"), (1, 2, 2, "G5"),
    (2, 0, 1.5, "F#5"), (2, 1.5, .5, "G5"), (2, 2, 2, "B5"),
    (3, 0, 4, "E5"),
    (4, 0, 1, "E5"), (4, 1, 1, "B5"), (4, 2, 2, "C6"),
    (5, 0, 1, "D6"), (5, 1, 1, "C6"), (5, 2, 2, "A5"),
    (6, 0, 4, "B5"),
]

# Section C — Verse 2 / Rival Duel Call-and-Response (Guitar/Synth CALL vs Violin ANSWER)
V2_CALL_1 = [
    (0, 0, .5, "G4"), (0, .5, .5, "B4"), (0, 1, 1, "D5"), (0, 2, .5, "B4"), (0, 2.5, 1.5, "G4"),
    (1, 0, .5, "F#4"), (1, .5, .5, "A4"), (1, 1, 1, "D5"), (1, 2, 2, "A4"),
    (4, 0, .5, "C5"), (4, .5, .5, "E5"), (4, 1, 1, "G5"), (4, 2, .5, "E5"), (4, 2.5, 1.5, "C5"),
    (5, 0, .5, "B4"), (5, .5, .5, "D5"), (5, 1, 1, "G5"), (5, 2, 2, "D5"),
]
V2_ANS_1 = [
    (2, 0, .5, "E5"), (2, .5, .5, "F#5"), (2, 1, 1, "G5"), (2, 2, .5, "B5"), (2, 2.5, 1.5, "E6"),
    (3, 0, 1, "D6"), (3, 1, 1, "B5"), (3, 2, 1, "A5"), (3, 3, 1, "F#5"),
    (6, 0, 1, "A5"), (6, 1, .5, "B5"), (6, 1.5, .5, "C6"), (6, 2, 2, "E6"),
    (7, 0, 2, "D#6"), (7, 2, 1, "F#6"), (7, 3, 1, "B5"),
]
V2_DUEL_2 = [
    (0, 0, 1.5, "C6"), (0, 1.5, .5, "B5"), (0, 2, 1, "G5"), (0, 3, 1, "E5"),
    (1, 0, 1.5, "A5"), (1, 1.5, .5, "G5"), (1, 2, 1, "F#5"), (1, 3, 1, "D5"),
    (2, 0, 1.5, "E5"), (2, 1.5, .5, "G5"), (2, 2, 1, "B5"), (2, 3, 1, "E6"),
    (3, 0, 1.5, "D6"), (3, 1.5, .5, "C6"), (3, 2, 2, "B5"),
    (4, 0, 1.5, "C6"), (4, 1.5, .5, "D6"), (4, 2, 2, "E6"),
    (5, 0, 1.5, "D6"), (5, 1.5, .5, "C6"), (5, 2, 2, "A5"),
    (6, 0, 2, "B5"), (6, 2, 2, "E6"),
    (7, 0, 2, "D#6"), (7, 2, 2, "B5"),
]

# Section D — Authentic Wayfarer Meadow Memory Motif (quoted from Kestrel v9 Section B!)
WAYFARER_BRIDGE = [
    # Bars 0-3 (Cmaj7 - D6 - Bm7 - Em7)
    (0, 0, 2.0, "G5"), (0, 2.0, 1.0, "A5"), (0, 3.0, 1.0, "B5"),
    (1, 0, 2.5, "A5"), (1, 2.5, 0.5, "G5"), (1, 3.0, 1.0, "F#5"),
    (2, 0, 1.5, "F#5"), (2, 1.5, 0.5, "G5"), (2, 2.0, 2.0, "D5"),
    (3, 0, 3.0, "E5"), (3, 3.0, 1.0, "G5"),
    # Bars 4-7 (Am7 - D - Gmaj7 - G)
    (4, 0, 1.5, "A5"), (4, 1.5, 0.5, "B5"), (4, 2.0, 1.5, "C6"), (4, 3.5, 0.5, "B5"),
    (5, 0, 1.5, "B5"), (5, 1.5, 0.5, "A5"), (5, 2.0, 2.0, "F#5"),
    (6, 0, 1.5, "G5"), (6, 1.5, 0.5, "A5"), (6, 2.0, 1.0, "B5"), (6, 3.0, 1.0, "C6"),
    (7, 0, 3.5, "D6"), (7, 3.5, 0.5, "C6"),
    # Bars 8-11 (Cmaj7 - D - Em - C#7 pivot to F# minor!)
    (8, 0, 2.0, "E6"), (8, 2.0, 1.0, "D6"), (8, 3.0, 1.0, "C6"),
    (9, 0, 2.0, "D6"), (9, 2.0, 1.0, "C6"), (9, 3.0, 1.0, "A5"),
    (10, 0, 2.5, "B5"), (10, 2.5, 1.5, "G5"),
    (11, 0, 2.0, "G#5"), (11, 2.0, 2.0, "C#6"),
]


def place(mel, bar0, transpose=0):
    return [(bar0 * 4 + b * 4 + x, d, N(nm) + transpose) for (b, x, d, nm) in mel]


# ---- DSP PRIMITIVES ----------------------------------------------------------------------------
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


def pitch_curve(n_s, m, prev=None, glide=0.0, vib=0.0, vib_rate=5.5, vib_delay=0.22):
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
    if e > idx:
        buf[idx:e] += seg[:e - idx]


def pan_gains(p):
    a = (p + 1.0) * 0.25 * math.pi
    return math.cos(a), math.sin(a)


def sos_lp(fc, order=2):
    return signal.butter(order, min(fc, SR * 0.45) / (SR / 2), btype="lowpass", output="sos")


def sos_hp(fc, order=2):
    return signal.butter(order, max(15.0, fc) / (SR / 2), btype="highpass", output="sos")


def filt(x, sos):
    return signal.sosfilt(sos, x, axis=0)


def sweep_lp(x, fc_curve, block=2048):
    y = np.zeros_like(x)
    zi = None
    for s in range(0, x.shape[0], block):
        e = min(x.shape[0], s + block)
        fc = float(np.clip(fc_curve[min(s, len(fc_curve) - 1)], 45.0, SR * 0.45))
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
    return 20.0 * math.log10(float(np.sqrt(np.mean(seg ** 2))) + 1e-12)


def norm_to(x, target_db, a, b):
    cur = rms_db(x, a, b)
    return x * (10.0 ** ((target_db - cur) / 20.0))


# ---- NON-VOCAL GAME SOUNDBYTE LOADER & PLACER --------------------------------------------------
SFX_CACHE = {}


def load_sfx(path, trim_sec=None, hp_hz=150.0, lp_hz=11500.0, pitch_semi=0.0):
    key = (path, trim_sec, hp_hz, lp_hz, pitch_semi)
    if key in SFX_CACHE:
        return SFX_CACHE[key].copy()
    raw = subprocess.run(
        ["ffmpeg", "-v", "error", "-i", path, "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"],
        capture_output=True, check=True,
    ).stdout
    x = np.frombuffer(raw, dtype=np.float32).reshape(-1, 2).astype(np.float64)
    # Trim leading near-silence so transient aligns razor-tight on the musical grid!
    amp = np.max(np.abs(x), axis=1)
    peak = float(np.max(amp)) + 1e-12
    nz = np.where(amp > peak * 0.015)[0]
    if len(nz):
        start = max(0, int(nz[0]) - int(0.004 * SR))
        end = min(len(x), int(nz[-1]) + int(0.04 * SR))
        x = x[start:end]
    if pitch_semi != 0.0:
        ratio = 2.0 ** (pitch_semi / 12.0)
        new_len = max(16, int(round(len(x) / ratio)))
        xp = np.linspace(0, len(x) - 1, new_len)
        x = np.stack([np.interp(xp, np.arange(len(x)), x[:, c]) for c in (0, 1)], axis=1)
    if trim_sec is not None and len(x) > int(trim_sec * SR):
        x = x[:int(trim_sec * SR)].copy()
        fade = min(len(x) // 3, int(0.08 * SR))
        x[-fade:] *= np.linspace(1.0, 0.0, fade)[:, None]
    # Clean attack/release fades (zero click)
    af = min(len(x) // 6, int(0.004 * SR))
    rf = min(len(x) // 4, int(0.025 * SR))
    if af > 1:
        x[:af] *= np.linspace(0.0, 1.0, af)[:, None]
    if rf > 1:
        x[-rf:] *= np.linspace(1.0, 0.0, rf)[:, None]
    # Carve sub rumble & ultra-harsh air so SFX sits inside the mix naturally
    if hp_hz:
        x = filt(x, sos_hp(hp_hz))
    if lp_hz:
        x = filt(x, sos_lp(lp_hz))
    # Peak normalize to 0.85
    x = x / (np.max(np.abs(x)) + 1e-12) * 0.85
    SFX_CACHE[key] = x
    return x.copy()


def place_sfx(buf, log, label, path, beat, gain=0.45, pan=0.0, trim_sec=None,
              hp_hz=160.0, lp_hz=11000.0, pitch_semi=0.0, delay_wet=0.0):
    seg = load_sfx(path, trim_sec=trim_sec, hp_hz=hp_hz, lp_hz=lp_hz, pitch_semi=pitch_semi)
    gl, gr = pan_gains(pan)
    mono = 0.5 * (seg[:, 0] + seg[:, 1])
    st = np.stack([mono * gl * 1.15 + seg[:, 0] * 0.25, mono * gr * 1.15 + seg[:, 1] * 0.25], axis=1) * gain
    if delay_wet > 0:
        pad = np.zeros((int(1.2 * SR), 2))
        st = v9.stereo_pingpong_delay(np.vstack([st, pad]), 0.5 * BEAT, feedback=0.28, wet=delay_wet, lpf_hz=4500)
    add(buf, S(beat), st)
    log.append({
        "label": label,
        "file": os.path.basename(path),
        "bar": round(beat / 4.0, 2),
        "time_s": round(beat * BEAT, 2),
        "gain": gain,
        "pan": pan,
    })


# ---- SYNTH VOICES ------------------------------------------------------------------------------
RNG = np.random.default_rng(1811)


def supersaw_note(m, dur_b, voices=7, detune=16.0, prev=None, glide=0.0, vib=0.0,
                  adsr=(0.005, 0.16, 0.78, 0.10), spread=0.85, sub_oct=0.0):
    gate = S(dur_b)
    env = env_adsr(gate, *adsr)
    n_s = env.shape[0]
    fr = pitch_curve(n_s, m, prev, glide, vib)
    out = np.zeros((n_s, 2))
    offs = np.linspace(-1.0, 1.0, voices)
    for k, o in enumerate(offs):
        cents = detune * o * (0.6 + 0.4 * abs(o))
        y = blep_saw(fr * 2 ** (cents / 1200.0), RNG.random())
        w = 1.0 if k == voices // 2 else 0.74
        gl, gr = pan_gains(o * spread)
        out[:, 0] += y * w * gl
        out[:, 1] += y * w * gr
    out /= voices * 0.62
    if sub_oct > 0:
        y = blep_saw(fr * 0.5, RNG.random()) * sub_oct
        out += y[:, None] * 0.65
    return out * env[:, None]


def pluck_note(m, dur_b, decay=0.16, bright_tau=0.035):
    gate = S(dur_b)
    n_s = gate + int(0.05 * SR)
    t = np.arange(n_s) / SR
    fr = np.full(n_s, hz(m))
    a = blep_saw(fr * 2 ** (-6 / 1200), RNG.random())
    b = blep_saw(fr * 2 ** (6 / 1200), RNG.random())
    raw = np.stack([a, b], axis=1)
    dark = filt(raw, sos_lp(1600))
    env = np.exp(-t / decay) * np.minimum(1, t / 0.002)
    env[gate:] *= np.linspace(1, 0, n_s - gate)
    bright = np.exp(-t / bright_tau)[:, None]
    return (dark * (1 - bright) + raw * bright) * env[:, None]


def ks_string(freq, dur_s, decay, bright, amp, rng):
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
        st = ks_string(hz(root_m + iv), ring, 0.985 if mute else 0.9982, 0.32 if mute else 0.55, vel, rng)
        off = int((0.004 * k + rng.uniform(0, 0.002)) * SR)
        st = np.concatenate([np.zeros(off), st])[:len(st)]
        out = st if out is None else out[:len(st)] + st[:len(out)]
    t = np.arange(len(out)) / SR
    if mute:
        out *= np.exp(-t / 0.085)
    g = int(dur_s * SR)
    if g < len(out):
        out[g:] *= np.linspace(1, 0, len(out) - g)
    return out


# ---- FLUIDSYNTH ORCHESTRA ----------------------------------------------------------------------
class Orch:
    def __init__(self):
        names = ("strings", "violin", "stacc", "brass", "choir", "timp", "piano")
        self.st = {nm: v9.StemBuilder(BPM, TOTAL_BEATS, seed=zlib.crc32(nm.encode()) & 0xFFFF) for nm in names}
        self.st["strings"].setup(0, 48, vol=112, expr=110)   # String Ensemble 1
        self.st["strings"].setup(1, 49, vol=104, expr=110)   # String Ensemble 2
        self.st["violin"].setup(0, 40, vol=116, expr=115)    # Solo Violin (expressive!)
        self.st["stacc"].setup(0, 48, vol=116)
        self.st["brass"].setup(0, 61, vol=112)               # Brass Section
        self.st["brass"].setup(1, 60, vol=108)               # French Horns (warm!)
        self.st["choir"].setup(0, 52, vol=114)               # Choir Aahs
        self.st["timp"].setup(0, 47, vol=120)                # Timpani
        self.st["piano"].setup(0, 0, vol=118)                # Grand Piano
        self.st["piano"].setup(1, 46, vol=106)               # Orchestral Harp (Intro & Bridge shimmer!)

    def render(self):
        jobs = [(f"v11_{k}", b, 0.72) for k, b in self.st.items()]
        res = v9.render_stems_parallel(jobs, max_workers=3)
        return {k[4:]: v9.pad_or_trim(v, TOTAL).astype(np.float32) for k, v in res.items()}


# ---- DRUMS -------------------------------------------------------------------------------------
class Drums:
    LAYERS = (60, 90, 120)
    GROUP = {
        36: "kick", 38: "snare", 40: "snare", 37: "snare",
        42: "hats", 44: "hats", 46: "hats",
        41: "toms", 43: "toms", 45: "toms", 47: "toms", 48: "toms", 50: "toms",
        49: "cym", 57: "cym", 55: "cym", 52: "cym",
        51: "ride", 53: "ride", 59: "ride",
    }

    def __init__(self):
        if not os.path.exists(DRUM_BANK):
            render_drum_bank.render_bank(
                DRUM_SF2, DRUM_BANK,
                [36, 37, 38, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 55, 57, 59],
            )
        z = np.load(DRUM_BANK)
        self.bank = {k: z[k].astype(np.float32) for k in z.files}
        self.bus = {g: np.zeros((TOTAL, 2), dtype=np.float32) for g in set(self.GROUP.values())}
        self.kicks = []
        self.snares = []
        self.rng = np.random.default_rng(7711)

    def hit(self, note, beat, vel=100, jitter=0.0035):
        lay = min(self.LAYERS, key=lambda L: abs(L - vel) if L >= vel else 999 + vel - L)
        smp = self.bank.get(f"n{note}_v{lay}")
        if smp is None or len(smp) == 0:
            return
        amp = (vel / lay) ** 1.25
        j = self.rng.normal(0, jitter) if jitter else 0.0
        idx = S(beat) + int(j * SR)
        if note == 36:
            self.kicks.append((beat, vel))
            idx = S(beat)
        if note == 38:
            self.snares.append((beat, vel))
        add(self.bus[self.GROUP[note]], idx, smp * amp)

    def roll(self, b0, b1, v0, v1, steps):
        b = b0
        for until, iv in steps:
            while b < until - 1e-6 and b < b1 - 1e-6:
                v = v0 + (v1 - v0) * (b - b0) / max(1e-6, (b1 - b0))
                self.hit(38, b, int(v), jitter=0.002)
                b += iv


def synth_kick(total, kicks, gain=1.0):
    out = np.zeros(total)
    dur = int(0.36 * SR)
    t = np.arange(dur) / SR
    # Deep punchy GlitchxCity-style club/battle kick (46 Hz fundamental!)
    fr = 46.0 + 135.0 * np.exp(-t / 0.024)
    body = np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.exp(-t / 0.13)
    click = np.random.default_rng(3).standard_normal(dur) * np.exp(-t / 0.002) * 0.22
    k = np.tanh((body + click) * 1.45) * np.minimum(1, t / 0.001)
    for b, v in kicks:
        add(out, S(b), k * gain * (v / 127.0))
    return np.stack([out, out], axis=1)


def synth_snare(total, snares, gain=1.0):
    rng = np.random.default_rng(11)
    out = np.zeros(total)
    dur = int(0.21 * SR)
    t = np.arange(dur) / SR
    body = np.sin(2 * np.pi * np.cumsum(185 + 75 * np.exp(-t / 0.012)) / SR) * np.exp(-t / 0.055)
    nz = signal.sosfilt(
        signal.butter(2, [1800 / (SR / 2), 9500 / (SR / 2)], btype="band", output="sos"),
        rng.standard_normal(dur),
    ) * np.exp(-t / 0.085)
    s = np.tanh((0.65 * body + 0.95 * nz) * 1.35)
    for b, v in snares:
        add(out, S(b), s * gain * (v / 127.0) ** 1.45)
    return np.stack([out, out], axis=1)


# ---- FX PRIMITIVES -----------------------------------------------------------------------------
def riser(fx, b0, b1, gain=0.85):
    a, b = S(b0), S(b1)
    n_s = b - a
    if n_s <= 10:
        return
    t = np.linspace(0, 1, n_s)
    noise = RNG.standard_normal((n_s, 2))
    fc = 280 * (8500 / 280) ** (t ** 1.65)
    nz = sweep_lp(filt(noise, sos_hp(240)), np.concatenate([fc, fc[-1:]]))
    amp = (t ** 2.3)[:, None]
    fr = 110.0 * 2 ** (t * 2.0)
    saw = blep_saw(fr) * 0.22 + blep_saw(fr * 1.5) * 0.13
    up = filt(np.stack([saw, saw], 1), sos_hp(220))
    add(fx, a, (nz * amp * 0.45 + up * amp * 0.30) * gain)


def rev_crash(fx, D, drop_beat, len_b, gain=1.15):
    smp = D.bank["n49_v120"][::-1]
    n_s = S(len_b)
    smp = smp[-n_s:] if len(smp) >= n_s else smp
    e = np.linspace(0, 1, len(smp)) ** 2.2
    add(fx, S(drop_beat) - len(smp), smp * e[:, None] * gain)
    t = np.arange(n_s) / SR
    sweep = np.sin(2 * np.pi * np.cumsum(30 + 42 * (t / t[-1])) / SR) * (t / t[-1]) ** 3
    add(fx, S(drop_beat) - n_s, np.stack([sweep, sweep], 1) * 0.42 * gain)


def impact(fx, D, beat, gain=0.95):
    n_s = int(1.65 * SR)
    t = np.arange(n_s) / SR
    boom = np.sin(2 * np.pi * np.cumsum(34 + 38 * np.exp(-t / 0.16)) / SR) * np.exp(-t / 0.72)
    burst = filt(RNG.standard_normal(n_s), sos_lp(2200)) * np.exp(-t / 0.12) * 0.42
    add(fx, S(beat), np.stack([boom + burst, boom + burst * 0.92], 1) * gain)
    D.hit(49, beat, 124, jitter=0)
    D.hit(57, beat, 124, jitter=0)


# ---- COMPOSITION -------------------------------------------------------------------------------
def compose():
    D = Drums()
    O = Orch()
    lead = np.zeros((TOTAL, 2), dtype=np.float32)
    vlead = np.zeros((TOTAL, 2), dtype=np.float32)
    pads = np.zeros((TOTAL, 2), dtype=np.float32)
    pads_brk = np.zeros((TOTAL, 2), dtype=np.float32)
    arp = np.zeros((TOTAL, 2), dtype=np.float32)
    reese = np.zeros((TOTAL, 2), dtype=np.float32)
    sub = np.zeros((TOTAL, 2), dtype=np.float32)
    gtrL = np.zeros(TOTAL, dtype=np.float32)
    gtrR = np.zeros(TOTAL, dtype=np.float32)
    fx = np.zeros((TOTAL, 2), dtype=np.float32)
    sfx = np.zeros((TOTAL, 2), dtype=np.float32)
    sfx_log = []
    rngL, rngR = np.random.default_rng(51), np.random.default_rng(91)

    # ---- Helpers ----
    def play_lead(buf, notes, kind="ss", vel=1.0, oct_double=False):
        prev, prev_end = None, -9
        for (b, d, m) in notes:
            legato = abs(b - prev_end) < 0.02
            if kind == "ss":
                seg = supersaw_note(
                    m, d * 0.96, voices=7, detune=15,
                    prev=prev if legato else None, glide=0.026,
                    vib=0.20 if d >= 1.0 else 0.0,
                )
                if oct_double:
                    seg = seg + 0.42 * supersaw_note(m - 12, d * 0.96, voices=5, detune=11)
            else:
                seg = supersaw_note(
                    m, d * 0.97, voices=3, detune=8,
                    prev=prev if legato else None, glide=0.036,
                    vib=0.26 if d >= 1.0 else 0.0,
                    adsr=(0.008, 0.18, 0.84, 0.12), spread=0.38,
                )
            add(buf, S(b), seg * vel)
            prev, prev_end = m, b + d

    def play_pads(buf, b0, b1, lo=52, hi=74, adsr=(0.04, 0.4, 0.85, 0.35), vel=1.0, voices=7, detune=24):
        prev = None
        for (b, d, r, pcs, bpc, q) in chord_events(b0, b1):
            v = voice_lead(pcs, prev, lo, hi)
            prev = v
            for m in v:
                add(buf, S(b), vel * supersaw_note(m, d, voices=voices, detune=detune, adsr=adsr, spread=1.0) / len(v) * 1.65)

    def bass_line(b0, b1, pattern="8ths", vel=1.0, sub_vel=1.0):
        for (b, d, r, pcs, bpc, q) in chord_events(b0, b1):
            root = low_note(bpc, 28)
            if pattern == "8ths":
                steps = [(b + x * 0.5, 0.46) for x in range(int(d * 2))]
            elif pattern == "gallop":
                steps = []
                for q_ in range(int(d)):
                    steps += [(b + q_, 0.46), (b + q_ + 0.5, 0.22), (b + q_ + 0.75, 0.22)]
            elif pattern == "pulse":
                steps = [(b + x * 1.0, 0.88) for x in range(int(d))]
            elif pattern == "half2":
                steps = [(b, 1.9), (b + 2.5, 1.4)] if d >= 4 else [(b, d * 0.95)]
            else:
                steps = [(b, d * 0.96)]
            for (sb, sd) in steps:
                m = root
                gate = S(sd)
                n_s = gate + int(0.022 * SR)
                t = np.arange(n_s) / SR
                e = np.minimum(1, t / 0.003)
                e[gate:] *= np.linspace(1, 0, n_s - gate)
                f0 = np.full(n_s, hz(m + 12))
                rs = (
                    blep_saw(f0 * 2 ** (-10 / 1200), RNG.random())
                    + blep_saw(f0 * 2 ** (10 / 1200), RNG.random())
                    + 0.55 * blep_saw(f0 * 0.5, RNG.random())
                )
                add(reese, S(sb), np.stack([rs, rs], 1) * (e * vel * 0.48)[:, None])
                # Pure sine + subtle warm 2nd harmonic so sub translates on headphones & speakers!
                sn = np.sin(2 * np.pi * hz(m) * t) + 0.12 * np.sin(4 * np.pi * hz(m) * t)
                add(sub, S(sb), np.stack([sn, sn], 1) * (e * sub_vel)[:, None])

    def guitars(b0, b1, style, vel=0.85, mute_override=None):
        for (b, d, r, pcs, bpc, q) in chord_events(b0, b1):
            root = low_note(r, 40)
            steps = []
            if style == "gallop":
                for q_ in range(int(d)):
                    steps += [(b + q_, 0.44, True), (b + q_ + 0.5, 0.22, True), (b + q_ + 0.75, 0.22, True)]
                steps[0] = (b, 0.88, False)
            elif style == "wall8":
                steps = [(b + x * 0.5, 0.47, False) for x in range(int(d * 2))]
            elif style == "chug16":
                steps = [(b + x * 0.25, 0.22, True) for x in range(int(d * 4))]
                steps[0] = (b, 0.46, False)
            elif style == "half":
                steps = [(b, 1.85, False), (b + 2.5, 0.22, True), (b + 2.75, 0.22, True), (b + 3, 0.92, False)] if d >= 4 else [(b, d, False)]
            else:
                steps = [(b, d * 0.96, False)]
            for (sb, sd, mute) in steps:
                if mute_override is not None:
                    mute = mute_override
                strs = (0, 7, 12) if not mute else (0, 7)
                for buf, rg, jit in ((gtrL, rngL, 0.0), (gtrR, rngR, 0.0055)):
                    di = power_chord_di(root, sd, mute, vel * (0.88 if mute else 1.0), rg, strs)
                    add(buf, S(sb) + int(rg.uniform(-jit, jit) * SR), di)

    def arp16(b0, b1, vel=1.0, octs=(64, 88)):
        for (b, d, r, pcs, bpc, q) in chord_events(b0, b1):
            tones = sorted({low_note(p, octs[0]) for p in pcs} | {low_note(p, octs[0]) + 12 for p in pcs})
            seq = tones + tones[-2:0:-1]
            for k in range(int(d * 4)):
                m = seq[k % len(seq)]
                add(arp, S(b + k * 0.25), pluck_note(m, 0.23) * vel * (1.0 if k % 4 == 0 else 0.72))

    def strings_chords(b0, b1, ch=0, lo=55, hi=79, vel=82, dur_scale=1.0, oct_bass=True):
        prev = None
        for (b, d, r, pcs, bpc, q) in chord_events(b0, b1):
            v = voice_lead(pcs, prev, lo, hi)
            prev = v
            for m in v:
                O.st["strings"].note(ch, b, d * dur_scale, m, vel=vel, vel_jit=5)
            if oct_bass:
                O.st["strings"].note(ch, b, d * dur_scale, low_note(bpc, 40), vel=vel, vel_jit=5)

    def brass_stabs(b0, b1, vel=98, hits=(0.0,)):
        prev = None
        for (b, d, r, pcs, bpc, q) in chord_events(b0, b1):
            v = voice_lead(pcs, prev, 55, 74)
            prev = v
            for h in hits:
                if h < d:
                    for m in v:
                        O.st["brass"].note(0, b + h, 0.42, m, vel=vel, vel_jit=5)
                    O.st["brass"].note(1, b + h, 0.45, low_note(bpc, 40), vel=vel, vel_jit=5)

    def rock_beat(b0, b1, crash_every=4, fill_every=8, kick=(0, 1.5, 2), snare=(1, 3), hat="8ths", vel=1.0):
        for bar in range(b0, b1):
            k = bar - b0
            base = bar * 4
            fill = fill_every and (k % fill_every == fill_every - 1)
            if crash_every and k % crash_every == 0:
                D.hit(49 if (k // crash_every) % 2 == 0 else 57, base, int(112 * vel))
            for x in kick:
                if fill and x >= 2:
                    continue
                D.hit(36, base + x, int(112 * vel))
            for x in snare:
                if fill and x >= 2:
                    continue
                D.hit(38, base + x, int((116 if x in (1, 3) else 94) * vel))
            if hat == "8ths":
                for x in range(8):
                    if fill and x >= 4:
                        continue
                    D.hit(42, base + x * 0.5, int((88 if x % 2 == 0 else 66) * vel))
            elif hat == "ride":
                for x in range(8):
                    D.hit(51 if x % 2 else 53, base + x * 0.5, int((92 if x % 2 == 0 else 70) * vel))
            elif hat == "crashride":
                for x in range(4):
                    if fill and x >= 2:
                        continue
                    if not (x == 0 and crash_every and k % crash_every == 0):
                        D.hit(49 if x % 2 == 0 else 57, base + x, int(86 * vel))
                    D.hit(46, base + x + 0.5, int(74 * vel))
            if fill:
                toms = [50, 50, 48, 48, 47, 45, 43, 41]
                for i, tn in enumerate(toms):
                    D.hit(tn if i % 2 == 0 else 38, base + 2 + i * 0.25, int((96 + i * 3) * vel))
                D.hit(36, base + 2, int(108 * vel))
                D.hit(36, base + 3, int(108 * vel))

    # ============================================================================================
    # INTRO (Bars 0-15, 0:00.0 - 0:21.8)
    # ============================================================================================
    # Bars 0-7: Dark atmospheric piano + harp arpeggio + clock ticking hats + low-passed pad
    play_pads(pads_brk, 0, 16, lo=48, hi=72, adsr=(0.5, 0.6, 0.88, 0.9), vel=0.75, detune=26)
    for (b, d, r, pcs, bpc, q) in chord_events(0, 8):
        # Dark piano bass octaves + harp 8th arpeggio
        O.st["piano"].note(0, b, d * 0.95, low_note(bpc, 36), vel=76)
        O.st["piano"].note(0, b, d * 0.95, low_note(bpc, 48), vel=68)
        harp_notes = sorted({low_note(p, 60) for p in pcs} | {low_note(p, 72) for p in pcs})
        seq = harp_notes + harp_notes[-2:0:-1]
        for k in range(int(d * 2)):
            O.st["piano"].note(1, b + k * 0.5, 0.8, seq[k % len(seq)], vel=74 + (k % 2) * 10)
    # Ticking tension hats (bars 2-7)
    for bar in range(2, 8):
        for x in range(8):
            D.hit(42, bar * 4 + x * 0.5, 58 + (bar - 2) * 5 if x % 2 == 0 else 40 + (bar - 2) * 3)
    # Authentic non-vocal soundbytes in Intro!
    place_sfx(sfx, sfx_log, "Intro Poké Ball Throw", f"{GAME_SE}/Battle throw.ogg",
              beat=0.5, gain=0.42, pan=-0.30, trim_sec=0.70, delay_wet=0.22)
    place_sfx(sfx, sfx_log, "Intro Poké Ball Snap", f"{GAME_SE}/Battle catch click.ogg",
              beat=3 * 4 + 0.0, gain=0.45, pan=+0.25, trim_sec=0.35, delay_wet=0.18)
    place_sfx(sfx, sfx_log, "Intro Blade Unsheathe", f"{CC0_SE}/PF_SFX_SwordUnsheathe.ogg",
              beat=7 * 4 + 0.5, gain=0.46, pan=+0.15, trim_sec=1.15, hp_hz=300, lp_hz=9500)

    # Bars 8-15: Rising bass pulse + floor toms + staccato strings + piano chords -> Verse 1
    bass_line(8, 16, "pulse", vel=0.72, sub_vel=0.75)
    guitars(8, 16, "chug16", vel=0.65)
    arp16(8, 16, vel=0.58, octs=(64, 88))
    strings_chords(8, 16, vel=76)
    for bar in range(8, 14):
        for x in range(8):
            D.hit(41 if x % 2 == 0 else 43, bar * 4 + x * 0.5, 86 + (bar - 8) * 4)
        D.hit(36, bar * 4, 104 + (bar - 8) * 2)
        D.hit(36, bar * 4 + 2, 98 + (bar - 8) * 2)
    rock_beat(14, 16, crash_every=2, fill_every=2, vel=0.92)
    for k in range(32):
        O.st["timp"].note(0, 14 * 4 + k * 0.25, 0.25, N("B2"), vel=52 + k * 2)
    riser(fx, 12 * 4, 15 * 4 + 3.5, gain=0.68)
    place_sfx(sfx, sfx_log, "Intro Encounter Glint", f"{GAME_SE}/Exclaim.ogg",
              beat=15 * 4 + 3.0, gain=0.40, pan=0.0, trim_sec=0.36, hp_hz=400, lp_hz=8500)

    # ============================================================================================
    # SECTION A — VERSE 1 (Bars 16-31, 0:21.8 - 0:43.6)  [LOOPSTART = BAR 16]
    # ============================================================================================
    a0 = VERSE1[0]
    guitars(a0, a0 + 16, "gallop", vel=0.78)
    bass_line(a0, a0 + 16, "gallop", vel=0.82, sub_vel=0.86)
    rock_beat(a0, a0 + 16, crash_every=4, fill_every=8, vel=0.90)
    play_lead(vlead, place(VERSE_1A, a0), kind="mono", vel=0.82)
    play_lead(vlead, place(VERSE_1B, a0 + 8), kind="mono", vel=0.88)
    # Warm French horn & string counter-pad (controlled so Drop 1 still explodes!)
    for (b, d, m) in place(VERSE_1A, a0) + place(VERSE_1B, a0 + 8):
        O.st["brass"].note(1, b, d * 0.94, m - 12, vel=84, vel_jit=5)
    arp16(a0 + 8, a0 + 16, vel=0.52, octs=(64, 88))
    strings_chords(a0, a0 + 16, vel=72)
    play_pads(pads, a0, a0 + 16, vel=0.52)
    place_sfx(sfx, sfx_log, "Verse 1 Menu Blip Accent", f"{GAME_SE}/GUI sel decision.ogg",
              beat=(a0 + 7) * 4 + 3.5, gain=0.36, pan=-0.35, trim_sec=0.30, delay_wet=0.20)
    place_sfx(sfx, sfx_log, "Verse 1 Blade Parry Pivot", f"{CC0_SE}/PF_SFX_SwordParry.ogg",
              beat=(a0 + 15) * 4 + 3.0, gain=0.44, pan=+0.30, trim_sec=0.75, hp_hz=350)

    # ============================================================================================
    # PRE-DROP BREAKDOWN & CHASM (Bars 32-39, 0:43.6 - 0:54.5)
    # ============================================================================================
    k0 = BRK1[0]
    play_pads(pads_brk, k0, k0 + 8, lo=48, hi=76, adsr=(0.55, 0.8, 0.90, 1.1), vel=0.95, detune=28)
    for (b, d, m) in place(BRK_MOTIF, k0):
        O.st["piano"].note(0, b, d * 1.12, m, vel=90, vel_jit=5)
        O.st["piano"].note(0, b, d * 1.12, m - 12, vel=74, vel_jit=5)
        if b >= (k0 + 2) * 4:
            O.st["violin"].note(0, b, d * 0.98, m, vel=94, vibrato=0.16)
    for (b, d, r, pcs, bpc, q) in chord_events(k0, k0 + 8):
        O.st["piano"].note(0, b, d, low_note(bpc, 36), vel=70)
        O.st["piano"].note(0, b + 2, 2, low_note(bpc, 36) + 7, vel=60)
        O.st["choir"].note(0, b, d, low_note(pcs[1 if len(pcs) > 1 else 0], 60), vel=84)
        O.st["choir"].note(0, b, d, low_note(r, 55), vel=78)
    # Riser bars 38-39
    for x in range(4):
        D.hit(36, 38 * 4 + x, 96 + x * 4)
    for x in range(5):
        D.hit(36, 39 * 4 + x * 0.5, 108)
    D.roll(38 * 4, 39 * 4 + 2.25, 58, 122, [
        (38 * 4 + 2, 0.5), (39 * 4, 0.25), (39 * 4 + 1.25, 0.125), (39 * 4 + 2.25, 0.0625)
    ])
    for k in range(50):
        bt = 38 * 4 + k * 0.125
        if bt >= 39 * 4 + 2.25:
            break
        O.st["timp"].note(0, bt, 0.125, N("B2"), vel=int(42 + 80 * (bt - 38 * 4) / 6.25))
    riser(fx, 36 * 4, 39 * 4 + 2.25, gain=0.92)
    rev_crash(fx, D, DROPS[0], 1.75)

    # Rhythmic Game Soundbytes inside Breakdown 1 & Pre-Drop 1 Razor Chasm!
    place_sfx(sfx, sfx_log, "Breakdown 1 Shiny Sparkle", f"{GAME_SE}/EBDX/Shiny.wav",
              beat=35 * 4 + 3.0, gain=0.44, pan=+0.40, trim_sec=0.80, delay_wet=0.25)
    place_sfx(sfx, sfx_log, "Pre-Drop 1 Stat-Up Chime", f"{GAME_SE}/Anim/increase.ogg",
              beat=38 * 4 + 0.0, gain=0.52, pan=-0.20, trim_sec=1.15, hp_hz=280, lp_hz=9000)
    place_sfx(sfx, sfx_log, "Drop 1 Chasm Blade Draw", f"{CC0_SE}/PF_SFX_SwordUnsheathe.ogg",
              beat=39 * 4 + 2.35, gain=0.56, pan=0.0, trim_sec=0.56, hp_hz=320, lp_hz=9500)
    place_sfx(sfx, sfx_log, "Drop 1 Chasm Ball Click", f"{GAME_SE}/Battle catch click.ogg",
              beat=39 * 4 + 3.5, gain=0.50, pan=+0.10, trim_sec=0.22, hp_hz=240)

    # ============================================================================================
    # SECTION B — DROP 1 (Bars 40-55) & B2 WAVE (Bars 56-63)  [0:54.5 - 1:27.3]
    # ============================================================================================
    def render_drop(b0, transpose, intensity=1.0, wave_bars=True):
        hook = place(HOOK, b0, transpose) + place(HOOK_END, b0 + 8, transpose)
        play_lead(lead, hook, kind="ss", vel=0.95 * (1.0 + 0.08 * (intensity - 1.0)), oct_double=True)
        for (b, d, m) in hook:
            O.st["strings"].note(1, b, d, m, vel=94, vel_jit=4)
            O.st["strings"].note(1, b, d, m - 12, vel=86, vel_jit=4)
        guitars(b0, b0 + 16, "wall8", vel=0.92)
        bass_line(b0, b0 + 16, "8ths", vel=0.96, sub_vel=1.0 * intensity)
        play_pads(pads, b0, b0 + 16, vel=0.96)
        arp16(b0, b0 + 16, vel=0.62 * intensity, octs=(64 + transpose, 88 + transpose))
        strings_chords(b0, b0 + 16, vel=88)
        brass_stabs(b0, b0 + 16, vel=102, hits=(0.0, 1.5))
        rock_beat(
            b0, b0 + 16, crash_every=4, fill_every=8,
            kick=(0, 1.5, 2, 3.5) if intensity > 1.05 else (0, 1.5, 2),
            hat="crashride", vel=1.0,
        )
        for (b, d, r, pcs, bpc, q) in chord_events(b0, b0 + 16):
            O.st["choir"].note(0, b, d, low_note(pcs[0], 60), vel=int(86 * intensity))
            O.st["choir"].note(0, b, d, low_note(pcs[-1] if len(pcs) > 2 else pcs[0], 64), vel=int(82 * intensity))
        impact(fx, D, b0 * 4, gain=0.95 * intensity)
        O.st["timp"].note(0, b0 * 4, 1.0, low_note(parse_chord(PROG[b0])[0], 40), vel=126)

        if wave_bars:
            w0 = b0 + 16
            wmel = place(WAVE_MEL, w0, transpose)
            play_lead(lead, wmel, kind="ss", vel=0.92, oct_double=(intensity > 1.05))
            for (b, d, m) in wmel:
                O.st["violin"].note(0, b, d * 0.96, m, vel=106, vibrato=0.18)
                O.st["brass"].note(0, b, d * 0.92, m - 12, vel=92)
            guitars(w0, w0 + 8, "wall8", vel=0.92)
            bass_line(w0, w0 + 8, "8ths", vel=0.98, sub_vel=1.02 * intensity)
            play_pads(pads, w0, w0 + 8, vel=0.96)
            arp16(w0, w0 + 8, vel=0.68 * intensity, octs=(64 + transpose, 88 + transpose))
            strings_chords(w0, w0 + 8, vel=90)
            brass_stabs(w0, w0 + 8, vel=104, hits=(0.0, 2.0))
            rock_beat(
                w0, w0 + 8, crash_every=4, fill_every=8,
                kick=(0, 1.5, 2, 3.5) if intensity > 1.05 else (0, 1.5, 2),
                hat="ride", vel=1.0,
            )
            for (b, d, r, pcs, bpc, q) in chord_events(w0, w0 + 8):
                O.st["choir"].note(0, b, d, low_note(pcs[0], 60), vel=int(90 * intensity))
                O.st["choir"].note(0, b, d, low_note(pcs[-1], 67), vel=int(86 * intensity))

    render_drop(DROP1[0], transpose=0, intensity=1.0, wave_bars=True)
    place_sfx(sfx, sfx_log, "Drop 1->Verse 2 Parry", f"{CC0_SE}/PF_SFX_SwordParry.ogg",
              beat=63 * 4 + 3.0, gain=0.45, pan=-0.25, trim_sec=0.72, hp_hz=350)

    # ============================================================================================
    # SECTION C — VERSE 2 / RIVAL DUEL (Bars 64-79, 1:27.3 - 1:49.1)
    # ============================================================================================
    v2 = VERSE2[0]
    # Bars 64-71: Half-time heavy groove with Guitar/Synth CALL vs Solo Violin ANSWER!
    guitars(v2, v2 + 8, "half", vel=0.86)
    bass_line(v2, v2 + 8, "half2", vel=0.90, sub_vel=0.92)
    for bar in range(v2, v2 + 8):
        base = bar * 4
        if (bar - v2) % 4 == 0:
            D.hit(57, base, 110)
        D.hit(36, base, 114)
        D.hit(36, base + 2.5, 102)
        D.hit(38, base + 2, 118)
        for x in range(8):
            D.hit(51 if x % 2 else 53, base + x * 0.5, 86 if x % 2 == 0 else 66)
    play_lead(vlead, place(V2_CALL_1, v2), kind="mono", vel=0.88)
    for (b, d, m) in place(V2_CALL_1, v2):
        O.st["brass"].note(1, b, d * 0.92, m - 12, vel=90)
    for (b, d, m) in place(V2_ANS_1, v2):
        O.st["violin"].note(0, b, d * 0.98, m, vel=110, vibrato=0.20)
        O.st["strings"].note(1, b, d * 0.96, m - 12, vel=86)
    strings_chords(v2, v2 + 8, vel=80)
    play_pads(pads, v2, v2 + 8, vel=0.68)

    # Bars 72-79: Double-time duel escalation (Violin + Synth duet!)
    guitars(v2 + 8, v2 + 16, "gallop", vel=0.88)
    bass_line(v2 + 8, v2 + 16, "gallop", vel=0.92, sub_vel=0.94)
    rock_beat(v2 + 8, v2 + 16, crash_every=4, fill_every=8, vel=0.96)
    duel2 = place(V2_DUEL_2, v2 + 8)
    play_lead(vlead, duel2, kind="mono", vel=0.84)
    for (b, d, m) in duel2:
        O.st["violin"].note(0, b, d * 0.98, m, vel=108, vibrato=0.18)
    arp16(v2 + 8, v2 + 16, vel=0.58, octs=(64, 88))
    strings_chords(v2 + 8, v2 + 16, vel=84)
    play_pads(pads, v2 + 8, v2 + 16, vel=0.72)

    # Rhythmic Game Soundbytes in Verse 2 Rival Duel
    place_sfx(sfx, sfx_log, "Verse 2 Battle Recall Sweep", f"{GAME_SE}/Battle recall.ogg",
              beat=(v2 + 3) * 4 + 3.5, gain=0.40, pan=+0.38, trim_sec=0.45, delay_wet=0.22)
    place_sfx(sfx, sfx_log, "Verse 2 Poké Ball Send-Out", f"{GAME_SE}/Battle jump to ball.ogg",
              beat=(v2 + 7) * 4 + 3.25, gain=0.42, pan=-0.32, trim_sec=0.72, delay_wet=0.18)
    place_sfx(sfx, sfx_log, "Verse 2 Duel Steel Parry", f"{CC0_SE}/PF_SFX_SwordParry.ogg",
              beat=(v2 + 11) * 4 + 3.5, gain=0.42, pan=+0.28, trim_sec=0.65, hp_hz=350)

    # ============================================================================================
    # SECTION D — EXTENDED BRIDGE: WAYFARER MEADOW MEMORY (Bars 80-91) + BUILD 2 (Bars 92-99)
    # ============================================================================================
    br0 = BRIDGE[0]
    play_pads(pads_brk, br0, br0 + 12, lo=48, hi=76, adsr=(0.65, 0.8, 0.90, 1.2), vel=0.96, detune=30)
    # Expressive piano arpeggios + solo violin quoting Wayfarer Meadow Memory!
    for (b, d, r, pcs, bpc, q) in chord_events(br0, br0 + 12):
        O.st["piano"].note(0, b, d * 1.02, low_note(bpc, 36), vel=72)
        O.st["piano"].note(0, b + 1, 2.8, low_note(bpc, 48), vel=64)
        O.st["piano"].note(0, b + 2, 1.9, low_note(pcs[-1], 55), vel=62)
        # Harp gentle shimmer on bars 84-91
        if b >= (br0 + 4) * 4:
            harp_notes = sorted({low_note(p, 60) for p in pcs} | {low_note(p, 72) for p in pcs})
            for k in range(int(d * 2)):
                O.st["piano"].note(1, b + k * 0.5, 0.75, harp_notes[k % len(harp_notes)], vel=68)
        O.st["choir"].note(0, b, d, low_note(pcs[0], 57), vel=82)
        O.st["choir"].note(0, b, d, low_note(pcs[1 if len(pcs) > 1 else 0], 62), vel=80)
    w_notes = place(WAYFARER_BRIDGE, br0)
    for (b, d, m) in w_notes:
        O.st["piano"].note(0, b, d * 1.08, m, vel=86, vel_jit=5)
        O.st["violin"].note(0, b, d * 0.98, m, vel=106, vibrato=0.22)
        if b >= (br0 + 4) * 4:
            O.st["strings"].note(0, b, d * 0.98, m - 12, vel=84)

    # Layered rhythmic non-vocal Game Soundbytes in Extended Memory Breakdown!
    place_sfx(sfx, sfx_log, "Bridge Crystal Ring Harmonic", f"{GAME_SE}/Ring Glass Harmonic.ogg",
              beat=br0 * 4 + 0.0, gain=0.40, pan=0.0, trim_sec=2.4, hp_hz=260, lp_hz=8500)
    place_sfx(sfx, sfx_log, "Bridge Poké Ball Click", f"{GAME_SE}/Battle catch click.ogg",
              beat=(br0 + 3) * 4 + 3.0, gain=0.46, pan=-0.35, trim_sec=0.25, delay_wet=0.28)
    place_sfx(sfx, sfx_log, "Bridge Menu Cursor Echo", f"{GAME_SE}/GUI sel cursor.ogg",
              beat=(br0 + 3) * 4 + 3.5, gain=0.36, pan=+0.35, trim_sec=0.30, delay_wet=0.30)
    place_sfx(sfx, sfx_log, "Bridge Shiny Sparkle Shimmer", f"{GAME_SE}/Anim/Shiny sparkle.ogg",
              beat=(br0 + 5) * 4 + 3.5, gain=0.44, pan=+0.30, trim_sec=0.78, delay_wet=0.25)
    place_sfx(sfx, sfx_log, "Bridge Battle Recall Memory", f"{GAME_SE}/Battle recall.ogg",
              beat=(br0 + 7) * 4 + 3.0, gain=0.42, pan=-0.30, trim_sec=0.46, delay_wet=0.25)
    # Subtle Aegislash metallic shield-ring cry awakening at the pivot bar (low-passed + hall-verbed!)
    place_sfx(sfx, sfx_log, "Bridge Aegislash Metallic Cry", f"{GAME_SE}/Cries/AEGISLASH.ogg",
              beat=(br0 + 11) * 4 + 1.5, gain=0.34, pan=0.0, trim_sec=0.95, hp_hz=280, lp_hz=5200, delay_wet=0.32)

    # ---- BUILD 2 (Bars 92-99, 2:05.5 - 2:16.4): Massive double-time riser into F# minor! ----
    u0 = BUILD2[0]
    play_pads(pads_brk, u0, u0 + 8, lo=52, hi=78, adsr=(0.2, 0.5, 0.90, 0.6), vel=0.96, detune=28)
    arp16(u0, u0 + 8, vel=0.72, octs=(66, 90))
    strings_chords(u0, u0 + 8, vel=90, oct_bass=False)
    for bar in range(u0, u0 + 4):
        for x in range(4):
            D.hit(36, bar * 4 + x, 102 + (bar - u0) * 3)
    for bar in range(u0 + 4, u0 + 7):
        for x in range(8):
            D.hit(36, bar * 4 + x * 0.5, 110 + (bar - (u0 + 4)) * 3)
    for x in range(5):
        D.hit(36, (u0 + 7) * 4 + x * 0.5, 118)
    D.roll(u0 * 4 + 8, (u0 + 7) * 4 + 2.25, 54, 126, [
        ((u0 + 4) * 4, 1.0),
        ((u0 + 5) * 4, 0.5),
        ((u0 + 6) * 4, 0.25),
        ((u0 + 7) * 4 + 1.25, 0.125),
        ((u0 + 7) * 4 + 2.25, 0.0625),
    ])
    for k in range(int(22.25 * 8)):
        bt = (u0 + 2) * 4 + k * 0.125
        if bt >= (u0 + 7) * 4 + 2.25:
            break
        O.st["timp"].note(0, bt, 0.125, N("C#3"), vel=int(40 + 84 * (bt - (u0 + 2) * 4) / 22.25))
    build_brass = [
        (0, 0, 4, "A4"), (1, 0, 4, "B4"), (2, 0, 4, "C#5"), (3, 0, 4, "F5"),
        (4, 0, 4, "F#5"), (5, 0, 4, "G#5"), (6, 0, 4, "A#5"), (7, 0, 2.25, "C#6"),
    ]
    for (b, d, m) in place(build_brass, u0):
        O.st["brass"].note(0, b, d, m, vel=98)
        O.st["choir"].note(0, b, d, m, vel=88)
    riser(fx, (u0 + 2) * 4, (u0 + 7) * 4 + 2.25, gain=1.0)
    rev_crash(fx, D, DROPS[1], 1.75, gain=1.25)

    place_sfx(sfx, sfx_log, "Build 2 Stat-Up Climb", f"{GAME_SE}/Anim/increase.ogg",
              beat=(u0 + 4) * 4 + 0.0, gain=0.52, pan=+0.22, trim_sec=1.25, hp_hz=280, lp_hz=9000)
    place_sfx(sfx, sfx_log, "Drop 2 Chasm Blade Draw", f"{CC0_SE}/PF_SFX_SwordUnsheathe.ogg",
              beat=(u0 + 7) * 4 + 2.35, gain=0.58, pan=0.0, trim_sec=0.56, hp_hz=320, lp_hz=9500)
    place_sfx(sfx, sfx_log, "Drop 2 Chasm Trigger Click", f"{CC0_SE}/PF_SFX_DetonateClick.ogg",
              beat=(u0 + 7) * 4 + 3.5, gain=0.52, pan=0.0, trim_sec=0.14, hp_hz=300)

    # ============================================================================================
    # SECTION E — DROP 2 CLIMAX (+2 SEMITONES = F# MINOR! Bars 100-123, 2:16.4 - 2:49.1)
    # ============================================================================================
    render_drop(DROP2[0], transpose=2, intensity=1.16, wave_bars=True)
    # Double-kick war-drum climaxes on final phrases of Drop 2 & Overdrive Wave!
    for bar in (DROP2[0] + 7, DROP2[0] + 15, DROP2B[0] + 6, DROP2B[0] + 7):
        for x in range(16):
            D.hit(36, bar * 4 + x * 0.25, 92 + (x % 2) * 12)
    # Glass Shatter downbeat accent on Drop 2 Climax + Shiny overdrive burst on Bar 116!
    place_sfx(sfx, sfx_log, "Drop 2 Glass Shatter Impact", f"{GAME_SE}/Glass Shatter Burst.ogg",
              beat=DROP2[0] * 4 + 0.0, gain=0.48, pan=0.0, trim_sec=0.95, hp_hz=500, lp_hz=9500)
    place_sfx(sfx, sfx_log, "Drop 2 Overdrive Shiny Burst", f"{GAME_SE}/EBDX/Shiny.wav",
              beat=DROP2B[0] * 4 + 0.0, gain=0.44, pan=-0.28, trim_sec=0.78, delay_wet=0.20)

    # ============================================================================================
    # SECTION F — TURNAROUND BRIDGE (Bars 124-139, 2:49.1 - 3:10.9) -> LOOPS TO BAR 16!
    # ============================================================================================
    t0 = TURN[0]
    # Bars 124-127: High-energy F#m -> D/E brass & guitar stabs descending from climax
    turn_stabs = [
        (t0 * 4, "D"), (t0 * 4 + 1.5, "D"), (t0 * 4 + 3, "D"),
        (t0 * 4 + 4, "E"), (t0 * 4 + 5.5, "E"), (t0 * 4 + 7, "E"),
        (t0 * 4 + 8, "F#m"), (t0 * 4 + 10, "F#m"), (t0 * 4 + 12, "D"), (t0 * 4 + 14, "D"),
    ]
    for (bt, sym) in turn_stabs:
        r, pcs, bpc, q = parse_chord(sym)
        for m in voice_lead(pcs, None, 55, 74):
            O.st["brass"].note(0, bt, 0.44, m, vel=110)
            O.st["stacc"].note(0, bt, 0.30, m + 12, vel=100)
        O.st["brass"].note(1, bt, 0.45, low_note(r, 40), vel=110)
        D.hit(36, bt, 118)
        D.hit(57 if bt in (t0 * 4, t0 * 4 + 8) else 41, bt, 110)
    guitars(t0, t0 + 4, "wall8", vel=0.88)
    bass_line(t0, t0 + 4, "8ths", vel=0.92, sub_vel=0.96)
    rock_beat(t0, t0 + 4, crash_every=2, fill_every=4, hat="ride", vel=0.98)
    strings_chords(t0, t0 + 4, vel=88)
    play_pads(pads, t0, t0 + 4, vel=0.80)

    # Bars 128-131: Home key E minor locks back in!
    guitars(t0 + 4, t0 + 8, "gallop", vel=0.88)
    bass_line(t0 + 4, t0 + 8, "gallop", vel=0.90, sub_vel=0.92)
    rock_beat(t0 + 4, t0 + 8, crash_every=4, fill_every=4, vel=0.95)
    strings_chords(t0 + 4, t0 + 8, vel=84)
    play_pads(pads, t0 + 4, t0 + 8, vel=0.70)
    play_lead(vlead, place([
        (0, 0, 2, "C5"), (0, 2, 2, "G5"),
        (1, 0, 2, "F#5"), (1, 2, 2, "D5"),
        (2, 0, 3, "E5"), (2, 3, 1, "B4"),
        (3, 0, 4, "E5"),
    ], t0 + 4), kind="mono", vel=0.86)

    # Bars 132-135: Brief dramatic tension pivot (sub eases back, Poké Ball throw + snap!)
    play_pads(pads_brk, t0 + 8, t0 + 12, lo=50, hi=74, adsr=(0.2, 0.5, 0.85, 0.5), vel=0.84, detune=26)
    arp16(t0 + 8, t0 + 12, vel=0.62, octs=(64, 88))
    strings_chords(t0 + 8, t0 + 12, vel=82)
    for bar in range(t0 + 8, t0 + 12):
        for x in range(8):
            D.hit(41 if x % 2 == 0 else 43, bar * 4 + x * 0.5, 88 + (bar - (t0 + 8)) * 5)
        D.hit(36, bar * 4, 108)
        D.hit(36, bar * 4 + 2, 104)
    place_sfx(sfx, sfx_log, "Turnaround Poké Ball Throw", f"{GAME_SE}/Battle throw.ogg",
              beat=(t0 + 10) * 4 + 2.0, gain=0.44, pan=-0.28, trim_sec=0.68, delay_wet=0.18)
    place_sfx(sfx, sfx_log, "Turnaround Poké Ball Snap", f"{GAME_SE}/Battle catch click.ogg",
              beat=(t0 + 11) * 4 + 3.0, gain=0.46, pan=+0.28, trim_sec=0.25)

    # Bars 136-139: Full-throttle turnaround + rising 16th scale run into LOOPSTART (Bar 16)
    guitars(t0 + 12, t0 + 16, "gallop", vel=0.84)
    bass_line(t0 + 12, t0 + 16, "gallop", vel=0.88, sub_vel=0.90)
    rock_beat(t0 + 12, t0 + 16, crash_every=2, fill_every=2, vel=0.94)
    strings_chords(t0 + 12, t0 + 16, vel=84)
    play_pads(pads, t0 + 12, t0 + 16, vel=0.66)
    for k in range(16):
        m = N("B4") + [0, 2, 3, 5, 7, 8, 10, 11, 12, 14, 15, 17, 19, 20, 22, 23][k]
        O.st["stacc"].note(0, (t0 + 15) * 4 + k * 0.25, 0.22, m, vel=88 + k * 2)
        add(arp, S((t0 + 15) * 4 + k * 0.25), pluck_note(m, 0.21) * 0.72)
    for (b, d, m) in place([(0, 0, 4, "E5"), (1, 0, 4, "G5"), (2, 0, 4, "F#5"), (3, 0, 4, "B5")], t0 + 12):
        play_lead(vlead, [(b, d, m)], kind="mono", vel=0.80)
        O.st["violin"].note(0, b, d, m, vel=96)

    # Render FluidSynth orchestra stems (cached!)
    orch = O.render()
    return dict(
        D=D, orch=orch, lead=lead, vlead=vlead, pads=pads, pads_brk=pads_brk,
        arp=arp, reese=reese, sub=sub, gtrL=gtrL, gtrR=gtrR, fx=fx, sfx=sfx,
        sfx_log=sfx_log,
    )


# ---- MIXING, EQ CARVING, MACRO-DYNAMICS & MASTERING -------------------------------------------
def sidechain(kicks, depth, rel=0.14):
    env = np.ones(TOTAL)
    rs = int(rel * SR)
    t = np.arange(rs) / SR
    curve = 1.0 - depth * (1.0 - (t / rel) ** 0.75)
    for b, v in kicks:
        i = S(b)
        e = min(TOTAL, i + rs)
        if e > i:
            env[i:e] = np.minimum(env[i:e], curve[:e - i])
    return env[:, None]


def compressor(x, thr_db, ratio, tau=0.03, makeup_db=0.0, knee=6.0):
    lvl = np.max(np.abs(x), axis=1) ** 2
    a = math.exp(-1.0 / (tau * SR))
    env = signal.lfilter([1 - a], [1, -a], lvl)
    edb = 10.0 * np.log10(env + 1e-12)
    over = edb - thr_db
    gr = np.where(
        over <= -knee / 2, 0.0,
        np.where(
            over >= knee / 2, over * (1 - 1 / ratio),
            (1 - 1 / ratio) * (over + knee / 2) ** 2 / (2 * knee),
        ),
    )
    return x * (10.0 ** ((-gr + makeup_db) / 20.0))[:, None]


def limiter(x, ceiling_db=-1.6, look=0.0025, rel=0.085):
    c = 10.0 ** (ceiling_db / 20.0)
    pk = np.max(np.abs(x), axis=1)
    g = np.minimum(1.0, c / (pk + 1e-12))
    L = max(1, int(look * SR))
    gmin = minimum_filter1d(g, size=2 * L + 1)
    gsm = uniform_filter1d(gmin, size=2 * L + 1)
    a = math.exp(-1.0 / (rel * SR))
    slow = signal.lfilter([1 - a], [1, -a], gsm, zi=[gsm[0] * a])[0]
    gf = np.minimum(gsm, slow)
    return np.clip(x * gf[:, None], -c, c)


def measure_lufs(x):
    p = os.path.join(SCRATCH, "_lufs_tmp.wav")
    v9.write_wav_stereo(p, x)
    r = subprocess.run(
        ["ffmpeg", "-nostats", "-i", p, "-af", "ebur128=peak=true:framelog=quiet", "-f", "null", "-"],
        capture_output=True, text=True,
    )
    m = re.findall(r"I:\s+(-?[\d.]+)\s+LUFS", r.stderr)
    lra = re.findall(r"LRA:\s+(-?[\d.]+)\s+LU", r.stderr)
    tp = re.findall(r"Peak:\s+(-?[\d.]+)\s+dBFS", r.stderr)
    return float(m[-1]), (float(lra[-1]) if lra else 0.0), (float(tp[-1]) if tp else 0.0)


def macro_dynamics_curve():
    """Smooth macro-dynamic contour (dB) so Verse 1 breathes, Breakdowns dip, and Drop 2 lifts!"""
    db = np.zeros(TOTAL)
    def set_sec(b0, b1, val):
        db[S(b0 * 4):min(TOTAL, S(b1 * 4))] = val
    set_sec(0, 8, -4.2)
    set_sec(8, 16, -2.4)
    set_sec(16, 32, -2.4)     # Verse 1 controlled so Drop 1 slams!
    set_sec(32, 38, -3.8)     # Breakdown 1 intimate
    set_sec(38, 40, -1.0)     # Build 1
    set_sec(40, 64, +0.4)     # Drop 1 + Wave
    set_sec(64, 80, -1.6)     # Verse 2 rival duel
    set_sec(80, 92, -4.4)     # Wayfarer Meadow Memory intimate
    set_sec(92, 100, -0.8)    # Build 2
    set_sec(100, 124, +1.5)   # Drop 2 +2st Climax (BIGGEST!)
    set_sec(124, 132, -0.5)   # Turnaround
    set_sec(132, 136, -2.6)   # Turnaround pivot
    set_sec(136, 144, -1.6)   # Wrap back into Verse 1 seamlessly!
    win = int(0.35 * SR)
    db = uniform_filter1d(db, size=win)
    return (10.0 ** (db / 20.0))[:, None]


def mix(P, target_lufs=-13.1):
    import gc
    D = P["D"]
    o = P["orch"]
    d1_a, d1_b = S(DROP1[0] * 4), S(DROP1[1] * 4)
    v1_a, v1_b = S(VERSE1[0] * 4), S(VERSE1[1] * 4)
    br_a, br_b = S(BRIDGE[0] * 4), S(BRIDGE[1] * 4)
    end_s = S(LOOP_END_BAR * 4)
    stem_report = {}

    def audit(nm, buf):
        d1_rms = rms_db(buf, d1_a, d1_b)
        act = buf[np.max(np.abs(buf), axis=1) > 1e-4]
        act_rms = 20.0 * math.log10(float(np.sqrt(np.mean(act ** 2))) + 1e-12) if len(act) > 10 else -99.0
        full_rms = rms_db(buf, 0, end_s)
        stem_report[nm] = {"full_rms_db": round(full_rms, 1), "active_rms_db": round(act_rms, 1), "drop1_rms_db": round(d1_rms, 1)}
        print(f"    {nm:10s}: full={full_rms:6.1f} dB | active={act_rms:6.1f} dB | drop1={d1_rms:6.1f} dB", flush=True)

    print("\n  [PER-STEM MIX AUDIT (Drop 1 / Active RMS dBFS)]", flush=True)

    # 1. DRUMS — Punchy & cohesive, strictly normalized to -15.4 dB in Drop 1
    kick_ac = filt(D.bus.pop("kick").astype(np.float64), sos_hp(34))
    kick_ac = v9.eq_peak(kick_ac, 300, 1.2, -3.0)
    kick_syn = synth_kick(TOTAL, D.kicks, 1.0)
    drums = norm_to(kick_ac, -22.5, d1_a, d1_b) + norm_to(kick_syn, -19.5, d1_a, d1_b)
    del kick_ac, kick_syn

    sn_raw = D.bus.pop("snare").astype(np.float64)
    snare = sn_raw + norm_to(synth_snare(TOTAL, D.snares), rms_db(sn_raw, d1_a, d1_b) - 4.5, d1_a, d1_b)
    del sn_raw
    snare = filt(snare, sos_hp(125))
    snare = v9.eq_peak(snare, 195, 1.1, +2.0)
    snare = v9.eq_peak(snare, 1350, 1.0, -2.5)
    snare = norm_to(snare, -19.6, d1_a, d1_b)
    drums += snare

    drums += norm_to(v9.eq_peak(filt(D.bus.pop("toms").astype(np.float64), sos_hp(75)), 350, 1.0, -2.5), -24.5, v1_a, v1_b)
    drums += norm_to(filt(filt(D.bus.pop("cym").astype(np.float64), sos_hp(380)), sos_lp(14500)), -23.5, d1_a, d1_b)
    drums += norm_to(filt(filt(D.bus.pop("hats").astype(np.float64), sos_hp(650)), sos_lp(15500)), -26.0, d1_a, d1_b)
    drums += norm_to(filt(filt(D.bus.pop("ride").astype(np.float64), sos_hp(450)), sos_lp(14500)), -25.5, S(VERSE2[0] * 4), S((VERSE2[0] + 8) * 4))

    crush = compressor(drums, -28, 4.5, tau=0.012)
    drums = drums + 0.24 * norm_to(crush, rms_db(drums, d1_a, d1_b), d1_a, d1_b)
    del crush
    drums = v9.convolve_reverb(drums, v9.HALL_ROOM, wet=0.09) + 0.10 * (v9.convolve_reverb(snare, v9.HALL_BATTLE, wet=1.0) - snare)
    del snare
    drums = norm_to(drums, -15.4, d1_a, d1_b)
    audit("drums", drums)
    gc.collect()

    sc_sub = sidechain(D.kicks, 0.60, rel=0.11)
    sc_pad = sidechain(D.kicks, 0.40, rel=0.14)
    sc_mid = sidechain(D.kicks, 0.22, rel=0.13)
    sc_soft = sidechain(D.kicks, 0.10, rel=0.12)
    sc_lead = sidechain(D.kicks, 0.08, rel=0.12)

    music = np.zeros((TOTAL, 2), dtype=np.float64)
    send = np.zeros((TOTAL, 2), dtype=np.float64)

    # 2. BASS (Mono Sub + Warm Reese)
    sub = filt(filt(P.pop("sub").astype(np.float64), sos_lp(105, 4)), sos_hp(30, 2))
    sub = norm_to(sub, -16.2, d1_a, d1_b) * sc_sub
    audit("sub", sub)
    music += sub
    del sub, sc_sub

    reese = filt(np.tanh(P.pop("reese").astype(np.float64) * 1.45), sos_lp(680, 4))
    reese = v9.eq_peak(filt(reese, sos_hp(85, 2)), 380, 1.0, -2.2)
    reese = norm_to(reese, -19.0, d1_a, d1_b) * sc_mid
    audit("reese", reese)
    music += reese
    del reese

    # 3. RHYTHM GUITARS
    gtr = v9.tube_guitar_amp(P.pop("gtrL").astype(np.float64), drive=8.5, pan=-0.90) + \
          v9.tube_guitar_amp(P.pop("gtrR").astype(np.float64), drive=8.5, pan=+0.90)
    gtr = filt(filt(gtr, sos_hp(140)), sos_lp(5600))
    gtr = v9.eq_peak(v9.eq_peak(gtr, 1600, 0.9, -3.5), 380, 1.0, -2.0)
    gtr = norm_to(gtr, -19.8, d1_a, d1_b) * sc_soft
    audit("gtr", gtr)
    music += gtr
    del gtr
    gc.collect()

    # 4. SYNTH LEADS
    lead = filt(filt(P.pop("lead").astype(np.float64), sos_hp(220)), sos_lp(7600))
    lead = v9.eq_peak(v9.eq_peak(lead, 2900, 1.1, -2.0), 1200, 1.0, -1.2)
    lead = norm_to(compressor(lead, -22, 2.6, tau=0.025), -19.0, d1_a, d1_b)
    lead = v9.stereo_pingpong_delay(lead, 0.75 * BEAT, feedback=0.26, wet=0.16, lpf_hz=4200) * sc_lead
    audit("lead", lead)
    music += lead
    send += 0.65 * lead
    del lead, sc_lead

    vlead = filt(filt(P.pop("vlead").astype(np.float64), sos_hp(180)), sos_lp(5200))
    vlead = v9.eq_peak(vlead, 1800, 1.0, -1.8)
    vlead = norm_to(compressor(vlead, -24, 2.4, tau=0.03), -20.8, v1_a, v1_b)
    vlead = v9.stereo_pingpong_delay(vlead, 0.75 * BEAT, feedback=0.22, wet=0.14, lpf_hz=3600)
    audit("vlead", vlead)
    music += vlead
    send += 0.80 * vlead
    del vlead
    gc.collect()

    # 5. PADS & ARP
    pads = v9.widen_stereo(v9.eq_peak(filt(filt(P.pop("pads").astype(np.float64), sos_hp(160)), sos_lp(4500)), 1400, 0.9, -2.5), 1.55)
    pads = norm_to(pads, -20.2, d1_a, d1_b) * sc_pad
    del sc_pad
    brk_curve = np.full(TOTAL + 1, 5200.0)
    a0, b0 = S(0), S(16 * 4)
    brk_curve[a0:b0] = 650 * (4800 / 650) ** (np.linspace(0, 1, b0 - a0) ** 1.3)
    a1, b1 = S(BRK1[0] * 4), S(BRK1[1] * 4)
    brk_curve[a1:b1] = 550 * (6200 / 550) ** (np.linspace(0, 1, b1 - a1) ** 1.4)
    a2, b2 = S(BRIDGE[0] * 4), S(BUILD2[1] * 4)
    brk_curve[a2:b2] = 600 * (6800 / 600) ** (np.linspace(0, 1, b2 - a2) ** 1.5)
    pads_brk = sweep_lp(filt(P.pop("pads_brk").astype(np.float64), sos_hp(130)), brk_curve)
    del brk_curve
    pads_brk = v9.widen_stereo(norm_to(v9.eq_peak(pads_brk, 1500, 0.9, -2.0), -19.2, S(BRK1[0] * 4), S(BRK1[1] * 4)), 1.65)
    all_pads = pads + pads_brk
    audit("pads", all_pads)
    music += all_pads
    send += 0.90 * pads + pads_brk
    del pads, pads_brk, all_pads

    arp = v9.eq_peak(filt(filt(P.pop("arp").astype(np.float64), sos_hp(450)), sos_lp(11000)), 2400, 1.0, -1.8)
    arp = norm_to(arp, -22.5, d1_a, d1_b) * sc_mid
    arp = v9.stereo_pingpong_delay(arp, 0.75 * BEAT, feedback=0.30, wet=0.28, lpf_hz=5200)
    audit("arp", arp)
    music += arp
    send += 0.45 * arp
    del arp, sc_mid
    gc.collect()

    # 6. ORCHESTRA (streamed one-by-one!)
    strings = v9.widen_stereo(v9.eq_peak(filt(filt(o.pop("strings").astype(np.float64), sos_hp(130)), sos_lp(7200)), 2000, 0.9, -2.2), 1.45)
    strings = norm_to(strings, -21.8, d1_a, d1_b) * sc_soft
    stacc = norm_to(filt(filt(o.pop("stacc").astype(np.float64), sos_hp(160)), sos_lp(6800)), -22.8, S(TURN[0] * 4), S(TURN[1] * 4))
    strings += stacc
    del stacc
    audit("strings", strings)
    music += strings
    send += strings
    del strings

    violin = norm_to(v9.eq_peak(filt(filt(o.pop("violin").astype(np.float64), sos_hp(220)), sos_lp(7600)), 2800, 1.1, -2.2), -19.5, br_a, br_b)
    audit("violin", violin)
    music += violin
    send += violin
    del violin

    brass = norm_to(v9.eq_peak(filt(filt(o.pop("brass").astype(np.float64), sos_hp(100)), sos_lp(4800)), 1400, 1.0, -2.8), -22.2, d1_a, d1_b)
    audit("brass", brass)
    music += brass
    send += 0.75 * brass
    del brass

    choir = v9.widen_stereo(filt(filt(o.pop("choir").astype(np.float64), sos_hp(220)), sos_lp(5200)), 1.55)
    choir = norm_to(choir, -21.6, d1_a, d1_b) * sc_soft
    audit("choir", choir)
    music += choir
    send += choir
    del choir, sc_soft

    timp = norm_to(filt(o.pop("timp").astype(np.float64), sos_hp(45)), -23.0, S(38 * 4), S(40 * 4))
    audit("timp", timp)
    music += timp
    del timp

    piano = norm_to(v9.eq_peak(filt(filt(o.pop("piano").astype(np.float64), sos_hp(75)), sos_lp(7800)), 1500, 1.0, -1.2), -18.5, br_a, br_b)
    audit("piano", piano)
    music += piano
    send += piano
    del piano
    gc.collect()

    # Shared studio hall glue send
    music += 0.22 * (v9.convolve_reverb(send, v9.HALL_BATTLE, wet=1.0) - send)
    del send

    # 7. FX & NON-VOCAL GAME SOUNDBYTES BUS
    fx = norm_to(P.pop("fx").astype(np.float64), -19.5, S(38 * 4), S(41 * 4))
    audit("fx", fx)
    sfx = v9.eq_peak(filt(filt(P.pop("sfx").astype(np.float64), sos_hp(180)), sos_lp(10500)), 2800, 1.0, -1.5)
    active_sfx = sfx[np.max(np.abs(sfx), axis=1) > 1e-3]
    if len(active_sfx) > 100:
        cur_sfx_db = 20.0 * math.log10(float(np.sqrt(np.mean(active_sfx ** 2))) + 1e-12)
        sfx = sfx * (10.0 ** ((-19.2 - cur_sfx_db) / 20.0))
    sfx = sfx + 0.20 * (v9.convolve_reverb(sfx, v9.HALL_BATTLE, wet=1.0) - sfx)
    audit("sfx_game", sfx)

    # Apply razor silence chasms & macro-dynamics (leaving FX + SFX exposed inside chasms!)
    mask = gap_mask()
    mixd = ((drums + music) * mask + fx) * macro_dynamics_curve() + sfx
    del drums, music, fx, sfx, mask
    gc.collect()

    # ---- MASTER BUS (GlitchxCity Warm/Punchy Spectral Curve + Wide Stereo + Glue) ----
    mixd = filt(mixd, sos_hp(28, 2))
    # Precision mastering EQ calibrated to GlitchxCity Top-3 Gold (Silver/Corbeau/Rogue Mega):
    mixd = v9.eq_shelf(mixd, 85, +1.5, kind="low")      # deep solid sub (-3.8 dB target)
    mixd = v9.eq_peak(mixd, 160, 0.85, +0.8)            # warm punchy bass (-6.3 dB target)
    mixd = v9.eq_peak(mixd, 490, 0.75, -2.3)            # clean low-mids (-7.6 dB target)
    mixd = v9.eq_peak(mixd, 1480, 0.72, -4.2)           # silky open mids (-11.0 dB target!)
    mixd = v9.eq_peak(mixd, 3600, 0.85, -2.4)           # zero-fatigue presence (-14.2 dB target!)
    mixd = v9.eq_shelf(mixd, 8500, +3.4, kind="high")   # crisp airy shimmer (-14.3 dB target!)

    # Mono-ise lows below 130 Hz + lush wide stereo highs (targets Width ~0.62-0.68!)
    lo = filt(mixd, sos_lp(130, 4))
    lo_m = lo.mean(axis=1, keepdims=True)
    hi = mixd - lo
    hi_mid = hi.mean(axis=1, keepdims=True)
    hi_side = (hi[:, 0:1] - hi[:, 1:2]) * 0.5 * 1.44
    mixd = np.repeat(lo_m, 2, axis=1) + np.concatenate([hi_mid + hi_side, hi_mid - hi_side], axis=1)

    # Glue bus compression + true-peak-aware limiting (targets -13.1 LUFS, Crest ~10.5-11.5 dB, Peak <= -1.6 dBFS)
    mixd = compressor(mixd, -19.0, 3.2, tau=0.025)
    pk0 = float(np.max(np.abs(mixd))) + 1e-9
    pre = mixd / pk0 * 0.72

    gain_db = 4.5
    L, LRA, TP = -14.0, 0.0, -2.0
    for _ in range(5):
        driven = pre * (10.0 ** (gain_db / 20.0))
        out = limiter(driven, ceiling_db=-2.05, look=0.003, rel=0.055)
        out, _ = v9.true_peak_guard(out, ceiling_dbtp=-1.90)
        L, LRA, TP = measure_lufs(out[:S(LOOP_END_BAR * 4)])
        print(f"  [MASTER] gain {gain_db:+.2f} dB -> {L:.2f} LUFS | LRA {LRA:.1f} LU | TP {TP:.2f} dBTP", flush=True)
        if abs(L - target_lufs) < 0.20:
            break
        gain_db += (target_lufs - L) * 1.25

    return out, stem_report, (L, LRA, TP)


# ---- SPECTROGRAM & 6-BAND BENCHMARK COMPARISON PNG ---------------------------------------------
BANDS = [
    ("sub", 20, 90), ("bass", 90, 250), ("low_mid", 250, 800),
    ("mid", 800, 2500), ("pres", 2500, 6000), ("air", 6000, 20000),
]


def compute_6band(mono):
    freqs, psd = signal.welch(mono, SR, nperseg=8192, noverlap=4096)
    valid = (freqs >= 20) & (freqs <= 20000)
    tot = float(np.sum(psd[valid])) + 1e-18
    pct, rel_db = {}, {}
    for nm, lo, hi in BANDS:
        e = float(np.sum(psd[(freqs >= lo) & (freqs < hi)]))
        pct[nm] = round(100.0 * e / tot, 2)
        rel_db[nm] = round(10.0 * math.log10(e / tot + 1e-18), 2)
    return pct, rel_db


def render_v11_spectrogram(dec, sfx_log, out_path, metrics_json="/tmp/glitch_study/metrics.json"):
    W = 1340
    spec_h = 300
    rms_h = 135
    chart_h = 230
    H = 34 + spec_h + 12 + rms_h + 36 + chart_h + 44
    im = Image.new("RGB", (W, H), (14, 16, 22))
    dr = ImageDraw.Draw(im)

    mono = 0.5 * (dec[:, 0] + dec[:, 1])
    dur = len(dec) / SR
    f, t, Z = signal.spectrogram(mono, SR, nperseg=2048, noverlap=1024)
    Z = 10.0 * np.log10(Z + 1e-14)
    fl = np.geomspace(28, 16000, spec_h)
    idx = np.clip(np.searchsorted(f, fl), 0, len(f) - 1)
    img = Z[idx][::-1]
    mx = np.percentile(img, 99.7)
    img = np.clip((img - (mx - 82.0)) / 82.0, 0.0, 1.0)
    pad_x = 64
    sw = W - pad_x - 20
    ci = np.linspace(0, img.shape[1] - 1, sw).astype(int)
    img = img[:, ci]
    rgb = np.stack([
        np.clip((img ** 0.65) * 255, 0, 255),
        np.clip((img ** 1.65) * 215, 0, 255),
        np.clip(np.sin(img * math.pi) * 165 + (img ** 3) * 90, 0, 255),
    ], axis=2).astype(np.uint8)
    im.paste(Image.fromarray(rgb), (pad_x, 34))
    dr.rectangle([pad_x, 34, pad_x + sw, 34 + spec_h], outline=(75, 84, 102))

    # Y-axis labels
    dr.text((10, 38), "16 kHz", fill=(165, 175, 195))
    dr.text((10, 34 + spec_h // 2 - 6), "700 Hz", fill=(165, 175, 195))
    dr.text((10, 34 + spec_h - 16), "28 Hz", fill=(165, 175, 195))

    # RMS + Sub lane
    ry0 = 34 + spec_h + 12
    dr.rectangle([pad_x, ry0, pad_x + sw, ry0 + rms_h], fill=(18, 21, 28), outline=(75, 84, 102))
    w = int(0.5 * SR)
    sos_sub = signal.butter(4, [20 / (SR / 2), 90 / (SR / 2)], btype="band", output="sos")
    sub_m = signal.sosfilt(sos_sub, mono)
    pts_r, pts_s = [], []
    for i in range(0, len(dec) - w, w):
        xx = pad_x + int((i + w / 2) / len(dec) * sw)
        rr = rms_db(dec, i, i + w)
        ss = 20.0 * math.log10(float(np.sqrt(np.mean(sub_m[i:i + w] ** 2))) + 1e-12)
        yr = ry0 + rms_h - int(np.clip((rr + 44) / 44, 0, 1) * (rms_h - 8)) - 4
        ys = ry0 + rms_h - int(np.clip((ss + 50) / 50, 0, 1) * (rms_h - 8)) - 4
        pts_r.append((xx, yr))
        pts_s.append((xx, ys))
    for db in (-10, -20, -30):
        yy = ry0 + rms_h - int((db + 44) / 44 * (rms_h - 8)) - 4
        dr.line([(pad_x, yy), (pad_x + sw, yy)], fill=(46, 52, 66))
        dr.text((10, yy - 6), f"{db} dB", fill=(155, 165, 180))
    if len(pts_r) > 1:
        dr.line(pts_r, fill=(100, 240, 255), width=2)
        dr.line(pts_s, fill=(255, 210, 75), width=2)

    # Section markers + SFX ticks
    sections = [
        (0, "INTRO"), (16, "LOOP/V1"), (32, "BRK1"), (40, "DROP1"),
        (56, "WAVE"), (64, "V2/DUEL"), (80, "WAYFARER"), (92, "BUILD2"),
        (100, "DROP2 +2st"), (116, "FINALE"), (124, "TURN"), (140, "END"),
    ]
    for bar, lab in sections:
        xx = pad_x + int(min(1.0, (bar * BAR) / dur) * sw)
        dr.line([(xx, 34), (xx, ry0 + rms_h)], fill=(255, 90, 90), width=1)
        dr.text((xx + 3, 37), lab, fill=(255, 150, 150))
    for sec in range(0, int(dur) + 1, 20):
        xx = pad_x + int(sec / dur * sw)
        dr.text((xx + 2, 18), f"{sec}s", fill=(185, 195, 210))
    for ev in sfx_log:
        xx = pad_x + int(ev["time_s"] / dur * sw)
        dr.line([(xx, 34 + spec_h - 18), (xx, 34 + spec_h)], fill=(90, 255, 145), width=2)

    # Header
    pct, rel_db = compute_6band(mono)
    dr.text(
        (pad_x, 4),
        f"KESTREL THEME v11  |  {dur:.1f}s ({BPM:.0f} BPM, Loop Bars 16-140 = 169.1s)  |  "
        f"Cyan=RMS  Gold=Sub  Green=Non-Vocal Game Soundbytes ({len(sfx_log)})",
        fill=(240, 245, 255),
    )

    # Bottom: 6-band spectral comparison vs GlitchxCity Gold Top-3 & Mean & v10!
    cy0 = ry0 + rms_h + 36
    dr.text(
        (pad_x, cy0 - 18),
        "6-BAND SPECTRAL CALIBRATION (dB rel. Total Power):  Kestrel v11 vs. GlitchxCity Top-3 Gold (Silver/Corbeau/Rogue Mega) vs. v10",
        fill=(240, 245, 255),
    )
    g_top3 = {"sub": -3.9, "bass": -6.4, "low_mid": -7.3, "mid": -11.1, "pres": -14.2, "air": -14.5}
    v10_ref = {"sub": -4.4, "bass": -7.1, "low_mid": -6.7, "mid": -8.6, "pres": -12.4, "air": -14.3}
    g_mean = {"sub": -3.6, "bass": -6.9, "low_mid": -8.9, "mid": -11.2, "pres": -14.6, "air": -14.9}
    if os.path.exists(metrics_json):
        mdata = json.load(open(metrics_json))
        top3 = mdata[:3]
        gl = [r for r in mdata if r["is_glitch"]]
        g_top3 = {b[0]: float(np.mean([r["bands_rel_db"][b[0]] for r in top3])) for b in BANDS}
        g_mean = {b[0]: float(np.mean([r["bands_rel_db"][b[0]] for r in gl])) for b in BANDS}
        v10_ref = mdata[-1]["bands_rel_db"]

    series = [
        ("Glitch Top-3 Gold", g_top3, (95, 215, 255)),
        ("Glitch 6-Mean", g_mean, (140, 175, 255)),
        ("Kestrel v10 (Old)", v10_ref, (255, 110, 110)),
        ("Kestrel v11 (NEW)", rel_db, (95, 250, 155)),
    ]
    bx0, by0, bx1, by1 = pad_x, cy0 + 4, pad_x + 840, cy0 + chart_h
    dr.rectangle([bx0, by0, bx1, by1], fill=(20, 23, 31), outline=(75, 84, 102))
    db_min, db_max = -24.0, 0.0
    for db in (0, -4, -8, -12, -16, -20, -24):
        yy = by1 - int((db - db_min) / (db_max - db_min) * (by1 - by0))
        dr.line([(bx0, yy), (bx1, yy)], fill=(45, 50, 64))
        dr.text((bx0 - 44, yy - 6), f"{db:3d} dB", fill=(160, 168, 185))
    gw = (bx1 - bx0) / len(BANDS)
    bw = int((gw - 24) / len(series))
    blabs = ["Sub 20-90", "Bass 90-250", "LowMid 250-800", "Mid 800-2.5k", "Pres 2.5k-6k", "Air 6k-20k"]
    for bi, (bn, _, _) in enumerate(BANDS):
        gx = bx0 + int(bi * gw) + 12
        for si, (sn, sd, sc) in enumerate(series):
            val = float(np.clip(sd[bn], db_min, db_max))
            bh = int((val - db_min) / (db_max - db_min) * (by1 - by0))
            x0, x1 = gx + si * bw, gx + (si + 1) * bw - 3
            yt = by1 - bh
            dr.rectangle([x0, yt, x1, by1], fill=sc)
            if si in (0, 3):
                dr.text((x0, max(by0 + 2, yt - 12)), f"{val:.1f}", fill=sc)
        dr.text((gx + 4, by1 + 6), blabs[bi], fill=(215, 222, 235))

    lx, ly = bx1 + 22, by0 + 6
    dr.text((lx, ly), "LEGEND", fill=(235, 240, 250))
    ly += 18
    for sn, _, sc in series:
        dr.rectangle([lx, ly + 2, lx + 14, ly + 12], fill=sc)
        dr.text((lx + 22, ly), sn, fill=(220, 226, 238))
        ly += 18
    ly += 10
    dr.text((lx, ly), "v11 vs GLITCH TOP-3 GOLD (DELTA)", fill=(130, 245, 175))
    ly += 18
    for bn, _, _ in BANDS:
        dv = rel_db[bn] - g_top3[bn]
        col = (120, 245, 155) if abs(dv) <= 1.8 else (255, 195, 105)
        dr.text((lx, ly), f"{bn:7s}: {dv:+5.1f} dB  (v11={rel_db[bn]:+.1f})", fill=col)
        ly += 16

    im.save(out_path)
    return pct, rel_db


def export_all(folded, ls, ll, sfx_log, stem_report, lufs_info):
    master_wav = os.path.join(SCRATCH, f"{BASE}_v11_master.wav")
    repo_ogg = os.path.join(REPO_BGM, f"{BASE}.ogg")
    game_ogg = os.path.join(GAME_BGM, f"{BASE}.ogg")

    exact = v9.pad_or_trim(folded, ls + ll)
    exact = v9.smooth_loop_seam(exact, ls, ll, n=512)
    # Guard at -1.80 dBTP pre-Vorbis so decoded Ogg sample peak stays strictly <= -1.55 dBFS!
    exact, tp_pre = v9.true_peak_guard(exact, ceiling_dbtp=-1.80)
    v9.write_wav_stereo(master_wav, exact)
    print(f"  [EXPORT] Pre-Vorbis TP {tp_pre:.2f} -> guarded -1.80 dBTP | frames={len(exact)} ({len(exact)/SR:.2f}s)", flush=True)

    os.makedirs(os.path.dirname(repo_ogg), exist_ok=True)
    os.makedirs(os.path.dirname(game_ogg), exist_ok=True)
    subprocess.run([
        "ffmpeg", "-y", "-i", master_wav,
        "-c:a", "libvorbis", "-q:a", "6", "-ar", str(SR), "-ac", "2",
        "-metadata", f"TITLE={TITLE}",
        "-metadata", "ARTIST=Pokemon Prismfall Original OST",
        "-metadata", f"LOOPSTART={ls}",
        "-metadata", f"LOOPLENGTH={ll}",
        repo_ogg,
    ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    shutil.copy2(repo_ogg, game_ogg)

    # Decode Ogg back for true post-Vorbis QA, previews & spectrogram!
    raw = subprocess.run(
        ["ffmpeg", "-v", "error", "-i", repo_ogg, "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"],
        capture_output=True, check=True,
    ).stdout
    dec = np.frombuffer(raw, dtype=np.float32).reshape(-1, 2).astype(np.float64)

    # Measure final decoded Ogg metrics
    r = subprocess.run(
        ["ffmpeg", "-nostats", "-i", repo_ogg, "-af", "ebur128=peak=true:framelog=quiet", "-f", "null", "-"],
        capture_output=True, text=True,
    )
    lufs_final = float(re.findall(r"I:\s+(-?[\d.]+)\s+LUFS", r.stderr)[-1])
    lra_final = float(re.findall(r"LRA:\s+(-?[\d.]+)\s+LU", r.stderr)[-1])
    tp_final = float(re.findall(r"Peak:\s+(-?[\d.]+)\s+dBFS", r.stderr)[-1])

    mono = 0.5 * (dec[:, 0] + dec[:, 1])
    side = 0.5 * (dec[:, 0] - dec[:, 1])
    rms_all = 20.0 * math.log10(float(np.sqrt(np.mean(dec ** 2))) + 1e-12)
    peak_all = 20.0 * math.log10(float(np.max(np.abs(dec))) + 1e-12)
    crest_all = peak_all - rms_all
    width_all = float(np.sqrt(np.mean(side ** 2)) / (np.sqrt(np.mean(mono ** 2)) + 1e-12))

    # Render requested 192k MP3 previews into M/previews/
    def write_mp3_slice(name, seg):
        out_p = os.path.join(PREV_DIR, name)
        subprocess.run([
            "ffmpeg", "-y", "-v", "quiet", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-",
            "-c:a", "libmp3lame", "-b:a", "192k", out_p,
        ], input=seg.astype(np.float32).tobytes(), check=True)
        return out_p

    p_full = os.path.join(PREV_DIR, "Battle_Kestrel_Unbound.mp3")
    subprocess.run([
        "ffmpeg", "-y", "-v", "quiet", "-i", repo_ogg, "-c:a", "libmp3lame", "-b:a", "192k", p_full,
    ], check=True)
    # Drop 1 + soundbyte chasm preview (Bars 34..48 = ~0:46.4 - 1:05.5)
    p_drop1 = write_mp3_slice("Battle_Kestrel_Unbound_drop_preview.mp3", dec[S(34 * 4):S(48 * 4)])
    # Bridge Wayfarer soundbytes -> Build 2 -> Key-Up Drop 2 preview (Bars 88..110 = ~2:00.0 - 2:30.0)
    p_drop2 = write_mp3_slice("Battle_Kestrel_Unbound_bridge_drop2.mp3", dec[S(88 * 4):S(110 * 4)])
    # 18s raw post-Vorbis wrap proof (9s before LOOPEND -> 9s from LOOPSTART)
    win = int(9.0 * SR)
    le = min(len(dec), ls + ll)
    wrap_seg = np.concatenate([dec[max(0, le - win):le], dec[ls:min(len(dec), ls + win)]], axis=0)
    p_wrap = write_mp3_slice("Battle_Kestrel_Unbound_wrap18s.mp3", wrap_seg)

    spec_path = os.path.join(SCRATCH, "v11_spectrogram.png")
    pct, rel_db = render_v11_spectrogram(dec, sfx_log, spec_path)

    # Save full QA report JSON
    summary = {
        "title": TITLE,
        "duration_s": round(len(dec) / SR, 2),
        "bpm": BPM,
        "loop_start_bar": LOOP_START_BAR,
        "loop_end_bar": LOOP_END_BAR,
        "LOOPSTART": ls,
        "LOOPLENGTH": ll,
        "loop_body_s": round(ll / SR, 2),
        "lufs": round(lufs_final, 2),
        "lra_lu": round(lra_final, 2),
        "true_peak_dbtp": round(tp_final, 2),
        "sample_peak_dbfs": round(peak_all, 2),
        "crest_db": round(crest_all, 2),
        "stereo_width": round(width_all, 3),
        "bands_pct": pct,
        "bands_rel_db": rel_db,
        "stems": stem_report,
        "sfx_count": len(sfx_log),
        "sfx_events": sfx_log,
        "outputs": {
            "repo_ogg": repo_ogg,
            "game_ogg": game_ogg,
            "preview_full": p_full,
            "preview_drop1": p_drop1,
            "preview_bridge_drop2": p_drop2,
            "preview_wrap18s": p_wrap,
            "spectrogram_png": spec_path,
        },
    }
    with open(os.path.join(SCRATCH, "v11_metrics.json"), "w") as f:
        json.dump(summary, f, indent=2)

    print("\n=== KESTREL v11 FINAL DECODED QA ===", flush=True)
    print(json.dumps({k: v for k, v in summary.items() if k not in ("sfx_events", "stems")}, indent=2), flush=True)
    return summary


def remaster_from_wav(target_lufs=-13.1):
    """Fast 20-second mastering calibration on the uncompressed v11 master WAV."""
    raw_wav = os.path.join(SCRATCH, f"{BASE}_v11_premaster.wav")
    src_wav = os.path.join(SCRATCH, f"{BASE}_v11_master.wav")
    if not os.path.exists(raw_wav):
        shutil.copy2(src_wav, raw_wav)
    x = v9.read_wav_stereo(raw_wav)
    meta = json.load(open(os.path.join(SCRATCH, "v11_metrics.json")))
    ls, ll = S(LOOP_START_BAR * 4), S(LOOP_END_BAR * 4) - S(LOOP_START_BAR * 4)

    # Surgical mastering EQ delta to nail GlitchxCity Top-3 Gold across ALL 6 bands!
    x = v9.eq_shelf(x, 85, +1.0, kind="low")       # Sub: -4.6 -> -3.8 dB
    x = v9.eq_peak(x, 160, 0.85, +0.3)             # Bass: -6.7 -> -6.4 dB
    x = v9.eq_peak(x, 490, 0.75, -1.2)             # Low-Mid: -6.3 -> -7.5 dB
    x = v9.eq_peak(x, 1480, 0.72, -2.5)            # Mid: -8.9 -> -11.1 dB
    x = v9.eq_peak(x, 3600, 0.85, -1.0)            # Pres: -13.3 -> -14.2 dB
    x = v9.eq_shelf(x, 8500, +1.4, kind="high")    # Air: -15.6 -> -14.3 dB

    # Tighten stereo width gently from 0.761 -> ~0.64 while keeping <130 Hz mono
    lo = filt(x, sos_lp(130, 4))
    lo_m = lo.mean(axis=1, keepdims=True)
    hi = x - lo
    hi_mid = hi.mean(axis=1, keepdims=True)
    hi_side = (hi[:, 0:1] - hi[:, 1:2]) * 0.5 * 0.84
    x = np.repeat(lo_m, 2, axis=1) + np.concatenate([hi_mid + hi_side, hi_mid - hi_side], axis=1)

    # Glue compression + true-peak-aware limiting targeting -13.1 LUFS, Crest 10.0-11.5 dB, Peak <= -1.6 dBFS
    x = compressor(x, -17.5, 2.8, tau=0.024)
    gain_db = 2.6
    L, LRA, TP = -14.0, 0.0, -2.0
    for _ in range(6):
        driven = x * (10.0 ** (gain_db / 20.0))
        out = limiter(driven, ceiling_db=-2.05, look=0.003, rel=0.050)
        out, _ = v9.true_peak_guard(out, ceiling_dbtp=-1.90)
        L, LRA, TP = measure_lufs(out)
        print(f"  [REMASTER] gain {gain_db:+.2f} dB -> {L:.2f} LUFS | LRA {LRA:.1f} LU | TP {TP:.2f} dBTP", flush=True)
        if abs(L - target_lufs) < 0.18:
            break
        gain_db += (target_lufs - L) * 1.35

    export_all(out, ls, ll, meta["sfx_events"], meta["stems"], (L, LRA, TP))


def main():
    if "--remaster" in sys.argv:
        remaster_from_wav(target_lufs=-13.1)
        return
    P = compose()
    out, stem_report, lufs_info = mix(P, target_lufs=-13.1)
    ls = S(LOOP_START_BAR * 4)
    ll = S(LOOP_END_BAR * 4) - ls
    folded = v9.fold_loop_tail(out, ls, ll)
    folded = limiter(folded, ceiling_db=-2.05, look=0.003, rel=0.055)
    export_all(folded, ls, ll, P["sfx_log"], stem_report, lufs_info)


if __name__ == "__main__":
    main()
