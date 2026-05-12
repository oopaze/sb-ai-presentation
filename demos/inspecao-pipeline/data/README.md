# Dados mockados — inspeções de qualidade

80 linhas fictícias. Não usar pra inferências reais.

## Schema

| Campo | Tipo | Descrição |
|---|---|---|
| `id` | int | Identificador único da inspeção |
| `lote_id` | string | ID do lote (formato `Lxxxx`) |
| `inspetor` | string | Nome do inspetor (fictício) |
| `data` | date | Data da inspeção (YYYY-MM-DD) |
| `aparencia` | int 0–10 | Nota de aparência |
| `firmeza` | int 0–10 | Nota de firmeza |
| `calibre` | int 0–10 | Nota de calibre |
| `observacao_livre` | string | Texto livre do inspetor — é o que o pipeline analisa |

## Temas presentes nas observações

Pelo menos 8 ocorrências de cada:
- Ferida na casca (queda, manuseio errado)
- Calibre irregular
- Refrigeração inadequada
- Etiquetagem confusa
- Pinta preta (doença comum na banana)
- Sem ressalvas (lote bom)
