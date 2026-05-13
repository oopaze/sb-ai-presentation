---
theme: seriph
colorSchema: light
title: "IA na Prática — Módulo 2"
info: |
  Módulo 2 — Engenharia
  Sítio Barreiras · Apresentação interna sobre IA
class: text-center
highlighter: shiki
lineNumbers: true
drawings:
  persist: false
transition: slide-left
mdc: true
---

<div class="flex justify-center gap-3 text-3xl pb-4" style="color: var(--sbs-green-800)">
  <ph-code />
  <ph-cpu />
  <ph-plugs-connected />
</div>

# IA na Prática

Módulo 2 · Engenharia

<div class="pt-8">
  <span class="sbs-chip">Como construir</span>
</div>

<!--
Speaker: Os devs e a tech lead estão na sala. Tom: pragmático, técnico, sem mistério.
"O Módulo 1 deu o vocabulário. Hoje a gente desce no código."
-->

<!-- BLOCO 1 · Recap + ponte (3min) -->

---
layout: section
---

# 0 · Quick recap

---
layout: center
---

# Do Módulo 1, vocês saíram com

<div class="space-y-5 pt-4">

<v-clicks>

<div class="flex items-start gap-3">
<ph-check-circle class="text-2xl sbs-icon flex-shrink-0 mt-1" />
<div>

**Famílias de IA** — generativa vs tradicional

</div>
</div>

<div class="flex items-start gap-3">
<ph-check-circle class="text-2xl sbs-icon flex-shrink-0 mt-1" />
<div>

**LLM prevê próxima palavra** — erra com confiança

</div>
</div>

<div class="flex items-start gap-3">
<ph-check-circle class="text-2xl sbs-icon flex-shrink-0 mt-1" />
<div>

**As 4 perguntas** — gerar/decidir · custo de erro · alternativa sem IA · o que precisa saber

</div>
</div>

<div class="flex items-start gap-3">
<ph-check-circle class="text-2xl sbs-icon flex-shrink-0 mt-1" />
<div>

**Sinais vermelhos** — "aprende sozinho", "ChatGPT já faz", etc.

</div>
</div>

</v-clicks>

</div>

<v-click>

<div class="pt-12 text-xl text-center">
Hoje: <strong>como construir</strong>.
</div>

</v-click>

<!-- BLOCO 2 · Os casos do Sítio Barreiras (10min) -->

---
layout: section
---

# 1 · Os casos do Sítio Barreiras

Os problemas que vamos arquitetar.

---
layout: center
class: text-center
---

# Pra cada caso, 4 perguntas

<div class="pt-8 text-left max-w-md mx-auto">

1. Qual é o problema?
2. Qual família de IA resolve?
3. O que **não** é IA generativa aqui?
4. Onde ainda precisa de humano?

</div>

<!--
Esses 2 casos vão amarrar os blocos seguintes: B → MCP, C → Demo.
-->

---
layout: image-right
image: ./assets/caso-b-dashboard.jpg
---

<div class="text-5xl sbs-icon pb-2"><ph-chat-circle-text /></div>

# Caso B · "SBS no Claude"

**Cenário:** as informações do sistema estão espalhadas. Pra responder "quantos pedidos vencem essa semana?", alguém precisa abrir várias telas, exportar planilhas, etc.

<div class="pt-6">

**Pergunta natural:** *"E se eu pudesse perguntar isso direto no Claude / ChatGPT?"*

</div>

<v-click>

<div class="pt-4 text-xl">
👋 <strong>Como ele teria acesso?</strong>
</div>

</v-click>

---
layout: default
---

# Caso B · A análise honesta

<div class="grid grid-cols-2 gap-6 pt-4">

<div>

**Família que resolve:** LLM + **MCP** (Model Context Protocol) — um padrão que conecta o LLM ao seu sistema.

O LLM tem **tools**: lista, busca, consulta. Você controla o que ele pode ver.

**Crítico — escopo seguro:**
- Acesso **read-only** (só leitura)
- Definido **no banco**, não no aplicativo
- Logs do que foi consultado

</div>

<div>

**O que precisa de humano:**
- Definir o que vale a pena expor
- Definir limites (não expor dado sensível)
- Validar respostas antes de agir

**Lição:** dá pra "conversar com o sistema" — mas o trabalho não é treinar IA, é construir as tools certas com escopo seguro.

</div>

</div>

<div class="pt-2 text-sm opacity-70">
Voltamos a fundo no bloco MCP.
</div>

