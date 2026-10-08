"""Policy gateway: enforced in code, not by prompt wording."""
from __future__ import annotations

from urllib.parse import urlparse

from .config import Config, Tier

LOOPBACK_HOSTS = {"127.0.0.1", "::1", "localhost"}


class PolicyError(Exception):
    pass


def check_request(cfg: Config, tier: Tier, contains_evidence: bool) -> None:
    host = urlparse(tier.endpoint).hostname or ""
    if tier.external:
        if contains_evidence:
            raise PolicyError("evidence must never be sent to an external tier")
        if cfg.mode == "airgap":
            raise PolicyError("external tiers are blocked in airgap mode")
    elif host not in LOOPBACK_HOSTS:
        raise PolicyError(f"local tier {tier.name} must use a loopback endpoint, got {host!r}")
    if cfg.mode == "airgap" and host not in LOOPBACK_HOSTS:
        raise PolicyError(f"airgap mode allows loopback endpoints only, got {host!r}")
