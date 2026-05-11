# Plano 1 — Módulo 1 (Núcleo de Gestão) Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Construir o entregável da Apresentação 1 (1h, núcleo de gestão): repositório Slidev funcional, deck completo do Módulo 1, notas de fala cronometradas, minissistema SBS fictício, playbook de avaliação e referências.

**Architecture:** Slidev (Vue-based, markdown-driven) na raiz do projeto. Cada módulo vive numa pasta com `slides.md` + `notas.md` + `assets/`. Documentos auxiliares (`minissistema/`, `playbook/`, `referencias.md`) na raiz. Conteúdo em português; tom estratégico-desmistificador (chefe ausente, foco é dar vocabulário e critério ao time).

**Tech Stack:** Slidev 0.49+, Vue 3, pnpm, Markdown puro.

**Referência ao spec:** [docs/superpowers/specs/2026-05-11-sbs-ai-presentation-design.md](../specs/2026-05-11-sbs-ai-presentation-design.md). Sempre que o plano falar em "Bloco N", refere-se aos blocos do Módulo 1 nessa spec.

---

## File Structure (este plano)

**Cria:**
- `package.json` — Slidev deps + scripts
- `README.md` (raiz) — orienta navegação do repo
- `modulo-1/slides.md` — deck Slidev
- `modulo-1/notas.md` — roteiro de fala com cronometragem
- `modulo-1/assets/.gitkeep` — placeholder para futuros assets
- `minissistema/README.md` — SBS fictício
- `playbook/guia-rapido-de-avaliacao.md` — 1 página
- `referencias.md` — leitura recomendada (Mod 1 nesta fase)

**Modifica:**
- `.gitignore` — adicionar `node_modules/`

---

### Task 1: Setup do Slidev e estrutura básica

**Files:**
- Create: `package.json`
- Create: `modulo-1/slides.md` (skeleton com cover)
- Create: `modulo-1/assets/.gitkeep`
- Modify: `.gitignore`

- [ ] **Step 1: Verificar pnpm instalado**

Run:
```bash
pnpm --version
```
Expected: número de versão (>= 8). Se não instalado: `npm install -g pnpm`.

- [ ] **Step 2: Criar `package.json` com Slidev**

Write `package.json`:
```json
{
  "name": "sbs-ai-presentation",
  "version": "0.0.1",
  "private": true,
  "scripts": {
    "dev:m1": "slidev modulo-1/slides.md --open",
    "dev:m2": "slidev modulo-2/slides.md --open",
    "build:m1": "slidev build modulo-1/slides.md",
    "build:m2": "slidev build modulo-2/slides.md",
    "export:m1": "slidev export modulo-1/slides.md",
    "export:m2": "slidev export modulo-2/slides.md"
  },
  "dependencies": {
    "@slidev/cli": "^0.49.0",
    "@slidev/theme-default": "^0.21.2",
    "@slidev/theme-seriph": "^0.21.3",
    "vue": "^3.4.0"
  }
}
```

- [ ] **Step 3: Atualizar `.gitignore`**

Modify `.gitignore` — adicionar (preservando o conteúdo atual):
```
.superpowers/
.DS_Store
node_modules/
__pycache__/
.venv/
.env
dist/
```

(`node_modules/` já estava; se não, garantir que está.)

- [ ] **Step 4: Criar skeleton mínimo do deck Mod 1**

Write `modulo-1/slides.md`:
```markdown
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

<div class="pt-12">
  <span class="px-2 py-1 rounded cursor-pointer" hover="bg-white bg-opacity-10">
    Sítio Barreiras
  </span>
</div>

---

# (Em construção)

Slides serão preenchidos bloco a bloco nas próximas tasks.
```

- [ ] **Step 5: Criar placeholder de assets**

Run:
```bash
mkdir -p modulo-1/assets && touch modulo-1/assets/.gitkeep
```

- [ ] **Step 6: Instalar dependências**

Run:
```bash
pnpm install
```
Expected: dependencies instaladas em `node_modules/`. Pode demorar 1-2min.

- [ ] **Step 7: Verificar que o deck renderiza**

