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

- Sem acesso a dados reais — todas as demos usam dados mockados.
- Casos didáticos são **ficcionalizados**: inspirados no contexto do Sítio Barreiras mas não reproduzem problemas reais que a esposa relatou.
- Slides em Slidev; demos em Python; sem construir sistema Laravel real.
- Apresentações em português.
- Foco na apresentação; o repositório não vira produto a manter pós-evento.

## Arco narrativo

Os módulos compartilham 3 **casos-âncora fictícios** retomados em profundidade crescente:

| Caso | Domínio | No Módulo 1 (introdução) | No Módulo 2 (técnico) |
|---|---|---|---|
| **A. Roteirização de entregas** pra rede de supermercados | Logística | "IA generativa NÃO é a resposta sozinha" — otimização clássica + LLM como copiloto. | Bloco *Padrões de integração* — arquitetura otimizador clássico + LLM via tool use. |
| **B. SBS no Claude** — MCP read-only sobre o sistema de gestão | Integração / Acesso | "Imagina abrir o Claude e perguntar 'quantos pedidos vencem essa semana?' — e ele consultar o sistema de vocês". Introduz a ideia de IA conversando com o sistema da empresa. | **Coração do bloco MCP** — modularização de tools, escopo read-only, isolamento de permissões. RAG aparece como uma das tools internas (ex: `search_normas`). |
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
| 3 | Padrões de integração — o espectro | 12min | Prompt direto → function calling → tool use → RAG → agents → MCP. Quando cada um faz sentido. **Caso A (roteirização)** entra aqui: otimizador clássico + LLM como copiloto via tool use. RAG é apresentado no espectro como um dos padrões; o detalhamento técnico (embeddings, indexação, retrieval) aparece no bloco seguinte como uma das tools internas do SBS MCP. |
| 4 | MCP — coração do módulo | 20min | **Caso B — "SBS no Claude"** como exemplo conduzido. Skill ad-hoc vs MCP completo: quando vale cada um. Um MCP por domínio (auditoria-mcp, logistica-mcp, frutas-mcp). Modularização de tools dentro do MCP — tools read-only (DB queries) e tools com RAG interno (busca em normas). Como o LLM descobre capabilities. Isolamento de permissões (escopo read-only como escolha de segurança). Walk-through do código do SBS MCP fictício rodando contra dados mockados, conectado ao Claude Desktop. |
| 5 | Demo rodável — análise de inspeção | 12min (extensível) | **Caso C**. Demo ao vivo em Python: pipeline ingestão → embedding → clustering → resumo LLM. Código rodando, dados mockados, resultado mostrado. |
| 6 | Armadilhas + critério de escopo | 5min | Hallucination, custo descontrolado, falta de eval, drift, segurança/PII. "Como responder quando o chefe pede 'bota IA pra X'". |
| 7 | Fechamento + Q&A | resto | Convite a contribuir no repo. |

## Demos

| Demo | Tipo | Bloco onde aparece | Stack |
|---|---|---|---|
| SBS MCP read-only (caso B) | Walk-through + execução real conectada ao Claude Desktop | Mod 2 — Bloco 4 | Python (MCP SDK) |
| Análise de inspeção (caso C) | **Rodável ao vivo** — demo principal | Mod 2 — Bloco 5 | Python |
| Snippets de Padrões de integração | Embed inline nos slides | Mod 2 — Bloco 3 | Python (Slidev renderiza) |

Todas as demos em Python. Dados mockados em CSV/JSON na pasta `data-mockado/`. A demo principal (inspeção) deve rodar ponta-a-ponta em menos de 2 minutos pra uso ao vivo. O SBS MCP deve estar funcional o suficiente pra responder 3-4 perguntas típicas via Claude Desktop (ex: "liste pedidos vencendo", "resuma inspeções com não-conformidade", "busque norma sobre manuseio refrigerado").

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
│   │   └── ...
│   └── sbs-mcp-readonly/                # caso B — MCP rodável conectável ao Claude Desktop
│       ├── README.md
│       ├── requirements.txt
│       ├── server.py                    # entrypoint MCP
│       ├── tools/                       # modularização de tools
│       │   ├── pedidos.py               # query read-only
│       │   ├── inspecoes.py             # query read-only
│       │   └── normas.py                # RAG interno sobre corpus de normas
│       └── claude_desktop_config.json   # exemplo de config pro Claude Desktop
├── minissistema/
│   └── README.md                        # descrição do sistema fictício
├── data-mockado/
│   ├── inspecoes.csv
│   ├── normas/                          # corpus markdown de "normas da fazenda" pro RAG
│   ├── pedidos.json
│   └── README.md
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

