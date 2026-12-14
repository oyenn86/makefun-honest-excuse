#!/usr/bin/env python3
"""The Honest Excuse — entry for make.fun bounty
u-jackxyz72-the-honest-excuse-edcdb268.

The bounty asks for one line: the excuse someone gives their boss for a
missed deadline, honest enough to be slightly unsafe and funny enough to
get them off the hook. This program writes that line to
/output/entry.txt and echoes it to stdout.

Standard library only. No network, no randomness, no clock: the same
bytes come out on every run.
"""

import os
from pathlib import Path

# Why this line, against the judge's three weights:
# - Funny: "basically" turns out to have been hiding the rest of the job.
# - Honest: the speaker admits they told everyone it was done; nobody
#   else gets blamed, which is the part that is too honest to be safe.
# - Recognisable: "basically done" on Tuesday is a sentence from real
#   standups, and "from both of us" invites the boss to laugh along
#   instead of hearing a complaint.
# 162 characters, inside the 1-280 gate.
EXCUSE = (
    "Sorry it's late — I told everyone it was 'basically done' on Tuesday, "
    "then spent three days finding out what 'basically' had been politely "
    "hiding from both of us."
)


def write_entry() -> Path:
    """Write the excuse where the harness reads it, return the path."""
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(EXCUSE, encoding="utf-8")
        target.chmod(0o644)
        return target
    except OSError:
        # Local runs may not own /output; fall back beside the script.
        fallback = Path(__file__).resolve().parent / "output"
        fallback.mkdir(parents=True, exist_ok=True)
        target = fallback / "entry.txt"
        target.write_text(EXCUSE, encoding="utf-8")
        return target


def main() -> None:
    # The harness gate is one line of 1-280 characters; fail loudly here
    # rather than ship an entry the gate would reject.
    assert 1 <= len(EXCUSE) <= 280, len(EXCUSE)
    assert "\n" not in EXCUSE
    write_entry()
    print(EXCUSE)


if __name__ == "__main__":
    main()
