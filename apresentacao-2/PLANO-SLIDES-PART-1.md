# Plano de Slides — Parte 1
## *IA no desenvolvimento de software*

> Briefing para gerador de slides (outra IA):
> - Público: time de devs intermediários.
> - Tom: técnico, direto, com bom humor moderado.
> - Estilo: poucos bullets por slide (3–5 no máximo), uma ideia por slide, contrastes visuais quando o conteúdo for "antes vs depois".
> - Cada slide tem: **título**, **layout sugerido**, **conteúdo a colocar no slide**, **notas para o apresentador**.
> - **NÃO inventar conteúdo além do listado.** Se algo estiver vago, deixar marcador `[adicionar]`. Não criar exemplos, estatísticas ou frases novas — só usar o que está aqui.
> - Frases em blockquote (`>`) devem ir literalmente para o slide como destaque/citação.

---

## Slide 1 — Capa

- **Layout:** capa.
- **Título:** *IA no desenvolvimento de software*
- **Subtítulo:** *Como sair do vibe coding e começar a construir com método*
- **Conteúdo adicional no slide:** autor + contexto (workshop Sítio Barreiras — Núcleo de Gestão).
- **Notas do apresentador:**
  - Abrir perguntando: *"Quem aqui já usa Codex, Claude Code, Cursor ou Copilot no dia a dia?"*
  - Estabelecer que o módulo 1 é sobre **usar** IA pra desenvolver; o módulo 2, sobre **construir** IA dentro do software.

---

## Slide 2 — Vibe coding: o que é

- **Layout:** título + 4 bullets + frase de definição em destaque.
- **Conteúdo do slide:**
  - **Definição:** *Vibe coding é pedir alterações sem ter clareza do que precisa ser entregue.*
  - **Funciona bem em:**
    - Prototipação.
    - Exploração de caminhos e ideias.
    - Validação rápida de hipóteses.
  - **Quebra em:**
    - Sistemas legados grandes.
    - Consistência, planejamento e precisão.
- **Notas do apresentador:**
  - Vibe coding **não é vilão** — só não é suficiente para tudo.
  - Reconhecer abertamente: *"todo mundo aqui já fez vibe coding e funcionou. O que vou mostrar é onde ele falha."*

---

## Slide 3 — Por que vibe coding falha em escala

- **Layout:** 4 cards/ícones, um por motivo.
- **Conteúdo do slide:**
  - **Sem contrato** — mesma pergunta, 10 respostas diferentes. LLMs não conhecem o contrato final esperado.
  - **Sem visão de impacto** — IA entende código; não entende regras de negócio. Modelos melhores vão mais longe, mas a custo de iterações.
  - **Pula o SDLC** — começa direto no desenvolvimento, sem planejamento ou requisitos.
  - **Iterações infinitas** — projetos que nunca batem o escopo inicial.
- **Notas do apresentador:**
  - Conectar com a vivência da plateia: *"quem aqui já pediu a mesma coisa duas vezes e recebeu duas implementações diferentes?"*
  - Mensagem central: imprevisibilidade gera retrabalho silencioso.

---

## Slide 4 — Transição: o que falta

- **Layout:** slide-frase, fundo limpo, texto grande centralizado.
- **Conteúdo do slide:**
  > *Se vibe coding não basta, o problema está em duas pontas:*
  > *a IA não tem **acesso** às nossas ferramentas e não tem **processo** que a guie.*
- **Notas do apresentador:**
  - Esse slide anuncia o caminho: vamos resolver **acesso** (conectores, skills) e **processo** (SDD, ADRs, plugins).

---

## Slide 5 — Conectores: dando acesso ao mundo da empresa

- **Layout:** título + definição + grade de logos/nomes de conectores.
- **Conteúdo do slide:**
  - **Conector =** ponte entre o agente e sistemas externos (ler, escrever, agir) sem o dev copiar/colar dados manualmente.
  - **Conectores comuns:**
    - **Jira / Linear** — ler ticket, abrir ticket, transicionar status.
    - **GitHub / GitLab** — abrir PR, ler diff, comentar review.
    - **Sentry / Datadog** — investigar erro em produção dentro do mesmo fluxo de fix.
    - **Gmail / Outlook** — disparar update, ler thread de aprovação.
    - **Drive / Confluence / Notion** — buscar spec, ADR, documentação interna.
    - **Slack** — ler thread de incidente, postar resumo de progresso.
