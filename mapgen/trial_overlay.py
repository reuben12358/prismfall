"""trial_overlay.py - the Trial events of design/TRIAL_EVENTS.yaml (Chapters 0-4) laid over maps whose layouts other
scripts own (map builder 9).  build.py calls apply(specs, cell_passable) after loading the specs, the way it merges the
puzzle modules' EVENTS, so the layout scripts stay untouched and a re-run of any of them keeps these events.

  EVENTS[mid] = [event, ...]   an event's `near` is an (x, y) anchor or '@Event name'; it is seated on the nearest free
                               walkable cell (Essentials' passability on the spec's own layers) with a free neighbour.
  PATCHES[mid] = {event name: KEY}   an existing story NPC gets the branch
                               {if: pf_trial_ready?(:KEY), then: pf_trial_talk(:KEY), else: <its own lines>}.
The Timburr berth (EL_LAST_PLANK) and the Lacecliff tide-pool feud (EL_TIDE_POOL_FEUD), held back while the Revision 16
distribution pass moved them after Badge 1, are laid now; so are the early side content of 116_Quests_Early.rb (Chapters
0-4 on built maps) and the Octave singers Lyra (120/524) and Aria (160) (Trials owner, 2026-11-21).
`once(...)` is a one-shot object (planks, items): an empty first page, the conditioned page, and an empty page on self switch A.
Visibility conditions are the plugin's {comment: 'Condition: ...'} first command, on a page after an empty first page."""
import os, json
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
TALK = lambda key: {'script': 'pf_trial_talk(:%s)' % key}


def reboot_too(e):
    """the same page again for a story-reboot save (S195), after its first partner (RB_CH1_STEP >= 3): the reboot
    never sets the old S103, and these givers carry side quests that tell no old-plot story (Claude, 2026-12-20; the
    quests' unlocks take the same condition, Trials 110/112)"""
    pg = dict(e['pages'][-1]); pg['cond'] = {'switch': 195, 'var': [150, 3]}
    e['pages'].append(pg)
    return e


def ev(name, near, key=None, sprite=None, tile=None, cond=None, condition=None, trigger='action', cmds=None, d='down', move='fixed', through=False):
    pg = {'trigger': trigger, 'commands': ([{'comment': 'Condition: ' + condition}] if condition else []) + (cmds or [TALK(key)])}
    if sprite: pg['graphic'] = {'sprite': sprite, 'dir': d}
    if tile: pg['graphic'] = {'tile': tile}
    if cond: pg['cond'] = cond
    if move != 'fixed': pg['move'] = move
    if through: pg['through'] = True
    pages = [{'commands': []}, pg] if (condition or cond) else [pg]
    return {'type': 'event', 'name': name, 'near': near, 'pages': pages}



def once(name, near, condition, key=None, sprite=None, tile=None, cmds=None):
    """a one-shot object: shown while `condition` holds, gone for good (self switch A) once used"""
    pg = {'trigger': 'action', 'commands': [{'comment': 'Condition: ' + condition}] + (cmds or [TALK(key)]) + [{'selfswitch': ['A', True]}]}
    if sprite: pg['graphic'] = {'sprite': sprite, 'dir': 'down'}
    if tile: pg['graphic'] = {'tile': tile}
    return {'type': 'event', 'name': name, 'near': near, 'pages': [{'commands': []}, pg, {'cond': {'self': 'A'}, 'commands': []}]}


def item_once(name, near, item, condition):
    """an item ball that only appears while `condition` holds (e.g. a cave a quest opened)"""
    return {'type': 'event', 'name': name, 'near': near, 'pages': [
        {'commands': []},
        {'trigger': 'action', 'graphic': {'sprite': 'Object ball', 'dir': 'down'},
         'commands': [{'comment': 'Condition: ' + condition}, {'if': 'pbItemBall(:%s)' % item, 'then': [{'selfswitch': ['A', True]}]}]},
        {'cond': {'self': 'A'}, 'commands': []}]}


