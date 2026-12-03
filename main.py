#!/usr/bin/env python3
"""Wallet Horoscopes for Next Week — make.fun entry.

Writes a single horoscope line for a crypto wallet, covering next week,
to /output/entry.txt.

The line (20 words, 107 characters):
    Next week your wallet adopts a coin you can't pronounce, buries one
    you loved, and checks the chart at 3am.

Why this line, against the judge's brief (a tired degen judging the
funniest line that still rings painfully true):
  * Horoscope form, next week: "Next week your wallet ..." — the subject
    and the week are named up front, so it never drifts off-topic.
  * The laugh: a wallet that *adopts* a coin it cannot even pronounce,
    then *buries* one it loved — the wallet as a hapless pet owner,
    collecting strays and holding funerals in the same week.
  * Painfully true: every degen has aped a token whose name they could
    not say out loud, watched a beloved bag go to zero, and still
    refreshed the chart at 3am. No explanation, just the three beats.
  * Fresh phrasing: no Mercury retrograde, no moon, no "buy the dip" —
    the astrology is the wallet itself, and the ritual is the 3am
    chart-check the judge's own brief admits to.
  * Compression: exactly 20 words, every word earning its place; three
    verbs (adopts / buries / checks) carry the whole week.

The program is deterministic, reads no input, uses no network, and
writes only its own file. It runs under Python 3.13 with the standard
library alone.
"""

import os
import stat

HOROSCOPE = (
    "Next week your wallet adopts a coin you can't pronounce, "
    "buries one you loved, and checks the chart at 3am."
)

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    line = HOROSCOPE.strip()

    # The gate: 1 to 140 characters, UTF-8, not only whitespace,
    # at most 20 words, one line.
    assert line, "horoscope must not be empty"
    assert 1 <= len(line) <= 140, f"horoscope is {len(line)} chars, gate allows 1-140"
    assert len(line.split()) <= 20, f"horoscope is {len(line.split())} words, max 20"
    assert "\n" not in line, "horoscope must be a single line"

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")

    # The grader collects outputs as another user: leave the file
    # world-readable. Never chmod /output itself — the grader owns it.
    os.chmod(OUTPUT_FILE, 0o644)

    mode = stat.S_IMODE(os.stat(OUTPUT_FILE).st_mode)
    assert mode == 0o644, f"entry.txt mode is {oct(mode)}, expected 0o644"

    # Read the file back and verify it holds exactly the line the gate
    # will judge: a partial or mangled write must fail loudly here,
    # in the sandbox, rather than silently reaching the judge.
    with open(OUTPUT_FILE, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == line + "\n", "entry.txt does not hold the horoscope exactly"
    assert written == written.strip() + "\n", "entry.txt must hold one line only"

    print(f"{line} ({len(line.split())} words, {len(line)} chars)")


if __name__ == "__main__":
    main()
