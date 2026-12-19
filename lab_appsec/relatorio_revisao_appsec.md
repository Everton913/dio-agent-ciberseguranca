# 🧪 Relatório de Revisão AppSec — Antes e Depois (Laboratório SQLite)

Este relatório aplica exatamente o **formato padronizado** definido na skill [`skills/vulnerability-analysis/SKILL.md`](../skills/vulnerability-analysis/SKILL.md) e a matriz de severidade de [`agent/knowledge/security-basics.md`](../agent/knowledge/security-basics.md).

---

## Contexto Coletado (Etapa 1)

- **Escopo e autorização:** código fictício criado pelo próprio estudante exclusivamente para laboratório educacional local.
- **Ambiente:** Python 3 com banco SQLite em memória (`:memory:`).
- **Exposição de rede:** nenhuma no laboratório (mas o padrão seria crítico se publicado em uma API ou site web).
- **Autenticação e privilégios:** função de login que consulta usuários comuns e um usuário de perfil administrativo (`admin_lab`).
- **Objetivo:** identificar falhas de autenticação, classificar risco, aplicar correção e revalidar.

---

## Análise Inicial — `lab_appsec/app_vulneravel.py` (Antes)

### Achado 1: SQL Injection na consulta de autenticação

- **Vulnerabilidade / CWE:** SQL Injection (`CWE-89` — *Improper Neutralization of Special Elements used in an SQL Command*)
- **Referência (OWASP / MITRE ATT&CK):** `OWASP A03:2021 — Injection` | `MITRE ATT&CK T1190 — Exploit Public-Facing Application`
- **Pilar CIA afetado:** **Confidencialidade** e **Integridade** (com risco potencial à Disponibilidade dependendo das permissões do banco)
- **Impacto:** **Crítico** — permitiria burlar a autenticação, acessar contas de maior privilégio e potencialmente ler ou alterar dados.
- **Probabilidade:** **Alta** — caso exposto em aplicação real, a entrada do usuário é interpolada diretamente na string SQL sem qualquer separação entre código e dado.
- **Severidade Final:** **Crítica** (`Crítico × Alta`)

### Achado 2: Senhas armazenadas em texto claro

- **Vulnerabilidade / CWE:** Armazenamento inseguro de credenciais (`CWE-256` / `CWE-312` — *Plaintext Storage of a Password*)
- **Referência (OWASP / MITRE ATT&CK):** `OWASP A02:2021 — Cryptographic Failures` | `MITRE ATT&CK T1552 — Unsecured Credentials`
- **Pilar CIA afetado:** **Confidencialidade**
- **Impacto:** **Alto** — qualquer leitura indevida da tabela `usuarios` expõe imediatamente as senhas reais de todas as contas.
- **Probabilidade:** **Média** — depende de acesso à base de dados ou falha complementar de leitura.
- **Severidade Final:** **Alta** (`Alto × Média`)

**Causa raiz:** em `autenticar_vulneravel()`, a função utiliza uma *f-string* para montar a instrução SQL misturando comandos e dados do usuário, e compara a senha diretamente em texto simples.

---

## Correções Aplicadas — `lab_appsec/app_corrigido.py` (Depois)

1. **Consultas parametrizadas (*Prepared Statements*):** substituição da concatenação por placeholders `?` (`WHERE usuario = ?` passando `(usuario,)` separadamente). O driver do SQLite passa a tratar a entrada estritamente como **dado**, nunca como sintaxe SQL.
2. **Hash seguro de senhas com *salt*:** substituição do texto claro por `hashlib.pbkdf2_hmac("sha256", ...)` com *salt* aleatório de 16 bytes gerado via `os.urandom(16)` e 200.000 iterações.
3. **Comparação em tempo constante:** utilização de `hmac.compare_digest()` para reduzir risco de ataques de temporização (*timing attacks*).
4. **Rejeição de entradas vazias:** validação básica antes da consulta ao banco.

---

## Validação Pós-Correção (Etapa 5)

| Achado | Status após correção | Evidência de validação |
| :--- | :--- | :--- |
| **SQL Injection (`CWE-89`)** | **Mitigado** | A consulta usa placeholders `?`; o autoteste em `app_corrigido.py` confirma que entradas com metacaracteres SQL são rejeitadas (`False`) e o login válido funciona (`True`). |
| **Senhas em texto claro (`CWE-256`)** | **Mitigado** | A tabela armazena apenas `salt_hex` e `hash_senha_hex` gerados com PBKDF2-HMAC-SHA256 e comparação em tempo constante. |

### Risco residual e próximos passos para produção (DevSecOps)
- Em uma aplicação web real, ainda seria necessário adicionar **limite de tentativas (*rate limiting*)**, **MFA** para contas privilegiadas, **HTTPS/TLS**, logs estruturados de falha de login e revisão automatizada (SAST) no pipeline antes de publicar em produção.
