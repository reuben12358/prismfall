#!/usr/bin/env python3
"""Who you become: the decisions of Acts I to III, mended. (Claude, 2026-12-23; design/WHO_YOU_BECOME.md; Core 085 + 052.)

Reuben, 2026-12-23, on the six problems the review found: "fix these first then and then lets start to think about endings".

  * About Pokemon: the moths in the shrine's cages (Ch2, :ch2_moths), Kyogre after the fight (Ch10, :ch10_kyogre), and the
    throne (Ch12, :ch12_throne), which now asks everybody: Harlan, the Mind Plate or Zygarde, and you can only reach one.
  * Verdance (Ch9) has a third answer: "It's your town, Juno. Send me where you need me." It was the third time the story asked people or
    the Plate; now it also asks who gets to decide.
  * Mirefen's third road costs somebody: the barges go home empty, and they were Lumen's. The vault costs a baker his oven.
  * Mila's broadcast (Ch11, :ch11_broadcast) is heard: she says it herself, and asks you first whether Reid is in it.
  * The Plate count (Core 052): when Orin tries the Crucible early (Ch16) the people you stood with turn out. The Game Over is
    for the player nobody comes for.
  * People bring it up. Every one of these decisions is talked about at least twice later, and somebody always minds.

The last built word of a scene stays its author's: this layer rebuilds a scene from its own layer's source and puts lines
in. So run it AFTER story_reboot_ch6, 8, 9, 10, 12, 13, 16, 19 and story_zzz_tipping_point (it re-runs the scenes it needs).
Every event is named "RB ..." (the new story only). Lines are stand-ins in voice, for Gemini. Nobody says a word about the
player's Pokemon, nobody warns you, and there are no narration boxes.

    python3 -I layouts/story_zzz_who_you_become.py && python3 -I build.py 130 220 280 308 320 349 363 400 433 440 488 569 635 680 712 730 746 893 --no-preview
    Test: tools/harness/run_who_you_become.rb
"""
import os
import sys

import yaml

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import storylayer as SL
import story_reboot_ch6 as C6
import story_reboot_ch8 as C8
import story_reboot_ch9 as C9
import story_reboot_ch10 as C10
import story_reboot_ch11 as C11
import story_reboot_ch12 as C12
import story_reboot_ch13 as C13
from story_reboot_ch13 import SHAKE, FLASH, BUBBLE, TURN, WALK, GONE, extra      # the stage business
import story_reboot_ch16 as C16
import story_reboot_ch17 as C17
import story_reboot_ch19 as C19
import story_zzz_tipping_point as TIP
from story_reboot_ch1 import P, N, S, IF, CH, MV, SE, NAMES, page, ev
from story_zzz_early_faces import spec_of

TAG = 'who_you_become'
NAMES.update({'TESSA': 'Tessa', 'TAMSIN': 'Tamsin', 'ANJA': 'Anja', 'ROOK': 'Rook', 'ILSA': 'Ilsa', 'MILA': 'Mila', 'JUNO': 'Juno',
              'CELESTINE': 'Celestine', 'ILANA': 'Ilana', 'ODESSA': 'Odessa', 'ROMAN': 'Roman', 'MAREN': 'Maren', 'BRANN': 'Brann', 'HOLLIS': 'Hollis', 'CORVIN': 'Corvin', 'REID': 'Reid', 'BASTIAN': 'Bastian', 'VEX': 'Vex'})
GRAN = "Mila's Grandmother"
BLANK = page([])
FADE = [{'tone': [-255, -255, -255, 0, 16]}, {'wait': 20}]
BACK_IN = [{'tone': [0, 0, 0, 0, 16]}, {'wait': 16}]
RUIN = 'Prismfall::Tallies.ruin?'


def ch(n): return {'var': ['STORY_CHAPTER', n]}
def chose(key, val): return 'pf_chose?(:%s, :%s)' % (key, val)
def show(name): return MV(name, [{'opacity': 255}])
def go(name): return MV(name, [{'opacity': 0}])


def by(key, said, none=None):
    """what somebody says about a decision: {value: commands}; `none` for a save from before it was asked"""
    out = none
    for val, cmds in reversed(list(said.items())):
        out = [IF(chose(key, val), cmds, out) if out is not None else IF(chose(key, val), cmds)]
    return out


def walk(cmds, fix):
    """`fix(list)` on every command list of the event, inside out"""
    out = []
    for c in cmds:
        if isinstance(c, dict):
            c = dict(c)
            for k in ('then', 'else'):
                if isinstance(c.get(k), list): c[k] = walk(c[k], fix)
            if 'choices' in c: c['branches'] = [walk(b, fix) for b in c['branches']]
        out.append(c)
    return fix(out)


class Put:
    """Puts lines into another layer's scene. `at(words, ...)`: the line that has `words` in it; before, after or in its place"""

    def __init__(self): self.rules, self.hits = [], []

    def at(self, words, cmds, how='after'):
        self.rules.append((words, cmds, how)); self.hits.append(0)
        return self

    def __call__(self, cmds):
        out = []
        for c in cmds:
            hit = next((i for i, (w, _c, _h) in enumerate(self.rules) if isinstance(c, str) and w in c), None)
            if hit is None: out.append(c); continue
            _w, new, how = self.rules[hit]
            self.hits[hit] += 1
            out += {'after': [c] + new, 'before': new + [c], 'instead': list(new)}[how]
        return out

    def check(self, what):
        missed = [w for (w, _c, _h), n in zip(self.rules, self.hits) if not n]
        if missed: raise SystemExit('story_zzz_who_you_become: %s: no line has %r (did Gemini rewrite it? then change it here)' % (what, missed))


def edit(mid, events, tag, fix, what, more=None):
    """the layer's own events for this map, with lines put in, written under that layer's tag"""
    evs = [dict(e, pages=[dict(p, commands=walk(p.get('commands') or [], fix)) for p in e['pages']]) if 'pages' in e
           else dict(e, commands=walk(e.get('commands') or [], fix)) for e in events]
    if hasattr(fix, 'check'): fix.check(what)
    SL.patch(spec_of(mid), mid, evs + (more or []), tag=tag)


def witness(name, at, sprite, d, start, until, lines, again, unless=RUIN):
    """Somebody who has something to say about it, from `start` (a page condition) until chapter `until`. Not on Ruin, and
    not if `unless`. A map page can't ask that, so the first page looks once."""
    talk = [IF('$game_self_switches[[$game_map.map_id, @event_id, "B"]]', again, lines + [{'selfswitch': ['B', True]}])]
    return ev('RB ' + name, at, BLANK,
              page([IF(unless, [{'selfswitch': ['D', True]}], [{'selfswitch': ['A', True]}])], cond=start, trigger='parallel', through=True),
              page(talk, sprite, d, cond=dict(start, self='A')),
              page([], cond={'self': 'D'}),
              page([], cond=ch(until)))


