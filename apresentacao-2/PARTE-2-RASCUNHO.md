# Parte 2 — Rascunho

> Tema: **como integrar IA dentro do software** (sair do papel de *usuário* de agente e entrar no de *construtor* de agente).
> Público: devs intermediários. Sem se preocupar com encaixe de tempo nesta versão — o roteiro vem depois.

---

## 0. Recap da fundação

> Reusar o conteúdo de [ANOTACOES-PART-2.MD](ANOTACOES-PART-2.MD) — não repete inteiro, mas faz uma passagem rápida pra todo mundo ancorar no mesmo modelo mental:

- LLM é um leitor/gerador de texto.
- Não roda comando — pede via texto pro software (o **harness**) rodar.
- Tool call = essa requisição.
- Decisão de chamar tool é probabilística, não if/else.
- A **descrição** da tool é tão crítica quanto a tool.

Tudo o que vem a partir daqui é **engenharia em cima dessa fundação**.

---

## 1. Modelos — como eles funcionam

### O que é, no fundo, um modelo
- Uma **função**: texto entra → texto sai.
- Por dentro, pesos treinados que estimam **o próximo token mais provável** dado o contexto.
- **Token ≠ palavra.** É um pedaço de palavra — em português costuma dar 2–4 tokens por palavra (custa mais que inglês). Isso importa porque você paga por token.

### Três dimensões que importam na hora de escolher
- **Tamanho do contexto** (quanto cabe na entrada — 128k, 200k, 1M).
- **Inteligência geral** (raciocínio, código, decisões complexas).
- **Custo por token** (entrada e saída têm preços diferentes; saída é 3–5× mais cara).

### Famílias relevantes em 2026
- **Anthropic Claude** — Opus, Sonnet, Haiku.
- **OpenAI GPT** — GPT-5, GPT-5-mini.
- **Google Gemini** — Gemini 3, Flash.
- **Modelos abertos** — Llama, Qwen, DeepSeek.

### Mensagem-âncora
> *Modelo é commodity, escolha por tarefa.* Cada chamada do seu sistema pode ser num modelo diferente — e a próxima seção mostra como isso vira economia real.

---

## 2. Não use Claude pra tudo — explore o melhor de cada provedora

> **Premissa:** a IA não é monocultura. Cada provedora tem modelos fortes em coisas diferentes. Quem fica preso a uma única paga mais caro e entrega pior.

### Panorama rápido — onde cada uma brilha

| Provedora | Pontos fortes | Onde costuma ganhar |
|---|---|---|
| **Anthropic (Claude)** | Tool use consistente, prompt cache forte, agentic loops | Agentes, código, raciocínio longo |
| **OpenAI (GPT)** | Ecossistema, multimodal maduro, function calling padrão | Aplicações genéricas, modelos pequenos baratos |
| **Google (Gemini)** | Contexto enorme (1M+), multimodal nativo, Flash agressivo | Documentos grandes, vídeo/áudio, custo em bulk |
| **DeepSeek** | Preço imbatível, raciocínio competitivo | Volume alto, quando custo manda |
| **Abertos (Llama, Qwen)** | Local, zero custo de inferência, privacidade total | Dados sensíveis, volume previsível |

### Cascata: modelo certo por etapa

A mesma aplicação **deve** usar 3–4 modelos diferentes. Diferença de custo entre modelo pequeno e grande é tipicamente **10×–100×**.

- **Classificar / extrair / normalizar** → Haiku, GPT-5-mini, Gemini Flash, DeepSeek.
- **Raciocínio e código complexo** → Opus, GPT-5, Gemini 3 Pro.
- **Agente com muitas tool calls em loop** → Claude (tool use + cache forte).
- **Documento >200k tokens** → Gemini 3.
- **Privacidade obrigatória** → Llama/Qwen local.

### Onde o custo escala sem você ver — e como evitar

| Armadilha | Mitigação |
|---|---|
| Modelo grande em tarefa banal | Cascata — pequeno triaga, grande só quando preciso |
| Histórico inteiro a cada turno | Resumo + embedding (próxima seção) |
| System prompt sem cache | Prompt caching (todos os 3 grandes suportam) |
| Mesma pergunta repetida | Cache semântico |

### Portabilidade em uma linha

Esconda o cliente LLM atrás de uma interface fina (`generate(prompt, tools) → response`). Trocar modelo vira **mudança de config**, não refactor.

### Mensagem-âncora
> *A escolha não é "Claude ou GPT". É "qual modelo, de qual provedora, pra qual etapa da minha aplicação".*

---

## 3. Tool calls — como fazer e como descrever

