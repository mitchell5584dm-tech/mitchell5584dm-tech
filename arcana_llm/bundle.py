"""Model bundle verification.

manifest.json: {"name","version","license","base_model","quantisation",
"prompt_template_version","files":[{"path","sha256"}]}.
Checks file hashes only. Signature verification is NOT implemented yet.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path


def _sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def verify_bundle(manifest_path: str) -> list[str]:
    """Return a list of problems; empty means every listed file matches."""
    mp = Path(manifest_path)
    manifest = json.loads(mp.read_text(encoding="utf-8"))
    problems = [f"manifest missing field {k!r}" for k in ("name", "version", "license", "files")
                if k not in manifest]
    for entry in manifest.get("files", []):
        p = mp.parent / entry["path"]
        if not p.is_file():
            problems.append(f"missing file {entry['path']}")
        elif _sha256_file(p) != entry["sha256"]:
            problems.append(f"hash mismatch {entry['path']}")
    return problems
