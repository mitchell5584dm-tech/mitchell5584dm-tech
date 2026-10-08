"""Append-only, hash-chained JSONL ledger of LLM calls (SHA-256).

Single-writer. This is a stand-in until events are written to the flagship's
custody ledger; the record format is meant to map onto it.
"""
from __future__ import annotations

import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

GENESIS = "0" * 64


def canonical(obj) -> bytes:
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")


def sha256_hex(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _hash_record(rec: dict) -> str:
    return sha256_hex(canonical({k: v for k, v in rec.items() if k != "hash"}))


class Ledger:
    def __init__(self, path: str):
        self.path = Path(path)

    def _last_hash(self) -> str:
        if not self.path.exists():
            return GENESIS
        last = GENESIS
        with self.path.open(encoding="utf-8") as f:
            for line in f:
                if line.strip():
                    last = json.loads(line)["hash"]
        return last

    def append(self, event: dict) -> dict:
        rec = {
            "ts": datetime.now(timezone.utc).isoformat(),
            "prev": self._last_hash(),
            **event,
        }
        rec["hash"] = _hash_record(rec)
        with self.path.open("a", encoding="utf-8") as f:
            f.write(json.dumps(rec, sort_keys=True, ensure_ascii=False) + "\n")
        return rec

    def verify(self) -> tuple[bool, int | None]:
        """Return (ok, index of first bad record)."""
        prev = GENESIS
        if not self.path.exists():
            return True, None
        with self.path.open(encoding="utf-8") as f:
            for i, line in enumerate(f):
                if not line.strip():
                    continue
                rec = json.loads(line)
                if rec.get("prev") != prev or rec.get("hash") != _hash_record(rec):
                    return False, i
                prev = rec["hash"]
        return True, None