ST = {'switch': 'CH1_STARTER_GOT'}
KIOSK = 4787            # tileset 34 (Tectonic Inside) console: the brass Grant Kiosk P-3NNY
EVENTS = {
    100: [reboot_too(ev('Brother Teasel', '@Accord plaque', 'TEASEL', 'NPC 23', cond=ST)),
          reboot_too(ev('Lantern rope', '@Accord plaque', cond=ST, cmds=[{'script': 'pf_trial_board(:ELOWEN)'}], sprite='Object ball')),
          ev('Tart stall (thief)', '@Wenna Hale', 'TART_STALL', 'Followers/NICKIT', condition='quest_step(:EL_TART_THIEF) == :ask', trigger='touch'),
          ev('Nickit (kelp racks)', '@Kelp-drier', 'NICKIT_SIGHTING', 'Followers/NICKIT', trigger='touch',
             condition='quest_step(:EL_TART_THIEF) == :chase && chase(:EL_TART_THIEF) == 1'),
          ev('Nickit (under the pier)', '@Old Sailor', 'NICKIT_SIGHTING', 'Followers/NICKIT', trigger='touch',
             condition='quest_step(:EL_TART_THIEF) == :chase && chase(:EL_TART_THIEF) == 2'),
          ev('Nickit (lighthouse steps)', '@Lighthouse door', 'NICKIT_SIGHTING', 'Followers/NICKIT', trigger='touch',
             condition='quest_step(:EL_TART_THIEF) == :chase && chase(:EL_TART_THIEF) == 3'),
          ev('Washing line', '@Woman hanging washing', 'DEED_WASHING', condition='!deed(:fl_washing)'),
          ev('Tipped kelp basket', (31, 45), 'DEED_KELP', condition='!deed(:fl_kelp)'),
          # the laid-up Dovetail can be boarded after Chapter 1 (Master of Nothing): a gangplank at the berth
          ev('Dovetail gangplank', (34, 52), cond=ST, cmds=[
              "The Dovetail, laid up. The gangplank's down.",
              {'choices': ['Go aboard.', 'Not now.'], 'cancel': 1, 'branches': [[{'transfer': {'map': 109, 'x': 9, 'y': 14, 'dir': 'up'}}], []]}])],
    103: [ev('Nickit (loft)', '@Kestrel (loft)', 'LOFT_NICKIT', 'Followers/NICKIT', condition='quest_step(:EL_TART_THIEF) == :loft'),
          ev('Mina (loft)', '@Kestrel (loft)', 'LOFT_NICKIT', 'MINA', condition='quest_step(:EL_TART_THIEF) == :loft')],
    108: [ev('Grant Kiosk P-3NNY', '@Customs officer', 'KIOSK_PENNY', tile=KIOSK, cond=ST),
          ev('Crate 7-B', '@Customs officer', tile=4168, condition='!quest_done(:ZE_FORM_7B)',
             cmds=['Two small flames flicker between the slats. They are very low.'])],
    109: [ev('Wattrel nest', (12, 9), 'DOVETAIL_NEST', 'Followers/WATTREL',
             condition='quest_step(:EL_MASTER_OF_NOTHING) == :ask || (quest_done(:EL_MASTER_OF_NOTHING) && badges < 3)')],
    522: [ev('Glass hoofprints 1', (8, 34), 'ORCHARD_HOOFPRINT', trigger='touch', condition='quest_active(:EL_GLASS_FOAL) && chase(:EL_GLASS_FOAL) == 0'),
          ev('Glass hoofprints 2', (18, 20), 'ORCHARD_HOOFPRINT', trigger='touch', condition='quest_active(:EL_GLASS_FOAL) && chase(:EL_GLASS_FOAL) == 1'),
          ev('Glass hoofprints 3', (30, 12), 'ORCHARD_HOOFPRINT', trigger='touch', condition='quest_active(:EL_GLASS_FOAL) && chase(:EL_GLASS_FOAL) == 2'),
          ev('Glass foal', (34, 10), 'GLASS_FOAL', 'Followers/PONYTA_1', condition='quest_step(:EL_GLASS_FOAL) == :foal')],
    143: [ev('Grant Kiosk P-3NNY/1', '@Customs clerk', 'KIOSK_PENNY_SALTMERE', tile=KIOSK)],
    145: [ev('Prop lantern', '@Prop shelf', 'PROP_LANTERN', 'Followers/KECLEON', condition='quest_step(:EL_LANTERNS) == :search && !quest_flag(:EL_LANTERNS, :prop_room)'),
          ev('Ottilie', (16, 7), 'STAGEHAND', 'NPC 16', condition='!quest_flag(:EL_LANTERNS, :stagehand) || quest_done(:EL_LANTERNS)'),
          ev('Empty stage (silence)', (18, 13), 'SILENCE_STAGE', condition='quest_step(:EL_SOUND_OF_SALTMERE) == :ask && !quest_flag(:EL_SOUND_OF_SALTMERE, :stage)'),
          ev('Marguerite Fane', '@Torn backdrop', 'FANE', 'NPC 18', cond={'var': ['STORY_CHAPTER', 2]}, condition='quest_state(:EL_PAINT_LOFT) != :done')],
    146: [ev('Boat lantern', (39, 37), 'BOAT_LANTERN', condition='quest_step(:EL_LANTERNS) == :search && !quest_flag(:EL_LANTERNS, :boat)'),
          ev('Breakwater end', (84, 61), 'BREAKWATER_END', condition='quest_active(:EL_SOUND_OF_SALTMERE)'),
          ev('Sergeant Brakka', (84, 50), 'BRAKKA', 'NPC 21'),
          ev('Barge herald', (82, 52), sprite='NPC 22', cmds=['Barge herald: Brand up with the Sergeant. The gong does not ring itself. Well. Once. There was a storm.'])],
    147: [ev('Ropewalk lantern', (40, 58), 'ROPEWALK_LANTERN', condition='quest_step(:EL_LANTERNS) == :search && !quest_flag(:EL_LANTERNS, :ropewalk)'),
          ev('Empty ropewalk (silence)', (84, 58), 'SILENCE_ROPEWALK',
             condition='quest_step(:EL_SOUND_OF_SALTMERE) == :ask && !quest_flag(:EL_SOUND_OF_SALTMERE, :ropewalk)')],
    525: [ev('Moth nests', (30, 20), 'MOTH_NESTS')],
    562: [ev('Frost hive', (30, 30), 'RIMEWOOD_HIVE', tile=None)],
    573: [ev('Ingrith', (4, 6), 'INGRITH', 'NPC 22'), ev('Sister Maelon', (12, 6), 'MAELON', 'NPC 28'), ev('Brenna and Sigvald', (8, 8), 'BRENNA_SIGVALD', 'NPC 14')],
    577: [{'type': 'event', 'name': 'Z-Crystal: ICIUMZ', 'near': (69, 57), 'pages': [      # map builder 12 (SPINE Rev 23, TRIAL_EVENTS 577)
               {'commands': []},
               {'trigger': 'action', 'commands': [{'comment': 'Condition: badges >= 2 && !has_item(:ICIUMZ)'},
                   {'script': 'pf_z_crystal(:ICIUMZ, "Under the packed snow, a sliver of glass so clear you only see it by its frost.")'},
                   {'selfswitch': ['A', True]}]},
               {'cond': {'self': 'A'}, 'commands': []}]}],
    561: [ev('Parcel rattle', (15, 10), 'PARCEL_RATTLE', trigger='touch', condition='quest_step(:IS_OATH_PARCEL) == :carry && !quest_flag(:IS_OATH_PARCEL, :rattled)'),
          ev('Old Asta', (36, 107), 'ASTA', 'NPC 27'),
          ev('Egg ledge', (44, 13), 'EGG_LEDGE', 'Followers/BOMBIRDIER', condition='quest_step(:IS_EGG_THIEF) == :ask')],
    160: [ev('Gorm', '@Guild organiser', 'GORM', 'NPC 21'), ev('Grant Kiosk P-3NNY/2', '@Lattice sign', 'KIOSK_PENNY_EBB', 'Object ball'),
          ev('Upper mill-wheel', '@Upper mill', 'WHEEL_UPPER', condition='quest_step(:ZE_LATTICE_HUM) == :ask && !quest_flag(:ZE_LATTICE_HUM, :upper)'),
          ev('Guild mill-wheel', '@Guild mill', 'WHEEL_GUILD', condition='quest_step(:ZE_LATTICE_HUM) == :ask && !quest_flag(:ZE_LATTICE_HUM, :guild)'),
          ev('Harbour mast Wattrel', '@Harbour mast', 'EBB_MAST', 'Followers/WATTREL',
             condition='quest_done(:EL_MASTER_OF_NOTHING) && badges >= 3 && event_mon(:EL_WATTREL) != :gifted')],
    568: [ev('The loop', '@Wheel-rut', 'REHEARSAL_LOOP', condition='!quest_done(:EL_REHEARSAL)'),
          ev('The girl in the road', '@Wheel-rut', 'REHEARSAL_GIRL', 'NPC 07', condition='quest_step(:EL_REHEARSAL) == :finish')],
    167: [ev('Mill Quay wheel', '@Mill Quay wheel sign', 'WHEEL_QUAY', condition='quest_step(:ZE_LATTICE_HUM) == :ask && !quest_flag(:ZE_LATTICE_HUM, :quay)'),
          ev('River note (Mill Quay steps)', '@Mill Quay steps', 'EBB_NOTE'),
          ev('Under the wheel', '@Mill Quay steps', 'MILL_WHEEL', condition='quest_step(:IS_OCTAVE_DROWNED_NOTE) == :wheel')],
}
PATCHES = {100: {'Wenna Hale': 'WENNA', 'Rope-skipping Girl 1': 'DEED_ROPE', 'Old Sailor': 'DEED_SAILOR'},
           103: {'Professor Larch': 'LARCH', 'RB Professor Larch': 'LARCH'}, 106: {'Hesper Vane': 'HESPER'}, 107: {'Dockmaster': 'DOCKMASTER'},
           108: {'Customs officer': 'CUSTOMS_OFFICER'}, 523: {'Farmer Hale': 'COLL'}, 140: {'Caramel Seller': 'CARAMEL_SELLER'},
           120: {'Loyal Three shrine': 'SHRINE_SQUARE'}, 123: {'Hett': 'HETT'}, 576: {"Halvard's daughter": 'HALVARD'}}


