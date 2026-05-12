# Poupix · Handbook do domínio

Este documento descreve as entidades, módulos e regras de negócio do Poupix — sistema pessoal de gestão financeira. Usado pela tool `search_docs` do MCP via RAG.

## Visão geral

Poupix é um sistema de gestão financeira pessoal. Usuários cadastram **transações** (entradas e saídas), associadas a **actors** (pessoas, empresas, categorias). Transações podem ser divididas em **subtransações** quando há múltiplos itens (ex: uma compra com itens em categorias diferentes).

## Módulos

### `userdata`

Gerencia identidade do usuário.

**Entidades:**

- **`User`**: usuário do sistema. Identificado por email único. Pode ter um perfil associado.
- **`Profile`**: dados complementares do usuário (nome, foto, preferências).

### `transactions`

Coração do sistema. Cobre transações financeiras e seus participantes.

**Entidades:**

- **`Actor`**: representa quem participou da transação — pode ser uma pessoa ("João"), empresa ("Mercado X"), ou categoria abstrata ("Salário"). Cada Actor pertence a um único User.
- **`Transaction`**: registro de uma transação financeira. Tem valor, descrição livre, data, e referência ao Actor principal.
- **`SubTransaction`**: subdivisão de uma Transaction em itens individuais. Útil quando uma compra mistura categorias (ex: supermercado com alimentos + produtos de limpeza).

### `ai`

Módulo que encapsula integrações com modelos. Tem services pra chamar OpenAI e Google Gemini. Usa pgvector pra armazenar embeddings.

### `file_reader`

Lê extratos bancários em PDF e Excel. Extrai transações automaticamente.

## Regras de negócio importantes

1. **Toda transação pertence a um usuário** (`user_id`). Queries de leitura devem sempre filtrar por usuário relevante quando relevante.

2. **SubTransactions sempre somam o valor total da Transaction pai.** Se você fizer SELECT de subtransactions, certifique-se de não somar com a parent — daria valor em dobro.

3. **Actors são por usuário.** O mesmo nome ("Mercado X") pode existir como Actor em dois usuários diferentes, independentes.

4. **Soft delete:** `Transaction` e `Actor` herdam de `SoftDeleteModel`. Há uma coluna `deleted_at`. **Sempre filtrar `WHERE deleted_at IS NULL`** ao listar dados ativos.

5. **Datas:** `Transaction.date` é a data efetiva da transação (quando foi feita, não quando foi registrada). `created_at` e `updated_at` são timestamps de gestão.

## Consultas típicas que o sistema atende

- "Quanto gastei esse mês por categoria?"
- "Quais foram minhas maiores transações em janeiro?"
- "Qual o saldo do mês até agora?"
- "Quem são os Actors com quem mais transaciono?"
- "Quantas SubTransactions tenho pendentes de classificação?"

## Glossário

- **Transação**: movimentação financeira (saída ou entrada).
- **Actor**: parte envolvida na transação.
- **SubTransaction**: linha-item dentro de uma transação composta.
- **Soft delete**: registro marcado como deletado mas mantido fisicamente no banco.
