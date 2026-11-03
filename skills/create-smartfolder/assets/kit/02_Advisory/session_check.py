#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Paul Hess (paul@hess.club)
# Part of the SmartFolder Skill kit. Released under the MIT License;
# full text in the LICENSE file at the kit root. Questions: paul@hess.club.
"""
session_check.py - read-only session duty check for THIS SmartFolder (the lightest advisory rung).

Self-contained: it lives in <Root>/XX_META/ beside the watcher and checks the folder it sits
inside. Run it at every session start. It evaluates the duties in DUTIES below, each on its own
cadence, prints one line per duty that fired, then one cost line. When nothing is due the cost
line is the whole report. It writes nothing but its own state: XX_META/_session_check/state.json
(run count, runs since the last audit, and per duty the last firing, the fired count, and the
streak of consecutive firings).

Three verbs (no folder argument - it checks its own parent folder):
  check        the default when no verb is given. Exit 0 when nothing is due, 1 when something is.
  --list       print the duty list, computed from DUTIES and kept nowhere else.
  audited      record that the duty audit has been done; resets the audit window.

Two kinds of line in DUTIES, one list: a line whose name is a built-in (inbox, guides, paths,
twins, version, locks, watcher) runs that check and fires only when its condition holds; a line
with any other name is a reminder, printed whenever its cadence says it is due. That is how a
folder adds a weekly review or a dated one-off without touching code.

What the owner hears is the session's business, and it is short: when something is due, the
`owner:` line below is one optional offer, pre-shortened (one to three guides behind are named;
four or more are a count) - carry it into the final answer, or say in a few words that all is in
order. Session-facing lines (version, the watcher's instruction to run, and any reminder whose
text begins "session:") are for the session to act on itself, never a nag to the owner.

Local, never distant: the guides duty tests each guide against the files beside it, in its own
folder. A surface that makes claims about material not beside it - a hub, a status board, a
baseline describing what is published - is not tested here; the close-the-loop pass checks its
decay condition at session end. `--list` ends by saying so.

Python 3.9. The folder names below are this folder's conventions; adapt them, and DUTIES, before
first use. See this folder's CLAUDE.md "Session boundaries".
"""

import datetime
import hashlib
import json
import os
import re
import subprocess
import sys
import time
from pathlib import Path
from urllib.parse import unquote

# --- Duties: this folder's own list. One line each: name, cadence, what fires, where the
# procedure lives. Cadence: "session" | "daily" | "weekly" | "weekly:sun" | "monthly" | "3d"
# (every N days) | "YYMMDD" (a dated one-off, due on or after that date, retired by removing its
# line). Universal duties ship enabled and know when they do not apply (no inbox, no manifest, no
# AGENTS.md -> that duty is skipped, not failed). A folder adds its own below them: a line with
# a built-in name runs that check; any other name is a reminder, printed when due. A reminder
# whose text begins "session:" is for the session to act on itself (read the register, run the
# scan) and never reaches the owner line; any other reminder is offered to the owner.
# Every line costs a check at every session start -- say so in the sentence that offers it.
# `--list` prints this list; every AUDIT_EVERY runs, the report asks for a review.
DUTIES = [
    ("inbox",   "session", "items waiting in the inbox",                                       "CLAUDE.md § Inbox"),
    ("guides",  "session", "a guide or synthesis dated before the newest file beside it (local: the guide against its own folder)", "RUNBOOK.md § Refreshing a guide"),
    ("paths",   "weekly",  "a file path named in a guide or root file that no longer exists",  "RUNBOOK.md § Refreshing a guide"),
    ("twins",   "session", "CLAUDE.md and AGENTS.md differ (dual profile)",                     "CLAUDE.md, the dual-profile guard"),
    ("version", "session", "the monthly version check not yet stamped this month (session-facing)", "VERSION_BASELINE.md"),
    ("locks",   "session", "lock files (~$..., .~lock...#) more than a day old (possibly stale)", "possibly stale, not proof: if the document is yours, close it and stage the lock file (never delete); in a shared folder, ask first, it may be a colleague's"),
    ("watcher", "daily",   "smartfolder_watch.py check --daily, where a manifest exists",        "Change_Tracking_Procedure.md"),
    # Folder-added examples -- a weekly reminder; the composed-but-not-yet-sent flag (every three
    # days, ending with its exit phrase; the growth menu's Invent freely paragraph says when to add
    # one); and a session-facing reminder, the shape a flags register's reading takes:
    # ("calendar", "weekly:sun", "the Operations Hub's maintenance calendar not yet reviewed this week", "RUNBOOK.md § Weekly review"),
    # ("feedback-email", "3d", "feedback email composed [261220], not yet sent: XX_META/261220_Draft_FeedbackEmail.md (say sent, or drop it)", "GROWTH_MENU.md § Invent freely"),
    # ("session-flags", "session", "session: read SESSION_FLAGS.md and deliver per its rules, in the final answer", "SESSION_FLAGS.md"),
]
AUDIT_EVERY = 20