Run:
```bash
pnpm dev:m1
```
Expected: Slidev sobe em `http://localhost:3030`. Browser abre. Vê cover "IA na Prática · Módulo 1". `Ctrl+C` pra parar.

- [ ] **Step 8: Commit**

```bash
git add package.json pnpm-lock.yaml .gitignore modulo-1/slides.md modulo-1/assets/.gitkeep
git commit -m "Setup Slidev project and Mod 1 deck skeleton"
```

---

### Task 2: README raiz

**Files:**
- Create: `README.md`

- [ ] **Step 1: Escrever README raiz**

Write `README.md`:
```markdown
# Apresentações sobre IA — Sítio Barreiras

Material das duas apresentações internas sobre Inteligência Artificial para o time do **Sítio Barreiras** (agro/distribuidora de frutas).

## Módulos

| Módulo | Audiência | Duração | Arquivos |
|---|---|---|---|
| **1 · Núcleo de Gestão** | Auditores, comunicação, suporte de TI, gerente, produto, devs juniors, tech lead | 1h | [modulo-1/](modulo-1/) |
| **2 · Engenharia** | Devs juniors + tech lead | 1h+ (demo estende) | [modulo-2/](modulo-2/) |

## Rodar localmente

Requer Node.js 18+ e pnpm.

```bash
pnpm install
pnpm dev:m1   # abre Módulo 1 em http://localhost:3030
pnpm dev:m2   # abre Módulo 2
```

## Estrutura

```
modulo-1/, modulo-2/        Slides Slidev (slides.md) e roteiro (notas.md)
demos/                       Demos Python rodáveis (Mod 2)
minissistema/                Descrição do SBS fictício (framing dos slides)
playbook/                    Guia rápido de avaliação de propostas de IA
referencias.md               Leituras recomendadas
docs/superpowers/            Spec e planos (processo de design)
```

## Conteúdo

Spec completa: [docs/superpowers/specs/2026-05-11-sbs-ai-presentation-design.md](docs/superpowers/specs/2026-05-11-sbs-ai-presentation-design.md)
```

- [ ] **Step 2: Commit**

```bash
git add README.md
git commit -m "Add root README"
```

---

### Task 3: Minissistema SBS fictício

**Files:**
- Create: `minissistema/README.md`

O minissistema é um documento de prosa pura que serve **só de framing pros slides**. Não é código. Descreve o Sítio Barreiras fictício que ancora as 3 narrativas (casos A, B, C) sem reproduzir problemas reais que a esposa relatou.

- [ ] **Step 1: Escrever o minissistema**

Write `minissistema/README.md`:
```markdown
# Sítio Barreiras — Sistema Fictício

> Este documento descreve o sistema de gestão **fictício** usado como pano de fundo das apresentações. Os exemplos são inspirados num contexto real (fazenda agro / distribuidora de frutas) mas não reproduzem problemas reais nem dados reais. Serve só como referência para que os 3 casos didáticos (A, B, C) tenham coerência interna.

## Visão geral

O Sítio Barreiras é uma fazenda fictícia que produz majoritariamente bananas e se posiciona como distribuidora de frutas para o varejo (supermercados, fruteiras). O sistema interno gerencia produção, logística, qualidade e auditoria.

## Entidades principais

### `Lote`
Conjunto de frutas colhidas em um mesmo dia/talhão. Tem origem (talhão), data de colheita, peso, classificação de qualidade inicial.

### `Inspeção`
Formulário preenchido por inspetor de qualidade sobre um lote. Mistura campos estruturados (notas 0–10 em parâmetros como aparência, firmeza, calibre) com **texto livre** de observações. É o caso C — os textos livres precisam ser analisados.

### `Pedido`
Pedido feito por cliente (supermercado/rede). Tem itens (lotes alocados), data de entrega prometida, endereço, requisitos especiais (refrigerado, etc.).

### `Rota`
Plano de entrega de um ou mais pedidos. Tem motorista, veículo, sequência de paradas, horário previsto. É o caso A — a roteirização não-trivial.

### `Motorista`
Funcionário com habilitação. Tem jornada legal a respeitar.

### `Auditoria`
Processo periódico que avalia conformidade de lotes, inspeções e rotas com normas internas e externas.

### `Norma`
Documento textual com regras (manuseio, temperatura, jornada, classificação). Vive em manuais e procedimentos operacionais.

## Casos que o sistema apoia

- **Caso A · Roteirização de entregas**: dado um conjunto de pedidos do dia, qual a melhor sequência de rotas? Otimização clássica (VRP). LLM entra como copiloto pra ajustar restrições conversando com despachante.
- **Caso B · "SBS no Claude"** (framing): poder conversar com o sistema (ler relatórios, listar pedidos, buscar normas) direto do Claude ou ChatGPT via MCP. Acesso só de leitura. Aterriza no Mod 2 com a demo real do Poupix.
- **Caso C · Análise de inspeções**: extrair padrões dos textos livres das inspeções — categorizar não-conformidades recorrentes, agrupar temas, sugerir ações. Hoje é manual.

## O que **não** está aqui

- Stack técnico real (presume-se Laravel + Postgres + Vue/React Native, mas não importa para os slides).
- Dados de produção.
- Detalhes de implementação. Este doc é só vocabulário comum entre os módulos.
```