---
layout: image-right
image: ./assets/caso-c-forms.jpg
---

<div class="text-5xl sbs-icon pb-2"><ph-clipboard-text /></div>

# Caso C · Análise de inspeções

**Cenário:** todo lote tem inspeção de qualidade. Os formulários têm campos estruturados (notas 0–10) e **texto livre** ("ferida na casca", "calibre irregular", "embarque atrasou"). Hoje, leitura manual.

<div class="pt-6">

**Pergunta natural:** *"E se a IA agrupasse os comentários por tema pra ver o que mais aparece?"*

</div>

<v-click>

<div class="pt-4 text-xl">
👋 <strong>Gerar texto, ou organizar texto?</strong>
</div>

</v-click>

---
layout: default
---

# Caso C · A análise honesta

<div class="grid grid-cols-2 gap-6 pt-4">

<div>

**Família que resolve:** pipeline com LLM — embedding + clustering + resumo.

- **Embedding**: cada texto vira "coordenada" matemática
- **Clustering**: agrupa textos próximos (mesmo tema)
- **LLM**: lê o cluster e resume

Não é "perguntar pro ChatGPT" — é **pipeline de software**.

</div>

<div>

**O que precisa de humano:**
- Rotular categorias finais (LLM sugere, humano valida)
- Decidir o que fazer com cada padrão
- Re-rodar quando padrões mudarem

**Lição:** muita coisa "com IA" é na verdade pipeline. O LLM é uma peça, não o sistema inteiro.

</div>

</div>

<div class="pt-2 text-sm opacity-70">
Demo ao vivo desse caso no bloco 5.
</div>

<!-- BLOCO 3 · Anatomia de uma chamada LLM (5min) -->

---
layout: section
---

# 2 · Anatomia de uma chamada LLM

---
layout: default
---

# Estrutura básica de uma request

```python {all|3-5|6-9|10-12}
from openai import OpenAI

client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])

response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {"role": "system", "content": "Você é assistente do Sítio Barreiras."},
        {"role": "user", "content": "Quantos pedidos vencem essa semana?"},
    ],
    temperature=0.2,
    max_tokens=500,
)

print(response.choices[0].message.content)
```

<div class="pt-4 text-sm opacity-70">
3 partes que importam: <strong>model</strong> · <strong>messages</strong> (system + user) · <strong>parâmetros</strong> (temperature, max_tokens)
</div>

---
layout: default
---

# Tokens, contexto e custos

<div class="grid grid-cols-2 gap-6 pt-4">

<div>

**Token** ≈ pedaço de palavra (4 caracteres em média no inglês, ~3 em português).

**"Quanto custa minha banana hoje"** ≈ 8 tokens.

**Context window** — quantos tokens cabem numa chamada (input + output).
- gpt-4o-mini: 128k tokens
- gpt-4o: 128k tokens
- Claude Sonnet 4.5: 1M tokens

</div>

<div>

**Custos (input + output, por 1M tokens, aproximado):**

| Modelo | Input | Output |
|---|---|---|
| gpt-4o-mini | $0.15 | $0.60 |
| gpt-4o | $2.50 | $10.00 |
| Claude Sonnet 4.5 | $3.00 | $15.00 |
| Claude Opus 4.6 | $15.00 | $75.00 |

</div>

</div>

<div class="pt-6 text-sm opacity-70">
<strong>Regra prática:</strong> escolha o modelo mais barato que resolve. Quase tudo passa com 4o-mini.
</div>

---
layout: center
---

# Régua mental de custo

<div class="pt-4 space-y-4 text-lg">

<v-clicks>

- **1 documento médio** (página A4 de texto) ≈ 500–1000 tokens
- **1 chamada com RAG** (3 chunks + pergunta + resposta) ≈ 3000–5000 tokens
- **1000 chamadas/mês com gpt-4o-mini** ≈ **US$ 1–3** (sem brincadeira, é isso)
- **1000 chamadas/mês com gpt-4o** ≈ US$ 30–70
- **1000 chamadas/mês com Opus** ≈ US$ 300+

</v-clicks>

</div>

<v-click>

<div class="pt-8 text-center">
<strong>Use o modelo mais barato que dá conta.</strong> Custo escala linear com uso.
</div>

</v-click>

<!-- BLOCO 4 · Padrões de integração (12min) -->

---
layout: section
---

# 3 · Padrões de integração

O espectro completo.

---
layout: default
---

