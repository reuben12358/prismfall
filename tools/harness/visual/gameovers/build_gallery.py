#!/usr/bin/env python3
"""The game-over reel: docs/gameovers/manifest.json and docs/gameovers/index.html.

  python3 -I tools/harness/visual/gameovers/build_gallery.py [LOG ...]

Every designed game over (Prismfall Core 012 GAME_OVERS, in Ledger order) with what the clip recorder
(010_GameOverClips.rb) saw in the real engine: the screen firing, the Ledger entry, the reload, and what the player is
left with after "Load last save". The facts come from the recorder's RESULT lines (logs given, default
/tmp/goc/logs/demo_*.log, oldest first so the newest run of a clip wins) merged over the manifest already on disk, so
a wiped /tmp loses nothing. Nothing here is written by hand except NOTES below."""
import glob, html, json, os, re, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..', '..'))
OUT = os.path.join(ROOT, 'docs', 'gameovers')
ACTS = [('Act I', ['HOMEWARD', 'ORCHARD', 'CURTAIN_CALL', 'LIVE_WIRE']),
        ('Act II', ['SINKFIELD', 'SWEET_TOOTH', 'LET_THEM_LISTEN', 'PULL_THE_NAIL', 'LOYAL', 'WEATHER', 'THIN_ICE']),
        ('Act III', ['FINE_PRINT', 'LOOKING_BACK', 'WILLING', 'ECHO', 'OVERTIME']),
        ('Acts IV and V', ['INTO_THE_LINE', 'THE_THRONE', 'FAIR_BARGAIN', 'STAY_OUT', 'LIARS_PYRE', 'EARLY_CROWN', 'HIS_HAND']),
        ('Ruin Route', ['R_WELCOME_BEHIND', 'R_KNEEL'])]
# what a clip found and what was done about it (by hand: the only prose here that is not read from the game)
NOTES = {
    'ORCHARD': "Recording it found it could not be triggered at all (Juno stood two tiles from the Veil), and that its "
               "checkpoint sat after the fatal answer, so a reload died again at once. Both fixed (story_gameovers.py); "
               "the glass is staged instead of printed.",
    'LIVE_WIRE': "Recording it found that after “Load last save” the vault scene started again by itself, with the "
                 "party as the lost fight left it, and saved over the save before the reload happened. Fixed in the "
                 "engine (Core 017): nothing starts once a game over has called the title.",
    'INTO_THE_LINE': "Rebuilt on 2026-12-06 (it was cut for a few hours by mistake and put back). The shield wall and the "
                     "lantern crowd stand on the stair and the wall advances as you watch. Walking into the gap is the "
                     "first step; then the courier, “Pull free.”, a WARNING, “Stand between them.”, a fight against two "
                     "officers ordered to take you alive, and the rifle in the second rank whether you win it or not.",
    'LIARS_PYRE': "Rebuilt on 2026-12-06 (cut for a few hours by mistake and put back). The false oath no longer burns "
                  "at once: the white fire turns red, Sigrun tells you to take it back, a WARNING, and only “I said what "
                  "I said.” burns. Taking it back returns you to the oath.",
    'LET_THEM_LISTEN': "Rebuilt on 2026-12-06: it was one answer and the card. Taking the detonator is the first step; "
                       "Larch and Wick ask for it back; a WARNING; turning the key is the second. Then the tap's hum stops "
                       "and three charges go off, each nearer, before the card.",
    'WILLING': "Rebuilt on 2026-12-06: it was “Let him look.” and the card. Now you sit, Quent stops calling it a medical, "
               "two orderlies fill the seam behind you, a WARNING, and you either stay seated (this clip) or get up, "
               "which is a fight you have to win to walk away.",
    'THE_THRONE': "Rebuilt on 2026-12-06 to the six rules for game overs: two steps instead of three bare prompts, a "
                  "WARNING box after Sahar speaks, and what the throne does to you is played before the card (the hands "
                  "close, the Gilded King's eyes open over the murals, the court seals).",
    'FINE_PRINT': "Kept in the 2026-12-06 review (it already had Calla's glance, a second confirm, the photograph and "
                  "Voss at the door). The second confirm is the WARNING box now.",
    'SWEET_TOOTH': "The third sweet is played now: the world goes pink, Mother Gutter and her Muk come up from the barge "
                   "to collect, and you walk to them.",
    'THIN_ICE': "First recorded on 2026-12-06. The clip recorder's key press used to last one call, and a lounge event "
                "in the Rimeholt Center took it before the rest bench could; the press lasts a whole frame now.",
    'WEATHER': "First recorded on 2026-12-06 (same start as Thin Ice). The fight on the way is won; the one against the "
               "lake is played and lost.",
    'HOMEWARD': "You are seen going: down the pier and aboard, Edda after you, the horn, and the camera goes south with "
                "the boat until the Landing's lamps are gone.",
    'PULL_THE_NAIL': "The Splitter is played from underneath: you go up the Wardens' stair, and Teo is standing in the "
                     "shafts when the gallery comes down.",
    'LOYAL': "A fight nobody wins: standing with the Three means fighting the Ogre for them (no catching, it may be "
             "lost), and then the chain goes round you as well.",
    'SINKFIELD': "The sand takes you in four steps and only the hat is left bobbing (Gemini's sprite).",
    'FAIR_BARGAIN': "The lantern-moths gather on the jar and lift you off the cobbles (Gemini's sprite).",
    'CURTAIN_CALL': "A spotlight, the mask coming down, and the red curtain from both sides (Gemini's sprite).",
    'EARLY_CROWN': "Gilded chains grow round you as the Crown is set, and the clasp shuts (Gemini's sprite).",
    'R_KNEEL': "You go down on one knee, the Crown is set on the flagstones, and the gilded chains close (Gemini's sprite).",
    'R_WELCOME_BEHIND': "You walk in behind the Glass; your Reflection stays outside, turns its back, and goes.",
    'OVERTIME': "Built with Chapter 16 on 2026-12-06 to the six rules: the klaxon and the red lamps on every beat, the "
                "speaker's count, Rook's two warnings, three timed prompts with the copier's page in each, a WARNING "
                "before the third, and staying is played (the bulkhead shuts, Rook on the far side, white fire) "
                "before the card. The checkpoint is the moment Zekrom is gone.",
    'HIS_HAND': "Not a map event: it fires from the finale's script (Core 033).",
}


