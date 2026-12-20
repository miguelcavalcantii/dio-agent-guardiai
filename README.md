# 🤖 DIO Agent

> Seu mentor com Inteligência Artificial para aprender mais e melhor na [DIO](https://dio.me).

O **DIO Agent** é um agente de IA que acompanha você na sua jornada de estudos. Ele conhece as experiências da DIO (Bootcamps, Formações, Cursos, Desafios e muito mais) e ajuda você a estudar, praticar e planejar a sua carreira.

Você não precisa saber programar nem instalar nada complicado. Em **3 passos**, o seu mentor está pronto para usar.

---

## 🛡️ Especialização desta versão: GuardiAI (AppSec)

> Esta é uma versão evoluída do DIO Agent, criada para o **Desafio de Projeto** de especialização de agentes. Partindo do [repositório base](https://github.com/digitalinnovationone/dio-agent), o agente ganhou um olhar de **segurança de aplicações (AppSec)**.

**A melhoria:** em vez de só comentar código, o agente agora assume o modo **GuardiAI** e conduz uma **análise de vulnerabilidade como um profissional de segurança faria** — entende o contexto, encontra a falha, explica como seria explorada, mede a severidade (impacto × probabilidade), cita a técnica no vocabulário do mercado (OWASP, MITRE ATT&CK) e orienta a correção, **perguntando antes de agir** e sem entregar a resposta pronta.

**Por que essa melhoria:** o agente base é um mentor generalista. Dar a ele uma especialização em AppSec mostra como é possível transformar o comportamento de um agente **só com arquivos** (skill, conhecimento e persona), sem treinar nenhum modelo — exatamente a proposta do desafio.

### O que foi criado

| Arquivo | O que é |
|---------|---------|
| `skills/vulnerability-analysis/SKILL.md` | A skill nova: o roteiro que o agente segue na análise de segurança |
| `skills/vulnerability-analysis/README.md` | Explica a skill e como testá-la |
| `agent/knowledge/security-basics.md` | Fundamentos de segurança (tríade CIA; ameaça/risco; OWASP Top 10; MITRE ATT&CK; boas práticas) |
| `agent/app.py.orig` | Laboratório — versão **vulnerável** de um login (SQL Injection + senha em texto puro) |
| `agent/app.py` | Laboratório — versão **corrigida** (consulta parametrizada + hash PBKDF2) |
| `agent/migrar_senhas.py` | Script que migra senhas em texto puro para hash |

### O que foi alterado

| Arquivo | Mudança |
|---------|---------|
| `AGENTS.md` | Nova linha na tabela de **Skills**, a knowledge `security-basics.md` na base e um limite "Segurança é defensiva" |
| `agent/persona.md` | Novo trecho descrevendo o **modo GuardiAI** |
| `README.md` | Esta seção |

### Como rodar e testar

1. Abra a pasta `dio-agent` no seu harness (Hermes, Claude Code, Antigravity etc.). Abra o terminal **dentro da pasta do projeto**, senão o agente não encontra os arquivos.
2. Peça ao agente para analisar o laboratório vulnerável:
   > "Analise a segurança do arquivo `agent/app.py.orig`."
   Ele deve apontar o **SQL Injection** (OWASP A03:2021 – Injection) e a **senha em texto puro**, mostrar como o payload `' OR '1'='1` burla o login, avaliar a severidade e orientar a correção.
3. Peça uma **nova varredura** na versão corrigida:
   > "Agora valide o `agent/app.py`."
   Ele deve confirmar que o mesmo ataque já não funciona, porque a entrada passa como **dado** (parâmetro), não como parte do comando.

> 💡 Dica de evidência: tire prints da análise do agente. A comparação entre a resposta do GuardiAI e a de um chat genérico é o que mais pesa no portfólio.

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

### 2️⃣ Baixe o DIO Agent e abra no harness

Baixe este repositório do jeito mais simples para você:

- **Com Git:** no terminal, rode `git clone https://github.com/digitalinnovationone/dio-agent.git`
- **Sem Git:** no topo desta página, clique no botão verde **Code**, depois em **Download ZIP**, e extraia a pasta.

Depois, abra no harness a pasta do projeto, a que tem o arquivo `AGENTS.md` (pelo Git, ela se chama `dio-agent`; pelo .zip, `dio-agent-main`). O harness lê esse arquivo sozinho, e o agente já sabe quem é: o seu mentor de estudos da DIO.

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
| [Análise de vulnerabilidade (GuardiAI)](skills/vulnerability-analysis/SKILL.md) | Faz uma análise de segurança do seu código ou cenário, como um profissional de AppSec | "Esse login tem alguma falha de segurança?" |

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

**🛡️ Análise de vulnerabilidade (GuardiAI)**

```
Quero uma análise de segurança.
- O que analisar: [cole o código, a configuração ou descreva o cenário]
- Onde isso roda: [laboratório, servidor de testes, produção]
- Quais dados ele toca: [senhas, dados pessoais, nada sensível]
Me conduza na análise, sem dar a correção pronta.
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

```
dio-agent/
├── README.md                Este guia
├── AGENTS.md                Definição do agente (lida pelo harness)
├── CLAUDE.md                Atalho para o Claude Code
├── agent/
│   ├── persona.md           A personalidade e o tom do agente (inclui o modo GuardiAI)
│   ├── app.py               Laboratório: login seguro (consulta parametrizada + hash)
│   ├── app.py.orig          Laboratório: login vulnerável (SQL Injection + senha em texto puro)
│   ├── migrar_senhas.py     Laboratório: migra senhas em texto puro para hash
│   └── knowledge/           O que o agente sabe (DIO + fundamentos de segurança)
├── skills/                  Uma pasta por skill, cada uma com o seu SKILL.md
└── docs/
    ├── glossary.md          Glossário de termos
    └── youcom-mcp.md        Como conectar a busca do You.com
```

---

## 🤝 Contribua

Tem uma ideia de skill? Veja [como criar uma skill](skills/README.md) e abra um pull request.

---

## 💬 Sobre este projeto

O DIO Agent foi criado para acompanhar você nos Bootcamps e Formações da DIO. A ideia é simples: aprender na era da IA fica mais fácil quando você tem um mentor disponível a qualquer hora.

Bons estudos, e vem com a gente. 🚀
