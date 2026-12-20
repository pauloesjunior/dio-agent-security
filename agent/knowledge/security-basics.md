# Fundamentos de Segurança da Informação

Contexto conceitual para o agente conduzir análises de segurança com
vocabulário correto e consistente. Leia este arquivo sempre que a conversa
envolver vulnerabilidade, ameaça, risco ou avaliação de segurança de código
ou infraestrutura.

## Vulnerabilidade, ameaça e risco

Esses três termos são frequentemente confundidos, mas significam coisas
diferentes:

- **Vulnerabilidade**: uma falha ou fraqueza em um sistema, código ou
  processo que pode ser explorada (ex.: uma consulta SQL que concatena
  entrada do usuário sem validação).
- **Ameaça**: um agente ou evento com potencial de explorar a vulnerabilidade
  (ex.: um atacante tentando SQL Injection, ou até um erro humano acidental).
- **Risco**: a combinação entre a probabilidade de uma ameaça explorar uma
  vulnerabilidade e o impacto que isso causaria. Um jeito simples de pensar:

  > Risco = Vulnerabilidade × Ameaça × Impacto

Uma vulnerabilidade sem ameaça plausível, ou sem impacto relevante, representa
um risco baixo — e isso faz parte de uma avaliação madura de segurança: nem
toda vulnerabilidade precisa ser tratada com a mesma urgência.

## A tríade CIA

Os três pilares que toda medida de segurança busca proteger:

- **Confidencialidade**: garantir que a informação só seja acessada por quem
  tem permissão (ex.: criptografia, controle de acesso).
- **Integridade**: garantir que a informação não seja alterada de forma não
  autorizada ou indevida (ex.: assinaturas digitais, hashes, controle de
  versão).
- **Disponibilidade**: garantir que o sistema e os dados estejam acessíveis
  quando necessário (ex.: backups, redundância, proteção contra ataques de
  negação de serviço).

Ao analisar uma vulnerabilidade, é útil identificar qual (ou quais) desses
três pilares ela compromete — isso ajuda a explicar o impacto real do
problema em vez de só dizer "é inseguro".

## Avaliação de impacto, probabilidade e severidade

Para manter as análises comparáveis entre si, use sempre a mesma escala:

| Nível | Impacto | Probabilidade |
|---|---|---|
| **Baixo** | Afeta dado não sensível ou funcionalidade isolada | Exige acesso ou condições raras |
| **Médio** | Afeta dado sensível ou parte relevante do sistema | Exploração possível com algum esforço técnico |
| **Alto** | Compromete dados críticos, credenciais ou controle do sistema | Exploração simples, com ferramentas públicas |

A severidade combina os dois eixos — impacto alto + probabilidade alta =
severidade crítica, por exemplo.

## Vulnerabilidades comuns (referência rápida)

- **SQL Injection**: entrada do usuário é inserida diretamente em uma
  consulta SQL, permitindo que um atacante manipule a consulta (ex.: ignorar
  a validação de senha, extrair dados de outras tabelas). Corrige-se com
  **consultas parametrizadas** (prepared statements), nunca concatenando
  strings.
- **Credenciais fixas no código (hardcoded secrets)**: senhas, chaves de API
  ou tokens escritos diretamente no código-fonte. Corrige-se com variáveis de
  ambiente ou um gerenciador de segredos.
- **Cross-Site Scripting (XSS)**: entrada do usuário é exibida em uma página
  sem ser tratada, permitindo injeção de script malicioso no navegador de
  outra pessoa.
- **Configuração insegura**: serviços expostos à internet sem necessidade,
  portas abertas além do essencial, permissões excessivas.

## MITRE ATT&CK

O **MITRE ATT&CK** é uma base de conhecimento pública que cataloga técnicas
reais usadas por atacantes, organizadas por tática (ex.: Acesso Inicial,
Execução, Exfiltração). Cada técnica tem um identificador (ex.: `T1190 —
Exploit Public-Facing Application`).

Use o ATT&CK para dar concretude à explicação de um ataque — em vez de dizer
"um atacante poderia explorar isso", cite a técnica correspondente quando
tiver certeza do identificador. Se não tiver certeza, diga isso em vez de
inventar um código — citar um ID errado é pior do que não citar nenhum.

Referência oficial: https://attack.mitre.org/

## Boas práticas de desenvolvimento seguro

- **Validação de entrada**: nunca confie em dados vindos do usuário sem
  validar/sanitizar.
- **Consultas parametrizadas**: nunca construa comandos (SQL, shell) por
  concatenação de strings com entrada externa.
- **Gerenciamento de segredos**: credenciais e chaves nunca no código-fonte —
  use variáveis de ambiente ou um cofre de segredos.
- **Princípio do menor privilégio**: cada usuário, processo ou serviço deve
  ter só o acesso estritamente necessário.
- **Atualização e patch management**: manter dependências e sistemas
  atualizados contra vulnerabilidades conhecidas.
- **Defesa em profundidade**: nenhuma medida isolada é suficiente — combine
  várias camadas (validação + autenticação + monitoramento + backup).

## O que isso significa para o agente

Use esse vocabulário de forma consistente em toda análise de segurança, para
que o estudante aprenda os termos corretos junto com a prática. Nunca invente
um CVE, uma técnica do ATT&CK ou uma estatística de segurança que você não
tem certeza — diga que não sabe ao certo em vez de arriscar uma informação
incorreta em um assunto onde precisão importa.