# ---- Trials owner, 2026-11-21: the held-back Chapter 2 events, the Octave's Lyra and Aria, and the early side content
# (plugins/Prismfall Trials/116_Quests_Early.rb; design/TRIAL_EVENTS.yaml; design/TRIALS_WIRING.md for the audit).
PLANK = 19385                 # tilesets 50-56 (PF Rejuv): the middle of the hb_plank stamp, a loose board
EVENTS[100] = EVENTS[100] + [
    ev('Timburr (berth)', (33, 50), 'BERTH_TIMBURR', 'Followers/TIMBURR', cond=ST, condition='!quest_done(:EL_LAST_PLANK)'),
    once('Loose plank 1', (47, 45), 'quest_step(:EL_LAST_PLANK) == :planks', 'BOATYARD_PLANK', tile=PLANK),
    once('Loose plank 2', (50, 46), 'quest_step(:EL_LAST_PLANK) == :planks', 'BOATYARD_PLANK', tile=PLANK),
    once('Loose plank 3', (52, 44), 'quest_step(:EL_LAST_PLANK) == :planks', 'BOATYARD_PLANK', tile=PLANK)]
EVENTS[108] = EVENTS[108] + [
    ev('Two mice', '@Customs officer', 'STOWAWAY_MICE', 'Followers/TANDEMAUS', condition='quest_step(:EL_STOWAWAYS) == :find')]
