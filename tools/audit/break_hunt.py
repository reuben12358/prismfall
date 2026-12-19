#!/usr/bin/env python3
"""break_hunt.py - look for ways to break the game in the BUILT maps (maps_out/Data/Map*.rxdata, read with the safe
pure-Python marshal reader), the way a player trying to break it would.

Reuben, 2026-12-14: "go through the game act by act and ensure everything is working correctly, be critical of
finding ways to break the game completely".  check_map_events.py already proves the events only call things that
exist and compile; this looks at what the events DO with the game's state:

  lose_to_skip  a story battle whose result nobody reads, with no canLose rule, followed IN THE SAME SCRIPT by code
                that moves the story on (switches, variables, pfm flags, badges, items, Pokemon).  Essentials'
                blackout (pbStartOver) does not stop the running event; plugins/Prismfall Core/049_BlackoutEndsEvent.rb
                now ends it before its next command, but the rest of the script the battle ran in still runs, so
                LOSING such a battle still pays out.  (Fix: put the rest behind the battle's result, as
                mapgen/layouts/story_zzz_battle_guards.py does.)
  loss_pays     a battle the player may lose (canLose, a cameo) whose result nobody reads, followed by a reward:
                losing still pays.
  autorun_loop  an Autorun page that changes nothing that would switch it off (its own condition or a later page's,
                Erase Event, a transfer): it runs again the moment it ends and the game freezes in place.
  dead_gate     a page or branch that waits for a switch, a variable value, a self switch or a pfm flag that nothing
                in the game ever sets: what it holds (a transfer, a gift, a story step) can never happen.
  repeat_gift   an action page that hands out items, money or Pokemon and changes no state at all: talk again, get
                it again.

    python3 -I tools/audit/break_hunt.py [--map N ...] [--kind KIND] [--all]

Findings print as `KIND map NNN "event" pN: message`.  Exit 0 always (it's a hunting tool, not a gate)."""
import argparse, collections, glob, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, 'mapgen'))
import rmarshal as M  # noqa: E402

BATTLE = re.compile(r'\b(TrainerBattle\.start|WildBattle\.start|pbTrainerBattle|pbWildBattle|pbDoubleTrainerBattle|'
                    r'Prismfall\.gym_battle|Prismfall::Bosses\.wild_battle|pf_event_battle|pf_finale_tag_battle|'
                    r'Prismfall\.rival_battle|Prismfall\.cameo_battle)\b')
PROGRESS = re.compile(r'\b(pfm_set|Prismfall\.award_badge|pbReceiveItem|pbAddPokemon|pbAddToParty|pfm_item|'
                      r'pfm_gym_won!|\$game_switches\[\s*\d+\s*\]\s*=|\$game_variables\[\s*\d+\s*\]\s*[-+]?=|'
                      r'pbSet\(\s*\d+|pfm_quest|pf_chapter_card|\$player\.badges\[)')
GIFT = re.compile(r'\b(pbReceiveItem|pbItemBall|pbAddPokemon|pbAddToParty|pbAddPokemonSilent|pfm_item\(|'
                  r'\$player\.money\s*\+=|pbStoreItem|pbAddForeignPokemon|pf_gift)')
SW_SET = re.compile(r'\$game_switches\[\s*(\d+)\s*\]\s*=\s*([^=\n;][^\n;]*)')
VAR_SET = re.compile(r'\$game_variables\[\s*(\d+)\s*\]\s*([-+]?=)\s*([^=\n;][^\n;]*)')
PBSET = re.compile(r'\bpbSet\(\s*(\d+)\s*,\s*([^)]*)\)')
SELF_SET = re.compile(r'pbSetSelfSwitch\(\s*(@event_id|\d+|[a-z_@]\w*)\s*,\s*["\']([A-D])["\']\s*(?:,\s*(\w+))?')
GSELF_SET = re.compile(r'\$game_self_switches\[\s*\[\s*(\d+|@map_id|\$game_map\.map_id)\s*,\s*(\d+|@event_id)\s*,\s*["\']([A-D])["\']\s*\]\s*\]\s*=\s*(\w+)')
PFM_SET = re.compile(r'\bpfm_set\(\s*:(\w+)')
PFM_GET = re.compile(r'\bpfm(?:\?|_get)\(\s*:(\w+)')
ENGINE_SWITCHES = {1, 22}        # the base kit's script switches ("s:..." in System.rxdata), evaluated, never set
CANLOSE = re.compile(r'setBattleRule\(\s*["\'](?:canLose|canlose|can_lose)')
ERASE = re.compile(r'pbEraseThisEvent|\berase\b')