def designed():
    src = open(os.path.join(ROOT, 'plugins', 'Prismfall Core', '012_Narrative_Data.rb'), encoding='utf-8').read()
    blk = src[src.index('GAME_OVERS'):]
    out = {}
    for m in re.finditer(r':GO_(\w+)\s*=>\s*\{\s*:title\s*=>\s*"((?:[^"\\]|\\.)*)",\s*:hint\s*=>\s*"((?:[^"\\]|\\.)*)",\s*'
                         r'(?::\w+\s*=>\s*\w+,\s*)*:epitaph\s*=>\s*"((?:[^"\\]|\\.)*)"', blk, re.S):
        un = lambda s: s.replace('\\"', '"').replace("\\'", "'")
        out.setdefault(m.group(1), {'id': 'GO_' + m.group(1), 'title': un(m.group(2)), 'hint': un(m.group(3)),
                                    'epitaph': un(m.group(4))})
    return out


def plans():
    """the recorder's own comment over each clip plan, and the answers it gives"""
    src = open(os.path.join(os.path.dirname(__file__), '010_GameOverClips.rb'), encoding='utf-8').read().split('\n')
    out = {}
    for i, l in enumerate(src):
        m = re.match(r'\s+def go_(\w+)\s*$', l)
        if not m: continue
        j = i - 1; com = []
        while j >= 0 and src[j].strip().startswith('#') and not re.match(r'#\s*[-=]{3}', src[j].strip()):
            com.insert(0, src[j].strip().lstrip('#').strip()); j -= 1
        body = []
        for k in range(i + 1, min(i + 60, len(src))):
            if re.match(r'\s{4}end\s*$', src[k]): break
            body.append(src[k])
        body = '\n'.join(body)
        picks = []
        for pm in re.finditer(r'(?:GoCap\.picks = |g_thaw\(|g_talk_clip\([^\[]*)\[((?:"[^"]*"(?:,\s*)?)+)\](\s*\*\s*(\d+))?', body):
            got = re.findall(r'"([^"]*)"', pm.group(1))
            picks += got * int(pm.group(3) or 1)
        out[m.group(1).upper()] = {'how': ' '.join(com), 'answers': picks}
    return out


