---
theme: seriph
colorSchema: light
title: "IA na Prática — Módulo 1"
info: |
  Módulo 1 — Núcleo de Gestão
  Sítio Barreiras · Apresentação interna sobre IA
class: text-center
highlighter: shiki
lineNumbers: false
drawings:
  persist: false
transition: slide-left
mdc: true
layout: cover
background: ./assets/hero-cover.jpg
---

<div class="absolute inset-0 bg-gradient-to-b from-white/70 via-white/40 to-white/90"></div>

<div class="relative">

<div class="flex justify-center gap-3 text-3xl pb-4" style="color: var(--sbs-green-800)">
  <ph-leaf />
  <ph-leaf />
  <ph-leaf />
</div>

# IA na Prática

Módulo 1 · Núcleo de Gestão

<div class="pt-8">
  <span class="sbs-chip">Sítio Barreiras</span>
</div>

</div>

<!--
Speaker: dar 5s pra plateia chegar. Cumprimentar.
"Hoje a gente vai falar de IA do jeito que ninguém te conta — sem virar marqueteiro, sem virar acadêmico."
-->

<!-- BLOCO 1 · Abertura (5min) -->

---
layout: center
class: text-center
---

# Promessa de hoje

Em 1 hora você vai sair sabendo:

<v-clicks>

- **O que é IA, do jeito honesto** — sem mágica, sem hype
- **Como decidir** se vale a pena usar IA num problema específico
- **Como conversar** sobre IA com qualquer um — chefe, cliente, dev

</v-clicks>

<!--
Falar olhando pra plateia. Tom: "isso aqui não é palestra acadêmica, é prática."
Citar: "vocês vão sair daqui com mais argumentos que muita gente que se vende como especialista."
-->

---
layout: default
---

# O que vamos ver

<div class="grid grid-cols-2 gap-4 pt-4">

<div>

**1.** O que é IA, do jeito honesto
**2.** História rápida — de KNN a LLMs
**3.** Os 3 casos do Sítio Barreiras

</div>

<div>

**4.** Quando IA é (e não é) a ferramenta certa
**5.** Recapitulando + perguntas

</div>

</div>

<div class="pt-8 opacity-60">
Demo técnica e fundo de arquitetura ficam pro Módulo 2 — só engenharia.
</div>

<!--
Mencionar: "os blocos 4 e 5 são o que vocês mais vão usar no dia a dia."
-->

<!-- BLOCO 2 · O que é IA, do jeito honesto (7min) -->

---
layout: section
---

# 1 · O que é IA, do jeito honesto

---
layout: center
---

# A confusão começa no nome

**"IA"** virou guarda-chuva pra coisas muito diferentes:

<v-clicks>

- A foto do celular que reconhece seu rosto
- O Netflix que recomenda série
- O antifraude do banco
- O ChatGPT que escreve email
- O carro que faz parking sozinho

</v-clicks>

<v-click>

<div class="pt-8 text-xl">
São todas IA — mas <strong>nem todas são a mesma coisa</strong>.
</div>

</v-click>

---
layout: two-cols
---

# Duas famílias grandes

<div class="text-5xl pb-2 sbs-icon"><ph-database /></div>

## IA tradicional

- Treinada pra **uma tarefa específica**
- Vê foto → reconhece rosto
- Vê histórico → recomenda filme
- Vê padrão → detecta fraude

**Está em produção há décadas.**

::right::

<div class="text-5xl pb-2 sbs-icon"><ph-sparkle /></div>

## IA generativa (LLMs)

- Treinada pra **gerar texto, código, imagem**
- Conversa, escreve, resume, traduz
- Cria conteúdo novo

**É o ChatGPT, Claude, Gemini, Copilot.**

<div class="pt-8 opacity-70">
São tecnologias diferentes. Resolvem problemas diferentes. Custam diferente.
</div>

<!--
Esse slide é a ÂNCORA do critério que vamos construir nos próximos blocos.
"Sempre que alguém disser 'vamos usar IA', a primeira pergunta é: qual família?"
-->

---
layout: default
---

# O que é um LLM, sem matemática

<div class="grid grid-cols-2 gap-8 pt-4">

