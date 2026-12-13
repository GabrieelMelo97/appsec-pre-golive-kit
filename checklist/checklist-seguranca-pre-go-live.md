# Checklist de segurança pré-go-live (v2.0)

*Dez 13, 2026 · Gabriel Melo (rev. anti-ataques com LLM/agentes + Anexo Financeiro)*

## Como usar

Toda aplicação exposta na internet passa por este checklist antes do go-live; os itens marcados **Bloqueante** impedem a publicação enquanto estiverem abertos.

- Nenhum sistema é 100% seguro. O objetivo é tornar o ataque caro (inclusive para agentes autônomos de IA), limitar o estrago de uma invasão e detectá-la em minutos.
- **Perfis de aplicação (não force controles financeiros em sistemas comuns):**
  - **Perfil A — Web/API geral:** Seções 1 a 17 (+ 18 se app móvel, 19 se dado de cartão, 20 se LLM/agentes) e Seção 21.
  - **Perfil B — Financeiro** *(contas, saldos, crédito, pagamentos)*: Perfil A + **Seções 22 a 25**.
  - **Perfil C — Financeiro crítico / Pix** *(participantes ou integradores Pix, liquidação)*: Perfil B + **Seção 26**.
- Os itens foram conferidos contra OWASP Top 10:2025, ASVS 5.0, CWE Top 25 de 2025, NIST SP 800-63A/B-4, RFC 9700, CIS GCP v3.0, OWASP LLM/Agentic 2026 e Verizon DBIR 2026 (lista completa em Referências).
- Itens do PCI DSS e prazos/resoluções do Banco Central marcados *(a confirmar)* devem ser conferidos na fonte oficial vigente (PDF do PCI SSC / portal do BCB) antes de auditoria.
- Um item que não se aplica é marcado como concluído com uma linha explicando o motivo, nunca apagado. Para bloqueantes, anexe a **evidência verificável** (relatório, teste no CI, política exportada) e o responsável.

---

## 1. Autenticação e força bruta

Senha segue o NIST SP 800-63B-4: comprimento vale mais que complexidade, e troca periódica é proibida. Em escopo PCI DSS (CDE), prevalece o parâmetro mais restritivo entre NIST e PCI.

- [ ] **Bloqueante** · Rate limiting em login, cadastro, reset, OTP e todo endpoint que valida segredo, por conta, sessão, fingerprint (JA4) e origem — não apenas por IP.
- [ ] **Bloqueante** · Atraso progressivo após falhas, sem permitir que um atacante trave contas de terceiros de propósito. NIST: no máximo 100 falhas consecutivas por autenticador.
- [ ] **Bloqueante** · Hash de senha com Argon2id (mínimo 19 MiB, 2 iterações, paralelismo 1). bcrypt só em legado (fator ≥ 10, limite de 72 bytes); scrypt como alternativa (N=2^17, r=8, p=1); PBKDF2-SHA256 com 600.000 iterações quando FIPS exigir.
- [ ] **Bloqueante** · MFA obrigatório para admins e desenvolvedores com acesso a código, CI/CD ou nuvem, com opção resistente a phishing (passkey/FIDO2; chave de segurança física para admins da organização). Senha, OTP e push não resistem a phishing.
- [ ] **Bloqueante** · Recuperação de conta e reset de MFA resistentes a deepfake/vishing: proibir reset via telefone/chat simples; exigir chave FIDO2 de backup pré-registrada ou verificação fora de banda com dupla aprovação + período de quarentena (24–48 h) com alerta ao titular.
- [ ] Senha: mínimo de 15 caracteres quando é o único fator e 8 com MFA; aceitar pelo menos 64; sem regras de composição; sem troca periódica, só quando há evidência de vazamento.
- [ ] Senhas novas checadas contra listas de vazadas, de dicionário e de palavras do contexto (nome do serviço, usuário).
- [ ] Colar senha e gerenciadores de senha permitidos; senha verificada inteira, sem truncar.
- [ ] Sem dicas de senha e sem perguntas de segurança.
- [ ] Mensagens e tempo de resposta iguais para usuário existente e inexistente (login, cadastro, reset).
- [ ] Token de reset aleatório (CSPRNG), de uso único e com expiração curta. O reset não contorna o MFA.
- [ ] OTP com pelo menos 6 dígitos, uso único, vinculado à requisição original e válido por no máximo 10 minutos (TOTP: 30 s).
- [ ] E-mail não conta como fator. SMS só como opção restrita, sempre com alternativa mais forte oferecida.
- [ ] Rate limit em notificações push, contra push bombing.
- [ ] Usuário é avisado de troca de senha, e-mail ou fator e de tentativas suspeitas.
- [ ] Nenhuma conta ou credencial padrão (`admin/admin`, `root`, `sa`).
- [ ] Admin dispara o reset, mas não define a senha do usuário.
- [ ] Pepper, se usado, fica fora do banco, em cofre ou HSM.
- [ ] Anti-automação resistente a agentes multimodais (Private Access Tokens, desafio invisível/comportamental, proof-of-work adaptativo) após falhas seguidas em login, cadastro e reset; não depender apenas de CAPTCHA clássico.
- [ ] Detecção de credential stuffing distribuído (proxies residenciais rotativos): falhas de login em contas diferentes correlacionadas por fingerprint/ASN/comportamento geram bloqueio e alerta.

---

## 2. Sessão e dados no navegador

Tudo que chega ao navegador deve ser tratado como público: segredo no front-end é segredo vazado.

