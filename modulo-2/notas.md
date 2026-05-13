# Módulo 2 · Roteiro de fala

> Audiência: devs juniors + tech lead. Tom: pragmático, técnico, sem reverência ao tema.

---

## Bloco 1 · Recap + ponte · 3min

**Tempo-alvo:** 3min

**Vibe:** rápido, sem perder tempo. Os devs estavam no Mod 1.

**Falas-chave:**
- "Recap rápido. Quem não estava no Mod 1, dá uma olhada na pasta `modulo-1/`."
- "Hoje a gente desce no código. Tudo que vocês ouviram lá vira concreto."

**Cronometragem:**
- 0:00 — 0:02 → recap visual (4 takeaways)
- 0:02 — 0:03 → entrar no bloco 2

---

## Bloco 2 · Os casos do Sítio Barreiras · 10min

**Tempo-alvo:** 10min (1min intro + 4-5min por caso)

**Vibe:** apresentação dos cenários que vão amarrar Padrões / MCP / Demo. Tom prático.

**Estrutura repetida pra cada caso:**
1. Apresenta cenário (~1min)
2. Faz pergunta provocadora (~30s)
3. Mostra análise honesta (~3min)

**Falas-chave por caso:**

### Caso B · SBS no Claude
- "Não é treinar IA. É construir tools com escopo seguro."
- "Read-only **no banco**, não no app. Camada de baixo." — esse ponto volta no Bloco MCP.
- "Quanto mais info você expõe, mais útil. E mais perigoso. Trade-off real."

### Caso C · Análise de inspeções
- "Muita coisa 'com IA' é pipeline com IA como peça."
- "O LLM não substitui o auditor. Acelera ele 10x."
- "Quem rotula é humano. IA agrupa, humano nomeia o grupo."

**Cronometragem:**
- 0:03 — 0:04 → section + 4 perguntas
- 0:04 — 0:08 → Caso B (cenário + análise)
- 0:08 — 0:13 → Caso C (cenário + análise)

---

## Bloco 3 · Anatomia de uma chamada LLM · 5min

**Tempo-alvo:** 5min

**Falas-chave:**
- "Token ≠ palavra. Português tem mais tokens por palavra que inglês (custa mais)."
- Mostrar régua de custo: "1000 chamadas com 4o-mini é US$ 1. Não tem desculpa pra começar."
- "Maior pegadinha é ficar empilhando contexto sem precisar — explode custo e degrada qualidade."

**Cronometragem:**
- 0:13 — 0:14 → estrutura básica
- 0:14 — 0:16 → tokens e custos
- 0:16 — 0:18 → régua mental

---

## Bloco 4 · Padrões de integração · 12min

**Tempo-alvo:** 12min (2-3min por slide)

**Falas-chave:**
- "Esse é o espectro completo. A maioria das propostas que chegarem caem em algum desses 6."
- No slide de function calling: **repetir** "o LLM não executa nada. Vocês executam."
- No exemplo de roteirização: "quando você ouvir 'IA pra roteirizar', a resposta é 'tool use sobre OR-Tools'."

**Cronometragem:**
- 0:18 — 0:20 → espectro
- 0:20 — 0:22 → prompt + few-shot
- 0:22 — 0:24 → function calling
- 0:24 — 0:26 → RAG (curto)
- 0:26 — 0:30 → exemplo roteirização

---

## Bloco 5 · MCP — coração do módulo · 20min

**Tempo-alvo:** 20min — mas é flexível pra cima.

**Falas-chave:**
- "MCP é pra LLM o que USB foi pra periféricos. Pluga e funciona."
- No slide skill vs MCP: "skill é OK pra prototipar. MCP é OK pra ter em produção."
- Demo ao vivo: deixar Claude trabalhar. Não correr.
- Slide de segurança: "Read-only **no banco**. Não na app. **Sempre.**"

**Cronometragem:**
- 0:30 — 0:32 → o que é MCP
- 0:32 — 0:34 → skill vs MCP
- 0:34 — 0:36 → um MCP por domínio
- 0:36 — 0:38 → anatomia
- 0:38 — 0:40 → server.py walkthrough
- 0:40 — 0:42 → 2 tools walkthrough
- 0:42 — 0:48 → **DEMO AO VIVO** (6min, pode estourar)
- 0:48 — 0:50 → segurança no banco

**Plano B se a demo falhar:**
1. Mostrar screenshots em `modulo-2/assets/poupix-mcp-claude-*.png` (a capturar depois)
2. Mostrar a saída de cada tool diretamente via `psql` ou `python -c "from tools.query import query; print(query('SELECT ...'))"`
3. Última opção: vídeo curto gravado anteriormente.

---

## Bloco 6 · Demo · análise de inspeção · 12min (extensível)

**Tempo-alvo:** 12min — pode estender se a discussão render.

**Falas-chave:**
- "Esse é um exemplo de **IA como peça de software**. Não 'a IA fez tudo'."
- "K é escolhido por silhouette — não chuto. Métrica de qualidade do cluster."
- Apontar: "summarize_cluster usa gpt-4o-mini. Custo? <1 cent por execução."

**Cronometragem:**
- 0:50 — 0:52 → recap caso C
- 0:52 — 0:54 → arquitetura
- 0:54 — 0:58 → walk-through
- 0:58 — 1:02 → demo ao vivo (4min)

**Plano B:** abrir `modulo-2/assets/inspecao-pipeline-output.md` gerado previamente.

---

## Bloco 7 · Armadilhas + escopo · 5min

**Tempo-alvo:** 5min

**Falas-chave:**
- "Eval é a coisa mais pulada e mais importante. Sem eval, vocês estão no escuro."
- Na checklist: "leve isso pro chefe e responda junto. Não tem que ter resposta pra tudo — tem que ter a **pergunta**."

**Cronometragem:**
- 1:02 — 1:05 → armadilhas
- 1:05 — 1:07 → checklist

---

## Bloco 8 · Fechamento + Q&A · resto

**Tempo-alvo:** 3–5min (final aberto pra perguntas)

**Vibe:** fechamento elegante. Recap dos grandes temas. Abertura pra Q&A ao vivo.

**Falas-chave:**
- "Quem quiser contribuir caso novo, abre PR no repo."
- "Se sobrar tempo, abrimos o Claude e vocês perguntam o que quiserem ao Poupix."

**Cronometragem:**
- 1:07 — 1:10 → recap ("o que vocês levam pra casa")
- 1:10 — 1:12 → repo
- 1:12+ → Q&A aberta
