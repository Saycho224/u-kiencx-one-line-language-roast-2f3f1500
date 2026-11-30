"""Write the one-line language roast to the output directory.

Reads entry.txt next to this script and copies it to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output). Verifies the copied
file has the same byte size and sha256 digest as the source.
"""

import hashlib
import os
import shutil

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    dest = os.path.join(output_dir, "entry.txt")

    with open(SOURCE, "rb") as src:
        data = src.read()

    if not data.strip():
        raise SystemExit("entry.txt is empty or only whitespace")

    with open(dest, "wb") as out:
        out.write(data)

    copied = os.path.getsize(dest)
    if copied != len(data):
        raise SystemExit(
            f"size mismatch: wrote {copied} bytes, expected {len(data)}"
        )

    expected_hash = hashlib.sha256(data).hexdigest()
    with open(dest, "rb") as written:
        actual_hash = hashlib.sha256(written.read()).hexdigest()
    if actual_hash != expected_hash:
        raise SystemExit(
            f"sha256 mismatch: wrote {actual_hash}, expected {expected_hash}"
        )

    print(f"wrote {dest} ({copied} bytes, sha256 {actual_hash})")


if __name__ == "__main__":
    main()
