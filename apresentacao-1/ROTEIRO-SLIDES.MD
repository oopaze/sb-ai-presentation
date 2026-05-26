# Roteiro de Slides — IA na Rotina do Sítio Barreiras

**Duração:** 50 min apresentação + 10 min Q&A
**Audiência:** Dono, gerente do núcleo, auditores, comunicação/marketing
**Objetivo:** Desmistificar IA + entregar 2-3 usos concretos por perfil

---

## BLOCO 1 — ABERTURA (5 min)

### Slide 1 — Capa
- **Título:** Inteligência Artificial no Dia-a-Dia
- **Subtítulo:** O que é, de onde veio, e como ela pode trabalhar pra você
- Nome do apresentador + data
- Logo Sítio Barreiras

### Slide 2 — Pergunta-âncora
- **Título grande:** "Quem aqui já usou ChatGPT essa semana?"
- Sub: "Pra quê?"
- *Fala:* deixar a sala responder 30s, anotar 2-3 usos no flipchart/quadro

### Slide 3 — Promessa
- **Título:** O que você leva daqui hoje
- 3 bullets:
  - Entender o que é IA (sem virar engenheiro)
  - Saber **quando** usar e quando **não** usar
  - Sair com 2-3 usos concretos pro seu trabalho

### Slide 4 — Por que agora?
- Imagem grande: gráfico de adoção
- **100 milhões de usuários em 2 meses** (ChatGPT, 2022)
- Comparativo: Instagram levou 2,5 anos; TikTok, 9 meses
- *Fala:* não é mais "futuro" — é presente já dentro das empresas

---

## BLOCO 2 — VOLTA HISTORIOGRÁFICA (8 min)

### Slide 5 — Divisor
- **180 anos de uma ideia**
- Subtítulo: "A IA não nasceu em 2022"

### Slide 6 — 1843 · Ada Lovelace
- Foto de Ada + ilustração da Máquina Analítica
- Bullet único: **"Enquanto todos viam uma calculadora, Ada viu uma máquina que pensa."**
- Rodapé: primeiro algoritmo da história — antes do computador existir

### Slide 7 — 1950 · Alan Turing
- Foto de Turing
- **"Se você não consegue diferenciar de um humano, é inteligente."**
- O Teste de Turing — definição que usamos até hoje

### Slide 8 — 1956 · Dartmouth
- John McCarthy + conferência
- **Nasce o termo "Inteligência Artificial"**
- Aposta da época: "20 anos para máquinas agirem como humanos"
- *(spoiler: levou 66)*

### Slide 9 — 1970-90 · Altos e baixos
- Linha do tempo visual:
  - 1970 — Bots de xadrez batem humanos amadores
  - 1974 — **Inverno da IA** (governos cortam verba)
  - 1997 — **Deep Blue** vence Kasparov
  - 2011 — **IBM Watson** vence no Jeopardy *(primeira vez que IA entende linguagem natural bem)*

### Slide 10 — 2022 · O estouro
- Imagem do ChatGPT na primeira tela
- **Por que ESSE chatbot virou o jogo, e não os anteriores?**
- *Fala:* gancho para o próximo bloco — a resposta está na arquitetura chamada Transformer

---

## BLOCO 3 — O QUE É IA, AFINAL? (10 min)

### Slide 11 — Divisor
- **IA não é uma coisa só**
- Subtítulo: existem 3 grandes famílias
- *Fala:* "Vou apresentar cada família com exemplos do dia-a-dia. **Mais à frente** vou trazer 4 problemas reais — alguns nossos, outros típicos do setor — pra ver qual família resolve cada um."

### Slide 12 — Família 1 · ML Clássico
- **"IA que aprende com planilha e segue regra matemática"**
- Quando usa: previsão de valor, classificação, agrupamento, **otimização**
- Exemplos do dia-a-dia:
  - Previsão de vendas e demanda
  - Score de crédito
  - Detecção de fraude em transações
  - Agrupamento de clientes por perfil
  - **Otimização de rotas de entrega**
- *Visual:* ícone de planilha + grafo com pontos conectados

### Slide 13 — Família 2 · Deep Learning
- **"IA que aprende com muito dado e GPU"**
- Quando usa: imagem, voz, padrões complexos no mundo físico
- Exemplos do dia-a-dia:
  - Reconhecimento facial do celular
  - Transcrição automática de áudio
  - Filtros do Instagram
  - Câmeras de portaria que reconhecem veículo
  - Diagnóstico médico por imagem
- *Visual:* ícone de câmera + microfone

