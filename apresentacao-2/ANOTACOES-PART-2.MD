## Um LLM é, no fundo, um leitor e gerador de texto

> Nota: **transformer** é a arquitetura (também usada em modelos de imagem, áudio, vídeo). **LLM** é o modelo de linguagem treinado em cima dela. Quando a gente fala "o modelo lê e gera texto", a gente está falando do LLM.

Quando a gente entende isso, a gente entende como pode usá-lo. E aí isso abre portas pra gente: o modelo, apesar de gerar somente texto, não necessariamente esse texto é linguagem natural — isso pode ser um JSON, pode ser uma instrução de um comando, pode ser o corpo de um arquivo e etc.

No fim do dia, o importante é entender que apesar do codex conseguir rodar comandos no seu terminal, não é o modelo que roda comandos. O que o modelo (claude opus, GPT-5, gemini 3) está na realidade fazendo é pedir via texto que o software (codex, claude code, cursor, antigravity) rode uma função (editar arquivo, rodar comando no terminal, enviar um email, pedir o corpo de um ticket no jira) e o software retorna isso como texto para o modelo.

E os modelos são como auto-completes inteligentes, que não analisam a palavra mas o texto e seu significado. Funciona como um corretor de texto de celular, mas ao invés de ter como entrada a última palavra, eles têm como entrada o texto por completo e seu significado; a partir disso, eles geram um texto também como saída que é o que a gente recebe.

Dado esse contexto, na implementação de agentes para o sistema, devemos entender que ele recebe texto (prompt), a partir disso pode requisitar funções (tool calls) e por fim gera a saída (resposta da LLM).

## Mas se eu pergunto algo específico, como ele consegue me responder
Vamos a um exemplo de cálculo de rotas: digamos que você quer saber como chegar em Fortaleza saindo de São Paulo. Se eu peço ao ChatGPT uma rota de São Paulo a Fortaleza, ele não faz o cálculo da rota e te dá a primeira rota, não. O que ele faz é diferente: junto com a sua pergunta, ele recebe a **lista de tool calls disponíveis** (cada uma com nome, descrição e schema). A partir disso, ele **decide probabilisticamente** se vale invocar uma dessas tools ou gerar a resposta direto.

Atenção: isso **não é um if/else** ("tem tool? usa. Não tem? inventa."). É uma decisão estatística — o modelo escolhe o caminho mais provável dado o prompt, as descrições das tools e o treinamento dele. Por isso a **descrição da tool é crítica**: tool com descrição ruim simplesmente não é escolhida, mesmo existindo.

Se ele decide não invocar uma tool (ou não tem nenhuma adequada), ele **gera a resposta que estatisticamente mais combina** com a pergunta, com base em tudo o que viu durante o treinamento (ele foi treinado com a internet inteira, então é provável que ele já tenha visto perguntas e respostas parecidas).

E quando ele não tem um padrão claro pra reproduzir? Aí que vêm as **alucinações** — ele gera uma sequência plausível, mas inventada. Não é que ele "encontrou algo errado na base"; é que ele produziu a próxima palavra mais provável sem garantia de verdade. Pode acabar misturando coisas: como chegar de São Paulo a BH, depois como chegar de Minas a Fortaleza, e te entregando isso como se fosse uma única rota.

## Funções para o modelo

Essas funções que o modelo requisita são chamadas de **tool calls** (chamadas de ferramentas) e são implementadas no lado do software: se queremos uma tool call para calcular rota, então implementamos essa tool call e enviamos para ele junto ao prompt falando: *"se precisar calcular rota, você pode requisitar essa tool call aqui."* O mesmo para saber a safra da banana, do Sítio Barreiras, no mês de novembro de 2026: podemos fazer uma função que o modelo pode requisitar e que responde a safra da banana em determinado mês.

## O segredo de um bom agente

O segredo de um bom agente não depende somente do prompt, mas de **quão boas e precisas** são as ferramentas disponíveis de consulta. Isso porque a base do modelo é muito diversa e muito ampla, e pode levar a interpretações terciárias.

E aqui vai o detalhe que muita gente subestima: a **descrição da tool importa tanto quanto a tool em si**. O modelo escolhe qual tool invocar lendo as descrições — não os nomes das funções, não o código por trás. Tool bem implementada com descrição ruim = modelo não invoca, ou invoca na hora errada. Tool simples com descrição precisa = modelo acerta consistentemente.

Resumindo, três coisas precisam estar boas pra um agente funcionar:
1. **O prompt** (o que o usuário pediu, mais o contexto do sistema).
2. **As tools certas, bem implementadas** (fazem o que prometem, retornam dados úteis).
3. **As descrições das tools** (claras o suficiente pra o modelo saber quando usar cada uma).
