# Conhecimento adquirido — fundamentos para a apresentação

> Notas conceituais que sustentam o discurso técnico. Não são slides — são o embasamento.

## Como está o desenvolvimento de software hoje

- Antes, o foco era **fazer algo que funcione bem e tenha confiabilidade**. Hoje, o foco se desloca para **gerar o ferramental e o contexto** que garantem que o output da IA funcione bem e seja confiável.
- Antes se focava no código e menos no que está ao redor dele (testes, linters, etc.). Hoje dá pra deixar a IA cuidar do código enquanto a gente cuida do que **mede e valida** esse output.
- A analogia central: você passa a ser muito mais como um **professor que escreve as provas** do que um aluno que as resolve. A IA resolve; você escreve os checks.

## RAG (Retrieval-Augmented Generation)

- Precisa de uma **base documentada** do sistema para que a IA responda a partir desses documentos.
- O fluxo:
  1. Quebrar os documentos em pequenos pedaços e gerar **embeddings** com um embedding model.
  2. A cada pergunta, consultar o banco pedindo um número X de embeddings parecidos com o que foi perguntado.
  3. Usar um prompt forte que deixe explícito: a IA só deve responder com base no conhecimento dos documentos retornados.

## Como os dev agents trabalham (o harness)

### Como funciona
- O agente usa **seu código e o contexto do projeto** como base de busca e, a partir disso, requisita funções (function calling).
- No contexto de um dev agent, essas funções podem ser: pedir listagem de arquivos, requisitar mudança, rodar comandos, etc.
- A mesma mecânica leva a outros contextos — como o de negócio: rodar queries no banco, analisar padrões de dados, sugerir melhorias de processo.

### Como as skills se relacionam com isso
- Skills são, no fundo, **prompts adicionais injetados no contexto** conforme a IA precisa.
- A IA precisa fazer X; existe uma skill relacionada a X (recuperada via query/embedding); ela então usa essa skill no contexto para gerar o output.

### Pontos importantes a citar
- A **qualidade do modelo** impacta diretamente em quão bem as skills + as informações pesquisadas serão usadas.
- Na implementação de agentes, sempre é preciso ter uma **chamada de validação** e uma **ordem de retry** em caso de erro — porque a IA não é determinística.
- A IA **entende texto e exporta texto** — não necessariamente língua falada, mas código, arquivo, números, etc. Ela exporta o padrão que você pedir. Ex.: *"analise os gráficos e me entregue o valor total gasto"* → o output é um número, mas poderia ser qualquer coisa representável por letras e números.
  - Atenção: ela **não envia e-mails** — ela prepara o e-mail e aciona uma função interna que o envia. Ela **não pesquisa na internet** — ela requisita uma pesquisa, uma função programada executa, e com o resultado ela gera os insights.
- Por não ser determinística, a IA **não foi feita para responder coisas determinísticas** — como cálculos matemáticos, em que o mesmo input deve sempre retornar o mesmo output.
