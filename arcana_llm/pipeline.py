"""Ask a question over evidence chunks with routing, policy, grounding and audit."""
from __future__ import annotations

from . import BANNER
from .backend import OpenAICompatBackend
from .config import Config
from .gateway import check_request
from .grounding import Chunk, build_messages, parse_claims, verify_claims
from .injection import scan
from .ledger import Ledger, canonical, sha256_hex
from .router import route

PARAMS = {"temperature": 0.0, "seed": 0, "max_tokens": 1024}


def ask(cfg: Config, case_id: str, question: str, chunks: list[Chunk], *,
        task: str = "qa", tier_name: str | None = None, backend=None) -> dict:
    messages = build_messages(question, chunks)
    est_tokens = sum(len(m["content"]) for m in messages) // 4
    tier = cfg.tiers[tier_name or route(cfg, task, est_tokens)]
    check_request(cfg, tier, contains_evidence=True)  # raises PolicyError
    backend = backend or OpenAICompatBackend(tier)

    flags = {c.chunk_id: hits for c in chunks if (hits := scan(c.text))}
    raw = backend.chat(messages, **PARAMS)
    result = verify_claims(parse_claims(raw), chunks)

    Ledger(cfg.ledger_path).append({
        "event": "llm_call",
        "case_id": case_id,
        "tier": tier.name,
        "model": tier.model,
        "params": PARAMS,
        "prompt_sha256": sha256_hex(canonical(messages)),
        "evidence": [{"chunk_id": c.chunk_id, "sha256": c.sha256} for c in chunks],
        "output_sha256": sha256_hex(raw.encode("utf-8")),
        "coverage": result["coverage"],
        "rejected": len(result["rejected"]),
        "schema_ok": result["schema_ok"],
        "chunk_id_repairs": result["chunk_id_repairs"],
        "injection_flags": flags,
    })
    return {"banner": BANNER, "tier": tier.name, "injection_flags": flags, **result}