def load_maps(only=None):
    maps = {}
    for f in sorted(glob.glob(os.path.join(ROOT, 'maps_out', 'Data', 'Map*.rxdata'))):
        mid = int(re.search(r'Map(\d+)', f).group(1))
        if only and mid not in only: continue
        maps[mid] = M.load_file(f)
    return maps


def blocks(lst):
    """yield (index, code, indent, text) with each 355+655 run joined into one script block; 111 script conditions
    come through with code 111."""
    i = 0
    while i < len(lst):
        c = lst[i]
        if c.code == 355:
            txt = [c.parameters[0]]; j = i + 1
            while j < len(lst) and lst[j].code == 655:
                txt.append(lst[j].parameters[0]); j += 1
            yield i, 355, c.indent, '\n'.join(str(t) for t in txt)
            i = j; continue
        if c.code == 111 and c.parameters[0] == 12:
            yield i, 111, c.indent, str(c.parameters[1])
        else:
            yield i, c.code, c.indent, None
        i += 1


def cond_of(pg):
    c = pg.condition
    out = {'sw': [], 'var': None, 'self': None}
    if c.switch1_valid: out['sw'].append(c.switch1_id)
    if c.switch2_valid: out['sw'].append(c.switch2_id)
    if c.variable_valid: out['var'] = (c.variable_id, c.variable_value)
    if c.self_switch_valid: out['self'] = c.self_switch_ch
    return out


def effects(lst, mid, eid):
    """what a command list can change: switches, variables, self letters of this event, erase, transfer, unknown"""
    eff = {'sw': set(), 'var': set(), 'self': set(), 'erase': False, 'transfer': False, 'pfm': set(), 'unknown': False}
    for i, code, ind, txt in blocks(lst):
        c = lst[i]
        if code == 121:
            for s in range(c.parameters[0], c.parameters[1] + 1): eff['sw'].add(s)
        elif code == 122:
            for v in range(c.parameters[0], c.parameters[1] + 1): eff['var'].add(v)
        elif code == 123:
            eff['self'].add(c.parameters[0])
        elif code == 116:
            eff['erase'] = True
        elif code == 201:
            eff['transfer'] = True
        elif code == 117:
            eff['unknown'] = True                      # a common event may change anything
        elif txt is not None:
            for m in SW_SET.finditer(txt): eff['sw'].add(int(m.group(1)))
            for m in VAR_SET.finditer(txt): eff['var'].add(int(m.group(1)))
            for m in PBSET.finditer(txt): eff['var'].add(int(m.group(1)))
            for m in SELF_SET.finditer(txt):
                if m.group(1) in ('@event_id', str(eid)): eff['self'].add(m.group(2))
                else: eff['unknown'] = True
            for m in GSELF_SET.finditer(txt):
                if m.group(2) in ('@event_id', str(eid)): eff['self'].add(m.group(3))
            if ERASE.search(txt): eff['erase'] = True
            if re.search(r'player_new_map_id|transfer_player|pbCancelVehicles.*moveto|pfp_swap_map|pbFadeOutIn.*transfer', txt):
                eff['transfer'] = True
            for m in PFM_SET.finditer(txt): eff['pfm'].add(m.group(1))
            # helpers we can't see into: anything that isn't plain message/sound/move/wait staging
            for name in re.findall(r'\b([A-Za-z_][\w:.]*[!?]?)\s*\(', txt):
                if not STAGING.match(name): eff['unknown'] = True
    return eff


