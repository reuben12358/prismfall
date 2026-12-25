#!/usr/bin/env python3
"""
Pokémon Prismfall v15 — GLITCHXCITY-GRADE HEROIC ANTHEM REBUILD:
"Battle! Kestrel — Unbound Blade" (Battle - Kestrel Unbound.ogg)

Fixes BOTH root causes diagnosed from Reuben's ear feedback on v14:
1. COMPLETE MUSICAL REDO FROM BAR 36 (0:45.5) TO BAR 152 (3:12.0):
   - Preserves 0:00–0:45.5 (Intro Bars 0..15, Verse 1 Bars 16..27, Pre-Drop Bars 28..35)
     that Reuben liked, with warmer v15 mix balance for an effortless handoff at 0:45.5.
   - DROP 1A (Bars 36..51, 0:45.5–1:05.7): BRAND-NEW Heroic Deceptive Major-Lift Anthem!
     Harmony: Dbmaj7 -> Eb -> Fm9 -> Ab/Eb | Bbm7 -> C7/E -> Fm -> Eb/G |
              Dbmaj7 -> Eb6 -> Cm7 -> Fm7 | Bbm7 -> Eb7 -> Abmaj7 -> C7b9
     Melody: 100% fresh soaring syncopated hook (Ab5->C6->Eb6->Db6->C6->Bb5->G6->Ab6)
             with ZERO F5->C6->F6 climb repetition from Verse 1!
     Timbre: Custom Warm Stereo Detuned Saw+Square Pokémon Synth Lead + Bright Piano Octaves +
             Solo Violin over Wide Stereo Piano Power-Chord Stabs + Lush Sidechained Supersaw
             Chords + Warm Strings + tucked Clean/Overdrive Rhythm Guitar (NO screechy GM
             Distortion Guitar mud wall!).
   - DROP 1B (Bars 52..67, 1:05.7–1:25.9): DRAMATIC GROOVE & TEXTURE SHIFT!
     * Bars 52..55: HEAVY HALF-TIME STOMP BREAK (snare beat 2.0 only, huge wide Brass +
       Choir + Piano chord hits, soaring syncopated Violin + Warm Electric Guitar counter-melody
       on Bbm9 -> Ab/C -> Dbmaj7 -> C7b9!).
     * Bars 56..67: EXPLODES BACK TO FULL-TIME DRIVING CALL-AND-RESPONSE between Piano+Brass
       Fanfare and Synth Lead+Violin!
   - VERSE 2 (Bars 68..87, 1:25.9–1:51.2): STRIPPED-DOWN FUNK/RIVAL POCKET!
     Supersaw, brass, choir & rhythm guitars DROP OUT completely; groovy Slap Bass + staccato
     Piano comping + tight kick/snare/hi-hat + crisp Violin/Synth dialogue!
   - EMOTIONAL BRIDGE (Bars 88..99, 1:51.2–2:06.3): HEARTFELT KESTREL MEMORY!
     Zero drums/sub; tender Piano 3+3+2 hemiola + weeping Solo Violin + lush velvet Strings!
   - BUILD 2 (Bars 100..107, 2:06.3–2:16.4) -> DROP 2 CLIMAX IN G MINOR +2st (Bars 108..139,
     2:16.4–2:56.8) -> TURNAROUND (Bars 140..151, 2:56.8–3:12.0):
     Modulates cleanly up +2 semitones via Dsus4->D7b9 into G minor, reprises the brand-new
     Drop 1A anthem with full Choir + Brass + Synth Lead + Violin + Piano, explodes into a
     G-minor half-time stomp + finale, and wraps seamlessly back to Bar 16 LOOPSTART!
2. GLITCHXCITY SPECTRAL & STEREO BALANCE (MATCHING 01_silver.wav):
   - Controlled Sub+Bass (<= 68%, fixing v14's 80% flood)
   - Rich Low-Mid 250-800 Hz Body (>= 15%, targeting 18-23%, fixing v14's 5% hollow scoop!)
   - Silky Presence 2500-6000 Hz (<= 4.5%, fixing v14's 6.1% harsh buzz!)
   - Tonal Spectral Flatness 200-6000 Hz (<= 0.30, fixing v14's 0.41 static wall!)
   - Wide Stereo Field (rms(L-R)/rms(mono) >= 0.78, fixing v14's 0.51 mono collapse!)
   - Integrated -13.2 to -13.8 LUFS, True Peak <= -2.0 dBTP post-Vorbis, LRA >= 6.5 LU,
     seam_diff == 0.00000!
"""
import concurrent.futures
import hashlib
import json
import math
import os
import re
import shutil
import struct
import subprocess
import wave

import numpy as np
from PIL import Image, ImageDraw
from scipy import signal
from scipy.ndimage import uniform_filter1d

SR = 44100
BPM = 190.0
BEAT = 60.0 / BPM
BAR = 4.0 * BEAT  # 1.26315789s per bar

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
M_DIR = os.environ.get("PRISMFALL_AUDIO_SCRATCH", os.path.join(REPO_ROOT, "tmp_audio_scratch"))
SCRATCH = os.path.join(M_DIR, "scratch", "v15_anthem")
PREV_DIR = os.path.join(M_DIR, "previews")
REPO_BGM = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "audio", "gemini_cc0", "BGM")
GAME_BGM = os.environ.get("PRISMFALL_GAME_BGM", "")
GAME_SE = os.environ.get("PRISMFALL_GAME_SE", "")
SILVER_REF = "/tmp/glitch_study/01_silver.wav"
V14_REF = os.path.join(M_DIR, "scratch", "v14_anthem", "Battle - Kestrel Unbound.ogg")
QA_PNG = "/tmp/kestrel_v15_spectral_qa.png"

os.makedirs(SCRATCH, exist_ok=True)
os.makedirs(PREV_DIR, exist_ok=True)

SF3_MAIN = "/usr/share/sounds/sf3/MuseScore_General_Full.sf3"
SF2_DRUMS = SF3_MAIN

BASE = "Battle - Kestrel Unbound"
TITLE = "Battle! Kestrel - Unbound Blade (v15 Heroic Anthem)"

# ---- 152-BAR ARCHITECTURE (192.00s @ 190 BPM; Loop Bars 16..152 = 171.79s) ---------------------
LOOP_START_BAR = 16
LOOP_END_BAR = 152
TAIL_BARS = 4
TOTAL_BARS = LOOP_END_BAR + TAIL_BARS
TOTAL_BEATS = TOTAL_BARS * 4
TOTAL_SAMPLES = int(round(TOTAL_BEATS * BEAT * SR))

INTRO   = (0, 16)     # 0:00.0 - 0:20.2  (Preserved)
VERSE1  = (16, 28)    # 0:20.2 - 0:35.4  (Preserved, LOOPSTART)
PRE1    = (28, 36)    # 0:35.4 - 0:45.5  (Preserved, pullback + build -> razor breath)
DROP1A  = (36, 52)    # 0:45.5 - 1:05.7  (NEW! Heroic bVI-bVII-i-bIII anthem, Synth+Piano+Violin)
DROP1B  = (52, 68)    # 1:05.7 - 1:25.9  (NEW! 4-bar Half-Time Stomp -> 12-bar Call-and-Response!)
VERSE2  = (68, 88)    # 1:25.9 - 1:51.2  (NEW! Stripped-down Funk/Rival Slap-Bass & Piano pocket)
BRIDGE  = (88, 100)   # 1:51.2 - 2:06.3  (NEW! Heartfelt Kestrel Memory — Piano hemiola + Violin)
BUILD2  = (100, 108)  # 2:06.3 - 2:16.4  (NEW! Timpani/Snare/Choir build modulating to G minor!)
DROP2A  = (108, 124)  # 2:16.4 - 2:36.6  (NEW! Heroic Drop 1A anthem UP +2st in G minor + Choir!)
DROP2B  = (124, 140)  # 2:36.6 - 2:56.8  (NEW! G-minor Stomp Break + Triumphant Finale!)
TURN    = (140, 152)  # 2:56.8 - 3:12.0  (NEW! Crisp chromatic descent Gm -> Fm LOOPSTART!)

# Razor 1-beat breaths right before Drop 1 (bar 36) and Drop 2 (bar 108)
BREATHS = [(35 * 4 + 3.0, 36 * 4), (107 * 4 + 3.0, 108 * 4)]


def S(beat):
    return int(round(beat * BEAT * SR))


def in_range(bar, rng):
    return rng[0] <= bar < rng[1]


def in_breath(beat):
    for a, b in BREATHS:
        if a <= beat < b:
            return True
    return False


# ---- SINGLE-SOURCE KICK PATTERN (USED IDENTICALLY BY t_drums, edm_kick, AND sc_env!) -----------
def kick_pattern(bar):
    if bar >= LOOP_END_BAR:
        return []
    if in_range(bar, VERSE1):
        return [0.0, 1.0, 2.0, 3.0]
    if in_range(bar, DROP1A):
        # Punchy GlitchxCity 4-on-floor + syncopated lift (clean, bouncy, non-flooding!)
        return [0.0, 1.0, 2.0, 2.75, 3.5]
    if in_range(bar, DROP1B):
        if bar < 56:
            # HEAVY HALF-TIME STOMP BREAK (beats 0.0, 1.5, 3.25 — snare hits beat 2.0!)
            return [0.0, 1.5, 3.25]
        return [0.0, 0.75, 1.5, 2.0, 3.0, 3.5]
    if in_range(bar, VERSE2):
        if bar < 76:
            # Stripped-down half-time funk pocket!
            return [0.0, 1.5, 2.75]
        return [0.0, 1.0, 2.5, 3.0]
    if in_range(bar, DROP2A):
        return [0.0, 0.75, 1.5, 2.0, 2.75, 3.5]
    if in_range(bar, DROP2B):
        if bar < 128:
            # G-minor heavy half-time stomp break!
            return [0.0, 1.5, 3.25]
        return [0.0, 0.5, 1.5, 2.0, 2.5, 3.5]
    if in_range(bar, TURN):
        return [0.0, 1.0, 2.0, 3.0]
    return []


# ---- MIDI WRITER WITH EXPRESSION, PITCH BEND & AUDIT LOGGING -----------------------------------
NOTE_MAP = {
    "C": 0, "C#": 1, "Db": 1, "D": 2, "D#": 3, "Eb": 3, "E": 4, "F": 5,
    "F#": 6, "Gb": 6, "G": 7, "G#": 8, "Ab": 8, "A": 9, "A#": 10, "Bb": 10, "B": 11,
}


def N(name):
    if isinstance(name, (int, np.integer)):
        return int(name)
    i = 2 if len(name) > 2 and name[1] in "#b" else 1
    return NOTE_MAP[name[:i]] + 12 * (int(name[i:]) + 1)


def hz(m):
    return 440.0 * (2.0 ** ((m - 69.0) / 12.0))


def _vlq(n):
    out = [n & 0x7F]
    n >>= 7
    while n:
        out.append((n & 0x7F) | 0x80)
        n >>= 7
    return bytes(reversed(out))


class MidiTrackBuilder:
    def __init__(self, program=0, channel=0, tpq=480, bank_msb=0, pan=64, rev=28):
        self.tpq = tpq
        self.ch = channel & 0x0F
        self.events = []
        self.note_log = []
        if channel != 9:
            self.events.append((0, 0, bytes([0xB0 | self.ch, 0, bank_msb])))
            self.events.append((0, 1, bytes([0xC0 | self.ch, program & 0x7F])))
            self.events.append((0, 2, bytes([0xB0 | self.ch, 10, pan & 0x7F])))
            self.events.append((0, 3, bytes([0xB0 | self.ch, 91, rev & 0x7F])))
            self.events.append((0, 4, bytes([0xB0 | self.ch, 7, 118])))

    def cc(self, beat, num, val):
        tk = max(0, int(round(beat * self.tpq)))
        self.events.append((tk, 5, bytes([0xB0 | self.ch, num & 0x7F, max(0, min(127, int(val)))])))

    def bend(self, beat, semitones):
        tk = max(0, int(round(beat * self.tpq)))
        v = max(0, min(16383, int(round(8192 + (semitones / 2.0) * 8191))))
        self.events.append((tk, 6, bytes([0xE0 | self.ch, v & 0x7F, (v >> 7) & 0x7F])))

    def note(self, beat, dur_beats, pitch, vel=100, slide_from=0.0, vib=0.0, human_ms=0.0):
        if dur_beats <= 0.01 or vel <= 0:
            return
        jitter = 0.0
        if human_ms > 0.0:
            jitter = math.sin(beat * 17.31 + pitch * 3.17) * (human_ms / 1000.0) / BEAT
        b0 = max(0.0, beat + jitter)
        t0 = int(round(b0 * self.tpq))
        t1 = max(t0 + 12, int(round((b0 + dur_beats) * self.tpq)))
        p = max(12, min(115, int(pitch)))
        v = max(1, min(127, int(vel)))
        self.note_log.append((round(beat, 4), round(dur_beats, 4), p, v))
        if abs(slide_from) > 0.01:
            self.bend(b0, slide_from)
            self.bend(b0 + min(0.14, dur_beats * 0.25), 0.0)
        if vib > 0.0 and dur_beats >= 0.70:
            self.cc(b0, 1, 0)
            self.cc(b0 + 0.25, 1, int(vib * 65))
            self.cc(b0 + dur_beats - 0.05, 1, 0)
        self.events.append((t0, 20, bytes([0x90 | self.ch, p, v])))
        self.events.append((t1, 10, bytes([0x80 | self.ch, p, 0])))

    def write(self, path):
        us_per_beat = int(round(60_000_000.0 / BPM))
        tempo_ev = b"\x00\xFF\x51\x03" + us_per_beat.to_bytes(3, "big") + b"\x00\xFF\x2F\x00"
        t0_chunk = b"MTrk" + struct.pack(">I", len(tempo_ev)) + tempo_ev

        evs = sorted(self.events, key=lambda e: (e[0], e[1]))
        body = bytearray()
        prev = 0
        for tk, _, data in evs:
            body.extend(_vlq(max(0, tk - prev)))
            body.extend(data)
            prev = tk
        end_tk = int(round(TOTAL_BEATS * self.tpq))
        body.extend(_vlq(max(0, end_tk - prev)))
        body.extend(b"\xFF\x2F\x00")
        t1_chunk = b"MTrk" + struct.pack(">I", len(body)) + bytes(body)
        hdr = b"MThd" + struct.pack(">IHHH", 6, 1, 2, self.tpq)
        with open(path, "wb") as f:
            f.write(hdr + t0_chunk + t1_chunk)


def render_sf(mid_path, wav_path, sf_path, gain=0.75):
    if not (os.environ.get("REUSE_STEMS") == "1" and os.path.isfile(wav_path) and os.path.getsize(wav_path) > 100000):
        cmd = [
            "fluidsynth", "-ni", "-g", f"{gain:.2f}", "-r", str(SR),
            "-o", "synth.reverb.active=0", "-o", "synth.chorus.active=0",
            "-F", wav_path, sf_path, mid_path,
        ]
        subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    with wave.open(wav_path, "rb") as w:
        n = w.getnframes()
        raw = np.frombuffer(w.readframes(n), dtype=np.int16).astype(np.float32) / 32768.0
    st = raw.reshape(-1, 2)
    out = np.zeros((TOTAL_SAMPLES, 2), dtype=np.float32)
    m = min(len(st), TOTAL_SAMPLES)
    out[:m] = st[:m]
    return out


# ---- CLEAN ASCENDING HARMONY & VOICE-LEADING ENGINE --------------------------------------------
QUAL = {
    "M": (0, 4, 7), "m": (0, 3, 7), "7": (0, 4, 7, 10), "m7": (0, 3, 7, 10),
    "maj7": (0, 4, 7, 11), "m9": (0, 3, 7, 10, 14), "dim7": (0, 3, 6, 9),
    "m7b5": (0, 3, 6, 10), "7b9": (0, 4, 7, 10, 13), "sus4": (0, 5, 7), "6": (0, 4, 7, 9),
}


def parse_chord(sym):
    bass = None
    if "/" in sym:
        sym, bass = sym.split("/")
    i = 2 if len(sym) > 1 and sym[1] in "#b" else 1
    root = NOTE_MAP[sym[:i]]
    q = sym[i:] or "M"
    return root, QUAL[q], (NOTE_MAP[bass] if bass else root), q


def transpose_chord(sym, st):
    if st == 0:
        return sym
    NAMES = ["C", "Db", "D", "Eb", "E", "F", "F#", "G", "Ab", "A", "Bb", "B"]
    parts = sym.split("/")
    out = []
    for idx, p in enumerate(parts):
        i = 2 if len(p) > 1 and p[1] in "#b" else 1
        r = (NOTE_MAP[p[:i]] + st) % 12
        out.append(NAMES[r] + (p[i:] if idx == 0 else ""))
    return "/".join(out)


def ascending_chord(sym, base_oct=4, max_notes=4):
    root, ivs, _, q = parse_chord(sym)
    if len(ivs) > max_notes:
        if q == "7b9":
            ivs = (0, 4, 10, 13)
        elif q == "m9":
            ivs = (0, 3, 10, 14)
        else:
            ivs = ivs[:max_notes]
    base = 12 * (base_oct + 1) + root
    while base > 12 * (base_oct + 1) + 7:
        base -= 12
    notes = [base + iv for iv in ivs]
    assert all(notes[k] < notes[k + 1] for k in range(len(notes) - 1))
    return notes


