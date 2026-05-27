# Parte 1 — Rascunho (pontos grandes)

> Sequência narrativa: **vibe coding → conectores → skills → ADRs → SDD → plugins & superpowers**.
> Sem profundidade ainda — só a espinha dorsal.

> **Arco da narrativa:** começamos com o problema (vibe coding), montamos o **kit de ferramentas** que dá ao agente o que ele precisa (conectores, skills, ADRs), apresentamos o **processo** que organiza esse kit (SDD), e fechamos com o **mecanismo de distribuição** que empacota tudo isso para o time (plugins & superpowers).

---

## 1. Vibe coding — o problema

*(reaproveitar conteúdo de `ANOTACOES.MD` para contar a história)*

- O que é vibe coding na prática.
- Onde funciona bem: prototipação, exploração, ideias.
- Onde quebra: sistemas legados grandes, consistência, planejamento, previsibilidade.
- A IA não tem **contrato** — mesma pergunta, 10 respostas diferentes.
- A IA entende código, mas não entende **impacto de negócio**.
- Vibe coding pula o SDLC — começa direto no desenvolvimento.

**Transição:** *"se vibe coding não basta, o problema está em duas pontas — a IA não tem **acesso** às nossas ferramentas e não tem **processo** que a guie. Vamos resolver o acesso primeiro."*

---

## 2. Conectores — dando à IA acesso ao mundo real da empresa

- **O que é um conector:** uma ponte que permite ao agente conversar com sistemas externos (ler, escrever, agir) sem o dev precisar copiar/colar dados manualmente.
- Conectores comuns que valem citar:
  - **Jira / Linear** — ler ticket, abrir ticket, transicionar status.
  - **GitHub / GitLab** — abrir PR, ler diff, comentar review.
  - **Sentry / Datadog** — investigar erro em produção dentro do mesmo fluxo de fix.
  - **Gmail / Outlook** — disparar update, ler thread de aprovação.
  - **Drive / Confluence / Notion** — buscar spec, ADR, documentação interna.
  - **Slack** — ler thread de incidente, postar resumo de progresso.
- **Por que isso muda o jogo:**
  - Sem conector, o dev é **mensageiro** entre sistemas (copia ticket pro chat, cola erro do Sentry, leva PR pro Slack).
  - Com conector, o agente **fecha o loop** — lê ticket → investiga erro → propõe fix → abre PR → comenta no ticket.
  - Reduz **context switching** (que é o que mais cansa o dev) e reduz **tradução manual** de contexto.
- **Cuidado:** conector mal escopado vira risco (escrever sem revisão em sistema crítico). Sempre pensar em **escopo mínimo** e **permissão por ação**.

**Transição:** *"agora o agente vê o mundo da empresa. Mas ele ainda não sabe **como** a gente quer que ele faça as coisas recorrentes."*

---

## 3. Skills — capturando ações recorrentes do agente

- **O que é uma skill:**
  - Uma **capacidade nomeada e descrita** que o agente sabe quando invocar.
  - Tem um nome, uma descrição (o gatilho de uso) e instruções (como executar).
  - Diferente de um prompt avulso: a skill vive no projeto/usuário e é descoberta automaticamente pelo agente quando o contexto bate.

- **Padrão prático:** toda vez que aparece uma **ação automatizável e recorrente**, vira skill.
  - Exemplos: criar PR, abrir ticket, criar branch, rodar verificação, abrir code review, formatar commit message, atualizar changelog.

- **O que a gente ganha:**
  - Não precisa **explicar de novo** como fazer a mesma coisa.
  - Skills documentam o **padrão da empresa** (formato de PR, nomenclatura de branch, template de ticket) — viram contrato vivo.
  - O onboarding de um novo agente (ou um novo dev usando agente) já vem com o padrão embutido.

**Transição:** *"skills resolvem ação recorrente. Mas e as decisões grandes — de arquitetura, design — que valem além de uma feature?"*

---

## 4. ADRs — registrando decisões de arquitetura e design

- **O que é uma ADR (Architecture Decision Record):**
  - Um documento curto que registra **uma decisão** de arquitetura ou design.
  - Estrutura clássica: *contexto* (por que essa decisão precisou ser tomada) → *decisão* (o que ficou definido) → *consequências* (o que muda por causa disso).
  - Vive no repositório, versionada junto com o código.

