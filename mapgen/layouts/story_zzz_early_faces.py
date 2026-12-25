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
    talk = [SE('Cries/SALAMENCE'), P('SIGRUN', 'neutral', "Easy. Boots still. She doesn't mind company—she minds people who snatch at the air."),
            N('Dragon Rider', "Been pulling Kilowattrel straight off the cliff thermals all morning, one an hour. Half the harbour's going to start shouting before noon."),
            P('SIGRUN', 'serious', "Hm. You're sizing her up the exact way she sizes up the gulls.")]
    go = fight('sigrun',
               [P('SIGRUN', 'surprised', "...Well, now."), N('Dragon Rider', "Any idea how many trainers have put her wings in the grass?"),
                N('Dragon Rider', "Save your breath. There aren't any. Until five seconds ago.")],
               [P('SIGRUN', 'neutral', "She enjoyed that. Trust me—when she doesn't, she leaves riders halfway down the scree."),
                N('Dragon Rider', "Grow a thicker coat, then walk north until the road runs out of north.")],
               [P('SIGRUN', 'happy', "Hah! Look at that scorch along her crest—you actually left a mark on her."),
                N('Dragon Rider', "She'll brag about that scar for ten winters. Pocket the shed fang, and come find the high ice once you've grown into it.")])
    talk += choice('Step closer.', 'Back away.', go + leave(['RB Early Salamence']), [N('Dragon Rider', "Smart. Knowing when not to step into the downdraft is Lesson One.")])
    return [face('Early Sigrun', (51, 55), 'SIGRUN', 'left', 3, 5, talk),
            face('Early Salamence', (53, 55), 'Followers/SALAMENCE', 'left', 3, 5, [SE('Cries/SALAMENCE'), "It measures you, glances back at the circling gulls, then fixes both bright eyes squarely on you."], step=True)]


def bazaar():
    talk = [P('ANJA', 'neutral', "Lake Rime ice! Fresh off the northern shelf! Going fast—no, genuinely, look at the crate, it's turning into a river!"),
            N('Ice-Seller', "Two weeks on runners, one on a salt-barge, and this miserable desert eats the whole lot before midday. I've done the sums. I hate the sums."),
            P('ANJA', 'serious', "Worse, my team's sulking under wet burlap and itching to punch something cold. You've got sturdy boots. You'll do.")]
    go = fight('anja',
               [P('ANJA', 'happy', "Ha! Crisp footwork—I'll give you that."), N('Ice-Seller', "Just don't go bragging in Rimeholt that you beat them in forty-degree dust. They were half soup.")],
               [P('ANJA', 'deadpan', "Dripping down to their ankles and they still folded you."), N('Ice-Seller', "Come meet them when the lake's frozen solid. Bring a real coat.")])
    talk += choice('Fine. Quickly.', 'Not in this heat.', go + leave(), [N('Ice-Seller', "Can't blame you. Give it an hour and we'll be selling lukewarm lake-water.")])
    return [face('Early Anja', (28, 32), 'ANJA', 'down', 5, 6, talk)]


def mirefen():
    talk = [N('Lamplighter', "Three oil-lamps snuffed dead along the south boardwalk. Filled every single reservoir myself at dawn."),
            N('Lamplighter', "Not a breath of wind, either—just a shadow leaning where there shouldn't be a post. You've got Pokémon. You go.")]
    go = [SE('Door close'), DARK, {'wait': 30}, "Every oil-lamp down the boardwalk snaps black at once.",
          "A quiet shadow settles right behind your shoulder, smelling faintly of rain and ink.", 'Somebody: "Eyes down, darling. The dark sees better when you don\'t blink."'] + \
        fight('nyx',
              ["The wicks catch fire again, one by one down the planks. Not a footprint left in the mist.", "Tucked neatly against your boot-toe sits a small dark token, still cool to the touch."],
              ["The wicks catch fire again, one by one down the planks. The boardwalk is empty.", "Your Poké Balls lie lined up straight on the railing, every bruised partner already tended and warm."]) + \
        [GONE, LIGHT, N('Lamplighter', "...Every single wick's burning clean. Who in blazes was down there?!")]
    talk += choice('Go and look.', 'Leave it.', go, [N('Lamplighter', "Fair enough. We'll both watch the fog from this end.")])
    return [face('Early Lamplighter', (31, 34), 'NPC 19', 'down', 6, 7, talk)]