- **Notas do apresentador:**
  - Sem conector, o dev é **mensageiro** entre sistemas.
  - Com conector, o agente **fecha o loop**.

---

## Slide 6 — O ganho de conectores (antes/depois)

- **Layout:** duas colunas paralelas.
- **Conteúdo do slide:**
  - **Sem conector** (fluxo manual):
    1. Dev lê ticket no Jira.
    2. Copia descrição pro chat com a IA.
    3. Vai no Sentry, cola o erro.
    4. Escreve o PR.
    5. Volta no Jira pra comentar progresso.
  - **Com conector** (loop fechado):
    1. Agente lê ticket → investiga Sentry → propõe fix → abre PR → comenta no ticket.
  - **Cuidado:** conector mal escopado vira risco. **Escopo mínimo** e **permissão por ação**.
- **Notas do apresentador:**
  - Reduz **context switching** — que é o que mais cansa o dev.
  - Reduz **tradução manual** de contexto entre sistemas.

---

## Slide 7 — Skills: capturando ações recorrentes

- **Layout:** título + definição + lista de exemplos.
- **Conteúdo do slide:**
  - **Skill =** capacidade nomeada e descrita que o agente sabe quando invocar.
  - Componentes: **nome**, **descrição (gatilho de uso)** e **instruções (como executar)**.
  - **Diferente de prompt avulso** — skill vive no projeto/usuário e é descoberta automaticamente pelo agente quando o contexto bate.
  - **Exemplos:** criar PR, abrir ticket, criar branch, rodar verificação, abrir code review, formatar commit message, atualizar changelog.
- **Notas do apresentador:**
  - Toda vez que aparece uma **ação automatizável e recorrente**, vira skill.
  - Você deixa de explicar de novo como fazer a mesma coisa.

---

## Slide 8 — Skills documentam o padrão da empresa

- **Layout:** frase em destaque + 3 sub-bullets.
- **Conteúdo do slide:**
  - Skills viram **contrato vivo** do padrão da empresa.
  - **O que elas codificam:**
    - Formato de PR (título, descrição, checklist).
    - Nomenclatura de branch.
    - Template de ticket.
  - **Onboarding de dev novo:** já vem com o padrão embutido. Sem treinamento manual.
- **Notas do apresentador:**
  - Transição: *"skills resolvem ação recorrente. E as decisões grandes — arquitetura, design — que valem além de uma feature?"*

---

## Slide 9 — ADRs: o que é

- **Layout:** título + caixa central com 3 colunas (Contexto / Decisão / Consequências).
- **Conteúdo do slide:**
  - **ADR =** Architecture Decision Record. Documento curto que registra **uma decisão** de arquitetura ou design.
  - **Estrutura clássica:**
    - **Contexto** — por que essa decisão precisou ser tomada.
    - **Decisão** — o que ficou definido.
    - **Consequências** — o que muda por causa disso (positivo e negativo).
  - Vive no **repositório**, versionada junto com o código.
- **Notas do apresentador:**
  - ADR é **estável no tempo** — decisão não muda toda sprint.
  - Implementação muda; decisão fica.

---

## Slide 10 — ADRs e SDD se potencializam

- **Layout:** texto explicativo + caixa "regra crítica" destacada.
- **Conteúdo do slide:**
  - Enquanto o agente planeja a spec, ele já vai **registrando as ADRs** das decisões tomadas no caminho.
  - Em iterações futuras, a IA **lê as ADRs** antes de retomar — não recomeça do zero.
  - **Regra crítica — o que ADR NÃO carrega:**
    - ❌ Plano de implementação.
    - ❌ Código.
    - ❌ Passo a passo.
    - ✅ Apenas decisão + porquê + consequências.
- **Notas do apresentador:**
  - Resultado: menos voltas, menos retrabalho, menos *"por que o agente fez de novo aquilo que a gente já tinha decidido não fazer?"*
  - Implementação vive na spec/plano. Decisão vive na ADR.

---

## Slide 11 — Transição: temos peças, falta o processo