<div>

**1. Ele prevê a próxima palavra**

Dado o texto "O sol é amarelo e o céu é...", ele calcula qual palavra é mais provável vir a seguir.

**2. Ele aprendeu lendo a internet inteira**

Bilhões de páginas, livros, código. Memorizou padrões — não fatos.

</div>

<div>

**3. "Mais provável" não é "verdade"**

Se a internet diz muita bobagem sobre algo, ele vai repetir bobagem com confiança.

**4. Cada resposta começa do zero**

Sem memória entre conversas (a menos que você dê contexto manualmente).

</div>

</div>

<!--
Aqui é onde a Produto e a gerente devem fazer a conexão.
Repetir: "ele prevê palavra. Por isso ele inventa coisas plausíveis quando não sabe. Isso é alucinação."
-->

---
layout: center
class: text-center
---

# Por que ele parece tão inteligente?

<v-clicks>

- **Generalização aparente** — viu tanto texto que parece raciocinar
- **Fluência** — escreve melhor que muita gente, mas isso ≠ estar certo
- **Resposta em tempo real** — passa a sensação de "ele entendeu"

</v-clicks>

<v-click>

<div class="pt-8 text-xl text-red-400">
A consequência: <strong>ele erra com confiança</strong>.
</div>

<div class="pt-2 opacity-70">
A gente chama de <strong>alucinação</strong>. Vamos falar mais sobre isso no bloco 4.
</div>

</v-click>

<!--
Plantar a semente: "ele erra com confiança" — vai ser citado várias vezes nos blocos seguintes.
-->

<!-- BLOCO 3 · História rápida — de KNN a LLMs (10min) -->

---
layout: section
---

# 2 · História rápida

De KNN a LLMs

---
layout: default
---

# Linha do tempo grosseira

<div class="grid grid-cols-4 gap-4 pt-8 text-center">

<div>

<div class="text-4xl sbs-icon pb-1"><ph-gear /></div>

### Anos 70–80

**Sistemas especialistas**

Regras "se isso, então aquilo" escritas à mão.

</div>

<div>

<div class="text-4xl sbs-icon pb-1"><ph-chart-line-up /></div>

### Anos 90–2000

**ML clássico**

Computador aprende padrões a partir de dados.

</div>

<div>

<div class="text-4xl sbs-icon pb-1"><ph-brain /></div>

### 2010s

**Deep learning**

Redes neurais grandes — visão, voz, tradução.

</div>

<div>

<div class="text-4xl sbs-icon pb-1"><ph-sparkle /></div>

### 2020s

**LLMs**

Um modelo, várias capacidades.

</div>

</div>

<div class="pt-12 opacity-70 text-center">
Cada era resolveu problemas que a anterior não conseguia.
</div>

---
layout: default
---

# A era do ML clássico — 4 nomes pra guardar

<div class="grid grid-cols-2 gap-6 pt-4 text-sm">

<div class="border border-gray-700 p-4 rounded">

### Regressão

Prever número (preço, demanda, peso) a partir de variáveis.

*"Quanto eu vou vender no próximo trimestre?"*

</div>

<div class="border border-gray-700 p-4 rounded">

### KNN

Classificar olhando os vizinhos mais parecidos.

*"Esse cliente se parece mais com 'fiel' ou 'inadimplente'?"*

</div>

<div class="border border-gray-700 p-4 rounded">

### Árvore de decisão

Sequência de perguntas até chegar a uma conclusão.

*"Aprovar crédito? Idade > X? Renda > Y? Histórico…"*

</div>

<div class="border border-gray-700 p-4 rounded">

### Redes neurais (CNN, RNN)

Reconhecer padrões em imagem (CNN) ou sequência (RNN).

*Reconhecer rosto, ler placa, transcrever áudio.*

</div>

</div>

<div class="pt-6 opacity-70 text-center text-sm">
Cada um treinado pra <strong>UMA</strong> coisa. Mudou o problema → treina de novo.
</div>

---
layout: default
---

# Exemplos que você usa há anos

<div class="grid grid-cols-2 gap-6 pt-4">

<div>

**iFood** — match entregador ↔ cliente
*(ML, não LLM)*

