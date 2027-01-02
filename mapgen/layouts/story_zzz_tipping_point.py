#!/usr/bin/env python3
"""The tipping point: Vex's five offers, the five people they hurt, three friends who notice, and Chapter 12's gate.
(Claude, 2026-12-22; design/RUIN_OUTLINE.md; plugins/Prismfall Core/079_TippingPoint.rb.)

Reuben, 2026-12-22: "I kinda want this to be a culmination of bad decisions that eventually cross a tipping point", "it
kinda feels like ur doing ruin on ur own accord with no external help/influence/assistance". And: "at no point in the
story does your choice of pokemon at any given time matter": nobody here says a word about the player's Pokemon.

  * Offers (Ch5 Lumen, Ch6 Mirefen, Ch7 Cindervault, Ch9 Verdance, Ch11 Skyreach): Vex, off the path, for that chapter.
  * The hurt: one person in the next chapter's town for each offer taken. They don't know. Nobody says it was wrong.
  * The friends: Tessa (Ch8), Juno (Ch10), Roman (Ch12, before you leave Skyreach), once enough has been taken.
  * The Veiled Throne (349): the WARNING box is gone. Over the line Vex speaks and the Plate can be taken; under it that
    choice isn't there. Both branches stay Gemini's, word for word.
Every event is named "RB ..." (the new story only). Lines are stand-ins in voice, for Gemini. Nobody tells you what you did: you hear the
door, the bell or somebody who doesn't know yet (PF-66, 2026-12-27; seven boxes with nobody saying them went). Run after
story_reboot_ch12.py (it patches that layer's events in the spec).

    python3 -I layouts/story_zzz_tipping_point.py && python3 -I build.py 180 220 240 260 280 300 320 340 349 --no-preview
"""
import os
import sys

import yaml

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import storylayer as SL
from story_reboot_ch1 import P, N, S, IF, CH, SE, NAMES, page, ev

TAG = 'tipping_point'
NAMES.update({'VEX': 'Vex', 'TESSA': 'Tessa', 'JUNO': 'Juno', 'ROMAN': 'Roman'})
FADE = {'tone': [-255, -255, -255, 0, 12]}
BACK_IN = {'tone': [0, 0, 0, 0, 16]}
GONE = {'selfswitch': ['A', True]}
BLANK = page([])


def ch(n): return {'var': ['STORY_CHAPTER', n]}
def step(var, n): return {'var': [var, n]}
def took(key): return 'Prismfall::Tipping.took?(:%s)' % key
def leave_scene(): return [FADE, {'wait': 6}, GONE, BACK_IN]


def offer(key, name, at, d, start, until, intro, yes, no, taken, left, ask=None):
    """Vex, from `start` (a page condition) until chapter `until`; gone once answered"""
    t = [S('Prismfall::Tipping.take(:%s)' % key)] + taken + leave_scene()
    l = [S('Prismfall::Tipping.leave(:%s)' % key)] + left + leave_scene()
    if ask:
        q, answer = ask
        body = intro + [CH([yes, no, q], [t, l, answer + [CH([yes, no], [t, l], cancel=1)]], cancel=1)]
    else:
        body = intro + [CH([yes, no], [t, l], cancel=1)]
    return ev('RB Vex offer (%s)' % name, at, BLANK, page(body, 'VEX', d, cond=start), page([], cond=ch(until)), page([], cond={'self': 'A'}))



