"""Your Job in 2027: The Sharpest Line.

Writes one sentence — a prediction/roast about what AI will do to a
barber's work by 2027 — to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR
when the grader sets it). The sentence is a fixed, hand-written line
picked by structured scoring of 36 candidates against the published
judge brief, then a live-judge A/B round-robin of the top 3; see
README.md for the method and the scores.

The line: AI picks the fade from a face scan (a real product class:
face-shape haircut apps already exist), while the barber still holds
the clippers and nods through the client's divorce story — the
barber-as-unpaid-therapist detail only someone in the chair or behind
it would write, twist in the final word.
"""

import os

ENTRY = "By 2027 AI will pick your fade from a face scan \u2014 I'll still hold the clippers and nod through the divorce story."

# The gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters, not
# only white space. Fail loudly here rather than shipping an invalid entry.
if not 1 <= len(ENTRY) <= 140 or not ENTRY.strip():
    raise ValueError(f"ENTRY is {len(ENTRY)} chars; gate requires 1-140 non-blank")

# Second-pass revision: enforce the brief's one-sentence rule too. A setup
# line, a second sentence or an explainer weakens the blow, so refuse any
# entry that smuggles one in (newline, or a ". " sentence boundary).
if "\n" in ENTRY or ". " in ENTRY:
    raise ValueError("ENTRY must be a single sentence on one line")


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Write-back verification: what the grader reads must be byte-identical
    # to ENTRY. Deterministic by construction — a constant string, no input,
    # no randomness, no clock, no network — two runs produce the same bytes.
    with open(path, "rb") as f:
        written = f.read()
    if written != ENTRY.encode("utf-8"):
        raise ValueError("entry.txt does not match ENTRY byte for byte")


if __name__ == "__main__":
    main()
