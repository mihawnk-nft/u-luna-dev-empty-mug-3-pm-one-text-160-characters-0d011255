"""Empty Mug, 3 PM: one text, 160 characters.

Writes a single text message from an empty desk mug begging its owner
for an afternoon coffee refill. Deterministic, pure standard library,
no network and no input: the same bytes on every run.
"""

import os

TEXT = (
    "It's 3pm, I'm empty, thirsty, and stuck on this desk since lunch, "
    "and the pens are circling. Refill me with coffee, or by 3:05 I'm "
    "your new pen holder."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 160, len(TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
