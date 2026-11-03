# Growth menu — what this folder could grow, and how to build it
*(Kit exemplar — deposited into each SmartFolder's meta folder in Phase 5, adapted to that folder:
keep both tables whole, fill in the "Adopted?" column from the recorded profile, and start the
considered-and-declined log with anything the build discussed and turned down.)*

**As of [YYMMDD].** A SmartFolder inherits the surfaces and machinery it was built with, but not
the menu of what else could exist. This is that menu. It covers **two axes** that are allocated by
different rules and are easy to confuse:

- **Derived surfaces** hold digested knowledge. Allocation rule: *spend the budget where the
  dominant question lives.*
- **Control machinery** holds no knowledge at all — a manifest is a list of hashes, a detector is
  a script. Allocation rule: *scale with write-traffic × writer count, and pick the lowest tier
  the diagnostic supports.*

Mixing them produces exactly the wrong instinct — reaching for a hard gate because a folder feels
important, or skipping a synthesis because the folder feels quiet.

## How to use this

**This menu is for building from, not just consulting — when a trigger fires and the user
approves, implement it.** But never build unprompted, and never pitch in the abstract.

1. A **concrete, named pattern** appears in real material — not a hunch that a surface would be
   nice.
2. Consult this menu and **offer** it in one line, naming the pattern: *"three filings this month
   touch the easement — want a tracker?"*
3. If accepted: build it from the implementation pointer — **read the referenced kit artifact
   rather than reconstructing it from this file's one-line description.** Then amend the recorded
   profile, add a row to the relevant folder guide, and log the decision. **If the new surface is
   distant** — it makes claims about material that does not sit beside it — **add it to the root
   file's close-the-loop list** (both root files, in a dual-agent folder); when retiring a distant
   surface, remove it from that list in the same pass.
4. If declined: **log it below** and do not re-offer until circumstances materially change.
   Repeated pitching is proposal fatigue — the recurring form of over-machinery.

**On the implementation pointers.** They name artifacts in the **retained kit** — the complete,
byte-for-byte copy of the SmartFolder Skill kit (**v6.8.0**) deposited in this folder's meta
home as the stable-named `Kit/` subtree. **Every "Build from" path below resolves under that
subtree** (`Kit/01_Universal/…`, `Kit/03_Operational/…`), directly readable — no package, no
installed skill, no network, no unpacking. The retained kit is an immutable reference: open an
artifact and adapt it *out* into this folder; never edit or execute it in place. **The artifact
is the specification of what
the surface is — never of what this folder's surface must be — and this menu is only the index**: where
they disagree about what an artifact is, the artifact wins. **Before building any item from this
menu, open the artifact it points to; then adapt it to this folder** — its work, its recorded
profile, and its owner's say govern what is actually built. A newer skill version is a
newer *edition* of both — an input to the version-upgrade review, which the recorded profile
governs; it never overrides this folder's recorded decisions on its own. If the artifact is
missing, the "what it is" column carries enough to act on — carefully, and say so.

## Axis 1 — derived surfaces

