# Plano de Slides — Parte 2
## *IA dentro do software — construindo agentes*

> Briefing para gerador de slides (outra IA):
> - Público: time de devs intermediários.
> - Tom: técnico, didático, com analogias práticas.
> - Estilo: poucos bullets (3–5 max), uma ideia por slide, diagramas para fluxos (loop do agente, pipeline RAG).
> - Cada slide tem: **título**, **layout sugerido**, **conteúdo a colocar no slide**, **notas para o apresentador**.
> - **NÃO inventar conteúdo além do listado.** Se algo estiver vago, deixar marcador `[adicionar]`. Não criar exemplos, estatísticas ou frases novas — só usar o que está aqui.
> - Frases em blockquote (`>`) devem ir literalmente para o slide como destaque/citação.

---

## Slide 1 — Capa

- **Layout:** capa.
- **Título:** *IA dentro do software*
- **Subtítulo:** *Como construir agentes de verdade*
- **Conteúdo adicional no slide:** autor + contexto (workshop Sítio Barreiras — Núcleo de Gestão).
- **Notas do apresentador:**
  - Retomar a transição: *"saímos de usar IA pra fazer software. Agora vamos colocar IA dentro do nosso software."*
  - Diferença de papel: na parte 1, **usuário** de agente; na parte 2, **construtor** de agente.

---

## Slide 2 — Recap da fundação

- **Layout:** título + 4 bullets com ícones.
- **Conteúdo do slide:**
  - **LLM é um leitor/gerador de texto** — entrada e saída são texto.
  - **Modelo não roda comando** — ele pede via texto que o software (Codex, Claude Code, Cursor, seu agente custom) rode uma função.
  - **Tool call =** essa requisição de função do modelo pro software.
  - **A descrição da tool é tão crítica quanto a tool em si** — o modelo escolhe lendo a descrição.
- **Notas do apresentador:**
  - Ancorar todo mundo no mesmo modelo mental antes de avançar.
  - Mensagem: tudo o que vem é **engenharia em cima dessa fundação**.

---

## Slide 3 — Modelos: o que é, no fundo

- **Layout:** título + diagrama simples (entrada → modelo → saída) + destaque sobre tokens.
- **Conteúdo do slide:**
  - **Modelo =** função texto → texto.
  - Por dentro: pesos treinados que estimam **o próximo token mais provável** dado o contexto.
  - **Token ≠ palavra.** É um pedaço de palavra.
  - **Português:** 2–4 tokens por palavra. Custa mais que inglês.
  - Você paga **por token**.
- **Notas do apresentador:**
  - O "paga por token" é o gancho pra próxima seção (custo).
  - Analogia útil: modelo é um auto-complete que vê o texto inteiro, não só a última palavra.

---

## Slide 4 — Dimensões que importam pra escolher modelo

- **Layout:** 3 cards horizontais.
- **Conteúdo do slide:**
  - **Contexto** — quanto cabe na entrada. Faixas comuns: 128k, 200k, 1M tokens.
  - **Inteligência geral** — raciocínio, código, decisões complexas. Modelos grandes ganham aqui.
  - **Custo por token** — entrada e saída têm preços diferentes. **Saída é 3–5× mais cara** que entrada.
- **Notas do apresentador:**
  - Três é suficiente. Latência, multimodal, cache, etc. são detalhes que entram quando o caso pede.

---

## Slide 5 — Famílias relevantes em 2026

- **Layout:** 4 cards horizontais com logos.
- **Conteúdo do slide:**
  - **Anthropic Claude** — Opus, Sonnet, Haiku.
  - **OpenAI GPT** — GPT-5, GPT-5-mini.
  - **Google Gemini** — Gemini 3, Flash.
  - **Modelos abertos** — Llama, Qwen, DeepSeek.
- **Notas do apresentador:**
  - Plateia reconhece os logos — ancora rapidamente.
  - Mensagem-âncora a verbalizar:
    > *Modelo é commodity, escolha por tarefa.*
    > *Cada chamada do seu sistema pode ser num modelo diferente.*

