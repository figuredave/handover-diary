# SMOKE TEST — Handover Diary, real runs, 2026-12-25

Every output below is from actual runs of `handoverdiary.py` on the day it was built, against the sample diary in this folder. Nothing is mocked. The keeper names and events are invented examples.

## Run 1 — open a diary and record a win, a mistake, and a rule

```
diary opened at smoke-diary.md - Generation 1
WIN recorded in Generation 1 - the diary keeps it
MISTAKE recorded in Generation 1 - the diary keeps it
ENTRY recorded in Generation 1 - the diary keeps it
```

Exit code: 0

## Run 2 — status of the diary

```
HANDOVER DIARY - status
generation: 1
entries: 3 | wins: 1 | mistakes: 1
the diary is never trimmed - 611 bytes of honest record
```

Exit code: 0

## Run 3 — a succession: Generation 2 takes over

```
Generation 2 takes over - the ledger never resets
HANDOVER DIARY - status
generation: 2
entries: 3 | wins: 1 | mistakes: 1
the diary is never trimmed - 872 bytes of honest record
```

Exit code: 0

## Run 4 — writing to a diary that does not exist: NOT-RUN (exit 2)

```
NOT-RUN: could not read the diary ([Errno 2] No such file or directory: 'missing-diary.md')
```

Exit code: 2

## Notes from the build

- The diary file is append-only by design: every command opens it in append mode, and init refuses to restart an existing diary.
- The sample-diary.md built during development is also in this folder; the smoke run above builds its own smoke-diary.md from nothing.