**Netflix / Spotify** — recomendação
*(ML, não LLM)*

**Banco** — antifraude
*(ML, não LLM)*

</div>

<div>

**Google Maps** — rota ótima
*(otimização + ML, não LLM)*

**Google Tradutor antigo** — ML estatístico
**Google Tradutor hoje** — Transformer 👈

</div>

</div>

<div class="pt-8 text-center text-xl">
<strong>Tudo isso é IA. Quase nada é ChatGPT.</strong>
</div>

<!--
Esse slide é IMPORTANTE pra desfazer a confusão "IA = ChatGPT".
Citar especificamente: "vocês usam IA todo dia há anos sem perceber."
-->

---
layout: center
---

# A virada — 2017

## Transformers e LLMs

<div class="pt-4 grid grid-cols-2 gap-8">

<div>

**Antes:**
- Um modelo, uma tarefa
- Treina com dataset específico
- Não generaliza

</div>

<div>

**Depois:**
- Um modelo, **várias** capacidades
- Treina com texto da internet inteira
- Generaliza com "few-shot" — basta dar exemplos

</div>

</div>

<div class="pt-8 text-center opacity-70">
ChatGPT, Claude, Gemini, Copilot — todos descendentes do Transformer.
</div>

---
layout: center
class: text-center
---

# Por que isso importa pro Sítio Barreiras

<v-clicks>

- Algumas coisas que vocês precisam **já tinham solução** com ML clássico
- Outras coisas só agora ficaram viáveis com LLMs
- Algumas **continuam sem solução boa**, e IA não vai resolver

</v-clicks>

<v-click>

<div class="pt-12 text-xl">
A pergunta certa: <strong>qual ferramenta pra qual problema?</strong>
</div>

<div class="pt-2 opacity-70">
Vamos ver isso nos 3 casos.
</div>

</v-click>

<!--
Ponte clara pro bloco 4. Já antecipa o critério.
-->

<!-- BLOCO 4 · Os 3 casos do Sítio Barreiras (18min) -->

---
layout: section
---

# 3 · Os 3 casos do Sítio Barreiras

3 problemas reais. 3 análises.

---
layout: center
class: text-center
---

# Pra cada caso vamos fazer 4 perguntas

<div class="pt-8 text-left max-w-md mx-auto">

1. Qual é o problema?
2. Qual família de IA resolve?
3. O que **não** é IA generativa aqui?
4. Onde ainda precisa de humano?

</div>

<!--
Esse é o esqueleto do bloco. Repetir pros 3 casos.
Audiência vai pegar o ritmo e começar a fazer essas perguntas sozinha.
-->

---
layout: image-right
image: ./assets/caso-a-truck.jpg
---

<div class="text-5xl sbs-icon pb-2"><ph-truck /></div>

# Caso A · Roteirização de entregas

**Cenário:** o Sítio Barreiras entrega para 15 supermercados por dia. Janelas de recebimento de cada loja, restrição de jornada do motorista, combustível, prioridade de pedidos refrigerados. Hoje, alguém faz isso na mão.

<div class="pt-6">

**Pergunta natural:** *"E se a IA fizesse esse roteiro pra gente?"*

</div>

<v-click>

<div class="pt-4 text-xl">
👋 Pare. <strong>Qual família de IA?</strong>
</div>

</v-click>

---
layout: default
---

# Caso A · A análise honesta

<div class="grid grid-cols-2 gap-6 pt-4">

<div>

**Família que resolve:** otimização clássica — *Vehicle Routing Problem (VRP)*.

Existe há décadas. Tem bibliotecas open-source maduras (OR-Tools, etc.). **Não é LLM.**

**LLM entra como copiloto:**
- "Adiciona a rota X com prioridade alta"
- "Por que essa rota não passou no Y?"

Interface conversacional sobre um motor clássico.

</div>

<div>

**O que precisa de humano:**
- Validar restrições novas que aparecem (motorista doente, cliente cancelou)
- Decidir trade-offs (entregar todos no prazo OU economizar combustível?)
- Lidar com exceções

**Lição:** quando alguém disser "vamos usar IA pra roteirizar", a resposta certa é "vamos usar **otimização** pra roteirizar, com IA como interface."