---

## Slide 6 — Não use Claude pra tudo

- **Layout:** título grande + frase de impacto.
- **Conteúdo do slide:**
  > *A IA não é monocultura.*
  > *Quem fica preso a uma única provedora paga mais caro e entrega pior.*
- **Notas do apresentador:**
  - Entrada da seção de portabilidade.
  - Tom provocador: o título é uma cutucada — desafia a tendência natural de "casar" com Claude/GPT.

---

## Slide 7 — Panorama: onde cada provedora brilha

- **Layout:** tabela 5 linhas × 3 colunas.
- **Conteúdo do slide:**

  | Provedora | Pontos fortes | Onde costuma ganhar |
  |---|---|---|
  | **Anthropic (Claude)** | Tool use consistente, prompt cache forte, agentic loops | Agentes, código, raciocínio longo |
  | **OpenAI (GPT)** | Ecossistema, multimodal maduro, function calling padrão de facto | Aplicações genéricas, modelos pequenos baratos |
  | **Google (Gemini)** | Contexto enorme (1M+), multimodal nativo, Flash agressivo | Documentos grandes, vídeo/áudio, custo em bulk |
  | **DeepSeek** | Preço imbatível, raciocínio competitivo | Volume alto, quando custo manda |
  | **Abertos (Llama, Qwen)** | Local, zero custo de inferência, privacidade total | Dados sensíveis, volume previsível |

- **Notas do apresentador:**
  - Apontar **uma ou duas linhas** ao vivo, não ler toda a tabela.
  - Plateia consulta visualmente.

---

## Slide 8 — Cascata: modelo certo por etapa

- **Layout:** título + 5 bullets com setas + caixa de destaque.
- **Conteúdo do slide:**
  - **Classificar / extrair / normalizar** → modelos pequenos (Haiku, GPT-5-mini, Gemini Flash, DeepSeek).
  - **Raciocínio e código complexo** → modelos grandes (Opus, GPT-5, Gemini 3 Pro).
  - **Agente com muitas tool calls em loop** → Claude (tool use + cache).
  - **Documento > 200k tokens** → Gemini 3.
  - **Privacidade obrigatória** → Llama/Qwen local.
  - **Destaque:**
    > *A mesma aplicação **deve** usar 3–4 modelos diferentes. Diferença de custo entre pequeno e grande é tipicamente **10×–100×**.*
- **Notas do apresentador:**
  - Cascata é onde a economia mora.
  - Não é frescura: é diferença real de custo e qualidade por tarefa.

---

## Slide 9 — Armadilhas e mitigações de custo

- **Layout:** tabela 4 linhas × 2 colunas.
- **Conteúdo do slide:**

  | Armadilha | Mitigação |
  |---|---|
  | Modelo grande em tarefa banal | Cascata — pequeno triaga, grande só quando preciso |
  | Histórico inteiro a cada turno | Resumo + embedding (próxima seção) |
  | System prompt sem cache | **Prompt caching** (todos os 3 grandes suportam) |
  | Mesma pergunta repetida | **Cache semântico** |

- **Notas do apresentador:**
  - Estes são os 4 erros mais comuns. Cada um custa caro silenciosamente.

---

## Slide 10 — Portabilidade em uma linha

- **Layout:** frase central + 1 sub-bullet + mensagem-âncora.
- **Conteúdo do slide:**
  - Esconda o cliente LLM atrás de uma **interface fina**: `generate(prompt, tools) → response`.
  - Trocar modelo vira **mudança de config**, não refactor.
  - **Mensagem-âncora:**
    > *A escolha não é "Claude ou GPT".*
    > *É "qual modelo, de qual provedora, pra qual etapa da minha aplicação".*
- **Notas do apresentador:**
  - O exemplo da live chat da Demo 1 vai materializar isso ao vivo.

---

## Slide 11 — Tool calls: o ciclo