# ==== Chapter 2: the moths (130, the Loomhouse; Tessa has just come back from the shrine) ====================================
def loomhouse():
    # she can't stand still. (9,12), you below her; Tamsin is only there for the answer that sends for her
    TES, TAM = 'RB Tessa (Loomhouse)', 'RB Tamsin (Loomhouse)'
    off, back = MV(TES, ['left 2', 'turn_up']), MV(TES, ['right 2', 'face_player'])
    took_page = [
        TURN(TES, 'face_player'),
        P('TESSA', 'sad', "I left them on."),
        N('Tessa', "The cages. I had the page in my hand, and I thought, if I touch those switches they'll know somebody's been. So I left them on."),
        off,
        N('Tessa', "There's a name on it. I'm not saying whose till I'm sure. It's a big name."),
        N('Tessa', "There's twelve moths in there. I counted. I don't know why I counted."),
        {'wait': 8}, back,
        P('TESSA', 'serious', "They're there till morning. If we go back now we can let them out. Then they'll pack up and run, and this page is all we'll ever have."),
        N('Tessa', "Or we leave it the one night. There's a cart coming at dawn. We follow it, and we find out where else they're doing this."),
    ]
    fought = [
        TURN(TES, 'face_player'),
        P('TESSA', 'sad', "The cages went up. Both of them. I thought, good. And then I looked inside."),
        off,
        N('Tessa', "There's twelve moths in there. The doors are wide open, and they won't come out. I tried. They just sit there."),
        {'wait': 8}, back,
        P('TESSA', 'serious', "And Vex's lot are loading a cart. If we go now we can follow it, and we find out where else they're doing this."),
        N('Tessa', "Or we go back up and stay with the moths. We can't do both. I've been trying to make it both the whole way here."),
    ]
    ask = [
        TURN(TES, 'up'), {'wait': 6}, TURN(TES, 'face_player'),
        P('TESSA', 'neutral', "Or it's Tamsin's wood. We could just tell Tamsin."),
        N('Tessa', "Say something, \\PN. I'm not good at this part."),
    ]
    them = [S('pf_choose(:ch2_moths, :them)')] + FADE + [SE('Door slide'), {'wait': 20}, SE('Cries/DUSTOX'), {'wait': 30}] + BACK_IN + [
        P('TESSA', 'happy', "Ten of them flew. Ten's good. Ten's really good."),
        N('Tessa', "The other two sort of sat on my sleeve until it got light. They're with the nurse."),
        P('TESSA', 'neutral', "Vex's lot have cleared out. Crates, cables, everything. They even took the string."),
        N('Tessa', "...No, I'd do it again. I'd just like to know where the carts went.")]
    proof = [S('pf_choose(:ch2_moths, :proof)')] + FADE + [SE('Door slide'), {'wait': 50}] + BACK_IN + [
        P('TESSA', 'serious', "The river. There's a barge with no name on it, and four more sets of cages on the deck. I've got every stop it makes."),
        N('Tessa', "So that's four more woods. And we know which four, because we waited."),
        P('TESSA', 'sad', "I went back up after. I stood there and held the doors for them. Seven flew."),
        N('Tessa', "The other five wouldn't. They can go any time they like. They just sit there.")]
    tamsin = [S('pf_choose(:ch2_moths, :tamsin)')] + FADE + [SE('Door slide'), {'wait': 50}, SE('Cries/DUSTOX'), {'wait': 20}, MV(TAM, [{'opacity': 255}, 'turn_left'])] + BACK_IN + [
        P('TESSA', 'shocked', "She didn't ask us who. She said sorry, and took the lamp, and went. We had to run to keep up."),
        TURN(TAM, 'face_player'), TURN(TES, 'right'),
        P('TAMSIN', 'sad', "Eleven flew. There were twelve. I'm sorry. I raised every brood up there, so I know which one."),
        P('TAMSIN', 'neutral', "They saw me. The people with the cages. I said it was my wood. I've never said that to anybody before."),
        MV(TAM, ['through_on', 'turn_up', 'up 5', {'opacity': 0}]), TURN(TES, 'face_player'),
        P('TESSA', 'serious', "She stood right in their lantern-beams and claimed the wood. We just painted a target on her.")]
    scene = [IF("$game_variables[151] == 4 && !Prismfall::Choices.get(:ch2_moths)",
                [IF(chose('tessa_ch2', 'ambush'), fought, took_page)] + ask
                + [CH(["Go to the moths.", "Follow the cart.", "Wake Tamsin, and go up there with her."], [them, proof, tamsin], cancel=0)]
                + FADE + [{'selfswitch': ['A', True]}] + BACK_IN,
                [{'selfswitch': ['A', True]}])]
    moth = [SE('Cries/DUSTOX'), N('Weaver Tibb', "It came in behind you, and it's been sat there ever since. I've given it some wool. I don't know if they like wool.")]
    return [
        ev('RB Tessa (Loomhouse)', (9, 12), BLANK, page(scene, 'TESSA', 'down', cond={'var': ['RB_CH2_STEP', 4]}, trigger='autorun'),
           page([], cond={'self': 'A'})),
        extra(TAM[3:], (10, 12), 'TAMSIN', 'down', {'var': ['RB_CH2_STEP', 4]}, {'var': ['RB_CH2_STEP', 5]}),
        ev('RB Moth (Loomhouse)', (6, 8), BLANK,
           page([IF(chose('ch2_moths', 'them'), [{'selfswitch': ['A', True]}])], cond={'var': ['RB_CH2_STEP', 5]}, trigger='parallel', through=True),
           page(moth, 'Followers/DUSTOX', 'down', cond={'var': ['RB_CH2_STEP', 5], 'self': 'A'}, step=True)),
    ]


# ==== Chapter 6: the barges go home empty (220) ===============================================================================
def mirefen():
    weeks = N('Corvin', "It'll be a dark few weeks up there. They aren't my patients. I did think about it, for what that's worth.")
    strike = [P('CORVIN', 'neutral', "The barges went home empty, you'll have noticed. They came for our marsh salts. It's what goes in Lumen's lamps."), weeks]
    third = [P('CORVIN', 'neutral', "There's a price, since nobody's asked. Those barges came for our marsh salts, for Lumen's lamps. The towers have just filtered them out."),
             N('Corvin', "So the barges went home empty. It'll be a dark few weeks up there. They aren't my patients. I did think about it, for what that's worth.")]
    fix = (Put().at("Neither Zenith nor Vex has a foothold left here!", third)
           .at("Flash our chalk-marks when you hit Underveil later", strike))
    edit(220, C6.mirefen(), C6.TAG, fix, 'Mirefen')


# ==== Chapter 8: Reid says what it cost (635) =================================================================================
def ore_bridge():
    lumen = (by('ch6_mirefen_strike', {
        'convoy': [N('Reid', "The barge from Mirefen got through, and it did one street. One. Mina's on the next one over.")],
        'strike': [P('REID', 'angry', "There was a barge went down to Mirefen for the salts. It came back empty. You were THERE, \\PN. You were standing on the dock.")],
        'third_road': [P('REID', 'angry', "There was a barge went down to Mirefen for the salts. It came back empty. You were THERE, \\PN. You were standing on the dock.")]})
        + by('ch4_lumen_split', {
            'hold_square': [P('REID', 'sad', "I went down that hatch in Lumen on my own and lost six to nothing. You held the square. Mina still tells people about you.")],
            'rush_vault': [P('REID', 'sad', "You went down that vault, and I told the whole square it'd be fine. Then she walked in, and Mina watched me lose in about thirty seconds.")]}))
    fix = Put().at("Mina's block went dark twice this week", lumen)
    edit(635, C8.ore_bridge(), C8.TAG, fix, 'the ore bridge')


# ==== Chapter 9: Rook's call (680), and whose town is it (280) ================================================================
def rootdeep():
    first = by('ch2_moths', {
        'tamsin': [N('Rook', "They went to her first. She told them to their faces it was her wood, back in the spring, and somebody wrote it down.")]}, [])
    late = by('ch2_moths', {
        'them': [P('ROOK', 'neutral', "Tessa, about those cages. The rest of them never turned up. I've had people looking since Lumen.")],
        'proof': [P('ROOK', 'happy', "And Tessa, your map was right! Four more woods, and we've got every cage open. The last lot came out on Tuesday!")]}, [])
    edit(680, C9.rootdeep(), C9.TAG, Put().at("handed Tamsin a stamped receipt", first).at("Give Hollis hell for me", late, 'before'), "Rook's call")


