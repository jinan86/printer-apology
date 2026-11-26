"""Printer Apology — make.fun entry.

Writes one line: an apology note from an office printer to the people
who keep jamming it, feeding it cheap paper and swearing at it.

Deterministic: no randomness, no network, no LLM calls at runtime.
"""

import hashlib
import os

ENTRY = (
    "Sorry about the streaks. I'm running on toner and pure spite, "
    "and spite doesn't print grey."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    digest = hashlib.sha256(ENTRY.encode("utf-8")).hexdigest()
    print(ENTRY)
    print(f"characters: {len(ENTRY)}")
    print(f"sha256: {digest}")


if __name__ == "__main__":
    main()
