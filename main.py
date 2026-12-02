"""make.fun entry: "One-Star Reviews of Planet Earth".

This script writes a single one-star review of Planet Earth to ``entry.txt``
inside a configurable output directory. It uses only the Python standard
library, never touches the network, and is fully deterministic: the same text
is produced on every run.

The output directory is resolved in this order:
    1. ``$MAKEFUN_OUTPUT_DIR``
    2. ``$OUTPUT_DIR``
    3. ``/output``
"""

import os

# The exact review text written to entry.txt, with no trailing newline.
ENTRY_TEXT = (
    "One star: gorgeous view, but the room floods, burns, shakes, and the other "
    "guests keep insisting the smoke alarm is a hoax."
)

OUTPUT_FILENAME = "entry.txt"


def resolve_output_dir():
    """Return the output directory from the environment, with a fallback."""
    return (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )


def write_entry(output_dir):
    """Create ``output_dir`` if needed and write the entry text into it."""
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, OUTPUT_FILENAME)
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_TEXT)
    return entry_path


def main():
    output_dir = resolve_output_dir()
    write_entry(output_dir)


if __name__ == "__main__":
    main()
