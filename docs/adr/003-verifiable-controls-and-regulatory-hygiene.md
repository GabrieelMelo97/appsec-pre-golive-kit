# ADR-003: Controles Arquiteturais Verificáveis e Higiene Epistêmica em Normativos

- **Status:** Aceito
- **Data:** 2026-12-13

## Contexto

Dois antipadrões recorrentes invalidam checklists de segurança em produção e auditorias:

1. **Bloqueantes inverificáveis:** Exigir *"o modelo nunca sofrerá prompt injection"* é tecnicamente impossível de garantir de forma determinística no nível do LLM.
2. **Citação normativa sem verificação primária:** Normas restritas (PCI DSS 4.0.1) ou de alta rotatividade (resoluções e manuais operacionais do Banco Central do Brasil) frequentemente têm prazos e subitens alterados. Citar valores de memória como verdade absoluta gera risco de não conformidade.

## Decisão

1. **Reescrever bloqueantes de IA como controles arquiteturais determinísticos:** Em vez de exigir imunidade do modelo, exigir separação entre dados não confiáveis e controle de fluxo, validação determinística de parâmetros de ferramentas fora do LLM, pinning de schemas MCP, *kill switch* (ASI10) e bloqueio de renderização automática de imagens externas contra exfiltração via Markdown.
2. **Higiene epistêmica explícita (`(a confirmar)`):** Todo subitem oriundo de norma restrita (PCI DSS) ou sujeito a atualização frequente (prazos/resoluções do BCB) é explicitamente marcado com `(a confirmar)` para obrigar a conferência na fonte oficial antes de auditoria.
3. **Validação automatizada de paridade (CI):** Um script determinístico (`scripts/validate_kit.py`) e uma suíte `pytest` garantem que o checklist humano (`checklist/`) e a skill de agente (`skill/appsec-vuln-reference/`) mantenham exatamente as mesmas 26 seções, metadados válidos e zero segredos vazados.

## Alternativas Consideradas

1. **Manter texto genérico sem validação por CI:** Rejeitada porque o checklist e a skill inevitavelmente divergiriam após poucas edições.
2. **Omitir completamente PCI DSS e BCB:** Rejeitada porque deixar o time sem ponto de partida em pagamentos/Pix cria pontos cegos piores do que sinalizar o que precisa de conferência oficial.

## Consequências & Trade-offs

- **Positivas:** Todo bloqueante passa a ser testável com evidência objetiva; alta credibilidade técnica perante auditores e times de compliance.
- **Negativas / Riscos:** Requer disciplina para atualizar ambos os arquivos (checklist e skill) em conjunto — mitigado automaticamente pelo gate de CI no GitHub Actions.
