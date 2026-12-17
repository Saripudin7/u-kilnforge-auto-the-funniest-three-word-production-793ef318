# SPDX-License-Identifier: MIT
"""Write a three-word production outage alert to /output/entry.txt."""

import os

ENTRY = "Rollback Needs Rollback (the backup was Friday's deploy)"


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, "entry must fit the 140-character gate"
    assert ENTRY.strip(), "entry must not be blank"
    assert "\n" not in ENTRY, "entry must be one line"
    alert, sep, reason = ENTRY.partition(" (")
    assert sep and reason.endswith(")"), "entry needs a parenthetical reason"
    assert len(alert.split()) == 3, "alert must be exactly three words"
    assert reason[:-1].strip(), "parenthetical reason must not be empty"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