# O espectro — do mais simples ao mais complexo

<div class="pt-4 space-y-3 text-sm">

<v-clicks>

<div class="flex items-center gap-4 border border-gray-700 p-3 rounded">
<div class="text-2xl">1️⃣</div>
<div><strong>Prompt direto</strong> — só uma instrução. Use quando o conhecimento geral basta.</div>
</div>

<div class="flex items-center gap-4 border border-gray-700 p-3 rounded">
<div class="text-2xl">2️⃣</div>
<div><strong>Few-shot</strong> — exemplos no prompt. Use quando quer formato específico ou ensinar padrão.</div>
</div>

<div class="flex items-center gap-4 border border-gray-700 p-3 rounded">
<div class="text-2xl">3️⃣</div>
<div><strong>Function calling / tool use</strong> — LLM chama funções suas. Use quando precisa agir no mundo.</div>
</div>

<div class="flex items-center gap-4 border border-gray-700 p-3 rounded">
<div class="text-2xl">4️⃣</div>
<div><strong>RAG</strong> — busca em base sua, injeta no prompt. Use quando precisa de conhecimento específico seu.</div>
</div>

<div class="flex items-center gap-4 border border-gray-700 p-3 rounded">
<div class="text-2xl">5️⃣</div>
<div><strong>Agent</strong> — LLM em loop com tools. Use quando a tarefa exige múltiplos passos planejados pelo LLM.</div>
</div>

<div class="flex items-center gap-4 border border-gray-700 p-3 rounded">
<div class="text-2xl">6️⃣</div>
<div><strong>MCP</strong> — protocolo padronizado pra expor tools. Coração do próximo bloco.</div>
</div>

</v-clicks>

</div>

---
layout: two-cols
---

# Prompt direto e few-shot

## Prompt direto

```python
"Resume este email em 2 frases:
{email}"
```

Bom pra: resumo, geração de texto, classificação simples.

::right::

## Few-shot

```python
"""Classifique a reclamação como:
- urgente, normal, baixa

Exemplos:
Reclamação: 'Não recebi'
Categoria: urgente

Reclamação: 'Embalagem amassada'
Categoria: baixa

Reclamação: {nova}
Categoria:"""
```

Bom pra: ensinar padrão sem fine-tuning.

---
layout: default
---

# Function calling / tool use

<div class="grid grid-cols-2 gap-6 pt-4">

<div>

**O que é:** você declara funções pro LLM. Ele decide quando chamar uma e com que argumentos.

```python
tools = [{
  "type": "function",
  "function": {
    "name": "listar_pedidos",
    "description": "Lista pedidos por status",
    "parameters": {
      "type": "object",
      "properties": {
        "status": {"type": "string"}
      }
    }
  }
}]
```

</div>

<div>

**Fluxo:**

1. LLM recebe a tool spec
2. Usuário pergunta algo
3. LLM responde *"chame `listar_pedidos(status='pendente')`"*
4. **Você** executa a função
5. Devolve o resultado pro LLM
6. LLM compõe a resposta final

**Lição:** o LLM **não executa nada**. Você executa, ele decide o quê e quando.

</div>

</div>

---
layout: default
---

# RAG · em uma frase

<div class="pt-6 text-center text-2xl">
Antes de perguntar pro LLM, <strong>busque no seu banco / base de conhecimento</strong> e <strong>cole no prompt</strong>.
</div>

<div class="pt-8 grid grid-cols-3 gap-4 text-sm">

<div class="border border-gray-700 p-3 rounded">

**1. Embed**

Cada doc seu vira vetor (embedding).

</div>

<div class="border border-gray-700 p-3 rounded">

**2. Index**

Vetores ficam num vector store (pgvector, FAISS, Pinecone).

</div>

<div class="border border-gray-700 p-3 rounded">

**3. Retrieve**

Pergunta vira vetor → busca vetores próximos → recupera top-k chunks.

</div>

</div>

<div class="pt-6 text-center opacity-70 text-sm">
Detalhes técnicos no próximo bloco — RAG aparece como uma das tools do MCP.
</div>

---
layout: default
---

# Exemplo · roteirização (otimização + LLM)

<div class="pt-4 grid grid-cols-2 gap-6">

<div>

**O problema:**

Roteirizar 15 entregas com restrições de janela, motorista, combustível.

**Análise honesta:**

A parte difícil é otimização combinatória — algoritmo clássico (OR-Tools, etc.) faz melhor que qualquer LLM.

