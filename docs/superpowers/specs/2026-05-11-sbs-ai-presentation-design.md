# Apresentações sobre IA — Sítio Barreiras (Design)

## Contexto

José vai conduzir duas apresentações internas para o time da esposa, tech lead numa empresa agro/distribuidora de frutas (Sítio Barreiras). O dono é entusiasta de IA e está propondo iniciativas. O objetivo das apresentações é dar literacia em IA suficiente pra que o time possa dialogar de igual pra igual com o dono em vez de ficar paralisado por falta de vocabulário.

### North Star

Ao final dos dois módulos, o time deve sair com vocabulário e critério para:

- Discutir propostas de IA com o chefe (concordar, discordar, sugerir alternativas)
- Reconhecer quando IA generativa é/não é a ferramenta certa
- Estimar esforço técnico de propostas e identificar armadilhas

### Audiência

| Módulo | Audiência |
|---|---|
| Módulo 1 (1h) | Núcleo de gestão: auditores, comunicação, suporte de TI, gerente, produto, devs juniors, tech lead (esposa) |
| Módulo 2 (1h+, demo estende) | Só engenharia: devs juniors + tech lead |

Os devs juniors usam Codex ativamente; o resto da sala é "curioso" — já experimentou ChatGPT mas não usa no trabalho. Produto não é técnica mas tem noção; serve de "régua mental" pro Módulo 1.

### Restrições

- Sem acesso a dados reais do Sítio Barreiras — casos A e C usam dados mockados puros.
- A demo do caso B integra com o **Poupix** (sistema pessoal de finanças do José, Django + Postgres) via snapshot sanitizado — não usa o Postgres de produção, só uma cópia local com valores randomizados.
- Casos A e C são **ficcionalizados**: inspirados no contexto do Sítio Barreiras mas não reproduzem problemas reais que a esposa relatou.
- Slides em Slidev; demos em Python; sem construir sistema Laravel real.
- Apresentações em português.
- Foco na apresentação; o repositório não vira produto a manter pós-evento.

## Arco narrativo

Os módulos compartilham 3 **casos-âncora fictícios** retomados em profundidade crescente:

| Caso | Domínio | No Módulo 1 (introdução) | No Módulo 2 (técnico) |
|---|---|---|---|
| **A. Roteirização de entregas** pra rede de supermercados | Logística | "IA generativa NÃO é a resposta sozinha" — otimização clássica + LLM como copiloto. | Bloco *Padrões de integração* — arquitetura otimizador clássico + LLM via tool use. |
| **B. SBS no Claude** (framing) — Poupix MCP (demo real) | Integração / Acesso | "Imagina abrir o Claude e perguntar 'quantos pedidos vencem essa semana?' — e ele consultar o sistema de vocês". Introduz a ideia de IA conversando com o sistema da empresa. | **Coração do bloco MCP** — demo ao vivo usando o **Poupix** (sistema pessoal real do José, Django + Postgres + pgvector). 3 tools: `describe_modules` (schema), `search_docs` (RAG sobre handbook), `query` (SQL via role read-only). Slide-ponte explícito: "construí no meu sistema; mesma arquitetura funciona no SBS". |
| **C. Análise de formulários de inspeção** de qualidade | Qualidade | "Transformar trabalho manual em pipeline" — introduz pipelines com IA. | Demo rodável principal — pipeline ingestão → embedding → clustering → resumo LLM. |

## Módulo 1 — Núcleo de gestão (1h)

**Objetivo**: ao final, a sala consegue (a) explicar com palavras próprias o que é um LLM, (b) reconhecer quando IA é/não é a ferramenta certa, (c) fazer perguntas relevantes diante de uma proposta de IA.

