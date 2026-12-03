"""One-Star Earth: An Alien's Verdict.

A deterministic, standard-library-only program that writes a single
original one-star review of planet Earth, as filed by a disappointed
alien tourist, to /output/entry.txt.

The review is fixed text: no input, no network, no randomness, so the
same bytes are produced on every run.
"""

import os

# The review: two sentences, deadpan, one specific grievance (a hotel
# shower whose two settings share one cheerful pictogram), closing on a
# verdict a real review site would publish. Invented here; 1-250
# characters per the gate.
REVIEW = (
    "The room was fine, but the shower had two settings "
    "\u2014 scalding and arctic \u2014 and both knobs showed the same "
    "smiling sun. "
    "One star; the asteroid belt had better plumbing."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    text = REVIEW
    assert 1 <= len(text) <= 250, f"review is {len(text)} chars"
    assert text.strip(), "review must not be only whitespace"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
