"""Pick the cheapest tier that fits. Evidence never routes to an external tier."""
from __future__ import annotations

from .config import Config

HEAVY_TASKS = {"narrative", "timeline"}


def route(cfg: Config, task: str, est_tokens: int) -> str:
    heavy = task in HEAVY_TASKS or est_tokens > cfg.large_task_tokens
    if heavy and "tier2" in cfg.tiers:
        return "tier2"
    if "tier1" in cfg.tiers:
        return "tier1"
    if "tier2" in cfg.tiers:
        return "tier2"
    raise LookupError("no local tier configured")