### Slide 14 — Família 3 · IA Moderna (Transformers)
- **"IA que entende e gera linguagem"**
- Quando usa: texto, conversação, análise de documentos, geração de conteúdo
- Exemplos do dia-a-dia:
  - ChatGPT, Claude, Gemini
  - Tradução automática (DeepL, Google Tradutor moderno)
  - Resumo de documentos longos
  - Geração de imagem por texto (DALL-E, Midjourney)
- *Visual:* balão de fala
- **É aqui que mora o ChatGPT — e é aqui que tem mais ganho rápido pra todo mundo na sala**

### Slide 15 — Qual família resolve qual problema? (genérico)
- Tabela com exemplos típicos:

| Problema | Família certa | Por quê |
|---|---|---|
| Prever venda do próximo mês | **ML Clássico** | Previsão de série temporal |
| Detectar fraude em transações | **ML Clássico** | Padrão matemático em dados |
| Otimizar rotas de entrega | **ML Clássico** | Problema de grafo / otimização |
| Reconhecer placa de carro em foto | **Deep Learning** | Visão computacional |
| Transcrever uma reunião gravada | **Deep Learning** | Áudio → texto |
| Resumir 50 páginas de contrato | **Transformers** | Linguagem |
| Gerar legenda pra Instagram | **Transformers** | Geração de texto |
| Traduzir um e-mail | **Transformers** | Linguagem |

- *Fala:* "Auditor não precisa decorar nomes — precisa saber que **previsão de fraude ≠ resumir contrato**. Daqui a pouco vamos olhar isso aplicado em **4 casos da nossa casa**."

---

## BLOCO 4 — POR QUE O CHATGPT VIROU O JOGO (8 min)

### Slide 16 — Divisor
- **Por dentro do ChatGPT**
- Subtítulo: 3 ideias que mudaram tudo

### Slide 17 — Ideia 1 · Attention
- **"A IA tem um holofote"**
- Em cada frase, ela decide o que é importante e o que é só passagem
- Analogia: você lendo um contrato — não lê palavra por palavra com igual atenção; foca em prazos, valores, partes
- *Visual:* frase com palavras-chave destacadas em amarelo

### Slide 18 — Ideia 2 · Embeddings
- **"Texto vira coordenadas num mapa"**
- Palavras parecidas ficam **perto** no mapa
- Visual essencial: gráfico 2D com:
  - "auditoria" e "fiscalização" → próximas
  - "auditoria" e "pizza" → distantes
- *Fala:* isso é a base da busca inteligente — você pesquisa por *significado*, não por palavra exata
- **Guarda essa ideia** — daqui a pouco vou mostrar um projeto nosso (MCP de banco) que usa exatamente isso: quando você pergunta *"clientes que reduziram volume"*, o sistema acha a tabela certa de vendas porque "volume" e "vendas" estão perto nesse mapa.

### Slide 19 — Ideia 3 · LLM
- **Large Language Model**
- Modelo gigantesco treinado em ~toda a internet pública até uma certa data
- Ordem de grandeza: bilhões de parâmetros, trilhões de palavras lidas
- Custou centenas de milhões de dólares pra treinar
- *Fala:* por isso é caro — e por isso a Microsoft pagou US$ 13 bi pela OpenAI

### Slide 20 — ⚠️ CUIDADOS (slide importante)
- **3 verdades inconvenientes:**
  - **Não é determinística** — mesma pergunta pode ter resposta diferente
  - **Inventa com confiança (alucinação)** — auditor: SEMPRE confira fonte, número e data
  - **Não faz conta confiável** — pra cálculo, peça pra ela usar a calculadora interna (Python)
- *Visual:* ícone de aviso em vermelho — esse slide a plateia precisa LEMBRAR
- *Fala:* "Esses 3 cuidados não são abstratos. Daqui a pouco, em cada um dos casos da nossa casa, eles vão reaparecer. Por isso vale gravar agora."

---

---

## BLOCO 4.5 — NA NOSSA CASA (10 min)

### Slide 20a — Divisor
- **Tudo isso aplicado aqui**
- Subtítulo: 4 problemas, 4 famílias, 1 mensagem
- *Fala:* "Vimos a teoria. Agora deixa eu mostrar **4 problemas concretos** — alguns reais nossos, um típico do setor — e qual família resolve cada um. Esses casos vão preparar o terreno pra demo logo em seguida."

### Slide 20b — Caso 1 · Roteirização de frota de entregas 🚚
*(família: ML Clássico)*

