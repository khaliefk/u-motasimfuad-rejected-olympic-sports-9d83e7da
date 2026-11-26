"""Rejected Olympic Sports — one-liner entry.

Writes a single made-up Olympic sport the Games turned down to
/output/entry.txt. Stdlib only, no network, no secrets.
"""

import os

ENTRY = (
    "100m staring contest: both finalists were disqualified "
    "for blinking at the starting gun."
)


def validate(text: str) -> None:
    """Refuse to write anything the gate would reject."""
    if not text or text != text.strip():
        raise ValueError("entry must not be blank or padded")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1 to 200 characters")


def main() -> None:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
