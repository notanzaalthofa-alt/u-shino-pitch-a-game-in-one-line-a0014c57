"""Write one game-pitch line (max 140 chars) to /output/entry.txt."""

import os

PITCH = (
    "SPIN CYCLE: a retired supervillain runs a laundromat for heroes "
    "\u2014 every cape you wash leaks a secret, and one stain could expose yours."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main():
    # The gate allows 1 to 140 characters; the line must pass on its own.
    if not 1 <= len(PITCH) <= 140:
        raise ValueError("pitch must be 1 to 140 characters")
    if "\n" in PITCH or "\r" in PITCH:
        raise ValueError("pitch must be a single line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in PITCH):
        raise ValueError("pitch must not contain control characters")
    if "  " in PITCH:
        raise ValueError("pitch must not contain a double space")
    if PITCH != PITCH.strip():
        raise ValueError("pitch must not have leading or trailing whitespace")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(PITCH)
    os.chmod(OUTPUT_PATH, 0o644)
    print(PITCH)


if __name__ == "__main__":
    main()
