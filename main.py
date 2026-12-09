"""Write the 'Four Words, One Room' competition entry to /output/entry.txt.

The entry captures an unguarded pre-meeting huddle interrupted at the doorway
by the new hire arriving right as the question lands.
"""

import os
from pathlib import Path

ENTRY_TEXT = (
    '"Alright, before the new guy gets here, do we actually know what we\'re '
    'doing—oh. Hey. Come on in."'
)


def main() -> None:
    """Write the deterministic UTF-8 entry atomically via a sibling temp file."""
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    temp_path = output_path.with_name(".entry.txt.tmp")

    payload = ENTRY_TEXT.encode("utf-8")
    with temp_path.open("wb") as handle:
        handle.write(payload)
        handle.flush()
        os.fsync(handle.fileno())

    os.replace(temp_path, output_path)


if __name__ == "__main__":
    main()