- **Layout:** diagrama com 6 passos numerados, formato circular/loop.
- **Conteúdo do slide:**
  1. **Prompt + lista de tools** (cada uma com nome, descrição e schema JSON) → modelo.
  2. Modelo **decide probabilisticamente** se quer chamar uma tool.
  3. Responde com JSON: *"chame `tool_X` com `{param: valor}`"*.
  4. **Seu software executa** a tool (não o modelo). Pega o resultado.
  5. Resultado volta como mensagem ao modelo.
  6. Modelo segue gerando — ou chama outra tool, repetindo o ciclo.
- **Notas do apresentador:**
  - Quem executa **não é o modelo**. Repetir isso.
  - Decisão **não é if/else** — é probabilística, baseada no prompt + descrições + treinamento.

---

## Slide 12 — Como definir uma tool

- **Layout:** 4 cards com exemplo de cada elemento.
- **Conteúdo do slide:**
  - **Nome** — verbo curto, snake_case. Ex: `get_invoice_total`, `list_pending_transactions`.
  - **Descrição** — frase clara dizendo *o que faz* e *quando o agente deve usar*. **Esta é a peça mais importante.**
  - **Schema dos parâmetros** — JSON Schema descrevendo cada argumento (tipo, obrigatoriedade, formato esperado).
  - **Schema da resposta** (opcional, mas ajuda) — o que o modelo deve esperar receber de volta.
- **Notas do apresentador:**
  - O modelo escolhe pela descrição, não pelo nome da função.
  - Tool bem implementada com descrição ruim = modelo não invoca.

---

## Slide 13 — Como descrever uma tool

- **Layout:** lista numerada com exemplos curtos.
- **Conteúdo do slide:**
  1. **Comece pelo cenário de uso** — *"Use quando o usuário pede X..."*. O modelo escolhe lendo isso.
  2. **Seja específico sobre limites** — *"Retorna apenas faturas dos últimos 90 dias."*
  3. **Liste o que a tool NÃO faz** quando há tool vizinha ambígua — *"NÃO use para faturas futuras; use `schedule_invoice`."*
  4. **Cada parâmetro do schema tem `description`** — o nome do campo não basta.
  5. **Errors são parte do contrato** — descreva o que acontece quando algo falha.
- **Notas do apresentador:**
  - Mensagem-âncora:
    > *Tool é API pra robô.*
    > *Pense em quem está lendo a doc — é o modelo, não o dev.*

---

## Slide 14 — Anti-padrões de tool

- **Layout:** 2 cards "evite" com símbolo ❌.
- **Conteúdo do slide:**
  - ❌ **Tool faz-tudo** (`execute_action(action_name, params)`) — o modelo erra muito.
  - ❌ **Descrição genérica** (`"manipula faturas"`) — o modelo não sabe quando usar.
- **Notas do apresentador:**
  - Os outros anti-padrões clássicos (resposta sem estrutura, sem mensagem de erro útil) são corolários destes dois.

---

## Slide 15 — Embeddings: o que é

- **Layout:** título + diagrama (texto → vetor → ponto no espaço).
- **Conteúdo do slide:**
  - **Embedding =** representação vetorial (lista de números) de um pedaço de texto.
  - Textos com significado parecido → vetores **geometricamente próximos** no espaço.
  - **Embedding ≠ LLM.** É um modelo separado, geralmente bem menor e mais barato.
- **Notas do apresentador:**
  - Visualizar como ponto no espaço ajuda muito a entender.
  - Custo: ordens de magnitude mais baratos que LLM — não é onde o custo escala.

---

## Slide 16 — Por que precisamos de embeddings

- **Layout:** título + 1 frase de fundamento + lista de casos.
- **Conteúdo do slide:**
  - **Fundamento:** LLM tem **contexto limitado**. Você não cabe sua base inteira no prompt.
  - Embedding responde: *"qual pedaço da base é mais relevante pra essa pergunta?"*
  - **Casos típicos:**
    - **RAG** (próxima seção) — recuperar trechos de documentação.
    - **Cache semântico** — detectar perguntas equivalentes mesmo escritas diferente.
    - **Classificação por similaridade** — roteamento de ticket, deduplicação.
    - **Gerenciamento de histórico longo** — o caso da próxima slide.
