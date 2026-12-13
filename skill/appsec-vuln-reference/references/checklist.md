# Checklist por área (com mapeamento)

[B] = bloqueante para go-live. Entre colchetes: ASVS / CWE / outra lista. Valores numéricos em `parameters.md`.
Perfis: **Perfil A (Web/API)** = 1–17 (+18/19/20 se aplicável) e 21; **Perfil B (Financeiro)** = A + 22–25; **Perfil C (Pix/Crítico)** = B + 26.

## 1. Autenticação
- [B] Rate limit em login, cadastro, reset, OTP, por conta, sessão, fingerprint (JA4) e origem; sem permitir travar conta alheia [6.3.1, 6.1.1 / CWE-307]
- [B] Hash Argon2id/scrypt/bcrypt/PBKDF2 com parâmetros mínimos [11.4.2 / CWE-916]
- [B] MFA obrigatório para admins e devs com acesso a código/CI-CD/nuvem, com opção resistente a phishing (passkey/FIDO2; chave física para admins de org) [6.3.3 / NIST AAL2-3]
- [B] Recuperação de MFA resistente a deepfake/vishing (sem reset por telefone/chat simples; exigir chave FIDO2 de backup ou dupla aprovação + quarentena de 24–48 h com alerta ao titular) [6.4.3]
- Senha: 15+ (8 com MFA), aceitar 64+, sem composição, sem rotação, blocklist, colar permitido [6.2.x]. Em escopo PCI DSS (CDE), prevalece o mais restritivo
- Sem enumeração de usuário (mensagem e tempo) [6.3.8 / CWE-204]
- Reset: token CSPRNG, uso único, curto, não contorna MFA [6.4.1, 6.4.3 / CWE-640]
- OTP ≥ 6 dígitos, ≤ 10 min, uso único, vinculado à requisição [6.5.x, 6.6.2]
- E-mail não é fator; SMS restrito com alternativa [6.3.6, 6.6.1]
- Rate limit de push [6.6.4]; aviso ao usuário de mudanças e tentativas suspeitas [6.3.5, 6.3.7]
- Sem conta/credencial padrão [6.3.2 / CWE-1392]; sem dicas/perguntas secretas [6.4.2]
- Anti-automação resistente a agentes multimodais (Private Access Tokens, desafio invisível/comportamental, proof-of-work adaptativo) após falhas seguidas em login, cadastro e reset; não confiar só em CAPTCHA clássico [6.3.1, 2.4.1]
- Detecção de credential stuffing distribuído (proxies rotativos): falhas em contas diferentes correlacionadas por fingerprint/ASN/comportamento geram bloqueio e alerta [6.3.1 / CWE-307]

## 2. Sessão e navegador
- [B] Sem segredo no bundle JS/HTML/source map [13.3.1 / CWE-798, CWE-540]
- [B] Cookie de sessão HttpOnly, Secure, SameSite, __Host-; nada em localStorage [3.3.x, 14.3.3 / CWE-1004, CWE-614]
- [B] Dado sensível nunca em URL [14.2.1 / CWE-598]
- Token CSPRNG ≥ 128 bits, novo no login, invalidado no logout [7.2.3, 7.2.4, 7.4.1 / CWE-384, CWE-613]
- Timeouts de inatividade e absoluto [7.3.x]; encerrar sessões na troca de fator e desativação [7.4.2, 7.4.3]
- Reautenticação para ação sensível [7.5.1]
- JWT: allowlist de alg, assinatura, exp/nbf/aud/iss, sem confiar em jku/x5u [9.1.x, 9.2.x / CWE-347]
- Retornar só campos usados [15.3.1 / API3]; no-store em resposta sensível [14.3.2]; nada para rastreadores [14.2.3]
- postMessage valida origem; sem JSONP [3.5.5, 3.5.6]
- `autocomplete="off"` em campos sensíveis (cartão, CPF); nunca em senha, que deve aceitar gerenciador [6.2.7]