### O ciclo da tool call (passo a passo)
1. Você envia o prompt + a **lista de tools** disponíveis (cada uma com nome, descrição e schema JSON dos parâmetros).
2. O modelo lê tudo e **decide** se quer chamar uma tool.
3. Se sim, ele responde com um JSON: *"chame `tool_X` com `{param: valor}`"*.
4. **Seu software executa** a tool (não o modelo). Pega o resultado.
5. Você manda o resultado de volta pro modelo (como mais um turno da conversa).
6. O modelo segue gerando a resposta — ou chama outra tool, repetindo o ciclo.

### Como definir uma tool
Estrutura mínima:
- **Nome** — verbo curto, snake_case (`get_invoice_total`, `list_pending_transactions`).
- **Descrição** — frase clara dizendo *o que faz* e *quando o agente deve usar*. **Esta é a peça mais importante.**
- **Schema dos parâmetros** — JSON Schema descrevendo cada argumento (tipo, obrigatoriedade, formato esperado).
- **Schema da resposta** (opcional, mas ajuda) — o que o modelo deve esperar receber de volta.

### Como **descrever** uma tool para o modelo escolher na hora certa
Regras de ouro:
- **Comece a descrição com o cenário de uso**: *"Use quando o usuário pede X..."*. O modelo escolhe lendo isso.
- **Seja específico sobre limites**: *"Retorna apenas faturas dos últimos 90 dias"*. Sem isso ele chama em casos inválidos.
- **Liste o que a tool NÃO faz** quando há ambiguidade próxima: *"NÃO use para faturas futuras — use `schedule_invoice` para isso"*.
- **Parâmetros com descrição também** — cada campo do schema deve ter um `description` claro.
- **Errors são parte do contrato** — descreva o que acontece quando algo falha; o modelo sabe se deve tentar de novo.

### Anti-padrões frequentes
- ❌ **Tool faz-tudo** (`execute_action(action_name, params)`) — o modelo erra muito.
- ❌ **Descrição genérica** (`"manipula faturas"`) — o modelo não sabe quando usar.

### Mensagem-âncora
> *Tool é API pra robô. Pense em quem está lendo a doc — é o modelo, não o dev.*

---

## 4. Embeddings — quando e como usar

### O que é um embedding
- Uma **representação vetorial** (lista de números) de um pedaço de texto.
- Textos com significado parecido ficam com vetores **geometricamente próximos** no espaço.
- Embedding ≠ LLM. É um modelo separado, geralmente bem menor e mais barato.

### Por que embeddings são necessários
- LLM tem **contexto limitado**. Você não cabe sua base inteira no prompt.
- Você precisa **decidir o que vai pro prompt** — embedding te dá uma resposta a "qual pedaço da base é mais relevante pra essa pergunta?".
- Casos típicos:
  - **RAG** (próxima seção): recuperar trechos de documentação para responder pergunta.
  - **Cache semântico**: detectar perguntas equivalentes mesmo escritas diferente.
  - **Classificação por similaridade**: roteamento de ticket, deduplicação.
  - **Gerenciamento de histórico longo**: o caso que vem a seguir.

### Embeddings para gerenciamento de histórico de conversa

Cenário: chat longo com o usuário, histórico passou de 50 mensagens, não cabe mais no contexto sem estourar custo/limite.

**Estratégia ingênua (ruim):**
- Mandar tudo no prompt → estoura contexto, custa caro.
- Mandar só as últimas N → perde contexto antigo importante.

**Estratégia com embedding (boa):**
1. A cada mensagem nova, **embedda o turno** e guarda no vector store junto do texto.
2. Quando chega uma pergunta nova, embedda a pergunta e **recupera os K turnos mais similares** do histórico.
3. Manda no prompt: *system prompt + turnos recuperados + últimos N turnos (sliding window) + pergunta atual*.
4. Você mistura **recência** (window curta) com **relevância** (top-K semântico).

**Opcional avançado:**
- A cada N mensagens, gerar um **resumo** do bloco e embeddar o resumo.
- Histórico cresce, mas o que entra no prompt sempre é proporcional, não acumulativo.

### Modelos e armazenamento — versão curta
- **Modelos:** OpenAI `text-embedding-3-*` é default sensato; existem alternativas pagas (Voyage, Cohere) e abertas (BGE, E5) — todas ordens de magnitude mais baratas que LLM.
- **Onde guardar:** **Postgres + pgvector** resolve 90% dos casos. Vector stores dedicados (Pinecone, Qdrant) só quando escala exige.