- **Por que ADR + agente se potencializam:**
  - Enquanto o agente planeja, ele já vai **registrando as ADRs** das decisões tomadas no caminho.
  - Em iterações futuras, a IA não recomeça do zero — ela lê as ADRs e respeita o que já foi decidido.

- **Regra importante na skill que cria ADRs:** elas guardam **apenas decisões de arquitetura e design** — *não* carregam plano de implementação, código ou passo a passo. A implementação fica para a **spec** e o **plano**. Isso mantém a ADR estável no tempo (decisão não muda toda sprint; implementação muda).

- **Resultado:** menos voltas, menos retrabalho, menos *"por que o agente fez de novo aquilo que a gente já tinha decidido não fazer?"*

**Transição:** *"temos conectores (acesso), skills (ações) e ADRs (decisões). Falta o processo que organiza tudo isso na hora de construir uma feature — Spec-Driven Development."*

---

## 5. SDD — o processo que organiza o resto

- Evolução: **Code → TDD → SDD**.
- Os dois artefatos centrais:
  - **Spec** — o quê e o porquê (contrato de comportamento).
  - **Plano** — o como (decomposição em tasks, mudanças no código/banco, testes).
- O fluxo SDD: *spec → plan → testes → implementação → validação.*
- **Onde os outros pilares encaixam:**
  - Durante a **spec**, o agente consulta **conectores** (puxa o ticket do Jira, busca a doc no Drive).
  - Durante o **plano**, o agente lê **ADRs** existentes para respeitar decisões e cria novas se for o caso.
  - Na **execução**, o agente invoca **skills** para abrir branch, abrir PR, transicionar ticket.
- O ponto-chave: o **prompt** não precisa ser perfeito — a **spec** e o **plano** precisam.
- SDD não adivinha objetivo de negócio, mas dá **clareza do caminho**.

**Transição:** *"montamos uma pilha bonita. Agora — como a gente **distribui** isso pro time inteiro sem cada dev ter que configurar tudo na mão?"*

---

## 6. Plugins & Superpowers — empacotando e distribuindo

- **O que é um plugin (no contexto de Claude Code / agentes em geral):**
  - Um **pacote instalável** que reúne skills, comandos, servidores MCP (conectores) e configuração em uma unidade só.
  - Em vez de cada dev copiar arquivo de skill, adicionar conector na mão, configurar prompt — ele instala o plugin e tudo vem junto.
  - Funciona como um **gerenciador de pacotes para capacidades de agente**.

- **Por que isso importa:**
  - **Padronização:** todo dev do time roda com o mesmo conjunto de skills, mesmas integrações, mesma disciplina.
  - **Onboarding rápido:** dev novo instala o plugin do time e já está produtivo no padrão da empresa.
  - **Evolução versionada:** plugin tem versão, changelog — a empresa atualiza num lugar só.