# --- This folder's conventions (adapt before first use) ---------------------------------------
META_DIR    = Path(__file__).resolve().parent          # <Root>/XX_META
ROOT        = META_DIR.parent                          # <Root>
INBOX_DIR   = "XX_INBOX"                               # read by the inbox duty; never scanned for guides
STAGING_DIR = "XX_DELETE_MANUALLY"                     # never read
KIT_DIR     = "Kit"                                    # the retained kit: never scanned
PRUNE_DIRS  = {META_DIR.name, INBOX_DIR, STAGING_DIR, KIT_DIR, "_backups", "_manifests", "_data", ".git"}
BUNDLE_EXTS = {".pages", ".numbers", ".key", ".rtfd", ".webarchive", ".oo3", ".ooutline", ".goodnotes", ".more"}
GUIDE_NAMES = ("_README.md", "_Synthesis.md")          # the guides duty's file classes
ROOT_TWINS  = ("CLAUDE.md", "AGENTS.md")
BASELINE    = META_DIR / "VERSION_BASELINE.md"         # the version duty reads its "Last checked: YYYY-MM"
WATCHER     = META_DIR / "smartfolder_watch.py"
MANIFEST    = META_DIR / "_manifests" / "manifest.tsv"
WATCHER_STAMP = MANIFEST.parent / "last_check"          # the watcher writes today's date here when a check completes
STATE_DIR   = META_DIR / "_session_check"              # the only write destination
STATE       = STATE_DIR / "state.json"
LOCK_MAX_AGE_DAYS = 1

BUILTINS = ("inbox", "guides", "paths", "twins", "version", "locks", "watcher")
OWNER_FACING = ("inbox", "guides", "paths", "twins", "locks", "watcher")   # version is session-facing
VERBS = ("check", "--list", "audited")
SESSION_PREFIX = "session:"                    # a reminder whose text begins so is session-facing
INCOMPLETE = "incomplete"                      # a duty's note when its check could not complete: not evaluated, retried next session
WEEKDAYS = {"mon": 0, "tue": 1, "wed": 2, "thu": 3, "fri": 4, "sat": 5, "sun": 6}
ASOF_RE = re.compile(r"As of \[?(\d{6})\]?")
LINK_RE = re.compile(r"\]\(<?([^)>\s][^)>]*)>?\)")
BACKTICK_RE = re.compile(r"`([^`\n]+)`")
PLACEHOLDER = ("<", ">", "…", "*", "YYMMDD", "{", "}", "...")
SPECIES = {"_README.md", "_Synthesis.md", "_Summary.md", "CLAUDE.md", "AGENTS.md"}


# --- helpers ----------------------------------------------------------------------------------

def is_cruft(name):
    n = name.rstrip("\r\n")
    return (n in (".DS_Store", "Icon", "desktop.ini", "Thumbs.db") or name.startswith(".")
            or name.startswith("~$") or name.endswith(".tmp"))


def is_derived(name):
    return (name in ROOT_TWINS or name.endswith("_Summary.md")
            or (name.startswith("_") and name.endswith(".md")))


