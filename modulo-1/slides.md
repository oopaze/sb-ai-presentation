---
theme: seriph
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
---

# IA na Prática

Módulo 1 · Núcleo de Gestão

<div class="pt-8 opacity-70">
Sítio Barreiras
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

## IA tradicional

- Treinada pra **uma tarefa específica**
- Vê foto → reconhece rosto
- Vê histórico → recomenda filme
- Vê padrão → detecta fraude

**Está em produção há décadas.**

::right::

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

### Anos 70–80

**Sistemas especialistas**

Regras "se isso, então aquilo" escritas à mão.

</div>

<div>

### Anos 90–2000

**ML clássico**

Computador aprende padrões a partir de dados.

</div>

<div>

### 2010s

**Deep learning**

Redes neurais grandes — visão, voz, tradução.

</div>

<div>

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
