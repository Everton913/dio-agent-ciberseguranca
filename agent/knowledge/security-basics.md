# Fundamentos de Cibersegurança (Base de Conhecimento)

Este arquivo fornece ao **DIO Agent** os fundamentos essenciais de segurança defensiva para apoiar a skill `skills/vulnerability-analysis/SKILL.md` e conversas sobre cibersegurança em nível introdutório e intermediário.

---

## 1. Vulnerabilidade, Ameaça e Risco

Esses três termos não são sinônimos e aparecem em toda análise profissional:

- **Vulnerabilidade:** é uma **fraqueza** em um sistema, código, configuração ou processo (ex.: concatenar entrada do usuário em uma consulta SQL, manter senha fraca em um serviço exposto ou deixar o sistema desatualizado).
- **Ameaça:** é qualquer **agente, evento ou ação** com potencial de explorar uma vulnerabilidade e causar dano (ex.: um atacante automatizado na internet, um *malware* ou até um erro humano).
- **Risco:** é a **combinação da probabilidade** de uma ameaça explorar uma vulnerabilidade **com o impacto** que isso causaria ao ativo ou negócio.

> **Relação prática:** `Risco = Probabilidade × Impacto`  
> Uma vulnerabilidade em um servidor de teste 100% isolado tem um risco diferente da mesma vulnerabilidade em um servidor exposto à internet com dados de clientes.

---

## 2. Matriz Simplificada de Severidade (Impacto × Probabilidade)

Use esta tabela para padronizar a severidade final dos achados:

| Impacto \ Probabilidade | Baixa | Média | Alta |
| :--- | :--- | :--- | :--- |
| **Crítico** | Média | Alta | **Crítica** |
| **Alto** | Média | Alta | **Crítica** |
| **Médio** | Baixa | **Média** | Alta |
| **Baixo** | **Baixa** | Baixa | Média |

Critérios rápidos:
- **Probabilidade Alta:** serviço exposto à internet, falha simples de explorar ou ausência de autenticação/rate limit.
- **Probabilidade Média:** requer acesso à rede interna, conta de baixo privilégio ou condição específica.
- **Probabilidade Baixa:** exige acesso físico, múltiplos pré-requisitos improváveis ou ambiente isolado.
- **Impacto Crítico/Alto:** acesso administrativo, vazamento amplo de dados sensíveis, adulteração crítica ou parada total de serviço essencial.
- **Impacto Médio/Baixo:** exposição limitada de informações não críticas ou impacto restrito a um recurso secundário.

---

## 3. Tríade CIA (Confidencialidade, Integridade e Disponibilidade)

Todo controle de segurança protege ao menos um dos três pilares:

- **Confidencialidade (C):** garantir que apenas pessoas ou sistemas autorizados acessem a informação (ex.: criptografia em trânsito com TLS/SSH, controle de permissões, hash de senhas).
- **Integridade (I):** garantir que dados e configurações não sejam alterados de forma indevida ou sem rastreabilidade (ex.: consultas parametrizadas, hashes SHA-256, revisão de código, logs de auditoria).
- **Disponibilidade (D):** garantir que sistemas e dados estejam acessíveis quando necessário (ex.: backups testados, redundância, atualização e proteção contra sobrecarga/DoS).

---

## 4. Referências de Classificação (Defensivas)

- **CWE (*Common Weakness Enumeration*):** catálogo de tipos de fraquezas de software (ex.: `CWE-89` — SQL Injection; `CWE-798` — credenciais fixas no código).
- **OWASP Top 10:** lista das categorias de risco mais críticas em aplicações web (ex.: `A03:2021 — Injection`; `A01:2021 — Broken Access Control`; `A07:2021 — Identification and Authentication Failures`).
- **MITRE ATT&CK:** base de conhecimento de táticas e técnicas usadas em intrusões, útil para mapear detecção e defesa (ex.: `T1190 — Exploit Public-Facing Application`; `T1078 — Valid Accounts`; `T1110 — Brute Force`).

---

## 5. Boas Práticas de Segurança em Aplicações (AppSec)

- **Consultas parametrizadas (*Prepared Statements*):** nunca concatene entrada do usuário diretamente em comandos SQL. Separe estrutura da consulta e dados.
- **Validação e sanitização no servidor:** valide tipo, formato e tamanho das entradas no *back-end* (validação no front-end é apenas usabilidade).
- **Armazenamento seguro de senhas:** nunca salve senhas em texto claro. Use funções de derivação lentas e com *salt* (como Argon2, bcrypt ou `PBKDF2`) e comparação em tempo constante (`hmac.compare_digest`).
- **Nenhum segredo no código:** chaves de API, senhas e tokens nunca devem ir para repositórios Git; use variáveis de ambiente ou gerenciadores de segredos.
- **Mensagens de erro genéricas:** não devolva *stack traces* ou detalhes do banco de dados para o usuário final.
- **Fluxo DevSecOps:** revise alterações de código e dependências antes de promover para produção.

---

## 6. Boas Práticas de Hardening Linux (Infraestrutura)

- **Princípio do menor privilégio:** opere no dia a dia com usuário comum e use `sudo` apenas quando necessário.
- **SSH endurecido (`/etc/ssh/sshd_config`):** desabilite login remoto direto como `root` (`PermitRootLogin no`), prefira autenticação por chaves criptográficas (`PasswordAuthentication no`) e mantenha o OpenSSH atualizado.
- **Redução da superfície de ataque:** mantenha apenas os serviços e portas estritamente necessários abertos (confira com `ss -tuln`).
- **Firewall local (UFW):** negue conexões de entrada por padrão e libere apenas portas/IPs autorizados.
- **Atualizações contínuas:** aplique patches de segurança regularmente (`apt update && apt upgrade`).
- **Visibilidade e logs:** monitore eventos de autenticação em `/var/log/auth.log` (ou `journalctl`) e considere proteção ativa como `Fail2Ban` para serviços expostos.
