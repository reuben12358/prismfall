#!/usr/bin/env python3
"""mapgen/layouts/bulkheads_postgame.py — Bespoke Post-Credits Blown Bulkheads for Maps 680 & 405 (REVIEW 45).

Replaces the placeholder borrowed graphic (`pf_oa_nadir` on empty dirt) on Map 680 (The Rootdeep ->
Black Site 699) and the invisible north-wall touch trigger on Map 405 (Strade Works Drafting Vault ->
Engine Core 406) with real integrated map architecture + switch-160 sealed/blown bulkhead states:

  - Map 680 (TS 57) @ (41, 21): Anchors `pf_minemouth` (3x3) at (40, 19) flush against the northern
    stone silo base (y=18), flanked by steel conduit (`lm_junk2`) & rubble. Pre-credits (`switch 160`
    OFF) renders a sealed steel blast-shutter (`lm_pdoor` 25935); post-credits (`switch 160` ON)
    blows open (`lm_pdoor_open` 25936) with glowing floor fracture, stone rubble, and hot slag debris.
  - Map 405 (TS 59) @ (12, 2): Replaces the narrow cabinet (`lm_sdoor`) at (11..13, 0..2) with a
    massive riveted circular vault bulkhead (`lm_vault` 3x3 at (11, 0)) flush between the yellow
    containment capsules at x=10, 14. Base (12, 2) stays passable (`lm_pdoor_open` 25936 on L1) so
    both Ch16's `Engine Core door` and post-credits `Engine Core bulkhead` trigger cleanly; pre-credits
    draws intact vault plate `26003`, post-credits (`switch 160` ON) blows open to `25936` with a
    scorched fracture across the vault wheel and blasted rubble flanking (12, 3).

Usage:
    python3 mapgen/layouts/bulkheads_postgame.py [--compile] [--proof /tmp/qa_bulkheads_after.jpg]
"""
import os
import sys
import numpy as np
import yaml
from PIL import Image, ImageDraw

LAY_DIR = os.path.dirname(os.path.abspath(__file__))
HERE = os.path.dirname(LAY_DIR)
ROOT = os.path.dirname(HERE)
for _p in (HERE, LAY_DIR):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import rkit as K
import rcompose as RC
import render as R
import passguard as PG
import build as B
import rmarshal as M
import storylayer as SL
import story_zzz_new_story_lines as NSL


def patch_680_raw():
    """Embed `pf_minemouth` (3x3) at (40, 19) + steel conduit/rubble into mapgen/data/raw/680.npy."""
    p = os.path.join(HERE, 'data', 'raw', '680.npy')
    L = np.load(p).astype(np.int32)
    tid = 57
    mm = RC.resolve(np.array(K.STAMPS['pf_minemouth']['layers'], dtype=np.int32), tid)
    for dy in range(3):
        for dx in range(3):
            xx, yy = 40 + dx, 19 + dy
            if int(mm[1, dy, dx]):
                L[1, yy, xx] = int(mm[1, dy, dx])
            if int(mm[2, dy, dx]):
                L[2, yy, xx] = int(mm[2, dy, dx])
    # Seal upper doorway interior (41, 20) with solid pitch-black cv_pit0 (pas=15, pri=0) so nobody can
    # clip behind the welded shutter from (41, 19) or walk out the rear of the tunnel mouth!
    pit0 = int(RC.resolve(np.array(K.STAMPS['cv_pit0']['layers'], dtype=np.int32), tid)[0, 0, 0])
    L[1, 20, 41] = pit0
    # Clamp steel conduit beside eastern stone jamb & subtle rubble at base
    junk2 = int(RC.resolve(np.array(K.STAMPS['lm_junk2']['layers'], dtype=np.int32), tid)[1, 0, 0])
    L[1, 20, 43] = junk2
    L[2, 20, 43] = 0
    # Clear stray dirt/grass clutter directly inside the stone archway top row (41, 19) so arch sits cleanly
    L[1, 19, 41] = 0
    L[1, 19, 42] = 0
    # Subtle stone rubble anchoring western archway base (keeping (39, 21) walkable!)
    L[2, 21, 39] = 23775  # L_rubble0 (pas=0)
    np.save(p, L.astype(np.int16))
    print(f'Updated {p} with pf_minemouth @ (40,19) + steel conduit @ (43,20)')


