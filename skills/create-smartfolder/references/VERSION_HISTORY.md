# Version history — SmartFolder Skill

*Read by the skill on demand; never deposited into a user's folder. This is the package's full
changelog, moved out of `SKILL.md`'s header so it no longer loads on every activation; the header
keeps the current version and a one-line what's-new. The repository `CHANGELOG.md` at
github.com/idea2go2go/smartfolder-skill carries the same story in plain language for the public
channel.*

**v6.8.0 — [261103].** A capability release, the first since v6.6.0, framed around the session duty
check. The kit gains its first new script since it was assembled: `02_Advisory/session_check.py`,
a read-only check run at every session start, its duties a config list the folder owns — seven
universal built-ins (`inbox`, `guides`, `paths`, `twins`, `version`, `locks`, `watcher`), reviewed
one by one for burden, with any other name a reminder printed when due (one whose text begins
`session:` is the session's own, never offered to the owner), so a flag is one tuple; silent when
nothing is due (the cost line alone), the owner offered one to three guides behind by name and
four or more as a count; a baseline with no delivered check recorded is due every session until
one lands; link targets read URL-decoded and a PC-written backslash as a slash (tolerant reading
only; no Windows execution of the checker is claimed); lock files more than a day old reported as
possibly stale, never as something to delete; a 20-run audit offered, never required,
flaggable to the maintainer; `--list` computes the list and ends by saying that distant surfaces
are not tested here — the `guides` duty is local, and the close-the-loop pass at session end is
untouched. The root exemplar models it adopted, the watcher as its `watcher` duty (the
change-tracking procedure states both startup forms: the checker's line where it is adopted, the
offer-once form where only the watcher is) and the version check's trigger as its `version` line;
the growth menu's advisory ladder gains the rung and a row
above the drift detector; `SKILL.md`'s allocation principle and the kit README name it; the deposit
spec places it, sanctions its state directory where a hard gate tracks the meta folder, and gives
the upgrade review the general rule that any menu row the newer kit carries is added and offered
once, priced (RM-38). What a SmartFolder composes for its owner to send — the invent-freely
write-up, the feedback email — has routes, written once in the growth menu's *Invent freely*
paragraph: a prefilled `mailto:` link, a prefilled new-issue link, `gh issue create` where the
session is already signed in, or the file itself; every link opens with the title and the first
paragraph, ends with a line to the sender to attach the full write-up, and the file always
carries the whole text; nothing is sent by the folder's machinery; until it is sent, one reminder
line in the duty check's list every three days (the `Nd` cadence), ending *(say sent, or drop
it)*, or the artifact's own log line where the check is not adopted; the baseline's feedback step,
the feedback-email header, and the
deposit spec point there (RM-39). The deposited monthly version check states its goal and
evidence standard — determine the latest published release from current evidence, by whatever
method this session can use; a tag or a version in source files is not publication; record the
answer and how it was established — with the latest-release URL the starting point read first,
one empty read disqualifying the route and never the pass, and the sample log line showing the
method (RM-36). The guide generator's `parse_dates()` reads two-digit years by the kit's own
convention (90–99 → 1900s), admits a year between 1900 and today's year plus `MAX_FUTURE_YEARS`
(shipped at 10, the folder's own) in place of its 05–30 window, and requires a day on six- and
eight-digit runs, so 1990s material gets its date range and a part number does not read as 2055
(RM-37). A job a SmartFolder repeats on new inputs gets a species: the **job procedure**, with run
folders where runs are worth keeping, under the meta folder's `Jobs/` — a new exemplar in the
Willow Farm fiction with the run folder's resume note inside it, one growth-menu row on the derived
axis triggered by the owner's second ask, the *run working files* census line in the feedback
template, and one sentence in every root manual's *Maintenance* section that routes later runs to
the procedure (RM-35). The upgrade path carries every one of these to existing folders as targeted
edits, never file swaps, and its v6.7.0 flags summary now names the out-of-band delivery exception
(the RC2 review's `P3-01`). Release procedure, workspace-side: the kit-consistency check reads the
third script's verbs; a paired date fixture with the v6.7.0 generator as its failing control, a
duty-check fixture, and a link check join the pre-ship checks; the no-package fixture deferred
since v6.6.0 ran.

**v6.7.0 — [261014].** Four repairs, three of them putting a rule where the decision is actually
made. The integrity scripts' manifests are OS-independent: both scripts write every manifest key
with `/` and normalize `\` on load, so a baseline written on one OS reads correctly on the other
and existing baselines heal on read; every watcher `check` writes the `last_check` stamp and the
root exemplar's session-start line names `check --daily`; the watcher ignores `desktop.ini` and
`Thumbs.db` as the gate already did; the upgrade path offers the patch to deposited scripts as a
targeted edit, never a file swap (RM-34). The thread-master freeze trigger gains its observer:
`filing_integrity.py` gains a read-only `threads` mode that walks the tree reading only thread
masters, takes each master's last-message date from its message headings, lists the live masters
quietest first, and marks any at or past `FREEZE_AFTER_DAYS` (shipped at 14, the folder's own to
set) FREEZE DUE; the inbox workflow runs it as the last filing step, after every merge and before
the re-snapshot, proposing each freeze — by hand where no script runs, never in a scheduled run —
and rule 3 of the convention, the master's threshold slot, the sidecar, the growth menu, and the
kit README say so; no register file, nothing written twice (RM-33). The session-flags register's
rules rewritten plainly: a session reads every Pending flag at session start and delivers only the
ones addressed to whoever is present; an interactive delivery means the headline is in the
session's final answer, a mid-turn mention does not count, an out-of-band delivery counts when the
message was sent, and a firing is recorded only when a delivery that counts happened — on the
delivery rule, the recording rule, the no-identity announcement, and the
feedback-milestone offer in the deposited baseline and the deposit spec; once per session, every
session, until resolved; the stamp alone means the headline was given; the uncomputable *detected
miss* sentence removed; retrieval stays prose and the root manual is unchanged (RM-32, absorbing
IN-11). The write-forward rule gains its disposition test — history of the subject is demoted
whole and kept; a superseded draft of the record itself comes out, `DECISIONS.md` the home where
the reversal was a real decision — and the authoring-time sentence: a session that has just
corrected its own reading of the folder writes the corrected reading only; the discipline is named
*State Forward*, with *state-first* and *written forward* declared synonyms and each bare use
pointed back (RM-31). The growth menu's hard-gate row corrected to the script's real modes.
Release procedure, workspace-side and nothing in the package: the kit-consistency check now
asserts script mode names in backticked prose, and a cross-OS manifest fixture plus a real
Python 3.9 run of both scripts join the pre-ship checks whenever a script changes.

**v6.6.0 — [260826].** The version baseline streamlines — record always (version, build date,
applied-beyond, repository URL), the `.skill` archive deposited only when already in hand, and
procurement removed whole: the four-rung ladder and the reconstruction concept are gone, because
they assumed a binary-fetch capability most environments lack, and the deposited Offer A gains
the false branch it was missing — a fetch returning nothing hands over the permanent URL (RM-27;
partially supersedes RM-5/RM-23 machinery; the monthly check is untouched). Cloud-sync
collaboration guidance: collaborators sharing a SmartFolder over Dropbox, Google Drive, or
similar must make it fully available offline, per collaborator machine — stated in the
diagnostic, a Phase-1 caution, the owner guide, and a growth-menu carrier for folders that begin
cloud-sharing after build (RM-25). An opt-in developer-feedback channel: an anonymized,
statistics-heavy usage email offered at build close-out and at 1/3/12 months then every 12,
composed only on acceptance — never unasked — from the kit's new Example_Feedback_Email.md, with
the milestone schedule riding the deposited monthly check (RM-26). Phase 5's maintenance
procedures restated: the deposit is the procedures, consolidated in a runbook by default,
distribution licensed with the arrangement recorded in the recorded profile (RM-28). Phase 5's
deposit specification moves whole to references/DEPOSIT_SPEC.md behind a gateway stub — read
completely before authoring, reopened on session resume (PD-26). Every finished folder now
retains the complete kit, byte-for-byte, as a stable-named readable Kit/ subtree in its meta
home — the growth menu's implementation library, so exemplar pointers and the feedback procedure
resolve locally with no package, installed skill, or network; an improvement on the original
design, whose pointers resolved into a zip that silently assumed unpack capability (RM-30;
exclusions run toward the kit, never into it). And the release procedure
gains a kit-against-itself consistency check, workspace-side — nothing new in the package
(RM-29).

**v6.5.0 — [260815].** Thread masters for capture-fed folders: a conditional growth-menu row
plus a fictionalized master-and-sidecar exemplar pair, for conversations a recurring capture path
keeps fragmenting — one master plus digest per ongoing exchange (RM-17). The trigger widens so a
plain request to organize a folder reaches the skill, with an explicit offer before any
commitment — look first, then offer the method, never assume; requests with a user-supplied
scheme execute silently, no offer (RM-22). Conditional and historical content moves into this
top-level `references/` folder — read on demand, never deposited — under a standing 550-line
budget for `SKILL.md`, asserted at every release (RM-24). The deposited version check gets a
canonical home: the kit's new `Example_VERSION_BASELINE.md` carries the complete monthly check in
deposited form, and Phase 5 collapses to a deposit instruction (RM-23). The wider trigger is
affordable because the loaded size drops — RM-22 and RM-24 were designed together.

**v6.4.0 — [260813].** Deposited rules now say what happens when the environment differs —
never-delete stated as unconditional policy with its capability parenthetical struck, the drift
matrix attributing removals from evidence rather than from what an actor could have done, a
general deposited-rule principle (a capability may be a condition, never a reason), and a Phase-6
capability-language sweep (RM-11, absorbing IN-5); open the exemplar before authoring the
artifact it models — the kit table is the index, the exemplar the specification of what an
artifact is, never of what yours must be, with the open-the-artifact sentence deposited in the
growth menu (RM-15); session-flags identity established, never assumed — the non-gating
announcement protocol, the register stated targeted-not-private, evidence-basis delivery stamps
(RM-16); the Markdown-reader recommendation hedged — MDHero on Windows, any equivalent works
(RM-18); the SmartFolder outer-name suffix raised in Phase 2 and offered at close-out, with the
reconnect step (RM-20); the version check reads /releases/latest as load-bearing, "you are
current" takes a fetch in this session and better evidence than "something newer exists", two
free tripwires, a repeated-failure sentence, and a repair offer for deposited checks (RM-21); the
Existing SmartFolders path rewritten state-first (*State Forward*) around the repairs deposits cannot make to
themselves.

**v6.3.0 — [260804].** Close-the-loop hardened — the distant test sweeps the whole surface
inventory, external-state surfaces are distant by definition, point-in-time state moves out of
prescriptive files, and irreducible constants carry source pointers (RM-9); monthly version check
deposited into every built folder — run in ordinary use by any assistant, with a download offer
and an explicit assessment ask (RM-10); boundary duties grouped in one root-file section;
session-flags register for collaborative folders, plus the session-boundary prompt asked of every
folder (RM-12); the staging rule restated as a category, with a light disposal-manifest carve-out
(RM-13); housekeeping folders renamed XX_INBOX and XX_DELETE_MANUALLY, and the generator's
staging guards fixed to match (RM-14).

**v6.2.0 — [260728].** Drift-disposition matrix added to the kit (RM-1); agent-population dial
with guarded CLAUDE.md/AGENTS.md duplication and a Phase-6 parity probe (RM-2); conditional owner
buy-in with owner-letter and owner-guide exemplars (RM-3); growth menu deposited, two axes
(RM-4); version baseline deposited with an upgrade-review procedure (RM-5); write-time
close-the-loop rules (RM-7); developer feedback offer in the growth menu (RM-8); display name
corrected to "SmartFolder Skill"; kit README script count corrected.

**v6.1.1 — [260724].** Kit script sample configuration and docstring examples use invented
placeholder content throughout. No functional change.

**v6.1.** Added the write-forward (state-first) discipline for live surfaces — named *State Forward*
in v6.7.0 — deposited into each SmartFolder's CLAUDE.md.