- [ ] **Bloqueante** · Nenhuma chave de API, token de serviço ou credencial no bundle JS, no HTML ou em source maps.
- [ ] **Bloqueante** · Token de sessão em cookie `HttpOnly`, `Secure`, `SameSite` e com prefixo `__Host-`, nunca em `localStorage` / `sessionStorage`.
- [ ] **Bloqueante** · Dado sensível (CPF, cartão, token) nunca em URL ou query string.
- [ ] Token de sessão gerado por CSPRNG com 128 bits ou mais; UUID não serve como segredo.
- [ ] Novo token de sessão após o login; logout invalida a sessão no servidor.
- [ ] Timeout por inatividade e duração absoluta. Referência NIST: AAL1 até 30 dias no total; AAL2 até 24 h no total e 1 h de inatividade; AAL3 até 12 h no total e 15 min de inatividade.
- [ ] Sessões encerradas na troca de senha ou de fator e quando a conta é desativada.
- [ ] Usuário vê e encerra as próprias sessões; admin encerra sessões de qualquer usuário.
- [ ] Reautenticação antes de ações sensíveis (troca de e-mail, senha, dados bancários).
- [ ] JWT com algoritmo em allowlist (rejeitar `none`), assinatura validada, `exp` / `nbf`, `aud`, `iss` e tipo do token checados; headers `jku` / `x5u` / `jwk` não confiáveis; estratégia de revogação.
- [ ] API devolve só os campos que a tela usa.
- [ ] Source maps desligados ou restritos em produção.
- [ ] `Cache-Control: no-store` em respostas com dado pessoal; dados do usuário apagados do navegador no logout.
- [ ] Nenhum dado sensível enviado a rastreadores e scripts de analytics.
- [ ] `postMessage` valida a origem; sem JSONP; dados autenticados nunca em respostas no formato de script.
- [ ] Aplicações diferentes em hostnames diferentes.
- [ ] Nada sensível em `console.log`, comentários HTML ou mensagens de erro.
- [ ] `autocomplete="off"` em campos sensíveis como cartão e CPF. Não vale para campos de senha, que devem aceitar gerenciadores de senha.

---

## 3. Autorização

Controle de acesso quebrado é o primeiro item do OWASP Top 10:2025 e do API Security Top 10, e "Missing Authorization" é o 4º do CWE Top 25.

- [ ] **Bloqueante** · Toda rota valida a autorização no servidor; esconder o botão no front não é controle.
- [ ] **Bloqueante** · Teste de IDOR/BOLA: trocar o ID na URL ou no body não dá acesso ao dado de outro usuário.
- [ ] **Bloqueante** · Isolamento entre tenants testado explicitamente.
- [ ] **Bloqueante** · Falha na checagem de permissão nega o acesso (fail closed).
- [ ] Negar por padrão: rota nova nasce fechada.
- [ ] Autorização por campo (BOPLA): o usuário não lê nem altera propriedades que não deveria.
- [ ] Proteção contra mass assignment (`role=admin`, `is_verified=true` no payload).
- [ ] Escalada vertical e horizontal testadas com contas de papéis diferentes.
- [ ] Rotas de admin protegidas por papel e por camadas extras, não só pela rede.
- [ ] Mudança de permissão vale na hora, inclusive para sessões abertas.
- [ ] IDs não sequenciais como defesa adicional, nunca como a única.

---

## 4. Validação de entrada e injeção

XSS, SQL injection e CSRF são os três primeiros do CWE Top 25 de 2025.

- [ ] **Bloqueante** · SQL sempre parametrizado ou via ORM, sem concatenação.
- [ ] **Bloqueante** · XSS: escape de saída por contexto, sem `innerHTML` / `dangerouslySetInnerHTML` com dado do usuário, HTML rico sanitizado com biblioteca atualizada (mutation XSS).
- [ ] **Bloqueante** · Validação no servidor por allowlist de tipo, tamanho, formato e faixa.
- [ ] **Bloqueante** · CSRF: token ou `SameSite` em toda operação que altera estado; ação sensível nunca em GET.
- [ ] Entrada decodificada uma única vez, e normalização Unicode feita antes da validação.
- [ ] Command e code injection: nada do usuário em shell, `eval` ou `exec`.
- [ ] SSRF: URLs do usuário por allowlist, bloqueando IPs internos e o metadata server (`169.254.169.254`); redirects não seguidos automaticamente.
- [ ] Path traversal: nome de arquivo nunca monta caminho.
- [ ] Deserialização: nada não confiável em `pickle`, Java serialization ou YAML inseguro.
- [ ] XXE: entidades externas desligadas nos parsers XML.
- [ ] SSTI: templates nunca montados com entrada do usuário.
- [ ] NoSQL, LDAP, XPath e cabeçalhos de e-mail (SMTP) protegidos.
- [ ] Injeção de fórmula em CSV/Excel exportado (células começando com `=`, `+`, `-`, `@`).
- [ ] ReDoS: nenhuma regex com backtracking exponencial sobre entrada do usuário.
- [ ] Vazamento via ORM: filtros e ordenação expostos não deixam consultar campos internos como `password`.
- [ ] Open redirect: destinos de redirecionamento por allowlist.
- [ ] HTTP parameter pollution, prototype pollution e comparação com tipo frouxo (`==`) tratados.

---

## 5. Upload e download de arquivos

Upload de tipo perigoso é o 12º do CWE Top 25; trate todo arquivo recebido como hostil.

- [ ] **Bloqueante** · Arquivo enviado nunca é executado no servidor, e o caminho é gerado pelo servidor, não pelo nome enviado.
- [ ] Tipo validado pelo conteúdo (magic bytes), não só pela extensão ou pelo `Content-Type`.
- [ ] Limite de tamanho, de quantidade, de pixels em imagens e quota por usuário.
- [ ] Zip bomb: tamanho descompactado e número de arquivos checados antes de extrair.
- [ ] Zip slip: a extração ignora caminhos vindos do arquivo; links simbólicos rejeitados.
- [ ] Armazenamento fora do webroot; download por domínio separado ou com `Content-Disposition: attachment`.
- [ ] SVG e HTML tratados como executáveis.
- [ ] Antivírus em arquivos que outros usuários vão baixar.
- [ ] Metadados removidos (EXIF com localização).

---

## 6. APIs, WebSocket, OAuth e SSO

Inventário incompleto é risco por si só: endpoint esquecido (`/v1`, debug) não recebe correção e serve de alvo fácil para reconhecimento automatizado.