def voice_chord(sym, center=60, max_notes=3, prev_voicing=None):
    root, ivs, _, q = parse_chord(sym)
    ivs = list(ivs)
    if len(ivs) > max_notes:
        if max_notes == 3:
            if q in ("7b9", "7"):
                ivs = [0, 4, 10]
            elif q in ("m7b5", "dim7"):
                ivs = [0, 3, 6]
            else:
                ivs = [ivs[0], ivs[1], ivs[2]]
        elif max_notes == 4:
            if q == "7b9":
                ivs = [0, 4, 10, 13]
            elif q == "m9":
                ivs = [0, 3, 10, 14]
            else:
                ivs = ivs[:4]

    best = None
    best_cost = 1e9
    for oct_shift in (-24, -12, 0, 12):
        raw = [60 + root + iv + oct_shift for iv in ivs]
        for inv in range(len(raw)):
            cand = sorted(raw[inv:] + [p + 12 for p in raw[:inv]])
            if cand[0] < center - 13 or cand[-1] > center + 13:
                continue
            if cand[-1] - cand[0] > 17:
                continue
            if any((cand[i + 1] - cand[i]) <= 1 for i in range(len(cand) - 1)):
                continue
            mean_p = sum(cand) / len(cand)
            cost = abs(mean_p - center) * 1.35
            if prev_voicing:
                if len(prev_voicing) == len(cand):
                    cost += sum(abs(a - b) for a, b in zip(cand, prev_voicing)) * 1.25
                else:
                    cost += abs(mean_p - (sum(prev_voicing) / len(prev_voicing))) * 1.5
            if cost < best_cost:
                best_cost = cost
                best = cand

    if best is None:
        base = 60 + root
        while base + ivs[-1] * 0.5 > center + 6:
            base -= 12
        while base + ivs[-1] * 0.5 < center - 6:
            base += 12
        best = sorted(base + iv for iv in ivs)
    assert all(best[k] < best[k + 1] for k in range(len(best) - 1))
    return best


def bass_midi(broot, low_min=28):
    return low_min + ((broot - (low_min % 12)) % 12)


# ---- CHORD PROGRESSIONS (0..35 PRESERVED; 36..151 COMPLETELY REBUILT!) -------------------------
PROG = {}
def set_p(bar0, seq, tr=0):
    for k, c in enumerate(seq):
        PROG[bar0 + k] = transpose_chord(c, tr)


# INTRO (0..15) — Preserved
set_p(0, [
    "Fm", "Fm", "Dbmaj7", "C7b9",
    "Fm", "Fm/Eb", "Dbmaj7", "C7",
    "Bbm7", "Fm/Ab", "Gm7b5", "C7b9",
    "Dbmaj7", "Eb", "Csus4", "C7",
])
# VERSE 1 (16..27, LOOPSTART) — Preserved
set_p(16, [
    "Fm", "Fm/Eb", "Dbmaj7", "C7",
    "Fm", "Ab/Eb", "Dbmaj7", "Gdim7",
    "Bbm7", "C7/E", "Fm", "C7b9",
])
# PRE-DROP PULLBACK (28..35, 0:35.4-0:45.5) — Preserved
set_p(28, [
    "Bbm9", "Bbm9", "Fm/Ab", "Fm/Ab",
    "Dbmaj7", "Eb6", "Gm7b5", "C7b9",
])

# === EVERYTHING BELOW (BARS 36..151) IS 100% BRAND-NEW IN v15! ===

# DROP 1A (36..51, 0:45.5-1:05.7): Heroic Deceptive Major-Lift bVI-bVII-i-bIII Anthem!
HEROIC_DROP_FM = [
    "Dbmaj7", "Eb",    "Fm9",    "Ab/Eb",
    "Bbm7",   "C7/E",  "Fm",     "Eb/G",
    "Dbmaj7", "Eb6",   "Cm7",    "Fm7",
    "Bbm7",   "Eb7",   "Abmaj7", "C7b9",
]
set_p(36, HEROIC_DROP_FM)

# DROP 1B (52..67, 1:05.7-1:25.9): 4-Bar Heavy Half-Time Stomp -> 12-Bar Driving Call-and-Response!
DROP1B_FM = [
    # Bars 52..55: Half-Time Stomp Break
    "Bbm9",   "Ab/C",  "Dbmaj7", "C7b9",
    # Bars 56..67: Explodes back to full-time driving call-and-response!
    "Dbmaj7", "Eb",    "Fm",     "Ab",
    "Bbm7",   "Gdim7", "Csus4",  "C7b9",
    "Dbmaj7", "Eb6",   "Bbm7",   "C7b9",
]
set_p(52, DROP1B_FM)

# VERSE 2 (68..87, 1:25.9-1:51.2, 20 bars): Stripped-Down Funk/Rival Pocket!
set_p(68, [
    "Fm7",    "Fm7",   "Bbm7",   "C7b9",
    "Fm7",    "Eb7",   "Dbmaj7", "Gdim7",
    "Bbm7",   "Eb7",   "Abmaj7", "Dbmaj7",
    "Gm7b5",  "C7",    "Fm7",    "F7",
    "Bbm7",   "Eb6",   "Gm7b5",  "C7b9",
])

# EMOTIONAL BRIDGE (88..99, 1:51.2-2:06.3, 12 bars): Heartfelt Kestrel Memory!
set_p(88, [
    "Abmaj7", "Gm7b5", "C7b9",   "Fm9",
    "Dbmaj7", "Bbm9",  "Eb6",    "Eb7",
    "Dbmaj7", "Cm7",   "Bbm9",   "C7b9",
])

# BUILD 2 (100..107, 2:06.3-2:16.4, 8 bars): Modulating cleanly UP +2st into G minor!
set_p(100, [
    "Dbmaj7", "Dbmaj7", "Eb",    "Eb",
    "Cm7",    "Eb/F",   "Dsus4", "D7b9",
])

# DROP 2A CLIMAX (108..123, 2:16.4-2:36.6, 16 bars): Heroic Anthem UP +2st in G minor!
set_p(108, HEROIC_DROP_FM, tr=2)

# DROP 2B CLIMAX FINALE (124..139, 2:36.6-2:56.8, 16 bars): G-Minor Stomp + Triumphant Peak!
DROP2B_GM = [
    # Bars 124..127: G-minor Heavy Half-Time Stomp!
    "Cm9",    "Bb/D",  "Ebmaj7", "D7b9",
    # Bars 128..139: Triumphant G-minor Finale!
    "Ebmaj7", "F",     "Gm",     "Bb",
    "Cm7",    "Adim7", "Dsus4",  "D7b9",
    "Ebmaj7", "F6",    "Gm",     "D7b9",
]
set_p(124, DROP2B_GM)

# TURNAROUND (140..151, 2:56.8-3:12.0, 12 bars): Crisp Chromatic Descent Gm -> Fm LOOPSTART!
set_p(140, [
    "Gm",     "F",     "Ebmaj7", "D7b9",
    "Cm7",    "F7",    "Bbmaj7", "Ebmaj7",
    "Am7b5",  "D7",    "Db7",    "C7b9",
])


# ---- MELODIES: 0:00-0:45.5 PRESERVED; 0:45.5-3:12.0 100% RECOMPOSED! ---------------------------

# Intro Bars 8..15 (Preserved)
MEL_INTRO_BUILD = [
    (0, 0.0, 0.75, N("Bb5"), 94, 0), (0, 0.75, 0.75, N("Ab5"), 92, 0), (0, 1.5, 1.0, N("F5"), 96, 0), (0, 3.0, 1.0, N("Db5"), 90, 0),
    (1, 0.0, 1.0, N("C5"), 92, 0), (1, 1.0, 1.0, N("F5"), 96, 0), (1, 2.0, 2.0, N("Ab5"), 100, 0),
    (2, 0.0, 0.75, N("G5"), 98, 0), (2, 0.75, 0.75, N("Bb5"), 102, 0), (2, 1.5, 1.5, N("Db6"), 106, -1.0),
    (3, 0.0, 1.5, N("C6"), 108, 0), (3, 1.5, 0.5, N("B5"), 102, 0), (3, 2.0, 1.5, N("G5"), 104, 0),
    (4, 0.0, 0.5, N("Db5"), 102, 0), (4, 0.5, 0.5, N("F5"), 104, 0), (4, 1.0, 0.5, N("Ab5"), 106, 0), (4, 1.5, 0.5, N("C6"), 110, 0), (4, 2.0, 2.0, N("Db6"), 114, 0),
    (5, 0.0, 0.5, N("Eb5"), 106, 0), (5, 0.5, 0.5, N("G5"), 108, 0), (5, 1.0, 0.5, N("Bb5"), 110, 0), (5, 1.5, 0.5, N("Db6"), 114, 0), (5, 2.0, 2.0, N("Eb6"), 118, 0),
    (6, 0.0, 1.0, N("F6"), 120, 0), (6, 1.0, 1.0, N("Eb6"), 118, 0), (6, 2.0, 1.0, N("Db6"), 118, 0), (6, 3.0, 1.0, N("C6"), 120, 0),
    (7, 0.0, 1.5, N("E5"), 118, 0), (7, 1.5, 0.5, N("G5"), 118, 0), (7, 2.0, 1.5, N("C6"), 122, -1.0),
]

# Verse 1 (Bars 16..27, Preserved)
MEL_V1 = [
    (0, 0.0, 0.5, N("F5"), 96, 0), (0, 0.5, 0.5, N("Ab5"), 102, 0), (0, 1.0, 1.0, N("C6"), 108, -1.0),
    (0, 2.5, 0.5, N("Bb5"), 98, 0), (0, 3.0, 1.0, N("Ab5"), 100, 0),
    (1, 0.0, 0.75, N("G5"), 100, 0), (1, 0.75, 0.75, N("Ab5"), 104, 0), (1, 1.5, 1.0, N("Eb5"), 94, 0),
    (1, 3.0, 0.5, N("F5"), 92, 0), (1, 3.5, 0.5, N("G5"), 96, 0),
    (2, 0.0, 1.5, N("Ab5"), 108, 0), (2, 1.5, 0.5, N("G5"), 98, 0), (2, 2.0, 0.5, N("F5"), 96, 0),
    (2, 2.5, 0.5, N("Eb5"), 92, 0), (2, 3.0, 1.0, N("Db5"), 96, 0),
    (3, 0.0, 1.25, N("E5"), 106, -1.0), (3, 1.5, 0.5, N("G5"), 100, 0), (3, 2.0, 1.5, N("C5"), 96, 0),
    (4, 0.0, 0.5, N("F5"), 100, 0), (4, 0.5, 0.5, N("C6"), 108, 0), (4, 1.0, 1.0, N("F6"), 114, -1.0),
    (4, 2.5, 0.5, N("Eb6"), 104, 0), (4, 3.0, 1.0, N("C6"), 106, 0),
    (5, 0.0, 0.75, N("Eb6"), 110, 0), (5, 0.75, 0.75, N("C6"), 102, 0), (5, 1.5, 1.5, N("Ab5"), 104, 0),
    (5, 3.5, 0.5, N("Bb5"), 98, 0),
    (6, 0.0, 1.0, N("C6"), 108, 0), (6, 1.0, 0.5, N("Bb5"), 100, 0), (6, 1.5, 0.5, N("Ab5"), 98, 0),
    (6, 2.0, 1.0, N("F5"), 100, 0), (6, 3.0, 1.0, N("Ab5"), 102, 0),
    (7, 0.0, 1.5, N("G5"), 106, 0), (7, 1.5, 0.5, N("Bb5"), 108, 0), (7, 2.0, 1.5, N("Db6"), 112, -1.0),
    (8, 0.0, 1.0, N("C6"), 108, 0), (8, 1.0, 0.5, N("Bb5"), 102, 0), (8, 1.5, 0.5, N("Ab5"), 98, 0),
    (8, 2.0, 1.5, N("F5"), 100, 0),
    (9, 0.0, 0.75, N("G5"), 104, 0), (9, 0.75, 0.75, N("Bb5"), 108, 0), (9, 1.5, 1.5, N("E5"), 106, 0),
    (10, 0.0, 0.5, N("F5"), 102, 0), (10, 0.5, 0.5, N("Ab5"), 106, 0), (10, 1.0, 2.0, N("C6"), 112, 0),
    (11, 0.0, 1.0, N("B5"), 108, 0), (11, 1.0, 1.0, N("Bb5"), 104, 0), (11, 2.0, 1.5, N("G5"), 106, 0),
]

# Pre-Drop Pullback (Bars 28..35, Preserved)
MEL_PRE1 = [
    (0, 0.0, 2.0, N("Db6"), 106, 0), (0, 2.0, 1.0, N("C6"), 100, 0), (0, 3.0, 1.0, N("Bb5"), 98, 0),
    (1, 0.0, 2.5, N("Ab5"), 102, 0), (1, 3.0, 1.0, N("F5"), 96, 0),
    (2, 0.0, 2.0, N("C6"), 110, -1.0), (2, 2.0, 1.0, N("Bb5"), 104, 0), (2, 3.0, 1.0, N("Ab5"), 100, 0),
    (3, 0.0, 3.0, N("G5"), 104, 0),
    (4, 0.0, 1.5, N("Ab5"), 108, 0), (4, 1.5, 0.5, N("Bb5"), 106, 0), (4, 2.0, 2.0, N("C6"), 114, 0),
    (5, 0.0, 1.5, N("Bb5"), 110, 0), (5, 1.5, 0.5, N("C6"), 112, 0), (5, 2.0, 2.0, N("Eb6"), 118, -1.0),
    (6, 0.0, 1.0, N("Db6"), 116, 0), (6, 1.0, 1.0, N("C6"), 116, 0), (6, 2.0, 1.0, N("Bb5"), 118, 0), (6, 3.0, 1.0, N("Ab5"), 118, 0),
    (7, 0.0, 2.75, N("G5"), 122, -1.0),
]

# === BRAND-NEW DROP 1A (AND DROP 2A +2st) HEROIC ANTHEM HOOK (ZERO F5->C6->F6 REPETITION!) ===
# Deceptive Major-Lift hook: opens HIGH on bright color tones (Eb6->F6->Db6->Ab5->Bb5->Eb6->G6)
# with bold heroic leaps and zero melodic overlap with Verse 1!
MEL_DROP1A_V15 = [
    # Phrase 1 (Dbmaj7 -> Eb -> Fm9 -> Ab/Eb): Opens HIGH & soars into shimmering G6!
    (0, 0.0, 1.0, N("Eb6"), 124, 0), (0, 1.0, 0.5, N("F6"), 126, 0), (0, 1.5, 1.0, N("Db6"), 122, 0), (0, 2.5, 1.5, N("Ab5"), 118, 0),
    (1, 0.0, 1.0, N("Bb5"), 120, 0), (1, 1.0, 1.0, N("Eb6"), 124, 0), (1, 2.0, 2.0, N("G6"), 127, -1.0),
    (2, 0.0, 1.5, N("G6"), 126, 0), (2, 1.5, 0.5, N("F6"), 120, 0), (2, 2.0, 1.0, N("Eb6"), 120, 0), (2, 3.0, 1.0, N("G6"), 122, 0),
    (3, 0.0, 2.0, N("Eb6"), 124, 0), (3, 2.0, 1.5, N("Bb5"), 118, 0),

    # Phrase 2 (Bbm7 -> C7/E -> Fm -> Eb/G): Bold heroic leaps & dramatic dominant tension!
    (4, 0.0, 0.75, N("Db6"), 122, 0), (4, 0.75, 0.75, N("F6"), 126, 0), (4, 1.5, 1.5, N("Db6"), 122, 0), (4, 3.0, 1.0, N("Bb5"), 118, 0),
    (5, 0.0, 1.5, N("E6"), 126, -1.0), (5, 1.5, 0.5, N("Db6"), 120, 0), (5, 2.0, 1.5, N("G5"), 118, 0),
    (6, 0.0, 1.0, N("G5"), 118, 0), (6, 1.0, 1.0, N("Eb6"), 124, 0), (6, 2.0, 1.5, N("C6"), 122, 0),
    (7, 0.0, 1.0, N("D6"), 122, 0), (7, 1.0, 1.0, N("G6"), 127, -1.0), (7, 2.0, 1.5, N("Eb6"), 124, 0),

    # Phrase 3 (Dbmaj7 -> Eb6 -> Cm7 -> Fm7): Sweeping climax cascade!
    (8, 0.0, 1.5, N("F6"), 126, 0), (8, 1.5, 0.5, N("Db6"), 120, 0), (8, 2.0, 2.0, N("Eb6"), 124, 0),
    (9, 0.0, 1.0, N("G6"), 127, 0), (9, 1.0, 1.0, N("Eb6"), 122, 0), (9, 2.0, 1.5, N("Bb5"), 120, 0),
    (10, 0.0, 1.0, N("D6"), 122, 0), (10, 1.0, 1.0, N("G6"), 126, 0), (10, 2.0, 1.5, N("Eb6"), 122, 0),
    (11, 0.0, 1.0, N("G6"), 124, 0), (11, 1.0, 1.0, N("F6"), 122, 0), (11, 2.0, 1.75, N("Eb6"), 124, 0),

    # Phrase 4 (Bbm7 -> Eb7 -> Abmaj7 -> C7b9): Triumphant Major-Lift Resolution + Launch!
    (12, 0.0, 1.5, N("Db6"), 122, 0), (12, 1.5, 0.5, N("Bb5"), 118, 0), (12, 2.0, 2.0, N("F6"), 126, -1.0),
    (13, 0.0, 1.5, N("G6"), 127, 0), (13, 1.5, 0.5, N("Eb6"), 122, 0), (13, 2.0, 1.5, N("Db6"), 122, 0),
    (14, 0.0, 1.0, N("Eb6"), 124, 0), (14, 1.0, 1.0, N("G6"), 126, 0), (14, 2.0, 2.0, N("Ab6"), 127, -1.0),
    (15, 0.0, 1.0, N("G6"), 126, 0), (15, 1.0, 1.0, N("E6"), 124, 0), (15, 2.0, 1.5, N("Db6"), 124, 0),
]