- **Layout:** slide-frase em três linhas.
- **Conteúdo do slide:**
  > *Conectores = acesso.*
  > *Skills = ações.*
  > *ADRs = decisões.*
  >
  > *Falta o processo que organiza tudo isso na hora de construir uma feature.*
- **Notas do apresentador:**
  - Conectar: *"agora vou mostrar como SDD costura os três pilares na hora da execução."*

---

## Slide 12 — SDD: a evolução

- **Layout:** três blocos horizontais com setas.
- **Conteúdo do slide:**
  - **Code** → escreve código, doc depois.
  - **TDD** → testes antes, código depois, doc depois.
  - **SDD** → **spec → plano → testes → código → validação.**
- **Notas do apresentador:**
  - SDD não é revolução; é o próximo passo da disciplina.
  - Cada evolução adiciona um artefato **antes** do código.

---

## Slide 13 — Spec vs Plano

- **Layout:** duas colunas paralelas.
- **Conteúdo do slide:**
  - **Spec — o quê e o porquê.**
    - Contrato de comportamento.
    - Independente de implementação.
    - Critérios de aceitação.
    - Pergunta que responde: *"se isso estiver pronto, como eu sei que ficou certo?"*
  - **Plano — o como.**
    - Decomposição em tasks menores.
    - Código que precisa ser adicionado/alterado.
    - Mudanças necessárias no banco.
    - Ordem de implementação.
    - Pergunta que responde: *"quais passos, em que ordem, levam até a spec satisfeita?"*
- **Notas do apresentador:**
  - **Spec é o destino. Plano é a rota.**
  - Spec é contrato; plano é tático e pode mudar.

---

## Slide 14 — SDD na prática integra o resto

- **Layout:** fluxo horizontal com 3 etapas + caixas laterais.
- **Conteúdo do slide:**
  - Durante **spec** → o agente consulta **conectores** (puxa ticket Jira, busca doc Drive).
  - Durante **plano** → o agente lê **ADRs** existentes para respeitar decisões e **cria novas** se for o caso.
  - Durante **execução** → o agente invoca **skills** (abrir branch, abrir PR, transicionar ticket).
- **Notas do apresentador:**
  - SDD é a costura. Não substitui os outros pilares, organiza.
  - SDD não adivinha objetivo de negócio, mas dá **clareza do caminho**.

---

## Slide 15 — Mensagem do SDD

- **Layout:** frase grande centralizada.
- **Conteúdo do slide:**
  > *O prompt não precisa ser perfeito.*
  > *A spec e o plano precisam.*
- **Notas do apresentador:**
  - Pausar. Plateia anota essa.

---

## Slide 16 — Plugins: o que é

- **Layout:** título + definição + analogia.
- **Conteúdo do slide:**
  - **Plugin =** pacote instalável que reúne **skills, comandos, servidores MCP (conectores) e configuração** em uma unidade só.
  - **Analogia:** funciona como **gerenciador de pacotes para capacidades de agente** (npm/pip pra IA).
  - Em vez de cada dev copiar arquivo de skill, adicionar conector na mão, configurar prompt — **instala o plugin** e tudo vem junto.
- **Notas do apresentador:**
  - É a forma de **escalar disciplina** entre devs.

---

## Slide 17 — Por que plugins importam

- **Layout:** 3 cards com ícones.
- **Conteúdo do slide:**
  - **Padronização** — todo dev do time roda com o mesmo conjunto de skills, mesmas integrações, mesma disciplina.
  - **Onboarding rápido** — dev novo instala o plugin do time e já está produtivo no padrão da empresa.
  - **Versionamento** — plugin tem versão e changelog. Empresa atualiza num lugar só.
- **Notas do apresentador:**
  - Sem plugin: cada dev configura na mão. Com plugin: configuração é commit no repositório.

---

## Slide 18 — Superpowers: o plugin de referência

- **Layout:** título + descrição + lista de skills + link.
- **Conteúdo do slide:**
  - **Superpowers** — coleção de skills construída para impor **disciplina de engenharia** em cima do agente.
  - **Skills relevantes:**
    - `brainstorming`
    - `writing-plans`
    - `test-driven-development`
    - `systematic-debugging`
    - `verification-before-completion`
    - `receiving-code-review`
  - Repositório: `github.com/obra/superpowers`
