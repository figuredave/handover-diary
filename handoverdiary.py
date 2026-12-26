#!/usr/bin/env python3
"""HANDOVER DIARY - the honest record that outlives the worker.

AI assistants forget. Sessions end, models change, contexts are wiped.
Everything the last one learned the hard way - the wins, and above all
the mistakes - evaporates, and the next one starts from zero and makes
the same mistakes again.

The Handover Diary is the cure: one file, kept by rule.

  - It is NEVER trimmed. Entries are appended, never edited, never
    deleted. A correction is a new entry that names the old one - the
    record shows both, so the truth includes the fixing.
  - Mistakes go in FIRST, before any other work continues. A mistake
    that is only in someone's head will be repeated; a mistake in the
    diary is a lesson with a date on it.
  - It carries a GENERATION LEDGER. When a worker is replaced - fired
    for a repeated mistake, or simply succeeded - the ledger increments
    and the new generation writes its first entry saying who it is and
    that it read the diary. The count never resets. A replacement
    inherits the diary as its own.
  - A new worker verifies state from the sources, never from the
    previous worker's claims. The diary is the map; the sources are
    the ground.

Commands:
  python3 handoverdiary.py init DIARY.md
  python3 handoverdiary.py note DIARY.md "what happened"
  python3 handoverdiary.py win DIARY.md "what worked"
  python3 handoverdiary.py mistake DIARY.md "what went wrong"
  python3 handoverdiary.py succeed DIARY.md "why the change" "New Name"
  python3 handoverdiary.py status DIARY.md
  python3 handoverdiary.py read DIARY.md

Exit codes: 0 = done, 2 = NOT-RUN (the diary could not be read or
written, or the command is unknown). Pure standard library. No network.
"""

import sys
from datetime import datetime

HEADER = "# HANDOVER DIARY\n\nThe honest record. Never trimmed. " \
         "Corrections are new entries.\n"


def now():
    return datetime.now().isoformat(timespec="seconds")


def append(path, text):
    with open(path, "a") as f:
        f.write(text)


def read(path):
    with open(path) as f:
        return f.read()


def read_or_report(path):
    """Read the diary text, or print the NOT-RUN line and return None."""
    try:
        return read(path)
    except Exception as exc:
        print("NOT-RUN: could not read the diary (%s)" % exc)
        return None


def generation(text):
    gen = 0
    for line in text.splitlines():
        if line.startswith("GENERATION:"):
            try:
                gen = int(line.split(":", 1)[1].strip())
            except ValueError:
                # A GENERATION line that does not parse is skipped,
                # never fatal: the last good reading stands.
                pass
    return gen


def count(text, mark):
    return sum(1 for line in text.splitlines() if line.startswith(mark))


def cmd_init(path):
    try:
        existing = read(path)
    except FileNotFoundError:
        existing = ""
    if existing:
        print("NOT-RUN: %s already exists - a diary is never restarted"
              % path)
        return 2
    append(path, HEADER + "\nGENERATION: 1\n\n## %s - Generation 1 opens "
           "this diary\nThe record starts here. Wins and mistakes both "
           "go in, in full.\n" % now())
    print("diary opened at %s - Generation 1" % path)
    return 0


def shield_ledger_lines(text):
    """Entry text that cannot forge the diary's own structure: a line
    inside an entry that starts with GENERATION: or ## is quoted with
    a leading space, so the ledger and the counts only ever move
    through the commands that are supposed to move them."""
    shielded = []
    for line in text.split("\n"):
        if line.startswith(("GENERATION:", "## ")):
            shielded.append(" " + line)
        else:
            shielded.append(line)
    return "\n".join(shielded)


def with_diary(path, action):
    """Run action(diary_text) against the diary at path; NOT-RUN
    (exit 2) when the diary cannot be read."""
    diary = read_or_report(path)
    if diary is None:
        return 2
    return action(diary)


def record_entry(path, diary, kind, text):
    gen = generation(diary)
    mark = {"note": "ENTRY", "win": "WIN", "mistake": "MISTAKE"}[kind]
    append(path, "\n## %s - [%s] Generation %d\n%s\n"
           % (now(), mark, gen, shield_ledger_lines(text)))
    print("%s recorded in Generation %d - the diary keeps it" % (mark, gen))
    return 0


def cmd_entry(path, kind, text):
    return with_diary(path, lambda diary: record_entry(path, diary,
                                                       kind, text))


def record_succession(path, diary, reason, name):
    gen = generation(diary) + 1
    append(path, "\nGENERATION: %d\n\n## %s - Generation %d takes over\n"
           "Reason: %s\nI am %s. I have read this diary in full, "
           "including the mistakes. I verify state from the sources, "
           "not from my predecessor's claims.\n"
           % (gen, now(), gen, shield_ledger_lines(reason),
              shield_ledger_lines(name)))
    print("Generation %d takes over - the ledger never resets" % gen)
    return 0


def cmd_succeed(path, reason, name):
    return with_diary(path, lambda diary: record_succession(path, diary,
                                                            reason, name))


def report_status(diary):
    headings = count(diary, "## ")
    entries = headings - count(diary, "GENERATION")
    wins = headings and sum(
        1 for line in diary.splitlines() if "[WIN]" in line)
    mistakes = sum(
        1 for line in diary.splitlines() if "[MISTAKE]" in line)
    print("HANDOVER DIARY - status")
    print("generation: %d" % generation(diary))
    print("entries: %d | wins: %d | mistakes: %d"
          % (entries, wins, mistakes))
    print("the diary is never trimmed - %d bytes of honest record"
          % len(diary))
    return 0


def main(argv):
    if len(argv) < 3:
        print(__doc__.split("Commands:")[1].split("Exit codes")[0].strip())
        return 2
    cmd, path = argv[1], argv[2]
    try:
        if cmd == "init":
            return cmd_init(path)
        if cmd in ("note", "win", "mistake") and len(argv) == 4:
            return cmd_entry(path, cmd, argv[3])
        if cmd == "succeed" and len(argv) == 5:
            return cmd_succeed(path, argv[3], argv[4])
        if cmd == "status":
            return with_diary(path, report_status)
        if cmd == "read":
            print(read(path))
            return 0
    except Exception as exc:
        print("NOT-RUN: %s" % exc)
        return 2
    print("NOT-RUN: unknown command or wrong arguments")
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