def read_logs(paths):
    res = {}
    for p in paths:
        for l in open(p, encoding='utf-8', errors='replace'):
            m = re.match(r'RESULT (\w+) (start|game over|ledger|reload|after reload|NO GAME OVER|EXCEPTION)[: ](.*)', l.strip())
            if not m: continue
            key, what, rest = m.group(1).upper(), m.group(2), m.group(3).strip()
            r = res.setdefault(key, {})
            if what == 'start':
                r.clear()                                   # a new run of this clip: older facts go
                r['start'] = rest
            elif what == 'game over':
                r['fired'] = True
                mm = re.search(r'map=(\d+) pos=(\d+),(\d+)', rest)
                if mm: r['at'] = {'map': int(mm.group(1)), 'x': int(mm.group(2)), 'y': int(mm.group(3))}
                r['load_offered'] = 'load_offered=true' in rest
            elif what == 'ledger':
                r['ledger'] = 'recorded=true' in rest
            elif what == 'reload':
                if rest.startswith('NONE'):
                    r['reload'] = None
                else:
                    mm = re.search(r'map=(\d+) pos=(\d+),(\d+)', rest)
                    r['reload'] = {'map': int(mm.group(1)), 'x': int(mm.group(2)), 'y': int(mm.group(3))} if mm else {}
            elif what == 'after reload':
                r['after_reload'] = rest.split(';')[0]
                mm = re.search(r'first choice offered=(\[.*?\]|nil)', rest)
                if mm and mm.group(1) != 'nil': r['choice_after_reload'] = re.findall(r'"([^"]*)"', mm.group(1))
            elif what == 'NO GAME OVER':
                r['fired'] = False; r['problem'] = 'the clip did not reach the game over: ' + rest[:140]
            elif what == 'EXCEPTION':
                r['fired'] = False; r['problem'] = 'the clip stopped on an error: ' + rest[:140]
    return res


def card(n, key, g):
    e = html.escape
    gif = 'go_%s.gif' % key.lower()
    has_gif = os.path.exists(os.path.join(OUT, gif))
    still = next(iter(sorted(glob.glob(os.path.join(OUT, 'screens', '*_go_%s.png' % key.lower())))), None)
    chips = []
    if g.get('fired'):
        chips.append(('ok', 'Fires in the engine'))
        chips.append(('ok', 'Written in the Ledger') if g.get('ledger') else ('bad', 'Ledger entry missing'))
        if g.get('reload') is None and 'reload' in g: chips.append(('warn', 'No checkpoint: “Load last save” goes to your own last save'))
        elif 'after_reload' in g:
            v = g['after_reload']
            chips.append(('bad', 'Reload dies again') if 'DEATH LOOP' in v else
                         ('ok', 'Reload: back at the choice') if g.get('choice_after_reload') else ('ok', 'Reload: back on your feet'))
        elif 'reload' in g: chips.append(('ok', 'Reload works'))
    elif g.get('problem'):
        chips.append(('todo', 'Not recorded yet'))
    else:
        chips.append(('todo', 'Not recorded yet'))
    media = ('<img class="clip" loading="lazy" src="%s" alt="%s: the lead-up, the screen, the reload" width="512" height="384">' % (gif, e(g['title']))
             if has_gif else
             ('<img class="clip still" loading="lazy" src="screens/%s" alt="%s: the game-over screen" width="512" height="384">'
              % (os.path.basename(still), e(g['title'])) if still else '<div class="clip none">no clip yet</div>'))
    rows = []
    if g.get('how'): rows.append(('Where', g['how']))
    if g.get('answers'): rows.append(('Fatal answers', ' → '.join('“%s”' % a for a in g['answers'])))
    if g.get('start'): rows.append(('Clip starts from', g['start']))
    if g.get('choice_after_reload'): rows.append(('After the reload', 'offered again: ' + ' / '.join('“%s”' % a for a in g['choice_after_reload'])))
    if g.get('note'): rows.append(('Found', g['note']))
    dl = ''.join('<dt>%s</dt><dd>%s</dd>' % (e(k), e(v)) for k, v in rows)
    return ('<article class="go" id="%s"><div class="media">%s%s</div><div class="body"><p class="num">%02d · %s</p><h3>%s</h3>'
            '<p class="epitaph">%s</p><p class="hint">Ledger hint: %s</p><p class="chips">%s</p><dl>%s</dl></div></article>'
            % (key.lower(), media, '' if has_gif else '<span class="tag">screen only</span>' if still else '', n, e(g['id']),
               e(g['title']), e(g['epitaph']), e(g['hint']),
               ''.join('<span class="chip %s">%s</span>' % (c, e(t)) for c, t in chips), dl))


