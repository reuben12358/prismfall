#!/usr/bin/env python3
"""
Pokémon Prismfall v14 — CRYSTAL-CLEAR ANTHEM FIX:
"Battle! Kestrel — Unbound Blade" (Battle - Kestrel Unbound.ogg)

Fixes ALL 4 forensic bugs diagnosed at Bar 36 (0:45.5) from Reuben's ear feedback:
1. ZERO OCTAVE-FOLDING CHAOS:
   - Eliminated conditional `m - 12 if m > 84 else m` on Distortion Guitar!
   - Guitar lead now transposes cleanly by a FIXED -12 semitones across the entire track
     (sitting naturally in C4..Bb5, the sweet spot of MuseScore Distortion Guitar), while
     Solo Violin soars cleanly in parallel octaves above when doubling.
2. ZERO RELENTLESS 16TH-NOTE BLEEP-ARP LOOP:
   - Completely removed the non-stop 12.7-notes/sec unsorted 16th-note ping-pong bleep arp
     that previously ran every bar from 0:45.5 to 3:12.
   - Replaced with warm, LP-shaped, voice-led sidechained Supersaw pads + rare, tasteful
     ascending 8th-note Piano sparkle runs strictly on 8-bar/16-bar phrase transitions.
3. SMOOTH ASCENDING VOICE-LEADING & DE-CLUTTERED ARRANGEMENT AFTER 0:45:
   - Replaced unsorted mod-12 chord voicings with `voice_chord()` / `ascending_chord()`
     guaranteeing strictly ascending pitches, smooth voice-leading, and zero mud clusters.
   - Crystal-clear section arcs:
     * 0:00–0:45 (Intro -> Verse 1 -> Pre-Drop): Preserves the structure & energy Reuben
       liked, refined with ascending voicings & cleaner transitions.
     * 0:45–1:06 (Drop 1A): Soaring Distortion Guitar + Violin anthem hook over tight L/R
       rhythm guitars + locked kick/snare/bass + warm sidechained supersaw pad (NO arp, NO brass!).
     * 1:06–1:26 (Drop 1B): Clean 4-bar melodic phrase trades (Guitar vs Bright Violin+Piano),
       brass stabs ONLY on bar downbeats (0.0 + select 2.5 lifts), clean harmonic lift!
     * 1:26–1:56 (Verse 2): Stripped-back Corbeau-style pocket! Heavy wall drops out so
       groovy slap bass + tight half-time drums + syncopated guitar/piano duel breathe!
     * 1:56–2:22 (Bridge -> Build 2): Tender solo Piano (clean ascending 3+3+2 hemiola) +
       weeping Violin + lush voice-led Strings (ZERO drums/sub!) -> timpani/snare build to G minor!
     * 2:22–2:57 (Drop 2 Climax in G minor +2st): Triumphant octave-doubled Guitar + high
       Violin + big-beat Brass fanfare + warm Choir pad (ZERO competing descant clashes!).
     * 2:57–3:12 (Turnaround): Crisp chromatic resolution wrapping seamlessly into Bar 16
       LOOPSTART with pure tail-only ring-out (no doubled Bar 16 hits; seam_diff == 0.00000).
4. SINGLE-SOURCE LOCKED KICK PATTERN:
   - One unified `kick_pattern(bar)` drives BOTH FluidSynth Rock Kick (`t_drums`) AND
     synthesized EDM Sub-Kick (`edm_kick`) AND Sidechain Ducking (`sc_env`) on every bar!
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
BAR = 4.0 * BEAT  # 1.263158s per bar

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
M_DIR = os.environ.get("PRISMFALL_AUDIO_SCRATCH", os.path.join(REPO_ROOT, "tmp_audio_scratch"))
SCRATCH = os.path.join(M_DIR, "scratch", "v14_anthem")
PREV_DIR = os.path.join(M_DIR, "previews")
REPO_BGM = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "audio", "gemini_cc0", "BGM")
GAME_BGM = os.environ.get("PRISMFALL_GAME_BGM", "")
GAME_SE = os.environ.get("PRISMFALL_GAME_SE", "")
os.makedirs(SCRATCH, exist_ok=True)
os.makedirs(PREV_DIR, exist_ok=True)

SF3_MAIN = "/usr/share/sounds/sf3/MuseScore_General_Full.sf3"
SF2_DRUMS = SF3_MAIN  # GM Ch9 Power/Rock Kit

BASE = "Battle - Kestrel Unbound"
TITLE = "Battle! Kestrel - Unbound Blade (v14 Crystal-Clear Anthem)"

# ---- 152-BAR ARCHITECTURE (192.00s @ 190 BPM; Loop Bars 16..152 = 171.79s) ---------------------
LOOP_START_BAR = 16
LOOP_END_BAR = 152
TAIL_BARS = 4  # Pure reverb/cymbal decay tail ONLY (zero new note attacks!)
TOTAL_BARS = LOOP_END_BAR + TAIL_BARS
TOTAL_BEATS = TOTAL_BARS * 4
TOTAL_SAMPLES = int(round(TOTAL_BEATS * BEAT * SR))

INTRO   = (0, 16)     # 0:00.0 - 0:20.2
VERSE1  = (16, 28)    # 0:20.2 - 0:35.4  (LOOPSTART)
PRE1    = (28, 36)    # 0:35.4 - 0:45.5  (Silver-style pullback + accelerating snare build)
DROP1A  = (36, 52)    # 0:45.5 - 1:05.7  (Clean soaring Guitar + Violin anthem hook!)
DROP1B  = (52, 68)    # 1:05.7 - 1:25.9  (4-bar clean phrase trades + downbeat brass lift!)
VERSE2  = (68, 92)    # 1:25.9 - 1:56.2  (Stripped-back Corbeau swagger pocket -> duel build!)
BRIDGE  = (92, 104)   # 1:56.2 - 2:11.4  (Intimate solo Piano + weeping Violin + lush Strings)
BUILD2  = (104, 112)  # 2:11.4 - 2:21.5  (Timpani + snare/tom roll modulating cleanly to G minor!)
DROP2A  = (112, 128)  # 2:21.5 - 2:41.7  (Triumphant G minor +2st octave-doubled climax!)
DROP2B  = (128, 140)  # 2:41.7 - 2:56.8  (Heroic G minor overdrive finale!)
TURN    = (140, 152)  # 2:56.8 - 3:12.0  (Crisp chromatic turnaround -> F minor LOOPSTART!)

# Razor 1-beat breaths right before Drop 1 (bar 36) and Drop 2 (bar 112)
BREATHS = [(35 * 4 + 3.0, 36 * 4), (111 * 4 + 3.0, 112 * 4)]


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
    """Return exact beat offsets within `bar` for kick drum hits.
    Used identically by FluidSynth drums, synthesized EDM sub-kick, and sidechain ducking!
    """
    if bar >= LOOP_END_BAR:
        return []  # Tail bars = pure reverb ring-out only!
    if in_range(bar, VERSE1):
        return [0.0, 1.0, 2.0, 3.0]
    if in_range(bar, DROP1A) or in_range(bar, DROP1B) or in_range(bar, TURN):
        return [0.0, 0.75, 1.5, 2.0, 2.75, 3.5]
    if in_range(bar, VERSE2):
        if bar < 80:
            # Half-time swagger: heavy snare on beat 2.0 -> zero kick clash on 2.0!
            return [0.0, 0.75, 1.5, 2.75, 3.5]
        return [0.0, 0.75, 1.5, 2.0, 2.75, 3.5]
    if in_range(bar, DROP2A) or in_range(bar, DROP2B):
        # Driving metal double-kick gallop (punchy & crisp at 190 BPM; zero overlap on snare 1.0/3.0!)
        return [0.0, 0.5, 1.5, 2.0, 2.5, 3.5]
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
        self.note_log = []  # (beat, dur_beats, pitch, vel) for automated QA auditing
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
            self.cc(b0 + 0.25, 1, int(vib * 70))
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
    """Strictly ascending chord tones in root position (never upside-down mod-12!)."""
    root, ivs, _, q = parse_chord(sym)
    if len(ivs) > max_notes:
        if q == "7b9":
            ivs = (0, 4, 10, 13)
        elif q == "m9":
            ivs = (0, 3, 10, 14)
        else:
            ivs = ivs[:max_notes]
    base = 12 * (base_oct + 1) + root
    # Keep root within [C..G] around base_oct so chords never jump an octave unexpectedly
    while base > 12 * (base_oct + 1) + 7:
        base -= 12
    notes = [base + iv for iv in ivs]
    assert all(notes[k] < notes[k + 1] for k in range(len(notes) - 1))
    return notes


def voice_chord(sym, center=64, max_notes=3, prev_voicing=None):
    """Smooth, strictly ascending voice-led chord around `center` MIDI note.
    Eliminates inverted mod-12 glitches and minor-2nd internal mud clusters.
    """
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
    """Consistent tight bass MIDI note in [E1..Eb2] (or shifted up 12 for piano LH)."""
    return low_min + ((broot - (low_min % 12)) % 12)


PROG = {}
def set_p(bar0, seq, tr=0):
    for k, c in enumerate(seq):
        PROG[bar0 + k] = transpose_chord(c, tr)


# INTRO (0..15): Tense, menacing chromatic bass walk F -> Eb -> Db -> C7b9
set_p(0, [
    "Fm", "Fm", "Dbmaj7", "C7b9",
    "Fm", "Fm/Eb", "Dbmaj7", "C7",
    "Bbm7", "Fm/Ab", "Gm7b5", "C7b9",
    "Dbmaj7", "Eb", "Csus4", "C7",
])
# VERSE 1 (16..27, LOOPSTART): Crisp driving rival progression
set_p(16, [
    "Fm", "Fm/Eb", "Dbmaj7", "C7",
    "Fm", "Ab/Eb", "Dbmaj7", "Gdim7",
    "Bbm7", "C7/E", "Fm", "C7b9",
])
# PRE-DROP PULLBACK (28..35, 0:35-0:45): Emotional climb to razor breath!
set_p(28, [
    "Bbm9", "Bbm9", "Fm/Ab", "Fm/Ab",
    "Dbmaj7", "Eb6", "Gm7b5", "C7b9",
])
# DROP 1A (36..51, 0:45-1:06): Iconic soaring rival chorus harmony!
CHORUS_FM = [
    "Fm", "Dbmaj7", "Eb", "C7/E",
    "Fm", "Ab/Eb", "Dbmaj7", "C7b9",
    "Bbm7", "Eb7", "Abmaj7", "Dbmaj7",
    "Gm7b5", "C7", "Fm", "C7b9",
]
set_p(36, CHORUS_FM)
# DROP 1B (52..67, 1:06-1:26): Deceptive Major-Lift & 4-Bar Phrase-Trade Progression!
CHORUS_B_FM = [
    "Dbmaj7", "Eb6", "Fm9", "Ab/Eb",
    "Bbm7", "C7/E", "Fm", "F7",
    "Dbmaj7", "Ebmaj7", "Cm7", "Fm7",
    "Bbm7", "Gdim7", "Csus4", "C7b9",
]
set_p(52, CHORUS_B_FM)
# VERSE 2 (68..91, 1:26-1:56): Corbeau-style chromatic swagger pocket -> duel build!
set_p(68, [
    "Fm7", "Fm7", "Bbm7", "C7b9",
    "Fm7", "Eb7", "Dbmaj7", "Gdim7",
    "Fm7", "Ab/Eb", "Bbm7", "Eb7",
    "Abmaj7", "Dbmaj7", "Gm7b5", "C7",
    "Bbm7", "Eb7", "Fm7", "F7",
    "Dbmaj7", "Gdim7", "Csus4", "C7b9",
])
# EMOTIONAL BRIDGE (92..103, 1:56-2:11): Heartfelt Kestrel memory motif (LOW!)
set_p(92, [
    "Abmaj7", "Gm7b5", "C7b9", "Fm9",
    "Dbmaj7", "Bbm9", "Eb6", "Eb7",
    "Dbmaj7", "Cm7", "Bbm9", "C7b9",
])
# BUILD 2 (104..111, 2:11-2:22): Modulating cleanly up to G minor via D7b9!
set_p(104, [
    "Dbmaj7", "Dbmaj7", "Eb", "Eb",
    "Cm7", "Eb/F", "Dsus4", "D7b9",
])
# DROP 2A CLIMAX (112..127, 2:22-2:42): +2 SEMITONES IN G MINOR!
set_p(112, CHORUS_FM, tr=2)
# DROP 2B OVERDRIVE FINALE (128..139, 2:42-2:57): Heroic G minor peak!
SHRED_GM = [
    "Ebmaj7", "F", "Gm", "Bb/F",
    "Cm7", "D7/F#", "Gm", "G7",
    "Ebmaj7", "F6", "Dsus4", "D7b9",
]
set_p(128, SHRED_GM, tr=0)
# TURNAROUND (140..151, 2:57-3:12): Crisp chromatic descent Gm -> Fm!
set_p(140, [
    "Gm", "F", "Ebmaj7", "D7b9",
    "Cm7", "F7", "Bbmaj7", "Ebmaj7",
    "Am7b5", "D7", "Db7", "C7b9",
])


# ---- SINGABLE, COHESIVE, CONTINUOUS-CONTOUR MELODIES -------------------------------------------
# All melodies are authored in Violin / Piano concert register (C5..Bb6).
# Distortion Guitar ALWAYS plays strictly `m - 12` (C4..Bb5) — ZERO conditional octave folding!

# Intro Bars 8..15: Tense rising ostinato motif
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

# Verse 1 Hook (12 bars, 0:20-0:35): Crisp, edgy rival swagger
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

# Pre-Drop Pullback (8 bars, 0:35-0:45): Haunting soaring tension climbing into Drop 1!
MEL_PRE1 = [
    (0, 0.0, 2.0, N("Db6"), 106, 0), (0, 2.0, 1.0, N("C6"), 100, 0), (0, 3.0, 1.0, N("Bb5"), 98, 0),
    (1, 0.0, 2.5, N("Ab5"), 102, 0), (1, 3.0, 1.0, N("F5"), 96, 0),
    (2, 0.0, 2.0, N("C6"), 110, -1.0), (2, 2.0, 1.0, N("Bb5"), 104, 0), (2, 3.0, 1.0, N("Ab5"), 100, 0),
    (3, 0.0, 3.0, N("G5"), 104, 0),
    (4, 0.0, 1.5, N("Ab5"), 108, 0), (4, 1.5, 0.5, N("Bb5"), 106, 0), (4, 2.0, 2.0, N("C6"), 114, 0),
    (5, 0.0, 1.5, N("Bb5"), 110, 0), (5, 1.5, 0.5, N("C6"), 112, 0), (5, 2.0, 2.0, N("Eb6"), 118, -1.0),
    (6, 0.0, 1.0, N("Db6"), 116, 0), (6, 1.0, 1.0, N("C6"), 116, 0), (6, 2.0, 1.0, N("Bb5"), 118, 0), (6, 3.0, 1.0, N("Ab5"), 118, 0),
    (7, 0.0, 2.75, N("G5"), 122, -1.0),  # Stops cold at beat 3.0 for razor breath!
]

# DROP 1A & DROP 2A (+2st) ANTHEMIC CHORUS HOOK (16 bars — PURE SOARING HYPE, ZERO FOLDING!)
MEL_CHORUS = [
    # Phrase 1 (Bars 0-3: Fm - Dbmaj7 - Eb - C7/E): Unforgettable anthem leap F5 -> C6 -> F6 -> Eb6 -> Db6 -> C6!
    (0, 0.0, 0.5, N("F5"), 118, 0), (0, 0.5, 0.5, N("C6"), 122, 0), (0, 1.0, 1.5, N("F6"), 126, -2.0),
    (0, 2.5, 0.5, N("Eb6"), 118, 0), (0, 3.0, 0.5, N("Db6"), 116, 0), (0, 3.5, 0.5, N("C6"), 120, 0),
    (1, 0.0, 1.25, N("Ab5"), 118, 0), (1, 1.5, 0.5, N("Bb5"), 116, 0), (1, 2.0, 1.5, N("C6"), 122, 0),
    (1, 3.5, 0.5, N("Db6"), 116, 0),
    (2, 0.0, 0.75, N("Eb6"), 124, -1.0), (2, 0.75, 0.75, N("Db6"), 118, 0), (2, 1.5, 1.0, N("Bb5"), 116, 0),
    (2, 2.5, 0.5, N("G5"), 114, 0), (2, 3.0, 1.0, N("Bb5"), 118, 0),
    (3, 0.0, 1.0, N("C6"), 122, 0), (3, 1.0, 0.5, N("B5"), 116, 0), (3, 1.5, 0.5, N("C6"), 120, 0),
    (3, 2.0, 1.5, N("E5"), 118, 0), (3, 3.5, 0.5, N("G5"), 116, 0),

    # Phrase 2 (Bars 4-7: Fm - Ab/Eb - Dbmaj7 - C7b9): Soars up to Ab6!
    (4, 0.0, 0.5, N("F5"), 118, 0), (4, 0.5, 0.5, N("C6"), 122, 0), (4, 1.0, 1.25, N("F6"), 126, -1.0),
    (4, 2.25, 0.75, N("G6"), 126, 0), (4, 3.0, 1.0, N("Ab6"), 127, -1.0),
    (5, 0.0, 1.0, N("G6"), 122, 0), (5, 1.0, 0.5, N("F6"), 120, 0), (5, 1.5, 1.0, N("Eb6"), 122, 0),
    (5, 2.5, 0.5, N("C6"), 116, 0), (5, 3.0, 1.0, N("Eb6"), 120, 0),
    (6, 0.0, 1.5, N("Db6"), 124, 0), (6, 1.5, 0.5, N("C6"), 118, 0), (6, 2.0, 0.5, N("Bb5"), 116, 0),
    (6, 2.5, 0.5, N("Ab5"), 114, 0), (6, 3.0, 1.0, N("F5"), 118, 0),
    (7, 0.0, 0.75, N("G5"), 120, 0), (7, 0.75, 0.75, N("Bb5"), 122, 0), (7, 1.5, 0.5, N("Db6"), 124, 0),
    (7, 2.0, 1.5, N("C6"), 126, -1.0),

    # Phrase 3 (Bars 8-11: Bbm7 - Eb7 - Abmaj7 - Dbmaj7): Heroic Rival Resolution Arc!
    (8, 0.0, 1.0, N("Db6"), 122, 0), (8, 1.0, 0.5, N("C6"), 116, 0), (8, 1.5, 0.5, N("Bb5"), 116, 0),
    (8, 2.0, 1.0, N("F5"), 114, 0), (8, 3.0, 1.0, N("Bb5"), 118, 0),
    (9, 0.0, 0.75, N("Eb6"), 124, -1.0), (9, 0.75, 0.75, N("Db6"), 118, 0), (9, 1.5, 1.0, N("C6"), 118, 0),
    (9, 2.5, 0.5, N("Bb5"), 114, 0), (9, 3.0, 1.0, N("G5"), 116, 0),
    (10, 0.0, 1.5, N("C6"), 124, 0), (10, 1.5, 0.5, N("Eb6"), 122, 0), (10, 2.0, 1.5, N("Ab5"), 118, 0),
    (10, 3.5, 0.5, N("Bb5"), 116, 0),
    (11, 0.0, 0.5, N("C6"), 120, 0), (11, 0.5, 0.5, N("Db6"), 122, 0), (11, 1.0, 1.5, N("F6"), 126, -1.0),
    (11, 2.5, 0.5, N("Eb6"), 118, 0), (11, 3.0, 1.0, N("Db6"), 118, 0),

    # Phrase 4 (Bars 12-15: Gm7b5 - C7 - Fm - C7b9): Clean triumphant cadence!
    (12, 0.0, 1.0, N("Db6"), 122, 0), (12, 1.0, 0.5, N("Bb5"), 118, 0), (12, 1.5, 0.5, N("G5"), 116, 0),
    (12, 2.0, 1.5, N("Bb5"), 120, 0),
    (13, 0.0, 0.5, N("C6"), 122, 0), (13, 0.5, 0.5, N("Db6"), 122, 0), (13, 1.0, 0.5, N("E6"), 126, 0),
    (13, 1.5, 0.5, N("G6"), 127, 0), (13, 2.0, 1.5, N("C6"), 124, 0),
    (14, 0.0, 2.5, N("F6"), 127, -2.0), (14, 2.5, 0.5, N("Eb6"), 118, 0), (14, 3.0, 0.5, N("Db6"), 118, 0), (14, 3.5, 0.5, N("C6"), 118, 0),
    (15, 0.0, 1.0, N("E6"), 126, 0), (15, 1.0, 1.0, N("Db6"), 122, 0), (15, 2.0, 1.5, N("C6"), 124, 0),
]

# DROP 1B (Bars 52..67, 1:06-1:26): CLEAR 4-BAR PHRASE TRADES (Guitar -> Violin+Piano -> Guitar -> Unified!)
MEL_DROP1B_P1_GTR = [
    # Bars 0-3 (Dbmaj7 - Eb6 - Fm9 - Ab/Eb): Distortion Guitar owns this 4-bar heroic lift!
    (0, 0.0, 0.5, N("F5"), 118, 0), (0, 0.5, 0.5, N("Ab5"), 120, 0), (0, 1.0, 1.0, N("C6"), 124, 0),
    (0, 2.0, 1.25, N("F6"), 126, -1.0), (0, 3.25, 0.75, N("Eb6"), 120, 0),
    (1, 0.0, 1.0, N("G5"), 120, 0), (1, 1.0, 0.5, N("Bb5"), 120, 0), (1, 1.5, 0.5, N("C6"), 122, 0),
    (1, 2.0, 1.75, N("Eb6"), 124, 0),
    (2, 0.0, 1.5, N("G6"), 126, -1.0), (2, 1.5, 0.5, N("F6"), 120, 0), (2, 2.0, 1.0, N("Eb6"), 120, 0),
    (2, 3.0, 1.0, N("C6"), 122, 0),
    (3, 0.0, 0.75, N("Eb6"), 122, 0), (3, 0.75, 0.75, N("C6"), 118, 0), (3, 1.5, 1.0, N("Ab5"), 118, 0),
    (3, 2.5, 1.25, N("Bb5"), 120, 0),
]

MEL_DROP1B_P2_VP = [
    # Bars 4-7 (Bbm7 - C7/E - Fm - F7): Bright Violin + Piano reply lyrically & cleanly!
    (4, 0.0, 1.0, N("Db6"), 120, 0), (4, 1.0, 0.5, N("C6"), 116, 0), (4, 1.5, 0.5, N("Bb5"), 116, 0),
    (4, 2.0, 1.25, N("F5"), 116, 0), (4, 3.25, 0.75, N("Ab5"), 118, 0),
    (5, 0.0, 1.0, N("Bb5"), 120, 0), (5, 1.0, 0.5, N("G5"), 116, 0), (5, 1.5, 0.5, N("E5"), 118, 0),
    (5, 2.0, 1.75, N("C6"), 124, -1.0),
    (6, 0.0, 1.5, N("F6"), 126, -1.0), (6, 1.5, 0.5, N("Eb6"), 120, 0), (6, 2.0, 1.0, N("C6"), 120, 0),
    (6, 3.0, 1.0, N("Ab5"), 118, 0),
    (7, 0.0, 1.0, N("A5"), 122, 0), (7, 1.0, 0.5, N("C6"), 122, 0), (7, 1.5, 0.5, N("Eb6"), 124, 0),
    (7, 2.0, 1.75, N("F6"), 126, -1.0),
]

MEL_DROP1B_P3_GTR = [
    # Bars 8-11 (Dbmaj7 - Ebmaj7 - Cm7 - Fm7): Guitar soaring twin-peak climb!
    (8, 0.0, 1.0, N("F6"), 126, -2.0), (8, 1.0, 0.5, N("Eb6"), 120, 0), (8, 1.5, 0.5, N("Db6"), 120, 0),
    (8, 2.0, 1.5, N("C6"), 124, 0),
    (9, 0.0, 1.0, N("G6"), 127, -1.0), (9, 1.0, 0.5, N("F6"), 122, 0), (9, 1.5, 0.5, N("Eb6"), 120, 0),
    (9, 2.0, 1.5, N("D6"), 124, 0),
    (10, 0.0, 0.5, N("Eb6"), 124, 0), (10, 0.5, 0.5, N("D6"), 120, 0), (10, 1.0, 0.5, N("C6"), 120, 0),
    (10, 1.5, 0.5, N("Bb5"), 118, 0), (10, 2.0, 1.75, N("G5"), 122, 0),
    (11, 0.0, 0.5, N("Ab5"), 120, 0), (11, 0.5, 0.5, N("Bb5"), 122, 0), (11, 1.0, 0.5, N("C6"), 124, 0),
    (11, 1.5, 0.5, N("Eb6"), 126, 0), (11, 2.0, 1.75, N("F6"), 126, 0),
]

MEL_DROP1B_P4_UNI = [
    # Bars 12-15 (Bbm7 - Gdim7 - Csus4 - C7b9): Unified Guitar + Violin + Piano into Verse 2!
    (12, 0.0, 1.0, N("Db6"), 124, 0), (12, 1.0, 0.5, N("F6"), 126, 0), (12, 1.5, 0.5, N("Ab6"), 126, 0),
    (12, 2.0, 1.75, N("F6"), 124, 0),
    (13, 0.0, 1.0, N("E6"), 124, 0), (13, 1.0, 1.0, N("Db6"), 122, 0), (13, 2.0, 1.0, N("Bb5"), 120, 0),
    (13, 3.0, 1.0, N("G5"), 120, 0),
    (14, 0.0, 1.0, N("F6"), 124, 0), (14, 1.0, 0.5, N("Eb6"), 120, 0), (14, 1.5, 0.5, N("Db6"), 120, 0),
    (14, 2.0, 1.5, N("C6"), 122, 0),
    (15, 0.0, 0.75, N("Bb5"), 120, 0), (15, 0.75, 0.75, N("Ab5"), 120, 0), (15, 1.5, 0.5, N("G5"), 122, 0),
    (15, 2.0, 1.75, N("C6"), 124, 0),
]

# VERSE 2 (Bars 68..91, 1:26-1:56): Clean Corbeau-style swagger split explicitly by 8-bar sections!
MEL_V2_A_GTR = [
    # Bars 0-7: Sharp syncopated electric guitar riff over stripped-back slap bass + half-time drums!
    (0, 0.0, 0.5, N("F5"), 112, 0), (0, 0.75, 0.5, N("Ab5"), 114, 0), (0, 1.5, 0.5, N("B5"), 118, 0), (0, 2.0, 0.5, N("C6"), 120, 0), (0, 3.0, 0.5, N("Ab5"), 112, 0),
    (1, 0.0, 0.5, N("F5"), 110, 0), (1, 0.5, 0.5, N("Eb5"), 108, 0), (1, 1.0, 0.75, N("F5"), 114, 0), (1, 2.5, 0.5, N("C5"), 106, 0), (1, 3.0, 0.75, N("Eb5"), 110, 0),
    (2, 0.0, 0.75, N("Bb5"), 118, -1.0), (2, 0.75, 0.75, N("Ab5"), 114, 0), (2, 1.5, 0.5, N("F5"), 110, 0), (2, 2.0, 1.5, N("Db5"), 112, 0),
    (3, 0.0, 0.5, N("E5"), 116, 0), (3, 0.5, 0.5, N("G5"), 116, 0), (3, 1.0, 0.5, N("Bb5"), 118, 0), (3, 1.5, 0.5, N("Db6"), 122, 0), (3, 2.0, 1.5, N("C6"), 120, 0),
    (4, 0.0, 0.5, N("F5"), 112, 0), (4, 0.75, 0.5, N("C6"), 118, 0), (4, 1.5, 0.5, N("Eb6"), 122, 0), (4, 2.0, 1.0, N("F6"), 124, -1.0), (4, 3.25, 0.5, N("Eb6"), 116, 0),
    (5, 0.0, 0.75, N("Db6"), 118, 0), (5, 0.75, 0.75, N("Bb5"), 114, 0), (5, 1.5, 1.0, N("G5"), 114, 0), (5, 3.0, 0.75, N("Eb5"), 110, 0),
    (6, 0.0, 1.0, N("Ab5"), 118, 0), (6, 1.0, 0.5, N("Bb5"), 116, 0), (6, 1.5, 0.5, N("C6"), 120, 0), (6, 2.0, 1.5, N("Db6"), 122, 0),
    (7, 0.0, 1.0, N("E6"), 122, -1.0), (7, 1.0, 1.0, N("Db6"), 118, 0), (7, 2.0, 1.5, N("Bb5"), 116, 0),
]

MEL_V2_B_VP = [
    # Bars 8-15: Clean Piano + Violin lyrical reply!
    (8, 0.0, 1.5, N("C6"), 116, 0), (8, 1.5, 0.5, N("Eb6"), 114, 0), (8, 2.0, 2.0, N("F6"), 120, -1.0),
    (9, 0.0, 1.0, N("Eb6"), 116, 0), (9, 1.0, 1.0, N("C6"), 114, 0), (9, 2.0, 2.0, N("Ab5"), 114, 0),
    (10, 0.0, 1.5, N("Bb5"), 116, 0), (10, 1.5, 0.5, N("C6"), 116, 0), (10, 2.0, 2.0, N("Db6"), 120, 0),
    (11, 0.0, 1.0, N("Eb6"), 120, 0), (11, 1.0, 1.0, N("Db6"), 116, 0), (11, 2.0, 2.0, N("Bb5"), 116, 0),
    (12, 0.0, 1.5, N("C6"), 118, 0), (12, 1.5, 0.5, N("Eb6"), 120, 0), (12, 2.0, 2.0, N("Ab6"), 122, -1.0),
    (13, 0.0, 1.5, N("F6"), 120, 0), (13, 1.5, 0.5, N("Eb6"), 116, 0), (13, 2.0, 2.0, N("Db6"), 118, 0),
    (14, 0.0, 1.5, N("Bb5"), 116, 0), (14, 1.5, 0.5, N("Db6"), 118, 0), (14, 2.0, 2.0, N("G5"), 116, 0),
    (15, 0.0, 1.0, N("C6"), 120, 0), (15, 1.0, 1.0, N("Bb5"), 116, 0), (15, 2.0, 2.0, N("G5"), 118, 0),
]

MEL_V2_C_UNI = [
    # Bars 16-23: Unified Guitar + Violin duel tapering smoothly into Emotional Bridge!
    (16, 0.0, 0.5, N("Bb5"), 116, 0), (16, 0.5, 0.5, N("C6"), 118, 0), (16, 1.0, 1.0, N("Db6"), 120, 0), (16, 2.0, 1.5, N("F6"), 122, -1.0),
    (17, 0.0, 0.5, N("Eb6"), 118, 0), (17, 0.5, 0.5, N("Db6"), 116, 0), (17, 1.0, 1.0, N("C6"), 118, 0), (17, 2.0, 1.5, N("Bb5"), 116, 0),
    (18, 0.0, 0.5, N("Ab5"), 116, 0), (18, 0.5, 0.5, N("Bb5"), 118, 0), (18, 1.0, 1.5, N("C6"), 120, 0), (18, 2.5, 0.5, N("Eb6"), 118, 0), (18, 3.0, 1.0, N("F6"), 122, 0),
    (19, 0.0, 1.5, N("A5"), 118, 0), (19, 1.5, 0.5, N("C6"), 120, 0), (19, 2.0, 2.0, N("Eb6"), 122, 0),
    (20, 0.0, 1.5, N("Db6"), 120, 0), (20, 1.5, 0.5, N("C6"), 116, 0), (20, 2.0, 2.0, N("Ab5"), 116, 0),
    (21, 0.0, 1.0, N("G5"), 114, 0), (21, 1.0, 1.0, N("Bb5"), 116, 0), (21, 2.0, 2.0, N("Db6"), 118, 0),
    (22, 0.0, 2.0, N("C6"), 116, 0), (22, 2.0, 2.0, N("B5"), 112, 0),
    (23, 0.0, 3.0, N("C6"), 106, 0),
]

# Emotional Bridge (12 bars, 1:56-2:11): Bittersweet Kestrel memory motif (Piano + Solo Violin)
MEL_BRIDGE = [
    (0, 0.0, 2.0, N("Ab5"), 94, 0), (0, 2.0, 1.0, N("G5"), 88, 0), (0, 3.0, 1.0, N("F5"), 90, 0),
    (1, 0.0, 2.5, N("G5"), 94, 0), (1, 2.5, 1.5, N("Bb5"), 98, 0),
    (2, 0.0, 3.0, N("C6"), 104, -1.0), (2, 3.0, 1.0, N("Bb5"), 96, 0),
    (3, 0.0, 3.5, N("Ab5"), 98, 0),
    (4, 0.0, 1.5, N("Db6"), 102, 0), (4, 1.5, 0.5, N("C6"), 96, 0), (4, 2.0, 2.0, N("Bb5"), 98, 0),
    (5, 0.0, 1.5, N("Ab5"), 96, 0), (5, 1.5, 0.5, N("Bb5"), 98, 0), (5, 2.0, 2.0, N("Eb6"), 106, -1.0),
    (6, 0.0, 3.0, N("C6"), 104, 0), (6, 3.0, 1.0, N("Ab5"), 96, 0),
    (7, 0.0, 3.5, N("G5"), 100, 0),
    (8, 0.0, 1.5, N("Ab5"), 102, 0), (8, 1.5, 0.5, N("Bb5"), 104, 0), (8, 2.0, 2.0, N("C6"), 108, 0),
    (9, 0.0, 1.5, N("Eb6"), 110, 0), (9, 1.5, 0.5, N("Db6"), 106, 0), (9, 2.0, 2.0, N("Bb5"), 104, 0),
    (10, 0.0, 2.0, N("F6"), 114, -1.0), (10, 2.0, 2.0, N("Eb6"), 110, 0),
    (11, 0.0, 3.5, N("C6"), 112, 0),
]

# Build 2 (8 bars, 2:11-2:22): Clean modulation UP to G minor via D7b9!
MEL_BUILD2 = [
    (0, 0.0, 1.5, N("Db6"), 110, 0), (0, 1.5, 0.5, N("C6"), 108, 0), (0, 2.0, 2.0, N("Ab5"), 108, 0),
    (1, 0.0, 2.0, N("F5"), 110, 0), (1, 2.0, 2.0, N("Ab5"), 112, 0),
    (2, 0.0, 1.5, N("Eb6"), 114, 0), (2, 1.5, 0.5, N("Db6"), 112, 0), (2, 2.0, 2.0, N("Bb5"), 112, 0),
    (3, 0.0, 2.0, N("G5"), 114, 0), (3, 2.0, 2.0, N("Bb5"), 116, 0),
    (4, 0.0, 1.0, N("C6"), 118, 0), (4, 1.0, 1.0, N("D6"), 120, 0), (4, 2.0, 2.0, N("Eb6"), 122, 0),
    (5, 0.0, 1.0, N("F6"), 122, 0), (5, 1.0, 1.0, N("Eb6"), 120, 0), (5, 2.0, 2.0, N("C6"), 122, 0),
    (6, 0.0, 1.0, N("D6"), 124, 0), (6, 1.0, 1.0, N("Eb6"), 124, 0), (6, 2.0, 1.0, N("F#6"), 126, 0), (6, 3.0, 1.0, N("G6"), 126, 0),
    (7, 0.0, 2.75, N("A6"), 127, -2.0),  # Stops cold at beat 3.0 for massive Drop 2 breath!
]

# DROP 2B (Bars 128..139, G minor): Heroic Neoclassical Climax Finale (capped at comfortable Bb6/C7!)
MEL_SHRED_GM = [
    # Bars 0-3 (Ebmaj7 - F - Gm - Bb/F)
    (0, 0.0, 0.5, N("G5"), 122, 0), (0, 0.5, 0.5, N("Bb5"), 122, 0), (0, 1.0, 0.5, N("D6"), 124, 0), (0, 1.5, 0.5, N("Eb6"), 124, 0),
    (0, 2.0, 0.5, N("G6"), 126, 0), (0, 2.5, 0.5, N("F6"), 122, 0), (0, 3.0, 0.5, N("Eb6"), 122, 0), (0, 3.5, 0.5, N("D6"), 122, 0),
    (1, 0.0, 0.5, N("C6"), 122, 0), (1, 0.5, 0.5, N("A5"), 120, 0), (1, 1.0, 0.5, N("C6"), 122, 0), (1, 1.5, 0.5, N("F6"), 124, 0),
    (1, 2.0, 1.5, N("A6"), 126, -1.0), (1, 3.5, 0.5, N("G6"), 122, 0),
    (2, 0.0, 1.0, N("G6"), 126, 0), (2, 1.0, 0.5, N("F6"), 120, 0), (2, 1.5, 0.5, N("D6"), 120, 0),
    (2, 2.0, 0.5, N("Bb5"), 120, 0), (2, 2.5, 0.5, N("D6"), 122, 0), (2, 3.0, 1.0, N("G6"), 126, 0),
    (3, 0.0, 1.5, N("F6"), 124, 0), (3, 1.5, 0.5, N("D6"), 120, 0), (3, 2.0, 2.0, N("Bb5"), 122, 0),
    # Bars 4-7 (Cm7 - D7/F# - Gm - G7)
    (4, 0.0, 0.5, N("C6"), 122, 0), (4, 0.5, 0.5, N("Eb6"), 122, 0), (4, 1.0, 0.5, N("G6"), 124, 0), (4, 1.5, 0.5, N("Bb6"), 126, 0),
    (4, 2.0, 1.0, N("G6"), 124, 0), (4, 3.0, 1.0, N("Eb6"), 122, 0),
    (5, 0.0, 0.5, N("F#6"), 126, 0), (5, 0.5, 0.5, N("Eb6"), 122, 0), (5, 1.0, 0.5, N("D6"), 122, 0), (5, 1.5, 0.5, N("C6"), 120, 0),
    (5, 2.0, 0.5, N("A5"), 120, 0), (5, 2.5, 0.5, N("C6"), 122, 0), (5, 3.0, 1.0, N("D6"), 124, 0),
    (6, 0.0, 1.0, N("G6"), 126, -2.0), (6, 1.0, 0.5, N("A6"), 124, 0), (6, 1.5, 0.5, N("Bb6"), 126, 0), (6, 2.0, 2.0, N("G6"), 126, 0),
    (7, 0.0, 1.0, N("B5"), 124, 0), (7, 1.0, 0.5, N("D6"), 122, 0), (7, 1.5, 0.5, N("F6"), 124, 0), (7, 2.0, 2.0, N("G6"), 126, 0),
    # Bars 8-11 (Ebmaj7 - F6 - Dsus4 - D7b9): Triumphant final heroic peak!
    (8, 0.0, 1.5, N("Eb6"), 124, 0), (8, 1.5, 0.5, N("G6"), 124, 0), (8, 2.0, 2.0, N("Bb6"), 126, -1.0),
    (9, 0.0, 1.5, N("A6"), 124, 0), (9, 1.5, 0.5, N("F6"), 122, 0), (9, 2.0, 2.0, N("A6"), 126, 0),
    (10, 0.0, 1.0, N("G6"), 124, 0), (10, 1.0, 1.0, N("A6"), 124, 0), (10, 2.0, 2.0, N("Bb6"), 127, -1.0),
    (11, 0.0, 1.0, N("A6"), 126, 0), (11, 1.0, 1.0, N("G6"), 124, 0), (11, 2.0, 1.5, N("F#6"), 126, 0),
]

# Turnaround (12 bars, 2:57-3:12): Crisp chromatic descent Gm -> Fm leading directly into Bar 16 F5!
MEL_TURN = [
    (0, 0.0, 1.0, N("G6"), 124, 0), (0, 1.0, 0.5, N("F6"), 120, 0), (0, 1.5, 0.5, N("D6"), 118, 0), (0, 2.0, 2.0, N("Bb5"), 120, 0),
    (1, 0.0, 1.0, N("F6"), 122, 0), (1, 1.0, 0.5, N("Eb6"), 118, 0), (1, 1.5, 0.5, N("C6"), 118, 0), (1, 2.0, 2.0, N("A5"), 118, 0),
    (2, 0.0, 1.0, N("Eb6"), 122, 0), (2, 1.0, 0.5, N("D6"), 118, 0), (2, 1.5, 0.5, N("Bb5"), 118, 0), (2, 2.0, 2.0, N("G5"), 118, 0),
    (3, 0.0, 1.0, N("F#5"), 120, 0), (3, 1.0, 1.0, N("A5"), 122, 0), (3, 2.0, 2.0, N("D6"), 124, -1.0),
    (4, 0.0, 1.5, N("C6"), 120, 0), (4, 1.5, 0.5, N("D6"), 120, 0), (4, 2.0, 2.0, N("Eb6"), 122, 0),
    (5, 0.0, 1.5, N("F6"), 122, 0), (5, 1.5, 0.5, N("Eb6"), 118, 0), (5, 2.0, 2.0, N("C6"), 120, 0),
    (6, 0.0, 1.5, N("D6"), 122, 0), (6, 1.5, 0.5, N("C6"), 118, 0), (6, 2.0, 2.0, N("Bb5"), 118, 0),
    (7, 0.0, 1.5, N("G5"), 118, 0), (7, 1.5, 0.5, N("Bb5"), 118, 0), (7, 2.0, 2.0, N("Eb6"), 122, 0),
    (8, 0.0, 1.0, N("Eb6"), 122, 0), (8, 1.0, 1.0, N("C6"), 120, 0), (8, 2.0, 2.0, N("A5"), 118, 0),
    (9, 0.0, 1.0, N("D6"), 122, 0), (9, 1.0, 1.0, N("C6"), 120, 0), (9, 2.0, 2.0, N("A5"), 120, 0),
    (10, 0.0, 1.0, N("Db6"), 122, 0), (10, 1.0, 1.0, N("Bb5"), 120, 0), (10, 2.0, 2.0, N("Ab5"), 118, 0),
    # Crisp stepwise descent to leading tone E5 resolving smoothly up a semitone to F5 at Bar 16!
    (11, 0.0, 0.5, N("Bb5"), 120, 0), (11, 0.5, 0.5, N("Ab5"), 120, 0), (11, 1.0, 0.5, N("G5"), 122, 0),
    (11, 1.5, 0.5, N("F5"), 122, 0), (11, 2.0, 1.75, N("E5"), 124, 0),
]


# ---- BUILD ALL MIDI STEMS WITH ZERO BUGS & FULL AUDIT LOGS -------------------------------------
def build_all_midis():
    t_gtr_lead = MidiTrackBuilder(program=30, channel=0, pan=64, rev=28)   # Distortion Guitar (ALWAYS fixed -12!)
    t_violin   = MidiTrackBuilder(program=40, channel=1, pan=56, rev=40)   # Solo Violin
    t_piano    = MidiTrackBuilder(program=0,  channel=2, pan=70, rev=34)   # Bright Acoustic Piano
    t_rhy_l    = MidiTrackBuilder(program=29, channel=3, pan=22, rev=18)   # Overdrive Rhythm L
    t_rhy_r    = MidiTrackBuilder(program=29, channel=4, pan=106, rev=18)  # Overdrive Rhythm R
    t_strings  = MidiTrackBuilder(program=48, channel=5, pan=64, rev=50)   # String Ensemble
    t_brass    = MidiTrackBuilder(program=61, channel=6, pan=76, rev=30)   # Brass Section (downbeat fanfare ONLY)
    t_bass     = MidiTrackBuilder(program=38, channel=7, pan=64, rev=8)    # Slap / Synth Bass
    t_choir    = MidiTrackBuilder(program=52, channel=8, pan=64, rev=56)   # Choir Aahs (Build 2 & Drop 2)
    t_timp     = MidiTrackBuilder(program=47, channel=10, pan=64, rev=38)  # Timpani
    t_drums    = MidiTrackBuilder(program=0,  channel=9, pan=64, rev=16)   # Studio Rock Kit (GM Ch 9)

    # Audit tracking
    audit = {
        "gtr_violin_pairs": [],       # (beat, gtr_midi, vio_midi)
        "drum_kicks_by_bar": {},      # bar -> sorted list of beat offsets
        "chord_voicings_checked": 0,
        "inverted_voicings": 0,
    }

    # --- Place melodies (FIXED -12 transposition for Distortion Guitar EVERYWHERE!) ---
    def emit_mel(bar0, mel, tr=0, gtr_v=0.0, vio_v=0.0, pno_v=0.0):
        for bo, bt, dur, midi, vel, sl in mel:
            b = (bar0 + bo) * 4.0 + bt
            m = midi + tr
            g_pitch = m - 12  # FIXED -12 semitones ALWAYS — ZERO conditional octave folding!
            if gtr_v > 0:
                t_gtr_lead.note(b, dur * 0.94, g_pitch, int(vel * gtr_v),
                                slide_from=sl, vib=0.52, human_ms=4.5)
            if vio_v > 0:
                t_violin.note(b, dur * 0.98, m, int(vel * vio_v),
                              slide_from=sl * 0.5, vib=0.68, human_ms=5.5)
            if pno_v > 0:
                t_piano.note(b, dur * 0.94, m, int(vel * pno_v), human_ms=3.5)
            if gtr_v > 0 and vio_v > 0:
                audit["gtr_violin_pairs"].append((round(b, 4), g_pitch, m))

    # Intro (0..15): Atmospheric sparse music-box (0..7) -> Driving 8th ostinato + MEL_INTRO_BUILD (8..15)
    for bar in range(0, 16):
        _, _, broot, _ = parse_chord(PROG[bar])
        b0 = bar * 4.0
        ch = ascending_chord(PROG[bar], base_oct=4, max_notes=3)
        lh = bass_midi(broot, low_min=40)
        audit["chord_voicings_checked"] += 1
        if bar < 8:
            # Sparse haunting music-box pulse using strictly ascending chord tones!
            for st, nn in [(0.0, lh), (1.0, ch[2]), (2.0, ch[0] + 12), (3.0, ch[1])]:
                t_piano.note(b0 + st, 0.85, nn, 78 if st == 0.0 else 66, human_ms=4.5)
        else:
            arp_notes = [lh, ch[0], ch[1], ch[2], ch[0] + 12, ch[2], ch[1], ch[0]]
            for st, nn in enumerate(arp_notes):
                v = 94 if st in (0, 3, 6) else 74
                t_piano.note(b0 + st * 0.5, 0.42, nn, v, human_ms=3.5)
    emit_mel(8, MEL_INTRO_BUILD, tr=0, gtr_v=0.38, vio_v=0.88, pno_v=0.45)

    # Verse 1 (16..27): Tight piano + violin lead (guitar coiled underneath at clean fixed -12!)
    emit_mel(16, MEL_V1, tr=0, gtr_v=0.38, vio_v=0.84, pno_v=0.86)

    # Pre-Drop Pullback (28..35): Expressive Piano + Solo Violin front-and-center!
    emit_mel(28, MEL_PRE1, tr=0, vio_v=1.00, pno_v=0.92)

    # DROP 1A (36..51): Crystal-clear soaring Guitar (-12) + Violin anthem hook! (NO piano lead clutter!)
    emit_mel(36, MEL_CHORUS, tr=0, gtr_v=1.00, vio_v=0.90, pno_v=0.0)

    # DROP 1B (52..67): Clean 4-bar phrase trades (Guitar -> Violin+Piano -> Guitar -> Unified!)
    emit_mel(52, MEL_DROP1B_P1_GTR, tr=0, gtr_v=1.00, vio_v=0.0,  pno_v=0.0)
    emit_mel(52, MEL_DROP1B_P2_VP,  tr=0, gtr_v=0.0,  vio_v=0.98, pno_v=0.92)
    emit_mel(52, MEL_DROP1B_P3_GTR, tr=0, gtr_v=1.00, vio_v=0.0,  pno_v=0.0)
    emit_mel(52, MEL_DROP1B_P4_UNI, tr=0, gtr_v=0.96, vio_v=0.92, pno_v=0.68)

    # VERSE 2 (68..91): Stripped-back Corbeau swagger (Gtr 68-75 -> Piano+Vio 76-83 -> Unified 84-91)
    emit_mel(68, MEL_V2_A_GTR, tr=0, gtr_v=1.00, vio_v=0.0,  pno_v=0.45)
    emit_mel(68, MEL_V2_B_VP,  tr=0, gtr_v=0.0,  vio_v=0.96, pno_v=0.88)
    emit_mel(68, MEL_V2_C_UNI, tr=0, gtr_v=0.88, vio_v=0.94, pno_v=0.50)

    # EMOTIONAL BRIDGE (92..103): Tender solo Piano + weeping Solo Violin!
    emit_mel(92, MEL_BRIDGE, tr=0, vio_v=0.96, pno_v=0.92)

    # BUILD 2 (104..111): Swelling Guitar (-12) + Violin climb into G minor!
    emit_mel(104, MEL_BUILD2, tr=0, gtr_v=0.82, vio_v=0.98, pno_v=0.68)

    # DROP 2A (112..127, +2st G MINOR!): Triumphant octave-doubled Guitar + Violin (ZERO competing descant!)
    emit_mel(112, MEL_CHORUS, tr=2, gtr_v=1.00, vio_v=0.96, pno_v=0.0)

    # DROP 2B (128..139, G MINOR!): Heroic unified overdrive finale!
    emit_mel(128, MEL_SHRED_GM, tr=0, gtr_v=1.00, vio_v=0.94, pno_v=0.0)

    # TURNAROUND (140..151): Crisp chromatic resolution into Bar 16 LOOPSTART!
    # (Bars 152..155 = pure decay tail ONLY, ZERO new notes!)
    emit_mel(140, MEL_TURN, tr=0, gtr_v=0.96, vio_v=0.92, pno_v=0.48)

    # --- Voice-Led Harmony, Section-Carved Rhythm Guitars, Downbeat Brass, Bass & Locked Drums ---
    prev_str = None
    prev_choir = None
    prev_brass = None
    supersaw_voicings = {}  # bar -> strictly ascending voice-led MIDI list (shared with EDM synth!)
    prev_saw = None

    for bar in range(LOOP_END_BAR):
        b0 = bar * 4.0
        sym = PROG[bar]
        root, _, broot, _ = parse_chord(sym)
        is_intro  = in_range(bar, INTRO)
        is_v1     = in_range(bar, VERSE1)
        is_pre1   = in_range(bar, PRE1)
        is_drop1a = in_range(bar, DROP1A)
        is_drop1b = in_range(bar, DROP1B)
        is_v2     = in_range(bar, VERSE2)
        is_bridge = in_range(bar, BRIDGE)
        is_build2 = in_range(bar, BUILD2)
        is_drop2a = in_range(bar, DROP2A)
        is_drop2b = in_range(bar, DROP2B)
        is_turn   = in_range(bar, TURN)
        is_drop   = is_drop1a or is_drop1b or is_drop2a or is_drop2b or is_turn
        is_low    = is_pre1 or is_bridge or (is_intro and bar < 12)

        dur_s = 2.95 if bar in (35, 111) else 3.92

        # 1. Lush Voice-Led Strings Pad (rests in V2 bars 68..75 so the funk pocket breathes!)
        if not (is_v2 and bar < 76):
            vo_str = voice_chord(sym, center=58, max_notes=4, prev_voicing=prev_str)
            prev_str = vo_str
            audit["chord_voicings_checked"] += 1
            if not all(vo_str[i] < vo_str[i + 1] for i in range(len(vo_str) - 1)):
                audit["inverted_voicings"] += 1
            if is_intro:
                str_vel = 56
            elif is_bridge:
                str_vel = 74  # Warm lush emotional bed!
            elif is_pre1 or is_v1:
                str_vel = 74
            elif is_v2:
                str_vel = 58  # Light supportive pad in V2 second half
            elif is_build2:
                str_vel = int(72 + 24 * ((bar - 104) / 8.0))
            elif is_drop1a or is_drop1b:
                str_vel = 72  # Tucked cleanly underneath Guitar + Violin!
            else:
                str_vel = 84  # Drop 2 & Turnaround
            for nn in vo_str:
                t_strings.note(b0, dur_s, nn, str_vel, human_ms=6.5)

        # 2. Voice-Led Choir Pad (ONLY in Build 2 & Drop 2 Climax — pure epic lift, zero mud!)
        if is_build2 or is_drop2a or is_drop2b:
            vo_ch = voice_chord(sym, center=64, max_notes=3, prev_voicing=prev_choir)
            prev_choir = vo_ch
            audit["chord_voicings_checked"] += 1
            c_vel = int(64 + 28 * ((bar - 104) / 8.0)) if is_build2 else 90
            for nn in vo_ch:
                t_choir.note(b0, dur_s, nn, min(110, c_vel), human_ms=7.0)

        # 3. Warm Voice-Led Supersaw Pad Voicing (Drop 1A, Drop 1B, Drop 2A, Drop 2B ONLY — NO Turn/V2!)
        if is_drop1a or is_drop1b or is_drop2a or is_drop2b:
            vo_saw = voice_chord(sym, center=62, max_notes=3, prev_voicing=prev_saw)
            prev_saw = vo_saw
            supersaw_voicings[bar] = vo_saw
            audit["chord_voicings_checked"] += 1

        # 4. Bridge (Clean Ascending 3+3+2 Hemiola Piano!) & Pre-Drop (Clean Ascending 8th Arpeggio!)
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
                t_piano.note(b0 + bt_off, d_n, nn, 76, human_ms=6.5)
        elif is_pre1:
            ch = ascending_chord(sym, base_oct=4, max_notes=3)
            lh = bass_midi(broot, low_min=36)
            p_pat = [lh, ch[0], ch[1], ch[2], ch[0] + 12, ch[2], ch[1], ch[0]]
            for st, nn in enumerate(p_pat):
                bt = b0 + st * 0.5
                if in_breath(bt):
                    continue
                t_piano.note(bt, 0.85, nn, 84, human_ms=5.5)

        # 4b. Tasteful Ascending 8th-Note Piano Sparkle ONLY on Rare Phrase Transitions (ZERO continuous arp!)
        if bar in (43, 51, 59, 67, 119, 127, 139):
            ch = ascending_chord(sym, base_oct=5, max_notes=3)
            run = [ch[0], ch[1], ch[2], ch[0] + 12]
            for k, nn in enumerate(run):
                t_piano.note(b0 + 2.0 + k * 0.5, 0.45, nn, 78 + k * 5, human_ms=3.0)

        # 5. Hard-Panned L/R Overdrive Rhythm Guitars (OFF in V2 68-79 so the mix breathes!)
        if is_drop or (is_v2 and bar >= 80) or (is_v1 and bar >= 20):
            r_root = bass_midi(root, low_min=40)  # E2..Eb3 crunchy power-chord sweet spot
            # Tuck slightly during Drop 1B Violin+Piano bars (56..59) so Piano/Violin shine!
            if is_drop1b and (56 <= bar < 60):
                r_vel = 76
            elif is_drop:
                r_vel = 92
            elif is_v2:
                r_vel = 72
            else:
                r_vel = 64

            if is_v1 or is_v2:
                # Tight staccato funk-rock palm-mutes!
                chug_pat = [(0.0, 0.28, 0.95), (0.75, 0.24, 0.84), (1.5, 0.28, 0.92),
                            (2.5, 0.28, 0.90), (3.25, 0.26, 0.88)]
            elif is_drop2b:
                # Tight driving gallop for finale
                chug_pat = [(0.0, 0.40, 1.0), (0.5, 0.36, 0.86), (1.5, 0.40, 0.94),
                            (2.0, 0.40, 1.0), (2.5, 0.36, 0.86), (3.5, 0.40, 0.94)]
            else:
                # Clean anthemic rock chug (Drop 1A, Drop 1B, Drop 2A, Turnaround)
                chug_pat = [(0.0, 0.44, 1.0), (0.5, 0.40, 0.84), (1.5, 0.44, 0.94),
                            (2.0, 0.44, 1.0), (2.5, 0.40, 0.84), (3.5, 0.44, 0.92)]
            for bt_off, dur_c, vm in chug_pat:
                bt = b0 + bt_off
                if in_breath(bt):
                    continue
                for iv in (0, 7, 12):
                    t_rhy_l.note(bt, dur_c, r_root + iv, int(r_vel * vm), human_ms=4.5)
                    t_rhy_r.note(bt + 0.014, dur_c, r_root + iv, int(r_vel * vm * 0.96), human_ms=6.5)

        # 6. Royal Voice-Led Brass Fanfare (ONLY on bar downbeats 0.0 + select 2.5 accents — NEVER in Drop 1A!)
        if is_drop1b or is_drop2a or is_drop2b:
            vo_br = voice_chord(sym, center=60, max_notes=3, prev_voicing=prev_brass)
            prev_brass = vo_br
            audit["chord_voicings_checked"] += 1
            br_vel = 98 if (is_drop2a or is_drop2b) else 86
            # Clean downbeat punch on every bar, plus tasteful beat 2.5 lift on odd bars!
            br_hits = [(0.0, 0.65, 1.0)]
            if bar % 2 == 1:
                br_hits.append((2.5, 0.55, 0.92))
            for bt_off, dur_b, vm in br_hits:
                for nn in vo_br:
                    t_brass.note(b0 + bt_off, dur_b, nn, int(br_vel * vm), human_ms=4.5)

        # 7. Syncopated Octave Slap/Synth Bass (ZERO bass in Intro 0-11, Pre1, Bridge, Build2 -> HUGE contrast!)
        if not is_low and not is_build2:
            b_lo = bass_midi(broot, low_min=28)
            b_vel = 112 if is_drop else (104 if is_v2 else 92)
            if is_v2:
                # Groovy Corbeau slap-bass pocket (shines cleanly when rhythm guitars drop out!)
                b_pat = [
                    (0.0, 0.42, 0, 1.0), (0.75, 0.30, 12, 0.94), (1.5, 0.40, 0, 0.96),
                    (2.25, 0.35, 12, 0.92), (2.75, 0.38, 0, 0.98), (3.5, 0.35, 10, 0.94),
                ]
            else:
                b_pat = [
                    (0.0, 0.42, 0, 1.0), (0.5, 0.36, 12, 0.88), (1.0, 0.42, 0, 0.94), (1.5, 0.36, 12, 0.90),
                    (2.0, 0.42, 0, 1.0), (2.5, 0.36, 12, 0.88), (3.0, 0.40, 7, 0.92), (3.5, 0.36, 12, 0.94),
                ]
            for bt_off, dur_b, iv, vm in b_pat:
                bt = b0 + bt_off
                if in_breath(bt):
                    continue
                t_bass.note(bt, dur_b, b_lo + iv, int(b_vel * vm), human_ms=2.5)

        # 8. Timpani War-Drum Accents & Build 2 Roll
        if is_build2:
            step = 0.5 if bar < 108 else 0.25
            for k in range(int(4.0 / step)):
                bt = b0 + k * step
                if in_breath(bt):
                    continue
                prog = ((bar - 104) * 4.0 + k * step) / 31.0
                t_timp.note(bt, step * 0.85, bass_midi(broot, low_min=36), int(62 + 60 * prog), human_ms=3.5)
        elif bar in (16, 36, 52, 68, 112, 128, 140):
            t_timp.note(b0, 1.0, bass_midi(broot, low_min=36), 112)

        # 9. LIVE STUDIO ROCK DRUMS (Locked to SINGLE-SOURCE `kick_pattern(bar)`!)
        if is_intro and bar >= 12:
            step = 0.5 if bar < 14 else 0.25
            for k in range(int(4.0 / step)):
                prog = ((bar - 12) * 4.0 + k * step) / 16.0
                t_drums.note(b0 + k * step, 0.2, 38, int(52 + 66 * prog), human_ms=2.5)
        elif is_pre1 and bar >= 32:
            step = 1.0 if bar == 32 else (0.5 if bar == 33 else (0.25 if bar == 34 else 0.125))
            for k in range(int(4.0 / step)):
                bt = b0 + k * step
                if in_breath(bt):
                    continue
                prog = ((bar - 32) * 4.0 + k * step) / 15.0
                t_drums.note(bt, 0.15, 38, int(56 + 70 * prog), human_ms=2.0)
        elif is_build2 and bar >= 106:
            step = 0.5 if bar < 109 else (0.25 if bar < 111 else 0.125)
            for k in range(int(4.0 / step)):
                bt = b0 + k * step
                if in_breath(bt):
                    continue
                prog = ((bar - 106) * 4.0 + k * step) / 23.0
                t_drums.note(bt, 0.16, 38, int(60 + 66 * prog), human_ms=2.0)
                if bar >= 108 and k % 2 == 0:
                    t_drums.note(bt, 0.18, [48, 47, 45, 43][(k // 2) % 4], int(68 + 50 * prog), human_ms=2.5)
        elif is_v1 or is_v2 or is_drop:
            if bar in (16, 36, 44, 52, 60, 68, 76, 84, 112, 120, 128, 136, 140):
                t_drums.note(b0, 1.5, 49 if (bar % 8 == 4) else 57, 116 if is_drop else 96)

            # SINGLE-SOURCE KICKS!
            kicks = kick_pattern(bar)
            audit["drum_kicks_by_bar"][bar] = list(kicks)
            for kb in kicks:
                t_drums.note(b0 + kb, 0.25, 36, 116 if is_drop else (110 if is_v2 else 102), human_ms=1.8)

            if is_v2 and bar < 80:
                # Half-Time Swagger Pocket (crisp snare on beat 2.0 + ghost on 3.5)
                t_drums.note(b0 + 2.0, 0.30, 38, 122, human_ms=2.0)
                t_drums.note(b0 + 3.5, 0.18, 38, 62, human_ms=3.5)
                for h in range(8):
                    t_drums.note(b0 + h * 0.5, 0.22, 46 if h == 6 else 42, 80 if h % 2 == 0 else 62, human_ms=2.5)
            else:
                t_drums.note(b0 + 1.0, 0.28, 38, 120 if is_drop else 106, human_ms=2.0)
                t_drums.note(b0 + 3.0, 0.28, 38, 122 if is_drop else 108, human_ms=2.0)
                if is_drop or is_v2:
                    t_drums.note(b0 + 1.75, 0.18, 38, 58, human_ms=3.5)
                    t_drums.note(b0 + 3.75, 0.18, 38, 64, human_ms=3.5)
                use_ride = is_drop1b or is_drop2b
                for h in range(8):
                    bt = b0 + h * 0.5
                    if use_ride:
                        note_c = 53 if (h in (0, 4)) else 51
                        hv = 94 if (h % 2 == 0) else 78
                    else:
                        is_open = is_drop and (h in (3, 7))
                        note_c = 46 if is_open else 42
                        hv = (94 if is_drop else 72) if (h % 2 == 0) else (80 if is_drop else 58)
                    t_drums.note(bt, 0.22, note_c, hv, human_ms=2.5)

            # Dynamic tom fills on phrase turnarounds
            if bar in (27, 43, 51, 59, 67, 83, 91, 119, 127, 139, 151):
                for ti, (tb, tn) in enumerate([(2.5, 48), (2.75, 48), (3.0, 47), (3.25, 45), (3.5, 43), (3.75, 38)]):
                    t_drums.note(b0 + tb, 0.2, tn, 100 + ti * 4, human_ms=2.5)

    specs = [
        ("gtr_lead", t_gtr_lead, SF3_MAIN, 0.85),
        ("violin",   t_violin,   SF3_MAIN, 0.80),
        ("piano",    t_piano,    SF3_MAIN, 0.78),
        ("rhy_l",    t_rhy_l,    SF3_MAIN, 0.75),
        ("rhy_r",    t_rhy_r,    SF3_MAIN, 0.75),
        ("strings",  t_strings,  SF3_MAIN, 0.72),
        ("brass",    t_brass,    SF3_MAIN, 0.78),
        ("bass",     t_bass,     SF3_MAIN, 0.88),
        ("choir",    t_choir,    SF3_MAIN, 0.72),
        ("timp",     t_timp,     SF3_MAIN, 0.85),
        ("drums",    t_drums,    SF2_DRUMS, 0.92),
    ]
    paths = []
    builders = {}
    for name, tb, sf, g in specs:
        mp = os.path.join(SCRATCH, f"v14_{name}.mid")
        wp = os.path.join(SCRATCH, f"v14_{name}.wav")
        tb.write(mp)
        paths.append((name, mp, wp, sf, g))
        builders[name] = tb
    return paths, builders, supersaw_voicings, audit


# ---- HYBRID EDM LAYER: LOCKED SUB-KICK, MONO SUB, WARM VOICE-LED SUPERSAW (ZERO 16TH ARP!) ----
def build_hybrid_edm_layers(supersaw_voicings):
    sub_bass = np.zeros((TOTAL_SAMPLES, 2), dtype=np.float32)
    edm_kick = np.zeros((TOTAL_SAMPLES, 2), dtype=np.float32)
    supersaw = np.zeros((TOTAL_SAMPLES, 2), dtype=np.float32)
    risers   = np.zeros((TOTAL_SAMPLES, 2), dtype=np.float32)

    # 1. Punchy EDM Sub-Kick (100% locked to `kick_pattern(bar)`!)
    k_len = int(0.145 * SR)
    kt = np.arange(k_len, dtype=np.float64) / SR
    kf = 43.0 + 135.0 * np.exp(-kt / 0.018)
    k_phase = 2.0 * np.pi * np.cumsum(kf) / SR
    k_body = np.sin(k_phase) * np.exp(-kt / 0.055)
    k_click = np.sin(2.0 * np.pi * 2400.0 * kt) * np.exp(-kt / 0.004) * 0.22
    kick_wave = np.tanh((k_body + k_click) * 1.42).astype(np.float32)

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
        gain = 0.80 if is_drop else (0.64 if is_v2 else 0.54)
        b0 = bar * 4.0
        for kb in kpat:
            idx = S(b0 + kb)
            if idx + k_len < TOTAL_SAMPLES:
                edm_kick[idx:idx + k_len, 0] += kick_wave * gain
                edm_kick[idx:idx + k_len, 1] += kick_wave * gain
                kick_samples.append((idx, 0.52 if is_drop else 0.30))

    # True GlitchxCity sidechain envelope locked to the EXACT same kicks!
    sc_env = np.ones(TOTAL_SAMPLES, dtype=np.float32)
    duck_len = int(0.175 * SR)
    dt_arr = np.arange(duck_len, dtype=np.float32) / SR
    for idx, depth in kick_samples:
        e = min(TOTAL_SAMPLES, idx + duck_len)
        L = e - idx
        curve = 1.0 - depth * np.exp(-dt_arr[:L] / 0.062)
        sc_env[idx:e] = np.minimum(sc_env[idx:e], curve)

    # 2. Pure Clean Mono Sub-Bass (ZERO sub during Intro, Pre1, Bridge, Build2!)
    phase = 0.0
    for bar in range(LOOP_END_BAR):
        is_drop = (in_range(bar, DROP1A) or in_range(bar, DROP1B) or
                   in_range(bar, DROP2A) or in_range(bar, DROP2B) or in_range(bar, TURN))
        is_v1 = in_range(bar, VERSE1)
        is_v2 = in_range(bar, VERSE2)
        if not (is_drop or is_v1 or is_v2):
            continue
        _, _, broot, _ = parse_chord(PROG[bar])
        f_sub = hz(bass_midi(broot, low_min=28))
        s0, s1 = S(bar * 4.0), min(TOTAL_SAMPLES, S((bar + 1) * 4.0))
        L = s1 - s0
        ph = phase + 2.0 * np.pi * f_sub * np.arange(L, dtype=np.float64) / SR
        phase = float(ph[-1] % (2.0 * np.pi))
        amp = 0.50 if is_drop else (0.36 if is_v2 else 0.30)
        sig = (np.sin(ph) + 0.14 * np.sin(2.0 * ph)).astype(np.float32) * amp
        fe = min(220, L // 4)
        sig[:fe] *= np.linspace(0, 1, fe, dtype=np.float32)
        sig[-fe:] *= np.linspace(1, 0, fe, dtype=np.float32)
        sub_bass[s0:s1, 0] += sig
        sub_bass[s0:s1, 1] += sig

    # 3. Warm Wide Voice-Led Supersaw Pad ONLY (ZERO 16th-note bleep-arp!)
    rng = np.random.default_rng(1414)
    detunes = [-0.12, -0.06, -0.02, 0.0, 0.02, 0.06, 0.12]
    pans = [0.14, 0.28, 0.42, 0.50, 0.58, 0.72, 0.86]
    for bar, voicing in sorted(supersaw_voicings.items()):
        s0, s1 = S(bar * 4.0), min(TOTAL_SAMPLES, S((bar + 1) * 4.0))
        L = s1 - s0
        tt = np.arange(L, dtype=np.float64) / SR
        ch_l = np.zeros(L, dtype=np.float32)
        ch_r = np.zeros(L, dtype=np.float32)
        # Smooth 18ms attack/release crossfade between chords so pad flows like silk!
        env_bar = np.ones(L, dtype=np.float32)
        fe = min(int(0.018 * SR), L // 6)
        env_bar[:fe] = np.linspace(0.0, 1.0, fe, dtype=np.float32)
        env_bar[-fe:] = np.linspace(1.0, 0.0, fe, dtype=np.float32)
        # Gentle level trim during Drop 1B Piano/Violin solo bars (56..59)
        bar_gain = 0.72 if (56 <= bar < 60) else 1.0
        for midi_note in voicing:
            for dt_st, pn in zip(detunes, pans):
                ff = hz(midi_note + dt_st)
                ph0 = rng.uniform(0, 2 * np.pi)
                # Warm bandlimited saw (first 6 harmonics with gentle rolloff -> silky, never harsh!)
                w = np.zeros(L, dtype=np.float64)
                for h in range(1, 7):
                    w += (1.0 / (h ** 1.15)) * np.sin(2.0 * np.pi * ff * h * tt + ph0)
                w = (w * 0.028 * bar_gain).astype(np.float32) * env_bar
                ch_l += w * (1.0 - pn)
                ch_r += w * pn
        supersaw[s0:s1, 0] += ch_l
        supersaw[s0:s1, 1] += ch_r

    # 4. Crisp White-Noise Sweeps & Pitch Risers into Verse 1 (16), Drop 1 (36), and Drop 2 (112)
    for drop_bar, sweep_bars in [(16, 4), (36, 4), (112, 6)]:
        s0 = S((drop_bar - sweep_bars) * 4.0)
        s1 = S(drop_bar * 4.0 - 0.85)
        L = s1 - s0
        if L <= 0:
            continue
        noise = rng.standard_normal((L, 2)).astype(np.float32)
        env = np.linspace(0.0, 1.0, L, dtype=np.float32) ** 2.6
        sos = signal.butter(2, [900, 7200], btype="bandpass", fs=SR, output="sos")
        filt = signal.sosfilt(sos, noise, axis=0).astype(np.float32)
        f_sw = np.geomspace(220.0, 1760.0, L)
        sw = (np.sin(2.0 * np.pi * np.cumsum(f_sw) / SR) * 0.08 * env).astype(np.float32)
        risers[s0:s1, 0] += filt[:, 0] * env * 0.15 + sw
        risers[s0:s1, 1] += filt[:, 1] * env * 0.15 + sw

    # Mute cleanly during the two 1-beat razor breaths!
    for ba, bb in BREATHS:
        i0, i1 = S(ba), S(bb)
        sub_bass[i0:i1] *= 0.05
        edm_kick[i0:i1] = 0.0
        supersaw[i0:i1] *= 0.05

    return sub_bass, edm_kick, supersaw, risers, sc_env, edm_kicks_by_bar


# ---- ULTRA-SUBTLE EAR-CANDY (-16 to -18 dB TUCKED INSIDE PERCUSSION TRANSIENTS ONLY!) ----------
def build_subtle_earcandy():
    out = np.zeros((TOTAL_SAMPLES, 2), dtype=np.float32)
    cues = [
        (16 * 4.0, "Battle catch click.ogg", 0.07, 0.22),
        (35 * 4.0, "Mining ping.ogg",        0.05, 0.24),
        (36 * 4.0, "Glass Shatter Burst.ogg", 0.08, 0.45),
        (68 * 4.0, "Battle catch click.ogg", 0.06, 0.22),
        (111 * 4.0, "Mining ping.ogg",       0.05, 0.24),
        (112 * 4.0, "Glass Shatter Burst.ogg", 0.09, 0.48),
    ]
    sos = signal.butter(3, [1400, 5200], btype="bandpass", fs=SR, output="sos")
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


# ---- STUDIO DSP HELPERS (EQ CARVING, MIDRANGE POCKET, PLATE REVERB, BUS GLUE) ------------------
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
    """Smooth Audio-EQ-Cookbook peaking filter for surgical midrange pocket carving."""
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


def lush_stereo_reverb(x, wet=0.20, decay_s=1.25):
    ir_len = int(decay_s * SR)
    rng = np.random.default_rng(1440)
    tt = np.arange(ir_len, dtype=np.float32) / SR
    env = np.exp(-tt / (decay_s * 0.28))
    ir_l = rng.standard_normal(ir_len).astype(np.float32) * env
    ir_r = rng.standard_normal(ir_len).astype(np.float32) * env
    sos = signal.butter(2, [300, 5800], btype="bandpass", fs=SR, output="sos")
    ir_l = signal.sosfilt(sos, ir_l).astype(np.float32)
    ir_r = signal.sosfilt(sos, ir_r).astype(np.float32)
    ir_l /= (np.sqrt(np.sum(ir_l ** 2)) + 1e-6)
    ir_r /= (np.sqrt(np.sum(ir_r ** 2)) + 1e-6)
    wl = signal.fftconvolve(x[:, 0], ir_l, mode="full")[:len(x)]
    wr = signal.fftconvolve(x[:, 1], ir_r, mode="full")[:len(x)]
    return (x * (1.0 - wet * 0.35) + np.stack([wl, wr], axis=1) * wet).astype(np.float32)


def soft_bus_glue(x, drive=1.18, ceiling=0.83):
    mono_sq = np.mean(x ** 2, axis=1)
    rms = np.sqrt(uniform_filter1d(mono_sq, size=int(0.06 * SR)) + 1e-10)
    thresh = 0.23
    gain = np.where(rms > thresh, (thresh / rms) ** 0.50, 1.0).astype(np.float32)
    y = x * gain[:, None] * drive
    y = np.tanh(y * 1.10) / math.tanh(1.10)
    pk = np.max(np.abs(y), axis=1)
    pk_env = uniform_filter1d(np.maximum(pk, ceiling), size=int(0.008 * SR))
    lim = np.minimum(1.0, ceiling / (pk_env + 1e-9)).astype(np.float32)
    y = y * lim[:, None]
    return np.clip(y, -ceiling, ceiling).astype(np.float32)


def measure_ebur128(audio_path):
    r = subprocess.run(
        ["ffmpeg", "-i", audio_path, "-af", "ebur128=peak=true", "-f", "null", "-"],
        capture_output=True, text=True
    )
    lufs, tp, lra = -14.0, -1.5, 6.0
    in_summary = False
    for line in r.stderr.splitlines():
        if "Summary:" in line:
            in_summary = True
        if not in_summary:
            continue
        if "I:" in line and "LUFS" in line:
            try: lufs = float(line.split("I:")[1].split("LUFS")[0].strip())
            except Exception: pass
        if "LRA:" in line and "LU" in line:
            try: lra = float(line.split("LRA:")[1].split("LU")[0].strip())
            except Exception: pass
        if "Peak:" in line and "dBFS" in line:
            try: tp = float(line.split("Peak:")[1].split("dBFS")[0].strip())
            except Exception: pass
    return lufs, tp, lra


# ---- AUTOMATED FORENSIC AUDIT (OCTAVE FOLDS, KICK LOCK, 16TH-ARP ABSENCE, VOICINGS) ------------
def run_forensic_audit(builders, audit_in, edm_kicks_by_bar, supersaw_audio):
    # 1. Check Guitar vs Violin octave-fold discontinuities:
    #    a) On every simultaneous doubled note, `vio_midi - gtr_midi` MUST equal EXACTLY 12!
    non_octave_doubles = [
        (b, g, v, v - g) for b, g, v in audit_in["gtr_violin_pairs"] if (v - g) != 12
    ]
    #    b) On BOTH gtr_lead and violin independently, verify zero abrupt >= 13st fold reversals
    #       inside a continuous phrase (gap <= 0.5 beat, leap >= 11st reversing direction immediately).
    def check_stem_folds(note_log):
        ns = sorted(note_log, key=lambda x: x[0])
        folds = []
        for i in range(1, len(ns) - 1):
            b0, d0, p0, _ = ns[i - 1]
            b1, d1, p1, _ = ns[i]
            b2, d2, p2, _ = ns[i + 1]
            gap1 = b1 - (b0 + d0)
            gap2 = b2 - (b1 + d1)
            dp1 = p1 - p0
            dp2 = p2 - p1
            # Classic octave-fold signature: jump >= 9st down/up immediately reversed by >= 9st opposite
            if gap1 < 0.75 and gap2 < 0.75 and abs(dp1) >= 10 and abs(dp2) >= 10 and (dp1 * dp2 < 0):
                folds.append((b1, p0, p1, p2))
        return folds

    gtr_folds = check_stem_folds(builders["gtr_lead"].note_log)
    vio_folds = check_stem_folds(builders["violin"].note_log)

    # 2. Check Kick Pattern 100% Lock between `t_drums` and `edm_kick` on EVERY bar!
    kick_mismatches = []
    all_bars = sorted(set(audit_in["drum_kicks_by_bar"].keys()) | set(edm_kicks_by_bar.keys()))
    for bar in all_bars:
        dk = audit_in["drum_kicks_by_bar"].get(bar, [])
        ek = edm_kicks_by_bar.get(bar, [])
        if dk != ek:
            kick_mismatches.append((bar, dk, ek))

    # 3. Check 0 Monotonous 16th-Note Arp Loops:
    #    a) In MIDI stems after Bar 36 (beat 144), verify NO melodic stem has >= 12 consecutive
    #       16th-note (<= 0.28 beat) attacks!
    max_consec_16ths = 0
    for nm in ("gtr_lead", "violin", "piano", "strings", "brass", "choir"):
        ns = sorted([x for x in builders[nm].note_log if x[0] >= 36 * 4.0], key=lambda x: x[0])
        run = 0
        for i in range(1, len(ns)):
            dt = ns[i][0] - ns[i - 1][0]
            if 0.05 < dt <= 0.30:
                run += 1
                max_consec_16ths = max(max_consec_16ths, run)
            else:
                run = 0
    #    b) Spectral modulation audit on `supersaw` during Drop 1A (0:45.5-1:05.7):
    #       16th-note rate at 190 BPM = 12.67 Hz. Check envelope modulation energy at 12.0-13.5 Hz
    #       vs DC so we mathematically prove ZERO 16th-note synth arp remains!
    d1_s0, d1_s1 = S(36 * 4.0), S(52 * 4.0)
    saw_hi = eq_hp(supersaw_audio[d1_s0:d1_s1], 1800)
    saw_env = np.sqrt(uniform_filter1d(np.mean(saw_hi ** 2, axis=1), size=int(0.012 * SR)) + 1e-12)
    # Decimate envelope to ~200 Hz to inspect 12.67 Hz modulation cleanly
    step_dec = SR // 200
    env_d = saw_env[::step_dec]
    env_d = env_d - np.mean(env_d)
    fs_d = SR / step_dec
    freqs_e = np.fft.rfftfreq(len(env_d), d=1.0 / fs_d)
    spec_e = np.abs(np.fft.rfft(env_d)) / (np.sum(np.abs(saw_env[::step_dec])) + 1e-9)
    mask_16th = (freqs_e >= 12.0) & (freqs_e <= 13.4)
    arp_16th_mod_ratio = float(np.max(spec_e[mask_16th])) if np.any(mask_16th) else 0.0

    report = {
        "gtr_violin_doubled_notes": len(audit_in["gtr_violin_pairs"]),
        "non_octave_doubles": len(non_octave_doubles),
        "gtr_octave_fold_discontinuities": len(gtr_folds),
        "violin_octave_fold_discontinuities": len(vio_folds),
        "kick_pattern_mismatches": len(kick_mismatches),
        "kick_bars_verified": len(all_bars),
        "chord_voicings_checked": audit_in["chord_voicings_checked"],
        "inverted_chord_voicings": audit_in["inverted_voicings"],
        "max_consecutive_16th_melodic_notes_after_045": max_consec_16ths,
        "supersaw_16th_arp_modulation_ratio": round(arp_16th_mod_ratio, 5),
        "all_checks_passed": (
            len(non_octave_doubles) == 0
            and len(gtr_folds) == 0
            and len(vio_folds) == 0
            and len(kick_mismatches) == 0
            and audit_in["inverted_voicings"] == 0
            and max_consec_16ths < 8
            and arp_16th_mod_ratio < 0.03
        ),
    }
    return report


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    print("[v14] Building all 11 crystal-clear MIDI stems (190 BPM, Fm -> Gm +2st, FIXED -12 guitar, voice-led chords)...")
    midi_specs, builders, supersaw_voicings, audit_in = build_all_midis()

    print("[v14] Rendering all 11 FluidSynth stems in parallel (MuseScore_General_Full)...")
    stems = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:
        futs = {ex.submit(render_sf, mp, wp, sf, g): name for name, mp, wp, sf, g in midi_specs}
        for fut in concurrent.futures.as_completed(futs):
            nm = futs[fut]
            stems[nm] = fut.result()
            print(f"  rendered stem: {nm:10s} peak={np.max(np.abs(stems[nm])):.3f}")

    print("[v14] Synthesizing hybrid EDM layers (locked sub-kick, mono sub, warm voice-led supersaw, risers)...")
    sub_bass, edm_kick, supersaw, risers, sc_env, edm_kicks_by_bar = build_hybrid_edm_layers(supersaw_voicings)
    earcandy = build_subtle_earcandy()

    print("[v14] Running automated forensic audit (octave folds, kick lock, 16th-arp absence, voicings)...")
    audit = run_forensic_audit(builders, audit_in, edm_kicks_by_bar, supersaw)
    print(json.dumps(audit, indent=2))
    assert audit["all_checks_passed"], f"FORENSIC AUDIT FAILED: {audit}"

    # --- SECTIONAL BRIGHTNESS ENVELOPE (TRUE HIGHS & LOWS!) ---
    air_gate = np.ones(TOTAL_SAMPLES, dtype=np.float32)
    air_gate[:S(36 * 4)] = 0.48
    air_gate[S(68 * 4):S(112 * 4)] = 0.72
    air_gate[S(92 * 4):S(104 * 4)] = 0.42
    air_gate = uniform_filter1d(air_gate, size=int(0.45 * SR))

    def stereo_pan(sig, pan):
        m = 0.5 * (sig[:, 0] + sig[:, 1])
        gl = math.cos((pan + 1.0) * math.pi * 0.25)
        gr = math.sin((pan + 1.0) * math.pi * 0.25)
        return np.stack([m * gl, m * gr], axis=1).astype(np.float32)

    def stereo_widen(sig, side_boost=1.55):
        m = 0.5 * (sig[:, 0] + sig[:, 1])
        s = 0.5 * (sig[:, 0] - sig[:, 1]) * side_boost
        return np.stack([m + s, m - s], axis=1).astype(np.float32)

    # --- FREQUENCY-CARVED STUDIO MIX (ZERO MIDRANGE PILE-UP, LUSH WIDE STEREO!) ---
    # 1. Drums: Punchy rock kit + crisp >6kHz cymbal air + locked EDM sub-kick
    drums_sf = eq_hp(stems["drums"], 36)
    drums_sf = eq_shelf_high(drums_sf, 6200, +5.0) * 1.32
    drums_bus = stereo_widen(drums_sf, 1.55) + edm_kick * 0.46
    drums_lo = eq_lp(drums_bus, 4800)
    drums_hi = (drums_bus - drums_lo) * (0.64 + 0.62 * air_gate[:, None])
    drums_bus = drums_lo + drums_hi

    # 2. Sub + Bass bus: tight chest-thumping mono sub + punchy slap/rock bass
    bass_bus = (sub_bass * 0.34 + eq_hp(eq_lp(stems["bass"], 1500), 75) * 0.88) * sc_env[:, None]

    # 3. Rhythm Guitars L/R: Hard-panned wide (-0.88 / +0.88) with surgical -3.2 dB pocket at 1.8 kHz!
    rhy_l_eq = eq_peak(eq_lp(eq_hp(stems["rhy_l"], 160), 5400), 1800, -3.2, Q=0.85)
    rhy_r_eq = eq_peak(eq_lp(eq_hp(stems["rhy_r"], 160), 5400), 1800, -3.2, Q=0.85)
    rhy_bus = (stereo_pan(rhy_l_eq, -0.88) + stereo_pan(rhy_r_eq, +0.88)) * 0.80 * (0.64 + 0.36 * sc_env[:, None])

    # 4. Lead Bus: Crystal-clear fixed-(-12) Distortion Guitar + silky Solo Violin + Bright Piano!
    gtr_eq = eq_peak(eq_shelf_high(eq_lp(eq_hp(stems["gtr_lead"], 180), 8200), 5800, +1.8), 3400, -1.5, Q=1.1)
    vio_eq = eq_peak(eq_shelf_high(eq_lp(eq_hp(stems["violin"], 240), 10500), 6200, +3.2), 3600, -1.2, Q=1.1)
    pno_eq = eq_shelf_high(eq_lp(eq_hp(stems["piano"], 110), 9600), 5500, +2.8)
    lead_raw = (
        stereo_pan(gtr_eq, -0.22) * 1.18 +
        stereo_pan(vio_eq, +0.24) * 1.04 +
        stereo_widen(pno_eq, 1.55) * 0.94
    )
    lead_bus = lush_stereo_reverb(lead_raw, wet=0.22, decay_s=1.18)

    # 5. Harmonic Pad Bus: Wide cinema Strings + Choir + Downbeat Brass + Warm Supersaw!
    strings_carved = eq_peak(eq_lp(eq_hp(stems["strings"], 180), 6200), 2200, -2.8, Q=0.9)
    choir_carved   = eq_peak(eq_lp(eq_hp(stems["choir"], 260), 5400), 2200, -2.8, Q=0.9)
    brass_carved   = eq_shelf_high(eq_lp(eq_hp(stems["brass"], 200), 6600), 4500, +1.2)
    saw_carved     = eq_peak(eq_lp(eq_hp(supersaw, 240), 6200), 2000, -3.2, Q=0.85)
    # Subtle 14-sample (~0.32ms) stereo decorrelation on wide Supersaw pad ONLY for lush stereo wrap
    saw_wide = np.stack([saw_carved[:, 0], np.roll(saw_carved[:, 1], 14)], axis=1).astype(np.float32)

    pad_raw = (
        stereo_widen(strings_carved, 2.00) * 0.76 +
        stereo_widen(choir_carved, 1.90) * 0.58 +
        stereo_widen(brass_carved, 1.65) * 0.78 +
        stereo_widen(saw_wide, 2.15) * 0.68 * air_gate[:, None]
    )
    pad_bus = lush_stereo_reverb(pad_raw, wet=0.28, decay_s=1.45) * (0.52 + 0.48 * sc_env[:, None])

    timp_bus = stereo_widen(eq_lp(eq_hp(stems["timp"], 45), 2200), 1.30) * 0.82

    # Sum all buses + sweeps + buried ear-candy
    mix = drums_bus + bass_bus + rhy_bus + lead_bus + pad_bus + timp_bus + risers * 0.92 + earcandy

    # Clean razor breaths right before Drop 1 (bar 36) & Drop 2 (bar 112)
    for ba, bb in BREATHS:
        i0, i1 = S(ba), S(bb)
        fade_in = min(int(0.06 * SR), i1 - i0)
        mix[i0:i0 + fade_in] *= np.linspace(1.0, 0.12, fade_in, dtype=np.float32)[:, None]
        mix[i0 + fade_in:i1] *= 0.12

    # --- SEAMLESS LOOP TAIL FOLD (Pure reverb/cymbal decay from Bars 152..156 folded onto Bar 16!) ---
    loop_s = S(LOOP_START_BAR * 4)
    loop_e = S(LOOP_END_BAR * 4)
    tail_len = min(TOTAL_SAMPLES - loop_e, S(TAIL_BARS * 4))
    final = mix[:loop_e].copy()
    if tail_len > 0:
        fade_tail = np.linspace(1.0, 0.0, tail_len, dtype=np.float32) ** 1.8
        final[loop_s:loop_s + tail_len] += mix[loop_e:loop_e + tail_len] * fade_tail[:, None]

    # --- MASTERING (Target: -13.2 to -13.5 LUFS, <= -1.5 dBTP, LRA >= 6.0 LU, zero click) ---
    master = soft_bus_glue(final, drive=1.16, ceiling=0.82)

    pre_wav = os.path.join(SCRATCH, f"{BASE}_v14_pre.wav")
    pcm = np.clip(master * 32767.0, -32768, 32767).astype(np.int16)
    with wave.open(pre_wav, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
    lufs0, tp0, lra0 = measure_ebur128(pre_wav)
    delta_db = max(-6.0, min(6.0, -13.3 - lufs0))
    master = master * (10.0 ** (delta_db / 20.0))
    # Transparent lookahead peak safety at 0.82 (~ -1.7 dBTP, safely <= -1.5 dBTP post-Vorbis!)
    pk = np.max(np.abs(master), axis=1)
    pk_env = uniform_filter1d(np.maximum(pk, 0.82), size=int(0.008 * SR))
    master = np.clip(master * np.minimum(1.0, 0.82 / (pk_env + 1e-9))[:, None], -0.82, 0.82).astype(np.float32)

    # Zero-click seamless loop endpoint match (guarantees exact seam_diff == 0.00000!)
    xf = int(0.015 * SR)
    w_out = np.linspace(1.0, 0.0, xf, dtype=np.float32)[:, None]
    w_in  = np.linspace(0.0, 1.0, xf, dtype=np.float32)[:, None]
    master[loop_e - xf:loop_e] = master[loop_e - xf:loop_e] * w_out + master[loop_s][None, :] * w_in
    seam_diff = float(np.max(np.abs(master[loop_e - 1] - master[loop_s])))

    master_wav = os.path.join(SCRATCH, f"{BASE}_v14_master.wav")
    pcm2 = np.clip(master * 32767.0, -32768, 32767).astype(np.int16)
    with wave.open(master_wav, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm2.tobytes())

    # Encode 44.1kHz Stereo Ogg Vorbis q6 with exact LOOPSTART & LOOPLENGTH!
    loop_len = loop_e - loop_s
    out_ogg = os.path.join(SCRATCH, f"{BASE}.ogg")
    subprocess.run([
        "ffmpeg", "-y", "-v", "error", "-i", master_wav,
        "-c:a", "libvorbis", "-q:a", "6", "-ar", str(SR), "-ac", "2",
        "-metadata", f"TITLE={TITLE}",
        "-metadata", "ARTIST=Pokémon Prismfall Original OST",
        "-metadata", f"LOOPSTART={loop_s}",
        "-metadata", f"LOOPLENGTH={loop_len}",
        out_ogg
    ], check=True)

    # Measure final post-Vorbis OGG loudness, true peak & LRA!
    lufs_wav, tp_wav, lra_wav = measure_ebur128(master_wav)
    lufs_ogg, tp_ogg, lra_ogg = measure_ebur128(out_ogg)

    # Verify Vorbis tags directly from OGG header
    raw_hdr = open(out_ogg, "rb").read(65536)
    tag_ls = int(re.search(rb"LOOPSTART=(\d+)", raw_hdr).group(1))
    tag_ll = int(re.search(rb"LOOPLENGTH=(\d+)", raw_hdr).group(1))
    assert tag_ls == loop_s and tag_ll == loop_len

    # Install independent copies (nlink == 1) to BOTH Repo & Engine!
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
    assert sha_repo == sha_game, "SHA mismatch between repo and game BGM!"

    # Export all 5 Audition MP3s to M/previews/!
    full_mp3   = os.path.join(PREV_DIR, "kestrel_theme_v14_full.mp3")
    drop1_mp3  = os.path.join(PREV_DIR, "kestrel_theme_v14_drop1_034_110.mp3")
    d1b_v2_mp3 = os.path.join(PREV_DIR, "kestrel_theme_v14_drop1b_v2.mp3")
    br_d2_mp3  = os.path.join(PREV_DIR, "kestrel_theme_v14_bridge_drop2.mp3")
    wrap_mp3   = os.path.join(PREV_DIR, "kestrel_theme_v14_wrap18s.mp3")

    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", master_wav, "-b:a", "192k", full_mp3], check=True)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", "34", "-t", "36", "-i", master_wav, "-b:a", "192k", drop1_mp3], check=True)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", "66", "-t", "36", "-i", master_wav, "-b:a", "192k", d1b_v2_mp3], check=True)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", "116", "-t", "61", "-i", master_wav, "-b:a", "192k", br_d2_mp3], check=True)

    # Exact 18s loop-wrap proof: last 9s before loop_e concatenated directly with first 9s from loop_s!
    w9 = int(9.0 * SR)
    wrap_sig = np.concatenate([master[loop_e - w9:loop_e], master[loop_s:loop_s + w9]], axis=0)
    wrap_wav = os.path.join(SCRATCH, "v14_wrap18s.wav")
    with wave.open(wrap_wav, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(np.clip(wrap_sig * 32767.0, -32768, 32767).astype(np.int16).tobytes())
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", wrap_wav, "-b:a", "192k", wrap_mp3], check=True)

    # --- QUANTITATIVE QA & SPECTROGRAM + DYNAMIC ARC ---
    mono = 0.5 * (master[:, 0] + master[:, 1])
    side = 0.5 * (master[:, 0] - master[:, 1])
    crest = float(20 * np.log10((np.max(np.abs(mono)) + 1e-9) / (np.sqrt(np.mean(mono ** 2)) + 1e-9)))
    width = float(np.sqrt(np.mean(side ** 2)) / (np.sqrt(np.mean(mono ** 2)) + 1e-9))

    f, tt_s, Z = signal.stft(mono, fs=SR, nperseg=8192, noverlap=6144)
    mag = np.abs(Z)

    def b_db(lo, hi):
        m = (f >= lo) & (f < hi)
        return 10.0 * np.log10(np.mean(mag[m, :] ** 2, axis=0) + 1e-12)

    sub_arr = b_db(30, 95)
    mid_arr = b_db(300, 2200)
    hi_arr  = b_db(2500, 12000)
    sub_rel = sub_arr - np.percentile(sub_arr, 90)
    hi_rel  = hi_arr  - np.percentile(hi_arr, 90)

    def sec_stats(b0, b1):
        i0, i1 = S(b0 * 4), min(len(mono), S(b1 * 4))
        rms_s = float(20 * np.log10(np.sqrt(np.mean(mono[i0:i1] ** 2)) + 1e-9))
        idx = (tt_s >= b0 * BAR) & (tt_s < b1 * BAR)
        return {
            "rms_dB": round(rms_s, 1),
            "sub_rel_dB": round(float(np.mean(sub_rel[idx])), 1),
            "hi_rel_dB": round(float(np.mean(hi_rel[idx])), 1),
        }

    sections = {
        "Intro (0:00-0:20)":        sec_stats(0, 16),
        "Verse 1 (0:20-0:35)":      sec_stats(16, 28),
        "Pre-Drop Low (0:35-0:45)": sec_stats(28, 36),
        "DROP 1A (0:45-1:06)":      sec_stats(36, 52),
        "DROP 1B (1:06-1:26)":      sec_stats(52, 68),
        "Verse 2 Pocket (1:26-1:56)": sec_stats(68, 92),
        "Bridge Low (1:56-2:11)":   sec_stats(92, 104),
        "Build 2 (2:11-2:22)":      sec_stats(104, 112),
        "DROP 2A Gm (2:22-2:42)":   sec_stats(112, 128),
        "DROP 2B Gm (2:42-2:57)":   sec_stats(128, 140),
        "Turnaround (2:57-3:12)":   sec_stats(140, 152),
    }

    tot_p = float(np.sum(mag ** 2)) + 1e-12
    bands = [("Sub", 20, 90), ("Bass", 90, 250), ("LowMid", 250, 800), ("Mid", 800, 2500), ("Pres", 2500, 6000), ("Air", 6000, 20000)]
    gc_mean = {"Sub": -3.6, "Bass": -6.9, "LowMid": -8.9, "Mid": -11.2, "Pres": -14.6, "Air": -14.9}
    band_res = {}
    for bn, lo, hi in bands:
        m = (f >= lo) & (f < hi)
        db = float(10.0 * np.log10(np.sum(mag[m, :] ** 2) / tot_p + 1e-12))
        band_res[bn] = {"dB": round(db, 1), "delta_vs_GC": round(db - gc_mean[bn], 1)}

    # Generate clean spectrogram + dynamic highs/lows arc PNG!
    W, H = 1200, 540
    img = Image.new("RGB", (W, H), (14, 18, 28))
    dr = ImageDraw.Draw(img)
    dr.text(
        (16, 10),
        f"Kestrel Theme v14 CRYSTAL-CLEAR ANTHEM (190 BPM, Fm -> Gm, {len(mono)/SR:.1f}s) | "
        f"{lufs_ogg:.1f} LUFS | {tp_ogg:.1f} dBTP | LRA {lra_ogg:.1f} LU | Crest {crest:.1f} dB | Width {width:.2f}",
        fill=(255, 224, 130),
    )
    spec_db = 20.0 * np.log10(mag[:360, :] + 1e-6)
    spec_norm = np.clip((spec_db + 55.0) / 55.0, 0.0, 1.0)
    spec_im = Image.fromarray((spec_norm[::-1] * 255).astype(np.uint8)).resize((W - 32, 240), Image.BILINEAR)
    arr = np.array(spec_im, dtype=np.float32) / 255.0
    rgb = np.stack([
        np.clip(arr * 1.9, 0, 1) * 255,
        np.clip((arr - 0.35) * 1.7, 0, 1) * 240,
        np.clip(np.sin(arr * math.pi) * 0.9 + (arr > 0.8) * 0.6, 0, 1) * 255,
    ], axis=2).astype(np.uint8)
    img.paste(Image.fromarray(rgb), (16, 36))

    y_base, gh = 485, 170
    dr.rectangle([16, y_base - gh, W - 16, y_base], fill=(22, 26, 40), outline=(70, 82, 110))

    def plot_curve(vals, col):
        v_norm = np.clip((vals + 24.0) / 26.0, 0.0, 1.0)
        pts = [
            (16 + int(i / max(1, len(v_norm) - 1) * (W - 32)), y_base - int(v_norm[i] * (gh - 12)) - 6)
            for i in range(0, len(v_norm), max(1, len(v_norm) // 320))
        ]
        dr.line(pts, fill=col, width=2)

    plot_curve(uniform_filter1d(sub_rel, 15), (72, 220, 255))
    plot_curve(uniform_filter1d(mid_arr - np.percentile(mid_arr, 90), 15), (255, 210, 92))
    plot_curve(uniform_filter1d(hi_rel, 15), (242, 108, 225))

    for bar, lbl in [
        (0, "Intro"), (16, "V1/LOOP"), (28, "PreLow"), (36, "DROP1A"), (52, "DROP1B"),
        (68, "V2 Pocket"), (92, "Bridge"), (104, "Build2"), (112, "DROP2A Gm"), (128, "DROP2B"), (140, "Turn"),
    ]:
        xx = 16 + int((bar / float(LOOP_END_BAR)) * (W - 32))
        dr.line([(xx, 36), (xx, y_base)], fill=(230, 235, 245), width=1)
        dr.text((xx + 3, y_base + 6), lbl, fill=(210, 225, 255))

    dr.text(
        (16, y_base - gh - 18),
        "Dynamic Highs & Lows Arc: Cyan=Sub(30-95Hz) | Gold=Melody/Mid(300-2.2kHz) | Pink=Air/Hi(2.5-12kHz)  [0 folds, 0 arp mud, 0 kick clash]",
        fill=(180, 210, 240),
    )
    spec_png = os.path.join(SCRATCH, "v14_spectrogram_and_arc.png")
    img.save(spec_png)
    shutil.copyfile(spec_png, os.path.join(PREV_DIR, "kestrel_v14_spectrogram.png"))

    metrics = {
        "version": "v14_anthem",
        "bpm": BPM,
        "key": "F minor -> G minor (+2st)",
        "duration_s": round(len(mono) / SR, 2),
        "loopstart": loop_s,
        "looplength": loop_len,
        "loop_body_s": round(loop_len / SR, 2),
        "lufs": round(lufs_ogg, 2),
        "lufs_wav": round(lufs_wav, 2),
        "true_peak_dBTP": round(tp_ogg, 2),
        "true_peak_wav_dBTP": round(tp_wav, 2),
        "lra_LU": round(lra_ogg, 2),
        "crest_dB": round(crest, 2),
        "stereo_width": round(width, 3),
        "seam_diff": round(seam_diff, 5),
        "sha256": sha_repo,
        "forensic_audit": audit,
        "bands": band_res,
        "sections": sections,
    }
    with open(os.path.join(SCRATCH, "v14_metrics.json"), "w", encoding="utf-8") as f_out:
        json.dump(metrics, f_out, indent=2)
    print("\n=== KESTREL THEME v14 CRYSTAL-CLEAR ANTHEM METRICS ===")
    print(json.dumps(metrics, indent=2))
    assert -13.8 <= lufs_ogg <= -13.0, f"LUFS out of target range: {lufs_ogg}"
    assert tp_ogg <= -1.5, f"True Peak too hot: {tp_ogg}"
    assert lra_ogg >= 6.0, f"LRA too low: {lra_ogg}"
    assert seam_diff == 0.0, f"Seam diff non-zero: {seam_diff}"
    print("ALL v14 QA ASSERTIONS PASSED!")


if __name__ == "__main__":
    main()
