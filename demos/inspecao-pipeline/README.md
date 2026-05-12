# Demo · Pipeline de análise de inspeções (Caso C)

Pipeline em Python que ingere formulários de inspeção (texto livre + campos estruturados), gera embeddings, agrupa por tema e resume cada grupo via LLM. Dados mockados (não-reais).

## Setup

```bash
cd demos/inspecao-pipeline
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# Configurar key da OpenAI:
echo 'OPENAI_API_KEY=sk-...' > .env
```

## Rodar

```bash
python pipeline.py
```

Em menos de 2min produz um relatório markdown com grupos de não-conformidades, frequências e resumos.

## Estrutura

- `data/inspecoes.csv` — dados mockados (80 inspeções)
- `pipeline/ingest.py` — carrega CSV
- `pipeline/embed.py` — gera embeddings (OpenAI text-embedding-3-small)
- `pipeline/cluster.py` — KMeans com K escolhido por elbow
- `pipeline/summarize.py` — chama LLM pra rotular e resumir cluster
- `pipeline.py` — orquestra tudo

## Testes

```bash
pytest
```