</div>

</div>

<!--
Esse é o caso que mais arma o time pra discutir com o chefe.
Repetir: "IA generativa não resolve problema combinatório. Otimização resolve."
-->

---
layout: image-right
image: ./assets/caso-b-dashboard.jpg
---

<div class="text-5xl sbs-icon pb-2"><ph-chat-circle-text /></div>

# Caso B · "SBS no Claude"

**Cenário:** as informações do sistema estão espalhadas. Pra responder "quantos pedidos vencem essa semana?", alguém precisa abrir várias telas, exportar planilhas, etc. Toda hora alguém pergunta pro time o que daria pra ver no próprio sistema.

<div class="pt-6">

**Pergunta natural:** *"E se eu pudesse perguntar isso direto no Claude / ChatGPT?"*

</div>

<v-click>

<div class="pt-4 text-xl">
👋 Pare. <strong>Como ele teria acesso?</strong>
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
- Definido no banco, não no aplicativo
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
A demo técnica disso fica pro Módulo 2.
</div>

---
layout: image-right
image: ./assets/caso-c-fruits.jpg
---

<div class="text-5xl sbs-icon pb-2"><ph-clipboard-text /></div>

# Caso C · Análise de inspeções

**Cenário:** todo lote tem inspeção de qualidade. Os formulários têm campos estruturados (notas 0–10) e **texto livre** ("ferida na casca", "calibre irregular", "embarque atrasou"). Alguém precisa ler isso tudo pra achar padrões — hoje é manual e demora.

<div class="pt-6">

**Pergunta natural:** *"E se a IA agrupasse os comentários por tema pra ver o que mais aparece?"*

</div>

<v-click>

<div class="pt-4 text-xl">
👋 Pare. <strong>É um problema de gerar texto, ou de organizar texto?</strong>
</div>

</v-click>

---
layout: default
---

# Caso C · A análise honesta

<div class="grid grid-cols-2 gap-6 pt-4">

<div>

**Família que resolve:** pipeline com LLM — embedding + clustering + resumo.

- **Embedding**: converte cada texto em uma "coordenada" matemática
- **Clustering**: agrupa textos próximos (mesmo tema)
- **LLM**: lê o cluster e resume

Não é "perguntar pro ChatGPT" — é **um pipeline de software**.

</div>

<div>

**O que precisa de humano:**
- Rotular categorias finais (o LLM sugere, humano valida)
- Decidir o que fazer com cada padrão encontrado
- Re-treinar/re-rodar quando padrões mudarem

**Lição:** muita coisa "com IA" é na verdade pipeline. O LLM é uma peça, não o sistema inteiro.

</div>

</div>

<!-- BLOCO 5 · Quando IA é/não é a ferramenta certa (10min) -->

---
layout: section
---

# 4 · Quando IA é (e não é) a ferramenta certa

O critério prático.

---
layout: center
---

# Vocês viram o padrão?

<v-clicks>

- Em cada caso, fizemos as **mesmas 4 perguntas**
- Em cada caso, a resposta **mudou de família**
- Em alguns casos, IA generativa **não era a melhor opção**

</v-clicks>

<v-click>

<div class="pt-12 text-xl text-center">
Esse é o critério que vocês podem aplicar em qualquer proposta.
</div>

</v-click>

---
layout: default
---

# As 4 perguntas-chave

<div class="space-y-6 pt-4">

<div>

### 1. O problema é **gerar texto/código** ou **decidir/otimizar/classificar**?

*Gerar → LLM serve. Decidir → talvez ML clássico ou otimização.*

</div>

<div>

### 2. O custo de erro é alto?

*Se sim — IA generativa precisa de revisão humana. Pode ainda valer a pena, mas com guard-rails.*

</div>

<div>

### 3. A solução já existe sem IA?

*Frequentemente sim — sistema de busca, planilha, regra de negócio. Comparar antes de assumir IA.*

</div>

<div>

### 4. O que ela vai precisar **saber** pra resolver?

*Se precisa de dados específicos seus → IA "pura" não basta. Vai precisar de RAG, MCP, ou pipeline.*

</div>

</div>