**LLM entra como:**

Interface conversacional sobre o otimizador.

</div>

<div>

**Padrão recomendado:**

**Tool use** com 2 tools:
- `gerar_rota(restricoes)` → chama OR-Tools por baixo, devolve rota.
- `explicar_rota(rota)` → texto humano.

LLM gerencia a conversa. **Otimizador faz o trabalho duro.**

**Lição genérica:**

Quando o problema é combinatório/numérico — LLM **não substitui** a matemática. **Compõe.**

</div>

</div>

<!-- BLOCO 5 · MCP — coração do módulo (20min) -->

---
layout: section
---

# 4 · MCP

Model Context Protocol — o coração de hoje.

---
layout: center
---

# O que é MCP, em uma frase

<div class="pt-8 text-2xl text-center">
Protocolo padrão pra <strong>conectar LLMs a sistemas externos</strong>.
</div>

<div class="pt-12 grid grid-cols-2 gap-8 text-sm">

<div>

**USB é pra periféricos.**
Você pluga um teclado em qualquer computador, funciona.

</div>

<div>

**MCP é pra LLMs.**
Você pluga um MCP server no Claude / ChatGPT / Cursor, funciona em todos.

</div>

</div>

---
layout: default
---

# Skill ad-hoc vs MCP completo

<div class="grid grid-cols-2 gap-6 pt-4">

<div>

## Skill ad-hoc (script)

```python
# script.py
def listar_pedidos(status):
    return db.query(...)

def listar_normas(termo):
    return rag.search(...)

# E aí no prompt...
"""Aqui estão os pedidos: {listar_pedidos('pendente')}
Pergunta: ..."""
```

✓ Rápido de montar
✗ Acoplado a um caso/script
✗ Não reaproveitável
✗ Sem padrão

</div>

<div>

## MCP completo (server)

```python
# server.py
@mcp.tool()
def listar_pedidos(status: str) -> dict:
    """Lista pedidos por status."""
    ...

@mcp.tool()
def listar_normas(termo: str) -> dict:
    """Busca normas internas."""
    ...

mcp.run()
```

✓ Reaproveitável em qualquer LLM cliente
✓ Spec da tool gerada automaticamente
✓ Padrão da indústria
✗ Setup um pouco maior

</div>

</div>

---
layout: default
---

# Um MCP por domínio

<div class="pt-4">

No SBS hipotético, faria sentido ter **vários MCP servers**, cada um cuidando de uma área:

</div>

<div class="pt-4 grid grid-cols-3 gap-4 text-sm">

<div class="border border-gray-700 p-3 rounded">

### `auditoria-mcp`

Tools:
- `listar_inspecoes`
- `relatorio_nao_conformidades`
- `historico_lote`

</div>

<div class="border border-gray-700 p-3 rounded">

### `logistica-mcp`

Tools:
- `listar_pedidos`
- `status_rota`
- `disponibilidade_motorista`

</div>

<div class="border border-gray-700 p-3 rounded">

### `frutas-mcp`

Tools:
- `lotes_no_estoque`
- `classificacao_qualidade`
- `previsao_vencimento`

</div>

</div>

<div class="pt-8 opacity-70">
<strong>Por quê separar?</strong> Cada MCP tem suas permissões, suas dependências, sua equipe. Mesma lógica de microservices.
</div>

---
layout: default
---

# Anatomia de um MCP server

```python {all|1|3|5-9|11-15|17}
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("poupix-readonly")

@mcp.tool()
def describe_modules() -> dict:
    """Lista módulos do Poupix. Use primeiro pra entender estrutura."""
    return _introspect_schema()

@mcp.tool()
def query(sql: str) -> dict:
    """Executa SQL contra o Poupix. Role read-only."""
    if has_dangerous_keyword(sql):
        return {"error": "Comando proibido."}
    return _run(sql)

mcp.run()
```

<div class="pt-4 text-sm opacity-70">
3 elementos: <strong>FastMCP("nome")</strong> · <strong>@mcp.tool() + docstring</strong> (descrição vai pro LLM) · <strong>mcp.run()</strong>
</div>

---
layout: default
---

# Demo · o Poupix MCP, completo

<<< @/../demos/poupix-mcp-readonly/server.py {all|5-6|10-12|14|17-24|27-37|40-49|52-53}

---
layout: two-cols
---

# Tool · `describe_modules`

<<< @/../demos/poupix-mcp-readonly/tools/describe_modules.py {23-48}

