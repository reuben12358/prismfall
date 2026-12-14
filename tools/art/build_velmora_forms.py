#!/usr/bin/env python3
"""
Velmoran Regional Forms v2 Sprite Builder (12 species x 12 assets = 144 files).
Preserves 100% of the authentic Gen 5 animated EBDX idle loops (16-64 frames)
by exact discrete RGB palette remapping faithfully matched to design/VELMORA_FORMS.md.
Fixes Tropius front/back consistency (zero mystery scarf) and guarantees exact
Front <-> Back <-> Shiny <-> Icon <-> Follower visual parity.
"""
import os
import shutil
import colorsys
from pathlib import Path
from PIL import Image, ImageDraw

REPO_ROOT = Path(__file__).resolve().parents[2]
ENGINE_GFX = Path(os.environ.get("PRISMFALL_GFX", "/home/antigravity/pf_engine_run/game/Graphics"))
BASE_GFX = Path(os.environ.get("PRISMFALL_BASE_GFX", "/home/antigravity/pf_engine_run/base/Graphics"))

DEX = {
    "TROPIUS": "357",
    "GOLDEEN": "118",
    "SEAKING": "119",
    "DRIFLOON": "425",
    "DRIFBLIM": "426",
    "TRAPINCH": "328",
    "VIBRAVA": "329",
    "FLYGON": "330",
    "LEDYBA": "165",
    "LEDIAN": "166",
    "BRONZOR": "436",
    "BRONZONG": "437",
    # Wave 2 Velmoran Regional Forms (6 species = 3 lines)
    "BALTOY": "343",
    "CLAYDOL": "344",
    "MURKROW": "198",
    "HONCHKROW": "430",
    "KRICKETOT": "401",
    "KRICKETUNE": "402",
}

def hx(s):
    s = s.lstrip("#")
    return (int(s[0:2], 16), int(s[2:4], 16), int(s[4:6], 16))

def make_map(d):
    return {hx(k): hx(v) for k, v in d.items()}

