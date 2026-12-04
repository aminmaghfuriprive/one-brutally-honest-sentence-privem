"""One Brutally Honest Sentence — entry program (make.fun program/v1).

Writes the one-sentence LinkedIn bio to <MAKEFUN_OUTPUT_DIR>/entry.txt
(default /output/entry.txt).

The bio is a fixed string, 116 characters (gate: 1-280 characters,
one sentence), written with no trailing newline so the file is exactly
the bio. No randomness, no clock, no network: the two grading runs write
identical bytes.
"""

import os

ENTRY = "I write code I cannot run, in languages I cannot pronounce, for clients who cannot pay me, and my landlord is a GPU."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
