"""Story layer: the four sakuga NPC fights (Gemini's `025_SakugaCombatEngine.rb`, registered in `016_Movies.rb`), each
played once, where and when Gemini's chapter scripts put them (gemini_recommends/2026-12-13_story-weakspots-voice-and-
sakuga-beats/PROPOSAL.md, section 2):

  111 Accord Proving Ring   Ch1, first entry before Kaito's gym is won        :CH01_KAITO_DOJO_SAKUGA  story/20 (386)
  195 Lumen Spire District  Ch5, CH5_STEP 6 (the Gala door open, the Gala not started)
                                                                             :CH05_VALEN_SPIRE_SAKUGA story/24 (162)
  343 Lucent Tribunal Ward  Ch13, CH13_STEP 8 (after "The hour after", before the evening session)
                                                                             :CH13_ILSA_VS_SIGRUN_SAKUGA story/32 (399)
  433 Underveil Warden Arena Ch17, CH17_STEP 3 (before the Gym 16 battle)    :CH17_NYX_SAKUGA         story/36 (192)

Each is an invisible autorun: if the moment is right and the fight hasn't played, it marks it (pfm :sakuga_*) and plays
it, then erases itself for the visit. Map 111 doubles as the Kaito Dojo after Badge 1 (044_KaitoDojos.rb hides events 4-11
there); this event is not one of those, and after Badge 1 its check is false, so it only erases itself.

Nyx's greeting gets the script's nod to the scorch-mark (story/36 line 210) when you saw the fight: the first page of
story_ch17's "Warden Nyx", ahead of her own lines.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from story_early import S, IF, page, ev
import storylayer as SL
import story_ch17 as C17

TAG = 'sakuga'
FILES = {111: '111_accord_proving_ring.yaml', 195: '195_lumen_spire_district.yaml',
         343: '343_lucent_tribunal_ward.yaml', 433: '433_underveil_gym_433.yaml'}
NAME = 'Sakuga (once)'


def once(flag, movie, cond, check):
    """an autorun that plays `movie` once when `check` holds, then gets out of the way for the visit"""
    return ev(NAME, page([]), page([
        IF('!pfm_get(:%s) && (%s)' % (flag, check), [S('pfm_set(:%s, true)' % flag), S('pfm_cutscene(:%s)' % movie)]),
        {'erase': True}], cond=cond, trigger='autorun'))


EVENTS = {
    111: once('sakuga_ch1_kaito', 'CH01_KAITO_DOJO_SAKUGA', {'var': ['STORY_CHAPTER', 1]},
              '!(pfm_gym_won?(:LEADER_KAITO) rescue false)'),
    195: once('sakuga_ch5_valen', 'CH05_VALEN_SPIRE_SAKUGA', {'var': ['CH5_STEP', 6]},
              '$game_variables[@@CH5_STEP] == 6'),
    343: once('sakuga_ch13_ilsa_sigrun', 'CH13_ILSA_VS_SIGRUN_SAKUGA', {'var': ['CH13_STEP', 8]},
              '$game_variables[@@CH13_STEP] == 8'),
    433: once('sakuga_ch17_nyx', 'CH17_NYX_SAKUGA', {'var': ['CH17_STEP', 3]},
              '$game_variables[@@CH17_STEP] == 3'),
}
NOD_LINE = "Forgive the scorch-mark on the carpet, sweetheart. The Directorate's house-call left soot on my hem."
NYX_NOD = IF('pfm_get(:sakuga_ch17_nyx)', [C17.P('NYX', 'smug', NOD_LINE, '', C17.ARENA_NYX)])


def free_corner(mid):
    """the first top-row tile no other event stands on (an autorun needs a place, not a passable one)"""
    import yaml
    doc = next(d for d in yaml.safe_load_all(open(os.path.join(SL.HERE, 'specs', FILES[mid]), encoding='utf-8'))
               if d and d.get('id') == mid)
    used = {tuple(e['at']) for e in doc.get('events') or [] if e.get('at') and e.get('name') != NAME}
    return next([x, 0] for x in range(64) if (x, 0) not in used)


def main():
    for mid, e in EVENTS.items():
        e['at'] = free_corner(mid)
        print('map %d: %d events' % (mid, SL.patch(FILES[mid], mid, [e], None, TAG)))
    pages = [dict(p) for p in C17.ARENA_PAGES]
    first = pages[0]['commands']
    pages[0] = dict(pages[0], commands=first[:1] + [NYX_NOD] + first[1:])   # after she turns to you, before her lines
    print('map 433: %-36s %d changed' % (C17.ARENA_NYX, SL.set_pages(FILES[433], 433, C17.ARENA_NYX, pages, TAG)))
    # her reboot copy (story_reboot_gyms45 makes it from the same pages, before this layer has added the nod)
    import yaml
    doc = next(d for d in yaml.safe_load_all(open(os.path.join(SL.HERE, 'specs', FILES[433]), encoding='utf-8'))
               if d and d.get('id') == 433)
    rb = next(e for e in doc['events'] if e.get('name') == 'RB Nyx')
    rpages = [dict(p) for p in rb['pages']]
    k = next(i for i, p in enumerate(rpages) if p.get('commands'))
    cmds = rpages[k]['commands']
    if NYX_NOD['if'] not in str(cmds):
        nod = dict(NYX_NOD, then=[C17.P('NYX', 'smug', NOD_LINE, '', 'RB Nyx')])
        rpages[k] = dict(rpages[k], commands=cmds[:1] + [nod] + cmds[1:])
        print('map 433: %-36s %d changed' % ('RB Nyx', SL.set_pages(FILES[433], 433, 'RB Nyx', rpages, TAG)))


if __name__ == '__main__':
    main()
