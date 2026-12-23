"""make.fun entry: the resolution I already broke.

One funny line about a New Year's resolution that collapsed so
completely the delivery driver ended up with a house key.
The entry text is assembled from fragments below so the exact
wording stays easy to audit piece by piece.
"""

import os

# --- entry fragments -------------------------------------------------
# Opening: state the resolution plainly, no setup wasted.
OPENING = "My resolution was no takeout"

# Escalation: the driver is no longer a visitor, he has a key.
ESCALATION = "the delivery driver now has a key"

# Punchline: even the nickname admits defeat, with a sadder twist.
PUNCHLINE = "calls me 'the usual, but sadder.'"

# Joiner between the confession and the evidence.
JOINER = "; "

# Connector between having the key and using the nickname.
CONNECTOR = " and "


def build_entry() -> str:
    """Assemble the final one-liner from its fragments."""
    first_half = OPENING + JOINER + ESCALATION
    entry = first_half + CONNECTOR + PUNCHLINE
    return entry


def write_entry(entry: str, out_dir: str = "/output") -> str:
    """Write the entry to entry.txt under out_dir, return the path."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(entry)
    return path


def main() -> None:
    entry = build_entry()
    assert len(entry) <= 160, f"entry too long: {len(entry)} chars"
    path = write_entry(entry)
    print(entry)
    print(f"({len(entry)} chars) -> {path}")


if __name__ == "__main__":
    main()