- **Notas do apresentador:**
  - Próximo slide é o que prepara a demo do chat.

---

## Slide 17 — Histórico longo: estratégia ingênua vs com embedding

- **Layout:** duas colunas paralelas.
- **Conteúdo do slide:**
  - **Estratégia ingênua (ruim):**
    - Mandar tudo no prompt → **estoura** contexto e custo.
    - Mandar só os últimos N → **perde** contexto antigo importante.
  - **Estratégia com embedding (boa):**
    1. Cada turno é **embedado e gravado** no vector store junto do texto.
    2. Pergunta nova → embedda a pergunta e recupera os **K turnos mais similares**.
    3. Prompt = *system + turnos recuperados (relevância) + últimos N turnos (recência) + pergunta*.
    4. **Recência + relevância** na mesma resposta.
  - **Opcional avançado:** a cada N mensagens, gerar um **resumo** do bloco e embeddar o resumo.
- **Notas do apresentador:**
  - Essa é a estratégia que vai ser mostrada na demo do chat.

---

## Slide 18 — Modelos e armazenamento (versão curta)

- **Layout:** 2 linhas, formato compacto.
- **Conteúdo do slide:**
  - **Modelos:** OpenAI `text-embedding-3-*` é default sensato. Alternativas pagas (Voyage, Cohere) e abertas (BGE, E5).
  - **Onde guardar:** **Postgres + pgvector** resolve 90% dos casos. Vector stores dedicados (Pinecone, Qdrant) só quando escala exige.
- **Notas do apresentador:**
  - Não detalhar. Plateia que quiser ir fundo, vai depois.

---

## Slide 19 — 🧪 DEMO 1: Live Chat do Poupix

- **Layout:** slide-divisor "DEMO" + bullets do que vai ser mostrado.
- **Conteúdo do slide:**
  - **DEMO — Live Chat com embedding de histórico**
  - **O que vamos ver:**
    - Chat conversando com o usuário sobre suas finanças.
    - **Embedding do histórico em tempo real** — vector store visível ao vivo.
    - **Troca de modelo ao vivo** — mesma conversa, mesma pergunta, rodando em Claude → GPT → Gemini.
    - Tool calls aparecendo em segundo plano (consultar saldo, listar despesas).
- **Notas do apresentador:**
  - Abrir o vector store no banco ao vivo (`SELECT ... FROM messages ORDER BY embedding <-> $query LIMIT 5`) — momento "uau" garantido.
  - Mostrar uma pergunta nova trazendo de volta um turno antigo **fora** da janela recente.
  - Aproveitar pra materializar a mensagem do slide 6 — *"não use Claude pra tudo"* — com a troca de modelo.

---

## Slide 20 — Mensagem da Demo 1

- **Layout:** frase grande centralizada.
- **Conteúdo do slide:**
  > *Embedding é como você ensina seu agente a perguntar:*
  > *"o que aqui se parece com isso?"*
- **Notas do apresentador:**
  - Fechar a demo. Transição pra agentes.

---

## Slide 21 — Agente: o loop básico

- **Layout:** diagrama de loop com 5 passos numerados.
- **Conteúdo do slide:**
  ```
  1. system_prompt + user_input + tools  →  modelo
  2. modelo responde:
       texto final     →  retorna pro usuário (FIM)
       tool_call       →  software executa
  3. resultado da tool →  volta como mensagem ao modelo
  4. repete somando ao histórico
  5. para quando: modelo responde sem tool call
                  OU bate limite de iterações
  ```
- **Notas do apresentador:**
  - **Um agente útil cabe em 200 linhas de código.**
  - Sem mágica — só orquestração.

---

## Slide 22 — Componentes mínimos do agente