- **Notas do apresentador:**
  - Materializa tudo que foi falado: agente com processo > agente improvisador.
  - Mensagem prática: *"você não precisa construir tudo do zero. Adapta o que servir, descarta o que não servir."*

---

## Slide 19 — Demo: vibe coding vs SDD

- **Layout:** slide-divisor "DEMO" com letras grandes.
- **Conteúdo do slide:**
  - **DEMO**
  - *Mesma feature, dois processos.*
  - **Target:** API Python — todo list — sem auth, sem multi-tenant.
  - **Endpoints (combinados antes da demo):**
    - `GET /todos` · `POST /todos` · `PATCH /todos/{id}` · `DELETE /todos/{id}`
  - **Modelo `Todo`:** `id`, `title`, `done`, `created_at`.
- **Notas do apresentador:**
  - Justificar o escopo: pequeno o suficiente pra caber em 15–20 min, grande o suficiente pra exibir as diferenças.
  - Fixar a regra do jogo antes — endpoints e modelo iguais nos dois rounds.

---

## Slide 20 — Demo Round 1: Vibe coding

- **Layout:** título + prompt em caixa + lista de "o que observar" + cronômetro.
- **Conteúdo do slide:**
  - **Round 1 — Vibe coding (≈5 min)**
  - **Prompt único:**
    > *"Faça uma API em Python pra um todo list."*
  - **Observar enquanto roda:**
    - Framework escolhido (FastAPI? Flask?).
    - Persistência (memória? SQLite?).
    - Validação e tratamento de erro.
    - Estrutura de pastas.
    - Cobertura de testes.
- **Notas do apresentador:**
  - Narrar enquanto roda. Apontar em voz alta:
    - *"Notem que ele escolheu X — eu não pedi."*
    - *"Não há contrato — se eu rodar de novo, ele faz diferente."*
    - *"Funciona, mas eu não consigo prever o que ele vai entregar antes de ele entregar."*

---

## Slide 21 — Demo Round 2: SDD

- **Layout:** fluxo 4 etapas horizontais.
- **Conteúdo do slide:**
  - **Round 2 — SDD (≈10–12 min)**
  - **1. Spec (≈3 min)** — endpoints, payloads, validações, critérios de aceitação. Modelo `Todo` com tipos e regras. *Sem código ainda.*
  - **2. Plano (≈3 min)** — estrutura de pastas, dependências (FastAPI, Pydantic, SQLite via SQLAlchemy ou dict), ordem de implementação (modelo → repo → handler → teste).
  - **3. ADR rápida (opcional, 30s)** — *"Decisão: persistência em SQLite local. Por quê: scope da demo. Consequência: trocar por Postgres se evoluir."*
  - **4. Implementação (≈4–5 min)** — agente segue o plano.
- **Notas do apresentador:**
  - Pontos para verbalizar:
    - *"Reparem que eu sei o que vai sair antes de ele escrever."*
    - *"Se algo der errado no meio, eu corrijo o plano, não o código."*
    - *"Se amanhã alguém mexer nisso, ele lê a spec/ADR e entende sem perguntar."*

---

## Slide 22 — Demo: comparativo

- **Layout:** tabela 5 linhas × 3 colunas.
- **Conteúdo do slide:**

  | | Vibe coding | SDD |
  |---|---|---|
  | Tempo total | ~5 min | ~10–12 min |
  | Sabia o que ia sair? | Não | Sim |
  | Cobertura de testes | ? | Sim |
  | Reproduzível por outro dev? | Não (cada run diferente) | Sim (spec + plano são contrato) |
  | Confiança pra entregar maior? | Baixa | Alta |

- **Notas do apresentador:**
  - Deixar a tabela respirar. Não ler bullet por bullet.
  - Destacar a linha de **confiança** — é a que justifica todo o resto.

---

## Slide 23 — Mensagem da demo

- **Layout:** duas frases grandes empilhadas.
- **Conteúdo do slide:**
  > *Vibe coding foi mais rápido pra escrever — mas mais lento pra ter confiança.*
  > *SDD demorou mais no começo — e por isso ficou mais rápido no final.*
- **Notas do apresentador:**
  - Pausa antes de avançar.

---

## Slide 24 — Programa mais rápido?

