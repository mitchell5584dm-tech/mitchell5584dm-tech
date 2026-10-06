"""Configuration. Default is air-gap mode with local tiers only."""
from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path


@dataclass(frozen=True)
class Tier:
    name: str
    endpoint: str  # OpenAI-compatible base URL, e.g. http://127.0.0.1:8080/v1
    model: str
    external: bool = False


@dataclass
class Config:
    mode: str = "airgap"  # "airgap" | "connected"
    ledger_path: str = "arcana_llm_ledger.jsonl"
    large_task_tokens: int = 6000  # above this, prefer tier2 when configured
    tiers: dict[str, Tier] = field(default_factory=dict)


def default_config() -> Config:
    return Config(
        tiers={
            "tier1": Tier("tier1", "http://127.0.0.1:8080/v1", "local-small"),
            "tier2": Tier("tier2", "http://127.0.0.1:8081/v1", "local-large"),
        }
    )


def load_config(path: str | None) -> Config:
    if not path:
        return default_config()
    raw = json.loads(Path(path).read_text(encoding="utf-8"))
    tiers = {n: Tier(name=n, **t) for n, t in raw.get("tiers", {}).items()}
    return Config(
        mode=raw.get("mode", "airgap"),
        ledger_path=raw.get("ledger_path", "arcana_llm_ledger.jsonl"),
        large_task_tokens=raw.get("large_task_tokens", 6000),
        tiers=tiers,
    )
