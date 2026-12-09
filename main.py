"""Write one line of a cat's review of its human's life to /output/entry.txt."""

import os
from pathlib import Path


ENTRY = (
    "She gave up a good job and a south-facing flat to move in with him; "
    "I've tried his lap, and he is not worth the windows."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 199 or not ENTRY.strip():
        raise ValueError("Entry must be 1-199 characters and not blank.")
    if ENTRY.splitlines() != [ENTRY]:
        raise ValueError("Entry must contain exactly one line.")

    payload = (ENTRY + "\n").encode("utf-8", errors="strict")
    output_path = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output") + "/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_bytes(payload)
    if output_path.read_bytes() != payload:
        raise RuntimeError("Written entry failed round-trip verification.")


if __name__ == "__main__":
    main()