- **Cenário típico em qualquer distribuidora:** programar entregas pro Brasil inteiro — vários motoristas, vários destinos, prazos, combustível, janelas do cliente.
- **A pergunta natural:** *"posso pedir pro ChatGPT planejar isso?"*
- **A resposta honesta: não.**
- **Por que o ChatGPT falha aqui:**
  - **Alucina** distâncias e horários
  - Não conhece trânsito real, pedágio, restrição de caminhão
  - Não faz **otimização matemática** confiável
- **A solução certa é ML Clássico:** algoritmos de grafo + otimização (**VRP — Vehicle Routing Problem**)
- **Ferramentas prontas:**
  - Google OR-Tools (gratuito)
  - Routific, OptimoRoute, Onfleet (SaaS)
- **Onde o ChatGPT volta a ser útil:** depois que o otimizador rodou, ChatGPT escreve briefing do motorista, gera relatório semanal pra gestão.
- **Lição:** *cada problema tem sua família. Forçar tudo no ChatGPT é martelo pra apertar parafuso.*

### Slide 20c — Caso 2 · Portal automático das carretas 🚛
*(família: Deep Learning — Dante + Marcos)*

- **O que o Dante e o Marcos colocaram em pé:**
  - Compraram câmeras que **já vêm com Deep Learning embarcado**
  - Integraram com a abertura do portal
  - Carreta chega → câmera reconhece → portal abre sozinho
- **Por que isso é Deep Learning (mesmo sem ter treinado nada):**
  - A câmera tem, por dentro, modelo já treinado em milhões de imagens
  - Reconhecer "isso é um veículo grande" não tem regra de planilha — depende de luz, ângulo, sujeira, clima
  - É o mesmo tipo de IA que reconhece seu rosto no celular
- **A lição mais subestimada desse caso:**
  - **Você não precisa construir IA pra usar IA.** Boa parte do valor vem de **escolher e integrar a solução certa**.
  - O trabalho aqui foi **discernimento + integração + operação** — não construção de modelo.
  - Vale pra todo mundo na sala: na maioria dos casos, integrar IA pronta resolve.
- *Gancho:* "Se o Dante e o Marcos quiserem, podem contar como foi essa experiência de integrar — qual câmera escolheram, o que deu trabalho, o que não esperavam."

### Slide 20d — Caso 3 · MCP de consultas ao banco 💼
*(família: Transformers — eu + tech lead)*

- **O que estamos construindo:**
  - Uma "ponte" (chamada **MCP**) que conecta o ChatGPT direto ao banco da empresa
  - Gerente faz uma pergunta de negócio em português → IA consulta os dados, **analisa**, e devolve em português

- **O salto que isso representa pra gerência (a parte mais importante do slide):**
  - **Antes:** gerente recebia relatório, gastava horas lendo planilha, tentando enxergar padrão, montando slide manualmente pra próxima reunião
  - **Depois:** gerente **conversa com os dados** — pede insight, pergunta o "porquê" daquele número, pede comparação com período anterior, pede recomendação pra apresentar

- **O que muda na prática:**
  - **Não é mais "ver o número"** — é **entender o número**
  - **Não é mais "abrir o relatório"** — é **fazer a pergunta certa pro negócio**
  - **Não é mais "preparar a reunião"** — é **chegar com insight pronto pra decisão**
  - Reuniões da gerência viram **mais curtas e mais assertivas**, porque chegam com análise feita, não com planilha aberta

- **Trava de segurança:** **só leitura.** A IA não pode alterar dado. Garantia técnica, não promessa.
- **Conexão com a teoria:** lembra dos *embeddings* (slide 18)? É o motor disso — "volume" e "vendas" ficam perto no mapa.
- *(esse caso vira a DEMO 3 do próximo bloco)*

### Slide 20e — Caso 4 · Comunicação e marketing ✍️
*(família: Transformers — Projetos + conectores + geração de imagem)*

- **O contexto:** comunicação e marketing produzem o tempo todo — post pra Instagram, e-mail pra cliente, banner, panfleto, legenda, resposta no DM. Cada peça é a cara da empresa.

- **Frente 1 · ChatGPT com Projeto e conectores (texto)**
  - **Projeto com guia de marca** — instruções fixas com tom, paleta, valores e exemplos aprovados. IA passa a escrever **no estilo do Sítio Barreiras**, não estilo genérico de internet.
  - **Conectores (Google Drive / OneDrive)** — campanhas antigas, briefings e referências disponíveis sem precisar colar nada.
  - **Adaptação de formato** — uma ideia vira versão pra Instagram, e-mail, WhatsApp, panfleto, site.

