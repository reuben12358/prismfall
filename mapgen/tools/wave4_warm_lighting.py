#!/usr/bin/env python3
"""Wave 4A: Generate 6 cosine-falloff feathered radial light-glow sprites for Prismfall Core 038_WarmLightOverlay.rb.

Follows exact photometric specs from docs/art_study/03_modern_fangame_visuals.md Section B:
  - light_lantern_warm.png   (64x64,  #FFF2B2 -> #F8C428, peak a=217)
  - light_lantern_ring.png   (64x64,  ring-peak 11px, #FFF288, peak a=191)
  - light_brazier_fire.png   (96x96,  #FFD268 -> #FE8438, peak a=210)
  - light_window_cone.png    (128x96, downward trapezoid golden spill, #FFE898 -> #E8B858, peak a=140)
  - light_biolum_pool.png    (256x256,#A8F2A8 -> #40B898, peak a=166)
  - light_arcane_violet.png  (128x128,#B898FF -> #6838FE, peak a=191)

Synced to BOTH graphics/Pictures/Light Effects/ and maps_out/Graphics/Pictures/Light Effects/.
"""
import math
import os
import numpy as np
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT_DIRS = [
    os.path.join(ROOT, 'graphics', 'Pictures', 'Light Effects'),
    os.path.join(ROOT, 'maps_out', 'Graphics', 'Pictures', 'Light Effects'),
]


def _radial_cos2(size, core_rgb, halo_rgb, peak_alpha, inner_hole=0.0):
    yy, xx = np.mgrid[0:size, 0:size].astype(np.float32)
    c = (size - 1) / 2.0
    R = size / 2.0
    r = np.sqrt((xx - c) ** 2 + (yy - c) ** 2)
    t = np.clip(r / R, 0.0, 1.0)
    fall = np.cos(t * (math.pi / 2.0)) ** 2
    if inner_hole > 0.0:
        # Smooth transparent center for ring sprite (avoids washing out detailed lamp art)
        ring_mask = np.clip((r - inner_hole) / max(1.0, inner_hole * 1.6), 0.0, 1.0)
        fall = fall * ring_mask
    mix = np.clip(t * 1.45, 0.0, 1.0)[..., None]
    rgb = np.array(core_rgb, dtype=np.float32) * (1.0 - mix) + np.array(halo_rgb, dtype=np.float32) * mix
    alpha = np.clip(fall * peak_alpha, 0.0, 255.0)[..., None]
    rgba = np.concatenate([rgb, alpha], axis=-1).astype(np.uint8)
    return Image.fromarray(rgba, 'RGBA')


def _window_cone(w=128, h=96, core_rgb=(255, 232, 152), halo_rgb=(232, 184, 88), peak_alpha=140):
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    cx = (w - 1) / 2.0
    ny = yy / float(h - 1)  # 0 at top sill -> 1 at bottom spill
    # Expanding trapezoid half-width from 20px at sill to 58px at bottom
    half_w = 20.0 + 38.0 * ny
    dx = np.abs(xx - cx) / half_w
    horiz = np.cos(np.clip(dx, 0.0, 1.0) * (math.pi / 2.0)) ** 2
    # Soft fade-in at top sill (first 10%) and smooth cos^2 tail down to bottom
    top_in = np.clip(ny / 0.12, 0.0, 1.0)
    vert = (np.clip(np.cos(ny * (math.pi / 2.0)), 0.0, 1.0) ** 1.6) * top_in
    fall = horiz * vert
    mix = np.clip(ny * 1.15, 0.0, 1.0)[..., None]
    rgb = np.array(core_rgb, dtype=np.float32) * (1.0 - mix) + np.array(halo_rgb, dtype=np.float32) * mix
    alpha = np.clip(fall * peak_alpha, 0.0, 255.0)[..., None]
    rgba = np.concatenate([rgb, alpha], axis=-1).astype(np.uint8)
    return Image.fromarray(rgba, 'RGBA')


def main():
    sprites = {
        'light_lantern_warm.png': _radial_cos2(64, (255, 242, 178), (248, 196, 40), 217),
        'light_lantern_ring.png': _radial_cos2(64, (255, 246, 180), (255, 242, 136), 191, inner_hole=4.5),
        'light_brazier_fire.png': _radial_cos2(96, (255, 210, 104), (254, 132, 56), 210),
        'light_window_cone.png': _window_cone(128, 96, (255, 232, 152), (232, 184, 88), 140),
        'light_biolum_pool.png': _radial_cos2(256, (168, 242, 168), (64, 184, 152), 166),
        'light_arcane_violet.png': _radial_cos2(128, (184, 152, 255), (104, 56, 254), 191),
    }
    for d in OUT_DIRS:
        os.makedirs(d, exist_ok=True)
    for fn, im in sprites.items():
        for d in OUT_DIRS:
            im.save(os.path.join(d, fn))
        a = np.asarray(im)
        print(f'  [LIGHT] {fn:26s} {im.size[0]}x{im.size[1]} peak_a={int(a[...,3].max()):3d} edge_a={int(a[0,:,3].max()):2d}')
    print('=== WAVE 4A LIGHT SPRITES GENERATED & DOUBLE-SYNCED ===')


if __name__ == '__main__':
    main()