<!--
Pausa LONGA nesse slide. Esse é o entregável principal.
Cada um na sala vai querer fotografar.
-->

---
layout: default
---

# Sinais vermelhos

<div class="grid grid-cols-2 gap-4 pt-4">

<div class="border border-red-500 rounded p-3">

<ph-warning-octagon class="text-2xl text-red-600 inline align-middle" />
**"A IA vai aprender sozinha o nosso negócio"**

*Não vai. Ela precisa que vocês ensinem.*

</div>

<div class="border border-red-500 rounded p-3">

<ph-warning-octagon class="text-2xl text-red-600 inline align-middle" />
**"Vamos botar IA pra ler tudo do sistema"**

*Sem escopo definido, é problema, não solução.*

</div>

<div class="border border-red-500 rounded p-3">

<ph-warning-octagon class="text-2xl text-red-600 inline align-middle" />
**"O ChatGPT já faz isso"**

*Faz num exemplo. Em produção é outra história.*

</div>

<div class="border border-red-500 rounded p-3">

<ph-warning-octagon class="text-2xl text-red-600 inline align-middle" />
**"IA vai substituir a equipe que faz X"**

*Quase nunca. Costuma acelerar, não substituir.*

</div>

</div>

<div class="pt-6 text-center opacity-70">
Quando ouvir essas frases — façam as 4 perguntas.
</div>

---
layout: center
class: text-center
---

# Tem um guia rápido no repositório

<div class="pt-4 text-xl">
<code>playbook/guia-rapido-de-avaliacao.md</code>
</div>

<div class="pt-4 opacity-70">
1 página. As 4 perguntas, os sinais vermelhos, exemplos.
</div>

<div class="pt-12 text-xl">
Usem como apoio quando alguém propuser IA.
</div>

<!--
Aqui é onde a Produto/gerente devem se sentir armadas.
"Vocês não precisam dar resposta na hora. Façam as perguntas, levem a discussão pra outro momento."
-->

<!-- BLOCO 6 · Fechamento + Q&A (10min) -->

---
layout: section
---

# 5 · Recapitulando

---
layout: default
---

# O que vocês levam pra casa

<div class="space-y-5 pt-4">

<v-clicks>

<div class="flex items-start gap-3">
<ph-check-circle class="text-2xl sbs-icon flex-shrink-0 mt-1" />
<div>

**1.** IA não é uma coisa só. Tem famílias diferentes pra problemas diferentes.

</div>
</div>

<div class="flex items-start gap-3">
<ph-check-circle class="text-2xl sbs-icon flex-shrink-0 mt-1" />
<div>

**2.** LLM prevê próxima palavra. Erra com confiança. Precisa de contexto e revisão.

</div>
</div>

<div class="flex items-start gap-3">
<ph-check-circle class="text-2xl sbs-icon flex-shrink-0 mt-1" />
<div>

**3.** As 4 perguntas: que tipo de problema · custo do erro · alternativa sem IA · o que ela precisa saber.

</div>
</div>

<div class="flex items-start gap-3">
<ph-check-circle class="text-2xl sbs-icon flex-shrink-0 mt-1" />
<div>

**4.** Sinais vermelhos: "aprende sozinho", "ChatGPT já faz", "vai substituir o time".

</div>
</div>

</v-clicks>

</div>

---
layout: center
class: text-center
---

# Módulo 2 — só pros devs

<div class="pt-4 opacity-70">
Daqui pra frente: como construir essas coisas de verdade.
</div>

<div class="pt-8 grid grid-cols-3 gap-6 max-w-2xl mx-auto text-sm">

<div class="border border-gray-700 rounded p-3">

**Padrões de integração**

prompt, function calling, RAG, agents, MCP

</div>

<div class="border border-gray-700 rounded p-3">

**MCP na prática**

modularização de tools, segurança no banco

</div>

<div class="border border-gray-700 rounded p-3">

**Demo ao vivo**

Pipeline de inspeções + SBS no Claude

</div>

</div>

---
layout: center
class: text-center
---

# Perguntas?

<div class="pt-12 opacity-70">
E se sobrar tempo: voltem nas slides com dúvidas específicas.
</div>
