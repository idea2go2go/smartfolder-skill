# Changelog — SmartFolder Skill

All notable changes to the SmartFolder Skill, one story per version, newest first.
The skill turns a folder of files into a SmartFolder — a self-describing,
self-maintaining knowledge layer over your real files. Install and docs:
[README](README.md) · [Latest release](https://github.com/idea2go2go/smartfolder-skill/releases/latest)

## v6.8.0 — 2026-11-03

Five improvements, led by automating your repetitive work:

- **Automate your repetitive work** (RM-35). Ask your SmartFolder for
  the same kind of output a second time, this month's expense report,
  the quarter's reconciliation, a vocabulary list for the next text,
  and it offers to write the method down. From then on every run
  follows the same steps and comes out the same way, a run that
  outlasts a session can be picked up where it stopped, and each run's
  working files stay apart from your own material. A worked example in
  the kit shows the shape.
- **A fast self-check at every session start** (RM-38). Your
  SmartFolder now checks itself the moment a session begins and tells
  you in a few words whether anything has fallen behind: a guide older
  than the files beside it, items waiting to be filed, a monthly update
  check that is overdue, a document lock file left behind. It takes a
  fraction of a second, says nothing when all is well, and when
  something needs attention it offers to catch it up, in one sentence.
  You choose which checks it runs, each added only with your yes, and
  every twenty sessions it offers a short review of whether each one
  still earns its place. Where a SmartFolder already uses the change
  watcher, the watcher now runs as part of this check, one report
  instead of two. SmartFolders built by earlier versions are offered
  the self-check the next time the skill works in them.
- **Feedback in one click** (RM-39). The occasional usage snapshot, and
  the write-up of a feature you invented, used to end with "for your
  review, which you email yourself". They now come with a prefilled
  email, a prefilled issue on the skill's repository (or a direct post
  where your session is already signed in to GitHub), or simply the
  file, with occasional reminders until it has gone. As always, your
  content is anonymized for the report; nothing is ever sent by your
  SmartFolder on its own.
- **Version update checks that work wherever you are** (RM-36). The
  monthly check for a newer release now says what it needs to
  establish, the latest published release, and lets your assistant use
  whatever route works where it runs, while still requiring real
  evidence of a published release before telling you that you are
  current.
- **Guides for older material get their dates** (RM-37). Files named
  with 1990s dates are now read correctly by the guide generator,
  numbers that only look like dates are ignored, and years up to ten
  past today are accepted, a limit each SmartFolder can set.

Under the hood: the upgrade path carries every change to existing
SmartFolders as targeted edits, never file swaps; the kit README and the
deposit specification describe the new script and the new exemplar; and
the release procedure gains a date fixture with the previous generator as
its failing control, a duty-check fixture, a link check, and a no-package
fixture proving a SmartFolder reaches the new script from its retained
kit alone. Workspace tooling, nothing of it in the package.

## v6.7.0 — 2026-10-18

Four improvements, led by consistent change tracking across Mac and Windows:

- **Mac+Windows change tracking** (RM-34). Cross-platform teams, and
  individuals who work from both a Mac and a Windows PC, now have changes
  tracked consistently between the two platforms, despite their different
  file naming and path conventions. The scripts record one form of each
  file's name on every platform, and an existing baseline heals itself the
  next time it is read, so there is nothing to redo. The daily change check
  records its last run every time it runs, and Windows housekeeping files
  are ignored like the Mac ones already were. SmartFolders built by earlier
  versions are offered the fix, applied to their own copy of each script.
- **A sweep for quiet threads** (RM-33). If your SmartFolder keeps email or
  chat threads as running thread files, the system will now do a better job
  of keeping active threads alive and inactive threads frozen and digested
  as "historical". The filing pass ends with a sweep that lists every live
  thread by how long it has been quiet and proposes freezing the ones past
  your SmartFolder's threshold (14 days to start; yours to change). As
  always, the status can move back and forth as circumstances change.
- **Flags placed in output instead of thought stream** (RM-32). In a
  SmartFolder several people share, a flag left for a colleague now arrives
  in the assistant's actual reply, where it is read, rather than in the
  running commentary some apps fold away. An unanswered flag comes back
  every session until it is answered, and is recorded as delivered only
  when it was placed in the reply. The occasional feedback offer every
  SmartFolder carries follows the same rule.
- **State Forward summaries** (RM-31). Synthesis and summary files now do an
  even better job of being written in a "state forward" manner, telling you
  exactly where things stand and then providing details and actionable
  knowledge. Prior summaries often became a tedious chronology of how you
  got there, instead of summarizing the state and looking forward to what
  to do with that knowledge. The rule now carries that name, State Forward.

Under the hood: the growth menu's integrity-gate row now names the script's
real commands; the release procedure checks command names in the kit's own
prose, and runs both scripts under Python 3.9 against a cross-platform
fixture whenever either changes. Workspace tooling; nothing new in the
package.