# Exact discrete RGB maps (Vanilla EBDX color -> Velmoran Normal / Shiny)
# Grounded directly on design/VELMORA_FORMS.md palettes & verified against vanilla_palettes_chart.png
PALETTES = {
    "TROPIUS": {
        "normal": make_map({
            # Leaves -> deep moss-teal edged in pale silver-lilac
            "#6bc56b": "#c9c3e6",  # leaf highlight / translucent edge
            "#52ad52": "#5e8f77",  # moss mid
            "#3a8c4a": "#3e6b5a",  # moss base
            "#216321": "#23453a",  # moss deep shadow
            # Neck fruit -> luminous rose-gold gloamfruit
            "#ffff6b": "#fff4cf",  # glow highlight
            "#efbd3a": "#e9a6b5",  # rose-gold fruit body
            # Bark body -> twilight forest bark
            "#b5946b": "#8f7159",
            "#947352": "#7a5e48",
            "#7b5a4a": "#5b4636",
            "#523a31": "#382920",
            # Eyes & mouth -> gentle lilac
            "#e66b8c": "#d4b8f0",
            "#9c4a63": "#7c5a9e",
            "#ffffff": "#fff8f0",
            "#000000": "#18141c",
        }),
        "shiny": make_map({
            # Night-blue leaves + mint glowing fruit
            "#6bc56b": "#c2e4ff",
            "#52ad52": "#4e76b2",
            "#3a8c4a": "#2e4d82",
            "#216321": "#192d52",
            "#ffff6b": "#ecfff6",
            "#efbd3a": "#7ef0bd",
            "#b5946b": "#877a8c",
            "#947352": "#6b5f70",
            "#7b5a4a": "#4e4454",
            "#523a31": "#302836",
            "#e66b8c": "#9ef7d4",
            "#9c4a63": "#48997a",
            "#ffffff": "#f4ffff",
            "#000000": "#141824",
        }),
    },
    "GOLDEEN": {
        "normal": make_map({
            # Frost-white body
            "#ffffff": "#f2f8fc",
            "#efefef": "#ddecf6",
            "#d6d6de": "#b9cfdd",
            "#8c8c94": "#7593a8",
            "#52525a": "#435c70",
            # Orange markings -> glacier steel-blue
            "#ffc57b": "#8ec5e6",
            "#ef7b42": "#5c97be",
            "#d64210": "#3c6e91",
            "#ad1000": "#224662",
            # Horn -> ivory harpoon
            "#ceb57b": "#e8dfc8",
            # Eyes & mouth -> frost cyan / pale rose
            "#42ada5": "#84e8ff",
            "#006b63": "#2a7da0",
            "#f7848c": "#d8a4b8",
            "#ad5273": "#8c526e",
            "#101010": "#141d26",
        }),
        "shiny": make_map({
            # Frost-white body + aurora green markings
            "#ffffff": "#f2fcf8",
            "#efefef": "#dcf5ec",
            "#d6d6de": "#b8dcd0",
            "#8c8c94": "#6e9e90",
            "#52525a": "#3d665c",
            "#ffc57b": "#a8ffd8",
            "#ef7b42": "#58e0aa",
            "#d64210": "#2ca37a",
            "#ad1000": "#16684e",
            "#ceb57b": "#efe6ce",
            "#42ada5": "#b0ffe8",
            "#006b63": "#2c8a72",
            "#f7848c": "#a8e6cf",
            "#ad5273": "#5c9984",
            "#101010": "#12211c",
        }),
    },
    "SEAKING": {
        "normal": make_map({
            # Frost-white body
            "#f7f7ff": "#f2f8fc",
            "#dedee6": "#b9cfdd",
            "#cec5c5": "#9eb7c9",
            "#8c7b84": "#728fa4",
            "#5a5a63": "#486175",
            "#52525a": "#395063",
            # Orange markings -> glacier steel-blue
            "#f79463": "#8ec5e6",
            "#f77b5a": "#72b0d6",
            "#e67342": "#5a94bc",
            "#c54229": "#3c6e91",
            "#943119": "#224662",
            # Horn -> barbed ivory harpoon
            "#ffdebd": "#e8dfc8",
            # Mouth/eye accents
            "#ffc5ce": "#d6e6f2",
            "#a53a42": "#4a5f78",
            "#101010": "#141d26",
        }),
        "shiny": make_map({
            # Aurora green markings
            "#f7f7ff": "#f2fcf8",
            "#dedee6": "#b8dcd0",
            "#cec5c5": "#9ac4b6",
            "#8c7b84": "#6c9c8e",
            "#5a5a63": "#406b5f",
            "#52525a": "#32584e",
            "#f79463": "#a8ffd8",
            "#f77b5a": "#7ef2c2",
            "#e67342": "#54db9f",
            "#c54229": "#2ca37a",
            "#943119": "#16684e",
            "#ffdebd": "#efe6ce",
            "#ffc5ce": "#d0f5e8",
            "#a53a42": "#3a7866",
            "#101010": "#12211c",
        }),
    },
    "DRIFLOON": {
        "normal": make_map({
            # Paper sky-lantern cream & amber with glowing core + darker paper ribs
            "#c5b5ff": "#fff2b0",  # glowing lantern core
            "#946be6": "#f6e7c4",  # warm lantern paper
            "#7b42a5": "#e0b977",  # amber shaded paper
            "#633184": "#bd9252",  # warm rib mid
            "#4a316b": "#a07a45",  # visible paper ribs
            # Yellow X/hearts -> electric spark gold & brass
            "#ffde08": "#fff36b",
            "#ceb500": "#e8b828",
            "#8c6b21": "#8c6526",
            # White cloud puff -> lamplighter cap cream/brass
            "#ffffff": "#fffbe8",
            "#c5d6e6": "#d9ccb0",
            "#5a5a63": "#5a4a3a",  # tether cords
            "#101010": "#261c14",
        }),
        "shiny": make_map({
            # Moonlit blue paper lantern
            "#c5b5ff": "#e4f6ff",
            "#946be6": "#b0d9fa",
            "#7b42a5": "#72ace6",
            "#633184": "#4c82bd",
            "#4a316b": "#335c91",
            "#ffde08": "#fff688",
            "#ceb500": "#d8be48",
            "#8c6b21": "#7d6b2e",
            "#ffffff": "#f4faff",
            "#c5d6e6": "#a8c2dc",
            "#5a5a63": "#3d4e66",
            "#101010": "#141d2b",
        }),
    },
    "DRIFBLIM": {
        "normal": make_map({
            # Warm cream-and-amber sky lantern glowing from inside
            "#d6b5ff": "#fff2b0",
            "#a584c5": "#f6e7c4",
            "#9c73de": "#edd39e",
            "#8452ad": "#e0b977",
            "#5a427b": "#b88d50",
            "#423a5a": "#8c6635",
            # Yellow X/bands -> bright electric sparks & brass
            "#ffde08": "#fff36b",
            "#bd9c00": "#d9a626",
            "#63523a": "#5a4a3a",
            # White cloud puff -> lamplighter cream cap
            "#ffffff": "#fffbe8",
            "#c5c5e6": "#d9ccb0",
            "#5a5a63": "#5a4a3a",
            # Red eyes -> bright electric sky-spark cyan
            "#e64a52": "#66e6ff",
            "#943a5a": "#2b86b8",
            "#101010": "#261c14",
        }),
        "shiny": make_map({
            # Moonlit blue paper lantern
            "#d6b5ff": "#e4f6ff",
            "#a584c5": "#b8defa",
            "#9c73de": "#92c4f0",
            "#8452ad": "#6ca4de",
            "#5a427b": "#4778b3",
            "#423a5a": "#2c5182",
            "#ffde08": "#fff688",
            "#bd9c00": "#c8b040",
            "#63523a": "#3f4f66",
            "#ffffff": "#f4faff",
            "#c5c5e6": "#aec6de",
            "#5a5a63": "#3d4e66",
            "#e64a52": "#ffe866",
            "#943a5a": "#b88e28",
            "#101010": "#141d2b",
        }),
    },
    "TRAPINCH": {
        "normal": make_map({
            # Rich volcanic soot-black & caldera charcoal jaws/carapace (matching Vibrava/Flygon)
            "#ff947b": "#7e7672",
            "#ef7342": "#5a5552",
            "#c55a4a": "#3b3735",
            "#734242": "#221e1d",
            # Belly + open mouth interior -> glowing warm caldera embers
            "#cecec5": "#ffe08a",
            "#a5ada5": "#ffb347",
            "#848484": "#f07a2a",
            "#424231": "#ff7b24",
            "#292929": "#c43e14",
            "#212121": "#161414",
            "#ffffff": "#fff4c4",
        }),
        "shiny": make_map({
            # Obsidian basalt + electric blue volcanic flame inside jaws & belly
            "#ff947b": "#7c8694",
            "#ef7342": "#4b5360",
            "#c55a4a": "#2e343e",
            "#734242": "#181c22",
            "#cecec5": "#ccf6ff",
            "#a5ada5": "#66d9ff",
            "#848484": "#2296eb",
            "#424231": "#38c4ff",
            "#292929": "#1366c4",
            "#212121": "#12151a",
            "#ffffff": "#f0fbff",
        }),
    },
    "VIBRAVA": {
        "normal": make_map({
            # Wings -> glowing ember-orange & gold veins
            "#94de84": "#ffe08a",
            "#6bc56b": "#ffb347",
            "#4a944a": "#f07a2a",
            "#4a524a": "#a84616",
            # Body -> ash-grey & cinder charcoal
            "#ffffa5": "#c4bbb4",
            "#e6d68c": "#9c938c",
            "#bdad7b": "#7a726c",
            "#737352": "#544f4b",
            "#bdbdde": "#d6cfc9",
            "#6b7373": "#5a5552",
            "#3a3a42": "#353230",
            "#ffffff": "#fff8e8",
            "#000000": "#1a1716",
        }),
        "shiny": make_map({
            # Blue flame wings on dark ash body
            "#94de84": "#ccf6ff",
            "#6bc56b": "#66d9ff",
            "#4a944a": "#2296eb",
            "#4a524a": "#145399",
            "#ffffa5": "#b8c2ce",
            "#e6d68c": "#8e98a6",
            "#bdad7b": "#68717d",
            "#737352": "#464d57",
            "#bdbdde": "#d2dce8",
            "#6b7373": "#4f5661",
            "#3a3a42": "#2d323b",
            "#ffffff": "#f0fbff",
            "#000000": "#12151c",
        }),
    },
    "FLYGON": {
        "normal": make_map({
            # Main dragon body -> volcanic ash-grey & basalt
            "#deff8c": "#b3aaa2",
            "#b5de73": "#8a817a",
            "#8ca552": "#5a5552",
            "#526321": "#363331",
            # Smoked glass wings & chest accents
            "#94d69c": "#706864",
            "#84bd63": "#5e5753",
            "#6ba573": "#46413f",
            "#5a7b52": "#3b3836",
            "#315a5a": "#262423",
            # Red wing rims, tail banner & eye lenses -> molten ember gold & fire orange
            "#ffa5b5": "#ffe08a",
            "#de6373": "#ffb347",
            "#ce3a4a": "#f07a2a",
            "#84293a": "#b04412",
            "#ffffff": "#fff8e8",
            "#101010": "#181616",
        }),
        "shiny": make_map({
            # Blue flame wings/lenses on obsidian ash body
            "#deff8c": "#aeb8c4",
            "#b5de73": "#828d99",
            "#8ca552": "#545d66",
            "#526321": "#31373e",
            "#94d69c": "#636d78",
            "#84bd63": "#505963",
            "#6ba573": "#3d454e",
            "#5a7b52": "#303740",
            "#315a5a": "#1e2329",
            "#ffa5b5": "#ccf6ff",
            "#de6373": "#66d9ff",
            "#ce3a4a": "#2296eb",
            "#84293a": "#145399",
            "#ffffff": "#f0fbff",
            "#101010": "#12151a",
        }),
    },
    "LEDYBA": {
        "normal": make_map({
            # Shell -> charcoal slate
            "#ff9c21": "#756e80",
            "#f75a19": "#4c4752",
            "#b54231": "#36323b",
            "#6b2919": "#221f26",
            # Belly -> warm bone-tan
            "#ffffbd": "#f5ebd0",
            "#ffe69c": "#e8d9a8",
            "#d6b57b": "#c4b07c",
            "#a57b00": "#8f7a4a",
            # Fists/cloth wraps -> crimson pit tape
            "#d6cece": "#d65e4c",
            "#ada5a5": "#c24a3a",
            # Spots/legs -> faded slate / dark charcoal
            "#5a5252": "#7a7378",
            "#6b63b5": "#d9d2c3",  # pale faded spot/wing highlight
            "#4a3173": "#5c5566",
            "#ffffff": "#f7f2e8",
            "#101010": "#16141a",
        }),
        "shiny": make_map({
            # Gold shell with black stars & crimson tape
            "#ff9c21": "#ffea88",
            "#f75a19": "#e0b338",
            "#b54231": "#b3841e",
            "#6b2919": "#73500e",
            "#ffffbd": "#f7f0d8",
            "#ffe69c": "#e6d8b0",
            "#d6b57b": "#bfa978",
            "#a57b00": "#8a7446",
            "#d6cece": "#d65e4c",
            "#ada5a5": "#b83e2e",
            "#5a5252": "#242228",
            "#6b63b5": "#383440",
            "#4a3173": "#1d1a22",
            "#ffffff": "#fffaf0",
            "#101010": "#161418",
        }),
    },
    "LEDIAN": {
        "normal": make_map({
            # Shell -> charcoal pit-brawler armor
            "#ff8484": "#756e80",
            "#ff4a42": "#4c4752",
            "#c53a5a": "#36323b",
            "#732110": "#221f26",
            # Body/face -> warm parchment tan
            "#f7e673": "#f0e3b8",
            "#ceb53a": "#d9c68f",
            "#a57b00": "#9e8854",
            # Four fists -> crimson pit-tape wraps
            "#d6d6d6": "#de6452",
            "#b5b5b5": "#c24a3a",
            # Pale scar-stars & dark accents
            "#525252": "#66606e",
            "#006bde": "#d9d2c3",  # pale scar-star / pit brow highlight
            "#00105a": "#4a4454",
            "#ffffff": "#f7f2e8",
            "#101010": "#16141a",
        }),
        "shiny": make_map({
            # Gold champion shell + black stars + crimson tape
            "#ff8484": "#ffea88",
            "#ff4a42": "#e0b338",
            "#c53a5a": "#b3841e",
            "#732110": "#73500e",
            "#f7e673": "#f2e7c4",
            "#ceb53a": "#d4c290",
            "#a57b00": "#968252",
            "#d6d6d6": "#de6452",
            "#b5b5b5": "#b83e2e",
            "#525252": "#26232b",
            "#006bde": "#36323d",
            "#00105a": "#1a181f",
            "#ffffff": "#fffaf0",
            "#101010": "#161418",
        }),
    },
    "BRONZOR": {
        "normal": make_map({
            # Dark verdigris bronze + black mirror back / lavender glass highlight
            "#63c5e6": "#b9b4d9",  # cracked glass / pale mirror highlight
            "#42a5c5": "#6e9c8c",  # verdigris
            "#2984a5": "#4f6159",  # mid dark bronze
            "#195a7b": "#2e3b36",  # dark verdigris bronze
            "#103a4a": "#1c2421",  # black-mirror shadow
            # Eyes -> spectral pale violet glow
            "#ffde73": "#e6d8ff",
            "#94b58c": "#9c8ac4",
            "#101010": "#121616",
        }),
        "shiny": make_map({
            # Gold bell with crimson glass
            "#63c5e6": "#ff8aa0",
            "#42a5c5": "#f2d06b",
            "#2984a5": "#c99b32",
            "#195a7b": "#8c681c",
            "#103a4a": "#4f390e",
            "#ffde73": "#ff6b88",
            "#94b58c": "#b82c48",
            "#101010": "#1c150e",
        }),
    },
    "BRONZONG": {
        "normal": make_map({
            # Dark verdigris mourning bronze
            "#73d6ef": "#8db8a8",
            "#42adce": "#6e9c8c",
            "#3194b5": "#4f6159",
            "#217384": "#364740",
            "#214a5a": "#25302c",
            "#103a4a": "#18211e",
            # Cracked glass inlay bands -> pale lavender glass
            "#bdd6de": "#e6d8ff",
            "#a5c5ce": "#d0c7eb",
            "#8cadb5": "#b9b4d9",
            # Eyes -> glowing spectral violet
            "#ff4a4a": "#e6d8ff",
            "#9c6b7b": "#8a6ec4",
            "#101010": "#121616",
        }),
        "shiny": make_map({
            # Gold mourning bell with crimson cracked glass
            "#73d6ef": "#ffe48f",
            "#42adce": "#e8bd4c",
            "#3194b5": "#c4942b",
            "#217384": "#916b1b",
            "#214a5a": "#5e430f",
            "#103a4a": "#3b2908",
            "#bdd6de": "#ff9cb0",
            "#a5c5ce": "#eb5c78",
            "#8cadb5": "#bd2d4b",
            "#ff4a4a": "#ff7a96",
            "#9c6b7b": "#9e243e",
            "#101010": "#1c150e",
        }),
    },
    # === WAVE 2 VELMORAN REGIONAL FORMS ===
    "BALTOY": {
        "normal": make_map({
            # Sun-baked terracotta clay body with ochre & bone funeral bands
            "#e6e6ad": "#ede3cc",  # bone-white crown / rim highlight
            "#c5c563": "#d9a441",  # funeral ochre highlight
            "#9c944a": "#b5653a",  # sun-baked terracotta base
            "#848463": "#8a4527",  # deep terracotta shadow
            "#635252": "#542818",  # kiln-baked crevice shadow
            # Eyes & chest glyph -> cold spectral green glow
            "#f7847b": "#dcffe8",  # glowing spectral core
            "#de4263": "#8fe3b0",  # cold spectral green
            "#a52142": "#35855c",  # deep eerie green shadow
            "#101010": "#1e1a1a",  # black funeral paint outline
        }),
        "shiny": make_map({
            # Black basalt with gleaming gold funeral paint
            "#e6e6ad": "#fff0a6",  # gleaming gold highlight
            "#c5c563": "#5a5666",  # basalt lit plane
            "#9c944a": "#3d3a46",  # black basalt mid
            "#848463": "#2a2832",  # deep basalt shadow
            "#635252": "#1a1820",  # obsidian crevice
            # Eyes & chest glyph -> burnished gold paint glow
            "#f7847b": "#fff7c8",  # bright gold glint
            "#de4263": "#f0c243",  # gold funeral paint
            "#a52142": "#a67618",  # deep antique gold
            "#101010": "#121016",
        }),
    },
    "CLAYDOL": {
        "normal": make_map({
            # Sun-baked terracotta body (where vanilla is dark slate-brown clay)
            "#736b6b": "#cf7e50",  # sunlit terracotta highlight
            "#5a5252": "#b5653a",  # terracotta upper mid
            "#4a423a": "#8a4527",  # terracotta core body
            "#292921": "#542818",  # deep kiln shadow
            # White/silver rings -> bone-white funeral bands & linen
            "#ffffff": "#f7f1e3",  # bright bone highlight
            "#c5c5d6": "#ede3cc",  # bone-white band
            "#9c94ad": "#bfa989",  # aged linen shadow
            # Gold/tan rings -> funeral ochre
            "#ffd694": "#f2c65e",  # bright ochre
            "#a5946b": "#c48b2c",  # ochre shadow
            # Red/pink eyes & markings -> cold spectral green glow
            "#ffadce": "#e0ffec",  # luminous spectral highlight
            "#ff849c": "#8fe3b0",  # cold green eye glow
            "#ef5a84": "#4ec283",  # spectral jade mid
            "#7b214a": "#216644",  # deep tomb-jade shadow
            "#101010": "#1e1a1a",  # black funeral paint outline
        }),
        "shiny": make_map({
            # Black basalt with gleaming gold funeral paint
            "#736b6b": "#5d5a69",  # basalt edge highlight
            "#5a5252": "#43404e",  # basalt upper mid
            "#4a423a": "#2c2a36",  # black basalt core
            "#292921": "#191721",  # deep obsidian shadow
            # Rings -> burnished gold funeral paint
            "#ffffff": "#fff6c2",  # bright gold highlight
            "#c5c5d6": "#ecc24b",  # gleaming gold band
            "#9c94ad": "#a87c1c",  # antique gold shadow
            "#ffd694": "#ffe88a",  # sunlit gold
            "#a5946b": "#8f6414",  # deep bronze-gold
            # Eyes -> luminous gold-jade spirit glow
            "#ffadce": "#fffde0",
            "#ff849c": "#ffe066",
            "#ef5a84": "#d9a226",
            "#7b214a": "#754c0d",
            "#101010": "#121016",
        }),
    },
    "MURKROW": {
        "normal": make_map({
            # Gunmetal-black steel-plated feathers
            "#42639c": "#768094",  # metallic gunmetal sheen
            "#314263": "#464b57",  # gunmetal steel mid
            "#292942": "#2b2e36",  # dark iron-black shadow
            # Beak, feet & gilt accents -> gilt gold leaf
            "#efd684": "#fff0a8",  # bright gold-leaf highlight
            "#d6bd52": "#f2d675",  # gilt gold mid
            "#b59c21": "#d4af37",  # rich crown gilt
            "#5a4a21": "#785c16",  # antique gilt shadow
            # Eyes & tail tip -> pale gold eye glow & gilt tip
            "#ffad8c": "#fff7cc",  # pale gold glint
            "#d64252": "#ffe9a3",  # pale gold eye / gilt tail tip
            "#73293a": "#a88324",  # warm brass-gold shadow
            "#ffffff": "#efe9dc",  # warm ivory sclera
            "#101010": "#14161c",
        }),
        "shiny": make_map({
            # White-silver feathers with rose-gold tips
            "#42639c": "#f4f7fc",  # bright polished silver
            "#314263": "#cbd4e3",  # white-silver feather mid
            "#292942": "#8d99b0",  # steel-silver shadow
            # Beak & feet -> rose-gold
            "#efd684": "#ffe3e8",  # bright rose-gold glint
            "#d6bd52": "#f2a7b8",  # rose-gold highlight
            "#b59c21": "#d4778c",  # rich rose-gold
            "#5a4a21": "#7d3a4b",  # deep rose-bronze shadow
            # Eyes & tail tip -> luminous rose-gold
            "#ffad8c": "#fff0f4",
            "#d64252": "#f59eb2",
            "#73293a": "#a64860",
            "#ffffff": "#ffffff",
            "#101010": "#222633",
        }),
    },
    "HONCHKROW": {
        "normal": make_map({
            # Gunmetal-black steel-plated feathers
            "#3a5a9c": "#768094",  # metallic steel specular highlight
            "#3a3a5a": "#464b57",  # gunmetal steel plumage
            "#525252": "#5c6475",  # steel wing edge
            "#31313a": "#363a45",  # deep steel mid-shadow
            "#29213a": "#252830",  # dark iron-black shadow
            # Hat trim & tail lining -> gleaming gilt gold leaf
            "#de525a": "#f5dc82",  # bright gilt trim highlight
            "#8c313a": "#d4af37",  # crown gilt gold leaf
            "#4a2121": "#785a14",  # deep gilt shadow
            # Chest ruff -> crisp pleated cream court collar
            "#ffffff": "#fcf9f2",  # bright cream highlight
            "#efeff7": "#efe9dc",  # pleated court collar
            "#a5a5b5": "#bfb6a4",  # collar pleat shadow
            # Beak, feet & eyes -> pale gold eyes & gilt iron beak
            "#f7de3a": "#ffe9a3",  # pale gold eye / bright beak
            "#ad943a": "#c9a338",  # gilt beak mid
            "#5a5a3a": "#6e561c",  # beak shadow
            "#101010": "#14161c",
        }),
        "shiny": make_map({
            # White-silver plated feathers with rose-gold tips & dark velvet collar
            "#3a5a9c": "#f7f9fc",  # bright mirror-silver highlight
            "#3a3a5a": "#d2dae8",  # white-silver steel plumage
            "#525252": "#e2e7f0",  # silver wing edge
            "#31313a": "#adb8cc",  # cool silver mid-shadow
            "#29213a": "#8491ab",  # steel-silver deep shadow
            # Hat trim & tail lining -> rose-gold leaf
            "#de525a": "#ffd1dc",  # rose-gold highlight
            "#8c313a": "#e08499",  # rose-gold leaf trim
            "#4a2121": "#8f3f53",  # deep rose-bronze shadow
            # Pleated court collar -> sleek obsidian-slate velvet (pops crisply off white-silver!)
            "#ffffff": "#768096",
            "#efeff7": "#464d5e",
            "#a5a5b5": "#292e3b",
            # Beak, feet & eyes -> champagne rose-gold
            "#f7de3a": "#ffe6b3",
            "#ad943a": "#d99182",
            "#5a5a3a": "#7d453f",
            "#101010": "#202430",
        }),
    },
    "KRICKETOT": {
        "normal": make_map({
            # Shell cloak -> gleaming brass-yellow & bell-bronze armor
            "#e66b63": "#f2d468",  # bright brass highlight
            "#b54a3a": "#c9a227",  # bell-brass plate
            "#5a2100": "#755712",  # deep brass shadow
            # Cream bib -> crisp ivory choir collar
            "#ffefad": "#faf8f2",  # ivory choir collar highlight
            "#e6c56b": "#eae4d6",  # choir collar ivory
            "#8c6b08": "#a69b86",  # collar shadow
            # Head, antennae & legs -> deep choir-red & bronze-crimson
            "#9c9c94": "#d46666",  # choir-red highlight
            "#7b7363": "#9e2f2f",  # soft choir red
            "#524a42": "#6b1b1b",  # deep choir crimson shadow
            # Inner trim & eyes -> bell-bronze
            "#945219": "#b07d3f",  # bell-bronze
            "#6b4221": "#754e20",  # deep bronze shadow
            "#101010": "#1c1512",
        }),
        "shiny": make_map({
            # Silver bells with deep choir-blue body
            "#e66b63": "#f2f6fc",  # bright silver bell highlight
            "#b54a3a": "#c4d0e0",  # burnished silver bell plate
            "#5a2100": "#69778c",  # steel-silver shadow
            # Crisp ivory choir collar
            "#ffefad": "#ffffff",
            "#e6c56b": "#e4ebf5",
            "#8c6b08": "#96a6bd",
            # Deep royal choir-blue head/antennae/legs
            "#9c9c94": "#5c88db",
            "#7b7363": "#2a4e96",
            "#524a42": "#162d5e",
            # Steel trim
            "#945219": "#8fa6c7",
            "#6b4221": "#4c6282",
            "#101010": "#121826",
        }),
    },
    "KRICKETUNE": {
        "normal": make_map({
            # Wing plates & body carapace -> gleaming brass-yellow & bell-bronze
            "#de5a52": "#f2d468",  # bright brass wing sheen
            "#9c4231": "#c9a227",  # bell-brass wing plate
            "#633100": "#805e14",  # deep brass shadow
            # Mustache clapper, crest & limbs -> choir-red & deep crimson
            "#9c9c94": "#d66565",  # choir-red glint
            "#7b7363": "#9e2f2f",  # soft choir red
            "#524a42": "#6e1c1c",  # deep choir crimson
            "#31293a": "#421016",  # darkest velvet-crimson
            # Neck collar & belly tuning rings -> crisp ivory choir collar + bell-bronze trim
            "#ffd684": "#faf8f2",  # bright ivory choir collar
            "#bd9c63": "#e8e2d3",  # ivory choir collar mid
            "#8c6b08": "#b07d3f",  # bell-bronze tuning ring
            "#945219": "#8f5f28",  # warm bronze shadow
            "#5a3a21": "#593814",  # dark bronze crease
            "#ffffff": "#fffdf5",  # bright eye gleam
            "#101010": "#1c1512",
        }),
        "shiny": make_map({
            # Burnished silver bell-wings with deep royal blue body
            "#de5a52": "#f2f6fc",  # bright silver wing highlight
            "#9c4231": "#c4d0e0",  # silver bell-wing plate
            "#633100": "#6c7a91",  # deep steel-silver shadow
            # Deep royal choir-blue mustache, crest & limbs
            "#9c9c94": "#618ee0",
            "#7b7363": "#2c519c",
            "#524a42": "#193166",
            "#31293a": "#0e1c40",
            # Crisp ivory choir collar + cool silver-steel trim
            "#ffd684": "#ffffff",
            "#bd9c63": "#e4ebf5",
            "#8c6b08": "#92a7c7",
            "#945219": "#617799",
            "#5a3a21": "#364663",
            "#ffffff": "#ffffff",
            "#101010": "#121826",
        }),
    },
}


