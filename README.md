# 🤖 DIO Agent — Especialização em Cibersegurança (AppSec & Blue Team)

> Evolução do [**DIO Agent**](https://github.com/digitalinnovationone/dio-agent) com foco em **análise defensiva de vulnerabilidades, avaliação padronizada de risco e mitigação segura**, desenvolvida para o desafio final de evolução do agente com IA na [DIO](https://dio.me).

---

## 🛡️ Especialização Adicionada (e Por Quê)

O agente base foi projetado como um mentor geral de estudos em tecnologia. Neste repositório, ele ganhou uma especialização voltada para **Cibersegurança Defensiva e AppSec** sem treinar nenhum modelo — apenas por meio de instruções, conhecimento estruturado e uma nova skill em Markdown.

**Por que essa abordagem importa:** um chat genérico costuma responder direto com listas de comandos ou correções soltas sem conhecer o cenário. Com esta especialização, o agente passa a agir como um profissional de segurança:

1. **Coleta o contexto antes de sugerir comandos** (escopo autorizado, ambiente, exposição e privilégios);
2. **Classifica cada achado com critério objetivo** (impacto, probabilidade, severidade e pilar da tríade CIA);
3. **Explica a causa raiz e orienta a mitigação** em vez de entregar respostas prontas;
4. **Valida a correção aplicada** para confirmar se a vulnerabilidade foi mitigada ou se restou risco residual.

### ⭐ Melhoria escolhida

Além de reproduzir o fluxo proposto nas aulas (skill, conhecimento, persona e `AGENTS.md`), a melhoria escolhida foi **padronizar o formato de saída da análise de vulnerabilidades** (`CWE`, `OWASP / MITRE ATT&CK`, `Pilar CIA`, `Impacto`, `Probabilidade`, `Severidade Final`) apoiada por uma matriz `Impacto × Probabilidade` em `agent/knowledge/security-basics.md`, e validada em um laboratório local de revisão AppSec antes/depois na pasta `lab_appsec/`.

---

## 📝 Arquivos Criados e Alterados

| Ação | Arquivo | Finalidade |
| :--- | :--- | :--- |
| **Criado** | [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md) | Roteiro passo a passo (5 etapas) com `name`, `description`, regras defensivas e formato padronizado de análise |
| **Criado** | [`skills/vulnerability-analysis/README.md`](skills/vulnerability-analysis/README.md) | Explicação da skill para humanos, matriz de saída e exemplos de prompts |
| **Criado** | [`agent/knowledge/security-basics.md`](agent/knowledge/security-basics.md) | Base de conhecimento: vulnerabilidade, ameaça, risco, matriz de severidade, tríade CIA, OWASP/MITRE, AppSec e hardening Linux |
| **Alterado** | [`agent/persona.md`](agent/persona.md) | Adicionada a seção **Postura em Cibersegurança** (contexto antes de agir, escopo autorizado e foco em causa raiz) |
| **Alterado** | [`AGENTS.md`](AGENTS.md) | Registrados o novo arquivo `agent/knowledge/security-basics.md` e a nova skill `Análise de vulnerabilidades` na tabela de skills |
| **Criado** | [`lab_appsec/app_vulneravel.py`](lab_appsec/app_vulneravel.py) | Exemplo educacional de login com concatenação SQL (SQLite em memória) apenas para revisão |
| **Criado** | [`lab_appsec/app_corrigido.py`](lab_appsec/app_corrigido.py) | Versão mitigada com consulta parametrizada (`?`), `PBKDF2-HMAC-SHA256` com *salt*, `hmac.compare_digest` e autoteste |
| **Criado** | [`lab_appsec/relatorio_revisao_appsec.md`](lab_appsec/relatorio_revisao_appsec.md) | Relatório comparativo antes/depois seguindo exatamente o formato padronizado da skill |

---

## 🧪 Como Executar o Laboratório AppSec Localmente

Com Python 3 instalado, rode na pasta raiz do projeto:

```bash
python lab_appsec/app_corrigido.py
```

O script executa um autoteste defensivo confirmando que o login legítimo é aceito e que entradas com metacaracteres SQL ou campos vazios são rejeitados.

---

## 💻 Prompts de Exemplo para Testar a Nova Skill

- **Cenário de infraestrutura (testa perguntas de contexto antes de agir):**
  ```text
  Tenho um servidor Ubuntu de laboratório exposto na internet com a porta 22 aberta.
  Como devo protegê-lo? Pergunte o contexto antes de sugerir qualquer comando.
  ```
- **Revisão AppSec (antes da correção):**
  ```text
  Atue como especialista em AppSec e analise lab_appsec/app_vulneravel.py.
  Classifique impacto, probabilidade, severidade, pilar CIA, CWE e MITRE ATT&CK.
  ```
- **Revalidação pós-correção:**
  ```text
  Corrigi o código em lab_appsec/app_corrigido.py.
  Faça uma nova revisão e confirme se o SQL Injection foi mitigado.
  ```

---

## 📸 Evidências do Agente em Ação

### 1. Coleta de contexto antes de sugerir comandos (Cenário Ubuntu exposto)

Ao descrever um servidor Ubuntu de laboratório com a porta 22 aberta, o agente seguiu exatamente as regras de `agent/persona.md` e `skills/vulnerability-analysis/SKILL.md`: explicou termos técnicos na hora (*SSH*, *hardening*, `root`) e **perguntou o contexto atual antes de recomendar qualquer comando ou alteração**.

![Agente coletando contexto antes de sugerir comandos no cenário Ubuntu](images/01_agente_perguntando_contexto_ubuntu.png)

### 2. Revisão AppSec padronizada de `lab_appsec/app_vulneravel.py`

Ao pedir a revisão do código vulnerável de laboratório, o agente aplicou todas as etapas da skill `vulnerability-analysis` e a matriz de `agent/knowledge/security-basics.md`:

- **Siglas explicadas na hora** e achados classificados no formato padronizado (`CWE-89`, `CWE-256` e `CWE-798`), diferenciando a severidade no **laboratório isolado** vs. **produção exposta**;
- **Causa raiz** explicada com clareza (mistura entre comando e dado na *f-string*, senhas em texto claro e credenciais fixas no código);
- **Correção priorizada** (ação imediata, correção estrutural e detecção/monitoramento) e convite à **validação pós-correção** checando o entendimento do estudante.

![Classificação padronizada do achado de SQL Injection (CWE-89)](images/02_revisao_appsec_classificacao_sqli.jpg)

![Classificação padronizada de senhas em texto claro (CWE-256) e credenciais fixas (CWE-798)](images/03_revisao_appsec_senhas_e_credenciais.jpg)

![Explicação da causa raiz e ação imediata com consulta parametrizada](images/04_revisao_appsec_causa_raiz_e_correcao.jpg)

![Correção estrutural, monitoramento e etapa de validação pós-correção](images/05_revisao_appsec_prioridades_e_validacao.jpg)

---

## 🤖 Como Rodar o DIO Agent no Harness

O **DIO Agent** funciona em qualquer harness compatível com o padrão `AGENTS.md`:

> **⚠️ Atenção:** sempre abra o terminal ou o harness **diretamente na pasta raiz deste projeto** (a pasta que contém o arquivo `AGENTS.md`). Se abrir em outro diretório, o agente não encontra os arquivos da skill nem da base de conhecimento.

| Harness | Documentação oficial |
|---------|----------------------|
| Google Antigravity (recomendado) | https://antigravity.google/docs |
| Hermes | https://hermes-agent.nousresearch.com/docs |
| Claude Code | https://code.claude.com/docs |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |

**Passo a passo rápido:**
1. Baixe ou clone este repositório na sua máquina.
2. Abra a pasta raiz (onde está `AGENTS.md`) no seu harness (ex.: no terminal dentro da pasta, execute `hermes`, ou abra a pasta no Google Antigravity / VS Code).
3. Envie um dos prompts de exemplo acima e observe o agente consultar `skills/vulnerability-analysis/SKILL.md` e `agent/knowledge/security-basics.md`.

---

## 🧩 As skills do agente

| Skill | Para que serve | Experimente pedir |
|-------|----------------|-------------------|
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo | "Quero concluir este Bootcamp em 2 meses, me ajuda?" |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz você até a solução de um desafio, sem dar a resposta pronta | "Travei nesse desafio, me ajuda?" |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos de forma simples, com analogias e exemplos | "Não entendi o que é uma API." |
| [Pesquisa na web](skills/web-search/SKILL.md) | Responde dúvidas atuais (versões, lançamentos, mercado) com fontes citadas | "Qual a versão estável do Node hoje?" |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre o seu portfólio e GitHub antes de buscar vagas | "O que falta no meu GitHub para uma vaga júnior?" |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda você a escolher o próximo passo na Carreira AI Builder | "Qual Formação AI Builder combina comigo?" |
| [Análise de vulnerabilidades](skills/vulnerability-analysis/SKILL.md) | Avalia contexto, risco, severidade e correção defensiva em código ou servidores de laboratório | "Analise lab_appsec/app_vulneravel.py como especialista em AppSec." |

A pesquisa na web usa a busca do seu harness. Se ele não tiver busca própria, veja [como conectar o You.com](docs/youcom-mcp.md), que tem uma opção gratuita.

---

## 📝 Modelos de prompt

Copie, preencha o que está entre colchetes e envie. Não precisa de formato perfeito: o agente pede mais detalhes se precisar.

**🗺️ Plano de estudos**

```
Quero montar um plano de estudos.
- Meu objetivo: [ex: ser dev back-end, concluir um Bootcamp]
- O que quero fazer na DIO: [link ou nome do Bootcamp, Formação, Aceleração ou Carreira]
- O que já tenho: [um plano de ação ou de estudos, se tiver]
- Meu nível hoje: [iniciante, intermediário, avançado]
- Tempo disponível: [ex: 1 hora por dia, de segunda a sexta]
```

**🔓 Destravar desafio**

```
Estou travado em um Desafio de [Código, Projeto ou Criativo] da DIO.
- O que o desafio pede: [cole o enunciado ou, no Desafio de Projeto, o link do repositório do desafio]
- Onde eu travei: [explique o ponto da dificuldade]
- Meu código ou repositório: [cole o código ou o link, se tiver]
Me ajuda a destravar sem dar a resposta pronta.
```

**💡 Explicar conceito**

```
Me explica o conceito de [ex: API, laço de repetição, herança].
- Meu nível: [nunca vi, já ouvi falar, quero aprofundar]
```

**🧭 Caminho AI Builder**

```
Quero escolher meu próximo passo na Carreira AI Builder.
- O que quero construir com IA: [ex: um produto para o meu negócio, um software, agentes que automatizam processos, ainda não sei]
- Minha experiência com programação: [nenhuma, o básico, trabalho com desenvolvimento]
- Meu objetivo: [ex: mudar de carreira, tirar uma ideia do papel]
```

---

## 🔄 Mantenha o DIO Agent atualizado

O DIO Agent evolui com o tempo. Se você usou Git, rode `git pull` no terminal, dentro da pasta (ou peça para o próprio agente rodar). Se baixou o .zip, baixe de novo.

---

## 🗂️ Estrutura do repositório

```text
dio-agent-ciberseguranca/
├── README.md                            Guia do projeto e da especialização
├── AGENTS.md                            Definição do agente e tabela de skills
├── CLAUDE.md                            Atalho para o Claude Code
├── agent/
│   ├── persona.md                       Personalidade, tom e postura em Cibersegurança
│   └── knowledge/
│       ├── dio-platform.md              Contexto da plataforma DIO
│       ├── learning-experiences.md      Tipos de experiências educacionais da DIO
│       └── security-basics.md           Fundamentos de segurança, tríade CIA e matriz de risco
├── skills/
│   ├── README.md                        Como criar uma skill
│   ├── ai-builder-path/SKILL.md
│   ├── explain-concept/SKILL.md
│   ├── portfolio-review/SKILL.md
│   ├── study-plan/SKILL.md
│   ├── unblock-challenge/SKILL.md
│   ├── vulnerability-analysis/
│   │   ├── SKILL.md                     Roteiro defensivo da nova skill
│   │   └── README.md                    Explicação da skill para pessoas
│   └── web-search/SKILL.md
├── lab_appsec/
│   ├── app_vulneravel.py                Exemplo educacional com SQL concatenado (revisão)
│   ├── app_corrigido.py                 Versão parametrizada + PBKDF2 + autoteste
│   └── relatorio_revisao_appsec.md      Relatório antes/depois no formato padronizado
├── images/
│   ├── 01_agente_perguntando_contexto_ubuntu.png     Evidência do agente perguntando contexto antes de agir
│   ├── 02_revisao_appsec_classificacao_sqli.jpg      Classificação padronizada de SQL Injection (CWE-89)
│   ├── 03_revisao_appsec_senhas_e_credenciais.jpg    Classificação de senhas em texto claro (CWE-256) e hardcoded (CWE-798)
│   ├── 04_revisao_appsec_causa_raiz_e_correcao.jpg   Causa raiz e ação imediata com consulta parametrizada
│   └── 05_revisao_appsec_prioridades_e_validacao.jpg Correção estrutural, detecção e validação pós-correção
└── docs/
    ├── glossary.md                      Glossário de termos
    └── youcom-mcp.md                    Como conectar a busca do You.com
```

---

## 🤝 Contribua

Tem uma ideia de skill? Veja [como criar uma skill](skills/README.md) e abra um pull request.

---

## 💬 Sobre este projeto

O DIO Agent foi criado para acompanhar você nos Bootcamps e Formações da DIO. A ideia é simples: aprender na era da IA fica mais fácil quando você tem um mentor disponível a qualquer hora.

Bons estudos, e vem com a gente. 🚀