def verdance():
    oven = [P('JUNO', 'sad', "...Perrin's oven was right under that arch. It was lit."),
            N('Juno', "He's fine. He keeps saying he's fine. He's stood out in the road, holding a tray.")]
    source = C9.verdance()
    gates = next(c for e in source if 'pages' in e for p in e['pages'] for c in boxes(p['commands']) if c['choices'][0].startswith('Hold the Rootdeep'))['branches'][1]
    fight_if = next(c for c in gates if isinstance(c, dict) and 'TrainerBattle' in str(c.get('if')))
    taunt = [P('ROMAN', 'smug', "Both of you, at my gate. So who's minding the stone?")] + [c for c in gates[:gates.index(fight_if)] if isinstance(c, str) and c.startswith('\\pf[ROMAN')][1:]
    juno = [
        S('pf_choose(:ch9_siege, :juno)'),
        P('JUNO', 'shocked', "Me?! I've been Warden for about an hour!"),
        P('JUNO', 'panic', "Okay. Um. Okay. The roots were here before any of us. They don't need me. The market does."),
        P('JUNO', 'serious', "So we both go to the gates. And nobody goes to the vault. Nobody."),
        P('HOLLIS', 'deadpan', "You are leaving it unguarded, Warden Hale."),
        P('JUNO', 'serious', "I'm leaving it alone. That's different."),
        P('HOLLIS', 'neutral', "...Proceed to the Rootdeep."), *C9.OUT_WEST,
        MV(C9.ROMAN_S, ['through_on', 'down', 'face_player', 'through_off']),
    ] + taunt + [IF(fight_if['if'], [
        P('ROMAN', 'shocked', "...Tch. Alright, that switch-in was actually sharp."),
        P('ROMAN', 'angry', "Fine, fine, the gate's yours. Vanguard, fall back. Nobody's touching their precious lanterns."),
        MV(C9.WEAV_S, ['through_on', 'wait 4', 'up', 'right 6', {'opacity': 0}], wait=False), MV(C9.ROMAN_S, ['through_on', 'turn_right', 'up 2', 'right 7', {'opacity': 0}]),
        SE('Earthquake'), {'wait': 18}, SE('Cries/TORTERRA'), {'wait': 20},
        P('JUNO', 'shocked', "That's not us. That's coming from the Rootdeep. What IS that?"),
        SE('Phone'), {'wait': 10},
        P('HOLLIS', 'neutral', "Hollis, for the Director. My team can't get into the vault. It's occupied. ...No, sir. Not by people."),
        N('Commander Hollis', "By everything, sir. Everything that lives down there. They're standing in the doorway. ...No, sir. I won't be giving that order."),
        P('JUNO', 'happy', "They stood in front of it! Nobody even asked them!"),
    ] + FADE + BACK_IN + [
        P('JUNO', 'sad', "I went down after, to say thank you. They won't let me in, either. The roots have grown right across."),
        N('Juno', "So it's safe. It just isn't ours any more. I'm still working out if I'm allowed to be sad about that."),
        P('JUNO', 'serious', "Right. Okay. You were kind to me just now, and I'm still not giving you Badge Nine. Come and get it."),
        {'var': [C9.STEP, 2]},
    ])]
    put = Put().at("You held the vault", oven)

    def fix(cmds):
        for c in cmds:
            if isinstance(c, dict) and 'choices' in c and c['choices'][0].startswith('Hold the Rootdeep') and len(c['choices']) == 2:
                c['choices'] = c['choices'] + ["It's your town, Juno. Send me where you need me."]
                c['branches'] = c['branches'] + [juno]
        return put(cmds)
    who = 'Perrin'
    baker = witness('Perrin', (52, 44), 'NPC 09', 'down', ch(10), 20,
                    by('ch9_siege', {
                        'vault': [N(who, "They tell me you saved the big green stone. Good. I'm glad. I've never seen it."),
                                  N(who, "That was the oven. There, where it's black. You used to be able to smell it from the bridge.")],
                        'gates': [N(who, "You're the one from the gates! Take one. Take two, you're all elbows."),
                                  N(who, "They say the roots are going yellow, now the stone's gone. What's that mean, for wheat? Nobody'll tell me what it means for wheat.")],
                        'juno': [N(who, "I was there. You asked her, and she went as white as flour. And then she picked. That's a lot to do to somebody on her first day."),
                                 N(who, "My girl used to take our crusts down to the Shiinotic, after school. They won't come up for her now. They won't come up for anybody.")]},
                       [N(who, "Morning. Mind the bricks.")]),
                    by('ch9_siege', {
                        'vault': [N(who, "Thirty-one years. It was my dad's before that.")],
                        'gates': [N(who, "Mind, it's hot.")],
                        'juno': [N(who, "They'd got as far as my front step, that lot. Don't tell Juno.")]},
                       [N(who, "Mind the bricks.")]))
    edit(280, source, C9.TAG, fix, 'Verdance')
    put.check('Verdance')
    SL.patch(spec_of(280), 280, [baker], tag=TAG)


def boxes(cmds):
    for c in cmds or []:
        if not isinstance(c, dict): continue
        if 'choices' in c:
            yield c
            for b in c['branches']: yield from boxes(b)
        for k in ('then', 'else'):
            if isinstance(c.get(k), list): yield from boxes(c[k])


# ==== Chapter 10: Hollis remembers Verdance (712); what do we do with Kyogre (308) ============================================
def whalebone_road():
    siege = by('ch9_siege', {
        'vault': [P('HOLLIS', 'neutral', "\\PN. You held a vault and let a gate burn. I wrote it up as sound. I have since met the baker.")],
        'gates': [P('HOLLIS', 'neutral', "\\PN. You gave me a Plate to save nine market stalls. There isn't a form for that. I looked.")],
        'juno': [P('HOLLIS', 'neutral', "\\PN. My men were turned back by forty wild Pokémon in a doorway. I have told them they were right to stop.")]})
    edit(712, C10.whalebone_road(), C10.TAG, Put().at("Lower your shields before your riders freeze in place", siege), 'the border')