STAGING = re.compile(r'^(pbMessage|pbSEPlay|pbMEPlay|pbBGMPlay|pbBGMFade|pbBGSPlay|pbWait|pbMoveRoute|pfm_face|pfm_shake|'
                     r'pfm_fade_out|pfm_fade_in|pfm_tone|pfm_flash|pfm_glow|pfm_pan_home|pfm_pan|pfm_walk_to|pfm_vanish|'
                     r'pf_emote|pfm_cast|pfm_approach|pfm_shadow_pass|_INTL|pbConfirmMessage|pfm_card|pf_warn|pf_banner_read|'
                     r'pfm\?|pfm_get|pfm_has\?|pfm_count|rand|format|sprintf|pf_act|pfm_audience|Graphics\.\w+|pbPlayCry|'
                     r'Pokemon\.play_cry|pf_echo_follow|defined\?|pf_choice|pfm_event|PBMoveRoute|.*\.include\?|'
                     r'.*\.length|.*\.size|.*\.to_[a-z]+|puts|p)$')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--map', type=int, nargs='*')
    ap.add_argument('--kind')
    ap.add_argument('--all', action='store_true', help='also print low-confidence findings')
    a = ap.parse_args()
    maps = load_maps(set(a.map) if a.map else None)
    allmaps = maps if not a.map else load_maps()
    out = []

    def report(kind, mid, ev, pi, msg, conf='high'):
        if a.kind and kind != a.kind: return
        if conf != 'high' and not a.all: return
        out.append('%-12s map %03d "%s" p%d: %s%s' % (kind, mid, ev.name, pi + 1, msg, '' if conf == 'high' else '  [low]'))

    # ---- global setters (for dead_gate) -------------------------------------------------------------------
    sw_on, var_vals, var_add, pfm_set_keys = set(), collections.defaultdict(set), set(), set()
    self_set = set()                                    # (map, event, letter)
    unknown_self_maps = set()
    for mid, m in allmaps.items():
        for eid, ev in m.events.items():
            for pg in ev.pages:
                for i, code, ind, txt in blocks(pg.list):
                    c = pg.list[i]
                    if code == 121 and c.parameters[2] == 0:
                        sw_on.update(range(c.parameters[0], c.parameters[1] + 1))
                    elif code == 122:
                        op, kind = c.parameters[2], c.parameters[3]
                        for v in range(c.parameters[0], c.parameters[1] + 1):
                            if op == 0 and kind == 0: var_vals[v].add(c.parameters[4])
                            else: var_add.add(v)
                    elif code == 123 and c.parameters[1] == 0:
                        self_set.add((mid, eid, c.parameters[0]))
                    elif txt is not None:
                        for mm in SW_SET.finditer(txt):
                            if not re.match(r'\s*false', mm.group(2)): sw_on.add(int(mm.group(1)))
                        for mm in VAR_SET.finditer(txt):
                            val = mm.group(3).strip()
                            if mm.group(2) == '=' and re.fullmatch(r'-?\d+', val): var_vals[int(mm.group(1))].add(int(val))
                            else: var_add.add(int(mm.group(1)))
                        for mm in PBSET.finditer(txt):
                            val = mm.group(2).strip()
                            if re.fullmatch(r'-?\d+', val): var_vals[int(mm.group(1))].add(int(val))
                            else: var_add.add(int(mm.group(1)))
                        for mm in SELF_SET.finditer(txt):
                            if mm.group(3) == 'false': continue
                            if mm.group(1) == '@event_id': self_set.add((mid, eid, mm.group(2)))
                            elif mm.group(1).isdigit(): self_set.add((mid, int(mm.group(1)), mm.group(2)))
                            else: unknown_self_maps.add(mid)
                        for mm in GSELF_SET.finditer(txt):
                            if mm.group(4) == 'false': continue
                            mm_map = mid if not mm.group(1).isdigit() else int(mm.group(1))
                            mm_ev = eid if mm.group(2) == '@event_id' else int(mm.group(2))
                            self_set.add((mm_map, mm_ev, mm.group(3)))
                        pfm_set_keys.update(PFM_SET.findall(txt))
                        kc = dict((k, int(v)) for k, v in re.findall(r'const_set\(\s*:([A-Z][A-Z0-9_]*)\s*,\s*(\d+)\s*\)', txt))
                        for mm in re.finditer(r'\$game_switches\[\s*(?:self::)?([A-Z][A-Z0-9_]*)\s*\]\s*=(?!=)', txt):
                            if mm.group(1) in kc: sw_on.add(kc[mm.group(1)])
                        # puzzle helpers write the switch/variable they're handed: pfp_flip(357), pfp_silk("W", 506),
                        # pfp_cycle(305, 2), pfp_metronome(601, 48, 2), pfp_step_clock(536, 5)
                        for mm in re.finditer(r'\bpfp_\w+\(([^()]*)\)', txt):
                            for n in re.findall(r'(?<![\w.])(\d{2,4})(?![\w.])', mm.group(1)):
                                sw_on.add(int(n)); var_add.add(int(n))
    # plugins and the map-story Ruby: numeric switch/variable writes and pfm keys
    rb_files = glob.glob(os.path.join(ROOT, 'plugins', '**', '*.rb'), recursive=True) + \
        glob.glob(os.path.join(ROOT, 'mapgen', 'ruby', '*.rb')) + \
        glob.glob(os.path.join(ROOT, 'maps_out', 'Plugins', '**', '*.rb'), recursive=True)   # the built puzzle rooms
    for f in rb_files:
        t = open(f, encoding='utf-8', errors='replace').read()
        # named ids: `BOXES_DONE = 423`, `A, B, C = 1, 2, 3`, `const_set(:S_TEACH, 368)`, then `$game_switches[X] = ...`
        consts = {}
        for mm in re.finditer(r'^\s*([A-Z][A-Z0-9_]*(?:\s*,\s*[A-Z][A-Z0-9_]*)*)\s*=\s*(\d+(?:\s*,\s*\d+)*)\s*(?:#|$)', t, re.M):
            ks = [k.strip() for k in mm.group(1).split(',')]; vs = [int(v) for v in mm.group(2).split(',')]
            if len(ks) == len(vs): consts.update(zip(ks, vs))
        for mm in re.finditer(r'const_set\(\s*:([A-Z][A-Z0-9_]*)\s*,\s*(\d+)\s*\)', t): consts[mm.group(1)] = int(mm.group(2))
        for mm in re.finditer(r'\$game_switches\[\s*(?:self::)?([A-Z][A-Z0-9_]*)\s*\]\s*=(?!=)', t):
            if mm.group(1) in consts: sw_on.add(consts[mm.group(1)])
        for mm in re.finditer(r'(?:\$game_variables\[\s*(?:self::)?([A-Z][A-Z0-9_]*)\s*\]\s*[-+|&]?=(?!=)|pbSet\(\s*([A-Z][A-Z0-9_]*))', t):
            k = mm.group(1) or mm.group(2)
            if k in consts: var_add.add(consts[k])
        for mm in re.finditer(r'\b[A-Z_]*SWITCH(?:ES)?\s*=\s*\{([^}]*)\}', t):   # LAMP_SWITCH = { :door190 => 320 }
            sw_on.update(int(n) for n in re.findall(r'=>\s*(\d+)', mm.group(1)))
        for mm in re.finditer(r':switches\s*=>\s*\{([^}]*)\}', t):                   # puzzle solve/reset tables
            sw_on.update(int(n) for n, v in re.findall(r'(\d+)\s*=>\s*(\w+)', mm.group(1)) if v == 'true')
        mm = re.search(r'MIRROR_SWITCHES\s*=\s*\{(.*?)\n\s*\}', t, re.S)     # the narrative mirrors (013): written each refresh
        if mm: sw_on.update(int(n) for n in re.findall(r'(\d+)\s*=>', mm.group(1)))
        for mm in SW_SET.finditer(t): sw_on.add(int(mm.group(1)))
        for mm in VAR_SET.finditer(t): var_add.add(int(mm.group(1)))
        for mm in PBSET.finditer(t): var_add.add(int(mm.group(1)))
        pfm_set_keys.update(PFM_SET.findall(t))
        pfm_set_keys.update(re.findall(r'flags\[\s*:(\w+)\s*\]\s*=', t))
        pfm_set_keys.update(re.findall(r'pfm_set\(\s*:(\w+)', t))
    # switches the plugins set through named constants or tables (looked up as numbers in mapgen/flags.yaml)
    dyn_sw, dyn_var = plugin_dynamic_ids()
    sw_on |= dyn_sw; var_add |= dyn_var

    for mid, m in maps.items():
        for eid, ev in m.events.items():
            pages = list(ev.pages)
            for pi, pg in enumerate(pages):
                cnd = cond_of(pg)
                lst = pg.list
                # ---- dead gates ------------------------------------------------------------------------
                meaningful = any(c.code in (201, 355, 101, 111, 121, 122) for c in lst)
                for s in cnd['sw']:
                    if s in ENGINE_SWITCHES: continue
                    if s not in sw_on and meaningful:
                        report('dead_gate', mid, ev, pi, 'page waits for switch %d, which nothing turns on' % s)
                if cnd['var'] and meaningful:
                    v, k = cnd['var']
                    if v not in var_add and not any(x >= k for x in var_vals.get(v, ())):
                        report('dead_gate', mid, ev, pi, 'page waits for variable %d >= %d; it is only ever set to %s' % (
                            v, k, sorted(var_vals.get(v, ())) or 'nothing'))
                if cnd['self'] and meaningful and (mid, eid, cnd['self']) not in self_set and mid not in unknown_self_maps:
                    # plugins wake whole groups of events by name (fans, pylons, berry plants): low, not a lead
                    report('dead_gate', mid, ev, pi, 'page waits for self switch %s, which nothing on this map sets' %
                           cnd['self'], 'low')
                for i, code, ind, txt in blocks(lst):
                    if txt is None: continue
                    for key in PFM_GET.findall(txt):
                        if key not in pfm_set_keys:
                            report('dead_gate', mid, ev, pi, 'reads pfm flag :%s, which nothing sets' % key, 'low')
                # ---- autorun loops ---------------------------------------------------------------------
                if pg.trigger == 3 and lst and any(c.code != 0 for c in lst):
                    eff = effects(lst, mid, eid)
                    relevant_sw = set(cnd['sw']); relevant_var = {cnd['var'][0]} if cnd['var'] else set()
                    relevant_self = {cnd['self']} if cnd['self'] else set()
                    for hp in pages[pi + 1:]:
                        hc = cond_of(hp)
                        relevant_sw |= set(hc['sw'])
                        if hc['var']: relevant_var.add(hc['var'][0])
                        if hc['self']: relevant_self.add(hc['self'])
                    stops = eff['erase'] or eff['transfer'] or (eff['sw'] & relevant_sw) or \
                        (eff['var'] & relevant_var) or (eff['self'] & relevant_self)
                    if not stops:
                        report('autorun_loop', mid, ev, pi,
                               'Autorun page changes nothing that would end it (cond %s); it repeats forever' % cnd,
                               'low' if eff['unknown'] else 'high')
                # ---- lose to skip ----------------------------------------------------------------------
                bl = list(blocks(lst))
                canlose_seen = False
                for bi, (i, code, ind, txt) in enumerate(bl):
                    if txt is None: continue
                    if CANLOSE.search(txt): canlose_seen = True
                    mm = BATTLE.search(txt)
                    if not mm or code == 111: continue
                    # the result is read if the call sits in an if/unless/assignment/&&/?/return/case
                    line = next((ln for ln in txt.split('\n') if mm.group(1) in ln), '')
                    used = re.search(r'(\bif\b|\bunless\b|=|&&|\|\||\?|\breturn\b|\bcase\b|\bwhile\b|\buntil\b|\bnext\b)\s*'
                                     r'[\w:.(! ]*' + re.escape(mm.group(1)), line) or \
                        re.search(re.escape(mm.group(1)) + r'.*\)\s*(\?|&&|\|\||==|!=)', line) or \
                        re.search(r'\w\s*=\s*if\b[^\n]*\n(?:[^\n]*\n){0,4}[^\n]*' + re.escape(mm.group(1)), txt)
                    used = used or re.search(r'outcomeVar', txt)   # read back from the variable
                    after_txt = txt[txt.index(mm.group(1)):]
                    used = used or re.search(r'\$game_variables\[\s*1\s*\]|pbGet\(\s*1\s*\)|last_result', after_txt)
                    if used: continue
                    if CANLOSE.search(txt) or canlose_seen or mm.group(1) == 'Prismfall.cameo_battle':
                        # a battle the player may lose: the event always goes on, so a reward after it is paid on a loss
                        paid = []
                        for j, code2, ind2, txt2 in bl[bi + 1:]:
                            if ind2 < ind: break                    # out of the battle's branch
                            if txt2 and GIFT.search(txt2): paid.append(GIFT.search(txt2).group(1))
                            if lst[j].code == 115: break
                        paid += [GIFT.search(x).group(1) for x in txt[txt.index(mm.group(1)):].split('\n')[1:] if GIFT.search(x)]
                        if paid:
                            report('loss_pays', mid, ev, pi, '%s can be lost and its result is ignored; a loss still gives: %s'
                                   % (mm.group(1), ', '.join(dict.fromkeys(paid))))
                        continue
                    after = []                                      # later commands: the blackout guard ends them
                    rest = txt[txt.index(mm.group(1)):].split('\n')
                    ind0 = len(line) - len(line.lstrip(' '))
                    tail_after = []
                    for x in rest[1:]:                              # until another branch of an enclosing if/case
                        xi = len(x) - len(x.lstrip(' '))
                        if xi < ind0 and re.match(r'\s*(else|elsif|when|in)\b', x): break
                        if PROGRESS.search(x): tail_after.append(x)
                    after += [PROGRESS.search(x).group(1) for x in tail_after]
                    if after:
                        report('lose_to_skip', mid, ev, pi, '%s result ignored and no canLose; after a loss the same script '
                               'still runs: %s' % (mm.group(1), ', '.join(dict.fromkeys(after))))
                # ---- repeat gifts ----------------------------------------------------------------------
                if pg.trigger == 0:
                    eff = effects(lst, mid, eid)
                    gifts = [GIFT.search(t).group(1) for _, _, _, t in bl if t and GIFT.search(t)]
                    changes = eff['sw'] or eff['var'] or eff['self'] or eff['erase'] or eff['pfm'] or eff['unknown']
                    if gifts and not changes:
                        report('repeat_gift', mid, ev, pi, 'gives %s and changes no state: talk again for another' %
                               ', '.join(dict.fromkeys(gifts)))
    for line in out: print(line)
    print('break_hunt: %d finding(s) on %d map(s)' % (len(out), len(maps)))


