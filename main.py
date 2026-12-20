"""Write the one-line mom text entry for the make.fun bounty."""

import os
from pathlib import Path

ENTRY = (
    "Sweetie, I forwarded your 'we're divorcing' text to the prayer chain. "
    "They've already organized a casserole rota. -Mom"
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 120 or not ENTRY.strip():
        raise ValueError("entry must be 1-120 non-blank characters")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    payload = ENTRY.encode("utf-8")  # exact bytes: no trailing newline
    (output_dir / "entry.txt").write_bytes(payload)


if __name__ == "__main__":
    main()
