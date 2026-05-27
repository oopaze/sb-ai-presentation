# Pontos de pesquisa — Apresentação 2

> **Contexto:** workshop no Sítio Barreiras, público dev (nível intermediário — já usam Copilot/Cursor/Codex, mas não construíram agentes nem mexeram em RAG/MCP). Duração-alvo: 1h30, com demo + test drive de Spec-Driven Development no final.

Este arquivo NÃO é conteúdo final. São os **ângulos** que você precisa investigar/anotar antes da gente fechar o roteiro da apresentação.

---

# PARTE 1 — IA *no* desenvolvimento de software

## 1.1 Panorama de agentes de código

Pesquisar para conseguir comparar e posicionar cada um:

- **Codex (OpenAI)** — o que é hoje (versão atual, não o de 2021), em que ambiente roda, qual o público.
- **Claude Code (Anthropic)** — CLI vs IDE, modelo de execução, pontos fortes (contexto longo, agentic loop, skills).
- **Cursor / Windsurf / Cline** — IDE-first, diferenças entre eles.
- **Copilot (GitHub)** — onde ele parou, onde ele evoluiu (Copilot Workspace, agent mode).
- **Aider, Continue, outros open source** — vale citar pra mostrar o ecossistema.

Perguntas-guia:
- Qual a diferença prática entre **autocomplete** (Copilot clássico), **chat-in-IDE** (Cursor) e **agente** (Claude Code / Codex CLI)?
- Onde cada um é melhor: prototipação, refactor grande, manutenção de legado, exploração de código?
- Quais os limites de cada um hoje (contexto, custo, capacidade de rodar comandos)?

## 1.2 Skills

- O que é uma **skill** no contexto de Claude Code / agentes em geral?
- Diferença entre skill, prompt, system prompt e tool.
- Como uma skill é descoberta e ativada pelo agente (matching por descrição).
- Exemplos práticos que valem mostrar na sala: skill de TDD, skill de debugging, skill de revisão de PR.
- Onde skills brilham vs onde elas atrapalham (overhead pra tarefa simples).

## 1.3 ADRs (Architecture Decision Records)

- O que é uma ADR, formato clássico (contexto, decisão, consequências).
- **Por que ADR + IA se potencializam** — a IA precisa de contexto durável; ADR é exatamente isso, mas escrito para humanos. Funciona de bônus para a IA.
- Como uma ADR vira contexto consumível por agente (steering docs, anchors, links).
- Exemplo de ADR ruim vs ADR boa para alimentar IA.

## 1.4 Spec-Driven Development (SDD)

- Diferença entre **spec** e **plano** (você já tem isso anotado — vale formalizar).
- Por que SDD funciona melhor que vibe coding em sistemas grandes/legados.
- Como uma spec se conecta com:
  - testes (a spec gera os casos de teste),
  - plano (o plano materializa a spec),
  - validação final (o output é conferido contra a spec).
- Ferramentas/formatos: GitHub Spec Kit, AI-DLC, Kiro, padrões internos.
- **Material para o test drive:** uma feature pequena, real ou fictícia, que dê para o pessoal escrever spec + plano + implementar em ~30 min.

## 1.5 Níveis de maturidade de IA na empresa

Pesquisar/refinar os 4 níveis que você levantou. Sugestão de pergunta-guia para cada nível:

1. **Copia-e-cola (ChatGPT em outra aba)**
   - O que se ganha? O que se perde?
   - Por que ainda é o nível mais comum mesmo em empresas que pagam Copilot?

2. **Integrado ao fluxo (IDE, PR review)**
   - O que muda quando a IA entra no editor / no PR?
   - Riscos novos: PRs gerados sem revisão humana, autoaprovação.

3. **IA conhecendo o contexto da empresa**
   - Como dar contexto: steering docs, CLAUDE.md, RAG do código/docs, ADRs indexadas.
   - O que precisa existir na empresa antes de chegar nesse nível (cultura de documentação).

4. **Agentes autônomos para todos (não só devs)**
   - Casos de uso fora de engenharia: auditoria, comunicação, gerência (lembrar do público misto da apresentação 1).
   - Onde está a fronteira entre "agente útil" e "agente perigoso sem supervisão".

Perguntas extras:
- Como uma empresa **mede** em que nível está?
- O salto entre o nível 2 e o 3 é o mais difícil — por quê?

---

# PARTE 2 — Crescendo o sistema *com* IA (construindo agentes)

## 2.1 Criação de agentes — visão direta

- O que é, no fim, um agente? (LLM + loop + ferramentas + memória + objetivo)
- Anatomia mínima de um agente: system prompt, tools, planejador, executor.
- Frameworks/abordagens que vale citar: Claude Agent SDK, OpenAI Agents SDK, LangGraph, código puro.
- **Mensagem central a definir:** quando vale construir um agente vs quando vale usar um agente pronto (Claude Code, Codex).