- [ ] **Step 2: Commit**

```bash
git add minissistema/README.md
git commit -m "Add fictional SBS minissistema description"
```

---

### Task 4: Bloco 1 — Abertura (5min)

**Files:**
- Modify: `modulo-1/slides.md`
- Create: `modulo-1/notas.md` (com seção do bloco 1)

**Estrutura do bloco (5min, 3 slides):**

1. **Cover** — título + subtítulo, atmosfera de abertura.
2. **Promessa do módulo** — 3 takeaways que a audiência leva pra casa.
3. **Agenda** — 5 blocos seguintes.

- [ ] **Step 1: Substituir o placeholder do deck pelos slides do Bloco 1**

Modify `modulo-1/slides.md` — substituir tudo a partir de `# (Em construção)` em diante por:

````markdown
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
````

- [ ] **Step 2: Atualizar a slide cover (frontmatter) — adicionar layout cover apropriado**

Editar a cover (primeiro `---` do frontmatter / até o primeiro slide separator) para:

```markdown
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
```

- [ ] **Step 3: Criar `modulo-1/notas.md` com a seção do Bloco 1**

Write `modulo-1/notas.md`:
```markdown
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
```

- [ ] **Step 4: Renderizar e verificar**

Run:
```bash
pnpm dev:m1
```
Expected: 3 slides renderizam (cover, promessa, agenda). Animações `v-clicks` funcionam clicando.

- [ ] **Step 5: Commit**

```bash
git add modulo-1/slides.md modulo-1/notas.md
git commit -m "Mod 1 · Bloco 1: Abertura (cover + promessa + agenda)"
```

---

### Task 5: Bloco 2 — O que é IA, do jeito honesto (7min)

**Files:**
- Modify: `modulo-1/slides.md`
- Modify: `modulo-1/notas.md`

**Estrutura do bloco (7min, 4 slides):**

1. **A confusão**: IA virou "qualquer coisa com algoritmo". Vamos separar.
2. **Duas famílias**: IA tradicional (recomendação, classificação, otimização) vs IA generativa (LLMs).
3. **O que é um LLM, sem matemática**: predição de próxima palavra; aprendeu lendo a internet; "mais provável" ≠ "verdade".
4. **Por que ele parece inteligente** (e onde isso engana): generalização aparente, alucinação, contexto limitado.

- [ ] **Step 1: Adicionar slides do Bloco 2 ao final do `modulo-1/slides.md`**

Append a `modulo-1/slides.md`:

````markdown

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
````

- [ ] **Step 2: Adicionar seção do Bloco 2 em `modulo-1/notas.md`**

Append a `modulo-1/notas.md`:
```markdown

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
- Bloco 4 (3 casos) vai voltar à pergunta "qual família resolve isso?"

**Cronometragem:**
- 0:05 — 0:06 → "a confusão"
- 0:06 — 0:08 → duas famílias
- 0:08 — 0:10 → o que é um LLM (slide mais denso, ir devagar)
- 0:10 — 0:11 → por que parece inteligente
- 0:11 — 0:12 → ponte pro próximo bloco
```