def is_lock(name):
    return name.startswith("~$") or (name.startswith(".~lock.") and name.endswith("#"))


def is_session_facing(name, what):
    """Session-facing lines never reach the owner: the version built-in, and any reminder whose
    text begins "session:" (the session acts on it itself)."""
    if name in BUILTINS:
        return name not in OWNER_FACING
    return what.lstrip().lower().startswith(SESSION_PREFIX)


def cadence_label(cadence):
    m = re.fullmatch(r"(\d+)d", cadence)
    return f"every {m.group(1)} days" if m else cadence


def yymmdd(s):
    yy, mm, dd = int(s[0:2]), int(s[2:4]), int(s[4:6])
    return datetime.date((1900 if yy >= 90 else 2000) + yy, mm, dd)


def mtime_date(path):
    return datetime.date.fromtimestamp(path.stat().st_mtime)


def newest_in_bundle(path):
    newest = 0.0
    for dp, _dn, fns in os.walk(path):
        for fn in fns:
            try:
                newest = max(newest, os.stat(os.path.join(dp, fn)).st_mtime)
            except OSError:
                pass
    return datetime.date.fromtimestamp(newest) if newest else mtime_date(path)


def rel(path):
    return path.relative_to(ROOT).as_posix()


def walk():
    """One pass over the folder: per directory the guides and the newest content date; every
    lock file; every filename (for bare-name path claims). Excluded folders are never entered."""
    dirs = {}        # Path -> {"guides": [Path], "newest": (date, name) or None}
    locks = []
    names = set()
    for dp, dn, fns in os.walk(ROOT):
        here = Path(dp)
        dn[:] = [d for d in dn if d not in PRUNE_DIRS and not d.startswith(".")]
        bundles = [d for d in dn if os.path.splitext(d)[1].lower() in BUNDLE_EXTS]
        dn[:] = [d for d in dn if d not in bundles]
        guides, newest = [], None
        for b in bundles:
            names.add(b)
            d = newest_in_bundle(here / b)
            if newest is None or d > newest[0]:
                newest = (d, b)
        for fn in fns:
            names.add(fn)
            p = here / fn
            if is_lock(fn):
                locks.append(p)
                continue
            if is_cruft(fn):
                continue
            if fn in GUIDE_NAMES:
                guides.append(p)
                continue
            if is_derived(fn):
                continue
            try:
                d = mtime_date(p)
            except OSError:
                continue
            if newest is None or d > newest[0]:
                newest = (d, fn)
        dirs[here] = {"guides": guides, "newest": newest}
    return dirs, locks, names


# --- state ------------------------------------------------------------------------------------

