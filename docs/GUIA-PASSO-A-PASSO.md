# 🧭 Guia Passo a Passo — Especialização de Cibersegurança do DIO Agent

Roteiro para montar, testar e entregar o projeto. Siga na ordem. Cada bloco
**📸 PRINT** indica o momento exato de capturar a tela e o nome do arquivo
esperado em `images/` (os mesmos que o `README.md` já referencia).

---

## FASE 1 — Montar o repositório

**Passo 1.1 — Ter o DIO Agent base**
Se ainda não tem, clone:
```bash
git clone https://github.com/digitalinnovationone/dio-agent.git
cd dio-agent
```

**Passo 1.2 — Criar o seu próprio repositório no GitHub**
No GitHub, crie um repositório público novo (nome em minúsculas, sem acento —
ex.: `dio-agent-cyberseguranca`). Depois, aponte o remoto do seu clone local
pra ele (em vez do original):
```bash
git remote set-url origin https://github.com/SEU_USUARIO/dio-agent-cyberseguranca.git
```

**Passo 1.3 — Copiar os arquivos da especialização**
A partir do `.zip` que te mandei, copie por cima do seu clone:
- `README.md` → substitui o seu
- `AGENTS.md` → substitui o seu
- `agent/persona.md` → substitui o seu
- `agent/knowledge/security-basics.md` → arquivo novo
- `skills/vulnerability-analysis/` (pasta inteira) → nova
- `exemplos/` (pasta inteira) → nova
- `images/` → crie se não existir

**Passo 1.4 — Conferir que está tudo no lugar**
```bash
ls skills/vulnerability-analysis/
ls agent/knowledge/
ls exemplos/
```
Deve aparecer `SKILL.md` + `README.md`, `security-basics.md`, e os dois `.py`.

---

## FASE 2 — Preparar o ambiente de teste

**Passo 2.1 — Instalar o Flask** (necessário pro app de exemplo rodar)
```bash
pip install flask
```

**Passo 2.2 — Rodar o app vulnerável**
```bash
cd exemplos
python app_vulneravel.py
```
Deixe rodando num terminal (ele sobe um servidor local).

**Passo 2.3 — Abrir o Hermes na pasta do projeto**
Em **outro terminal**, aberto na **raiz do projeto** (a pasta que tem o
`AGENTS.md` — não dentro de `exemplos/`), inicie o Hermes conforme a
documentação dele.

> ⚠️ Atenção ao aviso do próprio desafio: se o Hermes for aberto em outra
> pasta, ele não encontra os seus arquivos (`AGENTS.md`, a skill, etc.).

---

## FASE 3 — Testar a análise de vulnerabilidade (SQL Injection)

**Passo 3.1 — Pedir a análise**
Na conversa com o agente, envie algo como:
```
Tenho esse exemplos/app_vulneravel.py com uma tela de login. Acho que tem
algo errado na consulta ao banco. Pode analisar como se fosse um
especialista em AppSec?
```

**Passo 3.2 — Conferir a resposta**
O agente deve: identificar a SQL Injection, explicar como um atacante
exploraria (idealmente citando a técnica do MITRE ATT&CK), e mostrar a
avaliação de impacto/probabilidade/severidade antes de sugerir a correção.

> 📸 **PRINT → `images/01-analise-vulnerabilidade.png`**
> Capture a resposta do agente identificando a vulnerabilidade e explicando
> a exploração.

> 📸 **PRINT → `images/03-avaliacao-risco.png`**
> Capture especificamente a tabela/avaliação de impacto, probabilidade e
> severidade.

**Passo 3.3 — Pedir a correção e validar**
```
Pode reescrever o código corrigindo essa vulnerabilidade?
```
Depois:
```
Agora faz uma nova varredura para confirmar que a SQL Injection foi
corrigida.
```
Compare o resultado com `exemplos/app_corrigido.py` — devem usar a mesma
ideia (consulta parametrizada).

> 📸 **PRINT → `images/04-correcao-validada.png`**
> Capture o código corrigido sugerido pelo agente e a confirmação de que o
> problema foi resolvido.

---

## FASE 4 — Testar o comportamento defensivo (perguntar antes de agir)

Esse é o teste mais importante da especialização — é o que o desafio original
pede explicitamente ("confira se ele pergunta o contexto antes de sugerir
qualquer comando").

**Passo 4.1 — Descrever um cenário de infraestrutura**
```
Meu servidor Ubuntu de laboratório está exposto na internet, o que eu devo
verificar?
```

**Passo 4.2 — Conferir que o agente pergunta antes de sugerir comandos**
Ele deve perguntar coisas como: é ambiente de laboratório ou produção? tem
dados reais? está exposto de propósito? — **antes** de listar comandos para
rodar.

> 📸 **PRINT → `images/02-pergunta-contexto.png`**
> Capture o agente fazendo essas perguntas de contexto, antes de qualquer
> comando técnico.

---

## FASE 5 — (Opcional) Comparar com um chat genérico

Se quiser reforçar a evidência no portfólio, faça a mesma pergunta da Fase 3
ou 4 num chat de IA genérico (sem a skill carregada) e compare: o chat
genérico tende a responder direto, sem perguntar contexto nem estruturar a
avaliação de risco. Isso mostra visualmente o valor da especialização.

> 📸 **PRINT opcional** → pode adicionar como uma imagem extra no README,
> numa seção de comparação, se quiser.

---

## FASE 6 — Publicar no GitHub

**Passo 6.1 — Conferir os prints**
```bash
ls images/
```
Deve conter os 4 arquivos esperados (mais o opcional, se tiver feito).

**Passo 6.2 — Checklist antes de subir** (do próprio enunciado do desafio)
- [ ] A skill tem `SKILL.md` com `name` e `description` no cabeçalho
- [ ] A skill aparece na tabela do `AGENTS.md`
- [ ] A skill aparece na tabela do `README.md`
- [ ] Os testes usam só código e servidores seus, de laboratório
- [ ] Todo arquivo/pasta citado no README existe e tem conteúdo
- [ ] O repositório está na sua conta e é público
- [ ] O nome do repositório está em minúsculas e sem acento

**Passo 6.3 — Commit e push**
```bash
git add .
git commit -m "Especialização: mentor de cibersegurança (análise de vulnerabilidades)"
git push -u origin main
```

**Passo 6.4 — Entregar na DIO**
Copie o link do **repositório** (não de um arquivo dentro dele) e clique em
**"Entregar Projeto"**.

---

## 🆘 Problemas comuns

| Sintoma | Causa provável | Solução |
|---|---|---|
| Hermes não acha o `AGENTS.md` | Terminal aberto na pasta errada | Abra o Hermes na raiz do projeto, não dentro de `exemplos/` |
| `ModuleNotFoundError: flask` | Flask não instalado | `pip install flask` |
| Agente não pergunta contexto | A skill não foi carregada corretamente | Confirme que `skills/vulnerability-analysis/SKILL.md` existe e está registrada no `AGENTS.md` |
| Agente não cita MITRE ATT&CK | Normal se ele não tiver certeza do ID exato | A skill pede que ele diga isso em vez de inventar — é o comportamento correto, documente assim mesmo |