| # | Bloco | Tempo | Conteúdo |
|---|---|---|---|
| 1 | Abertura | 5min | Promessa do módulo. Quebrar gelo. |
| 2 | O que é IA, do jeito honesto | 7min | Diferença IA tradicional vs generativa. Como um LLM "pensa" (predição, contexto, treinamento) sem matemática. |
| 3 | História rápida — de KNN a LLMs | 10min | **Antes**: ML especialista — um modelo, uma tarefa. KNN classificando, árvores decidindo, CNNs reconhecendo imagem, RNNs lidando com sequência. **Exemplos reais que ressoam**: iFood matching entregador-cliente, Netflix recomendação, banco antifraude, Google Maps rotas, tradução do Google. **Hoje**: Transformers/LLMs — um modelo, várias capacidades, generalista, generativo. Por que é uma virada de chave. |
| 4 | Os 3 casos do Sítio Barreiras | 18min | Caso A, B, C. Para cada: problema → como IA ajudaria → o que NÃO seria IA generativa → o que ainda precisa de humano. |
| 5 | Quando IA é/não é a ferramenta certa | 10min | Heurística (4-5 perguntas) — entregável principal do módulo, materializado no `playbook/guia-rapido-de-avaliacao.md`. |
| 6 | Fechamento + Q&A | 10min | Convite ao Módulo 2 e ao guia rápido do repo. |

## Módulo 2 — Engenharia (1h+, demo estende)

**Objetivo**: ao final, devs conseguem (a) desenhar uma feature de IA realisticamente integrada ao Laravel, (b) escolher entre prompt direto / function calling / RAG / MCP conscientemente, (c) propor escopo realista quando o chefe trouxer uma ideia.

| # | Bloco | Tempo | Conteúdo |
|---|---|---|---|
| 1 | Recap + ponte | 3min | Callback ao bloco história do Mod 1. "Agora foco no LLM em produção." |
| 2 | Anatomia de uma chamada LLM | 5min | Request/response, tokens, context window, custos, latência. Régua mental de custo. |
| 3 | Padrões de integração — o espectro | 12min | Prompt direto → function calling → tool use → RAG → agents → MCP. Quando cada um faz sentido. **Caso A (roteirização)** entra aqui: otimizador clássico + LLM como copiloto via tool use. RAG é apresentado no espectro como um dos padrões; o detalhamento técnico (embeddings, indexação, retrieval) aparece no bloco seguinte como a tool `search_docs` do Poupix MCP. |
| 4 | MCP — coração do módulo | 20min | **Caso B — "SBS no Claude" (framing) com demo do Poupix MCP**. Skill ad-hoc vs MCP completo: quando vale cada um. Um MCP por domínio (auditoria-mcp, logistica-mcp, frutas-mcp). Modularização de tools — `describe_modules` (estrutura), `search_docs` (RAG semântico), `query` (execução SQL). Composição entre elas: Claude lê doc → entende schema → escreve SQL. Como o LLM descobre capabilities. Isolamento de permissões via **role read-only do Postgres** (não na app — lição de segurança). Demo ao vivo: Claude Desktop conectado ao Poupix MCP rodando contra snapshot sanitizado em Docker. Slide-ponte explícito: "construí no meu sistema pessoal; mesma arquitetura roda no SBS de vocês". |
| 5 | Demo rodável — análise de inspeção | 12min (extensível) | **Caso C**. Demo ao vivo em Python: pipeline ingestão → embedding → clustering → resumo LLM. Código rodando, dados mockados, resultado mostrado. |
| 6 | Armadilhas + critério de escopo | 5min | Hallucination, custo descontrolado, falta de eval, drift, segurança/PII. "Como responder quando o chefe pede 'bota IA pra X'". |
| 7 | Fechamento + Q&A | resto | Convite a contribuir no repo. |

## Demos

| Demo | Tipo | Bloco onde aparece | Stack |
|---|---|---|---|
| Poupix MCP read-only (caso B) | **Walk-through + execução real conectada ao Claude Desktop** | Mod 2 — Bloco 4 | Python (MCP SDK) + Postgres/pgvector via Docker |
| Análise de inspeção (caso C) | **Rodável ao vivo** — demo principal de pipeline | Mod 2 — Bloco 5 | Python |
| Snippets de Padrões de integração | Embed inline nos slides | Mod 2 — Bloco 3 | Python (Slidev renderiza) |

Todas as demos em Python. A demo de inspeção usa CSV/JSON mockados consigo mesma. A demo do Poupix MCP usa um snapshot SQL sanitizado do Poupix carregado em Postgres local via Docker. A demo principal de pipeline deve rodar ponta-a-ponta em menos de 2 minutos. O Poupix MCP deve responder pelo menos 3-4 perguntas típicas via Claude Desktop (ex: "qual módulo cuida das transações?", "quais os actors com mais transações esse ano?", "busque o que significa SubTransaction no handbook").