# === BRAND-NEW DROP 1B (Bars 52..67): HALF-TIME STOMP (0..3) -> DRIVING CALL-AND-RESPONSE (4..15) ===
# Bars 0..3 (Bbm9 - Ab/C - Dbmaj7 - C7b9): Heavy Half-Time Stomp — LOW-to-HIGH aggressive climb!
MEL_DROP1B_STOMP = [
    (0, 0.0, 1.0, N("F5"), 120, 0), (0, 1.0, 0.5, N("Ab5"), 120, 0), (0, 1.5, 1.0, N("Bb5"), 124, 0), (0, 2.5, 1.25, N("Db6"), 126, -1.0),
    (1, 0.0, 1.0, N("Ab5"), 120, 0), (1, 1.0, 0.5, N("C6"), 122, 0), (1, 1.5, 1.0, N("Eb6"), 126, 0), (1, 2.5, 1.25, N("C6"), 122, 0),
    (2, 0.0, 0.75, N("Ab5"), 122, 0), (2, 0.75, 0.75, N("C6"), 124, 0), (2, 1.5, 1.0, N("Db6"), 126, 0), (2, 2.5, 1.25, N("F6"), 127, -1.0),
    (3, 0.0, 1.0, N("E6"), 126, 0), (3, 1.0, 1.0, N("G6"), 127, 0), (3, 2.0, 1.5, N("C6"), 124, 0),
]

# Bars 4..15: Call-and-Response!
# Calls (Piano + Brass Fanfare): Bars 4..5, 8..9, 12..13
MEL_DROP1B_CALL = [
    # Bars 4..5 (Dbmaj7 -> Eb): Bold heroic brass+piano fanfare call!
    (4, 0.0, 0.75, N("F5"), 122, 0), (4, 0.75, 0.75, N("Ab5"), 124, 0), (4, 1.5, 1.0, N("C6"), 126, 0), (4, 2.5, 1.25, N("Db6"), 126, 0),
    (5, 0.0, 0.75, N("Eb6"), 126, 0), (5, 0.75, 0.75, N("Bb5"), 120, 0), (5, 1.5, 2.0, N("G5"), 122, 0),
    # Bars 8..9 (Bbm7 -> Gdim7): Dramatic rhythmic fanfare call!
    (8, 0.0, 0.5, N("Bb5"), 122, 0), (8, 0.5, 0.5, N("Db6"), 124, 0), (8, 1.0, 1.0, N("F6"), 126, 0), (8, 2.5, 1.25, N("Db6"), 122, 0),
    (9, 0.0, 1.0, N("E6"), 126, 0), (9, 1.0, 1.0, N("Db6"), 124, 0), (9, 2.0, 1.5, N("Bb5"), 122, 0),
    # Bars 12..13 (Dbmaj7 -> Eb6): Unified heroic launch call!
    (12, 0.0, 0.75, N("Ab5"), 124, 0), (12, 0.75, 0.75, N("C6"), 124, 0), (12, 1.5, 1.0, N("F6"), 126, 0), (12, 2.5, 1.25, N("Eb6"), 124, 0),
    (13, 0.0, 0.75, N("G6"), 127, 0), (13, 0.75, 0.75, N("F6"), 124, 0), (13, 1.5, 2.0, N("Eb6"), 126, 0),
]

# Answers (Soaring Synth Lead + Violin): Bars 6..7, 10..11, 14..15
MEL_DROP1B_ANSWER = [
    # Bars 6..7 (Fm -> Ab): Silky soaring Synth + Violin answer!
    (6, 0.0, 0.5, N("C6"), 122, 0), (6, 0.5, 0.5, N("Eb6"), 124, 0), (6, 1.0, 1.5, N("G6"), 127, -1.0), (6, 2.5, 0.5, N("F6"), 122, 0), (6, 3.0, 1.0, N("Eb6"), 122, 0),
    (7, 0.0, 1.0, N("Ab6"), 127, -1.0), (7, 1.0, 0.5, N("G6"), 122, 0), (7, 1.5, 0.5, N("Eb6"), 120, 0), (7, 2.0, 1.75, N("C6"), 122, 0),
    # Bars 10..11 (Csus4 -> C7b9): Electrifying tension answer!
    (10, 0.0, 0.75, N("F6"), 126, 0), (10, 0.75, 0.75, N("Eb6"), 122, 0), (10, 1.5, 1.0, N("C6"), 124, 0), (10, 2.5, 1.25, N("G5"), 120, 0),
    (11, 0.0, 0.5, N("G5"), 120, 0), (11, 0.5, 0.5, N("Bb5"), 122, 0), (11, 1.0, 0.5, N("Db6"), 124, 0), (11, 1.5, 0.5, N("E6"), 126, 0), (11, 2.0, 1.75, N("G6"), 127, -1.0),
    # Bars 14..15 (Bbm7 -> C7b9): Smooth high-wire landing into Verse 2 Funk Pocket!
    (14, 0.0, 1.0, N("F6"), 126, 0), (14, 1.0, 0.5, N("Eb6"), 122, 0), (14, 1.5, 0.5, N("Db6"), 120, 0), (14, 2.0, 1.5, N("Bb5"), 120, 0),
    (15, 0.0, 0.75, N("C6"), 122, 0), (15, 0.75, 0.75, N("Bb5"), 118, 0), (15, 1.5, 0.5, N("G5"), 118, 0), (15, 2.0, 1.5, N("E5"), 116, 0),
]

# === BRAND-NEW VERSE 2 (Bars 68..87, 20 bars): STRIPPED-DOWN FUNK/RIVAL POCKET ===
# Crisp Violin/Synth dialogue over groovy Slap Bass + staccato Piano comping!
MEL_V2_SYNTH = [
    # Bars 0..3: Funky syncopated synth stabs
    (0, 0.0, 0.5, N("C6"), 108, 0), (0, 0.75, 0.5, N("Eb6"), 112, 0), (0, 1.5, 0.5, N("F6"), 116, 0), (0, 2.5, 0.5, N("Eb6"), 108, 0), (0, 3.0, 0.75, N("C6"), 110, 0),
    (1, 0.5, 0.5, N("Bb5"), 106, 0), (1, 1.0, 0.5, N("Ab5"), 108, 0), (1, 2.0, 1.0, N("F5"), 110, 0), (1, 3.25, 0.5, N("G5"), 104, 0),
    (2, 0.0, 0.75, N("Db6"), 114, -1.0), (2, 0.75, 0.75, N("C6"), 110, 0), (2, 1.5, 0.5, N("Bb5"), 108, 0), (2, 2.5, 1.0, N("F5"), 108, 0),
    (3, 0.0, 0.5, N("G5"), 112, 0), (3, 0.5, 0.5, N("Bb5"), 114, 0), (3, 1.0, 0.5, N("Db6"), 116, 0), (3, 2.0, 1.25, N("C6"), 114, 0),
    # Bars 8..11: Second synth pocket phrase (Bbm7 - Eb7 - Abmaj7 - Dbmaj7)
    (8, 0.0, 0.75, N("F5"), 110, 0), (8, 0.75, 0.75, N("Bb5"), 114, 0), (8, 1.5, 1.0, N("Db6"), 118, 0), (8, 2.5, 1.0, N("C6"), 114, 0),
    (9, 0.0, 0.75, N("G5"), 112, 0), (9, 0.75, 0.75, N("Bb5"), 114, 0), (9, 1.5, 1.0, N("Eb6"), 118, -1.0), (9, 2.5, 1.0, N("Db6"), 114, 0),
    (10, 0.0, 1.25, N("C6"), 118, 0), (10, 1.5, 0.5, N("Eb6"), 116, 0), (10, 2.0, 1.5, N("Ab5"), 114, 0),
    (11, 0.0, 0.5, N("Ab5"), 112, 0), (11, 0.5, 0.5, N("C6"), 116, 0), (11, 1.0, 1.0, N("F6"), 120, 0), (11, 2.5, 1.0, N("Eb6"), 116, 0),
    # Bars 16..19: Smooth taper into Emotional Bridge (Bbm7 - Eb6 - Gm7b5 - C7b9)
    (16, 0.0, 1.0, N("Db6"), 116, 0), (16, 1.0, 0.5, N("C6"), 112, 0), (16, 1.5, 0.5, N("Bb5"), 110, 0), (16, 2.0, 1.5, N("F5"), 110, 0),
    (17, 0.0, 1.0, N("G5"), 112, 0), (17, 1.0, 0.5, N("Bb5"), 114, 0), (17, 1.5, 0.5, N("C6"), 114, 0), (17, 2.0, 1.5, N("Eb6"), 116, 0),
    (18, 0.0, 1.5, N("Db6"), 114, 0), (18, 1.5, 0.5, N("Bb5"), 110, 0), (18, 2.0, 1.5, N("G5"), 110, 0),
    (19, 0.0, 1.5, N("C6"), 112, 0), (19, 1.5, 1.5, N("G5"), 104, 0),
]

MEL_V2_VIOLIN = [
    # Bars 4..7: Silky lyrical Violin answer in Verse 2!
    (4, 0.0, 1.0, N("Ab5"), 112, 0), (4, 1.0, 0.5, N("C6"), 114, 0), (4, 1.5, 0.5, N("Eb6"), 116, 0), (4, 2.0, 1.5, N("F6"), 120, -1.0),
    (5, 0.0, 1.0, N("Eb6"), 116, 0), (5, 1.0, 1.0, N("Db6"), 114, 0), (5, 2.0, 1.5, N("Bb5"), 112, 0),
    (6, 0.0, 1.5, N("Ab5"), 114, 0), (6, 1.5, 0.5, N("Bb5"), 114, 0), (6, 2.0, 1.5, N("Db6"), 118, 0),
    (7, 0.0, 1.0, N("E6"), 120, -1.0), (7, 1.0, 1.0, N("Db6"), 116, 0), (7, 2.0, 1.5, N("Bb5"), 114, 0),
    # Bars 12..15: Expressive Violin climb (Gm7b5 - C7 - Fm7 - F7)
    (12, 0.0, 1.5, N("Db6"), 116, 0), (12, 1.5, 0.5, N("Bb5"), 112, 0), (12, 2.0, 1.5, N("G5"), 112, 0),
    (13, 0.0, 0.75, N("E5"), 112, 0), (13, 0.75, 0.75, N("G5"), 114, 0), (13, 1.5, 1.0, N("Bb5"), 116, 0), (13, 2.5, 1.25, N("C6"), 118, 0),
    (14, 0.0, 1.5, N("F6"), 122, -1.0), (14, 1.5, 0.5, N("Eb6"), 116, 0), (14, 2.0, 1.5, N("C6"), 116, 0),
    (15, 0.0, 1.0, N("A5"), 116, 0), (15, 1.0, 1.0, N("C6"), 118, 0), (15, 2.0, 1.5, N("Eb6"), 120, 0),
]

# === EMOTIONAL BRIDGE (Bars 88..99, 12 bars): HEARTFELT KESTREL MEMORY ===
MEL_BRIDGE = [
    (0, 0.0, 2.0, N("Ab5"), 92, 0), (0, 2.0, 1.0, N("G5"), 86, 0), (0, 3.0, 1.0, N("F5"), 88, 0),
    (1, 0.0, 2.5, N("G5"), 92, 0), (1, 2.5, 1.5, N("Bb5"), 96, 0),
    (2, 0.0, 3.0, N("C6"), 102, -1.0), (2, 3.0, 1.0, N("Bb5"), 94, 0),
    (3, 0.0, 3.5, N("Ab5"), 96, 0),
    (4, 0.0, 1.5, N("Db6"), 100, 0), (4, 1.5, 0.5, N("C6"), 94, 0), (4, 2.0, 2.0, N("Bb5"), 96, 0),
    (5, 0.0, 1.5, N("Ab5"), 94, 0), (5, 1.5, 0.5, N("Bb5"), 96, 0), (5, 2.0, 2.0, N("Eb6"), 104, -1.0),
    (6, 0.0, 3.0, N("C6"), 102, 0), (6, 3.0, 1.0, N("Ab5"), 94, 0),
    (7, 0.0, 3.5, N("G5"), 98, 0),
    (8, 0.0, 1.5, N("Ab5"), 100, 0), (8, 1.5, 0.5, N("Bb5"), 102, 0), (8, 2.0, 2.0, N("C6"), 106, 0),
    (9, 0.0, 1.5, N("Eb6"), 108, 0), (9, 1.5, 0.5, N("Db6"), 104, 0), (9, 2.0, 2.0, N("Bb5"), 102, 0),
    (10, 0.0, 2.0, N("F6"), 112, -1.0), (10, 2.0, 2.0, N("Eb6"), 108, 0),
    (11, 0.0, 3.5, N("C6"), 110, 0),
]

# === BUILD 2 (Bars 100..107, 8 bars): MODULATING CLEANLY UP +2st INTO G MINOR ===
MEL_BUILD2 = [
    (0, 0.0, 1.5, N("Db6"), 108, 0), (0, 1.5, 0.5, N("C6"), 106, 0), (0, 2.0, 2.0, N("Ab5"), 106, 0),
    (1, 0.0, 2.0, N("F5"), 108, 0), (1, 2.0, 2.0, N("Ab5"), 110, 0),
    (2, 0.0, 1.5, N("Eb6"), 112, 0), (2, 1.5, 0.5, N("Db6"), 110, 0), (2, 2.0, 2.0, N("Bb5"), 110, 0),
    (3, 0.0, 2.0, N("G5"), 112, 0), (3, 2.0, 2.0, N("Bb5"), 114, 0),
    (4, 0.0, 1.0, N("C6"), 116, 0), (4, 1.0, 1.0, N("D6"), 118, 0), (4, 2.0, 2.0, N("Eb6"), 120, 0),
    (5, 0.0, 1.0, N("F6"), 120, 0), (5, 1.0, 1.0, N("Eb6"), 118, 0), (5, 2.0, 2.0, N("C6"), 120, 0),
    (6, 0.0, 1.0, N("D6"), 122, 0), (6, 1.0, 1.0, N("Eb6"), 122, 0), (6, 2.0, 1.0, N("F#6"), 124, 0), (6, 3.0, 1.0, N("G6"), 126, 0),
    (7, 0.0, 2.75, N("A6"), 127, -2.0),  # Stops cold at beat 3.0 for Drop 2 breath!
]

# === DROP 2B (Bars 124..139, 16 bars, G minor): STOMP BREAK (0..3) + TRIUMPHANT FINALE (4..15) ===
MEL_DROP2B_STOMP = [
    (0, 0.5, 1.0, N("G6"), 126, -1.0), (0, 1.5, 0.5, N("Eb6"), 120, 0), (0, 2.5, 0.5, N("D6"), 122, 0), (0, 3.0, 1.0, N("C6"), 122, 0),
    (1, 0.5, 1.0, N("F6"), 126, 0), (1, 1.5, 0.5, N("D6"), 120, 0), (1, 2.5, 0.5, N("C6"), 120, 0), (1, 3.0, 1.0, N("Bb5"), 122, 0),
    (2, 0.0, 0.75, N("Eb6"), 124, 0), (2, 0.75, 0.75, N("F6"), 124, 0), (2, 1.5, 1.0, N("G6"), 126, -1.0), (2, 2.5, 1.25, N("Bb6"), 127, -1.0),
    (3, 0.0, 1.0, N("A6"), 126, 0), (3, 1.0, 1.0, N("F#6"), 126, 0), (3, 2.0, 1.5, N("D6"), 124, 0),
]