EVENTS[120] = EVENTS.get(120, []) + [
    ev('Lyra', '@Lantern House door', 'OCTAVE_LYRA', 'NPC 16', condition='quest_step(:EL_OCTAVE_MOSS) != :stone')]
EVENTS[160] = EVENTS[160] + [
    ev('Aria', (28, 39), 'OCTAVE_ARIA', 'NPC 18'),
    once('River note (steps)', (29, 42), 'quest_step(:IS_OCTAVE_DROWNED_NOTE) == :listen', 'EBB_NOTE'),
    once('River note (fish market)', (45, 37), 'quest_step(:IS_OCTAVE_DROWNED_NOTE) == :listen', 'EBB_NOTE')]
EVENTS[524] = EVENTS.get(524, []) + [
    {'type': 'event', 'name': 'Moss-stone', 'near': (73, 11), 'pages': [
        {'trigger': 'action', 'graphic': {'sprite': 'Object rock', 'dir': 'down'}, 'commands': [TALK('MOSS_STONE')]},
        {'trigger': 'action', 'graphic': {'sprite': 'Followers/EEVEE', 'dir': 'down'},
         'commands': [{'comment': 'Condition: quest_step(:EL_OCTAVE_MOSS) == :stone'}, TALK('MOSS_STONE')]}]},
    ev('Lyra (moss-stone)', (71, 12), sprite='NPC 16', condition='quest_step(:EL_OCTAVE_MOSS) == :stone',
       cmds=["Lyra: Shh. I'm not singing. I'm NOT. ...It's very hard. Talk to the stone, not me."])]