::right::

# Tool · `search_docs`

<<< @/../demos/poupix-mcp-readonly/tools/search_docs.py {14-17|30-35}

<div class="pt-4 text-sm opacity-70">
<code>query</code> tem proteções extras — ver código.
</div>

---
layout: center
class: text-center
---

# Demo · ao vivo

<div class="pt-8 text-xl">
Vamos abrir o Claude Desktop e fazer 3 perguntas pro Poupix MCP.
</div>

<div class="pt-6 grid grid-cols-3 gap-4 text-sm">

<div class="border border-gray-700 rounded p-3">

**1.** "Quais módulos existem no Poupix?"

</div>

<div class="border border-gray-700 rounded p-3">

**2.** "Quem são os 5 actors com mais transações?"

</div>

<div class="border border-gray-700 rounded p-3">

**3.** "O que é uma SubTransaction?"

</div>

</div>

<div class="pt-8 opacity-70">
Observem o Claude <strong>encadeando</strong> as tools: <code>search_docs</code> → <code>describe_modules</code> → <code>query</code>.
</div>

<!--
DEMO AO VIVO. Se falhar, screenshots em assets/.
Tempo: até 8min. Pode estourar — combinado.
-->

---
layout: default
---

# Segurança · no banco, não na app

<div class="grid grid-cols-2 gap-6 pt-4">

<div>

## ❌ Não confie na app

```python
@mcp.tool()
def query(sql: str):
    if "DELETE" in sql.upper():
        return {"error": "..."}
    return execute(sql)
```

LLM pode contornar (concatenação, comentários, encoding).

</div>

<div>

## ✓ Confie no banco

```sql
CREATE ROLE mcp_readonly LOGIN ...;
GRANT USAGE ON SCHEMA public TO mcp_readonly;
GRANT SELECT ON ALL TABLES IN SCHEMA public TO mcp_readonly;
```

Mesmo que o LLM mande DELETE, o banco recusa.

</div>

</div>

<div class="pt-8 text-center text-xl">
<strong>Defesa em profundidade:</strong> as duas camadas, sempre.
</div>

<div class="pt-2 text-center opacity-70 text-sm">
Mesma arquitetura no Sítio Barreiras: role read-only no Postgres + tools modulares.
</div>

<!-- BLOCO 6 · Demo · análise de inspeção (12min) -->

---
layout: section
---

# 5 · Pipeline com IA

Demo · análise de inspeções (caso C).

---
layout: center
---

# Recap do caso C

<div class="pt-4 text-lg text-center">
80 formulários de inspeção. Texto livre. Hoje, leitura manual.
</div>

<div class="pt-8 text-center">
<strong>Pergunta:</strong> que padrões aparecem mais? Quais não-conformidades repetem?
</div>

---
layout: default
---

# Arquitetura

<div class="pt-6 flex justify-center">

<div class="space-y-3 text-center">

<div class="border border-gray-700 px-6 py-2 rounded">**Ingest** · CSV → lista de Inspecao</div>

<div class="text-2xl opacity-50">↓</div>

<div class="border border-gray-700 px-6 py-2 rounded">**Embed** · OpenAI text-embedding-3-small</div>

<div class="text-2xl opacity-50">↓</div>

<div class="border border-gray-700 px-6 py-2 rounded">**Cluster** · KMeans (k via silhouette)</div>

<div class="text-2xl opacity-50">↓</div>

<div class="border border-gray-700 px-6 py-2 rounded">**Summarize** · gpt-4o-mini gera título + resumo por cluster</div>

<div class="text-2xl opacity-50">↓</div>

<div class="border border-gray-700 px-6 py-2 rounded">**Relatório markdown**</div>

</div>

</div>

<div class="pt-6 text-center text-sm opacity-70">
O LLM é uma <strong>peça</strong> do pipeline. Não é o pipeline inteiro.
</div>

---
layout: default
---

# Walk-through · `pipeline_runner.py`

<<< @/../demos/inspecao-pipeline/pipeline_runner.py {all|1-9|11-27|28-46}

---
layout: center
class: text-center
---

# Demo · ao vivo

<div class="pt-4 text-xl">
<code>python pipeline.py</code>
</div>

<div class="pt-8 opacity-70">
Espera-se relatório com 4–6 clusters (refrigeração, calibre, ferida, etiquetagem...).
<br>Cada cluster com título, resumo, exemplos.
</div>