- [ ] **Step 3: Renderizar e verificar**

Run:
```bash
pnpm dev:m1
```
Expected: 4 novos slides do Bloco 2 visíveis. Layouts `section`, `center`, `two-cols`, `default` renderizam.

- [ ] **Step 4: Commit**

```bash
git add modulo-1/slides.md modulo-1/notas.md
git commit -m "Mod 1 · Bloco 2: O que é IA, do jeito honesto"
```

---

### Task 6: Bloco 3 — História rápida — de KNN a LLMs (10min)

**Files:**
- Modify: `modulo-1/slides.md`
- Modify: `modulo-1/notas.md`

**Estrutura do bloco (10min, 5 slides):**

1. **Linha do tempo** visual: décadas de IA — anos 70 (sistemas especialistas), 90s/2000s (ML clássico), 2010s (deep learning), 2020s (LLMs).
2. **Era do ML clássico**: 4 nomes que valem citar (regressão, KNN, árvores de decisão, redes neurais convolucionais). Cada um faz UMA coisa.
3. **Exemplos reais que ressoam**: iFood (match entregador), Netflix (recomendação), banco (antifraude), Google Maps (rotas), Google Tradutor (antes vs depois).
4. **A virada — Transformers (2017→hoje)**: um modelo, várias capacidades. Generalista.
5. **Por que isso importa pro Sítio Barreiras**: ponte pro bloco 4.

- [ ] **Step 1: Adicionar slides do Bloco 3**

Append a `modulo-1/slides.md`:

````markdown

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
````

- [ ] **Step 2: Adicionar seção do Bloco 3 em `modulo-1/notas.md`**

Append a `modulo-1/notas.md`:
```markdown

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
```

- [ ] **Step 3: Renderizar e verificar**

Run:
```bash
pnpm dev:m1
```
Expected: 5 novos slides do Bloco 3. Grids de 2 e 4 colunas renderizando.

- [ ] **Step 4: Commit**

```bash
git add modulo-1/slides.md modulo-1/notas.md
git commit -m "Mod 1 · Bloco 3: História rápida — de KNN a LLMs"
```

---

### Task 7: Bloco 4 — Os 3 casos do Sítio Barreiras (18min)

**Files:**
- Modify: `modulo-1/slides.md`
- Modify: `modulo-1/notas.md`

**Estrutura do bloco (18min, 7 slides — 2 por caso + 1 introdução):**

1. **Intro**: vamos olhar 3 problemas reais (fictícios) do SBS e pensar "qual ferramenta?".
2. **Caso A · Roteirização** (2 slides):
   - O problema (entregar pedidos em supermercados, restrições de janela, motoristas, combustível)
   - A análise: **otimização clássica**, LLM só como copiloto
3. **Caso B · "SBS no Claude"** (2 slides):
   - O problema (toda informação está espalhada no sistema; equipe perde tempo achando)
   - A análise: LLM com acesso ao sistema via MCP, **read-only**
4. **Caso C · Análise de inspeções** (2 slides):
   - O problema (textos livres de inspeções, padrões manuais)
   - A análise: **pipeline com LLM** — embedding + clustering + resumo

Cada caso segue mesmo template: problema → análise → "qual família resolve?" → "o que ainda precisa de humano?"

- [ ] **Step 1: Adicionar slides do Bloco 4**

Append a `modulo-1/slides.md`:

````markdown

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
layout: default
---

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
layout: default
---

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
layout: default
---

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
````

- [ ] **Step 2: Adicionar seção do Bloco 4 em `modulo-1/notas.md`**