# ---- the offers -------------------------------------------------------------------------------------------------------
def lumen_offer():
    return offer('vex_lumen', 'Lumen', (24, 37), 'up', ch(5), 6,
                 [P('VEX', 'smug', "Breathe easy, rookie. I'm off the clock—and by the look of your collar, so are you."),
                  N('Vex', "Funny little postscript from the other night. We lifted one thing out of that vault. One. And somebody left the latch swinging wide."),
                  P('VEX', 'neutral', "There's a cash-drawer sitting right inside the door. Nobody's tallied it yet, and the second they do, my name's going straight on the warrant."),
                  N('Vex', "Money's already spoken for either way. Only question is whether it buys you decent kit for the road or vanishes into somebody else's pocket.")],
                 'Go back for it.', 'Leave it.',
                 [FADE, {'wait': 20}, SE('Door enter'), {'wait': 30}, SE('GUI storage pick up'), {'wait': 20}, SE('Door exit'), {'wait': 10}, BACK_IN,
                  P('VEX', 'smug', "Four minutes. Nobody looked round. Why would they? You're the one who fought for the vault."),
                  N('Vex', "That envelope on top's got writing on it. ...No? Suit yourself.")],
                 [P('VEX', 'deadpan', "Your funeral. Somebody less fussy'll empty it before lunch.")])


def mirefen_offer():
    return offer('vex_mirefen', 'Mirefen', (39, 17), 'left', step('RB_CH6_STEP', 3), 7,
                 [P('VEX', 'neutral', "Hands off the belt—I'm done with the doc's prized swamp mud. Tonight it's just the clinic's back latch."),
                  N('Vex', "Ten minutes, tops. Corvin's down by the docks, the nurse already thinks you're a saint, and you're standing squarely where she'll step out."),
                  P('VEX', 'smug', "I walk off with three crates. One slips neatly into your pack. You've seen what clean medicine runs on the circuit.")],
                 'Keep her talking.', 'No.',
                 [N('Infirmary Nurse', "The gym? Oh, don't get me started. He scrubs that floor himself. Every morning, on his knees."), FADE, {'wait': 30},
                  SE('Door close'), {'wait': 24}, BACK_IN, N('Infirmary Nurse', "...Anyway. Listen to me go on. It's nice of you to ask. Nobody asks.")],
                 [P('VEX', 'deadpan', "Suit yourself. Heavy oak door anyway—saved my back.")])


def cindervault_offer():
    return offer('vex_cindervault', 'Cindervault', (26, 25), 'left', step('RB_CH7_STEP', 1), 8,
                 [P('VEX', 'neutral', "You pace that south gate road half the evening. Watchmen love seeing your shadow pass—makes 'em feel covered."),
                  N('Vex', "Tonight's job is even simpler: stroll the opposite side of town. Eat something warm. Don't look south."),
                  P('VEX', 'smug', "Fifty thousand in clean coin, plus a battle band I've got zero use for. Never been much for brawling myself.")],
                 'Walk somewhere else.', 'No.',
                 [FADE, {'wait': 20}, N('Cindervault Cook', "Sit, sit! There's plenty. You're the one who walks the south road of an evening, aren't you?"),
                  {'wait': 30}, SE('Bell'), {'wait': 24}, SE('Bell'), {'wait': 24}, SE('Bell'), N('Cindervault Cook', "...That's the south gate. That's the bell on the south gate."),
                  SE('Bell'), {'wait': 24}, SE('Bell'), {'wait': 24}, BACK_IN],
                 [P('VEX', 'deadpan', "Fair enough. Pretend I never stepped out of the alley.")],
                 ask=("What's coming through?", [P('VEX', 'deadpan', "Tell you that and you'd have to grow a conscience about it. Easier for both of us if you just like soup.")]))


def verdance_offer():
    return offer('vex_verdance', 'Verdance', (51, 41), 'down', step('RB_CH9_STEP', 2), 10,
                 [P('VEX', 'smug', "Word travels fast—heard you held the line. Half this town would hand you their house keys right now. Everything except the strongroom."),
                  N('Vex', "Six digits. Belong to a quiet kid named Wendell who waters the conservatory ferns. The ledger stamps his code automatically."),
                  P('VEX', 'neutral', "He'll blink twice, swear he never touched it, and they'll probably let him off. Kid's got the kind of honest face juries forgive.")],
                 'Take the numbers.', 'Leave the boy out of it.',
                 [FADE, {'wait': 20}, SE('PC access'), {'wait': 16}, SE('Door enter'), {'wait': 20}, N('Strongroom Ledger', "11:40. WENDELL."), {'wait': 14}, BACK_IN],
                 [P('VEX', 'deadpan', "Somebody always holds the bag, kid. Usually you just don't have to hear their first name.")])


