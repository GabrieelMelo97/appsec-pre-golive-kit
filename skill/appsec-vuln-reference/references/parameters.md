# Parâmetros numéricos de referência

Use estes valores ao dizer se uma configuração está adequada. Cite a fonte. "(a confirmar)" = de memória, conferir antes de citar como norma.

## Senhas (NIST SP 800-63B-4; ASVS V6)
| Item | Valor |
| --- | --- |
| Mínimo, senha como único fator | 15 caracteres (SHALL) |
| Mínimo, senha como parte de MFA | 8 caracteres |
| Máximo suportado | ≥ 64 caracteres (SHOULD) |
| Regras de composição | proibidas (SHALL NOT) |
| Troca periódica | proibida; só com evidência de comprometimento |
| Blocklist | obrigatória: vazadas, dicionário, contexto (nome do serviço, usuário) |
| Dicas e perguntas de segurança | proibidas |
| Colar / gerenciador de senha | permitir |
| Truncar senha | proibido |
| Falhas consecutivas por autenticador | ≤ 100, depois bloquear o autenticador |
| Salt | ≥ 32 bits, único por senha |
| ASVS | 6.2.1 ≥ 8 (15 recomendado); 6.2.4 top 3000 senhas comuns; 6.2.9 ≥ 64 |
| PCI DSS 8.3.6 | ≥ 12 caracteres (a confirmar) |
| PCI DSS 8.3.4 | bloqueio após ≤ 10 tentativas, ≥ 30 min (a confirmar) |
| Conflito NIST × PCI | No escopo de cartão (CDE), prevalece o parâmetro mais restritivo (ex.: bloqueio em 10 tentativas do PCI e 15 chars sem MFA do NIST) |

## Hash de senha (OWASP Password Storage Cheat Sheet)
| Algoritmo | Parâmetros mínimos |
| --- | --- |
| Argon2id (preferido) | m=19 MiB (19456 KiB), t=2, p=1; equivalentes: m=46 MiB t=1; m=12 MiB t=3; m=9 MiB t=4; m=7 MiB t=5 |
| scrypt | N=2^17, r=8, p=1 |
| bcrypt (legado) | cost ≥ 10; senha limitada a 72 bytes |
| PBKDF2 (FIPS) | HMAC-SHA256 600.000 iterações; SHA512 220.000 |
| Inaceitável | MD5, SHA-1, SHA-256 puro, qualquer hash sem salt, criptografia reversível |
Pepper opcional, guardado fora do banco (cofre/HSM).

## MFA e OTP (NIST 800-63B-4; ASVS 6.5, 6.6)
- AAL2: oferecer pelo menos uma opção resistente a phishing. AAL3: obrigatória, chave não exportável (passkey sincronizável não serve para AAL3).
- Não resistem a phishing: senha, OTP, SMS, push de aprovação, códigos digitados.
- E-mail não pode ser fator de autenticação out-of-band.
- SMS/voz: "restrito"; sempre oferecer alternativa mais forte.
- Código out-of-band: ≥ 6 dígitos, válido ≤ 10 min. TOTP: janela ≤ 30 s. Uso único.
- Push só de "aprovar" sem transferência de código não é mais aceitável.
- Lookup secrets / códigos OOB: ≥ 20 bits de entropia; hash se < 112 bits.

## Sessão (NIST 800-63B-4; ASVS V7)
| Nível | Duração total | Inatividade |
| --- | --- | --- |
| AAL1 | ≤ 30 dias (SHOULD) | opcional |
| AAL2 | ≤ 24 h (SHOULD) | ≤ 1 h (SHOULD) |
| AAL3 | ≤ 12 h (SHALL) | ≤ 15 min (SHOULD) |
Token de sessão de referência: CSPRNG, ≥ 128 bits. Novo token no login.

## Tokens e OAuth (RFC 9700; ASVS V9, V10)
- Redirect URI: igualdade exata de string (exceção: porta em localhost para apps nativos).
- PKCE obrigatório para clientes públicos, recomendado para confidenciais; só S256.
- Implicit grant: não usar. Resource Owner Password grant: MUST NOT.
- Código de autorização: uso único; validade ≤ 10 min (L1/L2), ≤ 1 min (L3).
- Refresh token de cliente público: rotação ou vinculado ao remetente (mTLS RFC 8705 / DPoP RFC 9449).
- Access token restrito por audiência; resource server rejeita token de outra audiência.
- Autenticação de cliente: preferir mTLS ou `private_key_jwt`.
- JWT: allowlist de algoritmo, rejeitar `none`; validar assinatura antes de ler; checar `exp`, `nbf`, `aud`, `iss`, tipo.

## Criptografia e TLS (ASVS V11, V12)
- ≥ 128 bits de segurança. AES-GCM ou ChaCha20-Poly1305. Sem ECB, sem CBC sem MAC, sem MD5/SHA-1.
- Nonce/IV nunca reutilizado. Comparação em tempo constante.
- TLS 1.2 mínimo, 1.3 preferido; forward secrecy; HSTS max-age ≥ 1 ano (31536000).
- Aleatoriedade: CSPRNG com ≥ 128 bits; UUIDv4 não é segredo.

## Nuvem (CIS GCP v3.0)
- Chaves de conta de serviço gerenciadas pelo usuário: evitar; se existirem, rotação ≤ 90 dias.
- Chaves KMS: rotação ≤ 90 dias. API keys: rotação ≤ 90 dias.
- SSH (22) e RDP (3389) nunca abertos para 0.0.0.0/0.
- Budget do GCP só com alerta NÃO limita gasto; precisa de automação (Pub/Sub) ou quota.

## Vulnerabilidades e patches
- DBIR 2026: exploração de vulnerabilidade = 31% dos vetores iniciais; mediana para correção completa = 43 dias.
- Priorize CVEs no catálogo CISA KEV, independentemente do CVSS.
- PCI DSS: scan externo por ASV a cada 90 dias.
- Sugestão de SLA (não normativo, ajuste à política da empresa): crítica 7 d, alta 30 d, média 90 d, baixa 180 d; **KEV exposto à internet: < 24 h** (com mitigação de borda/virtual patching imediata, pois LLMs automatizam patch diffing em horas).
- Quarentena anti-slopsquatting: exigir idade mínima de publicação para novos pacotes/versões não emergenciais (ex.: 3–7 dias via `minimumReleaseAge` ou proxy de registry) antes de incorporar ao build.
- Quarentena de recuperação de MFA: cooldown de 24–48 h com notificação ao titular quando não houver chave FIDO2 de backup pré-registrada.

## PCI DSS 4.0.1 (a confirmar no texto oficial)
- 3.3.1 sem dado de autenticação sensível (CVV, trilha, PIN) após autorização.
- 3.4.1 PAN mascarado: no máximo 6 primeiros + 4 últimos.
- 6.4.3 scripts da página de pagamento: inventário, justificativa, autorização, integridade.
- 11.6.1 detecção de mudança em headers/conteúdo da página de pagamento, ao menos semanal.
- 8.4.2 MFA em todo acesso ao CDE.
- 11.4 pentest anual e após mudança significativa.

## LGPD (Res. CD/ANPD 15/2024)
- Comunicar ANPD e titulares em 3 dias úteis após confirmar incidente com risco ou dano relevante.
- Complemento possível em até 20 dias úteis.
- Gatilho: incidente confirmado + dado pessoal + risco/dano relevante ao titular. Vulnerabilidade sem incidente não é comunicável.
