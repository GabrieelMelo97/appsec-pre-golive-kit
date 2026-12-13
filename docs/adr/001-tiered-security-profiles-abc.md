# ADR-001: Arquitetura em Perfis de Risco (A, B e C) em vez de Checklist Monolítico

- **Status:** Aceito
- **Data:** 2026-12-13

## Contexto

Ao expandir o checklist de segurança de aplicações (AppSec) para cobrir operações financeiras (KYC, ledger, motor antifraude, PAM/HSM e Pix/DICT/MED), o volume de controles cresceria para mais de 200 itens adicionais se fossem aplicados indiscriminadamente a qualquer aplicação web. Checklists excessivamente longos geram fadiga operacional e incentivam o *checkbox theater* (marcar itens sem verificação real).

## Decisão

Estruturar o kit em **três perfis progressivos e cumulativos**:

- **Perfil A — Web/API Geral:** Seções 1–17 (+ 18 Mobile, 19 Cartão, 20 LLM/Agentes quando aplicáveis) e Seção 21.
- **Perfil B — Financeiro (contas, saldos, crédito, pagamentos):** Perfil A + Seções 22–25 (KYC/NIST 800-63A-4, Ledger/Reconciliação, Motor Antifraude/Indicadores e PAM/HSM).
- **Perfil C — Financeiro Crítico / Pix:** Perfil B + Seção 26 (Pix, DICT, bloqueio cautelar, MED e governança regulatória BCB).

Além disso, controles financeiros foram redigidos sem duplicar o Core (Seções 1–21).

## Alternativas Consideradas

1. **Checklist único obrigatório para todos os projetos:** Rejeitada por impor overhead regulatório (ex.: DICT/MED) a SaaS ou APIs internas sem movimentação de dinheiro.
2. **Dois repositórios separados (AppSec vs FinSec):** Rejeitada porque sistemas financeiros precisam exatamente da fundação de AppSec (IDOR, SSRF, supply chain, LLM) combinada aos controles de ledger e antifraude — separar causaria deriva (*drift*) entre os documentos.

## Consequências & Trade-offs

- **Positivas:** Mantém o Core enxuto para times de produto comuns e entrega profundidade bancária quando há dinheiro real em jogo.
- **Negativas / Riscos:** Exige classificação correta do perfil antes do início do projeto; mitigado exigindo aprovação formal do perfil na modelagem de ameaças (STRIDE, Seção 21).