def skyreach_offer():
    return offer('vex_skyreach', 'Skyreach', (16, 22), 'right', step('RB_CH11_STEP', 2), 12,
                 [P('VEX', 'neutral', "Saw your face tacked to the harbour post. Mine's been flapping up there for five winters—after a while you start critiquing the artist."),
                  N('Vex', "There's a courier in town slipping letters past the checkpoints in her coat lining. Helps people like us keep breathing."),
                  P('VEX', 'smug', "Drop her name to the watch and every pair of boots on this ridge pivots right off your heels. You don't lift a finger—just tell me what she's called.")],
                 'Tell him.', 'Say nothing.',
                 [{'wait': 34}, P('VEX', 'neutral', "...Huh. Honestly figured you'd make me ask twice.")],
                 [P('VEX', 'deadpan', "Have it your way. Keep your collar pulled high.")])


# ---- the people ---------------------------------------------------------------------------------------------------------
def person(key, name, at, sprite, d, chapter, until, lines, again):
    """A person who is only here if the offer was taken. The map can't ask that on a page, so a first page looks once."""
    look = [IF(took(key), [{'selfswitch': ['A', True]}], [{'selfswitch': ['D', True]}])]
    talk = [IF('$game_self_switches[[$game_map.map_id, @event_id, "B"]]', again, lines + [{'selfswitch': ['B', True]}])]
    return ev('RB ' + name, at,
              BLANK,
              page(look, cond=ch(chapter), trigger='parallel', through=True),
              page(talk, sprite, d, cond={'self': 'A', 'var': ['STORY_CHAPTER', chapter]}),
              page([], cond={'self': 'D'}),
              page([], cond=ch(until)))


def lowlight_nurse():
    who = 'Lowlight Nurse'
    return person('vex_lumen', who, (35, 18), 'NPC 16', 'up', 6, 8,
                  [N(who, "I walked here from Lumen. Somebody told me the doctor gives things away."),
                   N(who, "We had enough put by for the winter. It was in the vault. We thought that was the safe place."),
                   N(who, "They got their Plate, and then they took forty children's coats on the way out. Who does that?")],
                  [N(who, "It had LOWLIGHT CLINIC written on it. It was the first thing on the pile.")])


def mirefen_orderly():
    who = 'Mirefen Orderly'
    return person('vex_mirefen', who, (20, 24), 'NPC 17', 'down', 7, 9,
                  [N(who, "Do you sell... no, of course you don't. Sorry. I'm asking everybody."),
                   N(who, "We had four crates on Monday. Corvin's been cutting doses in half since Wednesday. He hasn't slept."),
                   N(who, "The nurse was at the door the whole time. She was talking to somebody about the gym.")],
                  [N(who, "She keeps saying how nice they were.")])


def south_gate():
    who = 'Woman with a Blanket'
    return person('vex_cindervault', who, (14, 11), 'NPC 19', 'down', 8, 10,
                  [N(who, "We're from the lodgings by the south gate. In Cindervault. The ones that aren't there now."),
                   N(who, "Nobody died. People keep saying that to me."),
                   N(who, "The watch say the road was empty. Somebody usually walks it. That night nobody did.")],
                  [N(who, "It's cold, isn't it, for somewhere underground.")])


def wendell():
    who = 'Wendell'
    return person('vex_verdance', who, (20, 23), 'NPC 05', 'down', 10, 12,
                  [N(who, "I water ferns. I was good at it. They said the book doesn't lie."),
                   N(who, "Warden Juno cried. That was the worst bit. I wish she'd shouted."),
                   N(who, "Do they have ferns up here?")],
                  [N(who, "It's all right. I'm good with people, too.")])