def patch_405_raw():
    """Replace narrow cabinet at (11..13, 0..2) with `lm_vault` (3x3) at (11, 0) in mapgen/data/raw/405.npy."""
    p = os.path.join(HERE, 'data', 'raw', '405.npy')
    L = np.load(p).astype(np.int32)
    tid = 59
    vlt = RC.resolve(np.array(K.STAMPS['lm_vault']['layers'], dtype=np.int32), tid)
    for dy in range(3):
        for dx in range(3):
            xx, yy = 11 + dx, 0 + dy
            if dy < 2:
                # Clear old narrow cabinet & mini-consoles on L2, stamp top & mid vault plating
                L[2, yy, xx] = int(vlt[2, dy, dx])
            else:
                # Bottom row y=2: solid steel vault jambs at x=11, 13; passable open breach (25936) at x=12!
                L[2, yy, xx] = 0
                if dx == 1:
                    L[1, yy, xx] = 25936  # lm_pdoor_open (pas=0 — covered by event tile 26003 pre-credits!)
                else:
                    L[1, yy, xx] = int(vlt[1, dy, dx])  # 26002 / 26004 (pas=15)
    np.save(p, L.astype(np.int16))
    print(f'Updated {p} with lm_vault (3x3) @ (11,0) and passable core breach @ (12,2)')


def patch_specs():
    """Patch 680 & 405 bulkhead events and 106 Hesper Vane from story_zzz_new_story_lines.py."""
    from story_zzz_early_faces import spec_of
    SL.patch('680_the_rootdeep.yaml', 680, NSL.NEW[680], tag=NSL.TAG)
    SL.patch('405_strade_works_drafting_vault.yaml', 405, NSL.NEW[405], tag=NSL.TAG)
    f106 = spec_of(106)
    SL.patch(f106, 106, [], pages={'Hesper Vane': NSL.FULL[(106, 'Hesper Vane')]}, tag=NSL.TAG)
    print(f'Patched specs for 680, 405, and {f106} cleanly.')


def compile_targeted(mids):
    """Prepare ALL specs (so every cross-map `link:` resolves 100%!) and compile ONLY `mids`
    into maps_out/Data/MapNNN.rxdata (never touches MapInfos.rxdata or PBS)."""
    import glob
    mids_set = set(mids)
    ctx = B.Ctx()
    targets = {}
    for sp in sorted(glob.glob(os.path.join(HERE, 'specs', '*.yaml'))):
        for chunk in open(sp, encoding='utf-8').read().split('\n---\n'):
            doc = yaml.safe_load(chunk)
            if isinstance(doc, dict) and 'id' in doc:
                doc['_file'] = os.path.basename(sp)
                B.prepare(doc, ctx)
                if doc['id'] in mids_set:
                    targets[doc['id']] = doc
    out_dir = os.path.join(ROOT, 'maps_out', 'Data')
    for mid in sorted(mids_set):
        s = targets[mid]
        m = B.build_map(s, ctx)
        out_path = os.path.join(out_dir, f'Map{mid:03d}.rxdata')
        M.dump_file(m, out_path)
        m2 = M.load_file(out_path)
        assert m2.width == m.width and m2.height == m.height and len(m2.events) == len(m.events)
        print(f'  [COMPILED] Map{mid:03d}.rxdata  {m2.width}x{m2.height}  ts={m2.tileset_id}  events={len(m2.events)}')
    unresolved = [w for w in ctx.warnings if 'unresolved link' in w]
    assert not unresolved, f'Unresolved links detected: {unresolved}'
    assert getattr(ctx, 'material_bad', 0) == 0, 'material_check failed!'
    assert getattr(ctx, 'slab_bad', 0) == 0, 'slab_check failed!'
    assert getattr(ctx, 'pass_bad', 0) == 0, 'pass_check failed!'
    print(f'  [COMPILE-OK] {len(targets)} targeted maps compiled cleanly (0 unresolved links, 0 material/slab/pass errors).')


