# Job procedure — quarterly vendor-invoice reconciliation (Willow Farm)
*(Kit exemplar — a **job procedure**: the written method for a job this SmartFolder repeats on new
inputs, several steps each, with in-between results that matter. It lives in the meta folder at
`XX_META/Jobs/<JobName>/PROCEDURE.md`; its outputs file where the content lives; its run folders,
where runs are worth keeping, sit beneath it. Prescriptive and dateless except the footer. The line
between this and the runbook, stated once: the runbook holds the procedures that keep the
SmartFolder itself in order — refresh, rewrite, intake, upgrade. A job procedure produces something
for the owner from the folder's content — a report, a dataset, a study aid — and its outputs file
into the content chapters. Output filed among the content → a job; maintaining the derived layer →
the runbook's.)*

**Job:** reconcile one quarter's vendor invoices against payments, and produce the quarter's
reconciliation spreadsheet and a one-page memo. **Lives at:**
`XX_META/Jobs/VendorInvoiceReconciliation/`. **Runs kept:** yes, under `runs/` (below).

## What this job produces

- **The reconciliation spreadsheet** — one row per invoice: vendor, invoice number, date, amount,
  payment date, payment amount, difference, note. Filed as
  `Legal · Tax · Insurance/Tax/<YYMM>_VendorReconciliation_Q<n>.xlsx`, named with the quarter's
  closing month.
- **The one-page memo** — totals by vendor, the open items, anything the accountant must see.
  Filed beside the spreadsheet as `<YYMM>_VendorReconciliation_Q<n>_Memo.md`.

The outputs are content: the Tax folder's guide lists them, the synthesis may draw on them, and
the usual sidecar rule applies to the spreadsheet once it is expensive to read.

## Inputs (what each run needs, and where it comes from)

- **The quarter's invoices:** every file dated in the quarter under `Grounds/` and
  `House Systems/` whose name carries `Invoice` (vendor files follow `YYMMDD_Vendor_Invoice.pdf`).
- **The quarter's payments:** the bank export the owner drops in `XX_INBOX/` at quarter end
  (`YYMMDD_Bank_Export.csv`), filed to `Legal · Tax · Insurance/Tax/` by the inbox pass before this
  job starts.
- **Last quarter's spreadsheet**, for the open items it carried forward.

## Steps (each names its in-between result and where it lands in the run folder)

1. **Collect.** List every invoice file in scope with its parsed vendor, date, and amount →
   `runs/<run>/01_invoices.csv`. A scanned invoice with no text layer goes on
   `runs/<run>/needs_reading.txt` for the owner.
2. **Match.** Pair each invoice with a payment by vendor and amount, then by date proximity →
   `runs/<run>/02_matches.csv`; the unmatched rows on both sides → `runs/<run>/02_unmatched.csv`.
3. **Resolve.** Put the unmatched rows to the owner in one question, never one at a time; record
   each answer → `runs/<run>/03_resolutions.md`.
4. **Produce.** Build the spreadsheet and the memo from steps 1–3; file both where *What this job
   produces* says; refresh the Tax folder's guide.
5. **Close the run.** Rewrite `RESUME.md` (below) with every step marked done and the run's
   outputs named.

## Checks a run must pass

- Every invoice in scope appears exactly once in the spreadsheet, and the count matches step 1.
- The spreadsheet's total equals the sum of step 1; every unmatched row carries a resolution or an
  *open* note.
- The memo names the open items the spreadsheet carries, and nothing else.
- The outputs are filed in the content chapter and listed in its guide; nothing from `runs/` is.

## Run folders

**Kept, because a run outlasts a session** (step 3 waits on the owner) and because the accountant
may ask how a figure was reached. One folder per run under this job, `runs/<YYMM>_Q<n>/` — the
quarter's closing month, then the label — holding the in-between files the steps name and a
`RESUME.md`. **Run folders are working material**, and the folder's rules treat them so: guides
never describe them file by file (the meta folder's guide carries one line per job and never the
run folders' files), no synthesis draws on them, no sidecar is written for them, and the
usage-statistics census counts them as *run working files*, apart from derived surfaces and
content. The watcher already ignores the meta folder; **where a hard gate tracks the meta folder,
sanction this job's folder when the species is adopted** — exclude it, or bless its outputs — the
`VERSION_BASELINE.md` precedent.

The resume note, one per run, rewritten at the end of every session that touched the run:

```markdown
# RESUME — 2603_Q1 (vendor-invoice reconciliation, Q1 2026)

**As of [260407].** Stopped at step 3 of 5: waiting on the owner for four unmatched rows.

| File | What it is |
|---|---|
| `01_invoices.csv` | 31 invoices in scope, parsed; 2 scans listed on `needs_reading.txt` |
| `02_matches.csv` | 27 matched pairs |
| `02_unmatched.csv` | 4 invoices without a payment; 1 payment without an invoice |
| `03_resolutions.md` | not yet written |

**Next:** put the four rows to the owner in one question; then steps 4 and 5.
**Outputs so far:** none filed.
```

A run whose outputs are filed and whose `RESUME.md` reads *done* stays as the record of how the
figures were reached. A run abandoned before step 4 is staged in `XX_DELETE_MANUALLY/`, never
deleted.

## Graduation

Needed in a second SmartFolder → package it as a skill; this file is the skill's draft.

---

*Deposited when the owner asked for the second quarter's reconciliation; the first had been done
by hand. Prescriptive and dateless except this footer. Decays when: the inputs' naming or location
changes, an output's home moves, or a step is added or removed. To refresh: ask your AI assistant
to update this procedure.*