- **Frente 2 · Geração de imagem no próprio ChatGPT**
  - **DALL-E / GPT-4o nativo** — descreve em português, sai a imagem. Ilustração, capa, mockup, variação de paleta, cenário com banana, ícones — em segundos.
  - **Iteração conversacional** — "agora deixa o fundo mais claro", "muda a banana pro lado direito", "mesma cena mas em estilo aquarela" — sem precisar refazer do zero.
  - **Geração de variações** — 4 opções da mesma ideia pra escolher antes de levar pro Photoshop/Canva.

- **Frente 3 · Conectar o ChatGPT às ferramentas que o time já usa (MCP do Canva)**
  - **A ideia:** o time não troca de aplicativo. **O ChatGPT é que vai até o Canva** — através de um conector chamado MCP — e mexe na arte por lá.
  - **Casos práticos que o time pode pedir no chat:**
    - *"Pega o mockup do post da safra do mês passado no Drive e refaz com a colheita dessa semana"*
    - *"Revisa o texto desse banner no Canva, deixa mais direto e corrige a pontuação"*
    - *"Melhora o contraste de cor desse layout, o título tá ficando ilegível"*
    - *"Gera 3 variações da mesma capa com paletas diferentes"*
  - **Por que isso muda o jogo:** o time deixa de **abrir → editar → exportar → mandar pra revisão**. Conversa com a IA, ela puxa do Drive, edita no Canva, devolve pronto pra revisão humana.
  - **Importante:** revisão humana **continua obrigatória** — IA muda o atalho, não a regra de qualidade.

- **A regra de ouro (vale pra qualquer time que publica externamente):**
  - IA é **rascunho**, não publicação
  - Toda peça passa por **revisão humana** antes de sair
  - Imagem gerada: confere dedo, texto, logo
  - Número, data, nome próprio: confirma em segundo lugar

- **Lição:** *o ganho não é trocar Photoshop por IA. É **encurtar do nada até o rascunho** — o que sobra de tempo vira polimento e voz da marca.*

### Slide 20f — Resumo: a tabela "aqui em casa"
- Visual: a mesma tabela genérica do slide 15, agora com os casos da casa em cima

| Problema da nossa casa | Família | Estado |
|---|---|---|
| Resumir ata da diretoria, e-mails, contratos | **Transformers (ChatGPT)** | Acessível pra todo mundo hoje |
| Gerente perguntando dados ao banco | **Transformers + MCP** | Em construção — eu + tech lead |
| Portal automático por câmera | **Deep Learning** | Em operação — Dante + Marcos |
| Marketing com voz da marca | **Transformers + Projetos** | Próximo passo proposto |
| Roteirização de frota (case típico) | **ML Clássico** | Ferramenta certa: otimizador, não ChatGPT |

- *Fala fechando:* "A pergunta certa nunca foi 'usar IA?'. É '**qual IA pra cada problema?**'. Agora vamos ver isso ao vivo."

---

## BLOCO 5 — DEMO AO VIVO (14 min)

### Slide 21 — Divisor
- **Vamos sair do slide**
- *Trocar pra tela do ChatGPT em tela cheia*

### DEMO 1 — Pra marketing/comunicação · texto (3 min)
- Caso: brief curto de campanha
- Prompt: *"Gere 5 variações de legenda pra Instagram, tom institucional, até 200 caracteres, com call-to-action."*
- Mostrar **iteração**: "agora 5 variações com tom mais leve"

### DEMO 2 — Marketing · Canva + Drive integrados ao ChatGPT (4 min) 🎨 *foco em comunicação e marketing*
- *Pré-requisito:* MCP do Canva conectado + conector do Google Drive ativos no ChatGPT Plus
- **Premissa:** mostrar que o time não precisa abrir o Canva pra editar arte simples — pede no chat
- **Sequência sugerida pra demo:**
  1. *"No Drive, busca os mockups da campanha XYZ do mês passado."* → ChatGPT lista
  2. *"Pega esse mockup específico e refaz a capa com a colheita dessa semana."* → Canva devolve nova versão
  3. *"Revisa o texto do banner — quero mais direto e sem erros."* → IA edita texto no próprio mockup
  4. *"Gera 3 variações com paletas diferentes."* → 3 opções pra escolher
- **Pontos a destacar enquanto demonstra:**
  - Não saí do ChatGPT em momento nenhum
  - O time não perde o **histórico criativo** (mockups antigos do Drive viram referência)
  - O Canva continua sendo a ferramenta — a IA só **conversa** com ela
  - **Revisão humana antes de publicar** — IA cuida do trabalho repetitivo, profissional cuida do acabamento