- **`inspecao-pipeline/`** (demo principal, rodável ao vivo): pipeline de inspeção em menos de 2 minutos ponta-a-ponta.
- **`sbs-mcp-readonly/`** (caso B): servidor MCP em Python conectável ao Claude Desktop. Expõe tools modulares (`pedidos`, `inspecoes`, `normas`) — algumas com queries puras sobre dados mockados, outras com RAG interno. Demonstra escopo read-only como decisão de design (segurança). Walk-through do código + execução real no Claude durante o bloco MCP do Mod 2.

### Minissistema (`minissistema/README.md`)
Descrição em texto do sistema fictício do Sítio Barreiras — entidades (Auditoria, Checklist, Lote, Inspeção, Motorista, Pedido), schemas conceituais, endpoints conceituais. Sem código real. Serve de pano de fundo pras demos consumirem dados mockados coerentes.

### Dados mockados (`data-mockado/`)
CSVs e JSONs com dados fictícios consistentes com o minissistema (pedidos, inspeções, motoristas, lotes). Inclui um corpus markdown de "normas e protocolos da fazenda" — consumido pela tool `normas` do SBS MCP via RAG interno.

### Playbook (`playbook/guia-rapido-de-avaliacao.md`)
Documento de 1 página com 4-5 perguntas-chave que o time pode aplicar diante de uma proposta de IA. Entregável principal do Módulo 1, referenciado no Módulo 2.

### Referências (`referencias.md`)
Leituras recomendadas organizadas por tópico (LLMs, RAG, MCP, agents, ética/limitações).

## Ordem de execução

1. **Setup do repositório** — Slidev, estrutura de pastas, README raiz, `.gitignore`
2. **Dados mockados + Minissistema** — define o universo fictício antes de qualquer slide
3. **Módulo 1** — slides + notas + assets (autônomo, não depende de demos)
4. **Demo principal — análise de inspeção** — `demos/inspecao-pipeline/`
5. **Demo SBS MCP read-only** — `demos/sbs-mcp-readonly/` (precisa estar pronta antes do Mod 2 porque é o coração do bloco MCP)
6. **Módulo 2** — slides + notas + assets, referenciando as duas demos
7. **Playbook + referências** — fechamento

## Escopo fora

- Não construir minissistema Laravel rodável — só README descritivo
- Não treinar nem fine-tunar modelos — usar APIs comerciais (gpt-4o-mini ou equivalente)
- Não criar curso/playbook longo — só 1 página de guia
- Não publicar/hospedar slides online
- Não fazer demos com dados reais do Sítio Barreiras
- Não tratar o repositório como produto a manter pós-apresentação

## Riscos e mitigações

- **Bloco MCP (20min) pode estourar**: o bloco agora carrega o caso B inteiro + walk-through + execução ao vivo via Claude Desktop. Mitigação: priorizar "skill ad-hoc vs MCP completo", "modularização de tools" e "escopo read-only como decisão de segurança" como núcleo; iteração modular por domínio pode ficar pra Q&A se faltar tempo.
- **Demo principal (inspeção) falhar ao vivo**: testar repetidamente; ter screenshots/saída pré-gravada nos slides como backup.
- **SBS MCP não responder bem no Claude Desktop**: testar conexão antes; ter screenshots de conversas de exemplo já capturadas; ter um plano B de exibir o JSON-RPC bruto.
- **Audiência mista do Módulo 1 perdendo o fio na história (KNN/CNN)**: citar nomes brevemente, sempre voltar ao exemplo concreto (iFood, Netflix). Não explicar como cada modelo funciona internamente.
- **Custo de APIs de LLM durante demos**: usar modelos baratos (gpt-4o-mini ou equivalente) e cachear respostas localmente quando possível.
- **Devs juniors saírem do Módulo 1 entediados**: Mod 1 tem ritmo deliberadamente rápido após bloco 3; bloco "Quando IA não é a ferramenta certa" é insumo direto pra Mod 2 (eles vão usar isso pra propor escopo).

## Critérios de sucesso

- **Mínimo**: ao final do Mod 1, a Produto e a gerente conseguem explicar com palavras próprias por que "fazer X com IA" pode ser boa ou má ideia.
- **Ideal**: nos dias seguintes, alguém do time conduz uma conversa com o chefe sobre uma proposta de IA usando vocabulário e critério das apresentações.
