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

<!-- BLOCO 2 · Anatomia de uma chamada LLM (5min) -->

---
layout: section
---

# 1 · Anatomia de uma chamada LLM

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

<!-- BLOCO 3 · Padrões de integração (12min) -->

---
layout: section
---

# 2 · Padrões de integração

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