def couriers_girl():
    who = "Courier's Girl"
    return person('vex_skyreach', who, (25, 32), 'NPC 03', 'down', 12, 14,
                  [N(who, "Are you from the Gale Post? My mum does the north route. She's four days late."),
                   N(who, "She's never late. She says people are waiting, so you can't be."),
                   N(who, "If you see her, tell her I've been doing the lamps.")],
                  [N(who, "I'm not worried. I'm just standing here.")])


# ---- the friends --------------------------------------------------------------------------------------------------------
def friend(who, name, at, d, cond_page, until, need, lines, gone=()):
    look = [IF('Prismfall::Tipping.count >= %d' % need, [{'selfswitch': ['A', True]}], [{'selfswitch': ['D', True]}])]
    var = cond_page['var']
    return ev('RB %s (notices)' % name, at,
              BLANK,
              page(look, cond=cond_page, trigger='parallel', through=True),
              page(lines + leave_scene_c(), who, d, cond={'self': 'A', 'var': var}),
              page([], cond={'self': 'D'}),
              page([], cond=ch(until)),
              *[page([], cond=c) for c in gone],
              page([], cond={'self': 'C'}))


def leave_scene_c(): return [FADE, {'wait': 6}, {'selfswitch': ['C', True]}, BACK_IN]


def tessa():
    return friend('TESSA', 'Tessa', (18, 18), 'right', step('RB_CH8_STEP', 1), 9, 2,
                  [SE('GUI menu close'), {'wait': 14}, P('TESSA', 'neutral', "Nothing. Just notes."),
                   P('TESSA', 'deadpan', "You've got new things. No, they're nice. I was only wondering where you shop.")])


def juno():
    return friend('JUNO', 'Juno', (48, 45), 'down', ch(10), 11, 3,
                  [P('JUNO', 'sad', "Are you sleeping?"),
                   N('Juno', "You keep looking like you're about to say something, and then you don't."),
                   P('JUNO', 'neutral', "You could just tell me. Whatever it is. I'd much rather hear it from you."),
                   CH(["I'm fine."], [[P('JUNO', 'happy', "Okay."), P('JUNO', 'neutral', "...Okay. I believe you.")]], cancel=0)])


def roman():
    return friend('ROMAN', 'Roman', (24, 22), 'left', ch(12), 13, 3,
                  [P('ROMAN', 'deadpan', "Five Badges ago you were counting coins for Potions."),
                   N('Roman', "I know what a circuit purse pays, and I know what's on your shelf. I can add."),
                   P('ROMAN', 'neutral', "I'm not asking. I just want you to know that I can add.")],
                  gone=[step('RB_CH12_STEP', 1)])                                    # by then he's in Lucent, at the foot of Ilsa's steps (story_reboot_ch12.py)


# ---- 349: the Veiled Throne ----------------------------------------------------------------------------------------------
PULL, KNEEL = 'Pull Champion Harlan clear and retreat', "Lower your Poké Balls and kneel to Orin's Mandate"


def vex_pitch():
    say = [("vex_lumen", "You took the winter money in Lumen. It was written on the envelope."),
           ("vex_mirefen", "You held a nurse at her own door while I emptied the shelves behind her."),
           ("vex_cindervault", "You had a nice dinner while the south gate burned."),
           ("vex_verdance", "You let a boy who waters ferns carry it for you."),
           ("vex_skyreach", "You gave me a woman's name, and you didn't make me ask twice.")]
    return ([SE('Door close'), {'wait': 14}, *[x for _ in range(4) for x in (SE('clap'), {'wait': 14})],                      # slowly, behind one of the mirrors
             P('VEX', 'smug', "Don't mind me. I only came to see which one of them you'd pick."),
             N('Vex', "Two old men, fighting over who gets to keep it. Twelve years of this. Neither of them has looked at you once.")]
            + [IF(took(k), [P('VEX', 'neutral', t)]) for k, t in say]
            + [IF("pf_chose?(:ch8_reids_bridge, :let_cross)", [N('Vex', "You stood on a bridge and let your friend walk over to us.")]),
               P('VEX', 'deadpan', "And every time, you came out the next morning and they cheered."),
               N('Vex', "You know what that makes you? The only person in this room who's any good at this."),
               P('VEX', 'smug', "So stop carrying it for other people. Take it.")])