### APIs
- [ ] **Bloqueante** · Todo endpoint autenticado, exceto os explicitamente públicos; inventário completo, com versões antigas, descoberta contínua de *shadow/zombie APIs* (tráfego real vs catálogo OpenAPI) e política formal de *sunset* para versões obsoletas.
- [ ] **Bloqueante** · Rate limiting e quotas por cliente, conta, sessão e fingerprint (JA4), não só por IP.
- [ ] **Bloqueante** · Comunicação Service-to-Service (M2M) autenticada com mTLS ou tokens de curta duração com `aud` restrita; nunca confiar em headers internos forjáveis (`X-User-Id`, `X-Tenant-Id`, `X-Roles`) sem garantia criptográfica do gateway/serviço.
- [ ] Validação estrita de schema (OpenAPI / JSON Schema) na borda, rejeitando campos extras não declarados (`additionalProperties: false`) e tipos inválidos antes da lógica de negócio.
- [ ] CORS por allowlist, nunca `*` com credenciais nem reflexo do `Origin`.
- [ ] Paginação obrigatória com limite máximo; limite de tamanho de payload (inclusive após descompressão, contra *gzip/brotli bomb*).
- [ ] GraphQL com limite de profundidade/custo, limite de *batching* e *aliases* (contra bypass de rate limit), introspection e *field suggestions* desligados em produção; *persisted queries* para APIs *first-party*.
- [ ] gRPC (quando aplicável): reflection desligada em produção, TLS/mTLS obrigatório, limite de mensagem (`MaxRecvMsgSize`) e interceptor de autenticação/autorização por método RPC.
- [ ] Swagger/OpenAPI interno não exposto.
- [ ] Minimização de superfície semântica: mensagens de erro de validação e metadados de API não expõem estrutura interna, campos ocultos ou regras de negócio para agentes de recon.
- [ ] Webhooks recebidos validam assinatura e têm proteção contra replay; **webhooks de saída (*outbound*)** validam o IP resolvido no momento da conexão (anti-SSRF/DNS rebinding), usam timeout curto, limite de retries com backoff e assinatura HMAC.
- [ ] API Keys emitidas para clientes externos armazenadas apenas como hash no banco, com escopos granulares, expiração/rotação sem downtime e prefixo identificável (ex.: `sk_live_...`) para detecção automática por *secret scanning*.
- [ ] Respostas de APIs de terceiros validadas como entrada não confiável.
- [ ] Só os métodos HTTP usados ficam habilitados; validação estrita de `Content-Type` na requisição (evita bypass de preflight CORS/CSRF) e `Content-Type` correto com charset na resposta.

### WebSocket
- [ ] **Bloqueante** · Só WSS, com checagem de `Origin` no handshake e autenticação da conexão.

### OAuth, OIDC e SAML (RFC 9700, ASVS V10)
- [ ] **Bloqueante** · Redirect URI comparado por igualdade exata, sem curinga.
- [ ] **Bloqueante** · PKCE com S256 em todo authorization code; implicit e password grant desligados.
- [ ] `state` e `nonce` validados; token aceito só com `aud` e `iss` esperados.
- [ ] Código de autorização de uso único e com vida curta (até 10 min).
- [ ] Refresh token com rotação ou vinculado ao cliente (mTLS/DPoP), com expiração absoluta e revogável pelo usuário.
- [ ] Só os escopos necessários.
- [ ] Usuário identificado por `iss + sub`, nunca só pelo e-mail (evita tomada de conta via login social).
- [ ] Defesa contra mix-up quando há mais de um provedor de identidade.
- [ ] SAML: assinatura validada e asserção processada uma única vez dentro da validade.

---

## 7. Camada HTTP, proxies e cache

Boa parte das técnicas de ataque web de 2024 e 2025 (ranking PortSwigger) explora diferenças entre como proxy, CDN e aplicação interpretam a mesma requisição.

- [ ] **Bloqueante** · IP do cliente vem de fonte confiável. Se a aplicação aceita `X-Forwarded-For` enviado pelo usuário, todo o rate limiting é contornável.
- [ ] Headers definidos pelo proxy ou load balancer não podem ser sobrescritos pelo usuário.
- [ ] Request smuggling: proxy e backend concordam sobre o fim da requisição; `Content-Length` e `Transfer-Encoding` conflitantes rejeitados; headers HTTP/2 com CR/LF rejeitados.
- [ ] Web cache deception e cache poisoning: CDN guarda só os tipos de conteúdo esperados e nunca resposta autenticada.
- [ ] Diferenças de parser: URL, caminho e JSON interpretados igual por WAF, proxy e aplicação.
- [ ] Método TRACE desligado; HTTP/2 CONNECT não exposto.

---

## 8. Tratamento de erros e falha segura

Categoria nova no OWASP Top 10:2025 (A10, Mishandling of Exceptional Conditions): erro mal tratado vira bypass de controle.

- [ ] **Bloqueante** · Modo debug desligado; stack trace nunca chega ao usuário, que vê só mensagem genérica.
- [ ] **Bloqueante** · O sistema falha fechado: erro numa checagem de segurança nega, nunca libera.
- [ ] Transação de várias etapas que falha no meio é desfeita por inteiro.
- [ ] Handler global de exceções como última barreira, com tratamento padronizado em toda a organização.
- [ ] Timeouts, limite de retentativas e comportamento definido quando um serviço externo cai.
- [ ] Erros repetidos geram alerta, porque costumam indicar ataque em andamento.

---

## 9. Criptografia, TLS e headers

Nunca implemente criptografia própria: use bibliotecas validadas e algoritmos aprovados.

- [ ] **Bloqueante** · HTTPS em tudo, TLS 1.2 ou superior, redirect de HTTP só em endpoints de usuário, sem fallback para texto aberto.
- [ ] **Bloqueante** · Criptografia simétrica com modo autenticado (AES-GCM); sem MD5, SHA-1 ou ECB.
- [ ] HSTS de pelo menos 1 ano com `includeSubDomains`, e domínio na lista de preload.
- [ ] CSP restritiva com `object-src`, `base-uri` e `frame-ancestors`, endpoint de relatório e sem `unsafe-inline` / `unsafe-eval` quando possível.
- [ ] `X-Content-Type-Options: nosniff`, `Referrer-Policy`, `Permissions-Policy` e `Cross-Origin-Opener-Policy`.
- [ ] Headers que revelam versão removidos (`Server`, `X-Powered-By`).
- [ ] Scripts de terceiros com Subresource Integrity.
- [ ] Tráfego interno entre serviços cifrado; clientes HTTP validam o certificado (nada de `verify=False`).
- [ ] Nonce/IV nunca reutilizado; comparação de segredos em tempo constante; aleatórios via CSPRNG.
- [ ] Inventário de chaves e algoritmos, com política de gestão, rotação e plano de migração pós-quântica.
- [ ] Nota A ou superior no SSL Labs e no Mozilla Observatory.