<!--
DEMO. Rodar do terminal compartilhado. Mostrar tempo de execução (deve ficar abaixo de 1min).
Se falhar: usar a saída salva em assets/inspecao-pipeline-output.md (a gerar antes da apresentação real).
-->

<!-- BLOCO 7 · Armadilhas + critério de escopo (5min) -->

---
layout: section
---

# 6 · Armadilhas e critério

---
layout: default
---

# 5 armadilhas que vão pegar você

<div class="grid grid-cols-2 gap-4 pt-4 text-sm">

<div class="border border-red-500 rounded p-3">

### 🚩 Hallucination
LLM inventa nomes, IDs, números. Sempre tenha validação a jusante.

</div>

<div class="border border-red-500 rounded p-3">

### 🚩 Custo descontrolado
Loop infinito, contexto crescente, modelo errado. Monitore tokens **desde dia 1**.

</div>

<div class="border border-red-500 rounded p-3">

### 🚩 Falta de eval
Você não sabe se ficou melhor sem medir. Eval set + métricas **antes** de subir pra produção.

</div>

<div class="border border-red-500 rounded p-3">

### 🚩 Drift
Modelos mudam (versão nova, deprecation). Pin versão, re-eval periódico.

</div>

<div class="border border-red-500 rounded p-3 col-span-2">

### 🚩 Vazamento de PII
Dado sensível foi parar no prompt, no log, na resposta. Sanitize antes; nunca registre prompts em produção sem máscara.

</div>

</div>

---
layout: default
---

# "Bota IA pra X" — sua checklist

Quando o chefe propuser, **antes de responder**, percorra mentalmente:

<div class="pt-4 space-y-3">

<v-clicks>

- [ ] É um problema de gerar ou de decidir? (família correta)
- [ ] Já tem solução sem IA? (custo de oportunidade)
- [ ] Qual o custo de erro? (define guard-rails)
- [ ] Que dados ela precisa acessar? (define RAG, MCP, tools)
- [ ] Como vou medir se funciona? (define eval)
- [ ] Quanto vai custar/mês? (define modelo + arquitetura)
- [ ] Quem revisa as respostas? (define humano-in-the-loop)

</v-clicks>

</div>

<v-click>

<div class="pt-6 text-center opacity-70">
Não precisa responder TUDO antes de começar. Mas tem que <strong>saber a pergunta</strong>.
</div>

</v-click>

<!-- BLOCO 8 · Fechamento + Q&A (resto) -->

---
layout: section
---

# 7 · Pra fechar

---
layout: center
---

# O que vocês levam pra casa

<div class="space-y-5 pt-4">

<v-clicks>

<div class="flex items-start gap-3">
<ph-check-circle class="text-2xl sbs-icon flex-shrink-0 mt-1" />
<div>

**Padrões de integração** — espectro de 6: prompt, few-shot, function calling, tool use, RAG, agents, MCP.

</div>
</div>

<div class="flex items-start gap-3">
<ph-check-circle class="text-2xl sbs-icon flex-shrink-0 mt-1" />
<div>

**MCP é o padrão da indústria** — escolham MCP completo quando o caso for de produção.

</div>
</div>

<div class="flex items-start gap-3">
<ph-check-circle class="text-2xl sbs-icon flex-shrink-0 mt-1" />
<div>

**Segurança no banco, não na app** — role read-only, defesa em profundidade.

</div>
</div>

<div class="flex items-start gap-3">
<ph-check-circle class="text-2xl sbs-icon flex-shrink-0 mt-1" />
<div>

**IA é peça** — pipeline com IA, agente com IA, MCP com IA. IA não é o sistema inteiro.

</div>
</div>

<div class="flex items-start gap-3">
<ph-check-circle class="text-2xl sbs-icon flex-shrink-0 mt-1" />
<div>

**Eval é não-negociável** — mede ou tá no escuro.

</div>
</div>

</v-clicks>

</div>

---
layout: center
class: text-center
---

# Repositório

<div class="pt-6 text-lg">
<code>github.com/...</code>
</div>

<div class="pt-8 text-sm opacity-70">
Slides, demos, snapshot do Poupix MCP, playbook, referências.
</div>

<div class="pt-8 text-sm">
Issues e PRs bem-vindos. Especialmente pra adicionar casos novos do Sítio Barreiras.
</div>

---
layout: center
class: text-center
---

# Perguntas?

<div class="pt-12 opacity-70">
E se sobrar tempo: vamos abrir o Claude Desktop e brincar.
</div>