Append a `modulo-1/notas.md`:
```markdown

---

## Bloco 4 · Os 3 casos do Sítio Barreiras · 18min

**Tempo-alvo:** 18min (1min intro + 5-6min por caso)

**Vibe:** este é o coração do módulo. Tom prático, conversado.

**Estrutura repetida pra cada caso:**
1. Apresenta cenário (~1min)
2. Faz pergunta provocadora (~30s)
3. Mostra análise (~3min)
4. Tira dúvidas curtas (~1min)

**Falas-chave por caso:**

### Caso A · Roteirização
- "IA generativa não resolve problema combinatório. Otimização resolve."
- "ChatGPT vai te dar um roteiro plausível. Plausível não é ótimo. Em logística, plausível custa caro."
- Citar: "Google Maps usa otimização há 20 anos. Não é hype, é matemática."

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
- 0:23 — 0:28 → Caso A
- 0:28 — 0:33 → Caso B
- 0:33 — 0:38 → Caso C
- 0:38 — 0:40 → fechar com "viram o padrão? toda proposta precisa dessas 4 perguntas"
```

- [ ] **Step 3: Renderizar e verificar**

Run:
```bash
pnpm dev:m1
```
Expected: 7 novos slides do Bloco 4. Cada caso tem 2 slides (problema + análise) + 1 intro.

- [ ] **Step 4: Commit**

```bash
git add modulo-1/slides.md modulo-1/notas.md
git commit -m "Mod 1 · Bloco 4: Os 3 casos do Sítio Barreiras"
```

---

### Task 8: Bloco 5 — Quando IA é/não é a ferramenta certa (10min)

**Files:**
- Modify: `modulo-1/slides.md`
- Modify: `modulo-1/notas.md`

**Estrutura do bloco (10min, 4 slides):**

1. **Recap dos 3 casos**: pegou o padrão? São sempre as mesmas 4 perguntas.
2. **As 4 perguntas-chave**: o playbook, materializado no slide. (Cada pergunta com 1 linha de "o que ela revela")
3. **Sinais vermelhos**: quando alguém diz X, desconfie.
4. **Convite ao playbook**: documento de 1 página no repo, vocês podem usar pra dialogar com o chefe.

- [ ] **Step 1: Adicionar slides do Bloco 5**

Append a `modulo-1/slides.md`:

````markdown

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

<div class="grid grid-cols-2 gap-6 pt-4">

<div>

🚩 **"A IA vai aprender sozinha o nosso negócio"**
*Não vai. Ela precisa que vocês ensinem.*

🚩 **"Vamos botar IA pra ler tudo do sistema"**
*Sem escopo definido, é problema, não solução.*

</div>

<div>

🚩 **"O ChatGPT já faz isso"**
*Faz num exemplo. Em produção é outra história.*

🚩 **"IA vai substituir a equipe que faz X"**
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
````

- [ ] **Step 2: Adicionar seção do Bloco 5 em `modulo-1/notas.md`**

Append a `modulo-1/notas.md`:
```markdown

---

## Bloco 5 · Quando IA é/não é a ferramenta certa · 10min

**Tempo-alvo:** 10min

**Vibe:** este é o entregável principal. Sou explicito: "isso aqui vocês vão usar."

**Falas-chave:**
- "Não precisam de resposta na hora. Façam as 4 perguntas. Leve a discussão pra depois."
- Citar exemplos reais da sala se aparecer ("o que o chefe pediu na reunião X é o caso Y").
- "Sinais vermelhos não são proibições. São pedidos de aprofundamento."

**Cuidados:**
- Não soar arrogante. O chefe é otimista e bem-intencionado. O critério ajuda a **dialogar**, não a vetar.

**Cronometragem:**
- 0:40 — 0:42 → recap dos 3 casos
- 0:42 — 0:46 → as 4 perguntas
- 0:46 — 0:48 → sinais vermelhos
- 0:48 — 0:50 → convite ao playbook
```

- [ ] **Step 3: Renderizar e verificar**

Run:
```bash
pnpm dev:m1
```
Expected: 4 novos slides do Bloco 5.

- [ ] **Step 4: Commit**

```bash
git add modulo-1/slides.md modulo-1/notas.md
git commit -m "Mod 1 · Bloco 5: Quando IA é/não é a ferramenta certa"
```

---

### Task 9: Bloco 6 — Fechamento + Q&A (10min)

**Files:**
- Modify: `modulo-1/slides.md`
- Modify: `modulo-1/notas.md`

