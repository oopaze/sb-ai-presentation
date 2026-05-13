# Módulo 1 · Roteiro de fala

> Cada bloco tem tempo-alvo e pontos-chave. Use como apoio, não como script literal.

---

## Bloco 1 · Abertura · 5min

**Tempo-alvo:** 5min (cover 1min, promessa 2min, agenda 2min)

**Vibe:** quebrar gelo, ancorar expectativa. Não é palestra acadêmica.

**Falas-chave:**
- "Hoje a gente vai falar de IA do jeito que ninguém te conta — sem virar marqueteiro, sem virar acadêmico."
- Promessa concreta: "Em 1h você vai saber o suficiente pra discutir IA de igual pra igual com qualquer um — chefe, cliente, fornecedor."
- "Os blocos 4 e 5 são o que vocês mais vão usar no dia a dia. Aguentem firme até lá."

**Cronometragem (mentalmente):**
- 0:00 — 0:01 → cover, cumprimento
- 0:01 — 0:03 → promessa (3 takeaways)
- 0:03 — 0:05 → agenda
- 0:05 → entrar no bloco 2

---

## Bloco 2 · O que é IA, do jeito honesto · 7min

**Tempo-alvo:** 7min (1min por slide + tempo extra na slide do LLM)

**Vibe:** desmistificador, sem soar acadêmico.

**Falas-chave:**
- "IA virou um guarda-chuva confuso — Netflix é IA, ChatGPT é IA. São famílias diferentes."
- Na slide do LLM: **escreva mentalmente** a frase "ele prevê a próxima palavra" no quadro. É a chave.
- "Ele erra com confiança." — repetir várias vezes, vai aparecer de novo.

**Conexões pra próximos blocos:**
- Bloco 3 vai usar essa separação (tradicional vs generativa) pra mostrar a evolução.
- Bloco 4 (os casos) vai voltar à pergunta "qual família resolve isso?"

**Cronometragem:**
- 0:05 — 0:06 → "a confusão"
- 0:06 — 0:08 → duas famílias
- 0:08 — 0:10 → o que é um LLM (slide mais denso, ir devagar)
- 0:10 — 0:11 → por que parece inteligente
- 0:11 — 0:12 → ponte pro próximo bloco

---

## Bloco 3 · História rápida · 10min

**Tempo-alvo:** 10min (2min por slide, com flexibilidade)

**Vibe:** narrativo, sem virar aula de faculdade. Citar nomes mas não explicar mecânica.

**Falas-chave:**
- "Cada era resolveu problema que a anterior não conseguia."
- Na slide dos 4 nomes do ML clássico: **não detalhar como cada um funciona**. Só citar e dar exemplo.
- "Tudo isso é IA. Quase nada é ChatGPT." — frase de ouro, pausar pra ressoar.
- Citar 2017 (paper "Attention is all you need") como marco — não precisa explicar.

**Cuidados:**
- A Produto pode se perder se eu detalhar KNN/CNN. **Não detalhar.** Pular pros exemplos.
- Devs juniors podem ficar entediados — manter ritmo.

**Cronometragem:**
- 0:12 — 0:14 → linha do tempo
- 0:14 — 0:16 → 4 nomes do ML clássico
- 0:16 — 0:18 → exemplos que já usam
- 0:18 — 0:20 → a virada / Transformer
- 0:20 — 0:22 → ponte pro bloco 4

---

## Bloco 4 · Os casos do Sítio Barreiras · 12min

**Tempo-alvo:** 12min (1min intro + 5-6min por caso)

**Vibe:** este é o coração do módulo. Tom prático, conversado.

**Estrutura repetida pra cada caso:**
1. Apresenta cenário (~1min)
2. Faz pergunta provocadora (~30s)
3. Mostra análise (~3min)
4. Tira dúvidas curtas (~1min)

**Falas-chave por caso:**

### Caso B · SBS no Claude
- "Não é treinar IA. É construir tools com escopo seguro."
- "Read-only no banco, não no app. Camada de baixo." — esse ponto vai voltar no Mod 2.
- "Quanto mais info você expõe, mais útil. E mais perigoso. Trade-off real."

### Caso C · Análise de inspeções
- "Muita coisa 'com IA' é pipeline com IA como peça."
- "O LLM não substitui o auditor. Acelera ele 10x."
- "Quem rotula é humano. IA agrupa, humano nomeia o grupo."