Corrected at the release gate before shipping: the thread sweep reads
dates only from message headings (a date in a thread's title or a section
heading no longer hides an overdue thread) and decodes 1990s dates as the
1990s; the flag rule says which delivery counts on each route (the reply
for a person in the session; the sent message for an unattended run); and
the feedback-offer rule in every new SmartFolder's version record carries
the same condition as the deposit instructions.

## v6.6.0 — 2026-09-05

Six improvements, led by guidance for shared cloud folders:

- **Advice for shared cloud folders.** Everyone sharing a SmartFolder through
  Dropbox, Google Drive, or a similar service makes it fully available offline
  on their own machine — otherwise the files on that machine are placeholders,
  and an assistant reading them stalls or comes up empty. The skill now says so
  wherever it matters: in the design questions, at first exploration, in the
  owner guide, and in the growth menu for folders that begin being shared after
  they are built.
- **Simpler version record-keeping.** A folder always records which release
  built it, when, and where the skill lives on the web; the skill package itself
  is kept only when one is already at hand. The machinery that tried to download
  or rebuild a missing package is gone — it assumed abilities most assistant
  setups don't have — and the deposited update offer now says what to do when a
  download comes back empty: it hands you the link.
- **An opt-in way to help the developer.** At the end of a build, then a month,
  three months, and a year in, and yearly after that, Claude may ask whether
  you'd like to send an anonymized snapshot of your folder's shape — counts and
  patterns only, never contents or names. Nothing is composed unless you say
  yes, it takes a few minutes only if you agree, you review and send it
  yourself, and the offer works even when the folder can't reach the internet.
  New kit exemplar: `Example_Feedback_Email.md`.
- **Every folder keeps its own example library.** A complete, byte-for-byte copy
  of the kit — the worked examples every future capability is built from — is now
  retained as a readable `Kit/` subtree in each finished folder's maintenance
  area. The growth menu and the feedback procedure above resolve to it directly,
  so a SmartFolder can go on growing years from now with no package, no installed
  skill, and no network. It is never counted as your content and the folder's
  drift machinery ignores it. Folders built by earlier versions are offered the
  same copy the next time the skill works in them.
- **Maintenance procedures, not a mandated file.** A folder's maintenance
  procedures are consolidated in a runbook by default, but a folder whose
  machinery owns its own procedures may keep them there, with the arrangement
  recorded — the procedures are what matter, not the container.
- **A consistency check on the kit itself.** The release procedure now compares
  the kit against its own naming conventions — canonical and retired names,
  near-variants, bare guide names — closing the gap that let a mismatched
  folder name ship twice. Workspace tooling; nothing new in the package.

Under the hood: the build instructions for what gets deposited into a folder
moved into a reference file the skill reads only when depositing, so sessions
load less at once; and a folder's own version-upgrade review now compares the
reference files too, not only the main instructions and the kit.

## v6.5.0 — 2026-08-15

Four improvements, led by a new home for threaded knowledge:

- **Thread masters, for folders fed by ongoing conversations.** Saved email
  files or connector sweeps of emails, chats, or apps now appear in one running
  master file with a well-organized sidecar summary and status, rather than
  lots of fragmented files with redundant chain information. Offered only to
  folders with that intake pattern; every absorbed fragment is ledgered, so
  nothing is lost.
