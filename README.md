# HANDOVER DIARY — the honest record that outlives the worker

*Technical name: Append-only handover & postmortem log.*

![Handover Diary](handover-diary.png)


Part of **The Jacket** (David Morales, 2026).

**The family — one system, every piece on its own page:**

- [The Jacket](https://github.com/figuredave/the-jacket-muse) — the whole system these pieces came from
- [Grid Judge](https://github.com/figuredave/grid-judge) — see the exact thumbnail tile phones serve, pass or fail, before you post
- [Never-Twice Bank](https://github.com/figuredave/never-twice-bank) — a content bank that refuses duplicates by record — nothing the same twice
- [Proof Pack Builder](https://github.com/figuredave/proof-pack-builder) — packs the screenshot proof behind a claim, stamped with address and time
- [Profile Doctor](https://github.com/figuredave/profile-doctor) — reads a public profile with cold eyes and flags what a stranger cannot find
- [Receipt Checker](https://github.com/figuredave/receipt-checker) — checks a listing's claims against the source record before money moves
- [Marketplace Runner](https://github.com/figuredave/marketplace-runner) — one product to every marketplace, each venue's own rules, at a human pace
- [Town Crier](https://github.com/figuredave/town-crier) — one announcement fitted to every platform, scheduled like a person, not a machine
- [Listing Coldscan](https://github.com/figuredave/listing-coldscan) — the cold eye for sale listings — the gaps a stranger bounces off
- [Served-Page Checker](https://github.com/figuredave/served-page-checker) — reads the page the public is actually served, never the settings copy

## The law it comes from

The record is never trimmed, and the count never resets.

AI assistants forget. Sessions end, contexts are wiped, models are
replaced — and everything the last one learned the hard way evaporates
with it, so the next one starts from zero and repeats the same
mistakes in the same order. The Diary is the cure, and its rules are
the whole design:

- **Wins and mistakes both go in, in full.** A diary of only wins is a
  brochure. The mistakes are the valuable part.
- **A mistake goes in first**, before any other work continues —
  while it is still true and still stings.
- **Nothing is ever edited or deleted.** A correction is a new entry
  that names the old one. The record shows the error AND the fixing.
- **A generation ledger runs through it.** When a worker is replaced,
  the ledger increments, the new generation's first entry says who it
  is and that it read the diary, and the count never resets. The
  replacement inherits the diary as its own — and verifies state from
  the sources, never from its predecessor's claims.

## What it does

One diary file, five small commands, all append-only:

| Command | What it does |
|---|---|
| `init` | Opens a new diary at Generation 1 (refuses to restart an existing one) |
| `note` | Appends a dated entry |
| `win` | Appends a dated WIN entry |
| `mistake` | Appends a dated MISTAKE entry |
| `succeed` | Increments the generation ledger; the successor introduces itself |
| `status` | Reports the current generation and the entry / win / mistake counts |
| `read` | Prints the whole diary — it is meant to be read, in full, by whoever takes over |

## How to run it

You need Python 3. Nothing to install.

```sh
python3 handoverdiary.py init DIARY.md
python3 handoverdiary.py mistake DIARY.md "Posted before checking the source; the price was wrong."
python3 handoverdiary.py succeed DIARY.md "The first keeper rotated off" "The Second Keeper"
python3 handoverdiary.py status DIARY.md
```

A worked sample diary ships in this folder. Example output:

```
HANDOVER DIARY - status
generation: 2
entries: 3 | wins: 1 | mistakes: 1
the diary is never trimmed - 872 bytes of honest record
```

Exit codes: `0` = done, `2` = NOT-RUN (the diary could not be read or
written, or the command is unknown).

## What it does NOT do

- **It does not summarize.** Summaries are where mistakes go to be
  forgotten politely. The diary keeps the full record.
- **It does not forgive or forget on anyone's behalf.** It records.
  What the next generation learns from the record is its own work.
- **It does not enforce itself.** The diary is a tool; the law — write
  the mistake first, never trim, verify from the sources — is a
  discipline the keeper has to actually keep. The tool makes keeping
  it cheap. It cannot make anyone honest.

## Where it sits in the Jacket

Every other piece of the Jacket checks the work. The Diary checks the
workers — including, especially, the ones who are no longer here to be
asked. It is the piece that makes all the others survivable.