def skyreach():
    talk = [SE('Cries/ZYGARDE'), P('HARLAN', 'neutral', "Steady, boy. It's only the iron guy-wires singing. Mast's been humming off-key ever since the ice cracked at Rimeholt."),
            N('Harlan', "He hears the ground groaning weeks before my old knees do. So we walk the ridge-lines and stand on loud places till they quiet down."),
            P('HARLAN', 'happy', "Ten badges on your collar already. Last I watched, you were scraping mud off your fourth."),
            N('Harlan', "He's curious what sort of spine you've grown—and honestly, so am I. Just him. Just this small piece of him.")]
    go = fight('harlan',
               [P('HARLAN', 'happy', "Hah! Clean, fearless, right into the wind. That was good."), N('Harlan', "Ten percent of him—I caught you counting his ribs."),
                N('Harlan', "Pray Velmora stays quiet enough that you never have to stand across from the rest.")],
               [P('HARLAN', 'neutral', "Take a breather on the rail, kid. He forgets his own weight, and I'm old enough I should've warned you."),
                N('Harlan', "Ten percent. Keep walking, \\PN—you're going to want the other ninety standing behind your shoulder, not across from it.")])
    talk += choice("I'll take him.", 'Not today.', go + leave(['RB Early Zygarde']), [N('Harlan', "Smart knowing your own footing. We'll be here till the steel stops humming.")])
    return [face('Early Harlan', (22, 17), 'HARLAN', 'down', 11, 12, talk),
            face('Early Zygarde', (23, 17), 'Followers/ZYGARDE_1', 'down', 11, 12, [SE('Cries/ZYGARDE'), "One hexagonal ear tilts intently toward the humming steel mast."], step=True)]


def ironreach():
    talk = [P('MAGNUS', 'angry', "The vein is inked on MY survey! The anchor-bolts are MY alloy! The hoist cable is MY gauge!"),
            P('BASTIAN', 'happy', "And that bedrock was sitting here five thousand years before your blueprint had wet ink, and it hasn't signed a single invoice!"),
            P('MAGNUS', 'serious', "You—young trainer. Explain to this living quarry what a binding specification is."),
            P('KAITO', 'deadpan', "They've been yelling over the same bolt-head since porridge. Step in beside me a second, \\PN."),
            N('Kaito', "Here in Ironreach we settle stubborn arguments one way: loud, two-on-two. My rookies have been itching to test their legs anyway.")]
    go = fight('stonework',
               [P('BASTIAN', 'happy', "Bwahah! Flattened both of us in the same dust-cloud! Settled, then—belongs to the kid!"),
                P('MAGNUS', 'deadpan', "Field prototypes. Put it in the minutes that those units were strictly uncalibrated prototypes."),
                P('KAITO', 'happy', "Sharp instincts. Pit's waiting whenever you're ready to face me instead of standing beside me.")],
               [P('MAGNUS', 'serious', "Q.E.D. Tempered steel holds the line. Enter that into the ledger."),
                P('BASTIAN', 'neutral', "Your steel only held because my granite took the first hit, you beanpole!"),
                P('KAITO', 'neutral', "...They'll still be arguing when the evening shift rings. Catch your breath and find me down in the pit.")])
    talk += choice("Let's settle it.", 'Leave them to it.', go + leave(['RB Early Magnus']), [N('Kaito', "Wise call. Give them an hour and they'll run out of voice—maybe.")])
    return [face('Early Bastian', (21, 12), 'BASTIAN', 'right', 8, 9, talk, start={'var': ['RB_CH8_STEP', 1]}), face('Early Magnus', (23, 12), 'MAGNUS', 'left', 8, 9, talk, start={'var': ['RB_CH8_STEP', 1]})]


def sled_market():
    talk = [P('CELESTINE', 'neutral', "'...and the very small dragon-slayer planted both mittens on her hips and declared: I am NOT small, I am merely standing very far away!'"),
            N('Sled-Child', "Do the dragon part! Do the roaring part!"),
            P('CELESTINE', 'happy', "Oh, I can't roar properly with tea on my breath—I need a proper terrifying dragon to step onto the snow."),
            N('Storyteller', "Be our dragon for five minutes? My little knights are tiny, I promise they'll go easy on your scales.")]
    go = fight('celestine',
               [P('CELESTINE', 'happy', "And the great dragon won! That happens in the honest stories too—makes for a brisker bedtime."),
                N('Storyteller', "Look at their faces—not a single tear. They think they stood down a legend. And honestly, they did.")],
               [P('CELESTINE', 'happy', "And down went the terrible dragon in a drift of snow, and the whole market burst into applause!"),
                N('Sled-Child', "AGAIN! DO IT AGAIN!"), N('Storyteller', "Not tonight, little knights—our dragon's earned a rest. You played a marvellous beast.")])
    talk += choice('Be the dragon.', 'Not tonight.', go + leave(), [N('Storyteller', "Alas, then I'll have to play the dragon myself—and my roar sounds like a kettle whistling.")])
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
