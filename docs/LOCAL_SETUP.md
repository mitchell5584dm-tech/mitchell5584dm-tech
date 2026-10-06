# Local LLM setup (Arcana-Forensics)

Scaffold for the design in [HYBRID_LLM_DESIGN.md](HYBRID_LLM_DESIGN.md). Python 3.10+, standard
library only. Everything runs on loopback; nothing here makes an outbound connection.

**Tested:** the unit tests (`python3 -m unittest discover -s tests -t .`) and an end-to-end run
against a *fake* loopback server. **Not tested:** a real model. Run the steps below on your
hardware and report what you see before relying on the output.

## 1. Run a local model server

Either tool exposes the OpenAI-compatible API the client expects.

llama.cpp (offline once the GGUF file is on disk):

```
llama-server -m /path/to/model.gguf --host 127.0.0.1 --port 8080
```

Ollama:

```
ollama serve        # listens on 127.0.0.1:11434
```

For Ollama, set the tier endpoint to `http://127.0.0.1:11434/v1` and `model` to the pulled model name.
Always bind to `127.0.0.1`. The gateway refuses any non-loopback endpoint in airgap mode.

## 2. Configure tiers

`arcana_llm.json` (omit `--config` to use the defaults: airgap, tier1 on :8080, tier2 on :8081):

```json
{
  "mode": "airgap",
  "ledger_path": "arcana_llm_ledger.jsonl",
  "tiers": {
    "tier1": {"endpoint": "http://127.0.0.1:8080/v1", "model": "local-small"},
    "tier2": {"endpoint": "http://127.0.0.1:8081/v1", "model": "local-large"}
  }
}
```

There is no tier3 by default. Even if you add an `"external": true` tier, airgap mode blocks it,
and evidence is never sent to an external tier in any mode.

## 3. Verify the model bundle

Put the weights and a `manifest.json` in one folder:

```json
{"name": "my-model", "version": "1", "license": "...", "base_model": "...",
 "quantisation": "Q4_K_M", "prompt_template_version": "1",
 "files": [{"path": "model.gguf", "sha256": "<sha256 of the file>"}]}
```

```
python3 -m arcana_llm verify-bundle bundles/my-model/manifest.json
```

This checks file hashes only. **Signature verification is not implemented yet.**

## 4. Ask a question over evidence

```
python3 -m arcana_llm --config arcana_llm.json ask --case CASE-001 \
    --question "What failed logins occurred?" evidence/auth.log
```

Output is a JSON draft with `supported` claims (each with an exact quote and chunk id), `rejected`
claims with reasons, a `coverage` score, and any `injection_flags`. Exit code 2 means policy blocked
the request.

## 5. Audit

Every call appends a hash-chained record (model, params, prompt hash, evidence chunk hashes, output
hash, coverage). Raw evidence text is not written to the ledger.

```
python3 -m arcana_llm --config arcana_llm.json verify-ledger
```

## What it does and does not do

- Does: loopback-only policy, tier routing, cite-or-abstain with exact-quote and number checks,
  heuristic injection flags, tamper-evident call log, bundle hash check.
- Does not: guarantee the model's answer is right (it filters unsupported claims, and a supported
  quote can still be misread), catch all injections (the detector is regex-based), sign bundles,
  encrypt the ledger, or write to the flagship custody ledger. The ledger is plain JSONL and
  single-writer.
- Output is an analyst aid. A human examiner reviews it before it goes in a report.