EVENTS[527] = EVENTS.get(527, []) + [
    ev('Tide-pool feud', (23, 45), 'TIDE_POOL', 'Followers/CLOBBOPUS', condition='!quest_done(:EL_TIDE_POOL_FEUD)'),
    item_once('Sea-cave crate 1', (24, 44), 'PEARL', 'quest_flag(:EL_TIDE_POOL_FEUD, :sea_cave)'),
    item_once('Sea-cave crate 2', (26, 44), 'BIGPEARL', 'quest_flag(:EL_TIDE_POOL_FEUD, :sea_cave)'),
    item_once('Sea-cave crate 3', (30, 44), 'SUPERPOTION', 'quest_flag(:EL_TIDE_POOL_FEUD, :sea_cave)')]
EVENTS[528] = EVENTS.get(528, []) + [
    ev('Sand Crown', '@Sand-sculptor', 'SAND_CROWN', 'Followers/SANDYGAST')]
EVENTS[548] = EVENTS.get(548, []) + [
    ev('Humming cocoon', (26, 21), 'GLASS_COCOON', 'Followers/JOLTIK', condition='quest_active(:EL_MATRIARCH_HUM)')]
EVENTS[579] = EVENTS.get(579, []) + [
    ev('Bracken (the den)', '@The old den', 'WOLF_DEN', 'Followers/GREAVARD', condition='quest_step(:EL_DROVERS_BELL) == :ask')]
PATCHES[100] = dict(PATCHES[100], **{'Woman with crate (town)': 'CRATE_WOMAN'})
PATCHES.update({109: {'Woman with crate': 'CRATE_WOMAN'}, 528: {'Sand-sculptor': 'SCULPTOR'}, 579: {'Old drover': 'DROVER'}})


# ---- map builder 15, 2026-11-21: the Chapter 5 Lumen maps (cells on the built 180 / 181 / 185; REQUESTS, Trials owner)
def _lm(name):
    """a Lumen kit piece's tile id (its first tile), read from the PF Rejuv stamps"""
    st = json.load(open(os.path.join(HERE, 'data', 'stamps_rjc.json'))).get(name)
    return next(st['layers'][z][0][0] for z in range(3) if st['layers'][z][0][0]) if st else None
