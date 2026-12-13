# ADR-002: Mudança de Modelo de Ameaça para Atacantes com LLMs e Agentes Autônomos

- **Status:** Aceito
- **Data:** 2026-12-13

## Contexto

Checklists clássicos de AppSec assumem um atacante humano ou scanners baseados em assinaturas. Em 2026, atacantes utilizam agentes autônomos com LLMs multimodais capazes de:

1. Resolver CAPTCHAs tradicionais e rotacionar proxies residenciais para contornar rate limit por IP.
2. Fazer *patch diffing* automático em repositórios públicos e explorar N-days em horas (não semanas).
3. Ler bundles JS/schemas de API e encadear falhas de lógica de negócio automaticamente.
4. Mutar payloads iterativamente até encontrar bypasses de WAF.
5. Explorar *slopsquatting* (pacotes alucinados por LLMs) e *deepfake/vishing* contra helpdesk para resetar MFA.

## Decisão

Incorporar controles específicos anti-agentes ofensivos diretamente no Core (Seções 1, 6, 12, 14, 15, 18 e 21), incluindo:

- Rate limiting por **fingerprint TLS/HTTP (JA4), conta, sessão e ASN**, não só por IP.
- Substituição da confiança exclusiva em CAPTCHA clássico por sinais comportamentais/criptográficos (*Private Access Tokens*, *App Attestation*).
- SLA `< 24 h` para CVEs no catálogo **CISA KEV** expostos à internet + capacidade de mitigação imediata (*virtual patching* / *kill switch*) e monitoramento contínuo de SBOM.
- Quarentena de idade mínima de pacotes novos (`3–7 dias`) contra *slopsquatting* e governança de servidores MCP no ambiente de dev.
- Bloqueio por sessão no WAF após tentativas repetidas de bypass + **canary tokens / deception** para detecção em minutos.
- Recuperação de MFA resistente a deepfake/vishing (sem reset via telefone/chat simples; chave FIDO2 de backup ou *cooldown* de 24–48 h).

## Alternativas Consideradas

1. **Confiar apenas em WAF e CAPTCHA na borda:** Rejeitada por ser facilmente contornada por agentes multimodais e mutação iterativa de payloads.
2. **Tratar segurança de IA apenas na Seção 20 (quando a app usa LLM):** Rejeitada porque mesmo aplicações sem nenhum LLM são alvos de agentes ofensivos.

## Consequências & Trade-offs

- **Positivas:** Eleva drasticamente o custo de ataque automatizado e reduz a janela de detecção/contenção de horas para minutos.
- **Negativas / Riscos:** Maior complexidade operacional (telemetria JA4, quarentena de pacotes e *cooldown* de recuperação de MFA podem gerar atrito com usuários/devs se mal calibrados); mitigado com métricas de falsos positivos e políticas claras de exceção.