### Mensagem-âncora
> *Embedding é como você ensina seu agente a perguntar "o que aqui se parece com isso?".*

### 🧪 Demo aqui — Live chat do Poupix
> Agora cabe mostrar **embedding em ação no histórico** antes de ir pra próxima seção.

- **O que mostrar:** interface de chat do Poupix conversando com o usuário sobre suas finanças.
- **Foco da demo nesta seção:**
  - **Embedding do histórico em tempo real** — toda mensagem é embedada e gravada.
  - Abrir o vector store ao vivo (`SELECT … FROM messages ORDER BY embedding <-> $query LIMIT 5`) — mostra na cara que existe um espaço vetorial guardando a conversa.
  - Mostrar uma pergunta nova trazendo de volta um turno antigo relevante que **não** está na janela recente.
- **Bônus de timing:** já que a seção 2 falou em "não casar com provedor", aproveitar pra **trocar o modelo no chat ao vivo** — mesma conversa, mesmo prompt, rodando em Claude, GPT e Gemini. Mostra portabilidade na prática.
- **Tool calls** já aparecem aqui em segundo plano (consultar saldo, listar despesas) — mas o destaque é embedding + portabilidade. As skills entram com mais força no próximo demo.

---

## 5. Agentes básicos — sem RAG ainda

> Antes de complicar com RAG e MCP, vale mostrar que **dá pra construir um agente útil só com prompt + tool calls + lógica de loop**.

### O loop básico de um agente
```
1. system_prompt + user_input + lista_de_tools  →  modelo
2. modelo responde:
     - texto final  →  retorna pro usuário, FIM.
     - tool_call    →  software executa a tool
3. resultado_da_tool  →  volta como mensagem ao modelo
4. repete do 1, somando o resultado ao histórico
5. para quando: modelo responde texto sem tool call OU bate limite de iterações
```

### Componentes mínimos
- **System prompt** — personalidade, escopo, regras.
- **Tools** — funções do seu sistema (como na seção 3).
- **Loop runner** — código que orquestra; inclui memória curta (array de mensagens) e limites de segurança (máx iterações, máx tokens, tools permitidas).

### Skills nesse contexto (importante)
- "Skill" no Claude Code é uma coisa específica. No **seu próprio agente**, skill é o termo que você adota para uma **capacidade nomeada e descrita** que o agente sabe quando invocar — geralmente implementada como **um conjunto de tools + instrução adicional no system prompt** quando o caso de uso é reconhecido.
- Forma prática: você tem uma skill `processar_fatura_pdf`, ela aparece como tool no schema, e quando o modelo a invoca, seu software roda o pipeline inteiro (extrair texto do PDF, identificar transações, categorizar).
- A diferença pra "só tool" é que skill normalmente **encapsula um fluxo** (várias tools internas) atrás de uma única interface pro modelo.

### Mensagem-âncora
> *Você não precisa de RAG nem MCP pra começar. Um agente útil cabe em 200 linhas.*

### 🧪 Demo aqui — Skill de fatura PDF do Poupix
> Momento ideal pra mostrar uma **skill real**, agora que skill foi definida.

- **O que mostrar:** subir um PDF de fatura de cartão; o agente identifica transações, separa em transações principais e sub-transações (parcelas), categoriza e grava no banco.
- **Pontos pra destacar enquanto roda:**
  - É uma skill — fluxo encapsulado atrás de uma tool única exposta ao modelo.
  - O modelo escolheu invocar essa skill **pela descrição** (volta no ponto da seção 3 — descrever bem é meio caminho andado).
  - Sem RAG. Sem MCP. **Só prompt + tool + lógica do meu lado**.
- **Mensagem que precisa atravessar:** *"isso aqui é o esqueleto. Tudo que vou mostrar depois é só adicionar mais pernas no mesmo corpo."*

---

## 6. MCP — Model Context Protocol

### O problema que o MCP resolve
- Sem MCP: cada agente que você escreve precisa **reimplementar** os conectores (GitHub, Postgres, Slack, Jira). Cada cliente (Claude Code, Cursor, Codex) tem seu jeito de receber tools.
- Com MCP: você expõe suas tools **uma vez** num servidor MCP, e **qualquer cliente compatível** pode consumir.

### Anatomia do MCP
Um servidor MCP expõe principalmente **tools** (funções chamáveis — 95% do uso) e, secundariamente, *resources* (dados consultáveis) e *prompts* (templates) — esses dois últimos viram úteis mais à frente.