## Estrutura do repositório

```
sbs-ai-presentation/
├── README.md                            # como usar o repo + roteiro de execução
├── .gitignore                           # inclui .superpowers/
├── modulo-1/
│   ├── slides.md                        # Slidev
│   ├── notas.md                         # roteiro de fala + cronometragem por bloco
│   └── assets/                          # imagens, diagramas
├── modulo-2/
│   ├── slides.md
│   ├── notas.md
│   └── assets/
├── demos/
│   ├── inspecao-pipeline/               # demo principal (caso C) — Python rodável
│   │   ├── README.md
│   │   ├── requirements.txt
│   │   ├── pipeline.py
│   │   ├── data/                        # CSV/JSON mockados próprios da demo
│   │   └── ...
│   └── poupix-mcp-readonly/             # caso B — MCP rodável conectável ao Claude Desktop
│       ├── README.md
│       ├── requirements.txt
│       ├── docker-compose.yml           # Postgres com pgvector
│       ├── data/
│       │   ├── snapshot.sql             # dump sanitizado do Poupix (commitado)
│       │   └── poupix-handbook.md       # doc explicando módulos/entidades/regras
│       ├── sql/
│       │   ├── 01-init-readonly-role.sql   # cria role mcp_readonly + GRANT SELECT
│       │   └── 02-init-pgvector.sql        # CREATE EXTENSION vector + tabela embeddings
│       ├── scripts/
│       │   └── ingest_handbook.py       # gera embeddings do handbook
│       ├── server.py                    # entrypoint MCP
│       ├── tools/
│       │   ├── describe_modules.py      # introspecção de schema + descrições curadas
│       │   ├── search_docs.py           # RAG sobre poupix-handbook.md (pgvector)
│       │   └── query.py                 # executa SQL como role mcp_readonly
│       └── claude_desktop_config.json   # exemplo de config pro Claude Desktop
├── minissistema/
│   └── README.md                        # descrição do SBS fictício (framing dos slides)
├── playbook/
│   └── guia-rapido-de-avaliacao.md      # 1 página: critério de decisão pra propostas de IA
├── referencias.md                       # leitura recomendada por tópico
└── package.json                         # Slidev deps
```

## Componentes

### Módulo 1 (`modulo-1/`)
Slidev em Markdown. `notas.md` com roteiro de fala e cronometragem por bloco. Assets visuais (diagramas, screenshots) na subpasta.

### Módulo 2 (`modulo-2/`)
Mesma estrutura. Slides referenciam demos via embed de arquivos Python (Slidev suporta `<<<` para incluir código externo).

### Demos (`demos/`)
Cada subpasta é auto-contida — README explicando o que demonstra, `requirements.txt` e código.

- **`inspecao-pipeline/`** (demo principal de pipeline, rodável ao vivo): pipeline de inspeção em menos de 2 minutos ponta-a-ponta. Dados mockados na própria pasta `data/`.
- **`poupix-mcp-readonly/`** (caso B): servidor MCP em Python conectável ao Claude Desktop, atrás de Postgres+pgvector local via Docker.
  - **3 tools que compõem entre si**:
    - `describe_modules`: introspecta o schema do Postgres e devolve descrições curadas dos módulos (estrutural).
    - `search_docs`: RAG sobre `poupix-handbook.md` usando embeddings em pgvector (semântico).
    - `query`: executa SQL contra o Postgres como `mcp_readonly` (execução).
  - **Fluxo típico**: Claude usa `search_docs` pra entender o domínio → `describe_modules` pra ver tabelas/colunas exatas → `query` pra buscar dados.
  - **Segurança**: read-only forçado **na camada do banco** (role + GRANT), não na camada da aplicação. Lição central.
  - **Dados**: snapshot SQL sanitizado do Poupix em `data/snapshot.sql` (commit). Sanitização produzida via Django management command no repositório do Poupix (`bills-manager`).

### Minissistema (`minissistema/README.md`)
Descrição em texto do **SBS fictício** — entidades (Auditoria, Checklist, Lote, Inspeção, Motorista, Pedido), schemas conceituais, endpoints conceituais. Sem código real. Serve **só como framing dos slides** (cases A, B, C falam sobre esse SBS). Dados concretos das demos vivem dentro de cada `demos/<nome>/data/`.

