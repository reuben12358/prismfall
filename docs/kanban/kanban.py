#!/usr/bin/env python3
"""Pokémon Prismfall — Shared Living Kanban Board CLI, Builder & Validator.

Zero external dependencies (Python 3.9+ stdlib only). Designed so BOTH Gemini
and Claude can add discovered work/improvements, move cards, archive completed
items, rebuild the live HTML & Markdown views, and validate zero drift in one
command.

Usage:
  python3 -I docs/kanban/kanban.py list [--agent A] [--col C] [--kind K]
  python3 -I docs/kanban/kanban.py search <keyword>
  python3 -I docs/kanban/kanban.py add --title "..." --agent claude --col next \
      --prio P1 --cat "Code & Harness" --kind improvement --by claude \
      --summary "..." [--handoff "..."] [--detail "..."] [--ref "..."] [--blocker "..."]
  python3 -I docs/kanban/kanban.py move PF-11 active [--agent ...] [--note "..."]
  python3 -I docs/kanban/kanban.py done PF-11 --commit <sha> [--note "..."]
  python3 -I docs/kanban/kanban.py build
  python3 -I docs/kanban/kanban.py check
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import subprocess
import sys
from pathlib import Path

KANBAN_DIR = Path(__file__).resolve().parent
REPO_DIR = KANBAN_DIR.parent.parent
BOARD_JSON = KANBAN_DIR / "board.json"
BOARD_HTML = KANBAN_DIR / "index.html"
BOARD_MD = KANBAN_DIR / "BOARD.md"

VALID_PRIOS = ("P0", "P1", "P2", "P3")
VALID_KINDS = ("task", "bug", "improvement", "decision")
VALID_CATS = (
    "Story & Voice",
    "Art & Media",
    "Maps & Sync",
    "Code & Harness",
    "Audio",
    "Endings & Ruin",
    "Deploy",
)
VALID_DISCOVERERS = ("gemini", "claude", "reuben")

# Retired pre-reboot character/faction guard (allowed only on explicit scrub/removal context)
PRE_REBOOT_RE = re.compile(
    r"\b(Kestrel|Valen|Morwen|Voss|Hesper|Meridian|Octave|Venam|Melia|Alexandra)\b",
    re.IGNORECASE,
)
SCRUB_CONTEXT_RE = re.compile(
    r"scrub|retire|remove|ban|banned|legacy|exemption|allowance|replace|rename|stale|audit|pre-reboot|withdrawn",
    re.IGNORECASE,
)


def utc_now_iso() -> str:
    return dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def today_iso() -> str:
    return dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d")


def current_head_short() -> str:
    try:
        out = subprocess.check_output(
            ["git", "-C", str(REPO_DIR), "rev-parse", "--short=8", "HEAD"],
            stderr=subprocess.DEVNULL,
            text=True,
        ).strip()
        return out or "unknown"
    except Exception:
        return "unknown"


def load_board() -> dict:
    return json.loads(BOARD_JSON.read_text(encoding="utf-8"))


def save_board(data: dict) -> None:
    BOARD_JSON.write_text(
        json.dumps(data, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )


def render_markdown(data: dict) -> str:
    meta = data["meta"]
    cols = data["columns"]
    agents = data["agents"]
    items = data["items"]
    done = data.get("done", [])
    stale = data.get("stale_todo_audit", [])

    lines = [
        "# Pokémon Prismfall — Living Kanban Board",
        "",
        "> **Auto-generated from `docs/kanban/board.json` by `python3 -I docs/kanban/kanban.py build`. Do not edit by hand.**",
        f"> **Updated:** `{meta.get('updated_at', '')}` · **Base Commit:** `{meta.get('base_commit', '')}` · **Play Build:** `{meta.get('play_commit', '')}`",
        "> **Live Web Board:** https://reuben12358.github.io/prismfall/kanban.html · **Protocol:** `docs/kanban/PROTOCOL.md`",
        "",
        "## Snapshot",
        "",
        "| Column | Count |",
        "| :--- | ---: |",
    ]
    for col in cols:
        cnt = sum(1 for i in items if i["col"] == col["id"])
        lines.append(f"| **{col['title']}** ({col['subtitle']}) | {cnt} |")
    lines.append(f"| **Total Active Leftover** | **{len(items)}** |")
    lines.append(f"| Recently Archived (`done`) | {len(done)} |")
    lines.append(f"| Stale `TODO_QUOTA.md` Lines Audited | {len(stale)} |")
    lines.append("")

    lines.append("## Workload by Agent")
    lines.append("")
    lines.append("| Agent | Items | Tasks | Bugs | Improvements | Decisions |")
    lines.append("| :--- | ---: | ---: | ---: | ---: | ---: |")
    for aid, ainfo in agents.items():
        ai = [i for i in items if i["agent"] == aid]
        if not ai:
            continue
        lines.append(
            f"| **{ainfo['label']}** | {len(ai)} | "
            f"{sum(1 for x in ai if x['kind'] == 'task')} | "
            f"{sum(1 for x in ai if x['kind'] == 'bug')} | "
            f"{sum(1 for x in ai if x['kind'] == 'improvement')} | "
            f"{sum(1 for x in ai if x['kind'] == 'decision')} |"
        )
    lines.append("")

    for col in cols:
        col_items = [i for i in items if i["col"] == col["id"]]
        lines.append(f"## {col['title']} ({len(col_items)})")
        lines.append("")
        if not col_items:
            lines.append("_None._")
            lines.append("")
            continue
        for it in col_items:
            ag = agents[it["agent"]]["short"]
            ref_str = f" (`{it['refs'][0]}`)" if it.get("refs") else ""
            blk = f" — **Blocked:** {it['blocker']}" if it.get("blocker") else ""
            lines.append(
                f"- **[{it['prio']} · {it['kind']}] `{it['id']}` ({ag})** {it['title']}{ref_str}{blk}"
            )
            lines.append(f"  - {it['summary']} _(discovered by {it['discovered_by']}, {it['added_date']})_")
        lines.append("")

    if done:
        lines.append(f"## Recently Completed ({len(done)})")
        lines.append("")
        for d in done[:15]:
            ag = agents.get(d["agent"], {}).get("short", d["agent"])
            lines.append(
                f"- [x] **`{d['id']}` ({ag}, `{d.get('commit', '')}`, {d.get('completed_date', '')})** {d['title']} — {d.get('note', '')}"
            )
        lines.append("")

    return "\n".join(lines)


HTML_TEMPLATE = r"""<!DOCTYPE html>
<html lang="en" data-theme="dark">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Pokémon Prismfall — Living Kanban Dashboard</title>
  <style>
    :root {
      --bg: #0b101d;
      --content: #111827;
      --card: #161f33;
      --border: #28354f;
      --card-border: #202b42;
      --fg: #edf2ff;
      --muted: #9aa8c4;
      --code: #c7d2fe;
      --primary: #f5c451;
      --primary-fg: #111827;
      --secondary: #1f2b45;
      --secondary-fg: #dbe6ff;
      --link: #60a5fa;
      --success: #34d399;
      --warning: #fbbf24;
      --error: #f87171;
      --c1: #60a5fa;
      --c2: #34d399;
      --c3: #c084fc;
      --c4: #f472b6;
      --c5: #2dd4bf;
      --c6: #fb923c;
    }
    html[data-theme="light"] {
      --bg: #f4f6fb;
      --content: #eef1f7;
      --card: #ffffff;
      --border: #d5dce9;
      --card-border: #e3e8f2;
      --fg: #111827;
      --muted: #52607a;
      --code: #3730a3;
      --primary: #b45309;
      --primary-fg: #ffffff;
      --secondary: #e5eaf5;
      --secondary-fg: #1e293b;
      --link: #1d4ed8;
      --success: #059669;
      --warning: #b45309;
      --error: #dc2626;
      --c1: #2563eb;
      --c2: #059669;
      --c3: #7c3aed;
      --c4: #db2777;
      --c5: #0d9488;
      --c6: #ea580c;
    }
    * { box-sizing: border-box; }
    body {
      margin: 0;
      padding: 0;
      background: var(--bg);
      color: var(--fg);
      font-family: system-ui, -apple-system, Segoe UI, Roboto, sans-serif;
      font-size: 14px;
      line-height: 1.45;
    }
    code, .mono { font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; }
    .wrap { max-width: 1720px; margin: 0 auto; padding: 14px 16px 28px; display: flex; flex-direction: column; gap: 14px; }
    .panel { background: var(--card); border: 1px solid var(--border); border-radius: 12px; padding: 14px 16px; }
    .row { display: flex; flex-wrap: wrap; align-items: center; gap: 8px; }
    .between { justify-content: space-between; }
    h1 { margin: 0; font-size: 20px; font-weight: 800; letter-spacing: -0.01em; }
    h2 { margin: 0; font-size: 15px; font-weight: 700; }
    h3 { margin: 0; font-size: 13.5px; font-weight: 700; line-height: 1.35; }
    p { margin: 0; }
    .muted { color: var(--muted); }
    .xs { font-size: 12px; }
    .tabs { display: inline-flex; flex-wrap: wrap; gap: 4px; background: var(--content); border: 1px solid var(--border); padding: 4px; border-radius: 10px; }
    .btn {
      appearance: none;
      border: 1px solid var(--border);
      background: var(--card);
      color: var(--fg);
      border-radius: 8px;
      padding: 6px 11px;
      font-size: 12px;
      font-weight: 600;
      cursor: pointer;
    }
    .btn:hover { border-color: var(--primary); }
    .btn.active { background: var(--primary); color: var(--primary-fg); border-color: var(--primary); }
    .tabs .btn { border-color: transparent; background: transparent; color: var(--muted); }
    .tabs .btn:hover { color: var(--fg); }
    .tabs .btn.active { background: var(--primary); color: var(--primary-fg); }
    .kpi-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 8px; margin-top: 12px; padding-top: 12px; border-top: 1px solid var(--card-border); }
    .kpi {
      text-align: left; background: var(--content); border: 1px solid var(--card-border);
      border-radius: 10px; padding: 10px 12px; cursor: pointer; color: var(--fg);
    }
    .kpi:hover, .kpi.on { border-color: var(--primary); }
    .kpi-val { font-size: 22px; font-weight: 800; font-variant-numeric: tabular-nums; margin: 2px 0; }
    .filters { display: flex; flex-wrap: wrap; gap: 8px; align-items: center; }
    input[type="search"], select {
      background: var(--content); color: var(--fg); border: 1px solid var(--border);
      border-radius: 8px; padding: 7px 10px; font-size: 12.5px;
    }
    input[type="search"] { flex: 1 1 240px; min-width: 180px; }
    input[type="search"]:focus, select:focus { outline: none; border-color: var(--primary); }
    .chips { display: flex; gap: 6px; overflow-x: auto; padding-bottom: 2px; margin-top: 10px; }
    .chip {
      border-radius: 999px; padding: 4px 10px; font-size: 12px; font-weight: 600; white-space: nowrap;
      border: 1px solid var(--border); background: var(--content); color: var(--fg); cursor: pointer;
    }
    .chip:hover { border-color: var(--primary); }
    .chip.on { background: var(--primary); color: var(--primary-fg); border-color: var(--primary); }
    .badge {
      display: inline-flex; align-items: center; gap: 4px; font-size: 12px; font-weight: 600;
      padding: 2px 8px; border-radius: 999px; white-space: nowrap;
    }
    .ag-reuben { background: rgba(248,113,113,.15); color: var(--error); border: 1px solid rgba(248,113,113,.35); }
    .ag-claude { background: rgba(192,132,252,.15); color: var(--c3); border: 1px solid rgba(192,132,252,.35); }
    .ag-gemini-voice { background: rgba(96,165,250,.15); color: var(--c1); border: 1px solid rgba(96,165,250,.35); }
    .ag-gemini-art { background: rgba(244,114,182,.15); color: var(--c4); border: 1px solid rgba(244,114,182,.35); }
    .ag-gemini-maps { background: rgba(52,211,153,.15); color: var(--c2); border: 1px solid rgba(52,211,153,.35); }
    .ag-gemini-audio { background: rgba(45,212,191,.15); color: var(--c5); border: 1px solid rgba(45,212,191,.35); }
    .ag-joint { background: rgba(251,146,60,.15); color: var(--c6); border: 1px solid rgba(251,146,60,.35); }

    .p-P0 { background: rgba(248,113,113,.18); color: var(--error); }
    .p-P1 { background: rgba(251,191,36,.18); color: var(--warning); }
    .p-P2 { background: rgba(96,165,250,.16); color: var(--c1); }
    .p-P3 { background: rgba(154,168,196,.16); color: var(--muted); }

    .k-bug { background: rgba(248,113,113,.14); color: var(--error); }
    .k-improvement { background: rgba(52,211,153,.15); color: var(--success); }
    .k-decision { background: rgba(251,191,36,.16); color: var(--warning); }
    .k-task { background: var(--secondary); color: var(--secondary-fg); }

    .board-scroll { overflow-x: auto; padding-bottom: 6px; }
    .board { display: grid; grid-template-columns: repeat(5, minmax(265px, 1fr)); gap: 12px; align-items: start; }
    @media (max-width: 1180px) { .board { grid-template-columns: repeat(2, minmax(260px, 1fr)); } }
    @media (max-width: 680px) { .board { grid-template-columns: 1fr; } }
    .col {
      background: var(--content); border: 1px solid var(--border); border-radius: 12px;
      padding: 10px; display: flex; flex-direction: column; gap: 10px; min-height: 240px;
    }
    .col.drop-on { outline: 2px dashed var(--primary); outline-offset: -2px; }
    .col-hd { display: flex; justify-content: space-between; align-items: flex-start; gap: 8px; padding-bottom: 8px; border-bottom: 1px solid var(--card-border); }
    .dot { width: 10px; height: 10px; border-radius: 999px; display: inline-block; flex-shrink: 0; }
    .dot-reuben { background: var(--error); }
    .dot-active { background: var(--warning); }
    .dot-next { background: var(--primary); }
    .dot-backlog { background: var(--c2); }
    .dot-blocked { background: var(--c6); }

    .card {
      background: var(--card); border: 1px solid var(--border); border-radius: 10px; padding: 11px;
      display: flex; flex-direction: column; gap: 7px; cursor: pointer;
      transition: transform 110ms ease, border-color 110ms ease;
    }
    .card:hover { border-color: var(--primary); transform: translateY(-1px); }
    .card-sum { font-size: 12.5px; color: var(--muted); display: -webkit-box; -webkit-line-clamp: 3; -webkit-box-orient: vertical; overflow: hidden; }
    .blocker-bar { font-size: 12px; padding: 6px 8px; border-radius: 6px; background: var(--content); border-left: 3px solid var(--error); }
    .card-ft { display: flex; justify-content: space-between; gap: 6px; padding-top: 6px; border-top: 1px solid var(--card-border); font-size: 12px; color: var(--muted); }
    .trunc { overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }

    .agent-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(300px, 1fr)); gap: 10px; }
    .bar-row { display: grid; grid-template-columns: 150px 1fr 130px; gap: 10px; align-items: center; font-size: 12px; }
    @media (max-width: 600px) { .bar-row { grid-template-columns: 115px 1fr 70px; } }
    .bar-track { height: 10px; border-radius: 999px; background: var(--content); border: 1px solid var(--card-border); overflow: hidden; }
    .bar-fill { height: 100%; background: var(--primary); border-radius: 999px; }

    .modal-bg {
      position: fixed; inset: 0; background: rgba(0,0,0,.62); z-index: 50;
      display: none; align-items: center; justify-content: center; padding: 16px;
    }
    .modal-bg.open { display: flex; }
    .modal {
      background: var(--card); border: 1px solid var(--border); border-radius: 14px;
      max-width: 720px; width: 100%; max-height: 90vh; overflow-y: auto; padding: 18px;
      display: flex; flex-direction: column; gap: 12px;
    }
    .box { background: var(--content); border: 1px solid var(--card-border); border-radius: 10px; padding: 10px 12px; }
    .ref-pill {
      display: inline-block; background: var(--content); border: 1px solid var(--card-border);
      color: var(--code); padding: 2px 8px; border-radius: 6px; font-size: 12px;
    }
    .cli-box {
      background: var(--content); border: 1px solid var(--border); border-radius: 8px;
      padding: 10px 12px; font-size: 12px; overflow-x: auto; color: var(--code); white-space: pre-wrap;
    }
    .hidden { display: none !important; }
    .toast {
      position: fixed; bottom: 16px; right: 16px; z-index: 60;
      background: var(--primary); color: var(--primary-fg); font-weight: 700; font-size: 12.5px;
      padding: 8px 14px; border-radius: 9px; display: none;
    }
    a { color: var(--link); text-decoration: none; }
    a:hover { text-decoration: underline; }
  </style>