- **Superpowers** — o plugin que vale demonstrar:
  - Coleção de skills construída para impor **disciplina de engenharia** em cima do agente.
  - Skills relevantes: *brainstorming*, *writing-plans*, *test-driven-development*, *systematic-debugging*, *verification-before-completion*, *receiving-code-review*.
  - Mostra na prática o que estamos defendendo na apresentação inteira: **agente com processo > agente improvisador**.
  - Repositório: [https://github.com/obra/superpowers](https://github.com/obra/superpowers)

- **Mensagem prática:** *você não precisa construir tudo do zero. Plugins como o Superpowers já trazem boa parte da disciplina embalada — adapta o que servir, descarta o que não servir.*

---

## 🧪 Demo — Vibe coding vs SDD na prática

> **Target da demo:** uma API REST em **Python** para um **todo list** — sem autenticação, sem multi-tenant, single user. Escopo minúsculo de propósito: o que muda não é a feature, é **o processo**.

### Por que essa escolha de escopo
- **Todos entendem em 5 segundos** o que é um todo list — não gasta tempo explicando domínio.
- **Pequeno o suficiente** pra caber numa demo ao vivo (15–20 min total).
- **Grande o suficiente** pra exibir as diferenças: modelo de dados, endpoints, validação, persistência, erros.

### Endpoints alvo (escopo combinado antes da demo)
- `GET /todos` — lista
- `POST /todos` — cria
- `PATCH /todos/{id}` — atualiza
- `DELETE /todos/{id}` — remove

Modelo `Todo`: `id`, `title`, `done`, `created_at`.

### Round 1 — Vibe coding (≈5 min)

**Prompt único, vago, no estilo "faz aí":**
> *"Faça uma API em Python pra um todo list."*

**O que mostrar ao vivo:**
- O agente improvisa **tudo**: framework (FastAPI? Flask?), persistência (memória? SQLite?), validação, estrutura de pastas.
- **Decisões escondidas** que ele tomou sem perguntar.
- Provável: faltam testes, falta tratamento de erro, talvez um endpoint a menos.
- **Cronometrar** e anotar o que ele entregou.

**Pontos pra destacar em voz alta:**
- *"Notem que ele escolheu X — eu não pedi. Se eu quiser mudar, vou ter que retrabalhar."*
- *"Não há contrato — se eu rodar de novo, ele provavelmente faz diferente."*
- *"Funciona, mas eu não consigo prever o que ele vai entregar antes de ele entregar."*

### Round 2 — SDD (≈10–12 min)

**Etapa 1 — Spec (≈3 min):**
- Endpoints com método, path, payload, resposta, status codes de erro.
- Modelo `Todo` com tipos e validações (título não vazio, máx X chars).
- Critérios de aceitação por endpoint.
- *Sem código ainda.*

**Etapa 2 — Plano (≈3 min):**
- Estrutura de pastas, dependências (FastAPI, Pydantic, SQLite via SQLAlchemy ou só dict — decisão consciente).
- Ordem de implementação (modelo → repo → handler → teste).
- Pontos de teste.

**Etapa 2.5 (opcional) — ADR de 30 segundos:**
- *"Decisão: persistência em SQLite local. Por quê: scope da demo. Consequência: se evoluir pra produção, trocar por Postgres."*
- Mostra na prática como ADR encaixa no fluxo sem virar overhead.

**Etapa 3 — Implementação (≈4–5 min):**
- Agente segue o plano.
- A diferença visível: **menos surpresas**, **estrutura previsível**, **testes nascem com o código**.

**Pontos pra destacar em voz alta:**
- *"Reparem que eu sei o que vai sair antes de ele escrever."*
- *"Se algo der errado no meio, eu corrijo o plano, não o código."*
- *"Se amanhã alguém mexer nisso, ele lê a spec/ADR e entende sem perguntar."*

### Comparativo final (slide na sequência)

| | Vibe coding | SDD |
|---|---|---|
| Tempo total | ~5 min | ~10–12 min |
| Eu sabia o que ia sair? | Não | Sim |
| Cobertura de testes | ? | Sim |
| Reproduzível por outro dev? | Não (cada run diferente) | Sim (spec + plano são contrato) |
| Confiança pra entregar maior? | Baixa | Alta |

**Mensagem que precisa atravessar a demo:**

> *Vibe coding foi mais rápido pra escrever — mas mais lento pra ter confiança.*
> *SDD demorou mais no começo — e por isso ficou mais rápido no final.*

### Cuidados pra demo ao vivo
- **Pré-rodar tudo** antes do palco. Salvar uma versão gravada como backup em caso de problema de rede/agente.
- **Cronometrar** os dois rounds no ensaio para garantir 15–20 min total.
- **Não deixar o agente correr solo** — falar o que ele está fazendo enquanto faz, pra plateia acompanhar.
- **Recortar implementação repetitiva** — pular a parte óbvia ("e aí ele gera os 4 endpoints, dá um pause aqui, e a gente segue") em vez de esperar 90s de geração em silêncio.

---

## 7. Fechamento — então, no fim, a gente programa mais rápido?

Sim — mas depende de **com qual disciplina**.

**Vibe coding é rápido, mas em pedaços pequenos.**
- Acelera a primeira passada, sim.
- Mas **não te dá confiança** pra atacar problemas grandes.
- Você fica preso a tarefas curtas, defensivas — porque sabe que escalar o pedido vai produzir bug, regressão, retrabalho.
- O ganho de velocidade vira ilusão quando soma o tempo total (debug + teste manual + ajuste).

**SDD muda o jogo:**
- É **mais rápido que codar à mão** *e* **te deixa atacar problemas maiores**.
- A confiança vem do processo: spec, plano, ADR antes do código — você sabe pra onde está indo.
- Não é "tudo de uma vez": é **trabalho grande, dividido com método, executado pelo agente sob direção sua**.

**Por que isso acontece:**
- Faço **ADRs**, **spec** e **planejamento** *antes* da implementação. Parece "mais lento", mas é o que destrava o trabalho grande.
- O **agente garante consistência no código** (padrões do projeto, convenções, estilo).
- Eu garanto **consistência de direção** (a feature está indo para onde a gente quer).
- Isso libera meu tempo do *como* repetitivo e me deixa focar no *o quê* e *por quê*.

**A mudança real não é velocidade — é escala.** O dev com agente disciplinado entrega o mesmo *throughput* em ticket, mas com **maior densidade de valor por ticket**. Em vez de 10 micro-tarefas, 10 features bem fechadas.

**Frase de gancho para o slide final:**
> Vibe coding te faz codar rápido pedaços pequenos.
> SDD te faz codar rápido **problemas grandes**.

---

## 🎯 Slide final do módulo 1 — "Carregar mais peso sem cair"

> Título do slide: **Carregar mais peso sem cair.**
> Subtítulo: *a métrica certa não é "fazer mais ticket". É "fazer ticket maior, sem quebrar."*

**Roteiro de fala em cima desse slide (case pessoal):**

- *"Na minha empresa anterior, eu trabalhava num time de **integração**. Um time fazia o front, outro fazia o back, e o meu time costurava as duas pontas. Ticket era fragmentado por camada técnica — porque entregar uma feature inteira era arriscado demais pra uma pessoa só."*
- *"Hoje, na empresa atual, a gente **não separa mais ticket em frontend, backend e migration**. A gente pega a feature inteira — schema do banco, API, UI — e entrega tudo junto, na mesma velocidade que antes entregava só um pedaço."*
- *"Isso só é possível porque o **agente sustenta a consistência do código** entre as camadas, e **eu sustento a consistência da direção**. O resultado não é entregar mais ticket. É entregar mais feature em cada ticket."*

**Pausa pra deixar a frase final no ar:**

> *Antes a gente fatiava por medo de cair.*
> *Hoje a gente carrega inteiro — porque o agente segura o peso com a gente.*

---

## 🔀 Slide de transição entre os módulos

> Título do slide: **Até aqui, IA *como* ferramenta de desenvolvimento.**
> **A partir daqui, IA *dentro* do nosso software.**

**Roteiro de fala em cima desse slide:**

- *"Tudo que a gente falou até agora foi sobre como **usar** a IA pra fazer software: agentes, conectores, skills, ADRs, SDD, plugins."*
- *"Mas existe a outra ponta dessa história. A mesma tecnologia que ajuda a gente a construir software pode **virar parte do software** que a gente entrega."*
- *"No módulo 2 a gente vai sair do papel de **usuário de agente** e entrar no papel de **construtor de agente**. Vamos olhar pra dentro: como um modelo realmente funciona, o que é um agente quando você está implementando ele, e quais os blocos — RAG, embeddings, MCP, tool calls, custo — que a gente precisa entender pra colocar IA no nosso produto."*

**Frase de gancho:**

> Saímos de *"a IA me ajuda a escrever código"* para *"o código que eu escrevo passa a usar IA."*

---

## Síntese da Parte 1

> **Conectores** dão ao agente **acesso** ao mundo da empresa.
> **Skills** capturam **como** fazer as ações recorrentes.
> **ADRs** registram **o que já foi decidido**.
> **SDD** organiza tudo em **processo** para construir features.
> **Plugins** distribuem essa pilha para o **time inteiro**, versionada.
>
> Juntos, eles transformam o agente de improvisador em executor disciplinado — e tornam essa disciplina **replicável** entre devs.