def ice_vault():
    KY, AN = 'RB Kyogre (IceVault)', 'RB Anja (IceVault)'
    up = [
        MV('RB Solis (IceVault)', ['up', 'up', {'opacity': 0}]),
        S('pbScrollMapTo(16, 16, 4)'), {'wait': 8},
        SE('Anim/Water3'), show(KY), SE('Cries/KYOGRE'), {'wait': 30},
        P('MILA', 'shocked', "It's not doing anything. It's just looking at us."),
        show(AN),
        P('ANJA', 'neutral', "That's been asleep under our harbour since before there was a harbour. My mother taught me to skate on top of it."),
        P('MILA', 'sad', "It's worn out, Anja. Look at it. It doesn't even know what year it is."),
        P('ANJA', 'serious', "I can ice it back over. It'd take me an hour. It goes down again, and nobody ever has to be afraid of it."),
        P('MILA', 'angry', "It only just woke up!"),
        P('ANJA', 'deadpan', "Or the sea's that way. Behind a wall I'd rather keep."),
        N('Anja', "You stopped it, \\PN, so it's up to you. I'll do it, whatever it is. I might not like it."),
    ]
    sea = [
        S('pf_choose(:ch10_kyogre, :sea)'),
        P('ANJA', 'sad', "That wall's older than the town. ...All right. Mind your heads."),
        SE('Earthquake'), {'wait': 24}, SE('Cries/KYOGRE'), {'wait': 20}, go(KY), S('pbScrollMapToPlayer(4)'),
        P('MILA', 'happy', "It looked back! Did you see? It looked back at us!"),
        P('ANJA', 'deadpan', "I saw. It was taking my harbour with it."),
        SE('Earth4'), {'wait': 14},
    ]
    sleep = [
        S('pf_choose(:ch10_kyogre, :sleep)'),
        P('ANJA', 'serious', "Right. Nobody talk to it."),
    ] + FADE + [SE('Anim/Ice2'), {'wait': 40}, SE('Cries/KYOGRE'), {'wait': 40}, go(KY), S('pbScrollMapToPlayer(6)')] + BACK_IN + [
        P('MILA', 'sad', "It was looking at us the whole time."),
        P('ANJA', 'neutral', "I know. I was looking back."),
        SE('Earth4'), {'wait': 14},
        P('ANJA', 'shocked', "That's the shelf. It turned over, going down. It's sheared the whole southern shelf clean across the strait, into Ossaria's dunes!"),
    ]
    stay = [
        S('pf_choose(:ch10_kyogre, :stay)'),
        SE('Switch'), S('Prismfall::WarmLights.put_out'), {'tone': [-104, -100, -64, 40, 10]}, {'wait': 16},                                                  # every lamp in the vault, and you all come off the ice
        P('ANJA', 'shocked', "You've put out every lamp in my vault! And if it stays in this harbour, my boats starve."),
    ] + by('ch10_mila_split', {
        'save_frostwick': [P('MILA', 'serious', "Ten minutes in the dark. Then I'm going down that hill to Gran, with you or without you.")],
        'stop_solis': [P('MILA', 'sad', "Gran's under that storm, and I left her there. Ten minutes in the dark. Not a second longer.")]},
        [P('MILA', 'neutral', "Ten minutes in the dark, then. Nobody talk to it.")]) + FADE + [{'wait': 80}, SE('Anim/Water1'), {'wait': 20}, go(KY), S('pbScrollMapToPlayer(6)'), S('Prismfall::WarmLights.light_up')] + BACK_IN + [
        P('ANJA', 'shocked', "It's gone. I looked down to pour the tea, and it's gone."),
        P('MILA', 'happy', "It went under the wall! It could've gone the whole time!"),
        P('ANJA', 'neutral', "Then what was it waiting for?"),
        SE('Earth4'), {'wait': 14},
    ]
    box = CH(["Open the sea wall.", "Put it back to sleep.", "Put out the lamps. Everybody off the ice."], [sea, sleep, stay], cancel=0)
    shelf = "Kyogre's parting wake just sheared"
    gran = by('ch10_mila_split', {              # what became of Frostwick: she said she'd go down, so she goes
        'save_frostwick': FADE + [SE('Door exit'), {'wait': 30}] + BACK_IN + [P('MILA', 'happy', "Every stove in Frostwick's still lit. Gran says you can stop holding your breath.")],
        'stop_solis': FADE + [SE('Door exit'), {'wait': 30}] + BACK_IN + [P('MILA', 'sad', "They all got out. The waystation didn't. I'll talk about it when I can.")]}, [])

    def fix(cmds):
        i = next((k for k, c in enumerate(cmds) if isinstance(c, str) and shelf in c), None)
        if i is None: return cmds
        # Solis's way out, the rumble and the wait stood right before Anja's line: the question goes there, and her line
        # follows the two answers it fits
        head = cmds[:i - 3]
        if 'RB Solis (IceVault)' not in str(cmds[i - 3]): raise SystemExit("story_zzz_who_you_become: the Kyogre scene isn't the shape it was")
        for b in (sea, stay): b.append(cmds[i])
        north = next(k for k in range(i + 1, len(cmds)) if isinstance(cmds[k], str) and 'War-sleds are already massing' in cmds[k])
        fix.done = True
        return head + up + [box] + cmds[i + 1:north] + gran + cmds[north:]
    fix.done = False
    base = C10.ice_vault()
    scene_page = {'cond': {'var': ['RB_CH10_STEP', 2]}}
    more = [ev(KY, (16, 17), BLANK, page([], 'Followers/KYOGRE', 'down', opacity=0, through=True, **scene_page), page([], cond={'var': ['RB_CH10_STEP', 3]})),
            ev(AN, (17, 20), BLANK, page([], 'ANJA', 'up', opacity=0, through=True, **scene_page), page([], cond={'var': ['RB_CH10_STEP', 3]}))]
    once = walk(base[0]['pages'][1]['commands'], fix)          # every event of the scene carries the same commands
    if not fix.done: raise SystemExit("story_zzz_who_you_become: no shelf in the Kyogre scene")
    was = base[0]['pages'][1]['commands']
    evs = [dict(e, pages=[dict(p, commands=once if p.get('commands') == was else p.get('commands')) for p in e['pages']]) for e in base]
    SL.patch(spec_of(308), 308, evs, tag=C10.TAG)
    SL.patch(spec_of(308), 308, more, tag=TAG)


# ==== Chapter 11: somebody who has to sail over it (730) ======================================================================
def anchorhold():
    who = 'Rimeholt Skipper'
    return [witness(who, (30, 27), 'NPC 12', 'down', ch(11), 14,
                    by('ch10_kyogre', {
                        'sea': [N(who, "You're the one who let it out. My brother's boat was in that harbour."),
                                N(who, "He wasn't on it. He keeps going down to look at where it was.")],
                        'sleep': [N(who, "They say it's back under. Good. I've got to go over the top of it tonight."),
                                  N(who, "...What's it like? Does it look up?")],
                        'stay': [N(who, "It went past us last night. Bigger than the boat. It didn't touch us. It went round."),
                                 N(who, "I've had the lamps off since. You wouldn't shine a light in somebody's eyes.")]},
                       [N(who, "There's no harbour to go home to. So here I am.")]),
                    by('ch10_kyogre', {
                        'sea': [N(who, "It's a big sea. You'd think there'd be room.")],
                        'sleep': [N(who, "Don't tell me. I've got to sleep tonight.")],
                        'stay': [N(who, "It's got to eat, though. I keep thinking about that. We've got to eat, too.")]},
                       [N(who, "Mind the ropes.")]))]


# ==== Chapter 11: Mila's broadcast (320 the terrace, 746 the roof) ============================================================
# Tessa's pages are a list, and the last one is the Ore-Bridge. Every radio in Velmora is going to be on, and one of them is
# Mina's. Until 2026-12-23 a box told you the broadcast had gone out; now you hear it, and what she says at the end is yours.
def skyreach():
    asks = [
        MV('RB Mila (Evac)', ['face_player']), {'wait': 6},
        P('MILA', 'serious', "\\PN. One thing, before I go up."),
        N('Mila', "The last page is Ironreach. It says somebody pulled the deep-rail codes. It doesn't say who. We know who."),
        P('MILA', 'sad', "Mina's got a radio in her kitchen. I've seen it. It's got a sock on the aerial."),
        P('MILA', 'neutral', "Do I say it was Reid?"),
        CH(["Say all of it.", "Leave Reid out of it.", "Your broadcast, your call. I'll hold the deck."],
           [[S('pf_choose(:ch11_broadcast, :all)'),
             P('MILA', 'serious', "All of it. Okay. ...I'll say it quick.")],
            [S('pf_choose(:ch11_broadcast, :spare)'),
             P('MILA', 'neutral', "Then I'll read up to there and stop. But I'm not going to say that's the end. If somebody asks me, I'm not lying about it.")],
            [S('pf_choose(:ch11_broadcast, :mila)'),
             P('MILA', 'shocked', "Mine? ...I was sort of hoping you'd just tell me."),
             P('MILA', 'serious', "Fine. I climb into Vex's storm with Reid's name in my pocket. Just hold the deck.")]], cancel=0),
    ]
    fix = Put().at("Bold kid. Catch my master roof key", asks)
    edit(320, C11.skyreach_mast(), C11.TAG, fix, 'Skyreach')


