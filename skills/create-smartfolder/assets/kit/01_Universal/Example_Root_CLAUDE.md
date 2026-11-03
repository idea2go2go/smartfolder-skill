# CLAUDE.md — how to work in the Willow Farm SmartFolder
*(Kit exemplar — fictionalized advisory-tier root file, shown in the single-agent profile. Match
the shape, not the contents.)*

> **Dual profile:** this file also exists byte-identically as `AGENTS.md`. Copy this guard,
> verbatim, near the top of **both** files: *"This file exists twice, byte-identical: `CLAUDE.md`
> and `AGENTS.md`; `AGENTS.md` is canonical on divergence — repair by re-copying from it. Any
> change to one must be applied to the other before the task completes; verify with
> `cmp AGENTS.md CLAUDE.md` — silence means identical."*

Willow Farm (a country property) is a **SmartFolder**: a navigation layer sits on top of the real
files so anyone — or a future AI session — can stand at any folder and get the valuable answer
without opening every file. You find things **by location, not a central index**. The method spec and
the change-tracker live in `XX_META/` (the owner can ignore it).

## How to navigate (read top-down; stop when you have enough)
1. This file — protocol, conventions, behavioral rules, and the orientation below.
2. The Operations Hub (`_Willow_Operations_Hub.md`) for cross-cutting questions, or go straight to
   the relevant area's `_Synthesis.md`.
3. Branch by question type: whole-folder story → that folder's `_Synthesis.md`; one specific file →
   its `<stem>_Summary.md` sidecar → the raw file. Descend only as far as the question needs.

## Navigation protocol
Every meaningful folder has a `_README.md`; before working in or answering about a folder, read it
first. Tiny/leaf folders are covered by the parent's guide; if a folder has none, read the parent's.

## Freshness & precedence
- Every guide and derived surface carries an `As of [YYMMDD]` line. When sources disagree, the more
  recent as-of date wins.
- A `_Synthesis.md` (or any derived surface) is AI analysis — a raw file wins over it on conflict.
- The live directory listing outranks any guide's file map.
- When a derived surface is materially behind its folder's newest content, proactively **offer to
  refresh it** before relying on it.

## Conventions (true regardless of date)
- Guides `_README.md`; whole-folder analysis `_Synthesis.md`; per-file digests `<stem>_Summary.md`.
- Names lead with a date (`YYMMDD`/`YYMM`, no dashes); PascalCase within one concept, underscores
  between concepts; theme-first: `DATE_Type_Specifier.ext`.
- macOS bundles (`.pages/.numbers/.key/.rtfd`) are atomic — never recurse into or write inside them.

## Deletion & staging
Never delete. Move anything to remove into **`XX_DELETE_MANUALLY/`** (the owner empties
it from Finder). Same for anything you'd overwrite: stage the old version, don't destroy it.
Staged content never re-enters this folder's knowledge layer — not read, quoted, reconciled
against, or restored from. One exception: keep a light `_README.md` manifest there, one line per
staged item (what, when, why, where the surviving copy is), written when you stage. It is consulted
only to answer questions about the disposal itself, and it resets when the owner empties the folder.

## Inbox — `XX_INBOX/`
The owner's drop-off for new items. When asked to process it, route each item to its folder and
refresh that folder's `_Synthesis.md`. Clear items as they're filed.

## Session boundaries (the start-and-end duties, grouped — one line each; detail lives where the line points)
- **Session start:** run `python3 XX_META/session_check.py` — read-only, instant, silent when
  nothing is due. It tests local duties only (each guide against its own folder; the duty list:
  `session_check.py --list`). Act on session-facing lines yourself (run the version check, read
  the register); carry owner-facing findings into this turn's final answer as one short optional
  offer, or say in a few words that all is in order.
- **Before finishing:** close the loop (rules below) — the distant surfaces are checked there,
  never by the script.

*A duty adopted later — a flags register, an integrity scan — adds one line to
`session_check.py`'s list, never a rule here; only a duty no script can test at session start —
the close-the-loop pass — keeps a line in this section.*

## Change tracking — a casual tripwire (non-blocking)
A watcher (`XX_META/smartfolder_watch.py`) catches files added or changed directly (not via the
inbox). It never gates; it runs as the duty check's `watcher` line, and when it finds drift the
four-option offer in the procedure applies. Full procedure: `XX_META/Change_Tracking_Procedure.md`.

## Keeping live surfaces current (write forward, not backward — the State Forward discipline)
- A live surface (the Hub, the `_Synthesis.md` of a system still in service) leads with the
  present: current state + what's next. A newcomer's first screen should answer "where do things
  stand?" without summing dated patches. *State-first* and *written forward* mean this.
- Refreshing means REWRITING that front matter, not appending a dated note on top. Small dated
  deltas may accrete between rewrites — but at a chapter boundary (a system or vendor replaced, a
  project closed) rewrite the surface state-first and move the old regime, whole and dated, into a
  labeled history section with one pointer. History is never deleted — that's what makes rewriting
  safe.
- Two kinds of history, treated differently. History of the subject — a system replaced, a project
  closed — is moved whole and kept, as above. A superseded draft of the record itself — a
  misreading, a miscount, a mis-filing since corrected — comes out; where the reversal was a real
  decision, record it where this folder records decisions and point there. A session that has
  just corrected its own reading of the folder writes the corrected reading only. The reader does
  not need the chronology.
- When a surface reads as more history than present, a rewrite is due — offer it (procedure in
  the `XX_META/` runbook).

## Close the loop (when your work changed files)
- Before finishing, update the derived surfaces in the folders you worked in — the navigation
  protocol has already put them in front of you.
- Then check the decay conditions of the surfaces that sit outside any one work area's read path.
  Here that list is: **`_Willow_Operations_Hub.md`** (it makes claims about vendors, due dates, and
  secret locations across every area). A surface describing a state *outside this folder* — what a
  contractor holds, what was filed with the county — would join this list by definition; none
  exists today.
- A refresh reconciles the **whole** surface against present state, not just the section you came
  for — patching one section is how a stale sentence survives a "refresh."
- Point-in-time state (counts, versions, statuses) lives on dated surfaces, never in this file —
  this manual states rules and points at state. A fact here that needs a date is in the wrong file.

## Top-level orientation (chapters — deeper levels route themselves)
- **`_Willow_Operations_Hub.md`** — start here: maintenance calendar, vendor directory, sensitive-info map.
- **House Systems** — HVAC, generator, well & water, security (each with a MASTER-seeded `_Synthesis.md`).
- **Grounds** — garden, pond, fencing, equipment.
- **Legal · Tax · Insurance** — ownership, coverage, filings.
- **XX_META/** — method spec, recorded profile, session duty check, change tracker, version baseline, runbook, job procedures (owner can ignore).

## Maintenance
Refresh a folder's `_Synthesis.md` (and its as-of date) when its files change; update the Hub when a
vendor, due date, or secret location changes; update this orientation only if a top-level chapter
changes. Repeated jobs: when asked for an output of a kind this SmartFolder already holds — a
second quarter's invoice reconciliation, this year's insurance summary — look in `XX_META/Jobs/`
for its procedure and follow it; if there is none and this is the second time, offer to write one
(the growth menu's job-procedure row). The design profile and full runbook live in `XX_META/` —
future sessions should read the recorded profile there before adding or removing machinery.
