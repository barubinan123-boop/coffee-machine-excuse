"""Write the coffee machine's one-line Monday excuse to /output/entry.txt."""

import os

ENTRY = (
    "Monday, 6:03: Greg whispered 'just make it strong' into the hopper "
    "he filled Friday with decaf. I'm dripping slowly to give his lie "
    "time to confess first."
)


def validate(entry: str) -> str:
    """Guard the gate: UTF-8 text of 1 to 160 characters, one line."""
    if not 1 <= len(entry) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(entry)}")
    if not entry.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    entry.encode("utf-8")
    return entry


def main() -> None:
    entry = validate(ENTRY)
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(entry)


if __name__ == "__main__":
    main()
