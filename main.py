"""Emit the dog's one-line Yelp review of its owner."""

import os

# The review itself: a glowing rating wrapped around a bribery scandal.
REVIEW = (
    "5 stars. He apologises to guests for me barking at the doorbell he "
    "installed, then sneaks me the good cheese while they aren't looking. "
    "Management is corrupt. I renew my lease yearly."
)

# The contest gate: one line, never longer than this.
MAX_CHARS = 199


def main() -> None:
    if not 1 <= len(REVIEW) <= MAX_CHARS:
        raise SystemExit(f"review is {len(REVIEW)} chars, gate is {MAX_CHARS}")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(REVIEW + "\n")
    print(f"wrote {len(REVIEW)} characters")


if __name__ == "__main__":
    main()