EVENTS[180] = EVENTS.get(180, []) + [
    ev('Fizzbolt machine', (30, 29), 'FIZZBOLT_MACHINE'),
    ev('Cadence (Concourse)', (73, 39), 'OCTAVE_CADENCE', 'NPC 18', condition='switch(114) && var(125) >= 13 && !quest_done(:ZE_OCTAVE_OFF_BEAT)')]
EVENTS[181] = EVENTS.get(181, []) + [
    ev('Cadence', (5, 12), 'OCTAVE_CADENCE', 'NPC 18'),
    once('Lattice junction 1', (7, 4), 'quest_step(:ZE_OCTAVE_OFF_BEAT) == :junctions', 'LATTICE_JUNCTION', tile=_lm('lm_junction')),
    once('Lattice junction 2', (21, 16), 'quest_step(:ZE_OCTAVE_OFF_BEAT) == :junctions', 'LATTICE_JUNCTION', tile=_lm('lm_junction')),
    once('Lattice junction 3', (6, 14), 'quest_step(:ZE_OCTAVE_OFF_BEAT) == :junctions', 'LATTICE_JUNCTION', tile=_lm('lm_junction'))]
EVENTS[185] = EVENTS.get(185, []) + [
    ev('Helpdesk Rotom', (15, 10), 'HELPDESK_ROTOM', tile=_lm('lm_drone')),
    ev('Records desk', (4, 7), 'DESK_RECORDS', 'NPC 14', d='up'),
    ev('Approvals desk', (6, 7), 'DESK_APPROVALS', 'NPC 22', d='up'),
    ev('Compliance desk', (19, 7), 'DESK_COMPLIANCE', 'NPC 27', d='up')]


def _layers(spec):
    """the spec's own tile layers (raw specs: the .npy; Room interiors: the tiles list); None if not knowable here"""
    if spec.get('raw'):
        return np.load(os.path.join(HERE, spec['raw'])).astype(np.int32), spec['tileset']
    if spec.get('tiles') and spec.get('palette') == 'interior' and spec.get('map'):
        rows = spec['map'].strip('\n').split('\n'); H, W = len(rows), len(rows[0])
        L = np.zeros((3, H, W), np.int32)
        for t in spec['tiles']:
            x, y = t['at']; L[t.get('layer', 0), y, x] = t['tile']
        return L, 34
    return None


def _seat(spec, near, taken, passable, tilesets):
    got = _layers(spec)
    x0, y0 = near
    if got is None: return [x0, y0]
    L, tid = got; ts = tilesets[tid]; H, W = L.shape[1:]
    pas = np.array([[passable(L, ts, x, y) for x in range(W)] for y in range(H)])
    seeds = [tuple(e['at'][:2]) for e in spec.get('events', []) if e.get('type') in ('warp', 'door', 'exit') and e.get('at')]
    seeds += [tuple(p) for p in spec.get('walk_from', [])]
    reach = np.zeros_like(pas); st = []
    for sx, sy in seeds:
        for dx, dy in ((0, 0), (0, 1), (0, -1), (1, 0), (-1, 0)):
            if 0 <= sx + dx < W and 0 <= sy + dy < H and pas[sy + dy, sx + dx]: st.append((sx + dx, sy + dy))
    while st:
        x, y = st.pop()
        if reach[y, x]: continue
        reach[y, x] = True
        for dx, dy in ((0, 1), (0, -1), (1, 0), (-1, 0)):
            if 0 <= x + dx < W and 0 <= y + dy < H and pas[y + dy, x + dx] and not reach[y + dy, x + dx]: st.append((x + dx, y + dy))
    if not reach.any(): reach = pas
    ok = lambda x, y: 0 <= x < W and 0 <= y < H and reach[y, x] and (x, y) not in taken
    for r in range(0, 16):
        best = None
        for y in range(y0 - r, y0 + r + 1):
            for x in range(x0 - r, x0 + r + 1):
                if max(abs(x - x0), abs(y - y0)) != r or not ok(x, y): continue
                if sum(ok(x + dx, y + dy) for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))) < 2: continue
                if any((x + dx, y + dy) in taken for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))): continue
                d = abs(x - x0) + abs(y - y0)
                if best is None or d < best[0]: best = (d, x, y)
        if best: return [best[1], best[2]]
    return [x0, y0]


