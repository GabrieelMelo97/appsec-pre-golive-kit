# AppSec Pre-Go-Live Kit (v2.0)

[![CI](https://github.com/GabrieelMelo97/appsec-pre-golive-kit/actions/workflows/ci.yml/badge.svg)](https://github.com/GabrieelMelo97/appsec-pre-golive-kit/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![Standards](https://img.shields.io/badge/OWASP-2025%2F2026%20%7C%20ASVS%205.0-red.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

**Português (BR) · [English](./README.en.md)**

> **Resumo Executivo:** Kit completo de segurança pré-go-live (**26 seções, 87 controles bloqueantes**) + **Agent Skill (`appsec-vuln-reference`)** pronta para uso em agentes de engenharia, combinando AppSec moderno (OWASP 2025/2026, ASVS 5.0, APIs REST/GraphQL/gRPC/M2M), defesa contra **atacantes usando LLMs/agentes autônomos**, segurança de **LLMs/Agentes/MCP** e um **Anexo Financeiro modular (Perfis A/B/C)** para fintechs, ledger, antifraude e Pix.

---

## 1. Contexto de Negócio & Problema

- **Cenário:** Em 2026, a barreira de custo para ataques sofisticados despencou. Agentes autônomos com LLMs multimodais fazem reconhecimento semântico em APIs, resolvem CAPTCHAs tradicionais, automatizam *patch diffing* de N-days em horas, exploram *slopsquatting* na supply chain e executam *vishing/deepfake* contra equipes de suporte.
- **Dor Principal:** Checklists tradicionais ou ficam presos a dogmas antigos (ex.: troca periódica de senha), ou ignoram o modelo de ameaça de atacantes com IA, ou se tornam manuais burocráticos desconectados do fluxo de revisão de código e agentes de engenharia.
- **Objetivo do Kit:**
  - Fornecer uma **porta de aprovação técnica acionável** (separando claramente o que é **Bloqueante** do restante).
  - Evitar *checkbox theater* usando **3 Perfis progressivos (A, B e C)** conforme o risco do sistema.
  - Entregar o mesmo conhecimento em formato **machine-readable (Agent Skill)** para triagem de vulnerabilidades, code review e threat modeling com agentes de IA — validado continuamente por CI para nunca sair de sincronia.

---

## 2. Arquitetura do Kit & Perfis de Aplicação

```mermaid
flowchart TD
    A[Nova Aplicação / Release Pré-Go-Live] --> B{Classificação de Perfil}

    B -->|Perfil A: Web / API Geral| C[Core AppSec: Seções 1 a 17 + 21]
    C --> C1[Condicionais: 18 Mobile · 19 PCI · 20 LLM/MCP]

    B -->|Perfil B: Financeiro / Contas / Saldos| D[Perfil A + Anexo Financeiro: Seções 22 a 25]
    D --> D1[KYC NIST 800-63A-4 · Ledger · Antifraude · PAM/HSM]

    B -->|Perfil C: Financeiro Crítico / Pix| E[Perfil B + Seção 26]
    E --> E1[Pix · DICT · Bloqueio Cautelar · MED · Governança BCB]

    C1 --> F[Gate de Validação + Evidências]
    D1 --> F
    E1 --> F

    G[Agent Skill: appsec-vuln-reference] -.->|Triagem, Taxonomias, Parâmetros & Reteste| F
    H[CI Validator: scripts/validate_kit.py] -.->|Garante paridade 26/26 & zero secrets| G
```

### Matriz de Perfis

| Perfil | Escopo de Aplicação | Seções Obrigatórias |
| :--- | :--- | :--- |
| **Perfil A — Web/API** | Aplicações web, SaaS e APIs sem movimentação financeira direta | **1–17** (+ 18 Mobile, 19 Cartão, 20 LLM/Agentes se aplicável) e **21** |
| **Perfil B — Financeiro** | Contas digitais, saldos, crédito, pagamentos e dados financeiros | Perfil A + **22–25** (KYC/ATO, Ledger, Antifraude/Indicadores, PAM/HSM) |
| **Perfil C — Financeiro Crítico / Pix** | Participantes ou integradores Pix e liquidação de alto impacto | Perfil B + **26** (DICT, Bloqueio Cautelar, MED, Res. Conjunta 6/2023) |

---

## 3. Principais Diferenciais Técnicos (2026)

| Dimensão | Controles Incorporados |
| :--- | :--- |
| **Defesa contra Atacantes com LLM** | Rate limiting por fingerprint TLS/HTTP (**JA4**), sessão e ASN; anti-automação comportamental/criptográfica (além de CAPTCHA); **App Attestation** (Play Integrity / App Attest); SLA **< 24 h** para CISA KEV + *virtual patching*; quarentena **anti-slopsquatting** (`3–7 dias`); bloqueio de loop de bypass no WAF; **canary tokens / deception**; recuperação de MFA **anti-deepfake/vishing**. |
| **Segurança Completa de APIs** | Validação estrita de schema (`additionalProperties: false`); M2M com **mTLS** / tokens `aud`-restritos (proibindo confiar em `X-User-Id`/`X-Tenant-Id` crus); **GraphQL** (limites de *batching/aliases*, desligar *field suggestions*, *persisted queries*); **gRPC**; webhooks *outbound* anti-SSRF/DNS rebinding; API keys de clientes com hash/escopo/prefixo; detecção de *shadow/zombie APIs*. |
| **LLM, Agentes & MCP** | Controles arquiteturais determinísticos contra prompt injection; bloqueio de exfiltração via Markdown/imagens (CSP `img-src`); **DLP + Zero Data Retention** (`LLM02`); pinning de schemas contra **MCP Tool Poisoning / Rug Pulls**; kill switch, limite de iterações e telemetria imutável de trajetória (`ASI10`). |
| **Anexo Financeiro (Perfis B/C)** | KYC/liveness anti-injeção (**NIST SP 800-63A-4**); integridade de **ledger** (partidas dobradas, autorização vinculada ao destinatário/valor, reconciliação); motor antifraude determinístico + comportamental (*fail-closed*); **PAM / Just-in-Time / HSM**; **Pix, DICT, MED** e indicadores operacionais (**MTTD, MTTC, ATO, FP/FN**). |

---

## 4. Decisões Arquiteturais & Trade-offs (ADRs)

As decisões de design deste kit estão documentadas em [`docs/adr/`](./docs/adr/):

- **[ADR-001](./docs/adr/001-tiered-security-profiles-abc.md):** Arquitetura em Perfis de Risco (A, B e C) em vez de checklist monolítico.
- **[ADR-002](./docs/adr/002-defense-against-autonomous-llm-attackers.md):** Mudança de modelo de ameaça para atacantes com LLMs e agentes autônomos.
- **[ADR-003](./docs/adr/003-verifiable-controls-and-regulatory-hygiene.md):** Controles arquiteturais verificáveis, higiene epistêmica `(a confirmar)` e paridade via CI.

---

## 5. Estrutura do Repositório

```text
.
├── .github/workflows/ci.yml                 # CI: ruff + validador de paridade + pytest
├── checklist/
│   └── checklist-seguranca-pre-go-live.md   # Checklist completo v2.0 (26 seções, Perfis A/B/C)
├── skill/
│   └── appsec-vuln-reference/               # Agent Skill pronta para instalação
│       ├── SKILL.md                         # Instruções, gatilhos e regras de evidência
│       └── references/
│           ├── checklist.md                 # Mapa condensado com IDs ASVS/CWE/OWASP/CIS
│           ├── parameters.md                # Parâmetros numéricos (NIST, Argon2id, OAuth, SLAs, LGPD)
│           ├── taxonomies.md                # OWASP 2025/2026, CWE Top 25, ASVS 5.0, MASVS, K8s, NHI
│           └── triage.md                    # Rubrica de severidade, roteiros de verificação e falsos positivos
├── docs/adr/                                # Architecture Decision Records (ADRs)
├── scripts/validate_kit.py                  # Validador determinístico de paridade e higiene
├── tests/test_validate_kit.py               # Suíte pytest
├── Makefile                                 # Comandos padronizados (validate, lint, test, package)
└── pyproject.toml                           # Configuração Python, Ruff e Pytest
```

---

## 6. Como Usar & Validar Localmente (Quickstart)

### Uso direto do Checklist
Abra [`checklist/checklist-seguranca-pre-go-live.md`](./checklist/checklist-seguranca-pre-go-live.md), defina o perfil da aplicação (**A**, **B** ou **C**) e valide todos os itens **Bloqueante** anexando evidência verificável antes do go-live.

### Instalação da Agent Skill (`appsec-vuln-reference`)
Copie a pasta `skill/appsec-vuln-reference` para o diretório de skills do seu agente (ex.: `~/.gemini/config/skills/` ou `.agents/skills/`). A skill passa a guiar análises de vulnerabilidade, code reviews, triagem de SAST/DAST e threat modeling com citações exatas de OWASP/CWE/ASVS.

### Validação automatizada local (Linux/macOS ou Windows PowerShell)

```bash
# 1. Clonar o repositório
git clone https://github.com/GabrieelMelo97/appsec-pre-golive-kit.git
cd appsec-pre-golive-kit

# 2. Validar localmente (zero dependências externas)
python scripts/validate_kit.py
python -m unittest discover -s tests -v

# 3. Opcional: rodar lint e pytest
pip install pytest ruff
ruff check scripts tests
pytest -v
```

---

## 7. Referências & Padrões

OWASP Top 10:2025 · OWASP ASVS 5.0.0 · OWASP API Security Top 10 2023 · OWASP Top 10 for LLM Applications 2026 · OWASP Top 10 for Agentic Applications 2026 · OWASP CI/CD Top 10 · OWASP Kubernetes Top 10 2025 · OWASP Non-Human Identities Top 10 2025 · OWASP MASVS · MITRE CWE Top 25 2025 · NIST SP 800-63A-4 & 800-63B-4 · NIST CSF 2.0 · IETF RFC 9700 · CIS GCP Foundation Benchmark v3.0 · CISA KEV & Secure by Design · PortSwigger Top 10 Web Hacking Techniques 2025 · Verizon DBIR 2026 · PCI DSS 4.0.1 · Banco Central do Brasil (Pix/DICT/MED/Res. BCB 142/2021/Res. Conjunta 6/2023) · ANPD Res. CD/ANPD 15/2024.