---

## 10. Segredos e identidades de máquina

Apagar o commit não desfaz o vazamento: segredo exposto tem que ser rotacionado.

- [ ] **Bloqueante** · Nenhum segredo no código nem no histórico do git; `gitleaks` ou `trufflehog` rodados no histórico completo.
- [ ] **Bloqueante** · Segredos em cofre (Secret Manager, Vault), injetados em runtime, com acesso de menor privilégio.
- [ ] **Bloqueante** · Todo segredo que já vazou foi rotacionado.
- [ ] `.env`, `.git/`, backups (`.sql`, `.zip`, `.bak`) e arquivos de configuração inacessíveis pela web.
- [ ] Segredos fora de logs, mensagens de erro, variáveis de build do front e camadas de imagem Docker.
- [ ] Segredos diferentes por ambiente, com validade curta e rotação documentada.
- [ ] Secret scanning com push protection ativo no repositório.
- [ ] Contas de serviço: uma por serviço, sem reaproveitar entre ambientes, sem uso por pessoas, removidas quando o sistema ou fornecedor sai (OWASP Non-Human Identities Top 10).

---

## 11. Nuvem e infraestrutura (CIS GCP v3.0)

Nada fica público sem justificativa escrita: bucket, dataset, banco ou porta.

### Exposição
- [ ] **Bloqueante** · Nenhum bucket GCS público; public access prevention e acesso uniforme ativos; URLs assinadas com expiração curta.
- [ ] **Bloqueante** · Nenhum dataset BigQuery com `allUsers` ou `allAuthenticatedUsers`.
- [ ] **Bloqueante** · Cloud SQL, Redis, filas e painéis admin sem IP público; SSL obrigatório; nenhuma rede autorizada `0.0.0.0/0`.
- [ ] **Bloqueante** · Firewall deny-all, só 443 exposto; SSH e RDP fechados para a internet (usar IAP).
- [ ] Sem rede `default`; VPC Flow Logs em todas as sub-redes; sem cipher suites fracas no load balancer.
- [ ] Snapshots, backups e imagens de disco não públicos.

### IAM e chaves
- [ ] **Bloqueante** · MFA em toda conta humana e chave de segurança física para admins da organização.
- [ ] Menor privilégio: sem `Owner` / `Editor` em contas de serviço; nenhum papel de admin nelas; nenhum `Service Account User` ou `Token Creator` no nível do projeto.
- [ ] Sem chaves de conta de serviço de longa duração (usar workload identity); se existirem, rotação em até 90 dias.
- [ ] KMS: rotação em até 90 dias, chaves nunca públicas, separação entre quem administra e quem usa; CMEK em dados sensíveis.
- [ ] API keys restritas por host/app e por API, rotacionadas a cada 90 dias, as sem uso apagadas.
- [ ] Segredos fora de variáveis de ambiente de Cloud Functions/Run.

### VMs
- [ ] Sem conta de serviço padrão, sem IP público, OS Login, Shielded VM, porta serial e IP forwarding desligados, chaves SSH de projeto bloqueadas.

### Visibilidade
- [ ] **Bloqueante** · Audit logs ativos e sink para todos os logs, em bucket com retention lock.
- [ ] Alertas para mudança de dono, IAM, firewall, rotas, VPC, IAM de storage e configuração de SQL.
- [ ] Asset Inventory ativo, contatos essenciais configurados, logs no load balancer e no Cloud DNS; Postgres com log de conexões e `pgaudit`.
- [ ] Security Command Center (ou Prowler/ScoutSuite) rodando.

### Ambientes
- [ ] Dev e homolog sem dados reais de produção e sem exposição pública.
- [ ] Metadata server protegido contra SSRF.

---

## 12. Supply chain e CI/CD

Exploração de vulnerabilidade virou o principal vetor de entrada em vazamentos (31% no DBIR 2026), o tempo mediano de correção subiu para 43 dias, e LLMs fazem *patch diffing* automático em horas após a divulgação de uma CVE.

- [ ] **Bloqueante** · Scan de dependências (`npm audit`, `pip-audit`, Dependabot, Trivy) sem críticas ou altas abertas.
- [ ] **Bloqueante** · PR de fork ou de branch não confiável não roda com segredos do pipeline (poisoned pipeline execution).
- [ ] Prazo máximo documentado para corrigir dependência vulnerável, acompanhando o catálogo KEV da CISA (< 24 h para KEV exposto à internet), com capacidade de mitigação emergencial (virtual patching no WAF ou feature flag/kill switch).
- [ ] Lockfiles commitados e versões pinadas; dependências só de repositórios esperados; proteção contra dependency confusion, typosquatting e **slopsquatting** (quarentena/idade mínima de 3–7 dias para pacotes novos no registry ou Renovate/Socket).
- [ ] Actions e plugins de terceiros fixados por hash de commit, não por tag.
- [ ] Pipeline com menor privilégio, segredos por ambiente, branch protection e review obrigatório.
- [ ] Artefatos assinados e com proveniência (SLSA); o artefato testado é promovido, não reconstruído.
- [ ] SBOM gerado (incluindo dependências transitivas) e **monitorado continuamente** contra novos CVEs/KEVs.
- [ ] Testes automatizados de regressão de autorização/IDOR rodando no CI.
- [ ] Imagens de container mínimas, escaneadas e rodando como não-root.
- [ ] Deploy gradual (canary); nenhuma funcionalidade de teste em produção.
- [ ] Estações dos desenvolvedores, ferramentas de build e agentes de IA/MCP governados: allowlist de servidores MCP, revisão de arquivos de instrução de agentes (`.cursorrules`, `SKILL.md`) em PRs e sem auto-execução em repositórios não confiáveis.