def patch_throne():
    """in place of the WARNING and the three choices: the gate, around Gemini's own branches"""
    path = os.path.join(SL.HERE, 'specs', '349_palace_veiled_throne.yaml')
    doc = next(d for d in yaml.safe_load_all(open(path, encoding='utf-8')) if d and d.get('id') == 349)
    evs, n = [], 0

    def fix(cmds):
        nonlocal n
        out, i = [], 0
        while i < len(cmds):
            c = cmds[i]
            if isinstance(c, str) and c.startswith('WARNING:') and i + 1 < len(cmds) and isinstance(cmds[i + 1], dict) and 'choices' in cmds[i + 1]:
                canon, ruin, kneel = cmds[i + 1]['branches']
                walked = [P('VEX', 'deadpan', "...After all that. Huh.")] + canon
                out.append(IF('Prismfall::Tipping.tipped?', vex_pitch() + [CH(['Pull Harlan clear.', 'Take it.', 'Kneel to Orin.'], [walked, ruin, kneel], cancel=0)],
                              [CH([PULL, KNEEL], [canon, kneel], cancel=0)]))
                n += 1
                i += 2
                continue
            if isinstance(c, dict):
                c = dict(c)
                for k in ('then', 'else'):
                    if isinstance(c.get(k), list): c[k] = fix(c[k])
            out.append(c)
            i += 1
        return out

    for e in doc['events']:
        before = n
        e = dict(e)
        if 'pages' in e: e['pages'] = [dict(p, commands=fix(p.get('commands') or [])) for p in e['pages']]
        if n > before: evs.append((e, e.get('story')))
    if evs:
        for e, tag in evs: SL.patch('349_palace_veiled_throne.yaml', 349, siblings(doc, tag, e), tag=tag)
    elif 'Prismfall::Tipping.tipped?' not in open(path, encoding='utf-8').read():
        raise SystemExit('story_zzz_tipping_point: no WARNING and no gate on 349')
    return n


def siblings(doc, tag, changed):
    """storylayer drops a layer's events it isn't handed: hand it that layer's others as they are now"""
    path = os.path.join(SL.HERE, 'specs', '349_palace_veiled_throne.yaml')
    now = next(d for d in yaml.safe_load_all(open(path, encoding='utf-8')) if d and d.get('id') == 349)
    return [changed if e.get('name') == changed['name'] else e for e in now['events'] if e.get('story') == tag]


MAPS = {180: [lumen_offer], 220: [mirefen_offer, lowlight_nurse], 240: [cindervault_offer, mirefen_orderly], 260: [south_gate, tessa],
        280: [verdance_offer, juno], 300: [wendell], 320: [skyreach_offer, roman], 340: [couriers_girl]}


def main():
    from story_zzz_early_faces import spec_of
    for mid, makes in sorted(MAPS.items()):
        evs = [m() for m in makes]
        doc = next(d for d in yaml.safe_load_all(open(os.path.join(SL.HERE, 'specs', spec_of(mid)), encoding='utf-8')) if d and d.get('id') == mid)
        clash = [e['name'] for e in doc['events'] if e.get('story') != TAG and e.get('name') in [x['name'] for x in evs]]
        if clash: raise SystemExit('story_zzz_tipping_point: map %d already has %s' % (mid, clash))   # merge() goes by name
        SL.patch(spec_of(mid), mid, evs, tag=TAG)
    n = patch_throne()
    print('story_zzz_tipping_point: 5 offers, 5 people, 3 friends; the Veiled Throne %s' % ('gated (%d strips)' % n if n else 'already gated'))


if __name__ == '__main__':
    main()
