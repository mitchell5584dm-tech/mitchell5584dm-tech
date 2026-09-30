# Repo audit — 2026-09-30

Read-only audit of all 15 repos. Nothing has been changed, pushed, archived or deleted yet.

## Verdicts

| Repo | What it is | Verdict |
|---|---|---|
| 00Arcana-Forensic00/00Arcana-Forensic00 | Rust acquire/vault/custody + Python recon, CI, Cloudflare Pages site, Stripe links | **KEEP — flagship.** Canonical home for everything Arcana |
| arcana-forensics-suite | Flask + Stripe webhook licensing app, ~10 duplicate HTML store pages | **SALVAGE**, then retire. Keep `app.py` webhook/HMAC licensing logic. Drop duplicate pages, `old_sales_index.html`, `__pycache__` |
| Security-Operations-Forensics-Toolkit | Near-duplicate of the suite (same app.py, pages) plus free Linux triage and credential_auditor | **MERGE** into the suite/flagship, then archive |
| alpha-inventory | FastAPI FIFO inventory, 4/4 tests pass | **KEEP as a separate product.** Needs cleanup: 68 MB of committed `build/` and `dist/`, `nohup.out` |
| arcana-suite | Flask OSINT/mobile API; Stripe links are still `YOUR_*_LINK` placeholders; tests fail to collect | **SALVAGE** `reliability_shield` and `pain_point_resolver` ideas; drop the rest |
| forensics-orchestrator | 71-line `main.py`; README promises much more | **MERGE** into the flagship as a `tools/` script |
| LinuxForensics | PowerShell + Tk GUI browser-history collector | **MERGE** into the flagship as a module |
| income-os | Static "Brevard Local Presence Kit" $29 | **UNRELATED to Arcana.** Keep or archive, your call |
| aperture-arcana | Grok export: TanStack app with Vercel build output committed | **KEEP only if Aperture is a real product.** Strip `.grok/` and `.vercel/` |
| ivory-orchid-lagoon-summit | Older Grok export of the same app as aperture-arcana | **DISCARD** (superseded, strict subset) |
| all-in-one-suite, moto-g-stylus-linux | README-only; claims "200+ parsers / 40+ OSINT" that no repo in the account contains | **DISCARD** |
| ai-brand-backend, Trust_Anchor | Empty (title only) | **DISCARD** |
| mitchell5584dm-tech (this repo) | Profile README + broken mirror workflow | **KEEP**, fix |

## Stripe findings
1. **Pricing is contradictory.** The profile and small repos say **$45 lifetime**, and the moto README says "$35/$39/$45". The suite's live link is a **$99/yr** "CredentialAuditor Pro" trial. The flagship says **$3,500/yr** and **$35,000/yr**. One customer-facing price list is needed.
2. One Payment Link (`…5kQ14m…`) is hardcoded about 86 times across 10 pages. Changing it means 10 edits.
3. The Pro script says it "checks Stripe license via buy.stripe.com". A Payment Link cannot verify a license, so this claim is false.
4. `arcana-suite/stripe/payment_links.md` still has `YOUR_SCOUT_LINK` placeholders.
5. `arcana-forensics-suite/licenses.db` is committed. It holds 4 license rows, including customer emails and Stripe transaction IDs, in a private repo. It should be removed from git history.
6. The webhook verifies signatures by hand. Replace with `stripe.Webhook.construct_event`, which the `stripe` package already in requirements provides.
7. No literal keys or secrets were found in any repo (pattern scan).
8. I have no Stripe connector in this session, so I could not check the live dashboard: whether the links are active, their amounts, or the webhook status.

## Marketing findings
- The brand is inconsistent: Arcana-Forensics, ARCANA, RetireSec, arcana-forensics.org and .com.
- `all-in-one-suite` and the profile claim "200+ parsers / 40+ OSINT modules". The code in the account doesn't support that. Either remove the claim or substantiate it.
- "Defensible reports" and "Daubert-ready" wording sits beside the flagship's own honest "known gaps" list. Keep the flagship's honesty and drop the stronger claims.
- Profile links point to 7 repos, 4 of them empty or duplicated.

## Performance findings
- `alpha-inventory`: 68 MB of build output in git.
- `arcana-forensics-suite`: a 1.1 MB JPG poster, 10 duplicate HTML pages, and a committed `__pycache__`.
- Flagship: `vendor/` and `offline_cache/` hold two copies of the same crates, about 150 MB.
- Both Grok exports commit their `.vercel/output` bundles.

## Test results (run by me, today; not third-party)
- Flagship Rust: `cargo test --workspace --offline` passed (vault and KDF tests included).
- Flagship `recon` (Python): **collection error**, `pyo3_runtime.PanicException`. This looks like an environment/cryptography-package mismatch. It needs investigation, not a claim of "passing".
- alpha-inventory: 4 passed, 0 failed.
- arcana-suite backend: 4 test files fail at collection.

## Bugs in this repo
`.github/workflows/sync.yml` force-pushes to a malformed GitLab URL (`@://gitlab.com`). It has never worked. The same pattern is in `arcana-forensics-suite`.