def load_state():
    try:
        return json.loads(STATE.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {"runs": 0, "runs_since_audit": 0, "last_run": None, "last_audit": None, "duties": {}}


def save_state(state):
    STATE_DIR.mkdir(parents=True, exist_ok=True)
    STATE.write_text(json.dumps(state, indent=1, sort_keys=True) + "\n", encoding="utf-8")


def parse_iso(s):
    return datetime.date.fromisoformat(s) if s else None


def is_due(cadence, last_evaluated, today):
    """Does this line get evaluated in this run? A built-in then fires only if its condition
    holds; a reminder fires whenever it is evaluated."""
    if cadence == "session":
        return True
    if cadence == "daily":
        return last_evaluated != today
    if cadence == "weekly":
        return last_evaluated is None or (today - last_evaluated).days >= 7
    if cadence.startswith("weekly:") and cadence[7:] in WEEKDAYS:
        anchor = today - datetime.timedelta(days=(today.weekday() - WEEKDAYS[cadence[7:]]) % 7)
        return last_evaluated is None or last_evaluated < anchor
    if cadence == "monthly":
        return last_evaluated is None or (last_evaluated.year, last_evaluated.month) != (today.year, today.month)
    m = re.fullmatch(r"(\d+)d", cadence)
    if m and int(m.group(1)) > 0:              # every N days: due at once, then after N or more days
        return last_evaluated is None or (today - last_evaluated).days >= int(m.group(1))
    if re.fullmatch(r"\d{6}", cadence):
        try:
            return today >= yymmdd(cadence)
        except ValueError:
            return None
    return None


# --- the built-in duties: each returns (items, note) -- items are the finding's parts -----------

def duty_inbox():
    inbox = ROOT / INBOX_DIR
    if not inbox.is_dir():
        return None, "skipped: no inbox"
    items = sorted(p.name for p in inbox.iterdir()
                   if not is_cruft(p.name) and p.name not in GUIDE_NAMES and not p.name.startswith("_"))
    return items, None


def duty_guides(dirs):
    behind, total = [], 0
    for folder, info in dirs.items():
        for g in info["guides"]:
            total += 1
            try:
                head = "".join(g.open(encoding="utf-8", errors="replace").readlines()[:40])
            except OSError:
                continue
            m = ASOF_RE.search(head)
            if not m:
                continue
            try:
                asof = yymmdd(m.group(1))
            except ValueError:
                continue
            newest = info["newest"]
            if newest and newest[0] > asof:
                behind.append((rel(g), asof, newest[0], newest[1]))
    return sorted(behind), total                   # by path: the report and the owner line read the same every run


def path_claim(token, linked):
    """The token as a path claim, or None. Read tolerantly: a link target is URL-decoded and its
    fragment dropped; a backslash is read as a slash (a PC-written reference resolves here); a token
    with a scheme (://, mailto:) or a placeholder is never a claim; a backticked token in which any
    word begins with `-` and is longer than a bare dash is a command line, never a claim (`python3
    XX_META/session_check.py --list`; the ` - ` separator in `Missing - Final.md` is not an
    argument, and a link's hyphens are part of its name, so neither guard touches a link target);
    a token with a slash is a claim when its last segment has a stem and an extension, spaces
    allowed (`House Systems/Report.md` is one; `check --daily` is not; `.pages/.numbers` is
    extension notation, not a file). A link names a definite target: any bare name is a claim,
    spaces allowed, species names included. A backticked bare name is a claim only when it ends in
    .md with no space, and the kit's species names are vocabulary there, not pointers."""
    t = token.strip()
    if linked:
        t = unquote(t.split("#", 1)[0]).strip()
    t = t.replace("\\", "/")
    if not t or "://" in t or t.startswith(("mailto:", "#")) or any(ch in t for ch in PLACEHOLDER):
        return None
    if not linked and any(w.startswith("-") and len(w) > 1 for w in t.split()):
        return None                                # a command line with arguments, not a file claim
    if t.endswith("/"):
        return None                                # a folder named as a place, not a file claim
    stem, ext = os.path.splitext(t.rsplit("/", 1)[-1])
    if not stem or not ext:
        return None                                # no extension, or extension notation (.pages)
    if not linked:
        if t in SPECIES:
            return None                            # the kit's species vocabulary, not a pointer
        if "/" not in t and (" " in t or not t.endswith(".md")):
            return None
    return t


def resolves(claim, guide, names, linked):
    """Does the claim name something that exists? A link target resolves against the guide's
    folder and the root only, as written (spaces allowed, no species waiver, no other folder's
    same-named file). A backticked mention is read tolerantly: a bare name against the guide's
    folder, the root, the meta folder, and every filename seen; a path against the guide's folder
    and the root, whole, or by any space-separated word that contains a slash, so a command line
    (`python3 XX_META/session_check.py check`) resolves by its path word."""
    def here(t):
        return (guide.parent / t).exists() or (ROOT / t).exists()
    if linked:
        return here(claim)
    if "/" not in claim:
        return claim in names or here(claim) or (META_DIR / claim).exists()
    return here(claim) or any("/" in w and here(w) for w in claim.split())


def duty_paths(dirs, names):
    files = [g for info in dirs.values() for g in info["guides"]]
    files += [ROOT / t for t in ROOT_TWINS if (ROOT / t).is_file()]
    missing = []
    for f in files:
        try:
            text = f.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        claims = [(path_claim(m.group(1), True), True) for m in LINK_RE.finditer(text)]
        claims += [(path_claim(m.group(1), False), False) for m in BACKTICK_RE.finditer(text)]
        for t, linked in claims:
            if t and not resolves(t, f, names, linked):
                missing.append((rel(f), t))
    return missing, None


def duty_twins():
    a, b = ROOT / ROOT_TWINS[0], ROOT / ROOT_TWINS[1]
    if not (a.is_file() and b.is_file()):
        return None, "skipped: no AGENTS.md"
    ha = hashlib.sha1(a.read_bytes()).hexdigest()
    hb = hashlib.sha1(b.read_bytes()).hexdigest()
    return ([f"{ROOT_TWINS[0]} and {ROOT_TWINS[1]} differ"] if ha != hb else []), None


def duty_version(today):
    """Session-facing. No baseline: skipped. A baseline with no readable `Last checked: YYYY-MM`
    is due every session until a delivered check stamps it (the procedure never stamps a failed
    attempt, so an unstamped baseline means no answer yet, not no duty). The note is the headline."""
    if not BASELINE.is_file():
        return None, "skipped: no VERSION_BASELINE.md"
    m = re.search(r"Last checked:\s*\**\s*(\d{4}-\d{2})", BASELINE.read_text(encoding="utf-8", errors="replace"))
    if not m:
        return ["no Last checked: YYYY-MM stamp in the file"], "no delivered check recorded yet"
    this_month = today.strftime("%Y-%m")
    return ([f"stamped {m.group(1)}, now {this_month}"] if m.group(1) != this_month else []), "the monthly version check is not yet stamped this month"


def duty_locks(locks, now):
    old = []
    for p in locks:
        try:
            age = (now - p.stat().st_mtime) / 86400.0
        except OSError:
            continue
        if age > LOCK_MAX_AGE_DAYS:
            old.append(f"{rel(p)} ({age:.0f} d)")
    return sorted(old), None


def duty_watcher(today):
    """Runs the watcher's daily check. Completion is the watcher's own signal: every completed
    check writes today's date to its last_check stamp, so the stamp decides. Stamped today: exit 0
    is clean, exit 1 is drift (relayed as one finding). Not stamped today: the watcher could not
    complete (a manifest it cannot read, a file it cannot hash, a launch or timeout error) - a
    session-facing line names the error, nothing is counted as today's check, and the next
    session retries."""
    if not MANIFEST.is_file():
        return None, "skipped: no manifest"
    if not WATCHER.is_file():
        return None, "skipped: no smartfolder_watch.py"
    try:
        p = subprocess.run([sys.executable, str(WATCHER), "check", "--daily"], cwd=str(META_DIR),
                           capture_output=True, text=True, timeout=300)
    except (OSError, subprocess.SubprocessError) as e:
        return [f"the watcher could not complete: {e}"], INCOMPLETE
    try:
        stamped = WATCHER_STAMP.read_text(encoding="utf-8").strip() == today.isoformat()
    except OSError:
        stamped = False
    out = (p.stdout + p.stderr).strip()
    if not stamped:
        err = [l for l in p.stderr.strip().splitlines() if l.strip()]
        first = err[-1] if err else (out.splitlines()[0] if out else f"exit {p.returncode}, no stamp")
        return [f"the watcher could not complete: {first}"], INCOMPLETE
    if p.returncode == 0:
        return [], None
    first = out.splitlines()[0] if out else f"watcher exit {p.returncode}"
    m = re.search(r"(\d+) finding", first)
    n = int(m.group(1)) if m else None
    return [first] + ["  " + l for l in out.splitlines()[1:] if l.strip()], n


# --- the report -------------------------------------------------------------------------------

def owner_fragment(fired):
    """One optional offer for the owner, pre-shortened: one to three guides behind are named, four
    or more are a count. Session-facing lines never reach it (the version built-in, any reminder
    whose text begins "session:"); the session keeps the full report above."""
    parts = []
    for name, items, note in fired:
        if note == INCOMPLETE or is_session_facing(name, items[0] if items else ""):
            continue
        if name == "inbox":
            parts.append(f"the inbox has {len(items)} item{'s' if len(items) != 1 else ''}")
        elif name == "guides":
            n = len(items)
            if n <= 3:
                folders = [Path(r).parent for r, _a, _d, _f in items]
                labels = []
                for p in (Path(r) for r, _a, _d, _f in items):
                    label = p.parent.as_posix() if p.parent.as_posix() != "." else "root"
                    if folders.count(p.parent) > 1:            # two guides in one folder: say which
                        label += " (guide)" if p.name == GUIDE_NAMES[0] else f" ({p.name.strip('_').rsplit('.', 1)[0].lower()})"
                    labels.append(label)
                parts.append(f"{n} guide{'s are' if n != 1 else ' is'} behind {'their folders' if n != 1 else 'its folder'} ({', '.join(labels)})")
            else:
                parts.append(f"{n} guides are behind their folders")
        elif name == "paths":
            parts.append(f"{len(items)} path{'s' if len(items) != 1 else ''} named in guides no longer exist{'s' if len(items) == 1 else ''}")
        elif name == "twins":
            parts.append("CLAUDE.md and AGENTS.md differ")
        elif name == "locks":
            parts.append(f"{len(items)} lock file{'s' if len(items) != 1 else ''} more than a day old, possibly stale")
        elif name == "watcher":
            parts.append(f"{note} file{'s' if note != 1 else ''} changed outside the inbox" if note else "the watcher reports drift")
        else:
            parts.append(items[0])
    if not parts:
        return None
    text = "; ".join(parts) if len(parts) > 2 else " and ".join(parts)
    return f"owner: {text}; catch {'those' if len(parts) > 1 else 'that'} up now?"


def do_check():
    t0 = time.perf_counter()
    today = datetime.date.today()
    now = time.time()
    state = load_state()
    state["runs"] = int(state.get("runs", 0)) + 1
    state["runs_since_audit"] = int(state.get("runs_since_audit", 0)) + 1
    state["last_run"] = today.isoformat()
    duties_state = state.setdefault("duties", {})

    dirs, locks, names = walk()
    fired, guides_total = [], 0
    for line in DUTIES:
        if len(line) != 4:
            print(f"config: a duty line needs four fields, got {line!r}"); continue
        name, cadence, what, where = line
        ds = duties_state.setdefault(name, {"last_evaluated": None, "last_fired": None, "fired": 0, "streak": 0})
        due = is_due(cadence, parse_iso(ds.get("last_evaluated")), today)
        if due is None:
            print(f"config: duty {name!r} has an unreadable cadence {cadence!r}; skipped"); continue
        if not due:
            continue
        items, note = None, None
        if name == "inbox":
            items, note = duty_inbox()
        elif name == "guides":
            items, guides_total = duty_guides(dirs)
        elif name == "paths":
            items, note = duty_paths(dirs, names)
        elif name == "twins":
            items, note = duty_twins()
        elif name == "version":
            items, note = duty_version(today)
        elif name == "locks":
            items, note = duty_locks(locks, now)
        elif name == "watcher":
            items, note = duty_watcher(today)
        else:
            items, note = [what], None            # a reminder fires whenever it is evaluated
        if note != INCOMPLETE:
            ds["last_evaluated"] = today.isoformat()   # an incomplete check is not today's evaluation
        if items is None:
            continue                               # the duty does not apply here: skipped, not failed
        if items:
            ds["fired"] = int(ds.get("fired", 0)) + 1
            ds["streak"] = int(ds.get("streak", 0)) + 1
            ds["last_fired"] = today.isoformat()
            fired.append((name, items, note))
        else:
            ds["streak"] = 0

    for name, items, note in fired:
        where = next((d[3] for d in DUTIES if d[0] == name), "")
        if name == "guides":
            body = "; ".join(f"{r} (as of {a.strftime('%y%m%d')}, newest file {d.strftime('%y%m%d')}: {fn})" for r, a, d, fn in items)
            print(f"guides: {len(items)} of {guides_total} behind their folder (local) -> {body}  [{where}]")
        elif name == "paths":
            body = "; ".join(f"{t} (in {g})" for g, t in items)
            print(f"paths: {len(items)} named and missing -> {body}  [{where}]")
        elif name == "inbox":
            print(f"inbox: {len(items)} item{'s' if len(items) != 1 else ''} waiting in {INBOX_DIR} -> {', '.join(items)}  [{where}]")
        elif name == "version":
            print(f"version: {note} ({items[0]}); session-facing - run it from {BASELINE.name}, and the owner hears only its own offers  [{where}]")
        elif name == "locks":
            print(f"locks: {len(items)} more than a day old, possibly stale -> " + "; ".join(items) + f"  [{where}]")
        elif name == "watcher" and note == INCOMPLETE:
            print(f"watcher: {items[0]}; session-facing - not counted as today's check, the next session retries  [{where}]")
        elif name == "watcher":
            print("watcher: " + "\n".join(items) + f"  [{where}]")
        elif name in BUILTINS:
            print(f"{name}: " + "; ".join(items) + f"  [{where}]")
        else:
            print(f"{name}: {items[0]}  [{where}]")

    cost = time.perf_counter() - t0
    n = len(fired)
    print(f"session_check: {len(DUTIES)} duties, {cost:.1f} s, " + ("nothing due." if n == 0 else f"{n} finding{'s' if n != 1 else ''}."))
    frag = owner_fragment(fired)
    if frag:
        print(frag)
    if AUDIT_EVERY and state["runs_since_audit"] > 0 and state["runs_since_audit"] % AUDIT_EVERY == 0:
        counts = ", ".join(f"{d[0]} {int(duties_state.get(d[0], {}).get('fired', 0))}" for d in DUTIES)
        print(f"audit: {state['runs_since_audit']} runs since the last duty audit; {len(DUTIES)} duties (fired: {counts}). "
              f"Review? Offer it, never require it; where this folder has a maintainer and other users, offer to flag it "
              f"for the maintainer. After the review: session_check.py audited")
    save_state(state)
    return 1 if n else 0


def do_list():
    print(f"session_check.py - duties for {ROOT.name}, computed from DUTIES in this script "
          f"(AUDIT_EVERY = {AUDIT_EVERY}; state in {META_DIR.name}/{STATE_DIR.name}/{STATE.name})")
    w = max(len(d[0]) for d in DUTIES) if DUTIES else 8
    for line in DUTIES:
        if len(line) != 4:
            print(f"  config: a duty line needs four fields, got {line!r}"); continue
        name, cadence, what, where = line
        kind = "built-in" if name in BUILTINS else "reminder"
        facing = "session" if is_session_facing(name, what) else "owner"
        print(f"  {name.ljust(w)}  {cadence_label(cadence).ljust(13)}  {kind.ljust(8)}  {facing.ljust(7)}  {what}  -> {where}")
    print("Distant surfaces, which make claims about material not beside them, are not tested here; "
          "the close-the-loop pass checks their decay conditions at session end.")
    return 0


def do_audited():
    state = load_state()
    state["runs_since_audit"] = 0
    state["last_audit"] = datetime.date.today().isoformat()
    for ds in state.get("duties", {}).values():
        ds["fired"] = 0
        ds["streak"] = 0
    save_state(state)
    print(f"session_check: audit recorded {state['last_audit']}; the window restarts at 0 of {AUDIT_EVERY} runs.")
    return 0


def main():
    a = sys.argv[1:]
    verb = a[0] if a else "check"
    if verb not in VERBS or len(a) > 1:
        print("usage: session_check.py [check | --list | audited]"); return 2
    if verb == "--list":
        return do_list()
    if verb == "audited":
        return do_audited()
    return do_check()


if __name__ == "__main__":
    sys.exit(main())