CSS = """
:root{--bg:#0b0a10;--panel:#14121c;--line:#262233;--text:#e0dce8;--dim:#8c889c;--red:#c83840;--ok:#5fb58a;--warn:#d9a441;--bad:#e0565f}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--text);font:16px/1.5 Georgia,'Times New Roman',serif}
header{padding:56px 24px 28px;max-width:1180px;margin:0 auto}
h1{font-size:44px;line-height:1.05;margin:0 0 12px;font-weight:400;letter-spacing:.01em}h1 b{color:var(--red);font-weight:400}
header p{color:var(--dim);max-width:70ch;margin:8px 0}
.tally{display:flex;flex-wrap:wrap;gap:22px;margin-top:22px;font:13px/1.3 ui-monospace,Menlo,Consolas,monospace;color:var(--dim)}
.tally b{display:block;font-size:26px;color:var(--text);font-weight:400}
nav{max-width:1180px;margin:0 auto;padding:0 24px 8px;font:13px ui-monospace,Menlo,Consolas,monospace}
nav a{color:var(--dim);margin-right:18px;text-decoration:none;border-bottom:1px solid var(--line)}nav a:hover{color:var(--text)}
main{max-width:1180px;margin:0 auto;padding:0 24px 80px}
h2{font-weight:400;font-size:15px;letter-spacing:.22em;text-transform:uppercase;color:var(--dim);border-bottom:1px solid var(--line);padding:34px 0 10px;margin:0 0 20px}
.go{display:grid;grid-template-columns:minmax(0,512px) minmax(0,1fr);gap:26px;background:var(--panel);border:1px solid var(--line);margin:0 0 22px;padding:18px}
.media{position:relative}.clip{display:block;width:100%;height:auto;image-rendering:pixelated;background:#000;aspect-ratio:4/3}
.clip.none{display:grid;place-items:center;color:var(--dim);font:13px ui-monospace,monospace}
.tag{position:absolute;left:8px;top:8px;background:#000c;color:var(--dim);font:11px ui-monospace,monospace;padding:3px 7px}
.num{font:12px ui-monospace,Menlo,Consolas,monospace;color:var(--dim);margin:0;letter-spacing:.06em}
h3{font-size:30px;line-height:1.1;font-weight:400;color:var(--red);margin:6px 0 10px}
.epitaph{font-style:italic;font-size:18px;margin:0 0 10px;max-width:46ch}.hint{color:var(--dim);margin:0 0 14px;font-size:14px}
.chips{margin:0 0 14px;display:flex;flex-wrap:wrap;gap:6px}
.chip{font:12px ui-monospace,Menlo,Consolas,monospace;padding:3px 8px;border:1px solid var(--line);color:var(--dim)}
.chip.ok{color:var(--ok);border-color:#274536}.chip.warn{color:var(--warn);border-color:#4a3a17}.chip.bad{color:var(--bad);border-color:#4d2327}
dl{margin:0;display:grid;grid-template-columns:max-content minmax(0,1fr);gap:6px 14px;font-size:14px}
dt{font:12px/1.9 ui-monospace,Menlo,Consolas,monospace;color:var(--dim)}dd{margin:0}
footer{max-width:1180px;margin:0 auto;padding:0 24px 60px;color:var(--dim);font-size:13px}
@media(max-width:820px){.go{grid-template-columns:1fr}h1{font-size:34px}}
"""