### Como configurar (visão geral)
- Servidor MCP é um processo separado que fala um protocolo padrão (JSON-RPC sobre stdio ou HTTP).
- Você o **registra** no cliente (Claude Code, Cursor, Codex) via arquivo de config — informa o comando que sobe o servidor.
- O cliente liga, descobre as tools disponíveis e expõe pro modelo.

### Por que MCP > tools soltas dentro do código
- **Reutilização cross-cliente** — mesma tool serve seu agente custom, o Claude Code e o Cursor.
- **Separação de responsabilidades** — servidor MCP tem só a lógica da ferramenta, agente tem só o orquestrador.
- **Versionamento independente** — atualiza o servidor MCP sem mexer no agente.
- **Ecossistema** — já existem servidores prontos pra GitHub, Slack, Postgres, Linear, Notion, Confluence, Sentry, Jira. Você instala, não escreve.

### Como **seu agente custom** vira cliente MCP
- Não precisa ser só Claude Code/Cursor — **qualquer software** pode falar MCP.
- Bibliotecas: `mcp-python`, SDKs oficiais em TS/Python.
- Fluxo: seu agente conecta no servidor MCP → recebe a lista de tools → adiciona ao prompt como se fossem tools nativas.
- Resultado: você ganha integrações sem reescrever cada uma.

### Mensagem-âncora
> *MCP é o `package.json` das tools. Você não escreve as integrações — você instala.*

### 🧪 Demo aqui — Servidor MCP do Poupix
> Fechamento natural do bloco de MCP.

- **O que mostrar:** Claude Code conectando no servidor MCP do Poupix e listando contas, despesas, categorias direto via tool calls expostas pelo MCP.
- **Honestidade pra plateia:** *"não integrei esse MCP ao meu agente custom ainda."* Mostro o servidor funcionando isolado com um cliente conhecido.
- **Por que isso vale mesmo sem integração no agente custom:**
  - Mostra que a **infraestrutura MCP é separável** — você pode consumir do Claude Code hoje, do agente custom amanhã, sem reescrever nada.
  - Reforça a mensagem da seção: "MCP não é só pra Claude Code consumir Notion. **Você** pode expor o seu sistema via MCP e ganhar tudo isso de graça."

---

## 7. RAG — só o gostinho

> **Aviso de palco:** essa seção é teaser. Não vou explicar tudo aqui — quero que vocês saiam com vontade de ir atrás.

### A ideia em uma frase
**Sua base de conhecimento (docs, ADRs, wiki) fica fora do modelo. Antes de responder, o sistema recupera os trechos relevantes via embedding e cola no prompt.** O modelo gera a resposta ancorada nesses trechos.

### Pipeline em 3 passos
1. **Indexar uma vez:** quebrar a base em pedaços (~500 tokens), embeddar cada pedaço, guardar num vector store.
2. **A cada pergunta:** embeddar a pergunta, buscar os pedaços mais parecidos.
3. **Montar o prompt:** system prompt + pedaços recuperados + pergunta. Modelo responde citando as fontes.

### Por que isso muda o jogo
Sem RAG, o agente **inventa** quando não sabe. Com RAG, ele responde **a partir da documentação da sua empresa** — e a doc vira **fonte da verdade viva** em vez de página parada no Confluence.

### Quando RAG **não** é a resposta
- Pergunta é sobre identificadores exatos (`getUserById`) → **grep** ganha.
- Base muda toda hora → agentic search (Claude Code faz isso) ganha.
- Resposta exige cálculo ou ação → **tool call** ganha.

### Mensagem-âncora
> *RAG transforma documentação em memória do agente. Mas é tema pra outro encontro — fica de tarefa de casa.*

---

## 8. Fechamento do módulo 2

Recapitular o caminho da pilha:

| Camada | Resposta a que pergunta |
|---|---|
| **Modelo** | Quem gera o texto? |
| **Custo & portabilidade** | Quanto vai pagar, e como não ficar refém? |
| **Tool calls** | Como o modelo age no mundo? |
| **Embeddings** | Como o modelo lembra do que importa? |
| **Agente** | Como você amarra tudo num loop útil? |
| **MCP** | Como você reaproveita integrações? |
| **RAG** | Como o modelo aprende a sua empresa? |

### Frase final do módulo 2
> *Construir IA dentro do software não é mágica nem PhD — é engenharia de blocos conhecidos, montados com critério.*

### Frase final da apresentação inteira (gancho pro fim)
> *Na parte 1, vimos como **ser bons clientes** da IA.*
> *Na parte 2, vimos como **ser bons fornecedores** dela.*
> *No meio dos dois, está a empresa que sabe usar IA com método — e por isso entrega coisas que os concorrentes não conseguem entregar.*