- *⚠️ Plano B se a integração falhar ao vivo:* gravar um vídeo curto da sequência funcionando antes da apresentação como backup.

### DEMO 3 — MCP de queries no banco (4 min) 🎯 *foco na gerência*
- *Trocar pro ChatGPT com o MCP de leitura do banco conectado*
- **Premissa:** mostrar que o ChatGPT, quando tem ponte com os dados, deixa de ser "buscador de número" e vira **analista de plantão da gerência** — que entrega insight pronto pra reunião, não planilha pra ler.
- **Sequência sugerida (do número solto até a apresentação pronta):**
  1. **Pergunta base de negócio:** *"Quais clientes reduziram volume de compra esse mês comparado aos últimos 3 meses, e em quanto?"* → tabela
  2. **Insight (o pulo do gato):** *"Olhando esses dados, o que você consegue identificar de padrão? Por que essa queda pode estar acontecendo?"* → análise em português
  3. **Recomendação:** *"Me dá 3 prioridades de ação pra próxima reunião de gerência com base nesses dados."* → bullets prontos
  4. **Empacotar pra reunião:** *"Monta um slide de 1 página com o gráfico, o diagnóstico e as 3 prioridades, em tom executivo."* → apresentação rascunho
- **Pontos a destacar enquanto demonstra:**
  - **A gerência saiu de "ler relatório" pra "conversar com os dados"** — em 4 perguntas, chegou de pergunta crua à apresentação pronta
  - **Só leitura** — IA não altera nada (trava no MCP)
  - **A IA não inventa** os números — consulta o banco. Insight e recomendação **precisam** de revisão do gerente (são interpretação, não fato)
  - **Em português, sem SQL** — ninguém aprende linguagem de banco
- *Fala fechando:* "Isso aqui não é 'usar IA pra ver dado mais rápido'. É **mudar o trabalho da gerência** — de quem prepara reunião pra quem **decide na reunião**. E é o Sítio Barreiras subindo do Nível 1 pro Nível 3 da escada que vou mostrar daqui a pouco — em um único projeto."

### DEMO 4 — Projetos do ChatGPT (3 min)
- Mostrar como criar um Projeto:
  - Instruções fixas ("você é assistente da auditoria do Sítio Barreiras…")
  - Arquivos anexados (políticas, modelos de relatório)
- *Fala:* esse recurso muda mais o dia-a-dia do que qualquer prompt mágico, e é o caminho de entrada de cada área pro Nível 3

### Slide 22 — Voltar pro slide
- Foto da tela do ChatGPT congelada
- **"Isso foi com 4 prompts. Imagine o que dá pra fazer em 4 semanas."**

---

## BLOCO 6 — COMO USAR BEM (5 min)

### Slide 23 — Receita do bom prompt
- **5 ingredientes:**
  1. **Contexto antes da pergunta** — "sou auditora do Sítio Barreiras, preciso…"
  2. **Diga o formato da resposta** — bullets, tabela, e-mail formal
  3. **Mostre um exemplo** quando puder
  4. **Itere** — primeira resposta raramente é a final
  5. **Confira fontes** — todo número, data ou citação

### Slide 24 — Comparativo de prompt
- Lado a lado:
  - ❌ **Ruim:** "me ajuda com um e-mail"
  - ✅ **Bom:** "Escreva um e-mail formal para um fornecedor cobrando atraso na entrega do pedido #1234, previsto pra ontem. Tom firme mas cordial. Até 6 linhas."
- **Segundo comparativo — pensando na equipe de comunicação:**
  - ❌ **Ruim:** "faz um post pra Instagram"
  - ✅ **Bom:** "Crie 3 legendas de Instagram pro Sítio Barreiras anunciando a colheita de banana-prata dessa semana. Tom acolhedor e regional, sem gírias urbanas, até 150 caracteres, terminando com call-to-action pra DM."
- *Fala:* a diferença de qualidade é gritante — e essa diferença é o que separa a IA virar **apoio real** vs **gerador de texto genérico que ainda dá trabalho de consertar**

### Slide 25 — Quando NÃO usar IA (especificamente o ChatGPT)
- ❌ Cálculo financeiro/contábil sem validação
- ❌ Decisão final em diligência/auditoria (use como rascunho)
- ❌ Dados sensíveis sem política da empresa aprovando
- ❌ Quando você não tem como conferir a resposta
- ❌ **Problemas matemáticos de otimização** — voltando ao **case da roteirização (slide 12a)**: o ChatGPT vai te dar uma resposta plausível e errada. A solução certa é outra família de IA + ferramenta de otimização.
- ❌ **Visão computacional em tempo real** — não peça pro ChatGPT "olhar" a câmera do portal. Esse é o domínio do Dante e do Marcos (slide 13a).
- *Fala fechando:* "A maturidade de quem usa IA não é usar pra tudo — é saber quando **não** usar."