**Estrutura do bloco (10min, 3 slides):**

1. **Recap rápido** — os 4 takeaways do módulo.
2. **Convite ao Módulo 2** — devs, vamos ver como construir essas coisas.
3. **Q&A** — aberta.

- [ ] **Step 1: Adicionar slides do Bloco 6**

Append a `modulo-1/slides.md`:

````markdown

<!-- BLOCO 6 · Fechamento + Q&A (10min) -->

---
layout: section
---

# 5 · Recapitulando

---
layout: default
---

# O que vocês levam pra casa

<div class="space-y-6 pt-4">

<v-clicks>

<div>

**1.** IA não é uma coisa só. Tem famílias diferentes pra problemas diferentes.

</div>

<div>

**2.** LLM prevê próxima palavra. Erra com confiança. Precisa de contexto e revisão.

</div>

<div>

**3.** As 4 perguntas: que tipo de problema · custo do erro · alternativa sem IA · o que ela precisa saber.

</div>

<div>

**4.** Sinais vermelhos: "aprende sozinho", "ChatGPT já faz", "vai substituir o time".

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
````

- [ ] **Step 2: Adicionar seção do Bloco 6 em `modulo-1/notas.md`**

Append a `modulo-1/notas.md`:
```markdown

---

## Bloco 6 · Fechamento + Q&A · 10min

**Tempo-alvo:** 10min (3min recap, 2min convite, 5min Q&A mínimo)

**Falas-chave:**
- No recap: "se vocês só lembrarem dessas 4 coisas, missão cumprida."
- "Quem é dev, fica pro Módulo 2. Quem não é, leva o guia rápido e vamos conversar pelo Slack se aparecer dúvida."

**Q&A — perguntas prováveis e como responder:**
- "Mas a IA do nosso chefe é boa?" → "Depende. Aplique as 4 perguntas no caso específico."
- "E o ChatGPT 5? Vai mudar tudo?" → "Capacidade aumenta, princípios continuam. Continua errando com confiança."
- "Vocês usam IA na sua empresa?" → resposta honesta, exemplo concreto.

**Cronometragem:**
- 0:50 — 0:53 → recap (4 takeaways)
- 0:53 — 0:55 → convite ao Mod 2
- 0:55 — 1:00 → Q&A
```

- [ ] **Step 3: Renderizar e verificar deck inteiro**

Run:
```bash
pnpm dev:m1
```
Expected: deck completo do Módulo 1, ~24 slides, navegação fluida.

- [ ] **Step 4: Commit**

```bash
git add modulo-1/slides.md modulo-1/notas.md
git commit -m "Mod 1 · Bloco 6: Fechamento + Q&A — deck do Mod 1 completo"
```

---

### Task 10: Playbook — Guia rápido de avaliação

**Files:**
- Create: `playbook/guia-rapido-de-avaliacao.md`

- [ ] **Step 1: Escrever o playbook**

