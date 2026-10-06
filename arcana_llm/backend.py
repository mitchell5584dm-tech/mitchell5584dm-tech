"""Model backends. Real one speaks the OpenAI-compatible chat API that
llama.cpp's llama-server and Ollama both expose on loopback."""
from __future__ import annotations

import json
import urllib.request

from .config import Tier


class OpenAICompatBackend:
    def __init__(self, tier: Tier, timeout: float = 120.0):
        self.tier = tier
        self.timeout = timeout

    def chat(self, messages: list[dict], *, temperature: float = 0.0, seed: int = 0,
             max_tokens: int = 1024) -> str:
        body = json.dumps({
            "model": self.tier.model,
            "messages": messages,
            "temperature": temperature,
            "seed": seed,
            "max_tokens": max_tokens,
        }).encode()
        req = urllib.request.Request(
            self.tier.endpoint.rstrip("/") + "/chat/completions",
            data=body, headers={"Content-Type": "application/json"},
        )
        # Bypass any system proxy: local models are reached directly on loopback.
        opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
        with opener.open(req, timeout=self.timeout) as resp:
            return json.loads(resp.read())["choices"][0]["message"]["content"]


class MockBackend:
    """Deterministic stand-in for tests and `selftest`."""

    def __init__(self, reply: str):
        self.reply = reply
        self.calls: list[list[dict]] = []

    def chat(self, messages, **_):
        self.calls.append(messages)
        return self.reply
