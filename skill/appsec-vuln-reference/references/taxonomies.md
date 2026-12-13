# Taxonomias para classificar achados

Use os IDs exatos no relatório. Ordem = ranking oficial.

## OWASP Top 10:2025 — https://top10.owasp.org/2025/
| ID | Categoria | Nota |
| --- | --- | --- |
| A01 | Broken Access Control | inclui SSRF desde 2025 |
| A02 | Security Misconfiguration | subiu de 5º |
| A03 | Software Supply Chain Failures | novo; amplia "Vulnerable and Outdated Components" |
| A04 | Cryptographic Failures | |
| A05 | Injection | inclui XSS |
| A06 | Insecure Design | |
| A07 | Authentication Failures | |
| A08 | Software or Data Integrity Failures | deserialização, integridade de update/artefato |
| A09 | Security Logging & Alerting Failures | |
| A10 | Mishandling of Exceptional Conditions | novo; fail-open, erro que vaza dado, transação parcial |

## CWE Top 25 2025 — https://cwe.mitre.org/top25/archive/2025/2025_cwe_top25.html
1 CWE-79 XSS · 2 CWE-89 SQL injection · 3 CWE-352 CSRF · 4 CWE-862 Missing Authorization · 5 CWE-787 Out-of-bounds Write · 6 CWE-22 Path Traversal · 7 CWE-416 Use After Free · 8 CWE-125 Out-of-bounds Read · 9 CWE-78 OS Command Injection · 10 CWE-94 Code Injection · 11 CWE-120 Classic Buffer Overflow · 12 CWE-434 Unrestricted File Upload · 13 CWE-476 NULL Pointer Dereference · 14 CWE-121 Stack Overflow · 15 CWE-502 Deserialization of Untrusted Data · 16 CWE-122 Heap Overflow · 17 CWE-863 Incorrect Authorization · 18 CWE-20 Improper Input Validation · 19 CWE-284 Improper Access Control · 20 CWE-200 Sensitive Information Exposure · 21 CWE-306 Missing Authentication for Critical Function · 22 CWE-918 SSRF · 23 CWE-77 Command Injection · 24 CWE-639 Authorization Bypass Through User-Controlled Key (IDOR) · 25 CWE-770 Allocation Without Limits

CWEs úteis fora do Top 25: CWE-601 Open Redirect · CWE-611 XXE · CWE-1336 SSTI · CWE-1333 ReDoS · CWE-1236 CSV/Formula Injection · CWE-117 Log Injection · CWE-444 Request Smuggling · CWE-525/524 Cache sensível · CWE-915 Mass Assignment · CWE-1321 Prototype Pollution · CWE-307 Brute Force sem limite · CWE-798 Credencial hardcoded · CWE-312 Dado sensível em claro · CWE-319 Transmissão em claro · CWE-327 Cripto quebrada · CWE-330 Aleatoriedade fraca · CWE-347 Assinatura não verificada (JWT) · CWE-384 Session Fixation · CWE-613 Expiração de sessão insuficiente · CWE-209 Mensagem de erro com dado sensível · CWE-532 Dado sensível em log · CWE-1021 Clickjacking · CWE-942 CORS permissivo · CWE-362 Race condition · CWE-367 TOCTOU · CWE-400 Resource exhaustion · CWE-409 Zip bomb · CWE-22/CWE-59 Zip slip · CWE-1395 Dependência vulnerável.

## ASVS 5.0.0 — https://github.com/OWASP/ASVS/tree/v5.0.0/5.0/en
Capítulos: V1 Encoding and Sanitization · V2 Validation and Business Logic · V3 Web Frontend Security · V4 API and Web Service · V5 File Handling · V6 Authentication · V7 Session Management · V8 Authorization · V9 Self-contained Tokens · V10 OAuth and OIDC · V11 Cryptography · V12 Secure Communication · V13 Configuration · V14 Data Protection · V15 Secure Coding and Architecture · V16 Security Logging and Error Handling · V17 WebRTC.
Níveis: L1 mínimo para qualquer app; L2 padrão para app com dado sensível; L3 alto valor/crítico.

