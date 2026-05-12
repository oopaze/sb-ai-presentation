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