---

## 13. Configuração, hardening e Kubernetes

Security Misconfiguration subiu para o 2º lugar no OWASP Top 10:2025.

- [ ] **Bloqueante** · Endpoints de debug, admin e monitoramento (`/actuator`, `/metrics`, `/phpinfo`, `/_debug`) fechados.
- [ ] Listagem de diretórios desligada; servidor web serve só as extensões esperadas.
- [ ] Sistema operacional, runtime e servidor web atualizados; serviços e portas sem uso desligados.
- [ ] Containers sem `--privileged` e com filesystem read-only quando possível.
- [ ] Infraestrutura como código escaneada (`checkov`, `tfsec`) e alterada só via PR.
- [ ] Allowlist de saída: o servidor só fala com os destinos externos de que precisa.

### Kubernetes (OWASP K8s Top 10 2025)
- [ ] Workloads sem root e sem privilégios; RBAC mínimo; network policies entre namespaces.
- [ ] Políticas de admissão no cluster; API server, dashboard e kubelet sem exposição pública.
- [ ] Identidade do pod com acesso mínimo à nuvem, contra movimento lateral do cluster para a conta.
- [ ] Segredos do cluster cifrados e fora de manifests versionados.

---

## 14. Lógica de negócio

Scanners tradicionais não acham estas falhas, mas **agentes autônomos com LLM já conseguem inferir fluxos e encadear abusos de negócio** a partir do front-end e das respostas da API; revise manualmente e teste contra automação semântica.

- [ ] **Bloqueante** · Preço, desconto, saldo e limite calculados no servidor, nunca confiados ao cliente.
- [ ] **Bloqueante** · Race conditions: requisições simultâneas não usam o mesmo cupom ou saldo duas vezes (check-and-act atômico).
- [ ] Idempotência em operações financeiras.
- [ ] Etapas de fluxo não puláveis (ir direto para "confirmar" sem pagar).
- [ ] Limites por usuário e globais documentados e implementados.
- [ ] Aprovação de duas pessoas em operações de alto valor.
- [ ] Anti-automação comportamental/criptográfica (não apenas CAPTCHA) em fluxos sensíveis (cadastro em massa, compra, consulta em massa, envio de SMS/e-mail que gera custo).
- [ ] Valores negativos, zero, gigantes e overflow testados.

---

## 15. Logs, monitoramento e resposta a incidentes

O objetivo é detectar em **minutos** (não em meses), interromper ataques em velocidade de máquina e ter evidência para investigar.

- [ ] **Bloqueante** · Eventos de segurança registrados: logins (sucesso e falha), falhas de autorização, mudanças de permissão, acesso a dado sensível, ações de admin e tentativas de contornar controles.
- [ ] **Bloqueante** · Logs sem senhas, tokens, cartões ou dado pessoal em claro.
- [ ] Logs com quem, o quê, quando e onde; relógios sincronizados e horário em UTC.
- [ ] Entrada do usuário codificada antes de ir ao log (contra log injection).
- [ ] Logs centralizados em sistema separado, imutáveis e com retenção definida.
- [ ] Alertas em tempo real e **contenção automatizada** (circuit breaker / revogação automática de sessão/token) para pico de 401/403/500, força bruta, sequência anômala de chamadas de API, exfiltração de volume e falha de controle de segurança.
- [ ] WAF e proteção DDoS na borda (Cloud Armor, Cloudflare) com **bloqueio por sessão/comportamento** após múltiplas tentativas de bypass (quebrando o loop iterativo de mutação de payloads por LLMs).
- [ ] Deception / canary tokens: credenciais isca, endpoints ou registros sentinela que disparam alerta imediato de alta fidelidade se tocados por agentes de reconhecimento.
- [ ] Plano de resposta escrito: quem aciona, como isolar, como rotacionar segredos, como comunicar.
- [ ] Política de divulgação de vulnerabilidades e `security.txt`, autorizando testes de boa-fé.
- [ ] Clientes conseguem obter os logs de auditoria das próprias contas.

---

## 16. Backup, privacidade e LGPD

Incidente com dado pessoal que pode causar risco relevante deve ser comunicado à ANPD e aos titulares em 3 dias úteis (Res. CD/ANPD 15/2024).

### Backup
- [ ] **Bloqueante** · Backups automáticos, cifrados e em projeto separado, para resistir a ransomware.
- [ ] Restore testado de verdade, com RPO e RTO definidos.

### Privacidade e LGPD
- [ ] **Bloqueante** · Modelo de comunicado e responsáveis definidos para incidentes. Prazo de 3 dias úteis, com complemento possível em até 20 dias úteis.
- [ ] Dados sensíveis classificados, com proteção definida por nível.
- [ ] Coleta só do dado necessário.
- [ ] Dado sensível cifrado em nível de campo e mascarado em telas e logs.
- [ ] Base legal, política de privacidade e fluxo de exclusão/exportação para o titular.
- [ ] Retenção definida e descarte automático.
- [ ] Operadores avisam o controlador sem demora; contratos com quem recebe os dados.

---

## 17. Domínio, custo de nuvem e fornecedores

Um orçamento só com alertas não corta gasto: para conter um ataque de custo é preciso automação ou quota.

### Domínio e e-mail
- [ ] Registro CAA dizendo quais autoridades podem emitir certificado.
- [ ] Trava de transferência no registrador, MFA na conta do registrador e DNSSEC.
- [ ] Subdomínios auditados contra takeover: ao desligar um serviço, apagar o DNS primeiro; ao criar, provisionar o host antes do DNS.
- [ ] SPF, DKIM e DMARC configurados.

### Custo
- [ ] **Bloqueante** · Alerta de orçamento no GCP e quotas por API e por usuário, com corte automatizado via Pub/Sub onde fizer sentido.