Requisitos mais citados (ID → tema):
- 1.2.4 SQL parametrizado · 1.2.5 OS command · 1.3.1 sanitizar HTML rico · 1.3.2 sem eval · 1.3.6 SSRF allowlist · 1.3.7 sem template de entrada · 1.3.12 ReDoS · 1.5.1 XXE · 1.5.2 deserialização · 1.2.10 CSV injection
- 2.3.1 fluxo sem pular etapas · 2.3.3 transação tudo-ou-nada · 2.3.4 locking contra double-spend · 2.4.1 anti-automação
- 3.3.1–3.3.4 cookies (Secure, SameSite, __Host-, HttpOnly) · 3.4.1 HSTS · 3.4.2 CORS · 3.4.3 CSP · 3.5.1 CSRF · 3.5.5 postMessage · 3.5.6 sem JSONP · 3.6.1 SRI
- 4.1.3 headers de proxy não sobrescrevíveis · 4.2.1 request smuggling · 4.3.1/4.3.2 GraphQL limites e introspection · 4.4.1/4.4.2 WebSocket WSS e Origin
- 5.2.2 magic bytes · 5.2.3 zip bomb · 5.3.1 upload não executável · 5.3.2 caminho gerado pelo servidor · 5.3.3 zip slip · 5.4.3 antivírus
- 6.2.1 senha ≥ 8 (15 recomendado) · 6.2.5 sem regras de composição · 6.2.10 sem rotação periódica · 6.2.12 senha vazada · 6.3.1 brute force/credential stuffing · 6.3.2 sem conta padrão · 6.3.8 sem enumeração de usuário · 6.4.3 reset não contorna MFA · 6.5.5 validade de OTP · 6.6.4 push bombing · 6.8.3 SAML replay
- 7.2.3 token 128 bits CSPRNG · 7.2.4 novo token no login · 7.3.1/7.3.2 timeouts · 7.4.1 logout invalida · 7.5.1 reautenticação
- 8.2.1 permissão por função · 8.2.2 IDOR/BOLA · 8.2.3 BOPLA (campo) · 8.3.1 autorização no servidor · 8.4.1 multi-tenant
- 9.1.1 validar assinatura · 9.1.2 algoritmo allowlist, sem none · 9.1.3 jku/x5u/jwk · 9.2.1 exp/nbf · 9.2.3 aud
- 10.2.1 PKCE/state · 10.4.1 redirect URI exato · 10.4.4 sem implicit/password grant · 10.4.6 PKCE S256 · 10.5.1 nonce
- 11.3.2 AES-GCM · 11.4.1 sem MD5 · 11.4.2 hash de senha · 11.5.1 CSPRNG, UUID não serve
- 12.1.1 TLS atual · 12.2.1 TLS externo sem fallback · 12.3.2 validar certificado
- 13.3.1 cofre de segredos · 13.4.1 .git exposto · 13.4.2 debug desligado · 13.4.5 docs/monitoramento internos expostos
- 14.2.1 sem dado sensível em URL · 14.2.3 sem dado para rastreadores · 14.2.5 cache deception · 14.3.3 sem dado sensível em browser storage
- 15.2.4 dependency confusion · 15.3.1 retornar só campos necessários · 15.3.3 mass assignment · 15.3.4 IP do cliente confiável · 15.3.6 prototype pollution · 15.3.7 parameter pollution · 15.4.2 TOCTOU
- 16.3.1 log de autenticação · 16.3.2 log de autorização negada · 16.4.1 log injection · 16.5.1 erro genérico · 16.5.3 fail secure

## OWASP API Security Top 10 2023
API1 BOLA · API2 Broken Authentication · API3 Broken Object Property Level Authorization · API4 Unrestricted Resource Consumption · API5 Broken Function Level Authorization · API6 Unrestricted Access to Sensitive Business Flows · API7 SSRF · API8 Security Misconfiguration · API9 Improper Inventory Management · API10 Unsafe Consumption of APIs

## OWASP Top 10 for LLM Applications 2026 — https://genai.owasp.org/top-10-for-llm-applications-2026/
LLM01 Prompt Injection · LLM02 Sensitive Information Disclosure · LLM03 Excessive Agency · LLM04 Supply Chain · LLM05 Data and Model Poisoning · LLM06 Unbounded Consumption · LLM07 Misinformation · LLM08 Hidden Context Exposure (substitui System Prompt Leakage) · LLM09 Vector and Embedding Weaknesses · LLM10 Improper Output Handling
Atenção: a numeração mudou em relação à edição 2025 (ex.: Excessive Agency era LLM06). Cite o ano.

## OWASP Top 10 for Agentic Applications 2026
ASI01 Agent Goal Hijack · ASI02 Tool Misuse and Exploitation · ASI03 Identity and Privilege Abuse · ASI04 Agentic Supply Chain · ASI05 Unexpected Code Execution · ASI06 Memory & Context Poisoning · ASI07 Insecure Inter-Agent Communication · ASI08 Cascading Failures · ASI09 Human-Agent Trust Exploitation · ASI10 Rogue Agents

## OWASP Top 10 CI/CD Security Risks
CICD-SEC-1 Insufficient Flow Control · 2 Inadequate IAM · 3 Dependency Chain Abuse · 4 Poisoned Pipeline Execution · 5 Insufficient PBAC · 6 Insufficient Credential Hygiene · 7 Insecure System Configuration · 8 Ungoverned 3rd Party Services · 9 Improper Artifact Integrity Validation · 10 Insufficient Logging and Visibility

