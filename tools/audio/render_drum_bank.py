"""Render one-shot drum samples from an SF2 kit into a .npz bank (note -> velocity layers)."""
import os, struct, subprocess, sys, wave
import numpy as np

SR = 44100
TPQ = 480

def vlq(v):
    b = [v & 0x7F]; v >>= 7
    while v:
        b.append((v & 0x7F) | 0x80); v >>= 7
    return bytes(reversed(b))

def render_bank(sf2, out_npz, notes, vels=(60, 90, 120), spacing_s=2.5, prog=0, chan=0, tmp='/tmp/drumbank'):
    os.makedirs(tmp, exist_ok=True)
    bpm = 60.0  # 1 beat = 1 s
    ev = []
    ev.append((0, bytes([0xC0 | chan, prog])))
    ev.append((0, bytes([0xB0 | chan, 7, 127])))
    order = []
    t = 0.5
    for nt in notes:
        for v in vels:
            tick = int(t * TPQ)
            ev.append((tick, bytes([0x90 | chan, nt, v])))
            ev.append((tick + int(2.0 * TPQ), bytes([0x80 | chan, nt, 0])))
            order.append((nt, v, t))
            t += spacing_s
    ev.sort(key=lambda e: e[0])
    data = bytearray(b'\x00\xFF\x51\x03' + int(1_000_000).to_bytes(3, 'big'))
    last = 0
    for tick, pl in ev:
        data += vlq(tick - last) + pl
        last = tick
    data += vlq(TPQ) + b'\xFF\x2F\x00'
    mid = os.path.join(tmp, 'bank.mid')
    with open(mid, 'wb') as f:
        f.write(b'MThd' + struct.pack('>IHhh', 6, 0, 1, TPQ) + b'MTrk' + struct.pack('>I', len(data)) + bytes(data))
    wav = os.path.join(tmp, 'bank.wav')
    subprocess.run(['fluidsynth', '-ni', '-q', '-r', str(SR), '-g', '0.8', '-R', '0', '-C', '0', '-F', wav, sf2, mid],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    with wave.open(wav, 'rb') as w:
        raw = w.readframes(w.getnframes())
    x = np.frombuffer(raw, dtype=np.int16).astype(np.float32).reshape(-1, 2) / 32768.0
    bank = {}
    for nt, v, t0 in order:
        a = int(t0 * SR)
        seg = x[a:a + int(spacing_s * SR) - 10].copy()
        # trim trailing silence
        env = np.max(np.abs(seg), axis=1)
        nz = np.nonzero(env > 1e-4)[0]
        end = (nz[-1] + 1) if len(nz) else 1
        seg = seg[:end]
        bank[f'n{nt}_v{v}'] = seg
    np.savez_compressed(out_npz, **bank)
    return bank

if __name__ == '__main__':
    sf2 = sys.argv[1]
    out = sys.argv[2]
    notes = [35, 36, 37, 38, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 55, 57, 59]
    bank = render_bank(sf2, out, notes)
    for k, v in bank.items():
        pk = float(np.max(np.abs(v))) if len(v) else 0
        print(f'{k:10s} len={len(v)/SR:5.2f}s peak={pk:.3f}')