def main():
    logs = sys.argv[1:] or sorted(glob.glob('/tmp/goc/logs/demo_[0-9]*.log'), key=os.path.getmtime)
    des, pl, seen = designed(), plans(), read_logs(logs)
    mpath = os.path.join(OUT, 'manifest.json')
    old = {g['id'][3:]: g for g in json.load(open(mpath, encoding='utf-8'))['game_overs']} if os.path.exists(mpath) else {}
    order = [k for _, ks in ACTS for k in ks]
    missing = [k for k in des if k not in order]
    if missing: raise SystemExit('build_gallery: not in ACTS: %s' % missing)
    out = []
    for k in order:
        g = dict(des[k])
        g.update(pl.get(k, {}))
        facts = seen.get(k) or {f: v for f, v in old.get(k, {}).items() if f in
                                ('start', 'fired', 'at', 'load_offered', 'ledger', 'reload', 'after_reload', 'choice_after_reload', 'problem')}
        g.update(facts)
        if k in NOTES: g['note'] = NOTES[k]
        g['clip'] = 'go_%s.gif' % k.lower() if os.path.exists(os.path.join(OUT, 'go_%s.gif' % k.lower())) else None
        out.append(g)
    json.dump({'game_overs': out}, open(mpath, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    by = {g['id'][3:]: g for g in out}
    fired = sum(1 for g in out if g.get('fired')); clips = sum(1 for g in out if g.get('clip'))
    loops = sum(1 for g in out if 'DEATH LOOP' in str(g.get('after_reload')))
    nocp = sum(1 for g in out if g.get('fired') and 'reload' in g and g['reload'] is None)
    secs, n = [], 0
    for act, ks in ACTS:
        cards = []
        for k in ks:
            n += 1; cards.append(card(n, k, by[k]))
        secs.append('<section id="%s"><h2>%s</h2>%s</section>' % (re.sub(r'\W+', '-', act.lower()), html.escape(act), ''.join(cards)))
    page = ('<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            '<title>Prismfall: the game overs</title><style>%s</style></head><body><header><h1>Every way the story <b>ends early</b></h1>'
            '<p>Prismfall has %d written game overs. Each one is a choice the story warns you about, not a lost battle. '
            'Each clip is the real game running: the lead-up, the fatal answer, the screen, and what “Load last save” gives you back.</p>'
            '<p>Reviewed on 6 December 2026 against six rules (a chain of choices, the consequence shown, no filler, doomed paths, a few jokes, a warning first): '
            'every game over on a map now plays what the choice did before the card comes up, and every one that is not a joke shows a WARNING box before its last choice. Seven were rebuilt as chains (Into the Line, Liar’s Pyre, The Throne, Let Them Listen, Willing, Pull the Nail, Loyal). Still to do: Live Wire and His Hand.</p>'
            '<p>Clips begin from a hand-placed start next to the trigger (the card says which save or new game). '
            'What is checked is the trigger, the screen, the Ledger entry and the reload.</p>'
            '<div class="tally"><span><b>%d / %d</b>fire in the engine</span><span><b>%d</b>clips</span>'
            '<span><b>%d</b>reload into the same death</span><span><b>%d</b>without a checkpoint</span></div></header>'
            '<nav>%s</nav><main>%s</main><footer>Built by tools/harness/visual/gameovers/build_gallery.py from the clip recorder’s logs.</footer></body></html>'
            % (CSS, len(out), fired, len(out), clips, loops, nocp,
               ''.join('<a href="#%s">%s</a>' % (re.sub(r'\W+', '-', a.lower()), html.escape(a)) for a, _ in ACTS), ''.join(secs)))
    open(os.path.join(OUT, 'index.html'), 'w', encoding='utf-8').write(page)
    print('gallery: %d game overs, %d fire, %d clips, %d death loops, %d without a checkpoint' % (len(out), fired, clips, loops, nocp))
    for g in out:
        if g.get('problem'): print('  PROBLEM %s: %s' % (g['id'], g['problem'][:110]))


if __name__ == '__main__':
    main()