- **Layout:** 3 cards horizontais.
- **Conteúdo do slide:**
  - **System prompt** — personalidade, escopo, regras.
  - **Tools** — funções do seu sistema, expostas como descrito na seção 3.
  - **Loop runner** — código que orquestra. Inclui:
    - **Memória curta** — array de mensagens.
    - **Limites de segurança** — máx iterações, máx tokens, tools permitidas por contexto.
- **Notas do apresentador:**
  - Simples. Não tem mistério.
  - Tudo isso vai junto no projeto Poupix.

---

## Slide 23 — Skills no contexto do seu agente

- **Layout:** título + definição + exemplo concreto.
- **Conteúdo do slide:**
  - **Skill =** capacidade nomeada que encapsula **um fluxo** (várias tools internas) atrás de uma única interface pro modelo.
  - Aparece como uma **tool no schema** — quando o modelo invoca, seu software roda o pipeline inteiro.
  - **Exemplo (vai ser demonstrado):** `processar_fatura_pdf`
    - Por trás: extrai texto do PDF → identifica transações e sub-transações → categoriza → grava no banco.
  - Diferença pra "só tool": skill encapsula **fluxo**, não ação atômica.
- **Notas do apresentador:**
  - A "skill" do Claude Code é uma coisa específica do harness. No seu agente custom, skill é o termo que você adota pra essa unidade de capacidade.

---

## Slide 24 — 🧪 DEMO 2: Skill de fatura PDF do Poupix

- **Layout:** slide-divisor "DEMO" + bullets do fluxo + frase de mensagem.
- **Conteúdo do slide:**
  - **DEMO — Skill de processamento de fatura**
  - **Fluxo:**
    - Subir PDF da fatura de cartão.
    - Agente identifica transações principais e sub-transações (parcelas).
    - Categoriza.
    - Grava no banco.
  - **Pontos a destacar enquanto roda:**
    - É uma skill — fluxo encapsulado atrás de **uma única tool** exposta ao modelo.
    - O modelo escolheu invocar **pela descrição** (volta no slide 13).
    - **Sem RAG. Sem MCP.** Só prompt + tool + lógica do seu lado.
  - **Mensagem-âncora:**
    > *Isso aqui é o esqueleto.*
    > *Tudo que vou mostrar depois é só adicionar mais pernas no mesmo corpo.*
- **Notas do apresentador:**
  - Você não precisa de RAG nem MCP pra começar.

---

## Slide 25 — MCP: o problema que resolve

- **Layout:** antes/depois em duas colunas.
- **Conteúdo do slide:**
  - **Sem MCP:**
    - Cada agente reimplementa conectores (GitHub, Postgres, Slack, Jira) do zero.
    - Cada cliente (Claude Code, Cursor, Codex, seu agente) tem seu jeito de receber tools.
  - **Com MCP:**
    - Você expõe suas tools **uma vez** num servidor MCP.
    - **Qualquer cliente** compatível pode consumir.
- **Notas do apresentador:**
  - **Mensagem-âncora:**
    > *MCP é o `package.json` das tools.*
    > *Você não escreve as integrações — você instala.*

---

## Slide 26 — Anatomia e configuração do MCP

- **Layout:** título + 2 blocos.
- **Conteúdo do slide:**
  - **Servidor MCP expõe:**
    - **Tools** — funções chamáveis (95% do uso).
    - Secundariamente: *resources* (dados consultáveis), *prompts* (templates).
  - **Configuração (visão geral):**
    - Servidor MCP = processo separado que fala JSON-RPC sobre stdio ou HTTP.
    - Cliente (Claude Code, Cursor, seu agente) **registra via arquivo de config** — informa o comando que sobe o servidor.
    - Cliente liga, **descobre as tools** disponíveis e expõe pro modelo.
- **Notas do apresentador:**
  - Simplificação proposital — detalhes técnicos viram referência depois.

---

## Slide 27 — Vantagens do MCP