## OWASP Kubernetes Top 10 2025
K01 Insecure Workload Configurations · K02 Overly Permissive Authorization · K03 Secrets Management Failures · K04 Lack of Cluster Level Policy Enforcement · K05 Missing Network Segmentation · K06 Overly Exposed Components · K07 Misconfigured/Vulnerable Cluster Components · K08 Cluster to Cloud Lateral Movement · K09 Broken Authentication · K10 Inadequate Logging and Monitoring

## OWASP Non-Human Identities Top 10 2025
NHI1 Improper Offboarding · NHI2 Secret Leakage · NHI3 Vulnerable Third-Party NHI · NHI4 Insecure Authentication · NHI5 Overprivileged NHI · NHI6 Insecure Cloud Deployment Configurations · NHI7 Long-Lived Secrets · NHI8 Environment Isolation · NHI9 NHI Reuse · NHI10 Human Use of NHI

## OWASP MASVS (mobile)
STORAGE-1 dado sensível armazenado protegido · STORAGE-2 sem vazamento (backup, log) · CRYPTO-1 cripto forte · CRYPTO-2 gestão de chaves · AUTH-1 protocolos seguros · AUTH-2 autenticação local (biometria/PIN) segura · AUTH-3 autenticação extra em operação sensível · NETWORK-1 tráfego seguro · NETWORK-2 pinning · PLATFORM-1 IPC seguro · PLATFORM-2 WebView segura · PLATFORM-3 UI sem vazamento · CODE-1 SO atualizado · CODE-2 atualização forçada · CODE-3 sem componente vulnerável · CODE-4 validação de entrada · RESILIENCE-1 integridade da plataforma · RESILIENCE-2 anti-tampering · RESILIENCE-3 anti-análise estática · RESILIENCE-4 anti-instrumentação · PRIVACY-1 minimização · PRIVACY-2 anti-identificação · PRIVACY-3 transparência · PRIVACY-4 controle do usuário

## CIS GCP Foundation Benchmark v3.0 (seções)
1 IAM (1.1–1.17) · 2 Logging and Monitoring (2.1–2.16) · 3 Networking (3.1–3.10) · 4 Virtual Machines (4.1–4.12) · 5 Storage (5.1 bucket não público, 5.2 acesso uniforme) · 6 Cloud SQL (MySQL 6.1, PostgreSQL 6.2, SQL Server 6.3, 6.4 SSL, 6.5 sem 0.0.0.0/0, 6.6 sem IP público, 6.7 backups) · 7 BigQuery (7.1 dataset não público, 7.2/7.3 CMEK, 7.4 classificação) · 8 Dataproc (8.1 CMEK)
Destaques: 1.4 sem chave de SA gerenciada pelo usuário · 1.5 SA sem papel admin · 1.6 sem SA User/Token Creator no projeto · 1.7 rotação de chave SA ≤ 90 d · 1.10 KMS ≤ 90 d · 1.13/1.14 API key restrita · 1.17 sem segredo em env var de Cloud Functions · 3.6/3.7 SSH/RDP fechados da internet · 3.8 VPC Flow Logs · 4.9 VM sem IP público.

## PCI DSS 4.0.1 (12 requisitos)
1 Controles de rede · 2 Configuração segura · 3 Proteger dado armazenado · 4 Cripto em trânsito · 5 Antimalware · 6 Sistemas e software seguros · 7 Acesso por necessidade · 8 Identificação e autenticação · 9 Acesso físico · 10 Log e monitoramento · 11 Testes regulares · 12 Políticas
Sub-requisitos 3.3.1, 3.4.1, 6.4.3, 8.3.4, 8.3.6, 8.4.2, 10.7.2, 11.6.1, 12.10.7: (a confirmar) — ver `parameters.md`.

## Links
- OWASP Top 10:2025 https://top10.owasp.org/2025/0x00_2025-Introduction
- ASVS 5.0.0 https://github.com/OWASP/ASVS/tree/v5.0.0/5.0/en
- API Top 10 https://owasp.org/API-Security/editions/2023/en/0x11-t10/
- LLM 2026 https://genai.owasp.org/top-10-for-llm-applications-2026/ · Agentic 2026 https://genai.owasp.org/top-10-for-agentic-applications-2026/
- CI/CD https://owasp.org/www-project-top-10-ci-cd-security-risks/ · K8s https://kubernetes-top10.owasp.org/ · NHI https://owasp.org/www-project-non-human-identities-top-10/2025/top-10-2025/
- MASVS https://mas.owasp.org/MASVS/ · Password Storage https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html
- CWE Top 25 https://cwe.mitre.org/top25/ · NIST 800-63B-4 https://pages.nist.gov/800-63-4/sp800-63b.html · RFC 9700 https://datatracker.ietf.org/doc/html/rfc9700
- CIS GCP via Prowler https://raw.githubusercontent.com/prowler-cloud/prowler/master/prowler/compliance/gcp/cis_3.0_gcp.json
- CISA KEV https://www.cisa.gov/known-exploited-vulnerabilities-catalog · PortSwigger https://portswigger.net/research/top-10-web-hacking-techniques-of-2025