</head>
<body>
  <div class="wrap">
    <header class="panel">
      <div class="row between" style="gap:12px;">
        <div>
          <div class="row" style="gap:8px;">
            <h1>Pokémon Prismfall — Living Kanban Board</h1>
            <span class="badge k-improvement">Continuous Intake Active (Gemini + Claude)</span>
          </div>
          <p class="xs muted" id="meta-line" style="margin-top:4px;"></p>
        </div>
        <div class="row">
          <div class="tabs" role="tablist">
            <button class="btn view-tab" data-view="kanban">Kanban Board</button>
            <button class="btn view-tab" data-view="agents">By Agent</button>
            <button class="btn view-tab" data-view="done">Done Archive</button>
            <button class="btn view-tab" data-view="stale">Stale TODOs</button>
            <button class="btn view-tab" data-view="intake">How Agents Add</button>
          </div>
          <button class="btn" id="btn-export">Copy Markdown</button>
          <button class="btn" id="btn-theme">Light / Dark</button>
          <button class="btn hidden" id="btn-reset">Reset Local Moves</button>
        </div>
      </div>
      <div class="kpi-grid" id="kpi-strip"></div>
    </header>

    <section class="panel" id="filter-panel">
      <div class="filters">
        <input id="search-input" type="search" placeholder="Search PF-ID, title, REVIEW #, map ID, file path, discoverer..." />
        <select id="f-agent">
          <option value="ALL">All Agents</option>
          <option value="reuben">Reuben (Decisions)</option>
          <option value="gemini-all">All Gemini Lanes</option>
          <option value="gemini-voice">Gemini · Voice/Canon</option>
          <option value="gemini-art">Gemini · Art/Media</option>
          <option value="gemini-maps">Gemini · Maps/Deploy</option>
          <option value="gemini-audio">Gemini · Audio</option>
          <option value="claude">Claude · Code/Systems</option>
          <option value="joint">Joint · Claude+Gemini</option>
        </select>
        <select id="f-kind">
          <option value="ALL">All Kinds</option>
          <option value="task">Tasks</option>
          <option value="bug">Bugs / Continuity</option>
          <option value="improvement">Improvements</option>
          <option value="decision">Decisions</option>
        </select>
        <select id="f-prio">
          <option value="ALL">All Priorities</option>
          <option value="P0">P0 · Blocker</option>
          <option value="P1">P1 · High</option>
          <option value="P2">P2 · Polish</option>
          <option value="P3">P3 · Optional</option>
        </select>
        <select id="f-cat">
          <option value="ALL">All Tracks</option>
          <option value="Story & Voice">Story &amp; Voice</option>
          <option value="Art & Media">Art &amp; Media</option>
          <option value="Maps & Sync">Maps &amp; Sync</option>
          <option value="Code & Harness">Code &amp; Harness</option>
          <option value="Audio">Audio</option>
          <option value="Endings & Ruin">Endings &amp; Ruin</option>
          <option value="Deploy">Deploy</option>
        </select>
        <button class="btn hidden" id="btn-clear">Clear</button>
      </div>
      <div class="chips" id="agent-chips"></div>
    </section>

    <main id="view-kanban" class="board-scroll"><div id="board" class="board"></div></main>
    <main id="view-agents" class="hidden" style="display:flex;flex-direction:column;gap:12px;"></main>
    <main id="view-done" class="hidden"></main>
    <main id="view-stale" class="hidden"></main>
    <main id="view-intake" class="hidden"></main>
  </div>

  <div class="modal-bg" id="modal-bg">
    <div class="modal" id="modal">
      <div class="row between" style="align-items:flex-start;">
        <div style="display:flex;flex-direction:column;gap:6px;">
          <div class="row" id="m-badges"></div>
          <h2 id="m-title" style="font-size:17px;"></h2>
        </div>
        <button class="btn" id="m-close">Close</button>
      </div>
      <p id="m-summary"></p>
      <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:10px;">
        <div class="box xs">
          <div class="muted" style="font-weight:700;text-transform:uppercase;">Owner &amp; Baton</div>
          <div id="m-owner" style="margin-top:4px;font-weight:600;"></div>
          <div id="m-disc" class="muted" style="margin-top:4px;"></div>
        </div>
        <div class="box xs">
          <div class="muted" style="font-weight:700;text-transform:uppercase;">Local Triage Column</div>
          <select id="m-col" style="width:100%;margin-top:6px;"></select>
        </div>
      </div>
      <div class="box xs">
        <div class="muted" style="font-weight:700;text-transform:uppercase;margin-bottom:4px;">Verified Details &amp; Next Action</div>
        <div id="m-details" style="display:flex;flex-direction:column;gap:5px;"></div>
      </div>
      <div class="box xs hidden" id="m-blocker-box" style="border-color:var(--error);">
        <div style="font-weight:700;text-transform:uppercase;color:var(--error);">Blocked By</div>
        <div id="m-blocker" style="margin-top:4px;"></div>
      </div>
      <div class="xs">
        <div class="muted" style="font-weight:700;text-transform:uppercase;margin-bottom:6px;">Source &amp; File References</div>
        <div class="row" id="m-refs"></div>
      </div>
    </div>
  </div>

  <div class="toast" id="toast"></div>

  <script>
    const BOARD_DATA = __BOARD_JSON__;
    const COLUMNS = BOARD_DATA.columns;
    const AGENTS = BOARD_DATA.agents;
    const ITEMS = BOARD_DATA.items;
    const DONE_ITEMS = BOARD_DATA.done || [];
    const STALE_TODOS = BOARD_DATA.stale_todo_audit || [];
    const META = BOARD_DATA.meta || {};

    const STORE_MOVES = 'pf_living_kanban_moves_v1';
    const STORE_THEME = 'pf_living_kanban_theme_v1';
    let overrides = {};
    try { overrides = JSON.parse(localStorage.getItem(STORE_MOVES) || '{}'); } catch (_) {}
    try {
      const savedTheme = localStorage.getItem(STORE_THEME);
      if (savedTheme === 'light' || savedTheme === 'dark') {
        document.documentElement.setAttribute('data-theme', savedTheme);
      }
    } catch (_) {}

    const state = { view: 'kanban', search: '', agent: 'ALL', kind: 'ALL', prio: 'ALL', cat: 'ALL', modalId: null, dragId: null };

    const esc = s => String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;');
    const effCol = it => overrides[it.id] || it.col;

    function toast(msg) {
      const t = document.getElementById('toast');
      t.textContent = msg;
      t.style.display = 'block';
      clearTimeout(toast._t);
      toast._t = setTimeout(() => { t.style.display = 'none'; }, 2200);
    }

    function saveMoves() {
      try { localStorage.setItem(STORE_MOVES, JSON.stringify(overrides)); } catch (_) {}
      document.getElementById('btn-reset').classList.toggle('hidden', Object.keys(overrides).length === 0);
    }

    function matches(it) {
      if (state.agent !== 'ALL') {
        if (state.agent === 'gemini-all') { if (!it.agent.startsWith('gemini-')) return false; }
        else if (it.agent !== state.agent) return false;
      }
      if (state.kind !== 'ALL' && it.kind !== state.kind) return false;
      if (state.prio !== 'ALL' && it.prio !== state.prio) return false;
      if (state.cat !== 'ALL' && it.cat !== state.cat) return false;
      if (state.search.trim()) {
        const q = state.search.trim().toLowerCase();
        const hay = [
          it.id, it.title, it.summary, it.cat, it.prio, it.kind, it.discovered_by,
          AGENTS[it.agent].label, it.handoff || '', it.blocker || '',
          ...(it.details || []), ...(it.refs || [])
        ].join(' ').toLowerCase();
        if (!hay.includes(q)) return false;
      }
      return true;
    }

    function renderMeta() {
      document.getElementById('meta-line').innerHTML =
        `Source of truth: <code>docs/kanban/board.json</code> · Base <code>${esc(META.base_commit)}</code> · ` +
        `Play <code>${esc(META.play_commit)}</code> · ${esc(META.checks_summary)} · Updated <code>${esc(META.updated_at)}</code>`;
    }

    function renderKPIs() {
      const total = ITEMS.length;
      const reuben = ITEMS.filter(i => i.agent === 'reuben').length;
      const gemini = ITEMS.filter(i => i.agent.startsWith('gemini-')).length;
      const claude = ITEMS.filter(i => i.agent === 'claude').length;
      const improv = ITEMS.filter(i => i.kind === 'improvement').length;
      const ready  = ITEMS.filter(i => ['active', 'next'].includes(effCol(i))).length;

      const cards = [
        { label: 'Verified Leftover', val: total,  sub: `${ready} active / ready now`, fAgent: 'ALL', color: 'var(--fg)' },
        { label: 'Needs Reuben',      val: reuben, sub: 'Blocks endings & audio',      fAgent: 'reuben', color: 'var(--error)' },
        { label: 'Gemini Lanes',      val: gemini, sub: 'Voice · Art · Maps · Audio',  fAgent: 'gemini-all', color: 'var(--c1)' },
        { label: 'Claude Lane',       val: claude, sub: '094-098 · Bugs · PBS',        fAgent: 'claude', color: 'var(--c3)' },
        { label: 'Improvements Queue',val: improv, sub: 'Proactive quality upgrades',  fKind: 'improvement', color: 'var(--success)' },
        { label: 'Stale TODOs Cut',   val: STALE_TODOS.length, sub: 'Done but unticked', view: 'stale', color: 'var(--warning)' }
      ];

      const el = document.getElementById('kpi-strip');
      el.innerHTML = cards.map(c => {
        const on = (c.fAgent && state.agent === c.fAgent && state.view === 'kanban') ||
                   (c.fKind && state.kind === c.fKind && state.view === 'kanban') ||
                   (c.view && state.view === c.view);
        return `<button class="kpi ${on ? 'on' : ''}" data-fa="${c.fAgent || ''}" data-fk="${c.fKind || ''}" data-v="${c.view || ''}">
          <div class="xs muted">${esc(c.label)}</div>
          <div class="kpi-val" style="color:${c.color}">${c.val}</div>
          <div class="xs muted trunc">${esc(c.sub)}</div>
        </button>`;
      }).join('');

      el.querySelectorAll('button').forEach(b => b.addEventListener('click', () => {
        if (b.dataset.v) { state.view = b.dataset.v; }
        else if (b.dataset.fk) {
          state.view = 'kanban';
          state.kind = (state.kind === b.dataset.fk) ? 'ALL' : b.dataset.fk;
          document.getElementById('f-kind').value = state.kind;
        } else if (b.dataset.fa) {
          if (state.view === 'stale' || state.view === 'done' || state.view === 'intake') state.view = 'kanban';
          state.agent = (state.agent === b.dataset.fa && b.dataset.fa !== 'ALL') ? 'ALL' : b.dataset.fa;
          document.getElementById('f-agent').value = state.agent;
        }
        render();
      }));
    }

    function renderChips() {
      const list = [
        ['ALL', 'All', ITEMS.length],
        ['reuben', 'Reuben', ITEMS.filter(i => i.agent === 'reuben').length],
        ['gemini-voice', 'Gemini Voice', ITEMS.filter(i => i.agent === 'gemini-voice').length],
        ['gemini-art', 'Gemini Art', ITEMS.filter(i => i.agent === 'gemini-art').length],
        ['gemini-maps', 'Gemini Maps', ITEMS.filter(i => i.agent === 'gemini-maps').length],
        ['gemini-audio', 'Gemini Audio', ITEMS.filter(i => i.agent === 'gemini-audio').length],
        ['claude', 'Claude', ITEMS.filter(i => i.agent === 'claude').length],
        ['joint', 'Joint', ITEMS.filter(i => i.agent === 'joint').length]
      ];
      const box = document.getElementById('agent-chips');
      box.innerHTML = list.map(([k, lbl, n]) =>
        `<button class="chip ${state.agent === k ? 'on' : ''}" data-k="${k}">${esc(lbl)} <span class="mono" style="opacity:.75;">(${n})</span></button>`
      ).join('');
      box.querySelectorAll('button').forEach(b => b.addEventListener('click', () => {
        state.agent = b.dataset.k;
        document.getElementById('f-agent').value = state.agent;
        render();
      }));
    }

    function cardHTML(it) {
      const ag = AGENTS[it.agent];
      const moved = Boolean(overrides[it.id]);
      return `
        <article class="card" draggable="true" data-id="${esc(it.id)}">
          <div class="row between">
            <span class="badge ag-${esc(it.agent)}">${esc(ag.short)}</span>
            <div class="row" style="gap:4px;">
              ${moved ? '<span class="badge k-decision">Moved</span>' : ''}
              <span class="badge k-${esc(it.kind)}">${esc(it.kind)}</span>
              <span class="badge p-${esc(it.prio)}">${esc(it.prio)}</span>
            </div>
          </div>
          <h3><span class="mono xs muted" style="margin-right:4px;">${esc(it.id)}</span>${esc(it.title)}</h3>
          <p class="card-sum">${esc(it.summary)}</p>
          ${it.blocker ? `<div class="blocker-bar"><strong style="color:var(--error);">Blocked:</strong> ${esc(it.blocker)}</div>` : ''}
          <div class="card-ft">
            <span class="trunc" title="${esc(it.handoff)}">${esc(it.cat)} · by ${esc(it.discovered_by)}</span>
            <span class="mono trunc" style="max-width:40%;" title="${esc((it.refs||[])[0]||'')}">${esc((it.refs||[])[0]||'')}</span>
          </div>
        </article>`;
    }

    function bindCards(root) {
      root.querySelectorAll('article[data-id]').forEach(el => {
        el.addEventListener('click', () => openModal(el.dataset.id));
        el.addEventListener('dragstart', e => {
          state.dragId = el.dataset.id;
          e.dataTransfer.setData('text/plain', el.dataset.id);
          el.style.opacity = '0.45';
        });
        el.addEventListener('dragend', () => {
          el.style.opacity = '1';
          state.dragId = null;
          document.querySelectorAll('.drop-on').forEach(c => c.classList.remove('drop-on'));
        });
      });
    }

    function renderKanban() {
      const filtered = ITEMS.filter(matches);
      const board = document.getElementById('board');
      board.innerHTML = COLUMNS.map(c => {
        const list = filtered.filter(i => effCol(i) === c.id);
        return `
          <section class="col" data-col="${esc(c.id)}">
            <header class="col-hd">
              <div>
                <div class="row" style="gap:7px;"><span class="dot dot-${esc(c.id)}"></span><h2>${esc(c.title)}</h2></div>
                <p class="xs muted" style="margin-top:2px;">${esc(c.subtitle)}</p>
              </div>
              <span class="badge mono" style="background:var(--card);border:1px solid var(--border);">${list.length}</span>
            </header>
            <div style="display:flex;flex-direction:column;gap:9px;flex:1;">
              ${list.length ? list.map(cardHTML).join('') : '<div class="xs muted" style="text-align:center;padding:24px 8px;border:1px dashed var(--border);border-radius:8px;">No matching cards</div>'}
            </div>
          </section>`;
      }).join('');

      bindCards(board);
      board.querySelectorAll('.col').forEach(colEl => {
        colEl.addEventListener('dragover', e => { e.preventDefault(); colEl.classList.add('drop-on'); });
        colEl.addEventListener('dragleave', () => colEl.classList.remove('drop-on'));
        colEl.addEventListener('drop', e => {
          e.preventDefault();
          colEl.classList.remove('drop-on');
          const id = e.dataTransfer.getData('text/plain') || state.dragId;
          const target = colEl.dataset.col;
          const it = ITEMS.find(x => x.id === id);
          if (!it) return;
          if (it.col === target) delete overrides[id]; else overrides[id] = target;
          saveMoves();
          render();
          toast(`Moved ${id} -> ${COLUMNS.find(c => c.id === target).title}`);
        });
      });
    }

    function renderByAgent() {
      const el = document.getElementById('view-agents');
      const filtered = ITEMS.filter(matches);
      const order = ['reuben', 'gemini-voice', 'gemini-art', 'gemini-maps', 'gemini-audio', 'claude', 'joint'];
      const maxC = Math.max(1, ...order.map(k => ITEMS.filter(i => i.agent === k).length));

      const bars = order.map(k => {
        const ag = AGENTS[k];
        const all = ITEMS.filter(i => i.agent === k);
        const pct = Math.round((all.length / maxC) * 100);
        const imp = all.filter(i => i.kind === 'improvement').length;
        return `<div class="bar-row">
          <div><span class="badge ag-${k}">${esc(ag.short)}</span></div>
          <div class="bar-track"><div class="bar-fill" style="width:${pct}%"></div></div>
          <div class="mono muted" style="text-align:right;"><strong style="color:var(--fg);">${all.length}</strong>${imp ? ` (${imp} impr)` : ''}</div>
        </div>`;
      }).join('');

      const groups = order.map(k => {
        const list = filtered.filter(i => i.agent === k);
        if (!list.length) return '';
        const ag = AGENTS[k];
        return `<section class="panel" style="display:flex;flex-direction:column;gap:10px;">
          <div class="row between" style="padding-bottom:8px;border-bottom:1px solid var(--card-border);">
            <div class="row"><span class="badge ag-${k}">${esc(ag.label)}</span><span class="xs muted">${esc(ag.role)}</span></div>
            <span class="badge mono" style="background:var(--content);border:1px solid var(--border);">${list.length} item${list.length===1?'':'s'}</span>
          </div>
          <div class="agent-grid">${list.map(it => {
            const c = COLUMNS.find(x => x.id === effCol(it));
            return `<article class="card" style="background:var(--content);" data-id="${esc(it.id)}">
              <div class="row between">
                <span class="row xs muted"><span class="dot dot-${c.id}"></span>${esc(c.title)}</span>
                <div class="row" style="gap:4px;"><span class="badge k-${it.kind}">${esc(it.kind)}</span><span class="badge p-${it.prio}">${esc(it.prio)}</span></div>
              </div>
              <h3><span class="mono xs muted" style="margin-right:4px;">${esc(it.id)}</span>${esc(it.title)}</h3>
              <p class="card-sum">${esc(it.summary)}</p>
              <div class="xs"><span class="muted">Baton:</span> ${esc(it.handoff)}</div>
            </article>`;
          }).join('')}</div>
        </section>`;
      }).join('');

      el.innerHTML = `<section class="panel" style="display:flex;flex-direction:column;gap:8px;">
        <h2>Workload Split by Agent Lane</h2>${bars}</section>${groups}`;
      bindCards(el);
    }

    function renderDone() {
      const el = document.getElementById('view-done');
      el.innerHTML = `<section class="panel" style="display:flex;flex-direction:column;gap:12px;">
        <div>
          <h2>Recently Completed Archive (${DONE_ITEMS.length})</h2>
          <p class="xs muted" style="margin-top:3px;">Items archived via <code>python3 -I docs/kanban/kanban.py done PF-XX --commit &lt;sha&gt;</code>.</p>
        </div>
        <div class="agent-grid">${DONE_ITEMS.map(d => `
          <div class="box" style="display:flex;flex-direction:column;gap:6px;">
            <div class="row between">
              <span class="badge ag-${esc(d.agent)}">${esc((AGENTS[d.agent]||{}).short || d.agent)}</span>
              <span class="badge k-improvement mono">${esc(d.commit)} · ${esc(d.completed_date)}</span>
            </div>
            <h3><span class="mono xs muted" style="margin-right:4px;">${esc(d.id)}</span>${esc(d.title)}</h3>
            <p class="xs muted">${esc(d.note || '')}</p>
          </div>`).join('')}
        </div>
      </section>`;
    }

    function renderStale() {
      const el = document.getElementById('view-stale');
      el.innerHTML = `<section class="panel" style="display:flex;flex-direction:column;gap:12px;">
        <div>
          <h2>Stale Unchecked Lines in <code>TODO_QUOTA.md</code> (${STALE_TODOS.length})</h2>
          <p class="xs muted" style="margin-top:3px;">Still marked <code>[ ]</code> in <code>TODO_QUOTA.md</code>, but verified done, withdrawn, or superseded on disk — excluded from active Kanban cards.</p>
        </div>
        <div class="agent-grid">${STALE_TODOS.map(s => `
          <div class="box" style="display:flex;flex-direction:column;gap:6px;">
            <div class="row between">
              <span class="mono xs muted">${esc(s.line)} · ${esc(s.statedOwner)}</span>
              <span class="badge k-improvement">${esc(s.verdict)}</span>
            </div>
            <h3 style="text-decoration:line-through;opacity:.8;">${esc(s.text)}</h3>
            <p class="xs muted">${esc(s.proof)}</p>
          </div>`).join('')}
        </div>
      </section>`;
    }

    function renderIntake() {
      const el = document.getElementById('view-intake');
      el.innerHTML = `<section class="panel" style="display:flex;flex-direction:column;gap:14px;">
        <div>
          <h2>Continuous Discovery &amp; Improvement Protocol (Gemini + Claude)</h2>
          <p class="xs muted" style="margin-top:4px;">Canonical rules live in <code>docs/kanban/PROTOCOL.md</code>, <code>GEMINI.md</code>, <code>prismfall-brain</code>, <code>TODO_QUOTA.md</code>, and <code>gemini_recommends/2026-12-26_living-kanban-board-protocol/PROPOSAL.md</code>.</p>
        </div>
        <div class="agent-grid">
          <div class="box" style="display:flex;flex-direction:column;gap:6px;">
            <h3>1. Always Log What You Find</h3>
            <p class="xs muted">Whenever Gemini, Claude, or any subagent discovers a bug, continuity error, missing asset, balance issue, or meaningful polish opportunity while working, log it immediately into <code>docs/kanban/board.json</code> via <code>kanban.py add</code> (in the same commit!).</p>
          </div>
          <div class="box" style="display:flex;flex-direction:column;gap:6px;">
            <h3>2. Proactive Improvement Bar (Anti-Bloat Gate)</h3>
            <p class="xs muted">Agents actively look for concrete improvements, gated by 3 rules: <strong>(a) Evidence-backed</strong> in real files/frames/runs, <strong>(b) Deduplicated</strong> via <code>kanban.py search</code> first, <strong>(c) Honestly tagged</strong> (<code>--kind improvement</code>, <code>P2/P3</code>; max 3 unsolicited improvement cards per milestone unless auditing).</p>
          </div>
          <div class="box" style="display:flex;flex-direction:column;gap:6px;">
            <h3>3. Zero HTML Drift</h3>
            <p class="xs muted">Never edit <code>index.html</code> or <code>BOARD.md</code> by hand. Every CLI mutation automatically rebuilds both files, and <code>kanban.py check</code> verifies schema, canon hygiene, and byte-exact sync.</p>
          </div>
        </div>
        <div style="display:flex;flex-direction:column;gap:6px;">
          <h3 class="xs muted" style="text-transform:uppercase;">One-Line CLI Commands (Gemini &amp; Claude)</h3>
          <pre class="cli-box"># 1. Check for duplicates first
python3 -I docs/kanban/kanban.py search "Celestine"

# 2. Add a newly discovered task, bug, or improvement (auto-rebuilds index.html + BOARD.md)
python3 -I docs/kanban/kanban.py add \
  --title "Short actionable title" \
  --agent claude --col next --prio P2 --cat "Code & Harness" \
  --kind improvement --by claude \
  --summary "What was found and why it improves the game." \
  --ref "path/to/file.rb:42"

# 3. Move status or archive when pushed
python3 -I docs/kanban/kanban.py move PF-11 active
python3 -I docs/kanban/kanban.py done PF-11 --commit abc12345 --note "Verified & pushed"

# 4. Validate zero drift before pushing
python3 -I docs/kanban/kanban.py check</pre>
        </div>
      </section>`;
    }

    function openModal(id) {
      const it = ITEMS.find(x => x.id === id);
      if (!it) return;
      state.modalId = id;
      const ag = AGENTS[it.agent];
      document.getElementById('m-badges').innerHTML = `
        <span class="badge mono" style="background:var(--content);border:1px solid var(--border);">${esc(it.id)}</span>
        <span class="badge ag-${esc(it.agent)}">${esc(ag.label)}</span>
        <span class="badge k-${esc(it.kind)}">${esc(it.kind)}</span>
        <span class="badge p-${esc(it.prio)}">${esc(it.prio)}</span>
        <span class="badge k-task">${esc(it.cat)}</span>`;
      document.getElementById('m-title').textContent = it.title;
      document.getElementById('m-summary').textContent = it.summary;
      document.getElementById('m-owner').textContent = `${ag.label} — ${it.handoff}`;
      document.getElementById('m-disc').textContent = `Discovered by ${it.discovered_by} · Added ${it.added_date}`;

      const sel = document.getElementById('m-col');
      const cur = effCol(it);
      sel.innerHTML = COLUMNS.map(c => `<option value="${c.id}" ${c.id===cur?'selected':''}>${esc(c.title)}</option>`).join('');
      document.getElementById('m-details').innerHTML = (it.details || []).map(d => `<p>• ${esc(d)}</p>`).join('');

      const bb = document.getElementById('m-blocker-box');
      if (it.blocker) { bb.classList.remove('hidden'); document.getElementById('m-blocker').textContent = it.blocker; }
      else { bb.classList.add('hidden'); }

      document.getElementById('m-refs').innerHTML = (it.refs || []).map(r => `<code class="ref-pill">${esc(r)}</code>`).join('');
      document.getElementById('modal-bg').classList.add('open');
    }

    function closeModal() {
      state.modalId = null;
      document.getElementById('modal-bg').classList.remove('open');
    }

    function render() {
      document.querySelectorAll('.view-tab').forEach(b => b.classList.toggle('active', b.dataset.view === state.view));
      const filterable = state.view === 'kanban' || state.view === 'agents';
      document.getElementById('filter-panel').classList.toggle('hidden', !filterable);
      ['kanban', 'agents', 'done', 'stale', 'intake'].forEach(v => {
        document.getElementById('view-' + v).classList.toggle('hidden', state.view !== v);
      });
      const hasF = state.agent !== 'ALL' || state.kind !== 'ALL' || state.prio !== 'ALL' || state.cat !== 'ALL' || state.search.trim() !== '';
      document.getElementById('btn-clear').classList.toggle('hidden', !hasF);
      document.getElementById('btn-reset').classList.toggle('hidden', Object.keys(overrides).length === 0);

      renderMeta();
      renderKPIs();
      renderChips();
      if (state.view === 'kanban') renderKanban();
      else if (state.view === 'agents') renderByAgent();
      else if (state.view === 'done') renderDone();
      else if (state.view === 'stale') renderStale();
      else renderIntake();
    }

    document.querySelectorAll('.view-tab').forEach(b => b.addEventListener('click', () => { state.view = b.dataset.view; render(); }));
    document.getElementById('search-input').addEventListener('input', e => { state.search = e.target.value; render(); });
    document.getElementById('f-agent').addEventListener('change', e => { state.agent = e.target.value; render(); });
    document.getElementById('f-kind').addEventListener('change', e => { state.kind = e.target.value; render(); });
    document.getElementById('f-prio').addEventListener('change', e => { state.prio = e.target.value; render(); });
    document.getElementById('f-cat').addEventListener('change', e => { state.cat = e.target.value; render(); });
    document.getElementById('btn-clear').addEventListener('click', () => {
      state.search = ''; state.agent = 'ALL'; state.kind = 'ALL'; state.prio = 'ALL'; state.cat = 'ALL';
      ['search-input'].forEach(id => document.getElementById(id).value = '');
      ['f-agent','f-kind','f-prio','f-cat'].forEach(id => document.getElementById(id).value = 'ALL');
      render();
    });
    document.getElementById('btn-theme').addEventListener('click', () => {
      const next = document.documentElement.getAttribute('data-theme') === 'light' ? 'dark' : 'light';
      document.documentElement.setAttribute('data-theme', next);
      try { localStorage.setItem(STORE_THEME, next); } catch (_) {}
    });
    document.getElementById('btn-reset').addEventListener('click', () => { overrides = {}; saveMoves(); render(); toast('Reset local column moves'); });
    document.getElementById('m-close').addEventListener('click', closeModal);
    document.getElementById('modal-bg').addEventListener('click', e => { if (e.target.id === 'modal-bg') closeModal(); });
    document.addEventListener('keydown', e => { if (e.key === 'Escape' && state.modalId) closeModal(); });
    document.getElementById('m-col').addEventListener('change', e => {
      if (!state.modalId) return;
      const it = ITEMS.find(x => x.id === state.modalId);
      if (it.col === e.target.value) delete overrides[it.id]; else overrides[it.id] = e.target.value;
      saveMoves(); render(); toast(`Moved ${it.id} locally`);
    });
    document.getElementById('btn-export').addEventListener('click', () => {
      const filtered = ITEMS.filter(matches);
      const out = [`# Pokémon Prismfall Kanban Export (${META.base_commit})`, ''];
      COLUMNS.forEach(c => {
        const list = filtered.filter(i => effCol(i) === c.id);
        if (!list.length) return;
        out.push(`## ${c.title} (${list.length})`);
        list.forEach(i => out.push(`- [${i.prio} · ${i.kind}] ${i.id} (${AGENTS[i.agent].short}): ${i.title} — ${(i.refs||[])[0]||''}`));
        out.push('');
      });
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(out.join('\n')).then(() => toast('Copied Markdown export!'));
      } else { toast('Clipboard unavailable'); }
    });

    render();
  </script>