def plugin_dynamic_ids():
    """switch / variable ids the plugins write through names (Core's flag tables) - resolved with mapgen/flags.yaml and
    design/FLAGS.md so a gate on them isn't reported dead."""
    sw, var = set(), set()
    names = {}
    fl = os.path.join(ROOT, 'design', 'FLAGS.md')
    if os.path.exists(fl):
        for mm in re.finditer(r'^\|\s*([SV])(\d+)\s*\|\s*(\w+)\s*\|', open(fl, encoding='utf-8').read(), re.M):
            names[mm.group(3)] = (mm.group(1), int(mm.group(2)))
    try:
        import yaml
        fy = yaml.safe_load(open(os.path.join(ROOT, 'mapgen', 'flags.yaml'), encoding='utf-8')) or {}
        for kind, key in (('S', 'switches'), ('V', 'variables')):
            for nm, n in (fy.get(key) or {}).items():
                if isinstance(n, int): names[nm] = (kind, n)
    except Exception:
        pass
    text = ''
    for f in glob.glob(os.path.join(ROOT, 'plugins', '**', '*.rb'), recursive=True) + \
            glob.glob(os.path.join(ROOT, 'mapgen', 'ruby', '*.rb')):
        text += open(f, encoding='utf-8', errors='replace').read() + '\n'
    for nm, (k, n) in names.items():
        # a name a plugin writes: `X = n` constant used in a write, or a symbol handed to a flag setter
        if re.search(r'\b%s\b' % re.escape(nm), text):
            (sw if k == 'S' else var).add(n)
    for mm in re.finditer(r'\b(SW|VAR|SWITCH|VARIABLE)_?\w*\s*=\s*(\d+)', text):
        (sw if mm.group(1).startswith('S') else var).add(int(mm.group(2)))
    # Core 053's GYM_STEPS: `13 => [162, 1, 2]` - a badge moves variable 162 from 1 to 2 (Reboot.sync_badges). The
    # write is `$game_variables[var] = to`, which no literal search sees (2026-12-19: 440's Cloister steps, waiting
    # for V166 >= 2, were reported dead and are not).
    for blk in re.finditer(r'GYM_STEPS\s*=\s*\{(.*?)\n\s*\}', text, re.S):
        for mm in re.finditer(r'=>\s*\[\s*(\d+)\s*,', blk.group(1)): var.add(int(mm.group(1)))
    return sw, var


if __name__ == '__main__':
    main()
