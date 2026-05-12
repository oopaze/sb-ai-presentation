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

**Entidades e campos importantes:**

- **`Actor`**: representa quem participou da transação — pessoa, empresa ou categoria abstrata. Cada Actor pertence a um único User (`user_id`). Tem `name` e os timestamps padrão.
- **`Transaction`**: registro de uma transação financeira. Campos-chave:
  - `total_amount` (NUMERIC) — valor da transação. **Não existe `amount` nem `value`.**
  - `transaction_type` (TEXT) — `'incoming'` ou `'outgoing'`.
  - `due_date` (DATE) — data efetiva/de vencimento da transação. **Não existe `date` simples.**
  - `paid_at` (TIMESTAMPTZ, nullable) — quando foi pago/efetivado.
  - `actor_id` (FK) — quem é o outro lado.
  - `category` (TEXT) — categoria livre.
  - `is_salary` (BOOL), `is_recurrent` (BOOL), `recurrence_count` (INT), `installment_number` (INT) — flags para salário, recorrência, parcelas.
  - `main_transaction_id` (FK auto-referencial) — quando esta é uma parcela, aponta para a transação "pai".
  - `file_id` (BIGINT, nullable) — extrato de onde veio (se aplicável).
  - Transaction **não tem coluna `description`** — descrição vive em SubTransaction.
- **`SubTransaction`**: linha-item de uma Transaction composta (ex: supermercado com itens em categorias diferentes). Campos-chave:
  - `transaction_id` (FK) — pai obrigatório.
  - `actor_id` (FK, nullable) — actor específico desse item.
  - `description` (TEXT) — descrição da linha.
  - `user_provided_description` (TEXT) — versão que o usuário forneceu manualmente.
  - `amount` (NUMERIC) — valor desta linha.
  - Soft-delete (`deleted_at`).

### `ai`

Módulo que encapsula integrações com modelos. Tem services pra chamar OpenAI e Google Gemini. Usa pgvector pra armazenar embeddings.

### `file_reader`

Lê extratos bancários em PDF e Excel. Extrai transações automaticamente.

## Regras de negócio importantes

1. **Toda transação pertence a um usuário** (`user_id`). Queries de leitura devem sempre filtrar por usuário relevante quando relevante.

2. **SubTransactions sempre somam o valor total da Transaction pai.** Se você fizer SELECT de subtransactions, certifique-se de não somar com a parent — daria valor em dobro.

3. **Actors são por usuário.** O mesmo nome ("Mercado X") pode existir como Actor em dois usuários diferentes, independentes.

4. **Soft delete:** `Transaction` e `Actor` herdam de `SoftDeleteModel`. Há uma coluna `deleted_at`. **Sempre filtrar `WHERE deleted_at IS NULL`** ao listar dados ativos.

5. **Datas:** `Transaction.due_date` é a data efetiva da transação (quando foi paga ou está prevista pra ser). `paid_at` é quando foi efetivamente paga. `created_at` e `updated_at` são timestamps de gestão.

6. **Parcelamento e recorrência:** quando uma compra é parcelada, cria-se uma transação "pai" e várias filhas com `main_transaction_id` apontando pra ela e `installment_number` indicando 1/N, 2/N, etc. Para totalizar uma compra parcelada inteira, somar pelas filhas (não pelo pai — o pai pode ter `total_amount` zero).

7. **Tipo da transação:** `transaction_type` é `'outgoing'` (saída/despesa) ou `'incoming'` (entrada/receita). Use este campo para classificar — **não** confie no sinal de `total_amount`.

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