---

## BLOCO 7 — APLICATIVOS E CONECTORES (5 min)

### Slide 26 — Além do site
- **O ChatGPT está em todo lugar**
- 4 ícones grandes:
  - **App desktop** — atalho global, "explica essa planilha na tela"
  - **App celular** — voz a caminho do escritório
  - **Anexos** — PDF, Excel, imagens
  - **Conectores** — Google Drive, SharePoint, OneDrive
- **+ um quinto, sob medida:**
  - **MCP customizado** — quando o conector pronto não existe, a empresa **constrói o próprio**. É exatamente isso que a tech lead e eu estamos fazendo pro banco de dados do Sítio Barreiras (slide 14a / Demo 4).
- *Fala:* "Os 4 primeiros vocês ativam essa semana. O quinto é o caminho de médio prazo — e já está em construção."

### Slide 27 — Demo rápida (se sobrar tempo)
- Mostrar atalho global do app desktop
- Captura de tela → "o que essa planilha está mostrando?"

### Slide 28 — Limites de privacidade
- *(slide curto mas importante)*
- Conta Plus pessoal: OpenAI **pode** usar suas conversas pra treinar (configurável)
- Conta Team/Enterprise: **não** usa pra treinar
- **Antes de colar dado de cliente/auditoria:** alinhar com o dono / tech lead
- **Como a arquitetura ajuda a segurança** (gancho pra confiança):
  - O MCP do banco (slide 14a) foi projetado **só leitura** — não foi promessa, foi trava no código. Segurança que vem do desenho, não da boa vontade.
  - Esse é o padrão que a tech lead e eu queremos pra qualquer integração de IA daqui pra frente.
- *Fala:* "Ainda não temos política aqui — vamos construir juntos. E o jeito de construir é começando pelos projetos que já estão em andamento."

---

## BLOCO 8 — FECHAMENTO (5 min)

### Slide 29 — A mudança maior
- Quote grande:
- **"Antes você era o aluno resolvendo a prova. Agora você é o professor escrevendo as provas — e conferindo as respostas."**
- *Fala:* o trabalho não some, ele sobe de nível.

- **E tem outra mudança, ainda maior, que vem em cima dessa:**
- Quote secundário:
- **"E o professor agora pode ter 10 alunos resolvendo 10 problemas ao mesmo tempo."**
- *Fala (paralelo histórico — vale contar):*
  - "Lembra do filme do Stephen Hawking, *A Teoria de Tudo*? Os físicos da época faziam isso na mão: pegavam um problema enorme da física, **dividiam entre vários pesquisadores**, cada um focava em estudar uma parte, e depois juntavam as respostas. Era um luxo — você precisava ter dezenas de cérebros disponíveis ao mesmo tempo."
  - "Hoje, qualquer pessoa nessa sala pode fazer a mesma coisa **sozinha**. Você divide o problema em 10 perguntas, joga cada uma pra uma sessão de IA, e fica só com o papel de **corrigir, escolher e juntar**."
  - "Não é mais sobre ter braço. É sobre saber **dividir o problema certo** e **avaliar a resposta certa**."
- **O que isso significa pro Sítio Barreiras:**
  - Auditor pode "delegar" a leitura de 10 contratos em paralelo, e usar o tempo dele pra desafiar os 10 resumos
  - Comunicação pode pedir 10 abordagens de campanha simultâneas, e usar o olhar dele pra escolher e refinar a vencedora
  - Gerência pode pedir 10 cortes diferentes do mesmo dado, e perguntar qual conta a história mais relevante
  - É o que vai ser o Nível 5 da escada que vimos — só que **uma versão simplificada já está acessível hoje**, com 10 abas do ChatGPT abertas.

- **Tradução por perfil presente na sala:**
  - **Gerência** → menos tempo **lendo relatório e montando slide**, mais tempo **chegando na reunião com insight pronto e decisão** na ponta da língua (Demo 3)
  - **Comunicação** → menos tempo travada na página em branco, mais tempo **revisando a voz da marca**
  - **TI (Dante e Marcos)** → menos tempo programando "do zero", mais tempo **escolhendo e integrando** as ferramentas de IA certas
  - **Auditoria** → menos tempo lendo norma linha-a-linha, mais tempo **desafiando o resumo da IA**
  - **Dono** → menos tempo perseguindo número, mais tempo **decidindo com o número na mão**