def _branch(e, key):
    test = 'pf_trial_ready?(:%s)' % key
    if e.get('type') in ('npc',) or (e.get('type') == 'sign'):
        own = list(e.get('commands') or ([e['text']] if e.get('text') else []))
        head = [own.pop(0)] if own and isinstance(own[0], dict) and 'pfm_audience' in str(own[0].get('script', '')) else []
        if e.get('type') == 'sign':
            e['type'] = 'event'; e['pages'] = [{'trigger': 'action', 'commands': [{'if': test, 'then': [TALK(key)], 'else': own}]}]
            e.pop('text', None); return
        e['commands'] = head + [{'if': test, 'then': [TALK(key)], 'else': own}]; e.pop('text', None); return
    for pg in e.get('pages') or []:
        cmds = list(pg.get('commands') or [])
        if pg.get('trigger', 'action') == 'action' and pg.get('graphic') and cmds:
            head = [cmds.pop(0)] if isinstance(cmds[0], dict) and 'pfm_audience' in str(cmds[0].get('script', '')) else []
            pg['commands'] = head + [{'if': test, 'then': [TALK(key)], 'else': cmds}]


def apply(specs, passable, tilesets):
    by = {s['id']: s for s in specs}
    import copy
    for mid, evs in EVENTS.items():
        s = by.get(mid)
        if not s: continue
        s.setdefault('events', [])
        taken = {tuple(e['at'][:2]) for e in s['events'] if e.get('at')}
        names = {e.get('name'): tuple(e['at'][:2]) for e in s['events'] if e.get('at')}
        for e in copy.deepcopy(evs):
            near = e.pop('near')
            if isinstance(near, str) and near.startswith('@'):
                near = names.get(near[1:], (5, 5))
            e['at'] = _seat(s, tuple(near), taken, passable, tilesets)
            taken.add(tuple(e['at'])); s['events'].append(e)
    for mid, pats in PATCHES.items():
        s = by.get(mid)
        if not s: continue
        for e in s.get('events', []):
            if e.get('name') in pats and not e.get('_trial'):
                _branch(e, pats[e['name']]); e['_trial'] = True
        for e in s.get('events', []): e.pop('_trial', None)


# ---- Trials owner, 2026-11-27: Cindervault (Ch8) on Gemini's built maps (plugins/Prismfall Trials/121_Quests_Cindervault.rb,
# 155_Talk_Cindervault.rb). Gemini's own NPCs get the branch; the two people its maps don't have are new events.
PATCHES[240] = {'Adequate Swords Owner': 'ADEQUATE_OWNER', 'Honest Sign: Adequate Swords': 'ADEQUATE_SIGN',
                'Legate Varra Kosk': 'CRUCIBLE_LEGATE', 'Forte': 'OCTAVE_FORTE'}
PATCHES[247] = {'Herald Pyke': 'HERALD_PYKE', 'Oath-Scribe': 'HONEST_COURT'}
EVENTS[240] = EVENTS.get(240, []) + [
    ev('Kessa (Excellent Swords)', '@Honest Sign: Excellent Swords', 'EXCELLENT_SMITH', 'trainer_CRUSHGIRL', d='left')]
EVENTS[247] = EVENTS.get(247, []) + [
    ev('Tribune Halden', '@Great Oath-Brazier', 'HALDEN', 'trainer_ASHKAAR_OFFICER', condition='quest_active(:AS_TRIAL_OF_TRUTH)')]
# The Forge Remembers (Ch17, after the Ring-Day): Brann back at his own table; 244's other Brann events are Ch8 actors.
EVENTS[244] = EVENTS.get(244, []) + [
    ev('Brann (Hearthguild)', '@Warden Chair', 'BRANN_HEARTHGUILD', 'trainer_LEADER_BRANN', condition='badges >= 13 && choice(:ch12_ruin_ponr) != :ruin')]