MEL_DROP2B_FINALE = [
    # Bars 4..7 (Ebmaj7 -> F -> Gm -> Bb): Soaring G-minor climax!
    (4, 0.0, 0.75, N("Bb5"), 122, 0), (4, 0.75, 0.75, N("D6"), 124, 0), (4, 1.5, 1.0, N("G6"), 127, -1.0), (4, 2.5, 0.5, N("F6"), 122, 0), (4, 3.0, 1.0, N("Eb6"), 122, 0),
    (5, 0.0, 1.0, N("F6"), 126, 0), (5, 1.0, 0.5, N("G6"), 124, 0), (5, 1.5, 0.5, N("A6"), 127, 0), (5, 2.0, 1.75, N("F6"), 124, 0),
    (6, 0.0, 1.5, N("Bb6"), 127, -1.0), (6, 1.5, 0.5, N("A6"), 124, 0), (6, 2.0, 1.0, N("G6"), 124, 0), (6, 3.0, 1.0, N("D6"), 122, 0),
    (7, 0.0, 1.0, N("F6"), 124, 0), (7, 1.0, 0.5, N("Eb6"), 120, 0), (7, 1.5, 0.5, N("D6"), 120, 0), (7, 2.0, 1.75, N("Bb5"), 122, 0),
    # Bars 8..11 (Cm7 -> Adim7 -> Dsus4 -> D7b9): Electric tension peak!
    (8, 0.0, 0.75, N("C6"), 122, 0), (8, 0.75, 0.75, N("Eb6"), 124, 0), (8, 1.5, 1.0, N("G6"), 126, 0), (8, 2.5, 1.25, N("Eb6"), 122, 0),
    (9, 0.0, 1.0, N("F#6"), 126, 0), (9, 1.0, 1.0, N("Eb6"), 124, 0), (9, 2.0, 1.5, N("C6"), 122, 0),
    (10, 0.0, 1.0, N("G6"), 126, 0), (10, 1.0, 0.5, N("F6"), 122, 0), (10, 1.5, 0.5, N("Eb6"), 122, 0), (10, 2.0, 1.75, N("D6"), 124, 0),
    (11, 0.0, 0.5, N("A5"), 122, 0), (11, 0.5, 0.5, N("C6"), 124, 0), (11, 1.0, 0.5, N("Eb6"), 124, 0), (11, 1.5, 0.5, N("F#6"), 126, 0), (11, 2.0, 1.75, N("A6"), 127, -1.0),
    # Bars 12..15 (Ebmaj7 -> F6 -> Gm -> D7b9): Final heroic crest into Turnaround!
    (12, 0.0, 1.5, N("G6"), 126, 0), (12, 1.5, 0.5, N("Bb6"), 127, 0), (12, 2.0, 1.75, N("G6"), 126, 0),
    (13, 0.0, 1.5, N("A6"), 127, 0), (13, 1.5, 0.5, N("F6"), 124, 0), (13, 2.0, 1.75, N("A6"), 127, 0),
    (14, 0.0, 1.5, N("Bb6"), 127, -1.0), (14, 1.5, 0.5, N("A6"), 124, 0), (14, 2.0, 1.75, N("G6"), 126, 0),
    (15, 0.0, 1.0, N("A6"), 126, 0), (15, 1.0, 1.0, N("G6"), 124, 0), (15, 2.0, 1.5, N("F#6"), 126, 0),
]

# === TURNAROUND (Bars 140..151, 12 bars): CHROMATIC DESCENT Gm -> Fm LOOPSTART ===
MEL_TURN = [
    (0, 0.0, 1.0, N("G6"), 122, 0), (0, 1.0, 0.5, N("F6"), 118, 0), (0, 1.5, 0.5, N("D6"), 116, 0), (0, 2.0, 2.0, N("Bb5"), 118, 0),
    (1, 0.0, 1.0, N("F6"), 120, 0), (1, 1.0, 0.5, N("Eb6"), 116, 0), (1, 1.5, 0.5, N("C6"), 116, 0), (1, 2.0, 2.0, N("A5"), 116, 0),
    (2, 0.0, 1.0, N("Eb6"), 120, 0), (2, 1.0, 0.5, N("D6"), 116, 0), (2, 1.5, 0.5, N("Bb5"), 116, 0), (2, 2.0, 2.0, N("G5"), 116, 0),
    (3, 0.0, 1.0, N("F#5"), 118, 0), (3, 1.0, 1.0, N("A5"), 120, 0), (3, 2.0, 2.0, N("D6"), 122, -1.0),
    (4, 0.0, 1.5, N("C6"), 118, 0), (4, 1.5, 0.5, N("D6"), 118, 0), (4, 2.0, 2.0, N("Eb6"), 120, 0),
    (5, 0.0, 1.5, N("F6"), 120, 0), (5, 1.5, 0.5, N("Eb6"), 116, 0), (5, 2.0, 2.0, N("C6"), 118, 0),
    (6, 0.0, 1.5, N("D6"), 120, 0), (6, 1.5, 0.5, N("C6"), 116, 0), (6, 2.0, 2.0, N("Bb5"), 116, 0),
    (7, 0.0, 1.5, N("G5"), 116, 0), (7, 1.5, 0.5, N("Bb5"), 116, 0), (7, 2.0, 2.0, N("Eb6"), 120, 0),
    (8, 0.0, 1.0, N("Eb6"), 120, 0), (8, 1.0, 1.0, N("C6"), 118, 0), (8, 2.0, 2.0, N("A5"), 116, 0),
    (9, 0.0, 1.0, N("D6"), 120, 0), (9, 1.0, 1.0, N("C6"), 118, 0), (9, 2.0, 2.0, N("A5"), 118, 0),
    (10, 0.0, 1.0, N("Db6"), 120, 0), (10, 1.0, 1.0, N("Bb5"), 118, 0), (10, 2.0, 2.0, N("Ab5"), 116, 0),
    (11, 0.0, 0.5, N("Bb5"), 118, 0), (11, 0.5, 0.5, N("Ab5"), 118, 0), (11, 1.0, 0.5, N("G5"), 120, 0),
    (11, 1.5, 0.5, N("F5"), 120, 0), (11, 2.0, 1.75, N("E5"), 122, 0),
]