### Fornecedores (NIST CSF 2.0, GV.SC)
- [ ] Inventário de fornecedores por criticidade, com avaliação de segurança antes de contratar.
- [ ] Requisitos de segurança e de aviso de incidente no contrato.
- [ ] Fornecedores incluídos no plano de resposta a incidentes.
- [ ] Desligamento ao fim do contrato: acessos revogados e dados devolvidos ou apagados.

---

## 18. App móvel (OWASP MASVS)

Só se aplica quando há app Android ou iOS. O app pode ser descompilado: tudo que vai nele é público, e o servidor nunca confia nele.

- [ ] **Bloqueante** · Nenhum segredo ou chave de API embutido no APK/IPA.
- [ ] **Bloqueante** · Nenhum dado sensível em texto aberto no aparelho; usar Keystore/Keychain. Nada vaza em backup, log, área de transferência ou teclado.
- [ ] **Bloqueante** · TLS em todo o tráfego, sem aceitar certificado inválido; certificate pinning para os próprios endpoints.
- [ ] Autorização feita no servidor; biometria/PIN destravam credencial no hardware, nunca um booleano; operações sensíveis pedem autenticação extra.
- [ ] Intents, deep links e content providers não expostos a outros apps; deep links validados.
- [ ] WebView sem JavaScript desnecessário e sem ponte JS→nativo aberta.
- [ ] Telas sensíveis bloqueiam captura e ficam ocultas no seletor de apps.
- [ ] Versão mínima de sistema operacional atualizada e mecanismo de atualização forçada.
- [ ] App Attestation (Google Play Integrity API / Apple App Attest) para diferenciar app legítimo de agentes, scripts e emuladores.
- [ ] Apps financeiros: detecção de root/jailbreak, anti-tampering, ofuscação e detecção de instrumentação (Frida).
- [ ] Permissões mínimas, transparência sobre a coleta e revogação de consentimento.

---

## 19. Pagamentos com cartão (PCI DSS 4.0.1)

Só se aplica quando a aplicação toca dado de cartão; a forma mais barata de cumprir é não tocar, usando iframe ou redirect do gateway e tokenização.

- [ ] **Bloqueante** · CVV, trilha e PIN nunca armazenados após a autorização, nem cifrados.
- [ ] **Bloqueante** · PAN mascarado na tela (no máximo 6 primeiros e 4 últimos dígitos) e ilegível onde é guardado.
- [ ] **Bloqueante** · Scan externo por ASV aprovado a cada 90 dias, além de scan interno.
- [ ] *(a confirmar)* 6.4.3: inventário, justificativa, autorização e checagem de integridade de todo script da página de pagamento (CSP + SRI), contra skimming.
- [ ] *(a confirmar)* 11.6.1: alerta de alteração em headers e conteúdo da página de pagamento, pelo menos semanal.
- [ ] *(a confirmar)* Senha com mínimo de 12 caracteres (8.3.6), bloqueio após no máximo 10 tentativas por 30 minutos (8.3.4) e MFA em todo acesso ao ambiente de cartão (8.4.2).
- [ ] *(a confirmar)* Pentest anual e após mudança significativa, incluindo teste de segmentação.
- [ ] *(a confirmar)* Alerta quando controle crítico para de funcionar (10.7.2) e procedimento para PAN encontrado onde não deveria (12.10.7).
- [ ] *(a confirmar)* SAQ A: desde 2025, quem usa iframe ou redirect confirma que o próprio site não é suscetível a ataques de script contra o fluxo de pagamento.

---

## 20. LLM e agentes (OWASP LLM 2026, Agentic 2026)

Só se aplica quando a aplicação usa LLM. Regra de base: todo conteúdo que o modelo lê é dado, e toda saída do modelo é entrada não confiável.

- [ ] **Bloqueante** · Defesa arquitetural contra prompt injection: separação entre dados não confiáveis e controle de fluxo; validação determinística de parâmetros de ferramentas fora do modelo; conteúdo externo nunca controla destinos sensíveis (URL, destinatário de e-mail, filtro de permissão) sem política determinística ou aprovação.
- [ ] **Bloqueante** · Saída do modelo validada antes de ir para HTML, SQL, shell ou ferramentas; em interfaces de chat/LLM, bloquear renderização automática de imagens externas (Markdown) e aplicar CSP `img-src` estrito contra exfiltração.
- [ ] **Bloqueante** · Agência mínima: só as ferramentas e permissões necessárias, com identidade própria do agente, nunca credencial de humano.
- [ ] **Bloqueante** · DLP/mascaramento de PII e segredos na entrada e saída do modelo; *Zero Data Retention* e *opt-out* de treinamento confirmados por contrato/configuração no provedor de LLM.
- [ ] Confirmação humana em ações irreversíveis, mostrando o efeito real para não haver aprovação às cegas.
- [ ] Nenhum segredo em system prompt ou contexto oculto; controle de acesso aplicado na busca do RAG, por usuário/tenant.
- [ ] Segurança de MCP e ferramentas: integridade/pinning de schemas e descrições contra *tool poisoning* e *rug pulls*; credenciais isoladas por servidor MCP.
- [ ] Controle de agentes autônomos (ASI10): kill switch imediato, limite rígido de iterações/chamadas de ferramenta (circuit breaker), logs imutáveis da trajetória completa e detecção de desvio comportamental.
- [ ] Execução de código gerado só em sandbox.
- [ ] Memória persistente e base vetorial protegidas contra envenenamento.
- [ ] Comunicação entre agentes autenticada; limite contra falhas em cascata.
- [ ] Limite de consumo e de custo por usuário.
- [ ] Modelos, datasets e plugins de fontes confiáveis e verificadas.
- [ ] Respostas factuais críticas com fonte ou revisão, contra desinformação.

---

## 21. Validação final e depois do go-live

O go-live só acontece com os bloqueantes fechados e o risco residual aceito por escrito por um responsável.