Write `playbook/guia-rapido-de-avaliacao.md`:
```markdown
# Guia Rápido de Avaliação de Propostas de IA

> Use isto quando alguém propuser usar IA pra resolver algum problema. **Não precisa responder na hora** — leve as perguntas e marque uma segunda conversa com elas em mente.

## As 4 perguntas-chave

### 1. O problema é gerar texto/código ou decidir/otimizar/classificar?

- **Gerar** (resumir, escrever email, criar imagem, traduzir) → LLM (ChatGPT, Claude) é candidato natural.
- **Decidir/otimizar** (qual a melhor rota, qual cliente prioritizar) → frequentemente ML clássico ou otimização (não LLM).
- **Classificar** (esta foto é maçã ou banana?) → modelo treinado especificamente (visão computacional).

> **Por quê importa:** usar LLM pra otimização é caro e impreciso. Usar otimização pra resumo de texto é impossível. Ferramenta certa pra problema certo.

### 2. Qual o custo de um erro?

- **Baixo** (sugerir título de email) → IA generativa solo é OK.
- **Médio** (resumir reunião pra interno) → IA + revisão humana antes de compartilhar.
- **Alto** (mandar pedido errado pro fornecedor, dar resposta jurídica errada) → IA como apoio + dupla verificação humana + logs.

> **Por quê importa:** LLM erra com confiança. Quanto mais caro o erro, mais guard-rails são necessários.

### 3. Já existe solução sem IA?

- Sistema de busca já cobre? Planilha já cobre? Regra de negócio simples cobre?
- **Por padrão, prefira a alternativa mais simples.** IA é o último recurso, não o primeiro.

> **Por quê importa:** IA tem custo (financeiro, mental, manutenção). Se uma busca SQL resolve, use SQL.

### 4. O que a IA vai precisar saber pra resolver?

- **Conhecimento geral do mundo** → LLM puro basta.
- **Documentos seus** (normas, manuais) → RAG (Retrieval-Augmented Generation).
- **Dados do sistema** (clientes, pedidos, transações) → MCP, tools customizadas.
- **Mistura** → vai precisar de arquitetura. Não é "plug and play".

> **Por quê importa:** "Vamos botar IA no nosso sistema" geralmente significa construir tools, não treinar modelo. O trabalho real é integração.

---

## Sinais vermelhos

Quando ouvir essas frases, **pause e faça as 4 perguntas**:

- 🚩 *"A IA vai aprender sozinha o nosso negócio"* — não vai. Ela precisa que você ensine.
- 🚩 *"Vamos botar IA pra ler tudo do sistema"* — sem escopo, é problema, não solução. Acesso read-only e seletivo.
- 🚩 *"O ChatGPT já faz isso"* — faz num exemplo. Em produção, com seus dados, é outra história.
- 🚩 *"IA vai substituir a equipe que faz X"* — quase nunca. Costuma acelerar, não substituir.
- 🚩 *"Não precisa testar, a IA é boa"* — toda IA precisa avaliação periódica.

---

## Checklist antes de aprovar uma proposta de IA

- [ ] Identificamos qual família de IA é (generativa, clássica, mista)?
- [ ] Definimos o que é "sucesso" (métrica concreta)?
- [ ] Sabemos o custo de erro e como vamos lidar com ele?
- [ ] Já avaliamos uma alternativa sem IA?
- [ ] Definimos quais dados a IA precisa acessar e com que escopo?
- [ ] Temos um plano de revisão/eval periódico?
- [ ] O custo (financeiro + esforço) está alinhado com o valor esperado?

Se respondeu "sim" a tudo: prossiga. Se ficou "não" ou "não sei" em alguma: precisa de mais conversa antes.

---

## Quando IA generativa É a ferramenta certa (pra não soar negativo demais)

- Resumir texto longo (relatório, reunião, contrato)
- Gerar primeira versão de email/copy/proposta
- Traduzir e adaptar tom
- Buscar em documentos por significado, não palavra-chave (RAG)
- Conversar com um sistema (via MCP)
- Extrair informação estruturada de texto livre (formulários, inspeções)
- Gerar e revisar código

Quando o problema é um desses, é forte candidata. Quando não — pause e faça as perguntas.
```

- [ ] **Step 2: Commit**

```bash
git add playbook/guia-rapido-de-avaliacao.md
git commit -m "Add playbook: guia rápido de avaliação de propostas de IA"
```

---

### Task 11: Referências (escopo Mod 1)

**Files:**
- Create: `referencias.md`

- [ ] **Step 1: Escrever a página de referências**