- **Layout:** 4 bullets.
- **Conteúdo do slide:**
  - **Reutilização cross-cliente** — mesma tool serve seu agente custom, o Claude Code e o Cursor.
  - **Separação de responsabilidades** — servidor MCP tem só a lógica; agente só orquestra.
  - **Versionamento independente** — atualiza o servidor MCP sem mexer no agente.
  - **Ecossistema pronto** — já existem servidores para GitHub, Slack, Postgres, Linear, Notion, Confluence, Sentry, Jira. **Você instala, não escreve.**
- **Notas do apresentador:**
  - O ponto sobre "ecossistema pronto" geralmente desperta interesse imediato — pausar nele.

---

## Slide 28 — Seu agente custom como cliente MCP

- **Layout:** texto + diagrama mínimo (agente → servidor MCP).
- **Conteúdo do slide:**
  - **Qualquer software** pode falar MCP — não é exclusivo de Claude Code/Cursor.
  - **Bibliotecas:** `mcp-python`, SDKs oficiais em TS/Python.
  - **Fluxo:**
    - Seu agente conecta no servidor MCP.
    - Recebe a lista de tools.
    - **Adiciona ao prompt como se fossem tools nativas.**
- **Notas do apresentador:**
  - Você ganha integrações sem reescrever cada uma.

---

## Slide 29 — 🧪 DEMO 3: Servidor MCP do Poupix

- **Layout:** slide-divisor "DEMO" + bullets do que vai ser mostrado.
- **Conteúdo do slide:**
  - **DEMO — Servidor MCP do Poupix**
  - **O que vamos ver:**
    - Claude Code conectando no servidor MCP do Poupix.
    - Listando contas, despesas, categorias via tool calls expostas pelo MCP.
  - **Honestidade:**
    > *"Não integrei esse MCP ao meu agente custom ainda."*
    >
    > *Mostro o servidor funcionando isolado com um cliente conhecido.*
  - **Por que vale mesmo sem integração:**
    - Infraestrutura MCP é **separável**.
    - Consumir do Claude Code hoje, do agente custom amanhã, **sem reescrever nada**.
- **Notas do apresentador:**
  - Reforçar: *"MCP não é só pra Claude Code consumir Notion. **Você** pode expor o seu sistema via MCP e ganhar tudo isso de graça."*

---

## Slide 30 — RAG: aviso de palco

- **Layout:** frase de aviso centralizada, fundo limpo.
- **Conteúdo do slide:**
  > *RAG é tema gigantesco.*
  > *Aqui é só o gostinho — quero que vocês saiam com vontade de ir atrás.*
- **Notas do apresentador:**
  - Abre a seção de teaser. Não enrolar — entregar valor e seguir.

---

## Slide 31 — RAG em uma frase

- **Layout:** frase grande + diagrama mínimo (base → embedding → prompt → modelo).
- **Conteúdo do slide:**
  - **A ideia central:**
    > *Sua base de conhecimento (docs, ADRs, wiki) fica **fora** do modelo.*
    > *Antes de responder, o sistema **recupera os trechos relevantes** via embedding e cola no prompt.*
  - O modelo gera a resposta **ancorada nos trechos** recuperados.
- **Notas do apresentador:**
  - Uma frase. Não passar de uma frase no slide.

---

## Slide 32 — Pipeline RAG em 3 passos

- **Layout:** 3 etapas horizontais com setas.
- **Conteúdo do slide:**
  - **1. Indexar (uma vez ou periodicamente):**
    - Quebrar a base em pedaços (~500 tokens, com overlap pra não cortar frase no meio).
    - Gerar embedding de cada pedaço.
    - Guardar no vector store.
  - **2. A cada pergunta:**
    - Embeddar a pergunta.
    - Buscar os pedaços mais parecidos (top-K).
  - **3. Montar o prompt:**
    - system + pedaços recuperados + pergunta.
    - Modelo responde citando as fontes.
- **Notas do apresentador:**
  - Suficiente. Não detalhar variações de chunking.

---

## Slide 33 — Por que RAG muda o jogo