### Antes do go-live
- [ ] **Bloqueante** · Modelagem de ameaças (STRIDE): o que temos de valor, quem atacaria e por onde.
- [ ] **Bloqueante** · SAST no código (Semgrep, CodeQL, SonarQube) e DAST na aplicação rodando (OWASP ZAP, Burp).
- [ ] **Bloqueante** · Pentest por quem não escreveu o código, para aplicações com dado sensível ou financeiro.
- [ ] **Bloqueante** · Achados críticos e altos corrigidos e retestados.
- [ ] Red teaming / DAST assistido por agentes autônomos para testar lógica de negócio e encadeamento de falhas antes do go-live.
- [ ] Revisão contra OWASP Top 10:2025, API Security Top 10 e ASVS 5.0 nível 2.
- [ ] Varredura da superfície externa (`nmap`; Shodan/Censys no próprio domínio).
- [ ] Code review com foco em segurança em autenticação, autorização, pagamento e código gerado por IA.
- [ ] *(Perfil B/C)* **Bloqueante** · Testes independentes de cenários financeiros: ATO (recuperação e troca de dispositivo confiável), alteração de destinatário pós-autorização, tentativa de criação artificial de crédito, indisponibilidade do motor antifraude e tentativa de agente executar movimentação fora das permissões.
- [ ] *(Perfil B/C)* **Bloqueante** · Evidência verificável, responsável pela execução e aprovação formal vinculados a cada controle bloqueante.

### Depois do go-live
- [ ] Scans e patches recorrentes, com prazo por severidade.
- [ ] Revisão trimestral de acessos e rotação de segredos.
- [ ] Pentest anual ou a cada mudança grande.
- [ ] Treinamento do time contra phishing, vishing/deepfake e engenharia social.

---

# Anexo Financeiro (Perfis B e C)

As seções 22 a 26 complementam as seções 1 a 21 sem repeti-las. Aplique conforme o perfil da aplicação.

## 22. Identidade digital, KYC e dispositivos (Perfil B — NIST SP 800-63A-4)

Autenticar uma conta não equivale a provar que a pessoa é quem afirma ser; esta seção cobre abertura de conta, prova de identidade e proteção contra tomada de conta (ATO).

- [ ] **Bloqueante** · Validação de identidade (KYC/KYB) antes da abertura de conta, com conferência de documentos e consistência cadastral (CPF/CNPJ, nome, data) em fontes confiáveis.
- [ ] **Bloqueante** · Biometria facial com prova de vida (*liveness*) resistente a ataques de apresentação (foto, vídeo, máscara, deepfake) e proteção contra injeção de imagem/vídeo diretamente no fluxo de captura.
- [ ] **Bloqueante** · Aprovação de cadastro nunca depende exclusivamente de um único sinal biométrico ou de decisão de LLM; cadastros classificados como alto risco não recebem aprovação automática sem revisão adicional/humana.
- [ ] **Bloqueante** · Vínculo de dispositivo confiável mantido no servidor (nunca confiar apenas em ID enviado pelo app); novo dispositivo exige validação antes de operações financeiras de risco, e o cliente consegue consultar e revogar dispositivos associados.
- [ ] Detecção de documentos editados/sintéticos (IA generativa) e de identidades sintéticas (múltiplas contas no mesmo documento, dispositivo, telefone ou criadas em massa com padrão técnico semelhante).
- [ ] Alterações cadastrais sensíveis (telefone, e-mail, fator) geram notificação em canal independente previamente validado e período de segurança (*cooldown*) para operações de alto valor; sinais de SIM Swap/geolocalização tratados como risco, não prova definitiva.
- [ ] Decisões de aprovação, reprovação e revisão registradas em trilha auditável, com política de retenção/descarte das evidências e avaliação de segurança dos fornecedores de biometria/KYC.

---

## 23. Integridade do ledger e reconciliação (Perfil B)

Impede criação artificial de saldo, duplicidade de liquidação e inconsistência entre o sistema interno e provedores externos.

- [ ] **Bloqueante** · Lançamentos contábeis/financeiros consistentes (partidas dobradas quando aplicável) com histórico imutável; saldo sempre derivado de registros autorizados, nunca editável diretamente por API genérica ou painel admin.
- [ ] **Bloqueante** · Validação da origem dos créditos antes de disponibilizá-los; impedir uso de saldo pendente/não liquidado quando a política não permitir; estornos e devoluções sempre vinculados à transação original.
- [ ] **Bloqueante** · Autorização vinculada ao valor, moeda, conta de origem e destinatário efetivo (qualquer alteração invalida a autorização), com identificador único não reutilizável, máquina de estados fechada e proteção contra replay e dupla liquidação.
- [ ] **Bloqueante** · Reconciliação automatizada entre transações autorizadas, processadas e extratos/arquivos de liquidação externa, bloqueando operações dependentes em divergências críticas até análise.
- [ ] Correções financeiras executadas apenas por lançamento compensatório (preservando o registro original); área de reconciliação independente de quem origina as transações.
- [ ] Restore de backup de banco financeiro testado garantindo que não permita reprocessamento/reaproveitamento de transações já liquidadas.

---

## 24. Motor antifraude transacional, contenção e indicadores (Perfil B)

Avalia legitimidade em tempo real mesmo quando a transação vem de credencial válida, e garante capacidade de interromper perdas em minutos.

- [ ] **Bloqueante** · Avaliação de risco em tempo real no servidor antes da autorização definitiva, combinando **regras determinísticas** (bloqueios obrigatórios) e **análise comportamental** (perfil histórico, valor, horário, dispositivo, beneficiário e alterações cadastrais recentes).
- [ ] **Bloqueante** · Fail-closed em operações críticas: falha ou indisponibilidade do motor antifraude (ou de modelos ML) nunca aprova automaticamente operações críticas nem desabilita regras determinísticas.
- [ ] **Bloqueante** · Limites de velocidade e valor acumulado por conta, dispositivo e beneficiário; avaliação de risco de novos beneficiários e detecção de fracionamento (*smurfing*), dispersão rápida e contas de passagem (*money mule*).
- [ ] **Bloqueante** · Contenção emergencial operacional (sem depender de um único admin): bloqueio imediato de conta ou beneficiário suspeito, suspensão de transferências, revogação centralizada de sessões/credenciais e *circuit breaker* para integrações financeiras.
- [ ] **Bloqueante** · Proteção dos modelos antifraude: integridade/proveniência dos dados de treino contra envenenamento, controle de versão com rollback, aprovação obrigatória e testes antes de publicar mudança de regra ou modelo.
- [ ] Registro auditável da pontuação de risco, sinais utilizados, versão da regra/modelo e decisão; liberações manuais e exceções exigem justificativa, evidência e responsável.
- [ ] Monitoramento contínuo de *model drift* e **indicadores pós-go-live** acompanhados por produto/canal: taxa de ATO, taxa e perda financeira por fraude, falsos positivos/negativos, MTTD, MTTC, disponibilidade do motor antifraude, tempo de MED (quando aplicável) e divergências de reconciliação.