Every one obeys the shared discipline: an `As of [YYMMDD]` line; claims anchored in-narrative;
**provenance**; a **decay condition**; a label as derived AI analysis (raw wins on conflict); the
breadcrumb *"To refresh: ask your AI assistant to update this"*; and written **forward** (the
*State Forward* discipline — the root manual's *Keeping live surfaces current*) — present state
first, rewritten at chapter boundaries rather than patched.

| Surface | What it removes | Offer it when… | Build from | Adopted? |
|---|---|---|---|---|
| **Synthesis** (`_Synthesis.md`) | Reading a whole folder to learn its story | A folder's files together tell an arc no one of them tells | `01_Universal/Example_Synthesis.md` | |
| **Status board** | Getting an archaeology answer to "where do things stand?" | Several workstreams move at different speeds and someone returns after a gap | `03_Operational/Example_STATUS_BOARD.md` | |
| **Decision log** | Re-litigating settled questions | Decisions recur and their *reasoning* matters later, not just the verdict | `03_Operational/Example_DECISIONS.md` | |
| **Sidecar summary** | Re-reading an expensive file | Read-cost × consultation-frequency is high: long PDFs, transcripts, scans, authority documents | `01_Universal/Example_Sidecar_Summary.md` | |
| **Longitudinal tracker** | Chasing one subject across many files and years | A single subject threads through many filings over time — a negotiation, a recurring fault, an open question | No exemplar; nearest is the synthesis | |
| **Cross-folder hub** | Hunting for recurring obligations | Obligations, contacts, or dates surface repeatedly across several chapters | `02_Advisory/Example_Operations_Hub.md` | |
| **Computed view** (dashboard, table) | Manual counting | The structured layer is large enough that a script answers better than prose | No exemplar; build to the shared discipline | |
| **Changelog / release notes** | Reconstructing what changed between versions | More than two versions of something exist and other people hold older ones | No exemplar | |
| **Entity index** | Remembering who is involved in what | Names recur across many files and someone needs "everything touching X" | No exemplar | |
| **Annotating vs enumerating guide** | Either a stale file map or an opaque folder | Enumerate where names can't speak for themselves; annotate where change velocity is high | `01_Universal/Example_README_Annotating.md`, `Example_README_Enumerating.md` | |
| **Owner welcome guide** ("your records, made answerable") | A non-technical owner never learning what their folder can now do | A non-technical owner uses the folder — at handoff, or when one is invited in later | `01_Universal/Example_Owner_Guide.md`; deliver as a polished PDF at the root | |
| **Session flags** (person-addressed register) | Cross-session asks and tells getting lost, manually re-raised, or bloating the root file | Several people use the folder and someone who won't be present until a future session needs to be told or asked something — *collaborative folders only; a single-writer folder is never shown this row* | `03_Operational/Example_SESSION_FLAGS.md` — the register holds all content and state; the root file carries only the trigger, and delivery wires to wherever the folder's session boundaries live | |
| **Thread master + digest pair** | Reading N fragment files in order to understand one conversation — and conversations re-fragmenting after every one-off merge | The folder is fed by a recurring capture path — a connector sweep, a scheduled export, a person forwarding emails as they land — and one exchange has already produced more than one file. *Capture-fed folders only; a folder with no recurring intake is never shown this row* | `03_Operational/Example_Thread_Master.md` + `Example_Thread_Master_Summary.md` — **a pair, ship both**. The producer's one duty: capture notes carrying thread content state the source-system id(s) and subject line(s) in their header (the join keys). Adopting it touches five machineries, consciously: the live-file rule (introduced here if the folder lacks it), write-forward (the master is declared raw tier; its sidecar carries write-forward), a hard integrity gate (every append is a legitimate CHANGED — needs `bless-file` or equivalent), never-delete (the absorbed-fragment ledger), and the filing pass (its last filing step runs the integrity script's `threads` check — live masters listed quietest first, the ones past the silence threshold marked for a proposed freeze; by hand where no script runs) | |
| **Job procedure** (+ run folders where runs are worth keeping) | Re-inventing a repeated job's method each run; a run lost at a session break; working files mixed in with content | The owner asks for the same kind of output a second time — an earlier run's output exists, or they say it will recur — the job takes several steps whose in-between results matter, and no other row covers it. Never on the first run | `01_Universal/Example_Job_Procedure.md` — the procedure, with the run folder's resume note inside it; lives under the meta folder in `Jobs/`, outputs filed with the content, run folders working material by rule | |

## Axis 2 — control machinery

**Escalation logic, in one line each.** Pick the *lowest* tier the diagnostic supports; machinery
above a folder's needs trains people to ignore the system.

- **No machinery:** one writer, changes flow through AI sessions → as-of dates are protection
  enough.
- **Advisory:** humans edit directly but the stakes are personal → a tripwire that *offers* — its
  lightest form a read-only session duty check and no manifest; the watcher above it where direct
  edits need catching.
- **Operational:** several writers, live workstream, shared indexes → intake discipline, a lock,
  and a scan that *gates* filing passes.

