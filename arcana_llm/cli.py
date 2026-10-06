"""python -m arcana_llm <command>"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from .bundle import verify_bundle
from .config import load_config
from .gateway import PolicyError
from .grounding import chunk_text
from .ledger import Ledger
from .pipeline import ask


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="arcana_llm")
    ap.add_argument("--config", help="JSON config (default: airgap, loopback tiers)")
    sub = ap.add_subparsers(dest="cmd", required=True)

    a = sub.add_parser("ask", help="question over text files, cite-or-abstain")
    a.add_argument("--case", required=True)
    a.add_argument("--question", required=True)
    a.add_argument("--task", default="qa")
    a.add_argument("--tier")
    a.add_argument("files", nargs="+")

    sub.add_parser("verify-ledger")
    b = sub.add_parser("verify-bundle")
    b.add_argument("manifest")

    args = ap.parse_args(argv)
    cfg = load_config(args.config)

    if args.cmd == "verify-ledger":
        ok, bad = Ledger(cfg.ledger_path).verify()
        print("ledger OK" if ok else f"ledger TAMPERED at record {bad}")
        return 0 if ok else 1
    if args.cmd == "verify-bundle":
        problems = verify_bundle(args.manifest)
        print("bundle OK" if not problems else "\n".join(problems))
        return 0 if not problems else 1

    chunks = []
    for f in args.files:
        chunks += chunk_text(Path(f).name, Path(f).read_text(encoding="utf-8", errors="replace"))
    try:
        out = ask(cfg, args.case, args.question, chunks, task=args.task, tier_name=args.tier)
    except PolicyError as e:
        print(f"blocked by policy: {e}", file=sys.stderr)
        return 2
    print(json.dumps(out, indent=2, ensure_ascii=False))
    return 0