</body>
</html>
"""


def render_html(data: dict) -> str:
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    return HTML_TEMPLATE.replace("__BOARD_JSON__", payload)


def build_outputs(data: dict) -> None:
    BOARD_HTML.write_text(render_html(data), encoding="utf-8")
    BOARD_MD.write_text(render_markdown(data), encoding="utf-8")


def validate_board(data: dict, check_sync: bool = True) -> list[str]:
    errors: list[str] = []
    if not isinstance(data, dict):
        return ["board.json root must be a JSON object"]
    for k in ("meta", "columns", "agents", "items"):
        if k not in data:
            errors.append(f"Missing top-level key: {k}")
    if errors:
        return errors

    col_ids = {c["id"] for c in data["columns"] if isinstance(c, dict) and "id" in c}
    agent_ids = set(data["agents"].keys())

    seen_ids: set[str] = set()
    max_num = 0
    for idx, it in enumerate(data["items"]):
        iid = it.get("id", f"<row {idx}>")
        for req in ("id", "col", "agent", "handoff", "prio", "cat", "kind", "discovered_by", "added_date", "title", "summary"):
            if not it.get(req):
                errors.append(f"{iid}: missing required field '{req}'")
        if iid in seen_ids:
            errors.append(f"Duplicate item id: {iid}")
        seen_ids.add(iid)
        m = re.match(r"^PF-(\d+)$", str(iid))
        if m:
            max_num = max(max_num, int(m.group(1)))
        if it.get("col") not in col_ids:
            errors.append(f"{iid}: invalid col '{it.get('col')}'")
        if it.get("agent") not in agent_ids:
            errors.append(f"{iid}: invalid agent '{it.get('agent')}'")
        if it.get("prio") not in VALID_PRIOS:
            errors.append(f"{iid}: invalid prio '{it.get('prio')}'")
        if it.get("kind") not in VALID_KINDS:
            errors.append(f"{iid}: invalid kind '{it.get('kind')}'")
        if it.get("cat") not in VALID_CATS:
            errors.append(f"{iid}: invalid cat '{it.get('cat')}'")
        if it.get("discovered_by") not in VALID_DISCOVERERS:
            errors.append(f"{iid}: invalid discovered_by '{it.get('discovered_by')}'")

        # Rev 2.1 canon guard: forbid pre-reboot names unless item explicitly describes scrubbing/retiring them
        blob = " ".join(
            [str(it.get("title", "")), str(it.get("summary", ""))]
            + [str(d) for d in it.get("details", [])]
        )
        hit = PRE_REBOOT_RE.search(blob)
        if hit and not SCRUB_CONTEXT_RE.search(blob):
            errors.append(
                f"{iid}: pre-reboot token '{hit.group(1)}' found without explicit scrub/removal context"
            )

    next_id = data["meta"].get("next_id", 0)
    if not isinstance(next_id, int) or next_id <= max_num:
        errors.append(f"meta.next_id ({next_id}) must be > highest PF-NN ({max_num})")

    if check_sync:
        expected_html = render_html(data)
        expected_md = render_markdown(data)
        if not BOARD_HTML.exists() or BOARD_HTML.read_text(encoding="utf-8") != expected_html:
            errors.append("docs/kanban/index.html is out of sync with board.json (run: python3 -I docs/kanban/kanban.py build)")
        if not BOARD_MD.exists() or BOARD_MD.read_text(encoding="utf-8") != expected_md:
            errors.append("docs/kanban/BOARD.md is out of sync with board.json (run: python3 -I docs/kanban/kanban.py build)")

    return errors


def cmd_list(args: argparse.Namespace) -> int:
    data = load_board()
    items = data["items"]
    if args.agent:
        if args.agent == "gemini-all":
            items = [i for i in items if i["agent"].startswith("gemini-")]
        else:
            items = [i for i in items if i["agent"] == args.agent]
    if args.col:
        items = [i for i in items if i["col"] == args.col]
    if args.kind:
        items = [i for i in items if i["kind"] == args.kind]
    if args.prio:
        items = [i for i in items if i["prio"] == args.prio]
    for it in items:
        print(f"{it['id']}  [{it['col']:<7}] [{it['prio']} {it['kind']:<11}] ({it['agent']:<12})  {it['title']}")
    print(f"Total: {len(items)} item(s)")
    return 0


def cmd_search(args: argparse.Namespace) -> int:
    data = load_board()
    q = args.query.lower()
    hits = []
    for it in data["items"]:
        blob = " ".join(
            [it["id"], it["title"], it["summary"], it["agent"], it["cat"], it["kind"]]
            + it.get("details", [])
            + it.get("refs", [])
        ).lower()
        if q in blob:
            hits.append(it)
    for it in hits:
        print(f"{it['id']}  [{it['col']:<7}] [{it['prio']} {it['kind']:<11}] ({it['agent']:<12})  {it['title']}")
    print(f"Matches: {len(hits)}")
    return 0


def cmd_add(args: argparse.Namespace) -> int:
    data = load_board()
    norm_title = re.sub(r"\W+", " ", args.title.lower()).strip()
    for it in data["items"]:
        if re.sub(r"\W+", " ", it["title"].lower()).strip() == norm_title:
            print(f"ERROR: duplicate title already exists as {it['id']}: {it['title']}", file=sys.stderr)
            return 1

    nid = int(data["meta"]["next_id"])
    new_id = f"PF-{nid:02d}"
    item = {
        "id": new_id,
        "col": args.col,
        "agent": args.agent,
        "handoff": args.handoff or f"{data['agents'][args.agent]['label']} owns execution",
        "prio": args.prio,
        "cat": args.cat,
        "kind": args.kind,
        "discovered_by": args.by,
        "added_date": today_iso(),
        "title": args.title.strip(),
        "summary": args.summary.strip(),
        "details": [d.strip() for d in (args.detail or []) if d.strip()] or [args.summary.strip()],
        "refs": [r.strip() for r in (args.ref or []) if r.strip()],
    }
    if args.blocker:
        item["blocker"] = args.blocker.strip()

    data["items"].append(item)
    data["meta"]["next_id"] = nid + 1
    data["meta"]["updated_at"] = utc_now_iso()
    data["meta"]["base_commit"] = current_head_short()

    errs = validate_board(data, check_sync=False)
    if errs:
        for e in errs:
            print(f"VALIDATION ERROR: {e}", file=sys.stderr)
        return 1

    save_board(data)
    build_outputs(data)
    print(f"Added {new_id} [{item['col']} · {item['prio']} · {item['kind']}] ({item['agent']}): {item['title']}")
    return 0


def cmd_move(args: argparse.Namespace) -> int:
    data = load_board()
    target = next((i for i in data["items"] if i["id"] == args.id), None)
    if not target:
        print(f"ERROR: unknown item id {args.id}", file=sys.stderr)
        return 1
    target["col"] = args.col
    if args.agent:
        target["agent"] = args.agent
    if args.blocker is not None:
        if args.blocker == "":
            target.pop("blocker", None)
        else:
            target["blocker"] = args.blocker
    if args.note:
        target.setdefault("details", []).append(f"[{today_iso()}] {args.note.strip()}")
    data["meta"]["updated_at"] = utc_now_iso()
    data["meta"]["base_commit"] = current_head_short()

    errs = validate_board(data, check_sync=False)
    if errs:
        for e in errs:
            print(f"VALIDATION ERROR: {e}", file=sys.stderr)
        return 1

    save_board(data)
    build_outputs(data)
    print(f"Updated {args.id} -> col={target['col']}, agent={target['agent']}")
    return 0


def cmd_done(args: argparse.Namespace) -> int:
    data = load_board()
    idx = next((n for n, i in enumerate(data["items"]) if i["id"] == args.id), None)
    if idx is None:
        print(f"ERROR: unknown active item id {args.id}", file=sys.stderr)
        return 1
    it = data["items"].pop(idx)
    data.setdefault("done", []).insert(
        0,
        {
            "id": it["id"],
            "agent": it["agent"],
            "cat": it["cat"],
            "kind": it["kind"],
            "completed_date": today_iso(),
            "commit": args.commit or current_head_short(),
            "title": it["title"],
            "note": (args.note or it["summary"]).strip(),
        },
    )
    data["meta"]["updated_at"] = utc_now_iso()
    data["meta"]["base_commit"] = current_head_short()
    save_board(data)
    build_outputs(data)
    print(f"Archived {it['id']} to done ({args.commit or current_head_short()}): {it['title']}")
    return 0


def cmd_build(_args: argparse.Namespace) -> int:
    data = load_board()
    errs = validate_board(data, check_sync=False)
    if errs:
        for e in errs:
            print(f"VALIDATION ERROR: {e}", file=sys.stderr)
        return 1
    build_outputs(data)
    print(
        f"Built docs/kanban/index.html & docs/kanban/BOARD.md "
        f"({len(data['items'])} active, {len(data.get('done', []))} done, "
        f"{len(data.get('stale_todo_audit', []))} stale audited)"
    )
    return 0


def cmd_check(_args: argparse.Namespace) -> int:
    data = load_board()
    errs = validate_board(data, check_sync=True)
    if errs:
        for e in errs:
            print(f"FAIL: {e}", file=sys.stderr)
        return 1
    print(
        f"kanban_board: OK ({len(data['items'])} active items, "
        f"{len(data.get('done', []))} done, {len(data.get('stale_todo_audit', []))} stale audited, "
        f"index.html & BOARD.md in sync)"
    )
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description="Pokémon Prismfall Living Kanban CLI")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p_list = sub.add_parser("list", help="List active board items")
    p_list.add_argument("--agent")
    p_list.add_argument("--col")
    p_list.add_argument("--kind", choices=VALID_KINDS)
    p_list.add_argument("--prio", choices=VALID_PRIOS)
    p_list.set_defaults(fn=cmd_list)

    p_search = sub.add_parser("search", help="Search items before adding to avoid duplicates")
    p_search.add_argument("query")
    p_search.set_defaults(fn=cmd_search)

    p_add = sub.add_parser("add", help="Add a newly discovered task/bug/improvement/decision")
    p_add.add_argument("--title", required=True)
    p_add.add_argument("--agent", required=True)
    p_add.add_argument("--col", required=True)
    p_add.add_argument("--prio", required=True, choices=VALID_PRIOS)
    p_add.add_argument("--cat", required=True, choices=VALID_CATS)
    p_add.add_argument("--kind", required=True, choices=VALID_KINDS)
    p_add.add_argument("--by", required=True, choices=VALID_DISCOVERERS)
    p_add.add_argument("--summary", required=True)
    p_add.add_argument("--handoff", default="")
    p_add.add_argument("--detail", action="append")
    p_add.add_argument("--ref", action="append")
    p_add.add_argument("--blocker", default="")
    p_add.set_defaults(fn=cmd_add)

    p_move = sub.add_parser("move", help="Move a card to a different column or agent")
    p_move.add_argument("id")
    p_move.add_argument("col")
    p_move.add_argument("--agent")
    p_move.add_argument("--blocker")
    p_move.add_argument("--note")
    p_move.set_defaults(fn=cmd_move)

    p_done = sub.add_parser("done", help="Archive a completed card with commit SHA")
    p_done.add_argument("id")
    p_done.add_argument("--commit", default="")
    p_done.add_argument("--note", default="")
    p_done.set_defaults(fn=cmd_done)

    p_build = sub.add_parser("build", help="Rebuild index.html and BOARD.md from board.json")
    p_build.set_defaults(fn=cmd_build)

    p_check = sub.add_parser("check", help="Validate schema, canon hygiene, and HTML/MD sync")
    p_check.set_defaults(fn=cmd_check)

    args = ap.parse_args()
    return args.fn(args)


if __name__ == "__main__":
    raise SystemExit(main())