Write `referencias.md`:
```markdown
# Referências e leitura recomendada

Material complementar pras apresentações. Organizado por tópico.

## Fundamentos de IA / LLMs

- **"Attention is All You Need"** (Vaswani et al., 2017) — o paper original do Transformer. Densíssimo, mas é o marco. https://arxiv.org/abs/1706.03762
- **"The Illustrated Transformer"** (Jay Alammar) — explicação visual, acessível. https://jalammar.github.io/illustrated-transformer/
- **"What Is ChatGPT Doing... and Why Does It Work?"** (Stephen Wolfram) — explicação narrativa de LLMs sem matemática pesada. https://writings.stephenwolfram.com/2023/02/what-is-chatgpt-doing-and-why-does-it-work/

## ML clássico (pra contextualizar a "história")

- **"An Introduction to Statistical Learning"** (James, Witten, Hastie, Tibshirani) — clássico de ML. https://www.statlearning.com/
- **Google "Machine Learning Crash Course"** — gratuito, prático. https://developers.google.com/machine-learning/crash-course

## Crítica / desmistificação

- **"AI Snake Oil"** (Arvind Narayanan, Sayash Kapoor) — livro sobre quando IA não funciona e quando se vende com hype.
- **"Stochastic Parrots"** (Bender et al., 2021) — paper-marco sobre limitações de LLMs. https://dl.acm.org/doi/10.1145/3442188.3445922

## Casos reais que rodam ML clássico (mencionados no Bloco 3)

- **iFood Engineering Blog** — posts sobre matching, recomendação. https://medium.com/ifood-tech
- **Netflix Tech Blog** — recomendação em escala. https://netflixtechblog.com/

## (Módulo 2 — referências técnicas vão aqui)

- *A preencher: RAG, MCP, agents, eval, custos. Adicionado quando o Mod 2 estiver pronto.*
```

- [ ] **Step 2: Commit**

```bash
git add referencias.md
git commit -m "Add references for Mod 1 (LLMs, ML history, criticism)"
```

---

### Task 12: Render full Mod 1 deck end-to-end + check de tempo

**Files:**
- Nenhum novo arquivo; ajustes inline se necessários.

- [ ] **Step 1: Subir o deck**

Run:
```bash
pnpm dev:m1
```

- [ ] **Step 2: Navegar todos os slides**

Usando `→` ou clique, navegar do primeiro ao último slide. Verificar:
- Todos os layouts renderizam (cover, section, center, default, two-cols)
- Nenhum slide tem erro visual ou texto cortado
- Animações `v-click` funcionam
- Speaker notes aparecem no painel (`Alt+P` no Slidev)

- [ ] **Step 3: Contagem de slides**

Esperado: ~24 slides. Distribuição aproximada:
- Bloco 1: cover + 2 slides = 3
- Bloco 2: section + 4 slides = 5
- Bloco 3: section + 5 slides = 6
- Bloco 4: section + 7 slides (intro + 2×3 casos) = 8 (cuidado, conferir!)
- Bloco 5: section + 4 slides = 5
- Bloco 6: section + 3 slides = 4

Total esperado: ~31. Ajustar contagem se diverge muito.

- [ ] **Step 4: Leitura cronometrada das notas**

Abrir `modulo-1/notas.md`. Ler em voz alta cada bloco respeitando o tempo-alvo. Cronometrar com timer:
- Bloco 1: 5min
- Bloco 2: 7min
- Bloco 3: 10min
- Bloco 4: 18min
- Bloco 5: 10min
- Bloco 6: 10min
- **Total: 60min**

Se algum bloco estourar significativamente, ajustar (cortar conteúdo, reduzir notas).

- [ ] **Step 5: Não commitar** (esta task é verificação)

Se ajustes forem feitos durante o render, commitar como `Mod 1 · ajustes pós-revisão`.

---

## Self-Review do Plano 1

**Cobertura do spec:**
- ✓ Setup do repositório (Task 1, 2)
- ✓ Minissistema SBS (Task 3)
- ✓ Módulo 1 — 6 blocos (Tasks 4-9)
- ✓ Playbook (Task 10)
- ✓ Referências (Task 11)
- ✓ Verificação final (Task 12)
- ☐ Pasta `modulo-2/`, demos, snapshot Poupix — escopo do Plano 2

**Placeholders:** nenhum identificado. Todos os steps têm conteúdo concreto (slides, notas, código).

**Consistência:**
- Estrutura de slides usa `<v-clicks>`, `<v-click>` consistentemente.
- Layouts Slidev (`section`, `center`, `default`, `two-cols`) são padronizados.
- Speaker notes vivem em arquivos `.md` separados (`notas.md`), referenciados na cronometragem.

**Tempo total do Mod 1:** 5+7+10+18+10+10 = **60min**. Bate com o spec.
