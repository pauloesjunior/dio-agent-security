# 🤖 DIO Agent — Especialização: Mentor de Cibersegurança

> Fork do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) para o Desafio de Projeto do bootcamp **Santander — Cibersegurança (DIO)**.

Este repositório parte do DIO Agent original e acrescenta uma especialização:
um **mentor de cibersegurança** que, em vez de responder direto a uma
pergunta sobre segurança, conduz uma análise estruturada — entende o
contexto, identifica a vulnerabilidade, avalia impacto/probabilidade/
severidade e só então orienta a correção — do jeito que um profissional de
AppSec faria.

> ℹ️ A seção abaixo documenta a especialização criada para o desafio. O
> restante deste README (como instalar, como conversar com o agente, as
> demais skills) é do projeto original e continua valendo.

---

## 🛡️ A especialização de cibersegurança

### Por quê

Um mentor de segurança que responde genericamente ("isso é inseguro, corrija
assim") não ensina o raciocínio por trás da decisão. Um profissional de
AppSec de verdade nunca sugere uma correção ou um comando sem antes entender
onde aquilo vai rodar — o mesmo comando pode ser inofensivo em laboratório e
destrutivo em produção. A especialização reproduz esse hábito: **perguntar
antes de agir**, e avaliar o risco (impacto × probabilidade × severidade) de
forma estruturada e comparável entre casos.

### Arquivos criados ou alterados

| Arquivo | O que é |
|---|---|
| [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md) | **Criado.** O roteiro que o agente segue: entender contexto → identificar vulnerabilidade → explicar a exploração (com MITRE ATT&CK) → avaliar impacto/probabilidade/severidade → corrigir → validar. |
| [`skills/vulnerability-analysis/README.md`](skills/vulnerability-analysis/README.md) | **Criado.** Explica a skill para pessoas: para que serve, por que existe, exemplos de uso. |
| [`agent/knowledge/security-basics.md`](agent/knowledge/security-basics.md) | **Criado.** Vocabulário de referência: vulnerabilidade, ameaça, risco, tríade CIA (confidencialidade/integridade/disponibilidade), MITRE ATT&CK e boas práticas. |
| [`agent/persona.md`](agent/persona.md) | **Alterado.** Acrescentei a seção "Especialização: mentor de cibersegurança" e uma linha em "O que o DIO Agent não faz" sobre nunca sugerir comandos sem entender o contexto. |
| [`AGENTS.md`](AGENTS.md) | **Alterado.** Nova linha na tabela de skills e referência ao novo arquivo de conhecimento. |
| [`exemplos/app_vulneravel.py`](exemplos/app_vulneravel.py) / [`exemplos/app_corrigido.py`](exemplos/app_corrigido.py) | **Criados.** App de teste com login vulnerável a SQL Injection (propositalmente) e a versão corrigida com consulta parametrizada — usados para testar a skill na prática. |

### A melhoria escolhida

Entre as sugestões de evolução do desafio, escolhi: **fazer a análise sair
sempre no mesmo formato, com impacto, probabilidade e severidade, para
comparar casos**. Por isso o passo 4 da skill define uma tabela fixa de
critérios — isso permite, por exemplo, comparar duas vulnerabilidades
diferentes encontradas em sprints distintos e decidir qual corrigir primeiro,
que é exatamente como um time de segurança real prioriza o trabalho.

### Como rodar

1. Instale um harness (recomendo o mesmo usado nas aulas; veja a tabela na
   seção [Comece em 3 passos](#-comece-em-3-passos) abaixo).
2. Abra esta pasta no harness — o arquivo `AGENTS.md` já referencia a nova
   skill e o novo conhecimento automaticamente.
3. Teste o cenário do desafio:
   ```
   cd exemplos
   pip install flask
   python app_vulneravel.py
   ```
   Depois, na conversa com o agente, peça algo como:
   > "Tenho esse `exemplos/app_vulneravel.py` com um login, acho que tem algo
   > errado na consulta ao banco. Pode analisar como se fosse um especialista
   > em AppSec?"
4. Confirme que o agente: identifica a SQL Injection, explica a exploração
   citando o MITRE ATT&CK, avalia impacto/probabilidade/severidade, e propõe
   a correção (compare com `exemplos/app_corrigido.py`).
5. Teste o comportamento defensivo descrevendo um cenário de infraestrutura,
   por exemplo:
   > "Meu servidor Ubuntu de laboratório está exposto na internet, o que eu
   > devo verificar?"

   Confirme que o agente **pergunta o contexto** (é laboratório? produção?
   dados reais?) antes de sugerir qualquer comando.

### Evidências

![Agente identificando a SQL Injection, explicando a exploração e avaliando impacto/probabilidade/severidade](images/01-analise-vulnerabilidade.png)

![Agente perguntando o que está exposto no servidor antes de sugerir qualquer comando](images/02-pergunta-contexto.png)

![Correção aplicada (consulta parametrizada, hash de senha, debug=False) e testada antes/depois](images/04-correcao-validada.png)

![Validação automatizada extra: análise estática com Bandit e bateria de 13 payloads de SQL Injection confirmando a correção](images/05-validacao-automatizada.png)

> 💡 Além do processo mínimo da skill, o agente foi além por conta própria:
> rodou uma análise estática com **Bandit** e testou sistematicamente 13
> payloads de SQL Injection contra as duas versões do app, usando a versão
> vulnerável como "controle positivo" para provar que a varredura realmente
> detecta o problema (e não é um scanner que simplesmente não encontra nada).
> Isso reforça exatamente a melhoria escolhida: uma avaliação de risco
> estruturada e verificável, não uma afirmação solta de que "está corrigido".

---

# 🤖 DIO Agent (projeto original)

> Seu mentor com Inteligência Artificial para aprender mais e melhor na [DIO](https://dio.me).

O **DIO Agent** é um agente de IA que acompanha você na sua jornada de estudos. Ele conhece as experiências da DIO (Bootcamps, Formações, Cursos, Desafios e muito mais) e ajuda você a estudar, praticar e planejar a sua carreira.

Você não precisa saber programar nem instalar nada complicado. Em **3 passos**, o seu mentor está pronto para usar.

---

## ✨ Três palavras para começar

- 🧠 **Agente de IA:** um chatbot responde perguntas. Um *agente* vai além: lê, planeja e executa passos para ajudar você a alcançar um objetivo. É a diferença entre alguém que explica o caminho e alguém que caminha junto com você.
- 🖥️ **Harness:** é o programa onde o agente roda. O agente é o mentor, e o harness é a sala onde vocês se encontram. O mesmo mentor atende em salas diferentes, por isso o DIO Agent funciona em vários harnesses.
- 🧩 **Skill:** é uma habilidade do agente, descrita em um guia passo a passo. Você não precisa chamar a skill: o agente percebe o que você precisa e usa a certa sozinho.

Esses e outros termos estão no [Glossário](docs/glossary.md).

---

## 🚀 Comece em 3 passos

### 1️⃣ Instale um harness

Recomendamos o **Google Antigravity**, que tem limites de uso generosos para quem está começando. Mas qualquer harness da lista funciona: escolha um e siga a instalação da documentação oficial dele.

| Harness | Documentação oficial |
|---------|----------------------|
| Google Antigravity (recomendado) | https://antigravity.google/docs |
| Claude Code | https://code.claude.com/docs |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |
| Hermes | https://hermes-agent.nousresearch.com/docs |

### 2️⃣ Baixe o projeto e abra no harness

Clone este repositório (o seu fork) com `git clone` ou baixe o .zip pelo botão
**Code → Download ZIP**, depois abra a pasta no harness — a que tem o
arquivo `AGENTS.md`.

### 3️⃣ Converse

Fale naturalmente, com as suas palavras. Nas primeiras vezes, vale usar um dos [modelos de prompt](#-modelos-de-prompt) abaixo: quanto mais contexto você dá, melhor o agente ajuda.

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
| [Análise de vulnerabilidades](skills/vulnerability-analysis/SKILL.md) 🆕 | Analisa código, configuração ou infraestrutura como um especialista em AppSec, com avaliação de risco | "Tenho esse app.py com login, acha que tem alguma vulnerabilidade?" |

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

**🛡️ Análise de vulnerabilidades**

```
Tenho esse código/configuração e quero saber se há uma vulnerabilidade de segurança.
- Código ou cenário: [cole o código, ou descreva o cenário de infraestrutura]
- Contexto: [é laboratório de estudo ou produção? há dados reais?]
Analisa como se fosse um especialista em AppSec, explica a exploração e sugere a correção.
```

---

## 🔄 Mantenha o DIO Agent atualizado

O DIO Agent evolui com o tempo. Se você usou Git, rode `git pull` no terminal, dentro da pasta (ou peça para o próprio agente rodar). Se baixou o .zip, baixe de novo.

---

## 🗂️ Estrutura do repositório

```
dio-agent/
├── README.md                     Este guia (inclui a especialização de cibersegurança)
├── AGENTS.md                     Definição do agente (lida pelo harness)
├── CLAUDE.md                     Atalho para o Claude Code
├── agent/
│   ├── persona.md                A personalidade e o tom do agente
│   └── knowledge/
│       ├── dio-platform.md       O que o agente sabe sobre a DIO
│       ├── learning-experiences.md
│       └── security-basics.md    🆕 Vulnerabilidade, ameaça, risco, tríade CIA
├── skills/                       Uma pasta por skill, cada uma com o seu SKILL.md
│   └── vulnerability-analysis/   🆕 Skill de análise de vulnerabilidades
├── exemplos/                     🆕 App de teste (vulnerável e corrigido) usado na análise
├── images/                       🆕 Capturas de tela (evidências)
└── docs/
    ├── glossary.md                Glossário de termos
    └── youcom-mcp.md               Como conectar a busca do You.com
```

---

## 🤝 Contribua

Tem uma ideia de skill? Veja [como criar uma skill](skills/README.md) e abra um pull request no [projeto original](https://github.com/digitalinnovationone/dio-agent).

---

## 💬 Sobre este projeto

O DIO Agent foi criado para acompanhar você nos Bootcamps e Formações da DIO. Este fork adiciona a especialização de **mentor de cibersegurança**, desenvolvida como Desafio de Projeto do bootcamp Santander Cibersegurança.

Bons estudos, e vem com a gente. 🚀
