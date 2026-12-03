"""Write one deterministic Bitcoin forecast and verify its saved bytes.
The call links the selloff and support to a resistance target and invalidation.
"""

import hashlib
import os
import tempfile
from pathlib import Path

TEXT = "Bitcoin: $54,800 at the Dec 6, 2026 close. Dec 3's 13% flush to $50,700 sets up short-covering if $50k holds; $54,800 sits just below $55k resistance. Invalid below $50k; then $47k."
CHAR_LIMIT = 280


def _resolve_output_dir() -> Path:
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        path = Path(env_dir)
        path.mkdir(parents=True, exist_ok=True)
        return path
    for candidate in (Path("/output"), Path("out")):
        try:
            candidate.mkdir(parents=True, exist_ok=True)
            return candidate
        except OSError:
            continue
    return Path(tempfile.mkdtemp(prefix="makefun-btc-call-20f772fe-"))


def validate(path: Path) -> None:
    data = path.read_bytes()
    text = data.decode("utf-8")
    if text != TEXT:
        raise ValueError("entry.txt differs from the selected forecast")
    if not 1 <= len(text) <= CHAR_LIMIT:
        raise ValueError("entry.txt must contain between 1 and 280 characters")
    if text.endswith("\n"):
        raise ValueError("entry.txt contains a forbidden trailing newline")
    if text != text.strip():
        raise ValueError("entry.txt contains leading or trailing whitespace")


def main() -> None:
    out_dir = _resolve_output_dir()
    entry = out_dir / "entry.txt"
    entry.write_bytes(TEXT.encode("utf-8"))
    validate(entry)
    print(hashlib.sha256(TEXT.encode("utf-8")).hexdigest())


if __name__ == "__main__":
    main()
