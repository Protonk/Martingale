"""Verify the distributed files and optionally retrieve every public source edition."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
from tempfile import TemporaryDirectory
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "references/manifest.json"


def verify(path, expected):
    actual = hashlib.sha256(path.read_bytes()).hexdigest()
    if actual != expected:
        raise ValueError(f"SHA-256 mismatch for {path}\nexpected {expected}\nreceived {actual}")


def retrieve(url, expected):
    parts = urlsplit(url)
    path = Path(parts.path.lstrip("/"))
    if parts.scheme != 'https' or '..' in path.parts:
        raise ValueError(url)
    if parts.hostname == "raw.githubusercontent.com":
        if not re.fullmatch("[0-9a-f]{40}", path.parts[2]):
            raise ValueError(f"Unpinned edition: {url}")
    elif url != "https://adampunk.com/documents/landfall.pdf":
        raise ValueError(f"Unknown archive: {url}")
    dest = ROOT / "build/sources" / parts.hostname / path
    dest.parent.mkdir(parents=True, exist_ok=True)
    # Sage can have its own curl and library paths. Prefer the system client.
    curl = shutil.which("curl", path=os.defpath) or "curl"
    with TemporaryDirectory(dir=dest.parent) as directory:
        downloaded = Path(directory) / dest.name
        subprocess.run([curl, "-q", "--proto", "=https", "--proto-redir", "=https",
                        "-fsSL", "--connect-timeout", "15", "--max-time", "90",
                        "--retry", "2", "-o", str(downloaded), url], check=True)
        verify(downloaded, expected)
        downloaded.replace(dest)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fetch", action="store_true", help="also download and verify public editions")
    args = parser.parse_args()
    items = json.loads(MANIFEST.read_text(encoding="utf-8"))
    local = fetched = 0
    files = set()
    for item in items:
        sha = item["sha256"]
        if "file" in item:
            path = ROOT / item["file"]
            if path in files or not path.resolve().is_relative_to(ROOT):
                raise ValueError(path)
            files.add(path)
            verify(path, sha)
            local += 1
        if args.fetch and "source" in item:
            retrieve(item["source"], sha)
            fetched += 1
            print("Verified", item.get("title", item.get("file")), flush=True)
    copies = set((ROOT / "formal/Widdershins").glob("*.lean"))
    copies.update((ROOT / "references/papers").glob("*"))
    copies.add(ROOT / "scripts/reading_copy.py")
    if files != copies:
        raise ValueError(f"Manifest coverage changed: {files ^ copies}")
    print(f"Verified {local} distributed files and {fetched} public copies.")


if __name__ == "__main__":
    main()