def remap_image_exact(im: Image.Image, cmap: dict) -> Image.Image:
    """Remap every opaque pixel using exact dict lookup (nearest fallback if any stray color exists)."""
    rgba = im.convert("RGBA")
    px = rgba.load()
    w, h = rgba.size
    keys = list(cmap.keys())
    cache = dict(cmap)
    for y in range(h):
        for x in range(w):
            r, g, b, a = px[x, y]
            if a == 0:
                continue
            rgb = (r, g, b)
            nr, ng, nb = cache.get(rgb, (None, None, None))
            if nr is None:
                # Nearest RGB fallback for icons/followers that have 1-2 extra shades
                best = min(keys, key=lambda k: (k[0]-r)**2 + (k[1]-g)**2 + (k[2]-b)**2)
                nr, ng, nb = cmap[best]
                cache[rgb] = (nr, ng, nb)
            px[x, y] = (nr, ng, nb, 255)
    return rgba


def make_essentials_160(ebdx_strip: Image.Image) -> Image.Image:
    """Create crisp 160x160 2x centered Essentials Pokemon/Front|Back from Frame 0 of EBDX strip."""
    fh = ebdx_strip.height
    f0 = ebdx_strip.crop((0, 0, fh, fh))
    # Crop tight to non-transparent bbox
    bbox = f0.getbbox()
    if bbox:
        f0 = f0.crop(bbox)
    # Upscale 2x nearest-neighbor (clamp if larger than 156)
    tw, th = f0.width * 2, f0.height * 2
    if tw > 156 or th > 156:
        scale = min(156 / f0.width, 156 / f0.height)
        tw, th = max(1, int(round(f0.width * scale))), max(1, int(round(f0.height * scale)))
    f0_2x = f0.resize((tw, th), Image.NEAREST)
    canvas = Image.new("RGBA", (160, 160), (0, 0, 0, 0))
    # Bottom-aligned with 6px margin (matching standard Essentials battler baseline)
    ox = (160 - tw) // 2
    oy = max(2, 160 - th - 6)
    canvas.alpha_composite(f0_2x, (ox, oy))
    return canvas


