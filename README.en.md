# AppSec Pre-Go-Live Kit (v2.0)

[![CI](https://github.com/GabrieelMelo97/appsec-pre-golive-kit/actions/workflows/ci.yml/badge.svg)](https://github.com/GabrieelMelo97/appsec-pre-golive-kit/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![Standards](https://img.shields.io/badge/OWASP-2025%2F2026%20%7C%20ASVS%205.0-red.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

**[Português (BR)](./README.md) · English**

> **TL;DR:** Production-grade Pre-Go-Live Security Checklist (**26 sections, 87 release-blocking controls**) paired with a plug-and-play **AI Agent Skill (`appsec-vuln-reference`)** — built for the 2026 threat landscape where autonomous LLM agents attack APIs, solve CAPTCHAs, automate N-day patch diffing, and exploit AI-built apps at machine speed.

---

## Why This Exists

Building APIs and full-stack apps with AI coding assistants takes hours now — shipping them **securely** is still the bottleneck.

Most security checklists assume a human attacker or signature-based scanners. In 2026, offensive agents routinely:
- Bypass classic CAPTCHAs and IP-only rate limits using multimodal LLMs and rotating residential proxies.
- Run automated patch diffing on public CVEs and exploit N-days in **hours**, not weeks.
- Read frontend bundles, API schemas, and verbose error messages to chain business logic flaws.
- Abuse **slopsquatting** (LLM-hallucinated packages) and **deepfake/vishing** against support teams to reset MFA.

This repository gives engineering teams **two CI-synchronized artifacts** (not a replacement for human review or pentesting, but a practical guardrail to stop critical mistakes before deploy):

1. **Pre-Go-Live Checklist (`checklist/checklist-seguranca-pre-go-live.md`):** 26 sections organized into **3 progressive risk profiles** so standard web apps never drown in banking bureaucracy.
2. **Agent Skill (`skill/appsec-vuln-reference/`):** Drop-in skill for AI coding agents (Antigravity, Claude Code, Cursor, etc.) with OWASP 2025/2026 taxonomies, CWE Top 25, ASVS 5.0, numeric reference parameters (NIST 800-63B-4, Argon2id, RFC 9700), and vulnerability triage/verification playbooks.

---

## 30-Second Skill Install

```bash
# Clone and install the Agent Skill (macOS / Linux)
git clone --depth 1 https://github.com/GabrieelMelo97/appsec-pre-golive-kit.git /tmp/appsec-kit && \
  cp -r /tmp/appsec-kit/skill/appsec-vuln-reference ~/.gemini/config/skills/appsec-vuln-reference
```

```powershell
# Windows PowerShell
git clone --depth 1 https://github.com/GabrieelMelo97/appsec-pre-golive-kit.git $env:TEMP\appsec-kit;
Copy-Item -Recurse -Force $env:TEMP\appsec-kit\skill\appsec-vuln-reference "$HOME\.gemini\config\skills\appsec-vuln-reference"
```

---

## Architecture & Tiered Risk Profiles

```mermaid
flowchart TD
    A[New App / Pre-Go-Live Release] --> B{Risk Profile}

    B -->|Profile A: Web / API| C[Core AppSec: Sections 1 to 17 + 21]
    C --> C1[Conditional: 18 Mobile · 19 PCI · 20 LLM/MCP]

    B -->|Profile B: FinTech / Balances| D[Profile A + Financial Annex: Sections 22 to 25]
    D --> D1[KYC NIST 800-63A-4 · Ledger · Fraud Engine · PAM/HSM]

    B -->|Profile C: Critical Financial / Pix| E[Profile B + Section 26]
    E --> E1[Pix · DICT · Precautionary Block · MED · BCB Governance]

    C1 --> F[Release Gate + Verifiable Evidence]
    D1 --> F
    E1 --> F

    G[Agent Skill: appsec-vuln-reference] -.->|Triage, Taxonomies, Parameters & Retesting| F
    H[CI Validator: scripts/validate_kit.py] -.->|Enforces 26/26 Parity & Zero Secrets| G
```

| Profile | Target Systems | Mandatory Sections |
| :--- | :--- | :--- |
| **Profile A — Web/API** | Web apps, SaaS, and APIs without direct money movement | **1–17** (+ 18 Mobile, 19 Card/PCI, 20 LLM/Agents if applicable) and **21** |
| **Profile B — Financial** | Digital accounts, ledgers, balances, credit, payments | Profile A + **22–25** (KYC/ATO, Ledger/Reconciliation, Fraud Engine/KPIs, PAM/HSM) |
| **Profile C — Critical / Pix** | Brazilian Pix participants, integrators & settlement systems | Profile B + **26** (DICT, Precautionary Block, MED, BCB Governance) |

---

## What's Covered (2026 Highlights)

- **Anti-Autonomous Attacker Controls:** Rate limiting by **JA4 fingerprint**, session, account, and ASN; behavioral/cryptographic anti-automation + Mobile **App Attestation**; `< 24 h` SLA for internet-exposed CISA KEV + virtual patching/kill switch; package quarantine (`3–7 days`) against **slopsquatting**; WAF session-level lockout against iterative LLM bypass loops; **canary tokens / deception**; anti-deepfake MFA recovery.
- **Full API Security:** Edge schema validation (`additionalProperties: false`); M2M **mTLS** / audience-scoped tokens (never trust raw `X-User-Id`/`X-Tenant-Id`); **GraphQL** batching/alias limits, disabled *field suggestions*, and persisted queries; **gRPC** hardening; outbound webhook anti-SSRF/DNS-rebinding; hashed client API keys with identifiable prefixes; shadow/zombie API discovery.
- **LLM, Agentic & MCP Security:** Deterministic architectural defenses against prompt injection; Markdown image exfiltration blocking (strict CSP `img-src`); DLP + Zero Data Retention (`LLM02`); schema pinning against **MCP Tool Poisoning / Rug Pulls**; agent kill switch, max-iteration circuit breakers, and immutable trajectory telemetry (`ASI10`).
- **Financial Security Annex (Profiles B/C):** Liveness/anti-injection KYC (**NIST SP 800-63A-4**); double-entry **ledger integrity** & automated reconciliation; fail-closed deterministic + behavioral fraud engine; **PAM / Just-in-Time / HSM**; operational KPIs (**MTTD, MTTC, ATO rate, FP/FN**).

---

## Architecture Decision Records (ADRs)

- **[ADR-001](./docs/adr/001-tiered-security-profiles-abc.md):** Why tiered Profiles (A/B/C) instead of a monolithic checklist.
- **[ADR-002](./docs/adr/002-defense-against-autonomous-llm-attackers.md):** Shifting threat models from human/scanner attackers to autonomous LLM agents.
- **[ADR-003](./docs/adr/003-verifiable-controls-and-regulatory-hygiene.md):** Verifiable architectural controls, `(a confirmar)` epistemic hygiene for restricted/changing regulations, and CI-enforced parity.

---

## Local Validation (Zero External Dependencies)

```bash
git clone https://github.com/GabrieelMelo97/appsec-pre-golive-kit.git
cd appsec-pre-golive-kit

# Validate 26/26 checklist <-> skill parity, frontmatter, and secret hygiene
python scripts/validate_kit.py
python -m unittest discover -s tests -v
```

---

## Standards & References

OWASP Top 10:2025 · OWASP ASVS 5.0.0 · OWASP API Security Top 10 2023 · OWASP Top 10 for LLM Applications 2026 · OWASP Top 10 for Agentic Applications 2026 · OWASP CI/CD Top 10 · OWASP Kubernetes Top 10 2025 · OWASP Non-Human Identities Top 10 2025 · OWASP MASVS · MITRE CWE Top 25 2025 · NIST SP 800-63A-4 & 800-63B-4 · NIST CSF 2.0 · IETF RFC 9700 · CIS GCP v3.0 · CISA KEV · PortSwigger Top 10 Web Hacking Techniques 2025 · Verizon DBIR 2026 · PCI DSS 4.0.1 · Central Bank of Brazil (Pix/DICT/MED) · LGPD (ANPD Res. 15/2024).