### Slide 30 — Compromisso da sala
- **Pergunta direta a cada perfil presente:**
  - Dono → "o que você vai testar essa semana?"
  - Gerente → idem
  - Auditor → idem
  - Marketing → idem
- *Dinâmica:* 1 minuto por pessoa, anotar no flipchart

### Slide 30a — Divisor: "Onde estamos como empresa?"
- **A IA tem níveis de uso — e a maioria das empresas (incluindo a nossa) está só no primeiro**
- *Fala:* "Vou mostrar uma escada de 5 degraus. Sirva pra você descobrir onde seu time está hoje e o que vem depois."

### Slide 30b — A escada dos 5 níveis (visual de degraus)
- Visual: 5 degraus subindo, com ícone por degrau

| Nível | Como é o uso | Exemplo |
|---|---|---|
| **1. Copia e cola** | Pessoa pergunta no ChatGPT, copia a resposta de volta pro trabalho | "ChatGPT, me escreve esse e-mail" → copia → cola no Outlook |
| **2. Integrado ao fluxo** | IA dentro da ferramenta de trabalho, sem trocar de tela | Copilot dentro do Word; Codex dentro do VS Code |
| **3. Conhece o contexto** | IA tem acesso aos documentos, padrões e histórico da empresa | Projeto do ChatGPT com normas; assistente que leu todo o repositório |
| **4. Agente que executa** | IA não só responde — ela age: abre tickets, manda e-mails, gera relatórios | Bot que lê e-mail de cliente e abre ticket no sistema sozinho |
| **5. Múltiplos agentes** | Vários agentes especializados trabalhando juntos, coordenados | Agente-PO escreve história, agente-QA gera teste, agente-dev implementa |

### Slide 30c — Onde está o Sítio Barreiras hoje
- Visual: a mesma escada, com marcadores coloridos mostrando cada área

| Área | Nível atual | Como sabemos |
|---|---|---|
| **Engenharia (devs)** | Nível 2-3 | Usam Codex no editor, mas tickets/PRs/changelogs ainda manuais |
| **Gerência** | Nível 1 → **3 em construção** | Hoje copia-cola; o **MCP de banco** (eu + tech lead) leva direto pro Nível 3 |
| **TI / Infra** | **Nível 2-3 pontual** | **Portal automático** (Dante + Marcos): integraram câmeras com Deep Learning embarcado — Sítio Barreiras já tem IA além de ChatGPT em operação |
| **PO / Produto** | Nível 1 | ChatGPT pra escrever história, mas digitada manualmente no Jira |
| **QA / Testers** | Nível 1 | ChatGPT pra ideias de caso de teste, copiadas pra ferramenta |
| **Marketing / Comunicação** | Nível 1 | ChatGPT pra texto, copiado pro Instagram/site — sem Projeto, sem guia de marca embutido |
| **Auditoria** | (ainda não usa estruturado) | — |

- *Fala honesta:* "Não é crítica. Nível 1 é onde quase toda empresa começa. **Mas vocês já estão subindo em duas frentes sem terem se dado conta:** o portal automático do Dante e do Marcos e o MCP do banco que a tech lead e eu estamos construindo. Esses dois projetos são a prova de que o Sítio Barreiras já está saindo do Nível 1."

### Slide 30d — Próximo degrau por área (60-90 dias)

| Área | Próximo degrau | Como dar | Quem já está nessa |
|---|---|---|---|
| **Engenharia** | Fechar Nível 3 → começar Nível 4 | IA gera descrição de PR/changelog; agente faz bump de dependência sozinho | Tech lead + eu, em discussão |
| **Gerência** | Subir pro Nível 3 (saltando o 2) | **MCP de leitura do banco** + Projeto do ChatGPT com modelos de ata, relatório, OKR | **Eu + tech lead** (em construção) |
| **TI / Infra** | Consolidar Nível 2-3 | Portal em produção; depois replicar a **abordagem de integrar IA pronta** em outras frentes (ex.: câmera com contagem de frutas, leitor de placa de carreta, sensor com detecção de anomalia) | **Dante + Marcos** (em andamento) |
| **PO / Produto** | Subir pro Nível 2-3 | Projeto com template de história + critério de aceite + glossário. *Bônus:* MCP do Jira → IA abre a história já no ticket | A definir — proponho conversar com a tech lead |
| **QA / Testers** | Subir pro Nível 2-3 | Projeto com casos de teste antigos + critério → IA gera plano consistente com o padrão da casa | A definir |
| **Marketing** | Subir pro Nível 2-3 | Projeto com guia de marca, tom de voz, exemplos aprovados → IA gera no estilo da casa | A definir — preciso de meia hora com o time |
| **Auditoria** | Entrar no Nível 1 com segurança | Política de dados primeiro; depois Projeto com normas internas | A definir com o dono |