# The new story (2026-12-24): Bastian by his lifts once Darkglass is over (OS_IRON_HEART), and the two Lowlight quests whose
# map (608, the Lowlight after the old story's Shatter) a new save never sees: they're on the Lowlight's own steps now.
EVENTS[363] = EVENTS.get(363, []) + [
    ev('Bastian (after Darkglass)', '@RB Bastian (Lifts)', 'BASTIAN_LAMPROOM', 'BASTIAN',
       condition='switch(195) && badges >= 13 && var(162) >= 3 && choice(:ch12_ruin_ponr) != :ruin')]
EVENTS[181] = EVENTS.get(181, []) + [
    ev('Quest: The Rainproof Awning', '@Mr Imrie', 'TRIAL_SQ_DEX_AWNING', 'NPC 14'),
    ev('Quest: Ten Years of Light', '@Old Jory', 'TRIAL_ZE_LOWLIGHT_LAMPS', 'NPC 20')]
# Ch18 Mega quests on maps that exist now: Dorian's encore on the Grand Stage (Gym 1's Dorian, 154) and the Causeway
# Matriarch on the Frostflat Causeway's crown (560; the road is four tiles wide there, so she never shuts it).
PATCHES[154] = dict(PATCHES.get(154, {}), **{'Dorian': 'DORIAN_ENCORE'})
EVENTS[560] = EVENTS.get(560, []) + [
    ev('The Matriarch', (50, 12), 'CAUSEWAY_MATRIARCH', 'Followers/KANGASKHAN', condition='badges >= 16 && !quest_done(:IS_CAUSEWAY_MATRIARCH)')]
# Afraid of Heights (Ch8): Gemini's Recruit Tamm on the Dragon Roosts gets the branch.
PATCHES[248] = dict(PATCHES.get(248, {}), **{'Recruit Tamm': 'TAMM'})
# Rimeholt (Ch11) and two post-game cards on Whalebone Keep (plugins/Prismfall Trials/122_Quests_Rimeholt.rb,
# 156_Talk_Rimeholt.rb; 2026-11-27). Torstein's pages are layouts/story_ch11.py's (he talks about fish until the court).
PATCHES[300] = dict(PATCHES.get(300, {}), **{'Old Torstein': 'TORSTEIN'})
EVENTS[300] = EVENTS.get(300, []) + [
    ev('Rite-Harpooner Skeggi', (30, 28), 'OLD_BULL', 'trainer_HARPOONER', d='left', condition='quest_step(:IS_HARPOON_RITE) == :ask'),
    ev("Torstein's Avalugg", (9, 27), sprite='Followers/AVALUGG', condition='quest_done(:IS_ELEVEN_YEARS)',
       cmds=["The Avalugg blinks at you, slowly. It's warm, for an iceberg."])]
PATCHES[306] = dict(PATCHES.get(306, {}), **{'Old Halla Brinesdottir': 'HALLA'})
EVENTS[306] = EVENTS.get(306, []) + [
    ev('Anja (Great Tally)', '@Great Tally Board', 'ANJA_TALLY', 'ANJA', d='left',
       condition='switch(160) && switch(270) && !quest_done(:PG_CALYREX)')]
EVENTS[308] = EVENTS.get(308, []) + [
    ev('Anja (Ice Vault)', (17, 7), 'ANJA_VAULT', 'ANJA', condition='switch(160) && switch(285) && !quest_done(:PG_WEATHER_TRIO)')]
# Kyogre sleeps in the Vault Depths after the Thaw (story/30_SCRIPT_CH11.md); 318 is built since 1e5df70d: the
# post-game Kyogre waits in its Abyssal Basin, by the Lore Monolith.
EVENTS[318] = EVENTS.get(318, []) + [
    ev('Kyogre (Abyssal Basin)', (16, 30), 'PG_VAULT_KYOGRE', 'Followers/KYOGRE', condition='quest_step(:PG_WEATHER_TRIO) == :sea')]