| Machinery | What it does | Warranted when… | Build from | Adopted? |
|---|---|---|---|---|
| **Session duty check** | Read-only, at session start: the duties the root manual's boundaries section used to list one by one, each on its own cadence, each priced when offered; silent when nothing is due; the list is the script's own config (`session_check.py --list`); a review offered every 20 runs | A prose-listed duty was found missed — a guide behind its folder, a monthly check a month late, an artifact composed and never sent; the lightest advisory form, for a single writer who files directly | `02_Advisory/session_check.py` | |
| **Drift detector + manifest** | Non-blocking tripwire: hashes tracked files against a baseline and reports files added, changed, moved, or removed outside the sanctioned path | Humans edit files directly and you want to *know*, not to *block* | `02_Advisory/smartfolder_watch.py`, `Change_Tracking_Procedure.md`, `Example_manifest_rows.tsv` | |
| **Hard integrity gate** | SHA-1 manifest with `snapshot` / `scan` / `session-scan` / `bless-file` modes — drift blocks a filing pass until dispositioned — plus a read-only `threads` mode that lists live thread masters quietest first for the filing pass's freeze sweep | Multiple writers, drift is expensive to repair, and indexes depend on discipline | `03_Operational/filing_integrity.py` + `Example_Drift_Disposition_Matrix.md` | |
| **Content-hash guide markers** | The third integrity species — protects *generated guides* so a regeneration preserves hand edits instead of overwriting them | A generator emits scaffolding across a large tree that humans then edit | `04_Generator/gen_readmes.py`, `GENERATOR_NOTES.md` | |
| **Inbox workflow + lock** | All new content enters through one folder and is filed by a defined procedure; a courtesy lock prevents two concurrent filing passes | Multiple writers plus index or entity machinery worth protecting | `03_Operational/Example_Inbox_Workflow_README.md`, `Example_INBOX_LOCK.md` | |
| **Review queue** | Mute-and-record: flagged drift is muted for colleagues and queued for the maintainer, so nobody is nagged and nothing is lost | A detector exists *and* people other than the maintainer meet its findings | `03_Operational/Example_REVIEW_QUEUE.md` | |
| **Owner buy-in note** | A warm, ask-first one-page note before reorganizing, merging, or renaming files someone else added — so nothing seems to vanish on them *(a social courtesy, not machinery — listed here because its trigger is shaped like the others')* | The folder starts holding files of a person who is not driving the build: an owner invited in to participate directly, a colleague dropping in their own material | `01_Universal/Example_Owner_Letter.md` (optional companion: the separate `data-owner-letter` skill renders it as a polished PDF) | |

**A later-life transition worth watching for — the folder begins cloud-sharing after build.**
Telltales: the folder path now sits under a sync service's directory, sync-service cruft appears
(`Icon\r`, conflicted copies), or reads stall or return empty placeholders. The guidance, stated
once to every collaborator: set the folder **fully available offline on each machine** — "Make
Available Offline" (Dropbox), offline access (Google Drive), or the service's equivalent.
Guidance, not machinery — nothing to build; state it and move on.

**Two hazards worth knowing before building the detectors** (full detail:
`Example_Drift_Disposition_Matrix.md`): `snapshot` blesses *everything* currently on disk, so
never use it to mute one item — that is `bless-file`'s job; and sync-provider hydration lag can
make a snapshot record pre-edit content for every file a session touched, so verify from the
shell that edits landed before snapshotting.

## Invent freely

Both lists are open. If this folder's real questions call for a species neither names, build that
instead and add a row — including the trigger that justified it, so the next reader can judge
whether it still applies.

**And if what you invented looks generally useful** — a species of surface or machinery that other
SmartFolders could plausibly want — ask the user, once and casually, whether they'd like to send
the idea to Paul Hess (paul@hess.club), the developer of the SmartFolder Skill. If yes, compose a
thorough markdown write-up, saved beside this menu for their review: what the species is and what
it removes or protects; the concrete trigger that fired; how it was built and how it complies with
the shared discipline; which axis it belongs to, with a candidate "offer it when…" row; and enough
of the design to generalize it without ever seeing this folder. **Describe the pattern, never the
data** — no file contents, names, paths, or identifying details. No response or adoption is
promised. If declined, drop the offer without record; if composed, log it below.

**Getting it to Paul — the routes.** For this write-up, and for the feedback email the version
baseline's milestones compose. The goal is to put the text in front of Paul Hess, the skill's
developer, after you have read the final text; nothing is sent by this folder's machinery. The
routes, most private first — the session offers the ones it can reach from here:

1. **A prefilled email** — a `mailto:paul@hess.club` link carrying the subject and the first
   paragraph. Your mail client opens addressed and titled, with the first paragraph; attach or
   paste the file, and press send. Private.
2. **A prefilled issue** — a link to a new issue on the skill's repository
   (`github.com/idea2go2go/smartfolder-skill/issues/new`) carrying the title and the first
   paragraph. Your browser opens the form titled, with the first paragraph; paste the file's text
   and submit it, as yourself. Public: anyone can read it.
3. **`gh issue create`**, only where this session is already signed in to GitHub: the session
   shows you the final text, you say yes, it posts the file as the issue body and reports the
   issue's address. Public.
4. **The file itself**, saved beside this menu (the feedback email: beside the recorded profile),
   to send however you like.

Every link opens with the title (or subject) and the first paragraph, and ends with one line to
you, the sender: *Before sending or submitting: attach the full write-up, `<filename>`.* The full
text always stays in the file, which you attach to the email or paste into the issue. The session
builds each link with percent-encoding, checks that decoding it gives back the text it put in,
and presents it as a markdown link. Until the text is sent, one reminder line in the session duty
check's list (`session_check.py`, this meta folder; cadence `3d`) reminds you every three days,
from the next session, and ends *(say sent, or drop it)*; where the check is not adopted, the
artifact's own log line carries *not yet sent* — the feedback-offers log for the email, the log
below for the write-up. Say *sent* or *drop it* and the line goes.

**Write-ups composed here** *(one line each: date, file, sent or not yet sent)*

*(none yet)*

## Considered and declined

| Date | Item | Why not | What would change it |
|---|---|---|---|
| | | | |

---

*Provenance: adapted from the SmartFolder Skill kit exemplar (v6.8.0), filled in from this
folder's recorded profile as of the date above. Decays when: the skill version this folder is
measured against changes, or any declined item's trigger fires. To refresh: ask your AI assistant
to update this.*