## 2.2 RAG (Retrieval-Augmented Generation)

- O que é RAG em uma frase, e por que ele existe (limite de contexto + dados que mudam).
- Fluxo: documento → chunking → embedding → vector store → query → top-k → contexto → LLM.
- Quando RAG **não** é a solução (fine-tuning, prompt simples, ou só MCP/tool call resolveria).
- Armadilhas comuns: chunking ruim, embedding desatualizado, recuperação irrelevante, alucinação acima do contexto recuperado.

## 2.3 Embeddings

- O que é um embedding, intuição geométrica (vetor num espaço, distância = similaridade).
- Modelos populares hoje: OpenAI `text-embedding-3-*`, Voyage, Cohere, modelos locais (BGE, E5).
- Dimensão x custo x qualidade.
- Onde guardar: Postgres + pgvector, Pinecone, Weaviate, Qdrant, Chroma — critérios para escolher.

## 2.4 Modelos, tokens e custo

- O que é um token (na prática — usar exemplo em português, que custa mais token que inglês).
- Custos comparados: Opus vs Sonnet vs Haiku, GPT-4o vs mini, modelos open source.
- **Onde o custo escala feio:** RAG com top-k alto, agentes em loop, sistemas que reprocessam o mesmo contexto.
- Estratégias de redução: prompt caching, modelo menor para tarefas simples, cache semântico, batching.
- Métricas que importam acompanhar: custo por interação, latência, taxa de sucesso.

## 2.5 Indexação

- Como indexar uma base de código grande para um agente consumir.
- Diferença entre **indexação semântica** (embeddings) e **indexação estrutural** (AST, símbolos, grep).
- Por que **híbrido** quase sempre ganha.
- Quando reindexar (gatilhos: PR mergeado, deploy, mudança de schema).
- Ferramentas: Sourcegraph, GitHub code search, soluções internas.

## 2.6 Automatização

- Onde IA encaixa em automatização: triagem de issues, geração de PR draft, revisão automática, atualização de docs, deploy assistido.
- Como decidir o que automatizar vs o que deixar humano-in-the-loop.
- Anti-padrão: automatizar antes de ter spec/plan — produz lixo em escala.

## 2.7 MCP (Model Context Protocol)

- O que é MCP em uma frase: protocolo padrão pra agente consumir ferramentas e dados externos.
- Por que MCP virou relevante (antes: cada agente tinha que escrever conector pra cada coisa).
- Anatomia de um servidor MCP: tools, resources, prompts.
- Servidores MCP que já existem e que valem demo: filesystem, GitHub, Slack, Postgres, Jira/Confluence.
- Quando criar um MCP próprio vs usar um pronto.

## 2.8 Tool calling

- O que é uma tool call (function calling), como o LLM "escolhe" chamar uma tool.
- Diferença entre **tool call** (mecanismo do LLM) e **MCP** (protocolo de distribuição de tools).
- Boas práticas: descrições claras, schemas tight, tools idempotentes onde possível, mensagens de erro úteis para o agente.
- Anti-padrão: tool "faz-tudo" com 20 parâmetros opcionais — o LLM erra mais.

---

# Pontos extras para pensar antes de fechar o roteiro

- **Demo escolhida:** decidir agora o que vai ser demonstrado ao vivo (alta chance de dar errado se não testar antes).
- **Test drive de SDD:** definir a feature-alvo, o tempo de execução, e como você vai acompanhar os 2-3 grupos sem virar gargalo.
- **Mensagem-síntese da apresentação 2:** uma frase única que você quer que fique na cabeça do dev quando ele sair da sala.
- **Ponte com a Parte 1 (apresentação 1):** lembrar de retomar "vibe coding não basta" antes de aprofundar.
- **O que NÃO entra:** listar os tópicos que poderiam entrar mas você vai cortar pra caber em 1h30 (ex.: fine-tuning, avaliação automatizada de LLM, segurança/prompt injection — talvez fiquem de fora ou viram bônus rápido).

---

# Sugestão de orçamento de tempo (rascunho para discutir depois)

- Abertura + ponte com a parte 1 — **5 min**
- Parte 1 (panorama, skills, ADR, SDD, níveis) — **35 min**
- Demo curta — **10 min**
- Parte 2 (agentes, RAG, MCP, custo) — **25 min**
- Test drive de SDD em grupo — **30 min**
- Fechamento + Q&A — **15 min**

Total: ~120 min — **estourou 30 min do alvo de 1h30**. Vai ser preciso cortar (provavelmente no test drive ou na Parte 2).