def _render_state_crop(mid, fn, center, sw160_on):
    """Render a 1:1 mood-toned crop around `center` using real R.render(events=True),
    promoting switch-160 event pages when sw160_on=True so both states are 100% authentic."""
    sp = yaml.safe_load(open(os.path.join(HERE, 'specs', fn), encoding='utf-8'))
    rm = M.load_file(os.path.join(ROOT, 'maps_out', 'Data', f'Map{mid:03d}.rxdata'))
    if sw160_on:
        for ev in rm.events.values():
            sw_pages = [p for p in ev.pages if getattr(p.condition, 'switch1_valid', False) and getattr(p.condition, 'switch1_id', 0) == 160]
            if sw_pages:
                p = sw_pages[-1]
                p.condition.switch1_valid = False
                ev.pages = [p]
    base = R.render(rm, events=True)
    mood = R.mood(base, sp.get('tone'), sp.get('fog')).convert('RGB')
    cx, cy = center
    x0, y0 = max(0, cx - 6), max(0, cy - 4)
    x1, y1 = min(rm.width - 1, cx + 6), min(rm.height - 1, cy + 5)
    return mood.crop((x0 * 32, y0 * 32, (x1 + 1) * 32, (y1 + 1) * 32))


def render_proof(out_path='/tmp/qa_bulkheads_after.jpg'):
    """Render 4-panel proof sheet: 680 Pre-Credits Sealed, 680 Post-Credits Blown Open,
    405 Pre-Credits Sealed, 405 Post-Credits Blown Open."""
    panels = [
        ('680 Rootdeep [PRE-CREDITS: Sealed Steel Bulkhead]',  _render_state_crop(680, '680_the_rootdeep.yaml', (41, 21), False)),
        ('680 Rootdeep [POST-CREDITS S160: Blown Open]',       _render_state_crop(680, '680_the_rootdeep.yaml', (41, 21), True)),
        ('405 Drafting Vault [PRE-CREDITS: Sealed Vault]',     _render_state_crop(405, '405_strade_works_drafting_vault.yaml', (12, 2), False)),
        ('405 Drafting Vault [POST-CREDITS S160: Blown Open]', _render_state_crop(405, '405_strade_works_drafting_vault.yaml', (12, 2), True)),
    ]
    pw = max(p[1].width for p in panels)
    ph = max(p[1].height for p in panels)
    pad, hdr = 12, 24
    cv = Image.new('RGB', (pad + 2 * (pw + pad), pad + 2 * (hdr + ph + pad)), (16, 17, 22))
    dr = ImageDraw.Draw(cv)
    for idx, (lbl, im) in enumerate(panels):
        r, c = divmod(idx, 2)
        ox = pad + c * (pw + pad)
        oy = pad + r * (hdr + ph + pad)
        dr.text((ox, oy + 4), lbl, fill=(255, 225, 140))
        cv.paste(im, (ox + (pw - im.width) // 2, oy + hdr + (ph - im.height) // 2))
    for q in (86, 80, 74):
        cv.save(out_path, format='JPEG', quality=q, optimize=True)
        sz = os.path.getsize(out_path)
        if sz <= 210_000:
            break
    print(f'Wrote {out_path} ({cv.size[0]}x{cv.size[1]}, {sz:,} bytes, q={q})')


if __name__ == '__main__':
    patch_680_raw()
    patch_405_raw()
    patch_specs()
    if '--compile' in sys.argv or len(sys.argv) == 1:
        # Compile 680, 405, 106 plus all maps updated by story_zzz_early_faces & story_zzz_tipping_point
        compile_targeted([106, 180, 200, 220, 240, 260, 280, 304, 320, 324, 405, 561, 680])
    render_proof('/tmp/qa_bulkheads_after.jpg')