## 3. Autorização
- [B] Checagem no servidor em toda rota [8.3.1 / CWE-862, A01]
- [B] IDOR/BOLA testado [8.2.2 / CWE-639, API1]
- [B] Isolamento de tenant [8.4.1]
- [B] Fail closed [16.5.3 / A10]
- Deny by default; BOPLA por campo [8.2.3 / API3]; mass assignment [15.3.3 / CWE-915]
- Função admin restrita por papel [8.2.1 / API5]; mudança de permissão imediata [8.3.2]

## 4. Entrada e injeção
- [B] SQL parametrizado [1.2.4 / CWE-89]
- [B] XSS: encoding por contexto, sanitização de HTML rico [1.2.1, 1.3.1 / CWE-79]
- [B] Validação server-side por allowlist [2.2.1, 2.2.2 / CWE-20]
- [B] CSRF; nada sensível em GET [3.5.1, 3.5.3 / CWE-352]
- Command/code injection, sem eval [1.2.5, 1.3.2 / CWE-78, CWE-94]
- SSRF por allowlist, bloqueando metadata [1.3.6, 13.2.5 / CWE-918, A01]
- Path traversal [5.3.2 / CWE-22]; deserialização [1.5.2 / CWE-502]; XXE [1.5.1 / CWE-611]; SSTI [1.3.7 / CWE-1336]
- LDAP, XPath, SMTP, NoSQL [1.2.6, 1.2.7, 1.3.11]; CSV injection [1.2.10 / CWE-1236]; ReDoS [1.3.12 / CWE-1333]
- Decodificar uma vez; normalizar Unicode antes de validar [1.1.1]
- Open redirect [3.7.2 / CWE-601]; parameter e prototype pollution [15.3.6, 15.3.7]; comparação estrita [15.3.5]
- Vazamento via ORM em filtros/ordenação (PortSwigger 2025 #2)

## 5. Arquivos
- [B] Upload nunca executado; caminho gerado pelo servidor [5.3.1, 5.3.2 / CWE-434]
- Magic bytes [5.2.2]; tamanho, pixels, quota [5.2.1, 5.2.4, 5.2.6]; zip bomb [5.2.3 / CWE-409]; zip slip e symlink [5.3.3, 5.2.5]
- Download com Content-Disposition / domínio separado [5.4.1]; antivírus [5.4.3]; remover metadados [14.2.8]; SVG/HTML perigosos [1.3.4]

## 6. APIs, WebSocket, OAuth
- [B] Endpoints autenticados, inventário completo com versões antigas; detecção contínua de shadow/zombie APIs (tráfego real vs catálogo) e política formal de sunset [API9, API2]
- [B] Rate limit e quota por cliente, conta, sessão e fingerprint (JA4), não só por IP [2.4.1 / API4, CWE-770]
- [B] Comunicação M2M (service-to-service) com mTLS ou token de curta duração com `aud` restrita; nunca confiar em headers internos forjáveis (`X-User-Id`, `X-Tenant-Id`, `X-Roles`) sem garantia criptográfica [8.3.1, 12.3.x]
- [B] WSS + Origin + autenticação [4.4.x]
- [B] Redirect URI exato; PKCE S256; sem implicit/password grant [10.4.1, 10.4.4, 10.4.6 / RFC 9700]
- Validação estrita de schema (OpenAPI/JSON Schema) na borda rejeitando campos extras (`additionalProperties: false`) [2.2.1, 15.3.3 / API3]
- CORS allowlist [3.4.2 / CWE-942]; paginação e limite de payload (inclusive após descompressão contra gzip/brotli bomb) [4.1.x, 5.2.3]
- GraphQL: limite de profundidade/custo, limite de batching/aliases, introspection e field suggestions desligados em produção; persisted queries para APIs first-party [4.3.x / API4]
- gRPC (quando usado): reflection desligada, TLS/mTLS, `MaxRecvMsgSize` e interceptor de auth/authz por método RPC
- Minimização de superfície semântica: erros de validação e metadados de API não expõem estrutura interna, campos ocultos ou regras de negócio para agentes de recon [16.5.1, API9]
- Webhooks recebidos com assinatura e anti-replay; webhooks de saída (outbound) com validação de IP após resolução DNS no momento da conexão (anti-SSRF/DNS rebinding), timeout curto, backoff e assinatura HMAC; APIs de terceiros como entrada não confiável [API7, API10]
- API keys emitidas para clientes: armazenadas apenas como hash, com escopos granulares, rotação sem downtime e prefixo identificável (`sk_live_...`) para secret scanning [13.3.1]
- Métodos HTTP só os usados [4.1.4]; validação estrita de `Content-Type` na requisição (evita bypass de CORS/CSRF) e `Content-Type` correto com charset na resposta [4.1.1]
- state/nonce; aud/iss; código uso único curto; refresh com rotação; escopos mínimos; usuário = iss+sub [10.x]
- SAML: assinatura e anti-replay [6.8.2, 6.8.3]

## 7. HTTP, proxy, cache
- [B] IP do cliente confiável; X-Forwarded-For não forjável [15.3.4]
- Headers de proxy não sobrescrevíveis [4.1.3]; request smuggling [4.2.x / CWE-444]
- Cache deception/poisoning [14.2.5]; parser differentials; TRACE off [13.4.4]

## 8. Erros e falha segura (A10:2025)
- [B] Debug off, stack trace nunca ao usuário [13.4.2, 16.5.1 / CWE-209]
- [B] Fail closed [16.5.3]
- Transação tudo-ou-nada [2.3.3]; handler global [16.5.4]; timeouts e retentativas [13.1.3]; alerta em erro repetido

## 9. Cripto, TLS, headers
- [B] HTTPS/TLS 1.2+ sem fallback [12.1.1, 12.2.1 / CWE-319]
- [B] AES-GCM; sem MD5/SHA-1/ECB [11.3.x, 11.4.1 / CWE-327]
- HSTS ≥ 1 ano + preload [3.4.1, 3.7.4]; CSP com object-src/base-uri/frame-ancestors e report [3.4.3, 3.4.6, 3.4.7]
- nosniff, Referrer-Policy, COOP [3.4.4, 3.4.5, 3.4.8]; remover Server/X-Powered-By [13.4.6]; SRI [3.6.1]
- TLS interno e validação de certificado [12.3.x / CWE-295]; nonce único, tempo constante, CSPRNG [11.3.4, 11.2.4, 11.5.1]
- Inventário cripto e plano pós-quântico [11.1.x]

## 10. Segredos e identidades de máquina
- [B] Sem segredo no código/histórico [13.3.1 / CWE-798, NHI2]
- [B] Cofre com menor privilégio [13.3.2]
- [B] Segredo vazado rotacionado
- .env/.git/backups inacessíveis pela web [13.4.1 / CWE-538]
- Fora de logs, build do front, camadas Docker; por ambiente; validade curta [NHI7, NHI8]
- SA por serviço, sem reuso, sem uso humano, offboarding [NHI1, NHI9, NHI10]

## 11. Nuvem (CIS GCP v3.0)
- [B] Bucket não público, acesso uniforme [5.1, 5.2]
- [B] Dataset BigQuery não público [7.1]
- [B] Cloud SQL sem IP público, SSL, sem 0.0.0.0/0 [6.4–6.6]
- [B] SSH/RDP fechados [3.6, 3.7]
- [B] MFA e chave física para admins [1.2, 1.3]
- [B] Audit logs e sink com retention lock [2.1–2.3]
- SA sem admin, sem chave de usuário, sem SA User/Token Creator no projeto [1.4–1.7]
- KMS rotação ≤ 90 d e separação de funções [1.9–1.11]; API keys restritas e rotacionadas [1.12–1.15]
- Sem segredo em env var de Functions [1.17]; sem rede default [3.1]; Flow Logs [3.8]
- VM: sem SA padrão, sem IP público, OS Login, Shielded VM [4.x]
- Alertas de mudança IAM/firewall/rede/SQL [2.4–2.11]; dev/homolog sem dado real

## 12. Supply chain e CI/CD (A03:2025)
- [B] Sem crítica/alta aberta em dependências [15.2.1 / CWE-1395]
- [B] PR não confiável sem segredos [CICD-SEC-4]
- Prazo de correção documentado + CISA KEV (< 24 h para KEV exposto) + mitigação emergencial (virtual patching no WAF ou kill switch/feature flag) [15.1.1]
- Lockfile; anti dependency confusion, typosquatting e slopsquatting (quarentena/idade mínima de pacotes novos no registry ou Renovate/Socket) [15.2.4 / CICD-SEC-3]
- Actions por hash [CICD-SEC-8]; menor privilégio no pipeline [CICD-SEC-2, 5, 6]
- Artefato assinado com proveniência, promovido e não reconstruído [CICD-SEC-9 / SLSA]
- SBOM monitorado continuamente contra novos CVEs/KEVs [15.1.2]; imagem mínima não-root; canary; sem funcionalidade de teste em produção [15.2.3]
- Testes automatizados de regressão de autorização/IDOR rodando no CI [8.2.2, 8.3.1]
- Estações de dev e ferramentas de IA/MCP governadas: allowlist de servidores MCP, revisão de arquivos de instrução de agentes (`.cursorrules`, `SKILL.md`) em PRs e sem auto-execução em repos não confiáveis

## 13. Configuração e Kubernetes
- [B] /actuator, /metrics, /debug, swagger interno fechados [13.4.5]
- Sem listagem de diretório [13.4.3]; patches; serviços mínimos; IaC escaneada; allowlist de saída [13.2.4, 13.2.5]
- K8s: workload sem root, RBAC mínimo, network policy, admission policy, componentes não expostos, identidade de pod mínima [K01–K08]

## 14. Lógica de negócio
- [B] Preço/saldo/limite no servidor [2.2.2]
- [B] Race condition / double-spend [2.3.4, 15.4.2 / CWE-362]
- Idempotência; fluxo sem pular etapas [2.3.1]; limites documentados [2.1.3, 2.3.2]; dupla aprovação [2.3.5]; anti-automação comportamental/criptográfica (não só CAPTCHA) [2.4.x / API6]; valores extremos [1.4.2]

## 15. Logs e resposta
- [B] Eventos de segurança logados [16.3.x / A09]
- [B] Logs sem segredo/PII [16.2.5 / CWE-532]
- Who/what/when/where, UTC [16.2.1, 16.2.2]; anti log injection [16.4.1]; logs em sistema separado e imutável [16.4.2, 16.4.3]
- Alertas em tempo real e contenção automática (circuit breaker / revogação de sessão sob exfiltração ou anomalia de fluxo de API) [16.3.x]
- WAF/DDoS com bloqueio por comportamento/sessão (quebrar loop de tentativa-e-erro de bypass por LLM); plano de resposta; VDP e security.txt [CISA SbD]
- Deception / canary tokens (credenciais isca, endpoints ou registros sentinela que alertam imediatamente ao serem tocados por agentes de recon)

## 16. Backup, privacidade, LGPD
- [B] Backup cifrado em projeto separado; restore testado
- [B] Processo de comunicação de incidente (3 dias úteis)
- Classificação de dados [14.1.1]; minimização; criptografia por campo e mascaramento [14.2.6]; retenção e descarte [14.2.7]

## 17. Domínio, custo, fornecedores
- CAA; trava de transferência; MFA no registrador; DNSSEC; anti subdomain takeover; SPF/DKIM/DMARC
- [B] Budget + quotas com corte automatizado [API4, LLM06:2026]
- Fornecedores: criticidade, due diligence, contrato, resposta a incidente, offboarding [NIST CSF GV.SC]

## 18. Mobile (MASVS)
- [B] Sem segredo no app [STORAGE/CODE]; [B] armazenamento seguro [STORAGE-1/2]; [B] TLS + pinning [NETWORK-1/2]
- Autorização no servidor; biometria via hardware [AUTH-1/2/3]; IPC e deep links [PLATFORM-1]; WebView [PLATFORM-2]; UI [PLATFORM-3]
- SO mínimo e update forçado [CODE-1/2]; App Attestation (Play Integrity / App Attest) contra agentes e emuladores; resiliência em apps financeiros [RESILIENCE-1..4]; privacidade [PRIVACY-1..4]

## 19. Cartão (PCI DSS 4.0.1)
- [B] Sem CVV/trilha/PIN após autorização; PAN mascarado e ilegível; ASV a cada 90 dias
- Scripts de pagamento (6.4.3) e detecção de alteração (11.6.1) (a confirmar); MFA no CDE; pentest e segmentação

## 20. LLM e agentes (LLM 2026, ASI 2026)
- [B] Defesa arquitetural contra prompt injection: separação entre dados não confiáveis e controle de fluxo; validação determinística de parâmetros de ferramentas fora do modelo; conteúdo externo nunca controla destinos sensíveis (URL, destinatário, filtro ACL) sem política determinística ou aprovação [LLM01, ASI01]
- [B] Saída do modelo validada antes de sinks; em chat/UI, bloquear renderização automática de imagens externas (Markdown) e aplicar CSP `img-src` estrito contra exfiltração [LLM10:2026]
- [B] Agência mínima, identidade própria do agente [LLM03:2026, ASI02, ASI03]
- [B] DLP/mascaramento de PII e segredos na entrada e saída do modelo; Zero Data Retention e opt-out de treinamento confirmados no provedor [LLM02:2026]
- Confirmação humana com efeito real visível [ASI09]; sem segredo em contexto oculto; ACL no RAG por usuário/tenant [LLM08, LLM09:2026]
- Segurança de MCP e ferramentas: integridade/pinning de schemas e descrições contra tool poisoning/rug pulls; credenciais isoladas por servidor MCP [ASI02, ASI04]
- Controle de agentes autônomos: kill switch imediato, limite rígido de iterações/chamadas (circuit breaker), telemetria imutável da trajetória completa e detecção de desvio [ASI10]
- Sandbox para código gerado [ASI05]; memória/vetores contra envenenamento [LLM05:2026, ASI06]
- Comunicação entre agentes autenticada [ASI07]; limite de cascata [ASI08]; limite de custo [LLM06:2026]; supply chain de modelos [LLM04:2026, ASI04]

## 21. Validação final
- [B] Threat model (STRIDE); [B] SAST + DAST; [B] pentest independente para dado sensível; [B] crítico/alto corrigido e retestado
- Red teaming / DAST assistido por agentes autônomos para testar lógica de negócio e encadeamento de falhas antes do go-live
- Revisão contra OWASP Top 10:2025, API Top 10, ASVS L2; varredura externa; code review de segurança (incluindo código gerado por IA); risco residual aceito por escrito
- (Perfil B/C) [B] Testes independentes de cenários financeiros (ATO, troca de destinatário pós-auth, criação artificial de crédito, queda do antifraude, agente fora de escopo); [B] evidência verificável e responsável por bloqueante

## 22. Identidade digital, KYC e dispositivos (Perfil B — NIST 800-63A-4)
- [B] KYC/KYB antes da abertura de conta com conferência documental em fontes confiáveis e consistência cadastral
- [B] Biometria facial com liveness anti-apresentação (foto/vídeo/deepfake) e anti-injeção no fluxo de captura
- [B] Aprovação nunca depende de sinal biométrico único ou LLM; alto risco exige revisão adicional/humana
- [B] Vínculo de dispositivo confiável no servidor; novo dispositivo validado antes de operação de risco; cliente consulta/revoga dispositivos
- Detecção de documentos sintéticos (IA) e identidades sintéticas (reuso de dispositivo/telefone/documento, criação coordenada)
- Alteração cadastral sensível notificada por canal independente + cooldown para alto valor; SIM Swap/geo como sinal de risco; trilha auditável de decisões

## 23. Integridade do ledger e reconciliação (Perfil B)
- [B] Partidas dobradas/lançamentos imutáveis; saldo derivado de registros autorizados, nunca editável por API genérica ou painel admin
- [B] Validação de origem de crédito; sem uso de saldo não liquidado fora da política; estorno vinculado à transação original
- [B] Autorização vinculada a valor/moeda/origem/destinatário; ID único, máquina de estados fechada, anti-replay e anti-dupla liquidação
- [B] Reconciliação automatizada contra liquidação externa, bloqueando operações dependentes em divergências críticas
- Correção apenas por lançamento compensatório; área de reconciliação independente; restore de backup testado contra reprocessamento

## 24. Motor antifraude, contenção e indicadores (Perfil B)
- [B] Risco em tempo real no servidor (regras determinísticas + análise comportamental: perfil, dispositivo, beneficiário, evento recente)
- [B] Fail-closed em operações críticas: queda do antifraude/ML nunca aprova operação crítica nem desativa regras determinísticas
- [B] Limites de velocidade/valor acumulado; risco de novo beneficiário; detecção de smurfing, dispersão e money mule
- [B] Contenção emergencial sem depender de um único admin (bloqueio de conta/beneficiário, suspensão de transferências, revogação centralizada, circuit breaker)
- [B] Proteção de modelos antifraude: integridade de dados de treino, versionamento/rollback, aprovação e testes antes de publicar regra
- Trilha auditável de score/sinais/versão/decisão; drift e indicadores pós-go-live (ATO, fraude, perda, FP/FN, MTTD, MTTC, reconciliação)

## 25. PAM, segregação de funções e certificados/HSM (Perfil B/C)
- [B] Acesso privilegiado via PAM/cofre, Just-in-Time, MFA resistente a phishing, sem conta compartilhada e sem acesso direto de dev ao banco prod
- [B] Segregação de funções: mesma identidade não desenvolve, aprova e publica sozinha mudanças críticas, regras antifraude, limites ou certificados
- [B] Chaves privadas de certificados financeiros/assinatura em HSM não exportável, inventário centralizado, separação admin/solicitante e revogação emergencial testada
- [B] Admins da aplicação não apagam nem alteram unilateralmente logs de auditoria
- Break-glass controlado com alerta imediato e revisão; gravação de sessões críticas; detecção de ameaça interna (exportação/consulta em massa)

## 26. Pix, DICT, MED e governança BCB (Perfil C — condicional)
- [B] DICT integrado na análise de risco (marcações de fundada suspeita), contingência segura e atualização periódica (a confirmar)
- [B] Gestão de chaves Pix protegida contra sessão comprometida; requisitos e limites vigentes para dispositivos não cadastrados
- [B] Retenção/tempo adicional para análise de Pix suspeito (com cancelamento e notificação) e bloqueio cautelar (a confirmar prazos vigentes no BCB)
- [B] Fluxo operacional do MED: abertura, rastreamento subsequente, bloqueio de saldo disponível, controle de prazos e trilha auditável
- [B] Notificações de infração, marcações e compartilhamento de indícios (Res. Conjunta 6/2023) com evidências, consentimento e sigilo bancário/PLD
- [B] Matriz regulatória (Res. BCB 142/2021, CMN 4.893/2021 ou BCB 85/2021, Regulamento do Pix — a confirmar) mapeada a controles e evidências