- **Layout:** título + 3 linhas de impacto.
- **Conteúdo do slide:**
  - **Sem RAG:** o agente **inventa** quando não sabe.
  - **Com RAG:** o agente responde **a partir da documentação da sua empresa**.
  - A doc deixa de ser página parada no Confluence e vira **fonte da verdade viva** do agente.
  - Bônus: forçar *"sempre cite o documento de origem"* — agente vira auditável.
- **Notas do apresentador:**
  - Esse é o gancho pra eles irem estudar depois.

---

## Slide 34 — Quando RAG NÃO é a resposta

- **Layout:** 3 bullets com contraste.
- **Conteúdo do slide:**
  - Pergunta sobre **identificadores exatos** (`getUserById`) → **grep** ganha.
  - Base muda toda hora → **agentic search** (Claude Code faz isso) ganha.
  - Resposta exige **cálculo ou ação** → **tool call** ganha.
- **Notas do apresentador:**
  - RAG é solução pra **um** problema, não pra todos.

---

## Slide 35 — Mensagem-âncora de RAG

- **Layout:** frase grande centralizada.
- **Conteúdo do slide:**
  > *RAG transforma documentação em memória do agente.*
  > *Mas é tema pra outro encontro — fica de tarefa de casa.*
- **Notas do apresentador:**
  - Transição pro fechamento. Pausa.

---

## Slide 36 — Recap da pilha

- **Layout:** tabela 7 linhas × 2 colunas.
- **Conteúdo do slide:**

  | Camada | Resposta a que pergunta |
  |---|---|
  | **Modelo** | Quem gera o texto? |
  | **Custo & portabilidade** | Quanto vai pagar, e como não ficar refém? |
  | **Tool calls** | Como o modelo age no mundo? |
  | **Embeddings** | Como o modelo lembra do que importa? |
  | **Agente** | Como você amarra tudo num loop útil? |
  | **MCP** | Como você reaproveita integrações? |
  | **RAG** | Como o modelo aprende a sua empresa? |

- **Notas do apresentador:**
  - Sete blocos = sete decisões a tomar em qualquer projeto de IA.

---

## Slide 37 — Frase final do Módulo 2

- **Layout:** frase grande centralizada.
- **Conteúdo do slide:**
  > *Construir IA dentro do software não é mágica nem PhD.*
  > *É engenharia de blocos conhecidos, montados com critério.*
- **Notas do apresentador:**
  - Dar tempo pra plateia absorver.

---

## Slide 38 — Fechamento da apresentação inteira

- **Layout:** título + três frases em camadas.
- **Conteúdo do slide:**
  > *Na parte 1, vimos como **ser bons clientes** da IA.*
  >
  > *Na parte 2, vimos como **ser bons fornecedores** dela.*
  >
  > *No meio dos dois está a empresa que sabe usar IA com método —*
  > *e por isso entrega coisas que os concorrentes não conseguem entregar.*
- **Notas do apresentador:**
  - Fim. Pausa. Q&A.

---

## Resumo de blocos para o gerador

| Bloco | Slides | Tema |
|---|---|---|
| Abertura | 1–2 | Capa + recap fundação |
| Modelos | 3–5 | Função, dimensões, famílias |
| Provedoras & custo | 6–10 | Não use Claude pra tudo + cascata + portabilidade |
| Tool calls | 11–14 | Ciclo, definição, descrição, anti-padrões |
| Embeddings | 15–18 | O que é, histórico, modelos |
| Demo 1 | 19–20 | Live chat com embedding |
| Agente | 21–23 | Loop, componentes, skills |
| Demo 2 | 24 | Skill de fatura |
| MCP | 25–28 | Problema, anatomia, vantagens, cliente custom |
| Demo 3 | 29 | Servidor MCP |
| RAG (teaser) | 30–35 | Aviso, ideia, pipeline, quando não, âncora |
| Fechamento | 36–38 | Recap pilha + frase módulo 2 + frase apresentação |
