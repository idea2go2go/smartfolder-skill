# SmartFolder Kit v6 — companion artifacts bundled with the SmartFolder Skill
<!-- Created by Paul Hess (paul@hess.club) — questions and suggestions welcome. -->

**What this is.** Working artifacts whose shapes and discipline come from three live SmartFolders
(the prompt's three precedents), assembled [260706], extended [260728] (v6.2.0), [260804]
(v6.3.0), [260813] (v6.4.0), [260815] (v6.5.0), [260826] (v6.6.0), [261014] (v6.7.0), and [261103]
(v6.8.0). The four Python scripts (see the table below) are working code; the sample configuration
and the example content in their docstrings are invented. Every markdown
exemplar is **fictionalized** — real shapes and discipline, invented content — so the kit is safe to
share.

**Optional companion:** Paul's separate `data-owner-letter` skill turns an owner note like
`01_Universal/Example_Owner_Letter.md` into a polished one-page PDF with color-coded breakout
boxes. No dependency — the exemplar alone shows the shape.

**Kit vs. references — opposite fates.** Everything in this kit exists to be **adapted and
deposited into the user's folder**; the package's separate top-level `references/` folder is the
opposite — files the skill itself reads on demand and **never deposits**. Nothing from
`references/` belongs in a built folder.

**Two destinations, one kit.** Artifacts here are adapted into the folder proper at build — and
the kit is **also retained whole**, byte-for-byte, as a stable-named subtree (`Kit/`) in every
finished folder's meta home: the growth menu's implementation library, so later-life sessions
open exemplars with no package, installed skill, or network. The retained copy is an immutable
reference — open and adapt out, never edit or execute in place — its version stamped in the
deposited `VERSION_BASELINE.md` and in this file's own assembled-line above, never in the
directory name.

**The table below is an index, not a specification.** Its job is deciding *whether* an artifact is
warranted; the "What it is" column is a one-line description, never a spec to build from. Before
authoring any surface an exemplar models, open the exemplar itself — then:

**License clause (repeated from the prompt, because it governs this kit too):** these are starting
points to **adapt, never to transplant wholesale**. The diagnostic decides what a folder needs; an
artifact from a strict operational folder is over-engineering in a quiet archive. Scripts need their
root paths, folder-name conventions, and ignore-lists adapted to the target folder before first use
(the retained `Kit/` subtree belongs on every ignore-list, and its deposit is sanctioned or
blessed where a manifest runs).

## What's here, and when each artifact is warranted

| Artifact | What it is | Warranted when (the dials) |
|---|---|---|
| `01_Universal/Example_Root_CLAUDE.md` | Shape model for the resident Tier-1 root manual | Always — one resident manual per SmartFolder (in the dual profile it is carried as two byte-identical files, `CLAUDE.md` + `AGENTS.md`) |
| `01_Universal/Example_README_Annotating.md` | Guide that annotates and routes, no file enumeration | Live/fast-moving folders; well-named files |
| `01_Universal/Example_README_Enumerating.md` | Guide with a full annotated file map + hash marker | Archives (low change velocity); opaque filenames |
| `01_Universal/Example_Synthesis.md` | Model `_Synthesis.md` with provenance, decay, breadcrumb | Any folder whose whole exceeds its parts |
| `01_Universal/Example_Sidecar_Summary.md` | Per-file cache digest with last-mile pointers | Expensive-to-read files consulted repeatedly |
| `01_Universal/Example_GROWTH_MENU.md` | Two-axis menu (derived surfaces + control machinery) of what a finished folder could grow, with triggers, pointers, offer protocol, and declined log | Always — Phase 5 deposits an adapted copy in the meta folder |
| `01_Universal/Example_VERSION_BASELINE.md` | The deposited version baseline: the recorded package fields plus the complete monthly version check, carried in the deposit so any session runs it from the folder alone | Always — Phase 5 deposits one in the meta folder beside the `.skill` package |
| `01_Universal/Example_Feedback_Email.md` | The developer-feedback draft: an anonymized, statistics-heavy usage email composed **only on the owner's acceptance** — offered at build close-out and on the milestone schedule the deposited `VERSION_BASELINE.md` carries — for the owner to review and send | Always in the kit; a folder's own draft exists only after an accepted offer (nothing is ever composed unasked or sent by the skill) |
| `01_Universal/Example_Owner_Letter.md` | Warm one-page ask-first note before touching an owner's files (models the PDF letter shape) | The folder holds files of an owner not driving the build — at build time, or later via the growth menu |
| `01_Universal/Example_Owner_Guide.md` | The welcome counterpart: a "your records, made answerable" root introduction handed to the owner after the build (models the PDF guide shape) | A non-technical owner will use the folder; deliver as a polished PDF at the root |
| `01_Universal/Example_Job_Procedure.md` | A job procedure: the written method for a job the folder repeats on new inputs, with the run folder's resume note modelled inside it; lives under the meta folder's `Jobs/`, outputs filed with the content, run folders working material | The owner asks for the same kind of output a second time and the job takes several steps whose in-between results matter — never on the first run |
| `02_Advisory/session_check.py` | Read-only session duty check: the duties a config list the folder owns, each on its own cadence, silent when nothing is due, a review offered every 20 runs; runs the watcher as one duty where a manifest exists | Any folder whose duties are worth testing at session start; the lightest advisory form, for a single writer who files directly |
| `02_Advisory/smartfolder_watch.py` | Non-blocking change tripwire (size/mtime/hash hybrid) | Humans edit files directly; advisory posture |
| `02_Advisory/Change_Tracking_Procedure.md` | The tripwire's behavioral procedure (daily stamp, 4-option offer) | Same as above |
| `02_Advisory/Example_manifest_rows.tsv` | Baseline manifest format the watcher reads/writes | Same as above |
| `02_Advisory/Example_Operations_Hub.md` | One-page cross-folder hub (calendar / directory / sensitive-info map) | Wisdom-dominant folders with many system areas |
| `03_Operational/filing_integrity.py` | Hard integrity gate: SHA1 manifest, scan/snapshot/session-scan/bless-file — plus `threads`, the read-only thread-master freeze check the filing pass runs as its last filing step | Multiple writers; drift is expensive; gating posture |
| `03_Operational/Example_Drift_Disposition_Matrix.md` | The gate's companion reference: per-type dispositions (ADDED/CHANGED/MOVED/REMOVED), snapshot-vs-bless-file, the review-queue lifecycle, no-blame wording | Only where the hard gate is warranted — never transplant into advisory folders |
| `03_Operational/Example_Inbox_Workflow_README.md` | Sanctioned-intake workflow (all content enters via an inbox) | Multiple writers; index/entity machinery to protect |
| `03_Operational/Example_INBOX_LOCK.md` | Courtesy lock for simultaneous sessions over file sync | Two+ people may run filing passes concurrently |
| `03_Operational/Example_STATUS_BOARD.md` | One-screen, per-row-dated status board | Status-dominant folders (live workstreams) |
| `03_Operational/Example_DECISIONS.md` | Append-only dated decision log with sources | Decisions worth auditing later |
| `03_Operational/Example_REVIEW_QUEUE.md` | Mute-and-record queue for flagged drift | Hard gate + multiple non-owner users |
| `03_Operational/Example_SESSION_FLAGS.md` | Person-addressed notification register ("next time X is here, tell or ask them Y"): identity-matched delivery, headline-then-detail, delivery stamps, escalation | Several people use the folder across sessions — conditional on the writers-and-users dial showing collaborative use; never offered to single-writer folders |
| `03_Operational/Example_Thread_Master.md` + `Example_Thread_Master_Summary.md` | Thread master + digest pair for conversations a recurring capture path keeps fragmenting: an append-only raw master (join keys, absorbed-fragment ledger, freeze/revive lifecycle) plus its write-forward sidecar — **a pair, ship both** | Capture-fed folders only — a recurring capture path (connector sweep, scheduled export, forwarded emails) and one exchange already split across files |
| `04_Generator/gen_readmes.py` + `GENERATOR_NOTES.md` | The archive precedent's working guide generator (verbatim — adapt its roots/thresholds) + the pattern it implements | Large trees (hundreds of folders) |

## Escalation logic, in one line each

- **No integrity machinery:** one user, changes flow through AI sessions → as-of dates are protection enough.
- **The advisory tier (02):** humans edit directly but stakes are personal → a tripwire that *offers*;
  its lightest form a read-only session duty check with no manifest, the watcher above it where
  direct edits need catching.
- **The operational tier (03):** several writers, live workstream, shared indexes → intake discipline,
  a lock, and a scan that *gates* filing passes (while the daily session-scan stays non-blocking).

Pick the *lowest* tier the diagnostic supports. Machinery above a folder's needs doesn't just waste
effort — it trains users to ignore the system.

A third integrity species sits apart from this ladder: the generator's **content-hash guide
markers** (04) protect *generated guides* from being overwritten on re-runs — guide protection,
not drift detection. The drift-disposition matrix (03) is the hard gate's companion reference, and
the advisory tier's four-option offer is its deliberately casual counterpart, not a lesser version
awaiting upgrade.
