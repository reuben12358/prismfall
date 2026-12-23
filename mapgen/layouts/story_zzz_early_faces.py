#!/usr/bin/env python3
"""Early Faces: later characters you fight long before their chapter (Claude, 2026-12-22; design/EARLY_FACES.md).

Reuben, 2026-12-22: "what are your thoughts on 'later characters' cameo-ing early? ... draw upon them for inspiration".
Six optional fights, one a chapter at most; the fights themselves are plugins/Prismfall Trials/020_Trials_EarlyFaces.rb
and tools/content/early_faces.py. Every event is named "RB ..." (the new story only), stands on an open, reachable tile
off every path's choke point (picked from the built map), is there for its chapter only, and is gone once fought.
Lines are stand-ins in voice, for Gemini; so is the staging.

    python3 -I layouts/story_zzz_early_faces.py && python3 -I build.py 200 220 260 304 324 561 --no-preview
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import storylayer as SL
from story_reboot_ch1 import P, N, S, IF, CH, SE, NAMES, page, ev

TAG = 'early_faces'
NAMES.update({'SIGRUN': 'Dragon Rider', 'ANJA': 'Ice-Seller', 'HARLAN': 'Harlan', 'MAGNUS': 'Foundry Man',
              'BASTIAN': 'Old Miner', 'CELESTINE': 'Storyteller', 'KAITO': 'Kaito'})
DARK = {'tone': [-255, -255, -255, 0, 10]}
LIGHT = {'tone': [0, 0, 0, 0, 24]}
GONE = {'selfswitch': ['A', True]}


def ch(n): return {'var': ['STORY_CHAPTER', n]}


def fight(who, won, lost, marked=None):
    """the fight, what they say after it, and they leave"""
    els = lost if marked is None else [IF('Prismfall::EarlyFaces.result(:%s) == :marked' % who, marked, lost)]
    return [IF('Prismfall::EarlyFaces.fight(:%s)' % who, won, els)]


def leave(others=()):
    return [DARK, {'wait': 8}, GONE] + [S('Prismfall::EarlyFaces.gone("%s")' % o) for o in others] + [LIGHT]


def face(name, at, sprite, d, first, until, talk, step=False, start=None):
    """there from chapter `first` until chapter `until` begins, and gone once fought"""
    return ev('RB ' + name, at, page([]), page(talk, sprite, d, cond=start or ch(first), step=step), page([], cond=ch(until)),
              page([], cond={'self': 'A'}))


def choice(yes, no, then, els): return [CH([yes, no], [then, els], cancel=1)]


def gullcry():
    talk = [SE('Cries/SALAMENCE'), P('SIGRUN', 'neutral', "Slowly. She doesn't mind people. She minds people who hurry."),
            N('Dragon Rider', "She's been taking the Kilowattrel off these cliffs, one a day. Somebody down there will complain soon."),
            P('SIGRUN', 'serious', "You're looking at her the way she looks at them.")]
    go = fight('sigrun',
               [P('SIGRUN', 'surprised', "..."), N('Dragon Rider', "Do you know how many people have put her on the ground?"),
                N('Dragon Rider', "No. You wouldn't. Neither would they. There aren't any.")],
               [P('SIGRUN', 'neutral', "She liked that. She doesn't bring people back in one piece when she doesn't."),
                N('Dragon Rider', "Grow. Then come north until there isn't any more north.")],
               [P('SIGRUN', 'happy', "Look at that. You marked her."),
                N('Dragon Rider', "She'll wear it for years. Keep the fang, she sheds them. Come north when you've grown.")])
    talk += choice('Step closer.', 'Back away.', go + leave(['RB Early Salamence']), [N('Dragon Rider', "Good. That's the first thing I'd teach you.")])
    return [face('Early Sigrun', (51, 55), 'SIGRUN', 'left', 3, 5, talk),
            face('Early Salamence', (53, 55), 'Followers/SALAMENCE', 'left', 3, 5, [SE('Cries/SALAMENCE'), "It looks at you, then at the gulls, then at you."], step=True)]


def bazaar():
    talk = [P('ANJA', 'neutral', "Lake ice! From the north! Going fast! No, really, look at it, it's going!"),
            N('Ice-Seller', "Two weeks on a sled, one on a barge, and it lasts a morning. I've done the sums. I don't like the sums."),
            P('ANJA', 'serious', "And they won't stop crying about the sun. They want to hit something. You'll do.")]
    go = fight('anja',
               [P('ANJA', 'happy', "Ha! All right. You're quick."), N('Ice-Seller', "Don't tell anyone in Rimeholt that you beat them. They weren't themselves.")],
               [P('ANJA', 'deadpan', "Half melted, and they still did that to you."), N('Ice-Seller', "Come and see them at home. Bring a coat.")])
    talk += choice('Fine. Quickly.', 'Not in this heat.', go + leave(), [N('Ice-Seller', "Suit yourself. We'll be a puddle by noon.")])
    return [face('Early Anja', (28, 32), 'ANJA', 'down', 5, 6, talk)]


def mirefen():
    talk = [N('Lamplighter', "That's three lamps out along the south walk. I filled them this morning."),
            N('Lamplighter', "I'm not going back down there. You've got Pokémon. You go.")]
    go = [SE('Door close'), DARK, {'wait': 30}, "Every lamp on the walk goes out at once.",
          "Somebody is standing very close to you.", 'Somebody: "Don\'t look up, love."'] + \
        fight('nyx',
              ["The lamps come back, one at a time. There's nobody there.", "Something small has been left on the boards for you."],
              ["The lamps come back, one at a time. There's nobody there.", "Your Pokémon have been laid out neatly, side by side, and somebody has seen to them."]) + \
        [GONE, LIGHT, N('Lamplighter', "...They're all lit. What did you do?")]
    talk += choice('Go and look.', 'Leave it.', go, [N('Lamplighter', "Then we'll both stand here.")])
    return [face('Early Lamplighter', (31, 34), 'NPC 19', 'down', 6, 7, talk)]


def skyreach():
    talk = [SE('Cries/ZYGARDE'), P('HARLAN', 'neutral', "Easy. It's only the mast. It's been humming since the ice broke at Rimeholt."),
            N('Harlan', "He hears it before I do. So we walk, and we stand on things until they stop."),
            P('HARLAN', 'happy', "Ten badges now. You were working on your fourth."),
            N('Harlan', "He wants to know what you're like. So do I. Just him. Just this much of him.")]
    go = fight('harlan',
               [P('HARLAN', 'happy', "Good. That was good."), N('Harlan', "That was ten percent of him. I saw you wondering."),
                N('Harlan', "I hope you never have to see the rest.")],
               [P('HARLAN', 'neutral', "Sit down a minute. He doesn't know his own strength. I do, and I should have said."),
                N('Harlan', "Ten percent. Keep walking, \\PN. You'll want the other ninety on your side.")])
    talk += choice("I'll take him.", 'Not today.', go + leave(['RB Early Zygarde']), [N('Harlan', "No shame in that. We'll be here till the humming stops.")])
    return [face('Early Harlan', (22, 17), 'HARLAN', 'down', 11, 12, talk),
            face('Early Zygarde', (23, 17), 'Followers/ZYGARDE_1', 'down', 11, 12, [SE('Cries/ZYGARDE'), "It has one ear turned to the mast."], step=True)]


def ironreach():
    talk = [P('MAGNUS', 'angry', "The seam is on my survey. The bolts are my bolts. The lift is my lift."),
            P('BASTIAN', 'happy', "And the rock's older than the pair of us, and it hasn't signed anything!"),
            P('MAGNUS', 'serious', "You. Tell this man what a contract is."),
            P('KAITO', 'deadpan', "They've been at this since breakfast. Stand with me a minute, \\PN."),
            N('Kaito', "In Ironreach we have a way of settling it. Loudly. My rookies are up. They've grown.")]
    go = fight('stonework',
               [P('BASTIAN', 'happy', "Hah! Flattened! Both of us! That's settled, then: neither."),
                P('MAGNUS', 'deadpan', "They were prototypes. I would like it noted that they were prototypes."),
                P('KAITO', 'happy', "Good. The pit's open whenever you want me to be the one across from you.")],
               [P('MAGNUS', 'serious', "There. Steel holds. Write that down."),
                P('BASTIAN', 'neutral', "Steel held because the rock was standing in front of it, you lamppost."),
                P('KAITO', 'neutral', "...They'll go on until supper. Come and find me in the pit when you've got your breath.")])
    talk += choice("Let's settle it.", 'Leave them to it.', go + leave(['RB Early Magnus']), [N('Kaito', "Wise. They'll still be here.")])
    return [face('Early Bastian', (21, 12), 'BASTIAN', 'right', 8, 9, talk, start={'var': ['RB_CH8_STEP', 1]}), face('Early Magnus', (23, 12), 'MAGNUS', 'left', 8, 9, talk, start={'var': ['RB_CH8_STEP', 1]})]


def sled_market():
    talk = [P('CELESTINE', 'neutral', "...and the very small dragon-slayer said, I am not small, I am only far away."),
            N('Sled-Child', "Do the fight! Do the fight part!"),
            P('CELESTINE', 'happy', "I can't do the fight part. I need somebody to be the dragon."),
            N('Storyteller', "Would you be the dragon? They're very little. They'll be careful with you.")]
    go = fight('celestine',
               [P('CELESTINE', 'happy', "And the dragon won! That does happen. It's a shorter story."),
                N('Storyteller', "Look, they're not even sad. They think they were brave. They were, you know.")],
               [P('CELESTINE', 'happy', "And the dragon lay down in the snow, and everybody clapped."),
                N('Sled-Child', "AGAIN!"), N('Storyteller', "Not tonight. The dragon's tired. You were very good.")])
    talk += choice('Be the dragon.', 'Not tonight.', go + leave(), [N('Storyteller', "Then I'll have to be the dragon. I'm a terrible dragon.")])
    return [face('Early Celestine', (20, 21), 'CELESTINE', 'down', 10, 11, talk)]


MAPS = {561: ('561_gullcry_cliffs.yaml', gullcry), 200: ('200', bazaar), 220: ('220', mirefen), 324: ('324', skyreach),
        260: ('260', ironreach), 304: ('304', sled_market)}


def spec_of(mid):
    import yaml
    d = os.path.join(SL.HERE, 'specs')
    for f in sorted(os.listdir(d)):
        if not f.endswith('.yaml'): continue
        for chunk in open(os.path.join(d, f), encoding='utf-8').read().split('\n---\n'):
            if ('id: %d\n' % mid) in chunk + '\n' and (yaml.safe_load(chunk) or {}).get('id') == mid: return f
    raise SystemExit('story_zzz_early_faces: no spec for map %d' % mid)


def main():
    for mid, (_f, make) in sorted(MAPS.items()):
        SL.patch(spec_of(mid), mid, make(), tag=TAG)
    print('story_zzz_early_faces: 6 fights on %s' % ', '.join(map(str, sorted(MAPS))))


if __name__ == '__main__':
    main()