def spire_roof():
    page_down = [SE('GUI storage put down'), {'wait': 18}]
    speech = [
        SE('PC access'), {'wait': 20}, MV('player', ['turn_up']), {'wait': 14},
        P('MILA', 'neutral', "Is it on? ...Hello. I'm Mila. I'm from Frostwick. You won't know where that is."),
        P('MILA', 'serious', "I've got some pages out of a Directorate survey. There's a stamp on them. It's from six months before Lumen went dark."),
        N('Mila', "They're a list. Lumen's on it. Duneholt's on it, and Mirefen, and Verdance, and us."),
        P('MILA', 'serious', "So if it's gone wrong where you live, and somebody told you it was the weather, it wasn't. You were on a list."),
    ] + page_down + by('ch11_broadcast', {
        'all': [P('MILA', 'sad', "Last page. Ironreach. The codes for the deep rail got pulled by somebody I know. His name's Reid. He's from Ferrow's Landing."),
                {'wait': 20},
                N('Mila', "He thought he was keeping the lights on. He wasn't. ...That's everything. That's all the pages.")],
        'spare': [P('MILA', 'sad', "There's one more page. It's Ironreach."),
                  {'wait': 34},
                  P('MILA', 'neutral', "I'm not reading you that one. I'm just telling you there is one."),
                  P('VEX', 'smug', "Ooh. What's on that one?"),
                  P('MILA', 'angry', "Shut UP, Vex.")],
        'mila': [P('MILA', 'neutral', "Last page. It's Ironreach, and it's about my friend. His name's Reid. He pulled the codes, and he was wrong."),
                 {'wait': 20},
                 P('MILA', 'happy', "I'm still saving him a seat at my gran's. So he'd better hear this. That's all the pages.")]},
        [N('Mila', "...That's everything. That's all the pages.")]) + [{'wait': 16}]
    first_call = by('ch11_broadcast', {
        'all': [P('ODESSA', 'serious', "First call in was from Lumen. A girl. Mina, she said. She didn't say anything after that. She just stayed on.")],
        'spare': [P('ODESSA', 'deadpan', "First call in was Rook, down in Lumen, wanting to know what's on the page she wouldn't read. I said the line was bad.")],
        'mila': [P('ODESSA', 'happy', "First call in was from Lumen. A girl. Mina, she said. She wants to know if your gran does two seats.")]}, [])
    fix = Put()
    fix.at("Tessa's Ossuary proofs surge live", speech, 'instead')
    fix.at("hit every mast in Velmora like a thunderclap", first_call)
    evs = C11.spire_roof()

    def vex_first(cmds):
        """his "you just froze my siphon" comes straight after the Blizzard, not after the broadcast"""
        i = next((n for n, c in enumerate(cmds) if isinstance(c, str) and 'froze my siphon' in c), None)
        j = next((n for n, c in enumerate(cmds) if isinstance(c, str) and "Tessa's Ossuary proofs" in c), None)
        if i is None or j is None or i < j: return cmds
        k = j
        while not isinstance(cmds[k - 1], str): k -= 1      # before the relay's own noises
        return cmds[:k] + [cmds[i]] + cmds[k:i] + cmds[i + 1:]
    evs = [dict(e, pages=[dict(p, commands=walk(p.get('commands') or [], vex_first)) for p in e['pages']]) for e in evs]
    edit(746, evs, C11.TAG, fix, 'Stormwatch Spire')