- *Fala:* "Repara na coluna da direita — **quase metade já tem alguém puxando.** O resto é mais conversa do que tecnologia."

### Slide 30e — A grande mudança
- Quote grande:
- **"Subir um degrau não é usar mais IA. É deixar de copiar e colar."**
- 3 bullets curtos:
  - Pare de trocar de tela
  - Pare de explicar a empresa toda vez
  - Pare de aceitar a primeira resposta genérica
- *Fala:* "A diferença entre o Nível 1 e o Nível 3 não é a IA — é **como a empresa empacota o conhecimento dela** pra IA usar."

### Slide 30f — ⚠️ Nível 4 e 5 não são pra agora
- *(slide curto, mas importante pra não criar expectativa errada)*
- **Pré-requisitos pra agente (Nível 4):**
  - Processos documentados (o agente precisa de regras claras)
  - Validação automática (alguém — humano ou sistema — precisa conferir)
  - Política de "o que agente pode fazer sozinho"
- **Multi-agente (Nível 5):** só faz sentido depois de 6+ meses operando bem no Nível 4
- *Fala:* "Quem pula direto pro Nível 4 sem fazer o Nível 3 cria caos automatizado."

### Slide 31 — Próximos passos
- 3 bullets:
  - Grupo/canal pra trocar prompts que funcionaram
  - Política de uso de IA (em construção, com tech lead)
  - Sessão de aprofundamento daqui a 30 dias — **por área** (cada núcleo no seu próximo degrau)

### Slide 32 — Obrigado + Q&A
- Contato
- QR code com o material
- **"Perguntas?"**

---

## APÊNDICE TÉCNICO (slides opcionais, mostrar se Q&A puxar)

### Slide A1 — RAG (Retrieval Augmented Generation)
- **"Como dar à IA acesso aos documentos da empresa sem retreinar"**
- Fluxo visual:
  1. Documentos da empresa → quebrados em pedaços → embeddings (vetores)
  2. Pergunta do usuário → vira vetor
  3. Sistema busca os pedaços mais parecidos
  4. IA responde **só com base nos pedaços recuperados**
- **Relação com o MCP do banco (slide 14a):** MCP e RAG são primos — MCP busca em **banco estruturado**, RAG busca em **documentos**. A tech lead e eu já discutimos: o próximo passo natural depois do MCP é um RAG de normas/procedimentos pra auditoria.
- Casos potenciais no Sítio Barreiras: assistente de auditoria que conhece TODA norma interna; assistente do PO que conhece todo histórico de tickets.

### Slide A2 — Agentes
- **"IA que executa ações, não só responde"**
- Exemplos: enviar e-mail, rodar relatório, consultar banco de dados
- Por que é diferente:
  - Tem **ferramentas** (funções) que pode chamar
  - Tem **memória** entre passos
  - Precisa **validação e retry** — porque não é determinística
- **O MCP do banco é o "agente embrionário" do Sítio Barreiras:** hoje ele só lê. O próximo passo lógico (mas com muita cautela) seria deixar a IA **executar ações** — por exemplo, abrir ticket no Jira, mandar relatório semanal pra gerência, agendar reunião. Isso é Nível 4 da escada (slide 30b) e exige a política de dados + validação automática que ainda não temos.

### Slide A3 — O novo papel do profissional
- Frase do `CONHECIMENTO-ADQUIRIDO.MD`:
- **"Foco mudou de fazer-funcionar para metrificar-o-output"**
- Auditor: menos tempo lendo, mais tempo desafiando o resumo
- Marketing: menos tempo escrevendo, mais tempo curando voz da marca
- Gestor: menos tempo compilando, mais tempo decidindo

---

## CHECKLIST DE PREPARAÇÃO (pra você, não pros slides)

- [ ] Ata de reunião de exemplo (sem dado sensível) pronta no clipboard
- [ ] Trecho de norma/regulamento (público) pronto
- [ ] Brief de campanha de exemplo pronto
- [ ] Projeto do ChatGPT pré-criado com instruções e 1-2 arquivos públicos
- [ ] App desktop instalado e logado
- [ ] Testar internet do local **antes**
- [ ] Slide 28 (privacidade) alinhado com tech lead — confirmar o que pode dizer
- [ ] Flipchart/quadro pro Bloco 8 (compromissos da sala)
- [ ] Backup: screenshots de cada demo, caso a internet caia
