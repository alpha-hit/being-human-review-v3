"""One-line review of being human — round 3 polish.

Candidates drafted in-session:
1. "I opened the fridge at midnight for water, ate cold lasagna standing in
   the door light, and called it self-care — the product works, the
   operator is unsupervised."
   Rejected: vivid, but the midnight-fridge scene is familiar and the
   payoff explains itself instead of snapping shut.
2. "I bought a $14 planner to fix my life, wrote 'buy planner' on page
   one, then lost it under the laundry — great product, adult not
   included."
   CHOSEN: one concrete object with a price, a tiny self-own on page
   one, a visual laundry-pile ending, and a product-review twist in the
   final three words. Shortest of the three.
3. "I waved back at a stranger who wasn't waving at me, then pretended
   to hail a taxi that wasn't there — being human is improv with no
   audience refund."
   Rejected: funny social moment, but two stacked embarrassments crowd
   the line and the improv framing is well worn.

Earlier rounds failed with an aging/body-betrayal list and an abstract
hotel-review list, so this version uses a single everyday scene, no
star rating, and no list of complaints.
"""

import os
from pathlib import Path

LINE = (
    "I bought a $14 planner to fix my life, wrote 'buy planner' on page "
    "one, then lost it under the laundry — great product, adult not included."
)

# Pinned shape of the chosen line, checked on every run.
EXPECTED_CHARS = 139
EXPECTED_WORDS = 27


def check_line(line: str) -> None:
    """Fail loudly if the entry ever stops being one short sentence."""
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert line == line.strip() and line, "entry must be non-empty, unpadded"
    # One sentence: a single terminal period, no other sentence enders.
    assert line.endswith("."), "entry must end with a period"
    assert line.count(".") == 1, "entry must be exactly one sentence"
    assert "!" not in line and "?" not in line, "no extra sentence enders"
    assert len(line) == EXPECTED_CHARS, f"char count drifted: {len(line)}"
    assert len(line.split()) == EXPECTED_WORDS, "word count drifted"
    assert len(line) < 198, "entry must stay well under 198 characters"


def main() -> None:
    check_line(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or ".")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    payload = (LINE + "\n").encode("utf-8")
    target.write_bytes(payload)
    # Read back and require byte-exact output before reporting success.
    assert target.read_bytes() == payload, "entry.txt read-back mismatch"
    print(LINE)


if __name__ == "__main__":
    main()
