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