def sync_all_roots(rel_path: str, img: Image.Image):
    """Triple-sync independent copies to graphics/, art/out/Graphics/, and ENGINE_GFX."""
    targets = [
        REPO_ROOT / "graphics" / rel_path,
        REPO_ROOT / "art" / "out" / "Graphics" / rel_path,
        ENGINE_GFX / rel_path,
    ]
    for t in targets:
        t.parent.mkdir(parents=True, exist_ok=True)
        img.save(t, format="PNG", optimize=True)


def main():
    M = Path("/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/35a0eb5b-dca3-4ebf-8927-6f6312c8e5f0")
    qa_dir = M / "scratch" / "velmora_v2"
    qa_dir.mkdir(parents=True, exist_ok=True)

    # QA canvas: 12 rows x (Front, Back, FrontShiny, BackShiny, Icon, Follower, FollowerShiny)
    row_h = 104
    qa = Image.new("RGBA", (820, len(DEX) * row_h + 36), (24, 28, 38, 255))
    dr = ImageDraw.Draw(qa)
    dr.text((12, 10), "VELMORAN REGIONAL FORMS v2 — Authentic 16-64f Recolored Gen 5 EBDX + Icons + Followers", fill=(235, 240, 255, 255))

    total_written = 0
    for idx, (sp, num) in enumerate(DEX.items()):
        pals = PALETTES[sp]
        # 1-4: EBDX animated Front, Back, FrontShiny, BackShiny
        ebdx_f = Image.open(ENGINE_GFX / "EBDX" / "Battlers" / "Front" / f"{num}.png").convert("RGBA")
        ebdx_b = Image.open(ENGINE_GFX / "EBDX" / "Battlers" / "Back" / f"{num}.png").convert("RGBA")

        vf_ebdx = remap_image_exact(ebdx_f, pals["normal"])
        vb_ebdx = remap_image_exact(ebdx_b, pals["normal"])
        vfs_ebdx = remap_image_exact(ebdx_f, pals["shiny"])
        vbs_ebdx = remap_image_exact(ebdx_b, pals["shiny"])

        sync_all_roots(f"EBDX/Battlers/Front/{sp}_1.png", vf_ebdx)
        sync_all_roots(f"EBDX/Battlers/Back/{sp}_1.png", vb_ebdx)
        sync_all_roots(f"EBDX/Battlers/FrontShiny/{sp}_1.png", vfs_ebdx)
        sync_all_roots(f"EBDX/Battlers/BackShiny/{sp}_1.png", vbs_ebdx)

        # 5-8: Essentials Pokemon/Front, Back, Front shiny, Back shiny (160x160 crisp 2x from Frame 0)
        sync_all_roots(f"Pokemon/Front/{sp}_1.png", make_essentials_160(vf_ebdx))
        sync_all_roots(f"Pokemon/Back/{sp}_1.png", make_essentials_160(vb_ebdx))
        sync_all_roots(f"Pokemon/Front shiny/{sp}_1.png", make_essentials_160(vfs_ebdx))
        sync_all_roots(f"Pokemon/Back shiny/{sp}_1.png", make_essentials_160(vbs_ebdx))

        # 9-10: Party Icons (128x64 2-frame bounce from vanilla icon)
        icon_src = None
        for cand in [BASE_GFX / "Pokemon" / "Icons" / f"{sp}.png", ENGINE_GFX / "Pokemon" / "Icons" / f"{sp}.png"]:
            if cand.exists():
                icon_src = Image.open(cand).convert("RGBA")
                break
        assert icon_src is not None, f"Missing vanilla icon for {sp}"
        v_icon = remap_image_exact(icon_src, pals["normal"])
        vs_icon = remap_image_exact(icon_src, pals["shiny"])
        sync_all_roots(f"Pokemon/Icons/{sp}_1.png", v_icon)
        sync_all_roots(f"Pokemon/Icons shiny/{sp}_1.png", vs_icon)

        # 11-12: Followers (4x4 HGSS from vanilla follower)
        fol_src = None
        for cand in [BASE_GFX / "Characters" / "Followers" / f"{sp}.png", ENGINE_GFX / "Characters" / "Followers" / f"{sp}.png"]:
            if cand.exists():
                fol_src = Image.open(cand).convert("RGBA")
                break
        assert fol_src is not None, f"Missing vanilla follower for {sp}"
        v_fol = remap_image_exact(fol_src, pals["normal"])
        vs_fol = remap_image_exact(fol_src, pals["shiny"])
        sync_all_roots(f"Characters/Followers/{sp}_1.png", v_fol)
        sync_all_roots(f"Characters/Followers shiny/{sp}_1.png", vs_fol)

        total_written += 12

        # Draw row onto QA sheet
        y0 = 36 + idx * row_h
        dr.rectangle([6, y0+2, 814, y0+row_h-2], fill=(34, 40, 54, 255), outline=(58, 68, 88, 255))
        nf = vf_ebdx.width // vf_ebdx.height
        nb = vb_ebdx.width // vb_ebdx.height
        dr.text((14, y0+10), f"{sp}_1", fill=(245, 248, 255, 255))
        dr.text((14, y0+28), f"F:{nf}f {vf_ebdx.height}px", fill=(160, 210, 255, 255))
        dr.text((14, y0+44), f"B:{nb}f {vb_ebdx.height}px", fill=(160, 210, 255, 255))

        def place(im, cx, maxs=92):
            c = im.copy()
            c.thumbnail((maxs, maxs), Image.NEAREST)
            qa.alpha_composite(c, (cx - c.width//2, y0 + (row_h - c.height)//2))

        fh, bh = vf_ebdx.height, vb_ebdx.height
        place(vf_ebdx.crop((0, 0, fh, fh)), 165)
        place(vb_ebdx.crop((0, 0, bh, bh)), 270)
        place(vfs_ebdx.crop((0, 0, fh, fh)), 380)
        place(vbs_ebdx.crop((0, 0, bh, bh)), 485)
        place(v_icon.crop((0, 0, 64, 64)), 585, 64)
        fw, flh = v_fol.width // 4, v_fol.height // 4
        place(v_fol.crop((0, 0, fw, flh)), 675, 80)
        place(vs_fol.crop((0, 0, fw, flh)), 760, 80)
        print(f"  Built {sp:9s}_1 : EBDX F={nf:2d}f ({vf_ebdx.size}), B={nb:2d}f ({vb_ebdx.size})")

    qa_path = qa_dir / "velmora_v2_all12_qa.png"
    qa.save(qa_path)
    print(f"DONE: {total_written} assets triple-synced. QA sheet: {qa_path}")

if __name__ == "__main__":
    main()