- **The skill offers itself where it would help.** Ask Claude to *"organize
  this folder"* — without saying how — and the skill now wakes up, looks at
  what's actually there, and offers a choice: build the full self-describing
  folder, or just do the tidying you asked for. Nothing extra is built without
  your say-so. A request that already supplies its own scheme ("rename these to
  YYMMDD") is simply done, with no offer.
- **Leaner instructions, same method.** The version history and the
  existing-folder upgrade procedure moved out of the always-loaded instructions
  into reference files the skill reads only when needed — about 20% lighter,
  under a standing size budget so it stays that way. Deliberately paired with
  the wider trigger above, so casual requests stay cheap.
- **A worked example of the folder's version-baseline file.** The file every
  SmartFolder keeps about which skill version built it now has a complete
  canonical example in the kit — including the full monthly update check, which
  now lives there — so folders built by different sessions come out consistent.

## v6.4.0 — 2026-08-15

Six improvements, in plain terms:

- **Session flags work with any assistant.** The person-addressed flags register
  no longer assumes the assistant knows who is at the keyboard. Where it can't
  tell, it says once — without interrupting your work — that flags are waiting
  and for whom (including anyone a due hand-off falls to); tell it who you are
  and it delivers yours. Nothing is marked delivered without a recorded basis for
  who was present, flags can be raised without naming yourself, and the register
  says plainly what it is: targeted for coordination, readable by anyone in the
  folder.
- **Checking for version updates is more bulletproof.** "You're up to date" is
  now concluded only from the repository's canonical latest-release link, fetched
  during that session — never from memory or a cached answer — and two tripwires
  catch stale pages. A folder that repeatedly can't check says so once instead of
  staying silent indefinitely. Folders built by earlier versions are offered the
  same repair when the skill next works in them.
- **Better separation of policy rules from environment-conditional rules.**
  Policy rules — how a SmartFolder should always behave, like never-delete — are
  stated as plain instructions, no longer resting on claims about what the
  environment can't do. Rules that genuinely depend on your environment name the
  condition and say what happens either way. The build's final check sweeps for
  rules that blur the two.
- **The Growth Menu opens the worked example first.** A session building a
  capability from the folder's Growth Menu must open the kit's worked example
  before writing anything — the one-line menu description is an index, not a
  specification — and then adapt it freely to your needs, saying where it
  departed and why.
- **A `SmartFolder` name suffix.** Added a suggestion, at close-out, to append
  `SmartFolder` to the name of your converted folders — `Acme Consulting
  SmartFolder` — so a built folder is recognizable from a file browser, a backup
  job, or a folder list. The rename is the owner's, with both steps spelled out
  (rename, then re-point the assistant's folder reference); an assistant that can
  do it safely may offer to.
- **Links to my recommended Markdown readers.** The owner guide and this
  repository now point at [Marked](https://markedapp.com) on a Mac and
  [MDHero](https://mdhero.app) on Windows; any equivalent works.

## v6.3.0 — 2026-08-05

Five improvements, in plain terms:

- **Notes that wait for the right person.** Folders used by several people can now
  keep *session flags*: a note addressed to one person, delivered the next time
  they sit down with the folder — a question for a colleague, a heads-up for the
  owner. One line up front, details on request, and it never nags. The kit gains a
  full worked exemplar (`Example_SESSION_FLAGS.md`), and every folder is now asked
  once where its session boundaries live, so both session-start delivery and
  session-end tidy-up have a defined home.
- **Folders check for their own updates — politely.** Each new SmartFolder is
  built carrying the update check *inside it*, so the folder looks after itself
  and this skill needn't be installed for that to work. About once a month, a
  session working in the folder compares your installed skill and the folder's
  own baseline against the latest published release. If something is newer, it
  says what changed in plain language and offers to fetch the new package for
  you; installing stays in your hands, in Claude. Nothing changes without your
  say-so, an offline folder simply carries on and quietly tries again later, and
  an already-built folder can be offered the same check the next time you use
  the skill on it.
- **A label on the discard pile.** Nothing is ever deleted; discards are staged in
  a set-aside folder the owner empties by hand. That folder now keeps a one-line
  note per item — what was staged, when, and why — so emptying it never means
  deleting unlabeled files on trust.
- **Housekeeping names that explain themselves.** The drop-off folder is now
  simply `XX_INBOX`, and the set-aside folder is `XX_DELETE_MANUALLY` (existing
  folders keep their old names unless you ask for the rename). Along the way this
  fixed a bug where the guide generator could write guides into the very folder it
  was supposed to leave alone.
- **Pages that resist going stale.** The rules the skill deposits now keep dated
  facts — counts, versions, statuses — on the dated status pages and out of the
  permanent instruction files, and the finishing checklist reliably covers the
  far-away pages (like "what's published where") that used to slip.

## v6.2.0 — 2026-07-28

The biggest update yet — seven improvements:

- **Plays well with the other AI assistants that work in folders.** Every
  SmartFolder's operating manual now also ships as an `AGENTS.md` twin — the open
  instruction format read by ChatGPT Work, Codex, Cursor, GitHub Copilot, and a
  growing ecosystem of tools — kept verifiably in step with Claude's copy.
  Folders used only with Claude are unchanged.
- **Asks first about other people's files.** If the folder holds an absent
  owner's files, the skill suggests a warm one-page note before anything moves;
  the kit adds a model owner letter and a "your records, made answerable" welcome
  guide for non-technical owners.
- **A growth menu.** Each finished folder carries a menu of what it could grow
  next — trackers, dashboards, protections — offered only when a real pattern in
  your files calls for it.
- **Upgrades by comparison, not guesswork.** Each folder keeps the exact skill
  package that built it, so a future upgrade is a precise, reviewable diff — and
  the folder's own established conventions always win unless you say otherwise.
- **Summaries that stay current.** Any session that lands new information
  finishes by bringing every affected summary and status page up to date —
  including the big-picture ones far from where the work happened.
- **A playbook for shared folders.** Folders with strict filing rules get a
  complete, friendly drift-disposition reference, with no-blame wording.
- **A feedback path.** If your folder's assistant invents a genuinely useful new
  kind of surface, it can — only with your OK, and with none of your data —
  write the idea up for you to send the developer.

Also: display name corrected to *SmartFolder Skill*; kit README script count
corrected.

## v6.1.1 — 2026-07-25

First public release, at this repository. A hygiene patch over v6.1: the kit
scripts' sample configuration and docstring examples use invented placeholder
content throughout. No functional change.

## Earlier

v6.1 and its predecessors predate the public channel and shipped privately; their
history is summarized in each release's `Readme.txt`.

---

Questions, problems, or ideas: paul@hess.club