- **Layout:** duas colunas paralelas + frase de síntese.
- **Conteúdo do slide:**
  - **Vibe coding** → rápido em **pedaços pequenos**. Não dá confiança pra problemas grandes. Soma de tempo total (com debug + teste manual + regressão) tira a vantagem inicial.
  - **SDD** → mais rápido que à mão **E** te deixa atacar problemas maiores. Confiança vem do **processo** (spec, plano, ADR antes do código).
  - **Síntese:**
    > *A mudança real não é velocidade — é escala.*
    > *Em vez de 10 micro-tarefas, 10 features bem fechadas.*
- **Notas do apresentador:**
  - O ganho real é **densidade de valor por ticket**, não throughput de tickets.

---

## Slide 25 — Caso pessoal: antes vs hoje

- **Layout:** duas colunas (empresa anterior / empresa atual).
- **Conteúdo do slide:**
  - **Empresa anterior:** time de **integração**.
    - Um time fazia o front, outro o back.
    - Meu time costurava as duas pontas.
    - Ticket fragmentado por **camada técnica** — porque entregar feature inteira era risco demais pra uma pessoa só.
  - **Empresa atual:**
    - Sem separação por camada (frontend, backend, migration).
    - Pega-se a **feature inteira** — schema do banco, API, UI, tudo junto.
    - Entrega-se **na mesma velocidade** que antes se entregava só um pedaço.
- **Notas do apresentador:**
  - Contar a história em voz natural — sem ler bullet.
  - Esse é o slide que valida tudo que foi dito até aqui.

---

## Slide 26 — Por que isso é possível

- **Layout:** 2 cards horizontais com ícones.
- **Conteúdo do slide:**
  - O **agente sustenta** a **consistência transversal** — front + back + DB seguindo o mesmo plano.
  - **Você sustenta** a **consistência de direção** — a feature está indo pra onde a gente quer.
- **Notas do apresentador:**
  - Divisão clara de papéis = confiança pra carregar mais.
  - O dev libera o tempo do *como* repetitivo e foca no *o quê* e *por quê*.

---

## Slide 27 — Slide final do Módulo 1

- **Layout:** título grande + subtítulo + frase de fechamento em destaque.
- **Conteúdo do slide:**
  - **Título:** *Carregar mais peso sem cair.*
  - **Subtítulo:** *a métrica certa não é "fazer mais ticket". É "fazer ticket maior, sem quebrar."*
  - **Frase final em destaque:**
    > *Antes a gente fatiava por medo de cair.*
    > *Hoje a gente carrega inteiro — porque o agente segura o peso com a gente.*
- **Notas do apresentador:**
  - Dar tempo. Não atropelar.
  - Frase complementar (pode ir no rodapé do slide ou ser falada):
    > *Vibe coding te faz codar rápido pedaços pequenos.*
    > *SDD te faz codar rápido **problemas grandes**.*

---

## Slide 28 — Transição para o Módulo 2

- **Layout:** título grande em duas linhas, alto contraste visual.
- **Conteúdo do slide:**
  - **Até aqui:** IA *como* ferramenta de desenvolvimento.
  - **A partir daqui:** IA *dentro* do nosso software.
  - **Frase de gancho:**
    > *Saímos de "a IA me ajuda a escrever código"*
    > *para "o código que eu escrevo passa a usar IA."*
- **Notas do apresentador:**
  - Tom: virada de chave. Plateia troca de modo mental.
  - Roteiro:
    - *"Tudo até aqui foi sobre como **usar** a IA pra fazer software: agentes, conectores, skills, ADRs, SDD, plugins."*
    - *"A mesma tecnologia que ajuda a gente a construir software pode **virar parte do software** que a gente entrega."*

---

## Resumo de blocos para o gerador

| Bloco | Slides | Tema |
|---|---|---|
| Abertura | 1 | Capa |
| Problema | 2–4 | Vibe coding |
| Acesso | 5–6 | Conectores |
| Ações | 7–8 | Skills |
| Decisões | 9–10 | ADRs |
| Processo | 11–15 | SDD |
| Distribuição | 16–18 | Plugins & Superpowers |
| Demo | 19–23 | Vibe vs SDD ao vivo |
| Síntese | 24–27 | Programa mais rápido? + case + slide final |
| Ponte | 28 | Transição p/ Módulo 2 |