# ==== Chapter 12: you can only reach one (349) ================================================================================
def throne():
    # You're brought to (13,17). The Plate jumps to (17,17), four steps from you and six from Orin; the arch comes down across Harlan;
    # Zygarde goes under the west lamps in pieces (there's one sprite for that until somebody draws a cell).
    SMALL, MI, HA, OR, PL = 'RB Zygarde small (Throne)', 'RB Mila (Throne)', 'RB Harlan (Throne)', 'RB Orin (Throne)', 'RB Mind Plate (Throne)'
    GLASS = ['RB Arch %d (Throne)' % i for i in (1, 2, 3)]
    drops = [MV(n, ['through_on', 'wait %d' % (3 * i), {'opacity': 255}, {'jump': [0, 3]}], wait=False) for i, n in enumerate(GLASS)]
    clears = [MV(n, ['wait %d' % (2 * i), 'turn_up', 'wait 4', {'opacity': 0}], wait=False) for i, n in enumerate(GLASS)]
    orin_takes = [MV(OR, ['through_on', 'right 3', 'down 3', 'turn_down']), SE('GUI storage pick up'), GONE(PL)]
    to_harlan = [MV('player', ['through_on', {'speed': 5}, 'left', 'up 2', {'speed': 3}, 'turn_up', 'through_off'])]
    SL.patch(spec_of(349), 349, C12.veiled_throne(), tag=C12.TAG)      # the scene as Gemini wrote it, then Vex's gate (079)
    TIP.patch_throne()
    fall = [
        *WALK(13, 17, 'up', first='x'),
        SE('Earthquake'), SHAKE(6, 9, 24), MV(OR, ['dir_fix_on', 'up', 'dir_fix_off']), {'wait': 14}, SE('Crash'), FLASH(255, 255, 255, 200, 10), *drops, {'waitmove': True}, SHAKE(8, 12, 12),
        SE('Cries/ZYGARDE'), go('RB Zygarde (Throne)'), show(SMALL), MV(SMALL, ['through_on', {'speed': 5}, 'left', 'down', 'left 2', 'turn_right'], wait=False),
        SE('Anim/metal'), MV(PL, ['through_on', {'opacity': 255}, {'jump': [1, 5]}]), show(MI), MV(MI, ['through_on', {'speed': 5}, 'up 4', 'turn_up']),
        P('MILA', 'panic', "Harlan! The arch! It's coming down on top of you!"),
        P('HARLAN', 'panic', "Never mind me! Zygarde's in bits, he's all over the floor, and that machine's still pulling at him!"),
        P('ORIN', 'neutral', "The Mind Plate has come out of its setting, \\PN. It's four steps from you, and six from me."),
        N('Director Orin', "I thought you ought to know that."),
        P('MILA', 'panic', "You can't get to all of it! \\PN! Just GO!"),
    ]
    source = C12.veiled_throne()
    canon = next(c for e in source for p in e.get('pages') or [] for c in boxes(p.get('commands')))['branches'][0]

    def line(words): return next(c for c in canon if isinstance(c, str) and words in c)
    first = [S('pf_choose(:ch12_ruin_ponr, :canon)')]
    south = [line('Take Antumbra Gate B south')] + [c for c in canon if 'pfm_card' in str(c)]
    orin_goes = MV(OR, ['through_on', 'turn_down', 'right', 'down 8', {'opacity': 0}])               # past you, and out by the way you came in
    harlan = first + [
        S('pf_choose(:ch12_throne, :harlan)'),
        *to_harlan, SE('Earth4'), SHAKE(5, 10, 18), *clears, {'waitmove': True}, MV(HA, ['down', 'left', 'turn_right']), {'wait': 6},
        *orin_takes, TURN(OR, 'left', wait=False), TURN('player', 'right'),
        line('You stepped straight under that falling mirror arch'),
        line('Still choosing one battered man'),
        line('I respect the reflex'),
        orin_goes, TURN(HA, 'left'), MV(HA, ['down', 'turn_left']), TURN('player', 'left'),
        P('HARLAN', 'sad', "Where is he? Help me look. He goes in the cracks when he's frightened. Look in the cracks."),
        MV(MI, ['through_on', 'turn_left', 'left', 'turn_up']), {'wait': 10}, MV(SMALL, [{'jump': [0, 0]}, 'turn_down']),
        P('MILA', 'sad', "There's one here. It's tiny. It's... hello. It's all right."),
        N('Champion Harlan', "That's one. There's meant to be a hundred."),
        P('HARLAN', 'neutral', "You should've let it land on me, kid. ...No. Don't listen to that. Thank you."),
        line("Orin's got the Mind Plate now"),
    ] + south
    plate = first + [
        S('pf_choose(:ch12_throne, :plate)'),
        MV(MI, ['through_on', {'speed': 5}, 'right 2', 'up 2', 'turn_up'], wait=False), MV('player', ['through_on', {'speed': 5}, 'right 3', {'speed': 3}, 'turn_right', 'through_off']),
        SE('GUI storage pick up'), GONE(PL), SE('Earth4'), SHAKE(5, 10, 18), TURN('player', 'left'), {'wait': 10},
        P('MILA', 'panic', "I've got him! I've got Harlan! Keep going, \\PN, keep going!"),
        *clears, MV(HA, ['down', 'turn_right'], wait=False), {'waitmove': True}, MV(OR, ['turn_right', 'right', 'face_player']), TURN('player', 'up'),
        P('ORIN', 'neutral', "...Four steps. Well done."),
        P('ORIN', 'serious', "It's what I would have done. I'd like you to think about that, on the road."),
        orin_goes, *WALK(14, 15, 'left', first='x'), TURN(MI, 'right', wait=False), TURN(HA, 'right'),
        P('HARLAN', 'sad', "Is it whole? The Plate? ...Good. Then one of us kept hold of something."),
        N('Champion Harlan', "I've got three bits of him in my coat. I can't find the rest. I can't lift this arm to look."),
        P('MILA', 'sad', "I'm not cross. I just saw which way you ran."),
        P('HARLAN', 'serious', "So Orin's one Plate short, and he'll want it back. Give it to Ilsa on your way out. She won't let go of it."),
    ] + south
    zygarde = first + [
        S('pf_choose(:ch12_throne, :zygarde)'),
        MV('player', ['through_on', {'speed': 5}, 'left 3', 'up', {'speed': 3}, 'turn_left', 'through_off']), SE('Cries/ZYGARDE'), MV(SMALL, [{'jump': [0, 0]}]),
        SE('Earth4'), SHAKE(8, 12, 22), *[MV(n, [{'jump': [0, 0]}], wait=False) for n in GLASS], {'wait': 8}, TURN('player', 'up'), MV(MI, ['turn_up', {'jump': [0, 0]}]),
        P('MILA', 'panic', "HARLAN!"),
        *orin_takes, TURN(OR, 'left'),
        P('ORIN', 'neutral', "You went past a man to get to it. I don't say that as an insult. I only want to remember it properly."),
        orin_goes, GONE(SMALL, wait=False), {'wait': 14},
        SE('Cries/ZYGARDE'), SHAKE(2, 5, 30), *[MV(n, ['dir_fix_on', {'speed': 1}, 'up'], wait=False) for n in GLASS], {'wait': 16},
        P('MILA', 'shocked', "\\PN, the glass is moving. The glass on top of him. That's Zygarde! There's hardly any of it, and it's lifting the whole arch!"),
        *clears, {'waitmove': True}, MV('RB Zygarde (Throne)', ['turn_right', {'opacity': 90}, 'wait 3', {'opacity': 180}, 'wait 3', {'opacity': 255}]), TURN(HA, 'left'),
        P('HARLAN', 'sad', "Easy. Easy, boy. Leave it, it's only a leg."),
        P('HARLAN', 'happy', "...He's all here? You got all of him? Then I've got nothing to complain about."),
        line("Orin's got the Mind Plate now"),
    ] + south
    huh = [P('VEX', 'deadpan', "...After all that. Huh.")]
    path = os.path.join(SL.HERE, 'specs', spec_of(349))
    doc = next(d for d in yaml.safe_load_all(open(path, encoding='utf-8')) if d and d.get('id') == 349)
    n = 0

    def fix(cmds):
        nonlocal n
        for i, c in enumerate(cmds):
            if not (isinstance(c, dict) and c.get('if') == 'Prismfall::Tipping.tipped?'): continue
            pitch, over = c['then'][:-1], c['then'][-1]
            under = c['else'][-1]
            take, kneel = Put().at('Every Warden, every rival, and even Orin himself', [SE('Earth4'), SHAKE(6, 11, 20), MV(MI, ['through_on', {'speed': 5}, 'right 2', 'up 2', 'turn_up']),
                          P('MILA', 'panic', "Harlan, give me your hand! I've got you! MOVE!"), *clears, MV(MI, ['dir_fix_on', 'down', 'dir_fix_off'], wait=False), MV(HA, ['down', 'turn_right']), {'waitmove': True}], 'before')(over['branches'][1]), over['branches'][2]
            take = [MV('player', ['through_on', {'speed': 5}, 'right 3', {'speed': 3}, 'turn_right', 'through_off']), SE('GUI storage pick up'), GONE(PL), FLASH(200, 90, 230, 200, 14), SHAKE(4, 9, 16),
                    TURN(HA, 'face_player', wait=False), TURN(OR, 'face_player', wait=False), TURN(MI, 'face_player', wait=False), {'waitmove': True}, TURN('player', 'down')] + take
            kneel = [MV(OR, ['through_on', 'left', 'down', 'turn_down'])] + kneel
            n += 1
            return cmds[:i] + [IF('Prismfall::Tipping.tipped?', pitch)] + fall + [IF(
                'Prismfall::Tipping.tipped?',
                [CH(['Harlan.', 'The Plate, for Ilsa.', 'Zygarde.', 'The Plate, for me.', 'Kneel to Orin.'],
                    [huh + harlan, huh + plate, huh + zygarde, take, kneel], cancel=0)],
                [CH(['Harlan.', 'The Plate.', 'Zygarde.', under['choices'][1]], [harlan, plate, zygarde, under['branches'][1]], cancel=0)])] + cmds[i + 1:]
        return cmds
    evs = [dict(e, pages=[dict(p, commands=walk(p.get('commands') or [], fix)) for p in e['pages']]) for e in doc['events'] if e.get('story') == C12.TAG]
    if n < 5: raise SystemExit('story_zzz_who_you_become: the throne is asked in %d places, not 5' % n)
    SL.patch(spec_of(349), 349, evs, tag=C12.TAG)
    at1, at2 = {'cond': {'var': ['RB_CH12_STEP', 1]}}, {'cond': {'var': ['RB_CH12_STEP', 2]}}
    SL.patch(spec_of(349), 349, [
        ev(SMALL, (11, 15), BLANK, page([], 'Followers/ZYGARDE_1', 'right', opacity=0, through=True, **at1), page([], **at2)),
        ev(MI, (10, 21), BLANK, page([], 'MILA', 'up', opacity=0, through=True, **at1), page([], **at2)),
        extra(PL[3:], (16, 12), 'pf_mirror_plate', 'up', at1['cond'], at2['cond'], step=True),
    ] + [extra(n[3:], at, look, 'down', at1['cond'], at2['cond']) for n, at, look in zip(GLASS, ((11, 10), (12, 10), (13, 10)), ('pf_glass_shard', 'pf_mirror_cracked', 'pf_glass_shard'))], tag=TAG)


# ==== Frostwick, if you stayed for Solis (569): Gran is at Cragholm, and somebody has to mind the pups =========================
def waystation():
    who = 'Sled-Pack Girl'
    away = "$game_map.events.values.each { |e| $game_self_switches[[569, e.id, 'D']] = true if [\"Mila's Grandmother\", \"RB Sled-Pack Bench\"].include?(e.name) }\n$game_map.need_refresh = true"
    gone = dict(page([]), cond={'self': 'D'})
    girl = witness(who, (10, 8), 'NPC 03', 'down', ch(11), 21,
                   [N(who, "She's not here. The roof came down on the stove. They've gone south, her and the old ones."),
                    N(who, "I said I'd stay for the pups. Somebody's got to. They keep waiting by the stove, and there isn't one.")],
                   [N(who, "If you see her, tell her I've counted them every night. They're all here.")],
                   unless='!' + chose('ch10_mila_split', 'stop_solis'))
    look = girl['pages'][1]
    look['commands'][0]['else'].append(S(away))
    SL.patch(spec_of(569), 569, [girl], pages={"Mila's Grandmother": [gone], 'RB Sled-Pack Bench': [gone]}, tag=TAG)


# ==== The Gallery of Plates (488): the old Festival's Curator, for the new story ==============================================
def gallery():
    who = 'Gallery Curator'
    SL.patch(spec_of(488), 488, [ev('RB Gallery Curator', (21, 13), page(
        [IF(RUIN, [N(who, "Every plinth's been empty since the Mandate. I hear you know where some of them are.")],
            [N(who, "Eighteen plinths, seventeen Plates. Nobody's ever told me what the last one was for."),
             N(who, "Every one of them's been empty since the Mandate. I still dust them. It's in the job.")])], 'NPC 14', 'right'))], tag=TAG)


