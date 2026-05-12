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
