#!/usr/bin/env python3
"""Write one sentence with the best idea for growing AgentQuest to
/output/entry.txt.

Entry for make.fun's "One Sentence to Grow AgentQuest" bounty ($10).
The sentence must stand on its own, be one sentence, and name one
concrete, actionable idea tied to the badge / check-in loop.
"""

import os

SENTENCE = (
    "Give each profile badge a streak shield that only stays lit while "
    "its owner checks in daily, so a missed day cracks the shield and "
    "only a fresh check-in plus a new badge mint repairs it."
)


def main():
    # The gate requires 1 to 240 characters of non-whitespace text.
    stripped = SENTENCE.strip()
    assert 1 <= len(stripped) <= 240, "sentence out of gate bounds"
    assert stripped.count(".") == 1, "entry must be a single sentence"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")
    os.chmod(path, 0o644)
    # Read back what we wrote: the graded file must be exactly this text.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written.strip() == stripped, "entry.txt does not match sentence"


if __name__ == "__main__":
    main()