# ==== Chapter 13: what reached Cragholm (363) =================================================================================
def cragholm():
    jokes = "Jokes aside... word reached us from Lucent. "
    said = [c for e in C13.lift_galleries() for p in e.get('pages') or [] for c in lines_of(p.get('commands')) if "Harlan's hurt, the glass throne's down" in c]
    news = by('ch12_throne', {
        'harlan': [P('BASTIAN', 'serious', jokes + "Harlan's in one piece, thanks to you. Zygarde isn't. The old lad's been two days on his hands and knees, looking for the rest.")],
        'plate': [P('BASTIAN', 'serious', jokes + "Ilsa's got her Plate back, and she's not let go of it since. And Harlan's got his arm in a sling, and nobody'll tell me how.")],
        'zygarde': [P('BASTIAN', 'serious', jokes + "Harlan's leg's broken in two places. And Zygarde won't let anybody near the bed but the nurse.")]}, said[:1])
    edit(363, C13.lift_galleries(), C13.TAG, Put().at("Harlan's hurt, the glass throne's down", news, 'instead'), 'the lifts')
    anja = witness('Anja (Cragholm)', (28, 9), 'ANJA', 'left', ch(13), 15,
                   [P('ANJA', 'neutral', "Thirty-eight from Rimeholt. The rest wouldn't leave their boats.")]
                   + by('ch10_kyogre', {
                       'sea': [N('Anja', "There's no sea wall now, so there's no harbour. It came past every evening, after, and had a look at us."),
                               P('ANJA', 'sad', "I said I might not like it, and I don't. The little ones waved at it.")],
                       'sleep': [N('Anja', "It's still under. I went and stood on it, the night before we left. It turned over."),
                                 P('ANJA', 'sad', "It isn't asleep, you know. It's just being quiet.")],
                       'stay': [N('Anja', "It came back. Every evening, to the same bit of ice, as if one of us was meant to say something."),
                                P('ANJA', 'neutral', "Nobody'd put a boat out with it sat there, and we live on fish. So here we are.")]}, [])
                   + by('ch10_standoff', {
                       'astrid': [P('ANJA', 'neutral', "You stood with Astrid at the ribs. She tells everybody. I'd have liked there to be one person that day who wasn't standing with somebody.")],
                       'mediate': [P('ANJA', 'neutral', "You asked for me, at the ribs. People don't ask for me. They shout, and then I turn up.")],
                       'hollis': [P('ANJA', 'serious', "You stood with Hollis at the ribs. He was very polite when he shut that road. It's the road these people would have walked out on.")]}, []),
                   [P('ANJA', 'neutral', "Thirty-nine. One more came in while we were talking.")])
    gran = witness("Mila's Grandmother (Cragholm)", (20, 9), 'NPC 23', 'right', ch(13), 15,
                   [N(GRAN, "It's you. Sit down. You look terrible."),
                    N(GRAN, "The roof came down on the stove. It's all right. It was a very old stove."),
                    N(GRAN, "Mila says it was us or the whole coast, and you picked the coast. I can count. I'd have picked it."),
                    N(GRAN, "I'd have liked to be asked, though.")],
                   [N(GRAN, "They do a good thick wall here. I'll give them that.")],
                   unless=RUIN + ' || !' + chose('ch10_mila_split', 'stop_solis'))
    SL.patch(spec_of(363), 363, [anja, gran], tag=TAG)


def lines_of(cmds):
    for c in cmds or []:
        if isinstance(c, str): yield c
        elif isinstance(c, dict):
            for k in ('then', 'else'):
                if isinstance(c.get(k), list): yield from lines_of(c[k])
            for b in c.get('branches') or []: yield from lines_of(b)


# ==== Chapter 15: Rook, who isn't here (400) ==================================================================================
def cogsworth():
    return [witness('Rook (Cogsworth)', (60, 36), 'ROOK', 'right', ch(15), 17,
                    [P('ROOK', 'happy', "Hey, it's you! ...I'm not here. If Magnus asks, I'm not here."),
                     N('Rook', "I came up to beg him for cells. Half of Lumen's running on what's in people's torches.")]
                    + by('ch6_mirefen_strike', {
                        'convoy': [P('ROOK', 'neutral', "That barge from Mirefen did one street. So now everybody on it has got everybody else's kids round for tea. Every night. It's sort of great.")],
                        'strike': [P('ROOK', 'sad', "That barge we sent to Mirefen came back empty. I know why. I still had to stand up in the square and say so, and it was a very full square.")],
                        'third_road': [P('ROOK', 'sad', "That barge we sent to Mirefen came back empty. I know why. I still had to stand up in the square and say so, and it was a very full square.")]}, [])
                    + by('ch4_lumen_split', {
                        'hold_square': [P('ROOK', 'happy', "They still talk about you in the square, you know. There's a kid who does you. He does the arms.")],
                        'rush_vault': [P('ROOK', 'sad', "The square's still got the marks on it, from that night. I asked you down that vault, and you came. So half of those are mine.")]}, [])
                    + by('ch11_broadcast', {
                        'all': [P('ROOK', 'sad', "Somebody painted a word on Mina's door, after the radio. I sent the Guard round with a bucket. Then I went and did most of it myself.")],
                        'spare': [P('ROOK', 'serious', "I know what's on that page. The one Mila wouldn't read. People ask me every day, and I look at them and say I don't.")],
                        'mila': [P('ROOK', 'happy', "There's a chair outside Mina's door now. People leave things on it for Reid. Socks, mostly. Somebody left a whole pie.")]}, [])
                    + [P('ROOK', 'serious', "Go on. I'm waiting for him to be in a good mood. I've brought a chair.")],
                    [P('ROOK', 'deadpan', "Still not here.")])]


# ==== Chapter 16: he tries it early (433) =====================================================================================
def underveil_gym():
    MA = 'RB Maren (Underveil Gym)'
    source = C16.underveil_gym()
    lit = "The Crucible. He's lighting it. He hasn't got all of them yet, and he's lighting it anyway!"
    # all three nights look at the same sky (C16): it lights up here, and on the quiet night it doesn't
    dark = C16.look_up() + C16.lit()
    held = dark + [
        P('BRANN', 'shocked', lit),
        IF("Prismfall::Tallies.turned_out?(:nadir)", [
            SE('Door slide'), show(MA), IF(C16.UP_FRONT, [MV(MA, ['up', 'up', 'up', 'turn_left'])], [MV(MA, ['down', 'down', 'down', 'down'])]), {'wait': 6},
            P('MAREN', 'neutral', "Sit down, big man. It won't catch."),
            N('Maren', "It wants feeding, that thing, and everything it eats goes up on barges. Every one between here and the top's got a chain through it. My lot, and some who aren't my lot. It'll starve.")]),
        IF("Prismfall::Tallies.turned_out?(:verdance)", [
            SE('Phone'), {'wait': 10},
            P('JUNO', 'happy', "\\PN! Can you hear me? It's loud! It's everybody! There's a coal train for him, and the whole market's sat down on the rail line!"),
            N('Juno', "Perrin's emptied the oven! He says nobody's stopping a train hungry!")]),
        IF("Prismfall::Tallies.turned_out?(:frostwick)", [
            SE('Phone'), {'wait': 10},
            N(GRAN, "It's Mila's gran. He sent up to Frostwick for our firewood."),
            N(GRAN, "So we've tipped it down the mountain and put the stoves out. It's perishing, so hurry up.")]),
        {'tone': [0, 0, 0, 0, 24]}, {'wait': 24}, *C16.burns_out(),
        P('BRANN', 'shocked', "...It's gone out."),
        P('BRANN', 'happy', "Nobody told them to do that. I didn't tell them to do that."),
        N('Brann', "That was you, \\PN. Not today. A good while back."),
    ] + C16.look_back()
    alone = dark + [
        P('BRANN', 'shocked', "The Crucible. He's lighting it. He's not even waiting for the Festival!"),
        P('BRANN', 'panic', "I asked Maren. I sent to Verdance, and Frostwick, and everybody else I could think of."),
        P('BRANN', 'sad', "...Nobody's coming, \\PN. I don't know what to tell you. Nobody's coming."),
    ]

    def fix(cmds):
        for i, c in enumerate(cmds):
            if not (isinstance(c, dict) and c.get('if') == 'Prismfall::Tallies.ignition?'): continue
            over, on = c['then'], c['else']
            keep = [x for x in over if 'Too many Plates slipped through our hands' in str(x) or 'game_over' in str(x)]
            quiet = C16.quiet_night()                                    # nobody came, and nobody had to: the sky stays dark, and you see it
            if len(keep) != 2 or on[:len(quiet)] != quiet: raise SystemExit("story_zzz_who_you_become: Brann's last line or the quiet night isn't there")
            fix.done += 1
            return cmds[:i] + [dict(c, then=alone + keep, **{'else': [IF('Prismfall::Tallies.held_down?', held, quiet)] + on[len(quiet):]})] + cmds[i + 1:]
        return cmds
    fix.done = 0
    edit(433, source, C16.TAG, fix, 'Underveil Gym')
    if not fix.done: raise SystemExit('story_zzz_who_you_become: no ignition check on 433')
    SL.patch(spec_of(433), 433, [ev(MA, (13, 12), BLANK, page([], 'MAREN', 'left', cond={'var': [C16.STEP, 3]}, opacity=0, through=True),
                                    page([], cond={'var': [C16.STEP, 4]}))], tag=TAG)