**Cronometragem:**
- 0:22 — 0:23 → intro
- 0:23 — 0:28 → Caso B
- 0:28 — 0:33 → Caso C
- 0:33 — 0:34 → fechar com "viram o padrão? toda proposta precisa dessas 4 perguntas"

---

## Bloco 5 · Quando IA é/não é a ferramenta certa · 13min

**Tempo-alvo:** 13min

**Vibe:** este é o entregável principal. Sou explicito: "isso aqui vocês vão usar."

**Falas-chave:**
- "Não precisam de resposta na hora. Façam as 4 perguntas. Leve a discussão pra depois."
- Citar exemplos reais da sala se aparecer ("o que o chefe pediu na reunião X é o caso Y").
- "Sinais vermelhos não são proibições. São pedidos de aprofundamento."

**No slide de não-determinismo:**
- "Você não TESTA um LLM. Você AVALIA."
- Pausa pra explicar que temperatura é o knob da "criatividade".
- "Hoje funciona, amanhã pode falhar com input parecido. Sem revisão humana, não suba pra produção."

**No slide "brilha vs não brilha":**
- Frase-mãe: "Quando 'razoavelmente certo' basta — IA. Quando 'exatamente certo' é necessário — outra ferramenta."
- Exemplo concreto pra plateia: "calcular folha de pagamento → não é IA. Resumir reunião → IA brilha."

**Cuidados:**
- Não soar arrogante. O chefe é otimista e bem-intencionado. O critério ajuda a **dialogar**, não a vetar.

**Cronometragem:**
- 0:34 — 0:35 → recap dos casos
- 0:35 — 0:38 → IA é não-determinista
- 0:38 — 0:41 → onde brilha vs onde não brilha
- 0:41 — 0:44 → as 4 perguntas
- 0:44 — 0:46 → sinais vermelhos
- 0:46 — 0:47 → convite ao playbook

---

## Bloco 6 · Usando ChatGPT no dia-a-dia · 13min

**Tempo-alvo:** 13min

**Vibe:** prático, hands-on. "Agora vocês saem com algo pra usar amanhã."

**Falas-chave:**
- "Esquece o que a empresa pode fazer. Agora é o que VOCÊ pode usar amanhã."
- Como funciona a conversa: **"Conversa = histórico. Novo chat = começar do zero."** — repetir.
- Limite de contexto: "se a conversa tá longa demais e ele tá se perdendo, abre chat novo e cola só o que importa."
- Privacidade: "free e Plus → podem ser usados pra treinar. Empresa precisa de plano Team/Enterprise OU cuidado com o que cola."
- No slide de ferramentas: "muito disso é Plus (US$ 20/mês). Vale conhecer mesmo se não usa."
- Tarefas: "regra de bolso — se é ler/escrever/reorganizar texto, ele ajuda."
- "Como pedir bem" é o slide mais importante desse bloco — pausa nele.
- "O que nunca fazer" — não soar paternalista, são limites práticos.

**Demos rápidas (mentais ou em tela se possível):**
- "Pego uma ata de reunião fictícia e peço um resumo em 3 bullets"
- "Pego uma frase técnica e peço versão pra leigos"
- "Colo uma tabela bagunçada e peço pra estruturar"

**Cronometragem:**
- 0:47 — 0:48 → intro / mudança de lente
- 0:48 — 0:51 → como uma conversa funciona
- 0:51 — 0:54 → ferramentas do ChatGPT
- 0:54 — 0:57 → tipos de tarefa
- 0:57 — 0:59 → como pedir bem
- 0:59 — 1:00 → o que nunca fazer

---

## Bloco 7 · Fechamento + Q&A · 10min

**Tempo-alvo:** 10min (3min recap, 2min convite, 5min Q&A)

**Falas-chave:**
- No recap: "se vocês só lembrarem dessas 4 coisas, missão cumprida."
- "Quem é dev, fica pro Módulo 2. Quem não é, leva o guia rápido e vamos conversar pelo Slack se aparecer dúvida."

**Q&A — perguntas prováveis e como responder:**
- "Mas a IA do nosso chefe é boa?" → "Depende. Aplique as 4 perguntas no caso específico."
- "E o ChatGPT 5? Vai mudar tudo?" → "Capacidade aumenta, princípios continuam. Continua errando com confiança."
- "Vocês usam IA na sua empresa?" → resposta honesta, exemplo concreto.

**Cronometragem:**
- 1:00 — 1:03 → recap (4 takeaways)
- 1:03 — 1:05 → convite ao Mod 2
- 1:05 — 1:10 → Q&A
