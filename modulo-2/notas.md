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

## Bloco 2 · Anatomia de uma chamada LLM · 5min

**Tempo-alvo:** 5min

**Falas-chave:**
- "Token ≠ palavra. Português tem mais tokens por palavra que inglês (custa mais)."
- Mostrar régua de custo: "1000 chamadas com 4o-mini é US$ 1. Não tem desculpa pra começar."
- "Maior pegadinha é ficar empilhando contexto sem precisar — explode custo e degrada qualidade."

**Cronometragem:**
- 0:03 — 0:04 → estrutura básica
- 0:04 — 0:06 → tokens e custos
- 0:06 — 0:08 → régua mental

---

## Bloco 3 · Padrões de integração · 12min

**Tempo-alvo:** 12min (2-3min por slide)

**Falas-chave:**
- "Esse é o espectro completo. A maioria das propostas que chegarem caem em algum desses 6."
- No slide de function calling: **repetir** "o LLM não executa nada. Vocês executam."
- No exemplo de roteirização: "quando você ouvir 'IA pra roteirizar', a resposta é 'tool use sobre OR-Tools'."

**Cronometragem:**
- 0:08 — 0:10 → espectro
- 0:10 — 0:12 → prompt + few-shot
- 0:12 — 0:14 → function calling
- 0:14 — 0:16 → RAG (curto)
- 0:16 — 0:20 → exemplo roteirização

---

## Bloco 4 · MCP — coração do módulo · 20min

**Tempo-alvo:** 20min — mas é flexível pra cima.

**Falas-chave:**
- "MCP é pra LLM o que USB foi pra periféricos. Pluga e funciona."
- No slide skill vs MCP: "skill é OK pra prototipar. MCP é OK pra ter em produção."
- Demo ao vivo: deixar Claude trabalhar. Não correr.
- Slide de segurança: "Read-only **no banco**. Não na app. **Sempre.**"

**Cronometragem:**
- 0:20 — 0:22 → o que é MCP
- 0:22 — 0:24 → skill vs MCP
- 0:24 — 0:26 → um MCP por domínio
- 0:26 — 0:28 → anatomia
- 0:28 — 0:30 → server.py walkthrough
- 0:30 — 0:32 → 2 tools walkthrough
- 0:32 — 0:38 → **DEMO AO VIVO** (6min, pode estourar)
- 0:38 — 0:40 → segurança no banco

**Plano B se a demo falhar:**
1. Mostrar screenshots em `modulo-2/assets/poupix-mcp-claude-*.png` (a capturar depois)
2. Mostrar a saída de cada tool diretamente via `psql` ou `python -c "from tools.query import query; print(query('SELECT ...'))"`
3. Última opção: vídeo curto gravado anteriormente.

---

## Bloco 5 · Demo · análise de inspeção · 12min (extensível)

**Tempo-alvo:** 12min — pode estender se a discussão render.

**Falas-chave:**
- "Esse é um exemplo de **IA como peça de software**. Não 'a IA fez tudo'."
- "K é escolhido por silhouette — não chuto. Métrica de qualidade do cluster."
- Apontar: "summarize_cluster usa gpt-4o-mini. Custo? <1 cent por execução."

**Cronometragem:**
- 0:40 — 0:42 → recap caso C
- 0:42 — 0:44 → arquitetura
- 0:44 — 0:48 → walk-through
- 0:48 — 0:52 → demo ao vivo (4min)

**Plano B:** abrir `modulo-2/assets/inspecao-pipeline-output.md` gerado previamente.

---

## Bloco 6 · Armadilhas + escopo · 5min

**Tempo-alvo:** 5min

**Falas-chave:**
- "Eval é a coisa mais pulada e mais importante. Sem eval, vocês estão no escuro."
- Na checklist: "leve isso pro chefe e responda junto. Não tem que ter resposta pra tudo — tem que ter a **pergunta**."

**Cronometragem:**
- 0:52 — 0:55 → armadilhas
- 0:55 — 0:57 → checklist

---

## Bloco 7 · Fechamento + Q&A · resto

**Tempo-alvo:** 3–5min (final aberto pra perguntas)

**Vibe:** fechamento elegante. Recap dos grandes temas. Abertura pra Q&A ao vivo.

**Falas-chave:**
- "Quem quiser contribuir caso novo, abre PR no repo."
- "Se sobrar tempo, abrimos o Claude e vocês perguntam o que quiserem ao Poupix."

**Cronometragem:**
- 0:57 — 0:60 → recap ("o que vocês levam pra casa")
- 0:60 — 0:62 → repo
- 0:62+ → Q&A aberta