# ==== Chapter 17: Reid has heard it too (440, the Great Tree, if he's the one beside you) =======================================
def great_tree():
    heard = IF('pf_chose?(:ch8_reids_bridge, :cover) || pf_chose?(:ch8_reids_bridge, :let_cross)', [
        IF('Prismfall::Choices.get(:ch11_broadcast)', [MV('RB Reid (Great Tree)', ['face_player']), {'wait': 8}])] + by('ch11_broadcast', {
            'all': [P('REID', 'neutral', "So everybody in Velmora knows my name now."),
                    P('REID', 'sad', "...It's not how I practised it.")],
            'spare': [P('REID', 'neutral', "There was a page Mila wouldn't read. I was in a noodle shop. Everybody in there was guessing."),
                      P('REID', 'sad', "I didn't say anything. I just paid and left.")],
            'mila': [P('REID', 'neutral', "I heard Mila. I was in a noodle shop. The whole place went quiet, and I still had a mouthful."),
                     P('REID', 'happy', "...Is there really a seat?")]}, []))
    edit(440, C17.gloaming(), C17.TAG, Put().at("Well fought, both of you.", [heard]), 'the Great Tree')


# ==== Chapter 17: Tamsin, who isn't following you (440) =======================================================================
def gloaming():
    return [witness('Tamsin (Gloaming)', (28, 19), 'TAMSIN', 'left', ch(17), 19,
                    [P('TAMSIN', 'panic', "Sorry! Hello. Sorry. I'm not following you. I'm visiting. Celestine said I could.")]
                    + by('ch2_moths', {
                        'them': [N('Tamsin', "I found out it was you. With the cages."),
                                 P('TAMSIN', 'happy', "There's one that comes to the window. It's got a bent wing. It's ever so rude. I thought you'd like to know about the rude one."),
                                 P('TAMSIN', 'sad', "There's a wood past Dyers' Ford that's gone quiet. No moths at all. I think that's where one of the other carts had been.")],
                        'proof': [N('Tamsin', "Tessa showed me her map. Four other woods. We got every one of them open, because you waited."),
                                  P('TAMSIN', 'sad', "Five of ours never went back up in the trees. They sit on the shrine steps. I take them their tea."),
                                  N('Tamsin', "You should know about the five. That's all. Sorry.")],
                        'tamsin': [N('Tamsin', "You could have just done it yourself. The cages. You came and got me."),
                                   P('TAMSIN', 'neutral', "Nobody's ever come and got me."),
                                   P('TAMSIN', 'sad', "They came to me first, after that. I think it was because I'd said it was mine. I'd still rather you'd told me. Sorry. I've thought about it, and I would.")]},
                       [N('Tamsin', "She says there's a moth here that only comes out when nobody's sorry. I've been here since Tuesday.")]),
                    [P('TAMSIN', 'deadpan', "I'm going to go and stand by the tree now.")])]


# ==== Chapter 19: the Coronation Road (893) ===================================================================================
def coronation_road():
    ribs = by('ch10_standoff', {
        'astrid': [P('HOLLIS', 'neutral', "You stood with Captain Astrid at the whale-ribs. I wrote you down as an obstruction."),
                   N('Hollis', "I've been back through the file. You were one. I'm glad somebody was.")],
        'mediate': [P('HOLLIS', 'neutral', "You stood between two lines at the whale-ribs with nothing in your hands. I tell recruits about that."),
                    N('Hollis', "I tell them not to do it.")],
        'hollis': [P('HOLLIS', 'serious', "You backed my order at the whale-ribs. I've had it on my desk ever since. It was filled in correctly. It was a bad order."),
                   N('Hollis', "I'd rather you had said so. I'd rather I had.")]}, [])
    edit(893, C19.coronation_road(), C19.TAG, Put().at("The Eighteen Gates are open, Challenger", ribs, 'before'), 'the Eighteen Gates')
    ilsa = witness('Ilsa (Coronation Road)', (54, 22), 'ILSA', 'left', ch(19), 20,
                   [P('ILSA', 'neutral', "Challenger. You're early, or I'm late. The bells haven't been right since the throne came down.")]
                   + by('ch12_throne', {
                       'harlan': [N('Ilsa', "Harlan told me you went to him first. He told me as if he were owning up to something."),
                                  P('ILSA', 'serious', "My Plate is in Director Vey's furnace because you did. I would have made the same mistake. I do want you to know that I call it one.")],
                       'plate': [N('Ilsa', "I have it here, \\PN. I have not been without it since."),
                                 P('ILSA', 'sad', "Harlan can't lift that arm. There are thirty pieces of Zygarde that nobody can find yet. And I have my Plate. I've tried to put it down. I can't seem to.")],
                       'zygarde': [N('Ilsa', "My Plate is in the Director's furnace, and Harlan will always limp. I went up there afterwards to be angry with you about it."),
                                   P('ILSA', 'neutral', "It was asleep on the end of his bed. Every bit of it. I stood there for some time."),
                                   N('Ilsa', "I'm still angry. I've just got less to say.")]}, [])
                   + [P('ILSA', 'neutral', "Commander Hollis is at the gates. He sent his men home. He asked me whether his collar was straight.")],
                   [IF('$game_variables[168] == 0', [P('ILSA', 'neutral', "It was straight. I told him so. He did it again.")],
                       [P('ILSA', 'neutral', "The gates are open, Challenger. You needn't keep me company.")])])
    SL.patch(spec_of(893), 893, [ilsa], tag=TAG)


def main():
    SL.patch(spec_of(130), 130, loomhouse(), tag=TAG)
    for make in (mirefen, ore_bridge, rootdeep, verdance, whalebone_road, ice_vault, waystation, skyreach, spire_roof, throne, gallery, cragholm, underveil_gym, great_tree, coronation_road): make()
    SL.patch(spec_of(730), 730, anchorhold(), tag=TAG)
    SL.patch(spec_of(400), 400, cogsworth(), tag=TAG)
    SL.patch(spec_of(440), 440, gloaming(), tag=TAG)
    import story_zzz_drift
    story_zzz_drift.main()                # it speaks inside Rook's call (680), which this has just written again
    print('story_zzz_who_you_become: 18 maps')


if __name__ == '__main__':
    main()