# ---- BUILD ALL MIDI STEMS & SYNTH LEAD NOTE SCHEDULE -------------------------------------------
def build_all_midis():
    # NOTE: Replaced screechy GM Distortion Guitar (prog 30) with warm Clean/Jazz Electric Guitar (prog 27/29)
    # ONLY for tasteful accents/stomp breaks — Primary Lead is now Custom Warm Stereo Pokémon Synth Lead!
    t_elec_gtr = MidiTrackBuilder(program=29, channel=0, pan=48, rev=28)   # Warm Overdrive Accent Guitar (fixed -12!)
    t_violin   = MidiTrackBuilder(program=40, channel=1, pan=84, rev=40)   # Expressive Solo Violin
    t_piano    = MidiTrackBuilder(program=0,  channel=2, pan=64, rev=34)   # Bright Acoustic Grand Piano (Lead + Wide Chords!)
    t_rhy_l    = MidiTrackBuilder(program=28, channel=3, pan=14, rev=18)   # Warm Muted/Clean Rhythm Guitar L
    t_rhy_r    = MidiTrackBuilder(program=28, channel=4, pan=114, rev=18)  # Warm Muted/Clean Rhythm Guitar R
    t_strings  = MidiTrackBuilder(program=48, channel=5, pan=64, rev=50)   # Lush String Ensemble
    t_brass    = MidiTrackBuilder(program=61, channel=6, pan=74, rev=32)   # Royal Brass Section
    t_bass     = MidiTrackBuilder(program=36, channel=7, pan=64, rev=6)    # Punchy Slap/Finger Bass (cleaner 90-250Hz!)
    t_choir    = MidiTrackBuilder(program=52, channel=8, pan=64, rev=56)   # Choir Aahs (Stomp Breaks & Drop 2)
    t_timp     = MidiTrackBuilder(program=47, channel=10, pan=64, rev=38)  # Timpani
    t_drums    = MidiTrackBuilder(program=0,  channel=9, pan=64, rev=16)   # Studio Rock Kit

    synth_lead_notes = []  # (beat, dur_beats, midi, vel_norm, slide_from)
    audit = {
        "gtr_violin_pairs": [],
        "drum_kicks_by_bar": {},
        "chord_voicings_checked": 0,
        "inverted_voicings": 0,
    }

    def emit_mel(bar0, mel, tr=0, synth_v=0.0, gtr_v=0.0, vio_v=0.0, pno_v=0.0, pno_oct=False, brass_v=0.0):
        for bo, bt, dur, midi, vel, sl in mel:
            b = (bar0 + bo) * 4.0 + bt
            m = midi + tr
            g_pitch = m - 12  # FIXED -12 ALWAYS — ZERO octave folding!
            if synth_v > 0:
                synth_lead_notes.append((b, dur * 0.96, m, (vel / 127.0) * synth_v, sl))
            if gtr_v > 0:
                t_elec_gtr.note(b, dur * 0.94, g_pitch, int(vel * gtr_v),
                                slide_from=sl, vib=0.45, human_ms=4.0)
            if vio_v > 0:
                t_violin.note(b, dur * 0.98, m, int(vel * vio_v),
                              slide_from=sl * 0.5, vib=0.65, human_ms=5.0)
            if pno_v > 0:
                t_piano.note(b, dur * 0.94, m, int(vel * pno_v), human_ms=3.0)
                if pno_oct:
                    # Warm octave below (260-800 Hz richness!)
                    t_piano.note(b, dur * 0.92, m - 12, int(vel * pno_v * 0.88), human_ms=3.5)
            if brass_v > 0:
                t_brass.note(b, dur * 0.92, m - 12, int(vel * brass_v), human_ms=4.0)
            if gtr_v > 0 and vio_v > 0:
                audit["gtr_violin_pairs"].append((round(b, 4), g_pitch, m))

    # --- 0:00-0:45.5 PRESERVED MELODIES ---
    for bar in range(0, 16):
        _, _, broot, _ = parse_chord(PROG[bar])
        b0 = bar * 4.0
        ch = ascending_chord(PROG[bar], base_oct=4, max_notes=3)
        lh = bass_midi(broot, low_min=40)
        audit["chord_voicings_checked"] += 1
        if bar < 8:
            for st, nn in [(0.0, lh), (1.0, ch[2]), (2.0, ch[0] + 12), (3.0, ch[1])]:
                t_piano.note(b0 + st, 0.85, nn, 80 if st == 0.0 else 68, human_ms=4.5)
        else:
            arp_notes = [lh, ch[0], ch[1], ch[2], ch[0] + 12, ch[2], ch[1], ch[0]]
            for st, nn in enumerate(arp_notes):
                v = 96 if st in (0, 3, 6) else 76
                t_piano.note(b0 + st * 0.5, 0.42, nn, v, human_ms=3.5)
    emit_mel(8, MEL_INTRO_BUILD, tr=0, synth_v=0.35, vio_v=0.88, pno_v=0.52)

    # Verse 1 (16..27) — Preserved
    emit_mel(16, MEL_V1, tr=0, synth_v=0.42, vio_v=0.84, pno_v=0.88)

    # Pre-Drop Pullback (28..35) — Preserved
    emit_mel(28, MEL_PRE1, tr=0, vio_v=1.00, pno_v=0.92)

    # --- 0:45.5-3:12.0 COMPLETELY REBUILT MELODIES! ---
    # DROP 1A (36..51): Soaring Custom Pokémon Synth Lead + Bright Piano Octaves + Expressive Violin!
    emit_mel(36, MEL_DROP1A_V15, tr=0, synth_v=1.00, vio_v=0.82, pno_v=0.84, pno_oct=True)

    # DROP 1B (52..67): 4-Bar Heavy Half-Time Stomp -> 12-Bar Driving Call-and-Response!
    emit_mel(52, MEL_DROP1B_STOMP,  tr=0, synth_v=0.0,  gtr_v=0.92, vio_v=1.00, pno_v=0.0)
    emit_mel(52, MEL_DROP1B_CALL,   tr=0, synth_v=0.32, gtr_v=0.0,  vio_v=0.0,  pno_v=0.96, pno_oct=True, brass_v=0.95)
    emit_mel(52, MEL_DROP1B_ANSWER, tr=0, synth_v=1.00, gtr_v=0.0,  vio_v=0.96, pno_v=0.55)

    # VERSE 2 (68..87): Stripped-Down Funk/Rival Pocket — Synth & Violin Dialogue!
    emit_mel(68, MEL_V2_SYNTH,  tr=0, synth_v=0.86, vio_v=0.0,  pno_v=0.52)
    emit_mel(68, MEL_V2_VIOLIN, tr=0, synth_v=0.0,  vio_v=0.96, pno_v=0.68)

    # EMOTIONAL BRIDGE (88..99): Heartfelt Kestrel Memory (Solo Piano + Weeping Violin)
    emit_mel(88, MEL_BRIDGE, tr=0, vio_v=0.98, pno_v=0.92)

    # BUILD 2 (100..107): Swelling Synth + Violin + Piano climb into G minor!
    emit_mel(100, MEL_BUILD2, tr=0, synth_v=0.78, vio_v=0.98, pno_v=0.72, pno_oct=True)

    # DROP 2A (108..123, +2st G MINOR!): Full Anthem Reprise with Synth + Violin + Piano Octaves!
    emit_mel(108, MEL_DROP1A_V15, tr=2, synth_v=1.05, vio_v=0.92, pno_v=0.88, pno_oct=True)

    # DROP 2B (124..139, G MINOR!): Heavy Half-Time Stomp -> Triumphant Finale!
    emit_mel(124, MEL_DROP2B_STOMP,  tr=0, synth_v=0.0,  gtr_v=0.94, vio_v=1.00, pno_v=0.0)
    emit_mel(124, MEL_DROP2B_FINALE, tr=0, synth_v=1.05, gtr_v=0.45, vio_v=0.94, pno_v=0.84, pno_oct=True)

    # TURNAROUND (140..151): Crisp Chromatic Descent -> Bar 16 LOOPSTART!
    emit_mel(140, MEL_TURN, tr=0, synth_v=0.82, vio_v=0.92, pno_v=0.76, pno_oct=True)

    # --- HARMONY, WIDE PIANO CHORDS, SUPERSAW BODY, BRASS, CHOIR, BASS & LOCKED DRUMS ---
    prev_str = None
    prev_choir = None
    prev_brass = None
    prev_saw = None
    prev_pno = None
    supersaw_voicings = {}  # bar -> (voicing_list, style)

    for bar in range(LOOP_END_BAR):
        b0 = bar * 4.0
        sym = PROG[bar]
        root, _, broot, _ = parse_chord(sym)
        is_intro  = in_range(bar, INTRO)
        is_v1     = in_range(bar, VERSE1)
        is_pre1   = in_range(bar, PRE1)
        is_drop1a = in_range(bar, DROP1A)
        is_drop1b = in_range(bar, DROP1B)
        is_stomp  = (52 <= bar < 56) or (124 <= bar < 128)
        is_v2     = in_range(bar, VERSE2)
        is_bridge = in_range(bar, BRIDGE)
        is_build2 = in_range(bar, BUILD2)
        is_drop2a = in_range(bar, DROP2A)
        is_drop2b = in_range(bar, DROP2B)
        is_turn   = in_range(bar, TURN)
        is_drop   = is_drop1a or is_drop1b or is_drop2a or is_drop2b or is_turn
        is_low    = is_pre1 or is_bridge or (is_intro and bar < 12)
        dur_s = 2.95 if bar in (35, 107) else 3.92

        # 1. Lush Voice-Led Strings Pad (Rich 250-750 Hz warmth! Drops out in Verse 2 funk bars 68..75)
        if not (is_v2 and bar < 76):
            vo_str = voice_chord(sym, center=56, max_notes=4, prev_voicing=prev_str)
            prev_str = vo_str
            audit["chord_voicings_checked"] += 1
            if not all(vo_str[i] < vo_str[i + 1] for i in range(len(vo_str) - 1)):
                audit["inverted_voicings"] += 1
            if is_intro:
                str_vel = 58
            elif is_bridge:
                str_vel = 80
            elif is_pre1 or is_v1:
                str_vel = 76
            elif is_v2:
                str_vel = 54
            elif is_build2:
                str_vel = int(74 + 24 * ((bar - 100) / 8.0))
            elif is_drop1a or is_drop1b:
                str_vel = 84
            else:
                str_vel = 90
            for nn in vo_str:
                t_strings.note(b0, dur_s, nn, str_vel, human_ms=6.0)

        # 2. Choir Aahs (Stomp Breaks + Build 2 + Drop 2 Climax — lush stereo cinema lift!)
        if is_stomp or is_build2 or is_drop2a or is_drop2b:
            vo_ch = voice_chord(sym, center=62, max_notes=3, prev_voicing=prev_choir)
            prev_choir = vo_ch
            audit["chord_voicings_checked"] += 1
            if is_stomp:
                for bt_off, d_c in [(0.0, 1.8), (2.0, 1.8)]:
                    for nn in vo_ch:
                        t_choir.note(b0 + bt_off, d_c, nn, 98, human_ms=5.0)
            else:
                c_vel = int(66 + 28 * ((bar - 100) / 8.0)) if is_build2 else 92
                for nn in vo_ch:
                    t_choir.note(b0, dur_s, nn, min(112, c_vel), human_ms=6.5)

        # 3. Warm Voice-Led Supersaw Chord Stabs (Rich 250-800 Hz body! ZERO in V2/Bridge/Intro!)
        if is_drop1a or is_drop1b or is_drop2a or is_drop2b:
            # Center at MIDI 57 (A3 -> chord spans D3..G4 = 147..392Hz, with 2nd/3rd harmonics RIGHT in 250-800Hz!)
            vo_saw = voice_chord(sym, center=57, max_notes=3, prev_voicing=prev_saw)
            prev_saw = vo_saw
            style = "stomp" if is_stomp else ("stab" if (is_drop1a or is_drop2a) else "drive")
            supersaw_voicings[bar] = (vo_saw, style)
            audit["chord_voicings_checked"] += 1

        # 4. PIANO COMPING & WIDE POWER-CHORD BODY (Key to Silver's 21% Low-Mid warmth!)
        if is_bridge:
            ch = ascending_chord(sym, base_oct=4, max_notes=3)
            lh = bass_midi(broot, low_min=36)
            hemi = [
                (0.0,  lh,         1.45),
                (0.75, ch[0],      0.70),
                (1.5,  ch[1],      1.45),
                (2.25, ch[2],      0.70),
                (3.0,  ch[0] + 12, 0.95),
            ]
            for bt_off, nn, d_n in hemi:
                t_piano.note(b0 + bt_off, d_n, nn, 78, human_ms=6.0)
        elif is_pre1:
            ch = ascending_chord(sym, base_oct=4, max_notes=3)
            lh = bass_midi(broot, low_min=36)
            p_pat = [lh, ch[0], ch[1], ch[2], ch[0] + 12, ch[2], ch[1], ch[0]]
            for st, nn in enumerate(p_pat):
                bt = b0 + st * 0.5
                if in_breath(bt):
                    continue
                t_piano.note(bt, 0.85, nn, 84, human_ms=5.0)
        elif is_v2:
            # Crisp Staccato Funk Piano Comping (250-750 Hz rhythmic pocket!)
            vo_p = voice_chord(sym, center=60, max_notes=3, prev_voicing=prev_pno)
            prev_pno = vo_p
            funk_hits = [(0.0, 0.35, 92), (0.75, 0.28, 84), (1.5, 0.30, 88), (2.75, 0.35, 90), (3.5, 0.28, 82)]
            for bt_off, d_p, pv in funk_hits:
                for nn in vo_p:
                    t_piano.note(b0 + bt_off, d_p, nn, pv, human_ms=3.5)
        elif is_drop1a or is_drop1b or is_drop2a or is_drop2b or is_turn:
            # Punchy Wide Stereo Piano Power-Chord Stabs in 260-700 Hz!
            vo_p = voice_chord(sym, center=58, max_notes=3, prev_voicing=prev_pno)
            prev_pno = vo_p
            lh_p = bass_midi(broot, low_min=48)  # C3..B3 (130-247 Hz warmth, never muddy!)
            if is_stomp:
                p_hits = [(0.0, 1.45, 108), (2.0, 1.45, 104)]
            else:
                p_hits = [(0.0, 0.65, 100), (0.75, 0.55, 90), (1.5, 0.65, 96), (2.5, 0.65, 96), (3.25, 0.55, 90)]
            for bt_off, d_p, pv in p_hits:
                t_piano.note(b0 + bt_off, d_p, lh_p, int(pv * 0.90), human_ms=3.0)
                for nn in vo_p:
                    t_piano.note(b0 + bt_off, d_p, nn, pv, human_ms=3.5)

        # Tasteful ascending 8th-note Piano sparkle ONLY on major 8-bar/16-bar phrase transitions
        if bar in (43, 51, 59, 67, 115, 123, 139):
            ch = ascending_chord(sym, base_oct=5, max_notes=3)
            run = [ch[0], ch[1], ch[2], ch[0] + 12]
            for k, nn in enumerate(run):
                t_piano.note(b0 + 2.0 + k * 0.5, 0.45, nn, 80 + k * 5, human_ms=3.0)

        # 5. Tight Clean/Warm Rhythm Guitar L/R (DROPPED OUT in V2 & Stomp; moderate clean groove in Drops!)
        if (is_drop1a or (is_drop1b and not is_stomp) or is_drop2a or (is_drop2b and not is_stomp) or is_turn or (is_v1 and bar >= 20)):
            r_root = bass_midi(root, low_min=45)  # A2..Ab3 (110-208 Hz + 2nd/3rd harmonics in 220-620 Hz!)
            r_vel = 78 if is_drop else 62
            # Clean 4-hit rhythmic groove (NOT 36 distorted buzz notes/bar!)
            chug_pat = [(0.0, 0.45, 1.0), (1.5, 0.40, 0.88), (2.0, 0.45, 0.96), (3.5, 0.40, 0.86)]
            for bt_off, dur_c, vm in chug_pat:
                bt = b0 + bt_off
                if in_breath(bt):
                    continue
                for iv in (0, 7, 12):
                    t_rhy_l.note(bt, dur_c, r_root + iv, int(r_vel * vm), human_ms=4.0)
                    t_rhy_r.note(bt + 0.016, dur_c, r_root + iv, int(r_vel * vm * 0.96), human_ms=6.0)

        # 6. Royal Voice-Led Brass (Massive Stomp Break Hits + Drop 1B/2A/2B Fanfare — warm 300-1200 Hz punch!)
        if is_stomp or is_drop2a or is_drop2b or (is_drop1b and not is_stomp):
            vo_br = voice_chord(sym, center=58, max_notes=3, prev_voicing=prev_brass)
            prev_brass = vo_br
            audit["chord_voicings_checked"] += 1
            if is_stomp:
                br_hits = [(0.0, 1.35, 1.0), (2.0, 1.15, 0.96)]
                br_vel = 108
            else:
                br_hits = [(0.0, 0.65, 1.0)]
                if bar % 2 == 1:
                    br_hits.append((2.5, 0.55, 0.90))
                br_vel = 94 if (is_drop2a or is_drop2b) else 84
            for bt_off, dur_b, vm in br_hits:
                for nn in vo_br:
                    t_brass.note(b0 + bt_off, dur_b, nn, int(br_vel * vm), human_ms=4.0)

        # 7. Groovy Slap/Finger Bass (Clean controlled lows; shines in Verse 2 pocket!)
        if not is_low and not is_build2:
            b_lo = bass_midi(broot, low_min=31)  # G1..F#2 — tight, punchy, avoids sub-mud clash!
            b_vel = 104 if is_v2 else (98 if is_drop else 86)
            if is_v2:
                # Groovy Funk Slap-Bass Pocket!
                b_pat = [
                    (0.0, 0.42, 0, 1.0), (0.75, 0.28, 12, 0.96), (1.5, 0.38, 0, 0.96),
                    (2.25, 0.32, 12, 0.94), (2.75, 0.36, 0, 0.98), (3.5, 0.30, 10, 0.94),
                ]
            elif is_stomp:
                b_pat = [(0.0, 1.30, 0, 1.0), (1.5, 0.45, 7, 0.90), (2.0, 1.10, 0, 0.96), (3.25, 0.60, 12, 0.92)]
            else:
                b_pat = [
                    (0.0, 0.42, 0, 1.0), (0.5, 0.36, 12, 0.86), (1.0, 0.42, 0, 0.94), (1.5, 0.36, 12, 0.88),
                    (2.0, 0.42, 0, 1.0), (2.5, 0.36, 12, 0.86), (3.0, 0.40, 7, 0.90), (3.5, 0.36, 12, 0.92),
                ]
            for bt_off, dur_b, iv, vm in b_pat:
                bt = b0 + bt_off
                if in_breath(bt):
                    continue
                t_bass.note(bt, dur_b, b_lo + iv, int(b_vel * vm), human_ms=2.5)

        # 8. Timpani Accents & Build 2 Roll
        if is_build2:
            step = 0.5 if bar < 104 else 0.25
            for k in range(int(4.0 / step)):
                bt = b0 + k * step
                if in_breath(bt):
                    continue
                prog = ((bar - 100) * 4.0 + k * step) / 31.0
                t_timp.note(bt, step * 0.85, bass_midi(broot, low_min=36), int(62 + 58 * prog), human_ms=3.5)
        elif bar in (16, 36, 52, 56, 68, 108, 124, 128, 140):
            t_timp.note(b0, 1.0, bass_midi(broot, low_min=36), 108)

        # 9. LIVE STUDIO DRUMS (Locked to SINGLE-SOURCE `kick_pattern(bar)`, Tame Clean Cymbals!)
        if is_intro and bar >= 12:
            step = 0.5 if bar < 14 else 0.25
            for k in range(int(4.0 / step)):
                prog = ((bar - 12) * 4.0 + k * step) / 16.0
                t_drums.note(b0 + k * step, 0.2, 38, int(52 + 64 * prog), human_ms=2.5)
        elif is_pre1 and bar >= 32:
            step = 1.0 if bar == 32 else (0.5 if bar == 33 else (0.25 if bar == 34 else 0.125))
            for k in range(int(4.0 / step)):
                bt = b0 + k * step
                if in_breath(bt):
                    continue
                prog = ((bar - 32) * 4.0 + k * step) / 15.0
                t_drums.note(bt, 0.15, 38, int(54 + 68 * prog), human_ms=2.0)
        elif is_build2 and bar >= 102:
            step = 0.5 if bar < 105 else (0.25 if bar < 107 else 0.125)
            for k in range(int(4.0 / step)):
                bt = b0 + k * step
                if in_breath(bt):
                    continue
                prog = ((bar - 102) * 4.0 + k * step) / 23.0
                t_drums.note(bt, 0.16, 38, int(58 + 66 * prog), human_ms=2.0)
                if bar >= 104 and k % 2 == 0:
                    t_drums.note(bt, 0.18, [48, 47, 45, 43][(k // 2) % 4], int(66 + 48 * prog), human_ms=2.5)
        elif is_v1 or is_v2 or is_drop:
            if bar in (16, 36, 44, 52, 56, 68, 76, 108, 116, 124, 128, 140):
                t_drums.note(b0, 1.4, 49 if (bar % 8 == 4) else 57, 96 if is_drop else 82)

            # SINGLE-SOURCE KICKS!
            kicks = kick_pattern(bar)
            audit["drum_kicks_by_bar"][bar] = list(kicks)
            for kb in kicks:
                t_drums.note(b0 + kb, 0.25, 36, 108 if is_drop else (104 if is_v2 else 96), human_ms=1.8)

            if is_stomp:
                # HEAVY HALF-TIME STOMP: Massive snare ONLY on beat 2.0!
                t_drums.note(b0 + 2.0, 0.35, 38, 126, human_ms=1.8)
                t_drums.note(b0 + 2.0, 0.30, 40, 96, human_ms=2.2)
                for h in range(4):
                    t_drums.note(b0 + h * 1.0, 0.25, 46 if h == 3 else 42, 74 if h % 2 == 0 else 62, human_ms=2.5)
            elif is_v2 and bar < 76:
                # Stripped-down half-time funk pocket!
                t_drums.note(b0 + 2.0, 0.28, 38, 114, human_ms=2.0)
                t_drums.note(b0 + 3.5, 0.16, 38, 56, human_ms=3.5)
                for h in range(8):
                    t_drums.note(b0 + h * 0.5, 0.20, 46 if h == 6 else 42, 68 if h % 2 == 0 else 50, human_ms=2.5)
            else:
                t_drums.note(b0 + 1.0, 0.28, 38, 118 if is_drop else 104, human_ms=2.0)
                t_drums.note(b0 + 3.0, 0.28, 38, 120 if is_drop else 106, human_ms=2.0)
                if is_drop:
                    t_drums.note(b0 + 1.75, 0.16, 38, 52, human_ms=3.5)
                    t_drums.note(b0 + 3.75, 0.16, 38, 56, human_ms=3.5)
                use_ride = (is_drop1b and not is_stomp) or (is_drop2b and not is_stomp)
                for h in range(8):
                    bt = b0 + h * 0.5
                    if use_ride:
                        note_c = 53 if (h in (0, 4)) else 51
                        hv = 74 if (h % 2 == 0) else 60
                    else:
                        is_open = is_drop and (h == 7)
                        note_c = 46 if is_open else 42
                        hv = (74 if is_drop else 62) if (h % 2 == 0) else (60 if is_drop else 48)
                    t_drums.note(bt, 0.20, note_c, hv, human_ms=2.5)

            # Dynamic tom fills on major phrase turnarounds
            if bar in (27, 43, 51, 55, 67, 75, 87, 115, 123, 127, 139, 151):
                for ti, (tb, tn) in enumerate([(2.5, 48), (2.75, 48), (3.0, 47), (3.25, 45), (3.5, 43), (3.75, 38)]):
                    t_drums.note(b0 + tb, 0.2, tn, 98 + ti * 4, human_ms=2.5)

    specs = [
        ("elec_gtr", t_elec_gtr, SF3_MAIN, 0.80),
        ("violin",   t_violin,   SF3_MAIN, 0.82),
        ("piano",    t_piano,    SF3_MAIN, 0.84),
        ("rhy_l",    t_rhy_l,    SF3_MAIN, 0.72),
        ("rhy_r",    t_rhy_r,    SF3_MAIN, 0.72),
        ("strings",  t_strings,  SF3_MAIN, 0.76),
        ("brass",    t_brass,    SF3_MAIN, 0.82),
        ("bass",     t_bass,     SF3_MAIN, 0.84),
        ("choir",    t_choir,    SF3_MAIN, 0.76),
        ("timp",     t_timp,     SF3_MAIN, 0.82),
        ("drums",    t_drums,    SF2_DRUMS, 0.88),
    ]
    paths = []
    builders = {}
    for name, tb, sf, g in specs:
        mp = os.path.join(SCRATCH, f"v15_{name}.mid")
        wp = os.path.join(SCRATCH, f"v15_{name}.wav")
        tb.write(mp)
        paths.append((name, mp, wp, sf, g))
        builders[name] = tb
    return paths, builders, synth_lead_notes, supersaw_voicings, audit


# ---- CUSTOM WARM STEREO POKÉMON SYNTH LEAD (GLITCHXCITY SILKY SAW+SQUARE, ZERO BUZZ!) ----------
def synthesize_pokemon_lead(synth_lead_notes):
    """Silky, wide stereo detuned Saw+Square Pokémon Synth Lead with warm sub-octave body.
    Clean bandlimited harmonics (1..6) -> crystal-clear tonal lead (low flatness!), zero GM buzz!
    """
    lead = np.zeros((TOTAL_SAMPLES, 2), dtype=np.float32)
    rng = np.random.default_rng(1515)
    # 5 stereo voices for wide, creamy GlitchxCity chorus sheen!
    detunes = [-0.14, -0.05, 0.0, +0.05, +0.14]
    pans    = [0.10,  0.28,  0.50, 0.72, 0.90]
    weights = [0.78,  0.90,  1.00, 0.90, 0.78]

    for beat, dur_b, midi, vel_norm, slide_from in synth_lead_notes:
        s0 = S(beat)
        s1 = min(TOTAL_SAMPLES, S(beat + dur_b) + int(0.055 * SR))  # 55ms smooth release tail
        L = s1 - s0
        if L <= 32:
            continue
        t = np.arange(L, dtype=np.float64) / SR
        dur_s = dur_b * BEAT

        # Smooth ADSR envelope (6ms crisp attack, warm sustain, 55ms exponential release)
        env = np.ones(L, dtype=np.float64)
        atk = min(int(0.006 * SR), L // 6)
        if atk > 1:
            env[:atk] = np.linspace(0.0, 1.0, atk)
        # Subtle expressive attack bloom decaying smoothly over 90ms
        bloom = 1.0 + 0.22 * np.exp(-t / 0.065)
        rel_start = min(L, int(dur_s * SR))
        if rel_start < L:
            rlen = L - rel_start
            env[rel_start:] = np.exp(-np.linspace(0.0, 4.2, rlen))
        env = (env * bloom * vel_norm).astype(np.float64)

        # Pitch trajectory: smooth portamento slide + gentle musical 5.3 Hz vibrato on long notes
        pitch_curve = np.full(L, float(midi), dtype=np.float64)
        if abs(slide_from) > 0.01:
            pitch_curve += slide_from * np.exp(-t / 0.022)
        if dur_b >= 0.75:
            vib_ramp = np.clip((t - 0.16) / 0.18, 0.0, 1.0)
            pitch_curve += 0.14 * vib_ramp * np.sin(2.0 * np.pi * 5.3 * t)

        f_inst = 440.0 * (2.0 ** ((pitch_curve - 69.0) / 12.0))
        base_phase = 2.0 * np.pi * np.cumsum(f_inst) / SR

        nl = np.zeros(L, dtype=np.float64)
        nr = np.zeros(L, dtype=np.float64)
        # Warm octave-below body (pure sine + 2nd harmonic -> gentle 250-800 Hz richness!)
        ph_sub = 0.5 * base_phase
        sub_body = (0.50 * np.sin(ph_sub) + 0.16 * np.sin(2.0 * ph_sub)) * 0.10
        nl += sub_body * 0.56
        nr += sub_body * 0.44

        for dt_st, pn, wv in zip(detunes, pans, weights):
            ratio = 2.0 ** (dt_st / 12.0)
            ph = base_phase * ratio + rng.uniform(0, 2.0 * np.pi)
            # Silky bandlimited Saw+Square Pokémon lead (harmonics 1..8 -> bright sheen, zero harsh static!)
            sig = (
                1.00 * np.sin(ph)
                + 0.48 * np.sin(2.0 * ph)
                + 0.36 * np.sin(3.0 * ph)
                + 0.18 * np.sin(4.0 * ph)
                + 0.14 * np.sin(5.0 * ph)
                + 0.08 * np.sin(6.0 * ph)
                + 0.05 * np.sin(7.0 * ph)
                + 0.03 * np.sin(8.0 * ph)
            ) * (0.042 * wv)
            nl += sig * (1.0 - pn)
            nr += sig * pn

        lead[s0:s1, 0] += (nl * env).astype(np.float32)
        lead[s0:s1, 1] += (nr * env).astype(np.float32)

    return lead


# ---- HYBRID EDM LAYER: CONTROLLED SUB, LOCKED KICK, LUSH WIDE 250-800HZ SUPERSAW CHORDS -------
def build_hybrid_edm_layers(supersaw_voicings):
    sub_bass = np.zeros((TOTAL_SAMPLES, 2), dtype=np.float32)
    edm_kick = np.zeros((TOTAL_SAMPLES, 2), dtype=np.float32)
    supersaw = np.zeros((TOTAL_SAMPLES, 2), dtype=np.float32)
    risers   = np.zeros((TOTAL_SAMPLES, 2), dtype=np.float32)

    # 1. Tight Punchy EDM Sub-Kick (100% locked to `kick_pattern(bar)`!)
    k_len = int(0.130 * SR)
    kt = np.arange(k_len, dtype=np.float64) / SR
    kf = 45.0 + 145.0 * np.exp(-kt / 0.016)
    k_phase = 2.0 * np.pi * np.cumsum(kf) / SR
    k_body = np.sin(k_phase) * np.exp(-kt / 0.048)
    k_click = np.sin(2.0 * np.pi * 2400.0 * kt) * np.exp(-kt / 0.0035) * 0.24
    kick_wave = np.tanh((k_body + k_click) * 1.40).astype(np.float32)

    edm_kicks_by_bar = {}
    kick_samples = []
    for bar in range(LOOP_END_BAR):
        kpat = kick_pattern(bar)
        if not kpat:
            continue
        edm_kicks_by_bar[bar] = list(kpat)
        is_drop = (in_range(bar, DROP1A) or in_range(bar, DROP1B) or
                   in_range(bar, DROP2A) or in_range(bar, DROP2B) or in_range(bar, TURN))
        is_v2 = in_range(bar, VERSE2)
        gain = 0.86 if is_drop else (0.64 if is_v2 else 0.54)
        b0 = bar * 4.0
        for kb in kpat:
            idx = S(b0 + kb)
            if idx + k_len < TOTAL_SAMPLES:
                edm_kick[idx:idx + k_len, 0] += kick_wave * gain
                edm_kick[idx:idx + k_len, 1] += kick_wave * gain
                kick_samples.append((idx, 0.52 if is_drop else 0.28))

    # True GlitchxCity sidechain envelope locked to the EXACT same kicks!
    sc_env = np.ones(TOTAL_SAMPLES, dtype=np.float32)
    duck_len = int(0.165 * SR)
    dt_arr = np.arange(duck_len, dtype=np.float32) / SR
    for idx, depth in kick_samples:
        e = min(TOTAL_SAMPLES, idx + duck_len)
        L = e - idx
        curve = 1.0 - depth * np.exp(-dt_arr[:L] / 0.058)
        sc_env[idx:e] = np.minimum(sc_env[idx:e], curve)

    # 2. Controlled Clean Mono Sub-Bass (Matching Silver's ~38-42% sub punch, ZERO mud flood!)
    phase = 0.0
    for bar in range(LOOP_END_BAR):
        is_drop = (in_range(bar, DROP1A) or in_range(bar, DROP1B) or
                   in_range(bar, DROP2A) or in_range(bar, DROP2B) or in_range(bar, TURN))
        is_v1 = in_range(bar, VERSE1)
        is_v2 = in_range(bar, VERSE2)
        if not (is_drop or is_v1 or is_v2):
            continue
        _, _, broot, _ = parse_chord(PROG[bar])
        f_sub = hz(bass_midi(broot, low_min=29))  # F1..E2 (~44-82 Hz clean chest sub!)
        s0, s1 = S(bar * 4.0), min(TOTAL_SAMPLES, S((bar + 1) * 4.0))
        L = s1 - s0
        ph = phase + 2.0 * np.pi * f_sub * np.arange(L, dtype=np.float64) / SR
        phase = float(ph[-1] % (2.0 * np.pi))
        amp = 0.52 if is_drop else (0.36 if is_v2 else 0.28)
        sig = (np.sin(ph) + 0.14 * np.sin(2.0 * ph)).astype(np.float32) * amp
        fe = min(220, L // 4)
        sig[:fe] *= np.linspace(0, 1, fe, dtype=np.float32)
        sig[-fe:] *= np.linspace(1, 0, fe, dtype=np.float32)
        sub_bass[s0:s1, 0] += sig
        sub_bass[s0:s1, 1] += sig

    # 3. LUSH WIDE WARM SUPERSAW CHORD STABS (Rich 250-800 Hz Body + Natural Detuned Stereo Width!)
    rng = np.random.default_rng(1540)
    detunes = [-0.15, -0.08, -0.03, 0.0, 0.03, 0.08, 0.15]
    pans    = [0.05,  0.18,  0.34,  0.50, 0.66, 0.82, 0.95]
    for bar, (voicing, style) in sorted(supersaw_voicings.items()):
        s0, s1 = S(bar * 4.0), min(TOTAL_SAMPLES, S((bar + 1) * 4.0))
        L = s1 - s0
        tt = np.arange(L, dtype=np.float64) / SR
        ch_l = np.zeros(L, dtype=np.float32)
        ch_r = np.zeros(L, dtype=np.float32)

        env_bar = np.ones(L, dtype=np.float32)
        if style == "stomp":
            env_bar[:] = 0.0
            for bt_off, d_s in [(0.0, 1.55), (2.0, 1.45)]:
                a = int(bt_off * BEAT * SR)
                b = min(L, int((bt_off + d_s) * BEAT * SR))
                if b > a:
                    seg_l = b - a
                    ee = np.exp(-np.linspace(0.0, 1.6, seg_l, dtype=np.float32))
                    atk = min(int(0.010 * SR), seg_l // 6)
                    ee[:atk] *= np.linspace(0.0, 1.0, atk, dtype=np.float32)
                    env_bar[a:b] = np.maximum(env_bar[a:b], ee)
        else:
            fe = min(int(0.016 * SR), L // 6)
            env_bar[:fe] = np.linspace(0.0, 1.0, fe, dtype=np.float32)
            env_bar[-fe:] = np.linspace(1.0, 0.0, fe, dtype=np.float32)
            pulse = 0.72 + 0.28 * np.abs(np.cos(np.pi * tt / (BEAT * 1.0)))
            env_bar *= pulse.astype(np.float32)

        full_notes = list(voicing) + [voicing[0] + 12, voicing[-1] + 12]
        for idx_n, midi_note in enumerate(full_notes):
            note_w = 1.0 if idx_n < len(voicing) else 0.52
            for dt_st, pn in zip(detunes, pans):
                ff = hz(midi_note + dt_st)
                ph0 = rng.uniform(0, 2 * np.pi)
                # Lush harmonics 1..6 (warm 250-800Hz + silky top!)
                w = np.zeros(L, dtype=np.float64)
                for h in range(1, 7):
                    w += (1.0 / (h ** 1.25)) * np.sin(2.0 * np.pi * ff * h * tt + ph0)
                w = (w * 0.022 * note_w).astype(np.float32) * env_bar
                ch_l += w * (1.0 - pn)
                ch_r += w * pn
        supersaw[s0:s1, 0] += ch_l
        supersaw[s0:s1, 1] += ch_r

    # 4. Crisp Sweeps & Pitch Risers into Verse 1 (16), Drop 1 (36), and Drop 2 (108)
    for drop_bar, sweep_bars in [(16, 4), (36, 4), (108, 6)]:
        s0 = S((drop_bar - sweep_bars) * 4.0)
        s1 = S(drop_bar * 4.0 - 0.85)
        L = s1 - s0
        if L <= 0:
            continue
        noise = rng.standard_normal((L, 2)).astype(np.float32)
        env = np.linspace(0.0, 1.0, L, dtype=np.float32) ** 2.6
        sos = signal.butter(2, [800, 6200], btype="bandpass", fs=SR, output="sos")
        filt = signal.sosfilt(sos, noise, axis=0).astype(np.float32)
        f_sw = np.geomspace(220.0, 1760.0, L)
        sw = (np.sin(2.0 * np.pi * np.cumsum(f_sw) / SR) * 0.07 * env).astype(np.float32)
        risers[s0:s1, 0] += filt[:, 0] * env * 0.12 + sw
        risers[s0:s1, 1] += filt[:, 1] * env * 0.12 + sw

    # Mute cleanly during the two 1-beat razor breaths!
    for ba, bb in BREATHS:
        i0, i1 = S(ba), S(bb)
        sub_bass[i0:i1] *= 0.04
        edm_kick[i0:i1] = 0.0
        supersaw[i0:i1] *= 0.04

    return sub_bass, edm_kick, supersaw, risers, sc_env, edm_kicks_by_bar


# ---- ULTRA-SUBTLE EAR-CANDY --------------------------------------------------------------------
def build_subtle_earcandy():
    out = np.zeros((TOTAL_SAMPLES, 2), dtype=np.float32)
    cues = [
        (16 * 4.0, "Battle catch click.ogg", 0.06, 0.20),
        (35 * 4.0, "Mining ping.ogg",        0.04, 0.22),
        (36 * 4.0, "Glass Shatter Burst.ogg", 0.07, 0.40),
        (68 * 4.0, "Battle catch click.ogg", 0.05, 0.20),
        (107 * 4.0, "Mining ping.ogg",       0.04, 0.22),
        (108 * 4.0, "Glass Shatter Burst.ogg", 0.08, 0.42),
    ]
    sos = signal.butter(3, [1400, 4800], btype="bandpass", fs=SR, output="sos")
    tmp = os.path.join(SCRATCH, "_se_tmp.wav")
    for beat, fname, gain, max_s in cues:
        p = os.path.join(GAME_SE, fname)
        if not os.path.isfile(p):
            continue
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", p, "-ar", str(SR), "-ac", "2", tmp], check=True)
        with wave.open(tmp, "rb") as w:
            raw = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768.0
        st = raw.reshape(-1, 2)[:int(max_s * SR)]
        pk = float(np.max(np.abs(st))) + 1e-6
        st = signal.sosfilt(sos, st / pk, axis=0).astype(np.float32)
        fade = np.linspace(1.0, 0.0, len(st), dtype=np.float32) ** 1.6
        st *= fade[:, None] * gain
        i0 = S(beat)
        i1 = min(TOTAL_SAMPLES, i0 + len(st))
        out[i0:i1] += st[:i1 - i0]
    return out


# ---- STUDIO DSP HELPERS ------------------------------------------------------------------------
def eq_hp(x, freq):
    sos = signal.butter(2, freq, btype="highpass", fs=SR, output="sos")
    return signal.sosfilt(sos, x, axis=0).astype(np.float32)


def eq_lp(x, freq):
    sos = signal.butter(2, freq, btype="lowpass", fs=SR, output="sos")
    return signal.sosfilt(sos, x, axis=0).astype(np.float32)


def eq_shelf_high(x, freq, gain_db):
    lo = eq_lp(x, freq)
    hi = x - lo
    return (lo + hi * (10.0 ** (gain_db / 20.0))).astype(np.float32)


def eq_peak(x, freq, gain_db, Q=1.0):
    A = 10.0 ** (gain_db / 40.0)
    w0 = 2.0 * math.pi * freq / SR
    alpha = math.sin(w0) / (2.0 * Q)
    b0 = 1.0 + alpha * A
    b1 = -2.0 * math.cos(w0)
    b2 = 1.0 - alpha * A
    a0 = 1.0 + alpha / A
    a1 = -2.0 * math.cos(w0)
    a2 = 1.0 - alpha / A
    sos = np.array([[b0 / a0, b1 / a0, b2 / a0, 1.0, a1 / a0, a2 / a0]], dtype=np.float64)
    return signal.sosfilt(sos, x, axis=0).astype(np.float32)


def haas_widen(sig, delay_samples=16, side_boost=1.45):
    """Subtle stereo decorrelation + M/S width without mono phase cancellation."""
    dec = np.stack([sig[:, 0], np.roll(sig[:, 1], delay_samples)], axis=1).astype(np.float32)
    m = 0.5 * (dec[:, 0] + dec[:, 1])
    s = 0.5 * (dec[:, 0] - dec[:, 1]) * side_boost
    return np.stack([m + s, m - s], axis=1).astype(np.float32)


def lush_stereo_reverb(x, wet=0.20, decay_s=1.25):
    ir_len = int(decay_s * SR)
    rng = np.random.default_rng(1555)
    tt = np.arange(ir_len, dtype=np.float32) / SR
    env = np.exp(-tt / (decay_s * 0.28))
    ir_l = rng.standard_normal(ir_len).astype(np.float32) * env
    ir_r = rng.standard_normal(ir_len).astype(np.float32) * env
    sos = signal.butter(2, [260, 4800], btype="bandpass", fs=SR, output="sos")
    ir_l = signal.sosfilt(sos, ir_l).astype(np.float32)
    ir_r = signal.sosfilt(sos, ir_r).astype(np.float32)
    ir_l /= (np.sqrt(np.sum(ir_l ** 2)) + 1e-6)
    ir_r /= (np.sqrt(np.sum(ir_r ** 2)) + 1e-6)
    wl = signal.fftconvolve(x[:, 0], ir_l, mode="full")[:len(x)]
    wr = signal.fftconvolve(x[:, 1], ir_r, mode="full")[:len(x)]
    return (x * (1.0 - wet * 0.30) + np.stack([wl, wr], axis=1) * wet).astype(np.float32)


def soft_bus_glue(x, drive=1.14, ceiling=0.76):
    mono_sq = np.mean(x ** 2, axis=1)
    rms = np.sqrt(uniform_filter1d(mono_sq, size=int(0.06 * SR)) + 1e-10)
    thresh = 0.24
    gain = np.where(rms > thresh, (thresh / rms) ** 0.45, 1.0).astype(np.float32)
    y = x * gain[:, None] * drive
    y = np.tanh(y * 1.06) / math.tanh(1.06)
    pk = np.max(np.abs(y), axis=1)
    pk_env = uniform_filter1d(np.maximum(pk, ceiling), size=int(0.008 * SR))
    lim = np.minimum(1.0, ceiling / (pk_env + 1e-9)).astype(np.float32)
    y = y * lim[:, None]
    return np.clip(y, -ceiling, ceiling).astype(np.float32)


def measure_ebur128(audio_path):
    r = subprocess.run(
        ["ffmpeg", "-nostats", "-i", audio_path, "-af", "ebur128=peak=true:framelog=quiet", "-f", "null", "-"],
        capture_output=True, text=True
    )
    i = re.findall(r"I:\s+(-?[\d.]+)\s+LUFS", r.stderr)
    lra = re.findall(r"LRA:\s+(-?[\d.]+)\s+LU", r.stderr)
    tp = re.findall(r"Peak:\s+(-?[\d.]+)\s+dBFS", r.stderr)
    return float(i[-1]), float(tp[-1]), float(lra[-1])


def decode_stereo_file(path):
    raw = subprocess.run(
        ["ffmpeg", "-v", "error", "-i", path, "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"],
        capture_output=True, check=True,
    ).stdout
    return np.frombuffer(raw, dtype=np.float32).reshape(-1, 2).astype(np.float64)


def segment_spectral_metrics(st, t0, t1):
    """Exact 6-band spectral %, 200-6000Hz spectral flatness, and stereo side/mid ratio."""
    seg = st[int(t0 * SR):min(len(st), int(t1 * SR))]
    mono = 0.5 * (seg[:, 0] + seg[:, 1])
    diff = seg[:, 0] - seg[:, 1]
    freqs, psd = signal.welch(mono, SR, nperseg=4096, noverlap=2048)
    valid = (freqs >= 20) & (freqs <= 20000)
    tot = float(np.sum(psd[valid])) + 1e-18
    bands = [
        ("sub",  20,    90),
        ("bass", 90,   250),
        ("lmid", 250,  800),
        ("mid",  800, 2500),
        ("pres", 2500, 6000),
        ("air",  6000, 20000),
    ]
    pct = {n: round(100.0 * float(np.sum(psd[(freqs >= lo) & (freqs < hi)])) / tot, 2) for n, lo, hi in bands}
    m_flat = (freqs >= 200) & (freqs <= 6000)
    p = psd[m_flat] + 1e-18
    flat_pwr = float(np.exp(np.mean(np.log(p))) / np.mean(p))
    # Stereo side/mid ratio: rms(L - R) / rms(mono) — matches Silver=0.90, v14=0.51 benchmark!
    side_ratio = float(np.sqrt(np.mean(diff ** 2)) / (np.sqrt(np.mean(mono ** 2)) + 1e-12))
    corr = float(np.corrcoef(seg[:, 0], seg[:, 1])[0, 1])
    rms_db = float(20.0 * np.log10(np.sqrt(np.mean(mono ** 2)) + 1e-12))
    return {
        "sub": pct["sub"],
        "bass": pct["bass"],
        "sub_plus_bass": round(pct["sub"] + pct["bass"], 2),
        "lmid": pct["lmid"],
        "mid": pct["mid"],
        "pres": pct["pres"],
        "air": pct["air"],
        "flatness": round(flat_pwr, 3),
        "side_ratio": round(side_ratio, 3),
        "lr_corr": round(corr, 3),
        "rms_dB": round(rms_db, 2),
    }


# ---- MELODIC NON-REPETITION & FORENSIC AUDIT ---------------------------------------------------
def melodic_similarity(mel_a, mel_b):
    """Compute Pitch-Class & 4-Bar Opening Contour cosine similarity (target < 0.55)."""
    def extract_vecs(mel):
        pc = np.zeros(12, dtype=np.float64)
        grid = np.zeros(32, dtype=np.float64)
        pitches = [n[3] for n in mel]
        mean_p = np.mean(pitches) if pitches else 60.0
        for bo, bt, dur, m, _, _ in mel:
            pc[m % 12] += dur
            if bo < 4:
                i0 = int(round((bo * 4.0 + bt) * 2.0))
                i1 = min(32, max(i0 + 1, int(round((bo * 4.0 + bt + dur) * 2.0))))
                grid[i0:i1] = m - mean_p
        return pc, grid

    def cos(u, v):
        nu, nv = np.linalg.norm(u), np.linalg.norm(v)
        if nu < 1e-9 or nv < 1e-9:
            return 0.0
        return float(np.dot(u, v) / (nu * nv))

    pc_a, gr_a = extract_vecs(mel_a)
    pc_b, gr_b = extract_vecs(mel_b)
    sim_pc_raw = cos(pc_a, pc_b)
    sim_pc_cen = cos(pc_a - pc_a.mean(), pc_b - pc_b.mean())
    sim_gr = cos(gr_a, gr_b)
    has_f_c_f = False
    ps = [n[3] for n in mel_b]
    for i in range(len(ps) - 2):
        if ps[i] == N("F5") and ps[i + 1] == N("C6") and ps[i + 2] == N("F6"):
            has_f_c_f = True
    combined = max(0.0, 0.50 * max(0.0, sim_pc_raw) + 0.50 * max(0.0, sim_gr))
    return {
        "pc_raw_cos": round(sim_pc_raw, 3),
        "pc_centered_cos": round(sim_pc_cen, 3),
        "opening_contour_cos": round(sim_gr, 3),
        "combined_pc_contour_sim": round(combined, 3),
        "contains_old_F5_C6_F6": has_f_c_f,
    }


def run_forensic_audit(builders, synth_lead_notes, audit_in, edm_kicks_by_bar, supersaw_audio):
    non_octave_doubles = [(b, g, v, v - g) for b, g, v in audit_in["gtr_violin_pairs"] if (v - g) != 12]

    def check_stem_folds(note_log):
        ns = sorted(note_log, key=lambda x: x[0])
        folds = []
        for i in range(1, len(ns) - 1):
            b0, d0, p0 = ns[i - 1][0], ns[i - 1][1], ns[i - 1][2]
            b1, d1, p1 = ns[i][0], ns[i][1], ns[i][2]
            b2, d2, p2 = ns[i + 1][0], ns[i + 1][1], ns[i + 1][2]
            gap1 = b1 - (b0 + d0)
            gap2 = b2 - (b1 + d1)
            dp1 = p1 - p0
            dp2 = p2 - p1
            if gap1 < 0.75 and gap2 < 0.75 and abs(dp1) >= 10 and abs(dp2) >= 10 and (dp1 * dp2 < 0):
                folds.append((b1, p0, p1, p2))
        return folds

    gtr_folds = check_stem_folds(builders["elec_gtr"].note_log)
    vio_folds = check_stem_folds(builders["violin"].note_log)
    syn_folds = check_stem_folds([(b, d, p, 100) for b, d, p, _, _ in synth_lead_notes])

    kick_mismatches = []
    all_bars = sorted(set(audit_in["drum_kicks_by_bar"].keys()) | set(edm_kicks_by_bar.keys()))
    for bar in all_bars:
        dk = audit_in["drum_kicks_by_bar"].get(bar, [])
        ek = edm_kicks_by_bar.get(bar, [])
        if dk != ek:
            kick_mismatches.append((bar, dk, ek))

    max_consec_16ths = 0
    for nm in ("elec_gtr", "violin", "piano", "strings", "brass", "choir"):
        ns = sorted([x for x in builders[nm].note_log if x[0] >= 36 * 4.0], key=lambda x: x[0])
        run = 0
        for i in range(1, len(ns)):
            dt = ns[i][0] - ns[i - 1][0]
            if 0.05 < dt <= 0.30:
                run += 1
                max_consec_16ths = max(max_consec_16ths, run)
            else:
                run = 0

    d1_s0, d1_s1 = S(36 * 4.0), S(52 * 4.0)
    saw_hi = eq_hp(supersaw_audio[d1_s0:d1_s1], 1800)
    saw_env = np.sqrt(uniform_filter1d(np.mean(saw_hi ** 2, axis=1), size=int(0.012 * SR)) + 1e-12)
    step_dec = SR // 200
    env_d = saw_env[::step_dec]
    env_d = env_d - np.mean(env_d)
    fs_d = SR / step_dec
    freqs_e = np.fft.rfftfreq(len(env_d), d=1.0 / fs_d)
    spec_e = np.abs(np.fft.rfft(env_d)) / (np.sum(np.abs(saw_env[::step_dec])) + 1e-9)
    mask_16th = (freqs_e >= 12.0) & (freqs_e <= 13.4)
    arp_16th_mod_ratio = float(np.max(spec_e[mask_16th])) if np.any(mask_16th) else 0.0

    # Melodic non-repetition audit: Drop 1A vs Verse 1, AND Drop 1B vs Drop 1A!
    sim_v1_d1a = melodic_similarity(MEL_V1, MEL_DROP1A_V15)
    mel_d1b_all = sorted(MEL_DROP1B_STOMP + MEL_DROP1B_CALL + MEL_DROP1B_ANSWER, key=lambda x: (x[0], x[1]))
    sim_d1a_d1b = melodic_similarity(MEL_DROP1A_V15, mel_d1b_all)
    # Rhythmic contrast between Drop 1A (5 kicks/bar, snare 1&3) and Drop 1B opening stomp (3 kicks/bar, half-time snare 2.0)
    kicks_d1a = kick_pattern(36)
    kicks_d1b_stomp = kick_pattern(52)
    kicks_d1b_drive = kick_pattern(56)
    d1b_rhythm_distinct = (kicks_d1b_stomp != kicks_d1a) and (kicks_d1b_drive != kicks_d1a)

    report = {
        "gtr_violin_doubled_notes": len(audit_in["gtr_violin_pairs"]),
        "non_octave_doubles": len(non_octave_doubles),
        "gtr_octave_fold_discontinuities": len(gtr_folds),
        "violin_octave_fold_discontinuities": len(vio_folds),
        "synth_octave_fold_discontinuities": len(syn_folds),
        "kick_pattern_mismatches": len(kick_mismatches),
        "kick_bars_verified": len(all_bars),
        "chord_voicings_checked": audit_in["chord_voicings_checked"],
        "inverted_chord_voicings": audit_in["inverted_voicings"],
        "max_consecutive_16th_melodic_notes_after_045": max_consec_16ths,
        "supersaw_16th_arp_modulation_ratio": round(arp_16th_mod_ratio, 5),
        "melodic_sim_V1_vs_Drop1A": sim_v1_d1a,
        "melodic_sim_Drop1A_vs_Drop1B": sim_d1a_d1b,
        "drop1b_rhythm_distinct_from_drop1a": d1b_rhythm_distinct,
        "all_checks_passed": (
            len(non_octave_doubles) == 0
            and len(gtr_folds) == 0
            and len(vio_folds) == 0
            and len(syn_folds) == 0
            and len(kick_mismatches) == 0
            and audit_in["inverted_voicings"] == 0
            and max_consec_16ths < 8
            and arp_16th_mod_ratio < 0.03
            and sim_v1_d1a["combined_pc_contour_sim"] < 0.55
            and not sim_v1_d1a["contains_old_F5_C6_F6"]
            and sim_d1a_d1b["combined_pc_contour_sim"] < 0.55
            and d1b_rhythm_distinct
        ),
    }
    return report


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


# ---- CRISP SPECTROGRAM + 6-BAND COMPARISON CHART VS GLITCHXCITY SILVER & v14 -------------------
def render_qa_chart(master, lufs_ogg, tp_ogg, lra_ogg, d1a_v15, d1b_v15, d1a_v14, sil_d1, out_path):
    mono = 0.5 * (master[:, 0] + master[:, 1])
    f, tt_s, Z = signal.stft(mono, fs=SR, nperseg=8192, noverlap=6144)
    mag = np.abs(Z)

    def b_db(lo, hi):
        m = (f >= lo) & (f < hi)
        return 10.0 * np.log10(np.mean(mag[m, :] ** 2, axis=0) + 1e-12)

    sub_arr  = b_db(30, 95)
    lmid_arr = b_db(250, 800)
    hi_arr   = b_db(2500, 10000)
    sub_rel  = sub_arr  - np.percentile(sub_arr, 90)
    lmid_rel = lmid_arr - np.percentile(lmid_arr, 90)
    hi_rel   = hi_arr   - np.percentile(hi_arr, 90)

    W, H = 1320, 820
    img = Image.new("RGB", (W, H), (12, 16, 26))
    dr = ImageDraw.Draw(img)

    dr.text(
        (18, 10),
        f"Kestrel Battle Theme v15 HEROIC ANTHEM (190 BPM, Fm -> Gm +2st, {len(mono)/SR:.1f}s) | "
        f"{lufs_ogg:.2f} LUFS | {tp_ogg:.2f} dBTP | LRA {lra_ogg:.1f} LU | "
        f"Drop1A: s+b={d1a_v15['sub_plus_bass']:.1f}% lmid={d1a_v15['lmid']:.1f}% pres={d1a_v15['pres']:.1f}% flat={d1a_v15['flatness']:.3f} side={d1a_v15['side_ratio']:.2f}",
        fill=(255, 226, 132),
    )

    spec_db = 20.0 * np.log10(mag[:360, :] + 1e-6)
    spec_norm = np.clip((spec_db + 55.0) / 55.0, 0.0, 1.0)
    spec_im = Image.fromarray((spec_norm[::-1] * 255).astype(np.uint8)).resize((W - 36, 225), Image.BILINEAR)
    arr = np.array(spec_im, dtype=np.float32) / 255.0
    rgb = np.stack([
        np.clip(arr * 1.9, 0, 1) * 255,
        np.clip((arr - 0.35) * 1.7, 0, 1) * 240,
        np.clip(np.sin(arr * math.pi) * 0.9 + (arr > 0.8) * 0.6, 0, 1) * 255,
    ], axis=2).astype(np.uint8)
    img.paste(Image.fromarray(rgb), (18, 36))

    y_base, gh = 446, 152
    dr.rectangle([18, y_base - gh, W - 18, y_base], fill=(20, 25, 38), outline=(70, 82, 110))
    dr.text(
        (18, y_base - gh - 16),
        "Dynamic Arc: Cyan=Sub(30-95Hz) | Gold=Low-Mid Body(250-800Hz) | Pink=Presence/Air(2.5-10kHz)",
        fill=(185, 215, 245),
    )

    def plot_curve(vals, col):
        v_norm = np.clip((vals + 24.0) / 26.0, 0.0, 1.0)
        pts = [
            (18 + int(i / max(1, len(v_norm) - 1) * (W - 36)), y_base - int(v_norm[i] * (gh - 12)) - 6)
            for i in range(0, len(v_norm), max(1, len(v_norm) // 360))
        ]
        dr.line(pts, fill=col, width=2)

    plot_curve(uniform_filter1d(sub_rel, 15), (72, 220, 255))
    plot_curve(uniform_filter1d(lmid_rel, 15), (255, 212, 92))
    plot_curve(uniform_filter1d(hi_rel, 15), (242, 112, 225))

    for bar, lbl in [
        (0, "Intro"), (16, "V1/LOOP"), (28, "PreLow"), (36, "DROP1A"), (52, "DROP1B"),
        (68, "V2 Funk"), (88, "Bridge"), (100, "Build2"), (108, "DROP2A Gm"), (124, "DROP2B"), (140, "Turn"),
    ]:
        xx = 18 + int((bar / float(LOOP_END_BAR)) * (W - 36))
        dr.line([(xx, 36), (xx, y_base)], fill=(215, 225, 240), width=1)
        dr.text((xx + 3, y_base + 5), lbl, fill=(210, 228, 255))

    py0, py1 = 500, 775
    dr.rectangle([18, py0 - 20, W - 18, py1 + 28], fill=(18, 22, 34), outline=(70, 82, 110))
    dr.text(
        (28, py0 - 15),
        "6-Band Spectral Power (%) & Stereo/Tonality Comparison:  "
        "[RED=v14 Drop1A (old)]  [GOLD=Silver Drop1 (Ref)]  [CYAN=v15 Drop1A]  [GREEN=v15 Drop1B]",
        fill=(220, 232, 250),
    )

    series = [
        ("v14 Drop1A", d1a_v14, (235, 86, 86)),
        ("Silver Ref", sil_d1,  (250, 206, 84)),
        ("v15 Drop1A", d1a_v15, (68, 216, 255)),
        ("v15 Drop1B", d1b_v15, (92, 235, 148)),
    ]
    cols = [
        ("Sub\n20-90",    lambda d: d["sub"],           55.0, "%"),
        ("Bass\n90-250",  lambda d: d["bass"],          55.0, "%"),
        ("LowMid\n250-800", lambda d: d["lmid"],        55.0, "%"),
        ("Mid\n800-2.5k", lambda d: d["mid"],           55.0, "%"),
        ("Pres\n2.5k-6k", lambda d: d["pres"],          55.0, "%"),
        ("Air\n6k-20k",   lambda d: d["air"],           55.0, "%"),
        ("Flatness\n(<=0.30)", lambda d: d["flatness"]*100, 55.0, "x"),
        ("StereoSide\n(>=0.78)", lambda d: d["side_ratio"]*50, 55.0, "s"),
    ]
    gx0, gx1 = 54, W - 36
    gy0, gy1 = py0 + 24, py1 - 14
    gh_bar = gy1 - gy0
    for pct_line in (10, 20, 30, 40, 50):
        yy = gy1 - int((pct_line / 55.0) * gh_bar)
        dr.line([(gx0, yy), (gx1, yy)], fill=(42, 48, 66), width=1)
        dr.text((24, yy - 6), f"{pct_line}%", fill=(140, 155, 180))

    grp_w = (gx1 - gx0) / len(cols)
    bar_w = int(grp_w * 0.18)
    for ci, (lbl, fn, vmax, unit) in enumerate(cols):
        cx0 = gx0 + int(ci * grp_w) + 12
        for si, (sname, sdict, scol) in enumerate(series):
            val = fn(sdict)
            bh = int(np.clip(val / vmax, 0.0, 1.0) * gh_bar)
            bx0 = cx0 + si * (bar_w + 4)
            dr.rectangle([bx0, gy1 - bh, bx0 + bar_w, gy1], fill=scol)
            if unit == "%":
                txt = f"{val:.0f}"
            elif unit == "x":
                txt = f".{int(round(sdict['flatness']*100)):02d}"
            else:
                txt = f"{sdict['side_ratio']:.2f}"
            dr.text((bx0 - 1, max(gy0 - 12, gy1 - bh - 13)), txt, fill=scol)
        for li, line in enumerate(lbl.split("\n")):
            dr.text((cx0 + 4, gy1 + 4 + li * 13), line, fill=(215, 225, 240))

    img.save(out_path)
    shutil.copyfile(out_path, os.path.join(PREV_DIR, "kestrel_v15_spectral_qa.png"))


def main():
    print("[v15] Building all 11 MIDI stems + Custom Warm Stereo Pokémon Synth Lead (190 BPM, Fm -> Gm +2st)...")
    midi_specs, builders, synth_lead_notes, supersaw_voicings, audit_in = build_all_midis()

    print("[v15] Rendering all 11 FluidSynth stems in parallel (MuseScore_General_Full)...")
    stems = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:
        futs = {ex.submit(render_sf, mp, wp, sf, g): name for name, mp, wp, sf, g in midi_specs}
        for fut in concurrent.futures.as_completed(futs):
            nm = futs[fut]
            stems[nm] = fut.result()
            print(f"  rendered stem: {nm:10s} peak={np.max(np.abs(stems[nm])):.3f}")

    print("[v15] Synthesizing Custom Warm Stereo Pokémon Synth Lead & Hybrid EDM layers...")
    synth_lead = synthesize_pokemon_lead(synth_lead_notes)
    sub_bass, edm_kick, supersaw, risers, sc_env, edm_kicks_by_bar = build_hybrid_edm_layers(supersaw_voicings)
    earcandy = build_subtle_earcandy()

    print("[v15] Running automated forensic & melodic non-repetition audit...")
    audit = run_forensic_audit(builders, synth_lead_notes, audit_in, edm_kicks_by_bar, supersaw)
    print(json.dumps(audit, indent=2))
    assert audit["all_checks_passed"], f"FORENSIC / NON-REPETITION AUDIT FAILED: {audit}"

    # --- SECTIONAL DYNAMIC ENVELOPE (TRUE HIGHS & LOWS -> LRA >= 7.0 LU!) ---
    sec_gain = np.ones(TOTAL_SAMPLES, dtype=np.float32)
    sec_gain[:S(16 * 4)] = 0.62                  # Intro: atmospheric & poised
    sec_gain[S(16 * 4):S(28 * 4)] = 0.84         # Verse 1: crisp rival drive
    sec_gain[S(28 * 4):S(36 * 4)] = 0.68         # Pre-Drop Pullback: emotional breath
    sec_gain[S(36 * 4):S(68 * 4)] = 1.02         # Drop 1A + 1B: FULL HEROIC ANTHEM!
    sec_gain[S(68 * 4):S(88 * 4)] = 0.72         # Verse 2 Funk Pocket: stripped-down bounce!
    sec_gain[S(88 * 4):S(100 * 4)] = 0.56        # Emotional Bridge: tender Kestrel memory!
    sec_gain[S(100 * 4):S(108 * 4)] = np.linspace(0.66, 0.98, S(108 * 4) - S(100 * 4), dtype=np.float32)
    sec_gain[S(108 * 4):S(140 * 4)] = 1.06       # Drop 2A + 2B Gm Climax: PEAK!
    sec_gain[S(140 * 4):S(152 * 4)] = 0.94       # Turnaround -> Verse 1
    sec_gain = uniform_filter1d(sec_gain, size=int(0.25 * SR))

    def stereo_pan(sig, pan):
        m = 0.5 * (sig[:, 0] + sig[:, 1])
        gl = math.cos((pan + 1.0) * math.pi * 0.25)
        gr = math.sin((pan + 1.0) * math.pi * 0.25)
        return np.stack([m * gl, m * gr], axis=1).astype(np.float32)

    def stereo_widen(sig, side_boost=1.45):
        m = 0.5 * (sig[:, 0] + sig[:, 1])
        s = 0.5 * (sig[:, 0] - sig[:, 1]) * side_boost
        return np.stack([m + s, m - s], axis=1).astype(np.float32)

    # --- GLITCHXCITY-CALIBRATED STUDIO MIX (MATCHING SILVER: s+b~60-64%, lmid~20-24%, pres~2.6-3.4%, flat~0.20, side~0.92, corr>+0.50!) ---
    # 1. Drums: Crisp punchy rock kit + clean natural cymbal sparkle (+2.6 dB > 5.8kHz, controlled sub-kick!)
    drums_sf = eq_hp(stems["drums"], 44)
    drums_sf = eq_shelf_high(drums_sf, 5800, +2.6) * 0.96
    drums_bus = stereo_widen(drums_sf, 1.65) + edm_kick * 0.34

    # 2. Sub + Bass bus: Tight chest-thumping mono sub + punchy bass (s+b ~ 60-64%, ZERO 80% flood!)
    bass_sf = eq_hp(eq_lp(stems["bass"], 1600), 62)
    bass_bus = (sub_bass * 0.25 + bass_sf * 0.52) * sc_env[:, None]

    # 3. Warm Rhythm Guitars L/R: Hard-panned wide (-0.92 / +0.92) for crisp positive-phase stereo width!
    rhy_l_eq = eq_lp(eq_hp(stems["rhy_l"], 190), 5000)
    rhy_r_eq = eq_lp(eq_hp(stems["rhy_r"], 190), 5000)
    rhy_bus = (stereo_pan(rhy_l_eq, -0.92) + stereo_pan(rhy_r_eq, +0.92)) * 0.68 * (0.68 + 0.32 * sc_env[:, None])

    # 4. Lead Bus: Silky Wide Pokémon Synth Lead + Bright Piano Octaves & Chords + Expressive Violin!
    syn_eq = eq_shelf_high(eq_lp(eq_hp(synth_lead, 190), 11500), 3800, +2.4)
    vio_eq = eq_shelf_high(eq_lp(eq_hp(stems["violin"], 240), 12000), 4600, +2.8)
    pno_eq = eq_shelf_high(eq_lp(eq_hp(stems["piano"], 130), 11000), 4800, +2.2)
    egtr_eq = eq_lp(eq_hp(stems["elec_gtr"], 190), 5600)

    # Natural wide stereo placement (zero comb-filter phase collapse -> warm positive L-R correlation!)
    lead_raw = (
        stereo_widen(syn_eq, 1.65) * 1.14 +
        stereo_widen(pno_eq, 1.95) * 0.90 +
        stereo_pan(vio_eq, +0.52) * 1.02 +
        stereo_pan(egtr_eq, -0.54) * 0.92
    )
    lead_bus = lush_stereo_reverb(lead_raw, wet=0.22, decay_s=1.18)

    # 5. Lush Wide Harmonic Body Bus (Supersaw + Strings + Brass + Choir -> Silver's 21% Low-Mid & 0.90 Width!)
    strings_eq = eq_lp(eq_hp(stems["strings"], 200), 6200)
    choir_eq   = eq_lp(eq_hp(stems["choir"], 240), 5800)
    brass_eq   = eq_shelf_high(eq_lp(eq_hp(stems["brass"], 200), 6800), 3800, +1.6)
    saw_eq     = eq_lp(eq_hp(supersaw, 200), 6200)
    saw_wide   = np.stack([saw_eq[:, 0], np.roll(saw_eq[:, 1], 8)], axis=1).astype(np.float32)

    pad_raw = (
        stereo_widen(strings_eq, 1.95) * 0.74 +
        stereo_widen(choir_eq,   1.90) * 0.64 +
        stereo_widen(brass_eq,   1.80) * 0.88 +
        stereo_widen(saw_wide,   2.05) * 0.96
    )
    pad_bus = lush_stereo_reverb(pad_raw, wet=0.28, decay_s=1.35) * (0.56 + 0.44 * sc_env[:, None])

    timp_bus = stereo_widen(eq_lp(eq_hp(stems["timp"], 52), 1800), 1.35) * 0.64

    # Sum all buses + apply sectional dynamic arc so LRA breathes naturally (>= 7.0 LU!)
    mix = (drums_bus + bass_bus + rhy_bus + lead_bus + pad_bus + timp_bus + risers * 0.85 + earcandy) * sec_gain[:, None]

    # Clean razor breaths right before Drop 1 (bar 36) & Drop 2 (bar 108)
    for ba, bb in BREATHS:
        i0, i1 = S(ba), S(bb)
        fade_in = min(int(0.06 * SR), i1 - i0)
        mix[i0:i0 + fade_in] *= np.linspace(1.0, 0.10, fade_in, dtype=np.float32)[:, None]
        mix[i0 + fade_in:i1] *= 0.10

    # --- SEAMLESS LOOP TAIL FOLD ---
    loop_s = S(LOOP_START_BAR * 4)
    loop_e = S(LOOP_END_BAR * 4)
    tail_len = min(TOTAL_SAMPLES - loop_e, S(TAIL_BARS * 4))
    final = mix[:loop_e].copy()
    if tail_len > 0:
        fade_tail = np.linspace(1.0, 0.0, tail_len, dtype=np.float32) ** 1.8
        final[loop_s:loop_s + tail_len] += mix[loop_e:loop_e + tail_len] * fade_tail[:, None]

    # --- MASTERING (Pre-level so bus glue NEVER crushes LRA; exact -13.5 LUFS, <= -2.0 dBTP!) ---
    cur_rms = float(np.sqrt(np.mean(final ** 2)) + 1e-9)
    final = final * (0.145 / cur_rms)  # Places mix gently into bus-glue sweet spot (~-16.8 dBFS RMS)!
    master = soft_bus_glue(final, drive=1.08, ceiling=0.76)

    pre_wav = os.path.join(SCRATCH, f"{BASE}_v15_pre.wav")
    pcm = np.clip(master * 32767.0, -32768, 32767).astype(np.int16)
    with wave.open(pre_wav, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
    lufs0, tp0, lra0 = measure_ebur128(pre_wav)
    delta_db = max(-18.0, min(18.0, -13.50 - lufs0))
    master = master * (10.0 ** (delta_db / 20.0))

    # Strict lookahead ceiling at 0.762 (-2.36 dBFS -> strictly <= -2.0 dBTP post-Vorbis!)
    ceil_lin = 0.762
    def finalize_and_encode(sig):
        pk = np.max(np.abs(sig), axis=1)
        pk_env = uniform_filter1d(np.maximum(pk, ceil_lin), size=int(0.008 * SR))
        s_lim = np.clip(sig * np.minimum(1.0, ceil_lin / (pk_env + 1e-9))[:, None], -ceil_lin, ceil_lin).astype(np.float32)
        xf = int(0.015 * SR)
        w_out = np.linspace(1.0, 0.0, xf, dtype=np.float32)[:, None]
        w_in  = np.linspace(0.0, 1.0, xf, dtype=np.float32)[:, None]
        s_lim[loop_e - xf:loop_e] = s_lim[loop_e - xf:loop_e] * w_out + s_lim[loop_s][None, :] * w_in
        s_diff = float(np.max(np.abs(s_lim[loop_e - 1] - s_lim[loop_s])))

        mw = os.path.join(SCRATCH, f"{BASE}_v15_master.wav")
        pcm_o = np.clip(s_lim * 32767.0, -32768, 32767).astype(np.int16)
        with wave.open(mw, "wb") as w:
            w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm_o.tobytes())

        ll = loop_e - loop_s
        ogg = os.path.join(SCRATCH, f"{BASE}.ogg")
        subprocess.run([
            "ffmpeg", "-y", "-v", "error", "-i", mw,
            "-c:a", "libvorbis", "-q:a", "6", "-ar", str(SR), "-ac", "2",
            "-metadata", f"TITLE={TITLE}",
            "-metadata", "ARTIST=Pokémon Prismfall Original OST",
            "-metadata", f"LOOPSTART={loop_s}",
            "-metadata", f"LOOPLENGTH={ll}",
            ogg
        ], check=True)
        return s_lim, s_diff, mw, ogg, ll

    master, seam_diff, master_wav, out_ogg, loop_len = finalize_and_encode(master)
    lufs_wav, tp_wav, lra_wav = measure_ebur128(master_wav)
    lufs_ogg, tp_ogg, lra_ogg = measure_ebur128(out_ogg)
    # One exact refinement pass if post-Vorbis LUFS deviates > 0.15 dB from -13.50!
    if abs(lufs_ogg - (-13.50)) > 0.15:
        master = master * (10.0 ** ((-13.50 - lufs_ogg) / 20.0))
        master, seam_diff, master_wav, out_ogg, loop_len = finalize_and_encode(master)
        lufs_wav, tp_wav, lra_wav = measure_ebur128(master_wav)
        lufs_ogg, tp_ogg, lra_ogg = measure_ebur128(out_ogg)

    probe = json.loads(subprocess.run(
        ["ffprobe", "-v", "quiet", "-print_format", "json", "-show_format", "-show_streams", out_ogg],
        capture_output=True, text=True, check=True
    ).stdout)
    stags = probe["streams"][0].get("tags", {})
    assert int(stags["LOOPSTART"]) == loop_s and int(stags["LOOPLENGTH"]) == loop_len

    # Decode post-Vorbis OGG to measure TRUE final spectral & stereo QA metrics!
    v15_dec = decode_stereo_file(out_ogg)
    d1a_v15 = segment_spectral_metrics(v15_dec, 46.0, 66.0)
    d1b_v15 = segment_spectral_metrics(v15_dec, 66.0, 86.0)
    v2_v15  = segment_spectral_metrics(v15_dec, 86.0, 111.0)
    br_v15  = segment_spectral_metrics(v15_dec, 111.5, 126.0)
    d2_v15  = segment_spectral_metrics(v15_dec, 136.5, 165.0)
    full_v15 = segment_spectral_metrics(v15_dec, 0.0, len(v15_dec) / SR)

    # Compare directly against GlitchxCity Silver & v14!
    sil_dec = decode_stereo_file(SILVER_REF)
    sil_d1 = segment_spectral_metrics(sil_dec, 45.0, 75.0)
    if os.path.isfile(V14_REF):
        v14_dec = decode_stereo_file(V14_REF)
        d1a_v14 = segment_spectral_metrics(v14_dec, 46.0, 66.0)
    else:
        d1a_v14 = {"sub": 47.2, "bass": 32.8, "sub_plus_bass": 80.0, "lmid": 5.0, "mid": 5.9, "pres": 6.1, "air": 3.0, "flatness": 0.414, "side_ratio": 0.51}

    # Generate QA spectral comparison chart!
    render_qa_chart(master, lufs_ogg, tp_ogg, lra_ogg, d1a_v15, d1b_v15, d1a_v14, sil_d1, QA_PNG)

    print("\n=== SPECTRAL COMPARISON (v14 vs v15 vs GlitchxCity Silver) ===")
    for lbl, d in [
        ("v14 Drop1A [46-66s]",    d1a_v14),
        ("Silver Drop1 [45-75s]",  sil_d1),
        ("v15 Drop1A [46-66s]",    d1a_v15),
        ("v15 Drop1B [66-86s]",    d1b_v15),
        ("v15 Verse2 [86-111s]",   v2_v15),
        ("v15 Bridge [111-126s]",  br_v15),
        ("v15 Drop2  [136-165s]",  d2_v15),
    ]:
        print(
            f"  {lbl:24s}: sub={d['sub']:4.1f}% bass={d['bass']:4.1f}% (s+b={d['sub_plus_bass']:4.1f}%) | "
            f"lmid={d['lmid']:4.1f}% mid={d['mid']:4.1f}% pres={d['pres']:4.1f}% air={d['air']:4.1f}% | "
            f"flat={d['flatness']:.3f} | side={d['side_ratio']:.2f} | corr={d.get('lr_corr', 0):+.2f}"
        )

    # Check ALL MANDATORY HARD GATES!
    gate_errors = []
    if not (-13.8 <= lufs_ogg <= -13.2):
        gate_errors.append(f"LUFS out of [-13.8, -13.2]: {lufs_ogg}")
    if tp_ogg > -2.0:
        gate_errors.append(f"True Peak > -2.0 dBTP: {tp_ogg}")
    if lra_ogg < 6.5:
        gate_errors.append(f"LRA < 6.5 LU: {lra_ogg}")
    if seam_diff != 0.0:
        gate_errors.append(f"seam_diff != 0.0: {seam_diff}")
    for nm, dm in [("Drop1A", d1a_v15), ("Drop1B", d1b_v15)]:
        if dm["sub_plus_bass"] > 68.0:
            gate_errors.append(f"{nm} sub+bass > 68%: {dm['sub_plus_bass']}%")
        if dm["lmid"] < 15.0:
            gate_errors.append(f"{nm} lmid < 15%: {dm['lmid']}%")
        if dm["pres"] > 4.5:
            gate_errors.append(f"{nm} pres > 4.5%: {dm['pres']}%")
        if dm["flatness"] > 0.30:
            gate_errors.append(f"{nm} flatness > 0.30: {dm['flatness']}")
        if dm["side_ratio"] < 0.78:
            gate_errors.append(f"{nm} side_ratio < 0.78: {dm['side_ratio']}")

    if gate_errors:
        print("\n!!! HARD GATE FAILURES !!!")
        for e in gate_errors:
            print("  -", e)
        raise SystemExit(1)

    # Install independent copies (nlink == 1, SHA-256 identical) to BOTH Repo & Engine!
    installed_paths = []
    for dst_dir in (REPO_BGM, GAME_BGM):
        os.makedirs(dst_dir, exist_ok=True)
        dst = os.path.join(dst_dir, f"{BASE}.ogg")
        if os.path.exists(dst):
            os.unlink(dst)
        shutil.copyfile(out_ogg, dst)
        installed_paths.append(dst)

    sha_repo = sha256_file(installed_paths[0])
    sha_game = sha256_file(installed_paths[1])
    assert sha_repo == sha_game

    # Export v15 Audition MP3s to M/previews/!
    full_mp3   = os.path.join(PREV_DIR, "kestrel_theme_v15_full.mp3")
    drop1_mp3  = os.path.join(PREV_DIR, "kestrel_theme_v15_drop1_034_110.mp3")
    d1b_v2_mp3 = os.path.join(PREV_DIR, "kestrel_theme_v15_drop1b_v2.mp3")
    br_d2_mp3  = os.path.join(PREV_DIR, "kestrel_theme_v15_bridge_drop2.mp3")
    wrap_mp3   = os.path.join(PREV_DIR, "kestrel_theme_v15_wrap18s.mp3")

    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", master_wav, "-b:a", "192k", full_mp3], check=True)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", "34", "-t", "36", "-i", master_wav, "-b:a", "192k", drop1_mp3], check=True)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", "66", "-t", "42", "-i", master_wav, "-b:a", "192k", d1b_v2_mp3], check=True)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", "110", "-t", "62", "-i", master_wav, "-b:a", "192k", br_d2_mp3], check=True)

    w9 = int(9.0 * SR)
    wrap_sig = np.concatenate([master[loop_e - w9:loop_e], master[loop_s:loop_s + w9]], axis=0)
    wrap_wav = os.path.join(SCRATCH, "v15_wrap18s.wav")
    with wave.open(wrap_wav, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(np.clip(wrap_sig * 32767.0, -32768, 32767).astype(np.int16).tobytes())
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", wrap_wav, "-b:a", "192k", wrap_mp3], check=True)

    metrics = {
        "version": "v15_anthem",
        "bpm": BPM,
        "key": "F minor -> G minor (+2st)",
        "duration_s": round(len(v15_dec) / SR, 2),
        "loopstart": loop_s,
        "looplength": loop_len,
        "loop_body_s": round(loop_len / SR, 2),
        "lufs": round(lufs_ogg, 2),
        "lufs_wav": round(lufs_wav, 2),
        "true_peak_dBTP": round(tp_ogg, 2),
        "true_peak_wav_dBTP": round(tp_wav, 2),
        "lra_LU": round(lra_ogg, 2),
        "seam_diff": round(seam_diff, 5),
        "sha256": sha_repo,
        "ffprobe_tags": stags,
        "forensic_audit": audit,
        "spectral": {
            "v14_Drop1A": d1a_v14,
            "Silver_Drop1": sil_d1,
            "v15_Drop1A": d1a_v15,
            "v15_Drop1B": d1b_v15,
            "v15_Verse2": v2_v15,
            "v15_Bridge": br_v15,
            "v15_Drop2": d2_v15,
            "v15_Full": full_v15,
        },
        "qa_chart": QA_PNG,
    }
    with open(os.path.join(SCRATCH, "v15_metrics.json"), "w", encoding="utf-8") as f_out:
        json.dump(metrics, f_out, indent=2)
    print("\n=== KESTREL THEME v15 HEROIC ANTHEM METRICS ===")
    print(json.dumps(metrics, indent=2))
    print("ALL v15 HARD SPECTRAL, MELODIC & FORENSIC GATES PASSED!")


if __name__ == "__main__":
    main()