---

## 25. PAM, segregação de funções e certificados/HSM (Perfil B/C)

Protege contra ameaça interna e comprometimento de privilégios ou chaves de assinatura financeira.

- [ ] **Bloqueante** · Acesso privilegiado à produção via cofre/PAM, temporário (*Just-in-Time*), com MFA resistente a phishing, sem contas compartilhadas e sem acesso direto de desenvolvedores ao banco de produção.
- [ ] **Bloqueante** · Segregação de funções: a mesma identidade não desenvolve, aprova e publica sozinha alterações críticas em produção, regras antifraude, limites financeiros globais ou certificados.
- [ ] **Bloqueante** · Chaves privadas de certificados financeiros e de assinatura mantidas em HSM (ou serviço criptográfico equivalente não exportável), com inventário centralizado, separação entre administrador e solicitante, e procedimento testado de revogação emergencial.
- [ ] **Bloqueante** · Administradores da aplicação não conseguem apagar ou modificar unilateralmente logs de auditoria.
- [ ] Acesso emergencial (*break-glass*) com credenciais controladas, justificativa obrigatória, alerta imediato e revisão posterior; gravação de sessões administrativas em ambientes críticos.
- [ ] Detecção de ameaças internas: alertas para consultas ou exportações em massa de clientes, acessos administrativos fora do padrão e tentativas de desabilitar auditoria.

---

## 26. Pix, DICT, MED e governança regulatória (Perfil C — condicional)

Aplica-se a participantes e integradores do Pix conforme seu papel operacional. Prazos e normativos do Banco Central mudam com frequência: itens marcados *(a confirmar)* devem ser conferidos no texto oficial vigente do BCB antes de uso em auditoria.

- [ ] **Bloqueante** · Integração segura com o DICT considerando informações de segurança e marcações de fundada suspeita de fraude na avaliação de risco, com contingência segura em indisponibilidade e atualização periódica *(a confirmar periodicidade no regulamento vigente)*.
- [ ] **Bloqueante** · Cadastro, alteração, exclusão, reivindicação de posse e portabilidade de chaves Pix protegidos contra sessão comprometida; respeitar requisitos vigentes de cadastro de dispositivos e limites para dispositivos não cadastrados.
- [ ] **Bloqueante** · Fluxo de retenção/tempo adicional para análise de transações Pix suspeitas (com notificação e opção de cancelamento pelo pagador conforme Manual de Tempos vigente) e **bloqueio cautelar** de recursos recebidos sob suspeita *(a confirmar prazos vigentes no BCB)*.
- [ ] **Bloqueante** · Processo operacional do **MED** (Mecanismo Especial de Devolução): abertura, rastreamento de movimentações subsequentes, bloqueio de recursos disponíveis, controle de prazos e trilha auditável.
- [ ] **Bloqueante** · Notificações de infração, marcações de fraude e compartilhamento de indícios de fraude (Res. Conjunta nº 6/2023): evidências documentadas, consentimento prévio quando exigido, fluxo de revisão/cancelamento e respeito a sigilo bancário/PLD.
- [ ] **Bloqueante** · Matriz regulatória mapeando obrigações aplicáveis (Res. BCB nº 142/2021, Res. CMN nº 4.893/2021 ou Res. BCB nº 85/2021, Regulamento do Pix e atualizações vigentes — *a confirmar no portal do BCB*) aos controles técnicos/operacionais e evidências auditáveis.

---

## O que este checklist não cobre

Três lacunas conhecidas precisam de conferência própria antes de o checklist ser tratado como completo.

- **Outras nuvens.** Só o CIS de GCP foi conferido. Se houver AWS ou Azure, falta o CIS Foundations Benchmark delas.
- **PCI DSS e normativos do BCB.** Os subitens marcados *(a confirmar)* nas seções 19 e 26 não substituem a leitura do texto oficial vigente (PDF do PCI SSC / busca de normas do Banco Central) antes de auditoria ou homologação.
- **ASVS nível 3.** Os requisitos mais exigentes do ASVS 5.0 entraram só quando são baratos de implementar. Sistemas críticos devem ser revisados contra o nível 3 completo.

---

## Referências

- OWASP Top 10:2025
- OWASP ASVS 5.0.0
- OWASP API Security Top 10 2023
- OWASP Top 10 for LLM Applications 2026
- OWASP Top 10 for Agentic Applications 2026
- OWASP Top 10 CI/CD Security Risks
- OWASP Kubernetes Top Ten 2025
- OWASP Non-Human Identities Top 10 2025
- OWASP MASVS
- OWASP Password Storage Cheat Sheet
- CWE Top 25 de 2025
- NIST SP 800-63A-4 · NIST SP 800-63B-4 · NIST CSF 2.0 (GV.SC)
- RFC 9700, OAuth 2.0 Security BCP
- CIS GCP Foundation Benchmark v3.0 (lista via Prowler)
- CISA Secure by Design Pledge · CISA KEV
- PortSwigger, Top 10 web hacking techniques of 2025
- Verizon DBIR 2026
- PCI DSS 4.0.1
- Banco Central do Brasil — Regulamento do Pix, Manual de Tempos, Res. BCB nº 142/2021, Res. Conjunta nº 6/2023, Res. CMN nº 4.893/2021 / Res. BCB nº 85/2021 *(conferir versões vigentes)*
- ANPD, Resolução CD/ANPD nº 15/2024 (comunicação de incidentes)

