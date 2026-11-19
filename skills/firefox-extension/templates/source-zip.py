#!/usr/bin/env python3
"""Writes the source code package for AMO: every file git tracks, including
the files of initialized submodules (`git archive` skips those), as they are in
the working tree (so an uncommitted version bump is included). See BUILD.md.

Usage: python3 -I scripts/source-zip.py OUTPUT.zip
Needs, if there are submodules: git submodule update --init --recursive
"""

import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAX_BYTES = 200 * 1024 * 1024  # AMO's limit for source packages
EXCLUDE = ("web-ext-artifacts/",)  # edit: tracked paths that don't belong in the package


def main(output):
    status = subprocess.run(["git", "submodule", "status", "--recursive"], cwd=ROOT, capture_output=True, text=True, check=True).stdout
    missing = [line.split()[1] for line in status.splitlines() if line.startswith("-")]
    if missing:
        sys.exit(f"Submodules not initialized: {', '.join(missing)} (run: git submodule update --init --recursive)")
    listing = subprocess.run(["git", "ls-files", "--recurse-submodules", "-z"], cwd=ROOT, capture_output=True, check=True).stdout.decode()
    count = 0
    with zipfile.ZipFile(output, "w", zipfile.ZIP_DEFLATED) as z:
        for name in filter(None, listing.split("\0")):
            path = ROOT / name
            if path.is_file() and not name.startswith(EXCLUDE):
                z.write(path, name)
                count += 1
    size = Path(output).stat().st_size
    if size > MAX_BYTES:
        sys.exit(f"{output} is {size} bytes, over AMO's 200 MB limit.")
    print(f"Wrote {output} ({count} files, {size} bytes)")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