### Playbook (`playbook/guia-rapido-de-avaliacao.md`)
Documento de 1 página com 4-5 perguntas-chave que o time pode aplicar diante de uma proposta de IA. Entregável principal do Módulo 1, referenciado no Módulo 2.

### Referências (`referencias.md`)
Leituras recomendadas organizadas por tópico (LLMs, RAG, MCP, agents, ética/limitações).

## Ordem de execução

1. **Setup do repositório** — Slidev, estrutura de pastas, README raiz, `.gitignore`
2. **Minissistema SBS + dados mockados da inspeção** — define o universo fictício antes de qualquer slide
3. **Módulo 1** — slides + notas + assets (autônomo, não depende de demos)
4. **Demo inspeção-pipeline** — `demos/inspecao-pipeline/`
5. **Poupix: snapshot sanitizado + handbook**:
   - No repositório do Poupix (`bills-manager`): criar Django management command que exporta dump SQL sanitizado.
   - Aqui no repo: commitar `demos/poupix-mcp-readonly/data/snapshot.sql` + escrever `poupix-handbook.md` descrevendo módulos, entidades e regras de negócio.
6. **Demo Poupix MCP** — `demos/poupix-mcp-readonly/`: docker-compose + sql/ init scripts + tools/ + server + ingest_handbook (precisa estar pronta antes do Mod 2 porque é o coração do bloco MCP).
7. **Módulo 2** — slides + notas + assets, referenciando as demos
8. **Playbook + referências** — fechamento

## Escopo fora

- Não construir minissistema Laravel rodável — só README descritivo
- Não treinar nem fine-tunar modelos — usar APIs comerciais (gpt-4o-mini ou equivalente)
- Não criar curso/playbook longo — só 1 página de guia
- Não publicar/hospedar slides online
- Não fazer demos com dados reais do Sítio Barreiras
- Não expor dados reais do Poupix de produção — só snapshot sanitizado em DB local Docker
- Não tratar o repositório como produto a manter pós-apresentação

## Riscos e mitigações

- **Bloco MCP (20min) pode estourar**: o bloco carrega caso B inteiro + walk-through das 3 tools + execução ao vivo via Claude Desktop. Mitigação: priorizar "skill ad-hoc vs MCP completo", "modularização de tools" e "escopo read-only via role DB" como núcleo; iteração modular por domínio pode ficar pra Q&A se faltar tempo.
- **Demo principal (inspeção) falhar ao vivo**: testar repetidamente; ter screenshots/saída pré-gravada nos slides como backup.
- **Poupix MCP não responder bem no Claude Desktop**: testar conexão antes; ter screenshots de conversas de exemplo já capturadas como backup; plano B de mostrar o JSON-RPC bruto.
- **Docker do Poupix MCP falhar ao subir na hora**: subir Postgres com antecedência e deixar rodando; ter snapshot do estado funcional em vídeo curto como último recurso.
- **Snapshot do Poupix vazando dado real**: revisar manualmente o dump sanitizado antes de commitar; sanitização deve substituir valores numéricos, descrições de transações e nomes de actors. Sem CPF, email ou identificadores externos.
- **Audiência mista do Módulo 1 perdendo o fio na história (KNN/CNN)**: citar nomes brevemente, sempre voltar ao exemplo concreto (iFood, Netflix). Não explicar como cada modelo funciona internamente.
- **Custo de APIs de LLM durante demos**: usar modelos baratos (gpt-4o-mini ou equivalente) e cachear respostas localmente quando possível.
- **Devs juniors saírem do Módulo 1 entediados**: Mod 1 tem ritmo deliberadamente rápido após bloco 3; bloco "Quando IA não é a ferramenta certa" é insumo direto pra Mod 2 (eles vão usar isso pra propor escopo).

## Critérios de sucesso

- **Mínimo**: ao final do Mod 1, a Produto e a gerente conseguem explicar com palavras próprias por que "fazer X com IA" pode ser boa ou má ideia.
- **Ideal**: nos dias seguintes, alguém do time conduz uma conversa com o chefe sobre uma proposta de IA usando vocabulário e critério das apresentações.
