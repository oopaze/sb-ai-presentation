# Plano 2 — Módulo 2 (Engenharia) Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Construir o Módulo 2 (1h+, só engenharia): duas demos rodáveis em Python (`inspecao-pipeline` e `poupix-mcp-readonly`) + slides Slidev cobrindo padrões de integração, MCP, RAG e armadilhas. A demo do Poupix MCP conecta ao Claude Desktop e demonstra schema-aware text-to-SQL com role read-only no Postgres.

**Architecture:** 
- **`demos/inspecao-pipeline/`** — script Python standalone (pipeline ingestão → embedding → clustering → resumo). Sem dependências externas além de OpenAI/Anthropic API.
- **`demos/poupix-mcp-readonly/`** — servidor MCP em Python com 3 tools (`describe_modules`, `search_docs`, `query`). Postgres+pgvector via Docker Compose. Dados: snapshot SQL sanitizado do Poupix + handbook em Markdown indexado em pgvector.
- **Slides Mod 2** — Slidev. Referenciam código das demos via include (`<<<`) onde apropriado.

**Tech Stack:** Python 3.12, pytest, MCP SDK Python (`mcp`), psycopg/psycopg2, pgvector, sentence-transformers ou OpenAI embeddings, Docker, Slidev.

**Pré-requisitos:** Plano 1 executado (Slidev rodando, repo estrutura básica, `package.json`). Acesso ao repositório do Poupix em `/Users/josepedrodasilvagomes/Projects/personal/bills-manager` (Django + Postgres).

**Referência:** [docs/superpowers/specs/2026-05-11-sbs-ai-presentation-design.md](../specs/2026-05-11-sbs-ai-presentation-design.md).

---

## File Structure (este plano)

**Cria em `demos/inspecao-pipeline/`:**
- `README.md`, `requirements.txt`, `pyproject.toml` (opcional, pytest config)
- `data/inspecoes.csv` — dados mockados (50–100 linhas)
- `data/README.md` — descreve schema
- `pipeline.py` — entrypoint
- `pipeline/__init__.py`, `pipeline/ingest.py`, `pipeline/embed.py`, `pipeline/cluster.py`, `pipeline/summarize.py`
- `tests/test_ingest.py`, `tests/test_embed.py`, `tests/test_cluster.py`, `tests/test_summarize.py`, `tests/test_pipeline_smoke.py`

**Cria em `demos/poupix-mcp-readonly/`:**
- `README.md`, `requirements.txt`
- `docker-compose.yml`
- `sql/01-init-readonly-role.sql`, `sql/02-init-pgvector.sql`
- `data/snapshot.sql` — dump sanitizado do Poupix
- `data/poupix-handbook.md` — doc explicativo
- `scripts/ingest_handbook.py`
- `server.py` — entrypoint MCP
- `tools/__init__.py`, `tools/describe_modules.py`, `tools/search_docs.py`, `tools/query.py`
- `tools/_db.py` — helper de conexão Postgres
- `tests/test_describe_modules.py`, `tests/test_search_docs.py`, `tests/test_query.py`
- `claude_desktop_config.json` — exemplo
- `.env.example`

**Cria em `bills-manager` (repo separado!):**
- `backend/modules/userdata/management/commands/export_sanitized_dump.py` ou similar — Django command que gera dump SQL sanitizado.

**Cria neste repo:**
- `modulo-2/slides.md`, `modulo-2/notas.md`, `modulo-2/assets/.gitkeep`

**Modifica:**
- `referencias.md` — adicionar seção Mod 2 (RAG, MCP, agents, eval, custos).
- `README.md` (raiz) — adicionar instruções de Setup das demos.

---

### Task 1: Setup base do demo `inspecao-pipeline`

**Files:**
- Create: `demos/inspecao-pipeline/README.md`
- Create: `demos/inspecao-pipeline/requirements.txt`
- Create: `demos/inspecao-pipeline/pyproject.toml`

- [ ] **Step 1: Criar `requirements.txt`**

Write `demos/inspecao-pipeline/requirements.txt`:
```
openai>=1.50.0
numpy>=1.26.0
scikit-learn>=1.4.0
python-dotenv>=1.0.0
pytest>=8.0.0
```

- [ ] **Step 2: Criar `pyproject.toml` (config pytest mínima)**

Write `demos/inspecao-pipeline/pyproject.toml`:
```toml
[tool.pytest.ini_options]
testpaths = ["tests"]
python_files = ["test_*.py"]
addopts = "-v"
```

- [ ] **Step 3: Criar README descritivo**

Write `demos/inspecao-pipeline/README.md`:
```markdown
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

- `data/inspecoes.csv` — dados mockados (50–100 inspeções)
- `pipeline/ingest.py` — carrega CSV
- `pipeline/embed.py` — gera embeddings (OpenAI text-embedding-3-small)
- `pipeline/cluster.py` — KMeans com K escolhido por elbow
- `pipeline/summarize.py` — chama LLM pra rotular e resumir cluster
- `pipeline.py` — orquestra tudo

## Testes

```bash
pytest
```
```

- [ ] **Step 4: Commit**

```bash
git add demos/inspecao-pipeline/README.md demos/inspecao-pipeline/requirements.txt demos/inspecao-pipeline/pyproject.toml
git commit -m "Mod 2 demo · inspecao-pipeline: setup base"
```

---

### Task 2: Dados mockados — `inspecoes.csv`

**Files:**
- Create: `demos/inspecao-pipeline/data/inspecoes.csv`
- Create: `demos/inspecao-pipeline/data/README.md`

- [ ] **Step 1: Criar `data/inspecoes.csv` com 80 linhas mockadas**

Schema: `id,lote_id,inspetor,data,aparencia,firmeza,calibre,observacao_livre`. Notas 0–10. Observações em português, com temas recorrentes (ferida na casca, calibre irregular, embarque atrasado, refrigeração inadequada, lote mal etiquetado).

Write `demos/inspecao-pipeline/data/inspecoes.csv` — 80 linhas. Exemplo do início:
```csv
id,lote_id,inspetor,data,aparencia,firmeza,calibre,observacao_livre
1,L0001,Carla,2026-01-15,7,8,6,"Calibre irregular no lote, várias frutas pequenas misturadas com médias."
2,L0001,Carla,2026-01-15,5,7,7,"Algumas frutas com ferida na casca, parece manuseio errado na colheita."
3,L0002,Roberto,2026-01-15,9,9,9,"Lote excelente, sem reparos."
4,L0003,Carla,2026-01-16,4,5,7,"Refrigeração do caminhão estava acima de 14°C ao chegar."
5,L0003,Carla,2026-01-16,5,5,7,"Várias frutas com sinal de superaquecimento, casca enrugada."
6,L0004,Roberto,2026-01-16,8,8,8,"Calibre dentro do esperado, sem ressalvas."
7,L0005,Marina,2026-01-17,3,4,6,"Lote chegou mal etiquetado, talhão e data divergem do romaneio."
8,L0005,Marina,2026-01-17,4,5,6,"Etiquetas borradas, difícil rastrear origem do lote."
9,L0006,Carla,2026-01-17,7,7,7,"Aparência ok, alguns sinais leves de pinta preta na casca."
10,L0007,Roberto,2026-01-18,2,3,5,"Ferida na casca em grande quantidade, parece queda durante carregamento."
...
```

Continue até 80 linhas, distribuindo entre os temas recorrentes (ferida na casca, calibre, refrigeração, etiquetagem, sem ressalvas, pinta preta). Variar inspetores entre Carla, Roberto, Marina, Felipe. Datas: janeiro a março/2026.

**Critério:** pelo menos 5 inspeções por tema recorrente pra clustering ter material; pelo menos 1 inspeção "sem ressalvas" pra mostrar caso positivo.

- [ ] **Step 2: Documentar schema em `data/README.md`**

Write `demos/inspecao-pipeline/data/README.md`:
```markdown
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

Pelo menos 5 ocorrências de cada:
- Ferida na casca (queda, manuseio errado)
- Calibre irregular
- Refrigeração inadequada
- Etiquetagem confusa
- Pinta preta (doença comum na banana)
- Sem ressalvas (lote bom)
```

- [ ] **Step 3: Commit**

```bash
git add demos/inspecao-pipeline/data/
git commit -m "Mod 2 demo · inspecao-pipeline: mock data (80 rows)"
```

---

### Task 3: Pipeline — módulo `ingest`

**Files:**
- Create: `demos/inspecao-pipeline/pipeline/__init__.py`
- Create: `demos/inspecao-pipeline/pipeline/ingest.py`
- Create: `demos/inspecao-pipeline/tests/__init__.py`
- Create: `demos/inspecao-pipeline/tests/test_ingest.py`

- [ ] **Step 1: Criar `__init__.py` (pacotes vazios)**

Write `demos/inspecao-pipeline/pipeline/__init__.py`:
```python
```

Write `demos/inspecao-pipeline/tests/__init__.py`:
```python
```

- [ ] **Step 2: Escrever o teste falhando (TDD)**

Write `demos/inspecao-pipeline/tests/test_ingest.py`:
```python
from pathlib import Path

import pytest

from pipeline.ingest import Inspecao, load_inspecoes

FIXTURES = Path(__file__).parent / "fixtures"


@pytest.fixture
def sample_csv(tmp_path):
    csv = tmp_path / "sample.csv"
    csv.write_text(
        "id,lote_id,inspetor,data,aparencia,firmeza,calibre,observacao_livre\n"
        "1,L0001,Carla,2026-01-15,7,8,6,\"Calibre irregular.\"\n"
        "2,L0002,Roberto,2026-01-16,9,9,9,\"Lote excelente.\"\n"
    )
    return csv


def test_load_inspecoes_returns_list_of_inspecao(sample_csv):
    inspecoes = load_inspecoes(sample_csv)
    assert len(inspecoes) == 2
    assert all(isinstance(i, Inspecao) for i in inspecoes)


def test_load_inspecoes_parses_fields(sample_csv):
    inspecoes = load_inspecoes(sample_csv)
    first = inspecoes[0]
    assert first.id == 1
    assert first.lote_id == "L0001"
    assert first.inspetor == "Carla"
    assert first.aparencia == 7
    assert "Calibre irregular" in first.observacao_livre
```

- [ ] **Step 3: Rodar teste pra verificar que falha**

Run:
```bash
cd demos/inspecao-pipeline
pytest tests/test_ingest.py -v
```
Expected: FAIL — `ModuleNotFoundError: No module named 'pipeline.ingest'` ou similar.

- [ ] **Step 4: Implementar `pipeline/ingest.py`**

Write `demos/inspecao-pipeline/pipeline/ingest.py`:
```python
"""Carrega o CSV de inspeções em objetos tipados."""
import csv
from dataclasses import dataclass
from datetime import date
from pathlib import Path


@dataclass
class Inspecao:
    id: int
    lote_id: str
    inspetor: str
    data: date
    aparencia: int
    firmeza: int
    calibre: int
    observacao_livre: str


def load_inspecoes(csv_path: Path) -> list[Inspecao]:
    """Lê o CSV e retorna a lista de Inspeção."""
    with open(csv_path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        return [
            Inspecao(
                id=int(row["id"]),
                lote_id=row["lote_id"],
                inspetor=row["inspetor"],
                data=date.fromisoformat(row["data"]),
                aparencia=int(row["aparencia"]),
                firmeza=int(row["firmeza"]),
                calibre=int(row["calibre"]),
                observacao_livre=row["observacao_livre"],
            )
            for row in reader
        ]
```

- [ ] **Step 5: Rodar teste pra verificar que passa**

Run:
```bash
pytest tests/test_ingest.py -v
```
Expected: PASS (2 tests).

- [ ] **Step 6: Commit**

```bash
git add demos/inspecao-pipeline/pipeline/ demos/inspecao-pipeline/tests/
git commit -m "Mod 2 demo · inspecao-pipeline: ingest module (TDD)"
```

---

### Task 4: Pipeline — módulo `embed`

**Files:**
- Create: `demos/inspecao-pipeline/pipeline/embed.py`
- Create: `demos/inspecao-pipeline/tests/test_embed.py`

A função `embed_observacoes` recebe lista de strings e retorna `numpy.ndarray` de shape `(N, dim)`. Usa OpenAI `text-embedding-3-small`. Testes mockam a chamada da API.

- [ ] **Step 1: Escrever o teste falhando (mock da OpenAI)**

Write `demos/inspecao-pipeline/tests/test_embed.py`:
```python
from unittest.mock import MagicMock, patch

import numpy as np

from pipeline.embed import embed_observacoes


@patch("pipeline.embed.OpenAI")
def test_embed_observacoes_returns_array(mock_openai_class):
    mock_client = MagicMock()
    mock_openai_class.return_value = mock_client
    mock_client.embeddings.create.return_value = MagicMock(
        data=[
            MagicMock(embedding=[0.1] * 1536),
            MagicMock(embedding=[0.2] * 1536),
        ]
    )

    result = embed_observacoes(["texto 1", "texto 2"])

    assert isinstance(result, np.ndarray)
    assert result.shape == (2, 1536)
    mock_client.embeddings.create.assert_called_once()


@patch("pipeline.embed.OpenAI")
def test_embed_observacoes_uses_text_embedding_3_small(mock_openai_class):
    mock_client = MagicMock()
    mock_openai_class.return_value = mock_client
    mock_client.embeddings.create.return_value = MagicMock(
        data=[MagicMock(embedding=[0.1] * 1536)]
    )

    embed_observacoes(["t"])

    call_kwargs = mock_client.embeddings.create.call_args.kwargs
    assert call_kwargs["model"] == "text-embedding-3-small"
    assert call_kwargs["input"] == ["t"]
```

- [ ] **Step 2: Verificar falha**

Run:
```bash
pytest tests/test_embed.py -v
```
Expected: FAIL — `ModuleNotFoundError: No module named 'pipeline.embed'`.

- [ ] **Step 3: Implementar `pipeline/embed.py`**

Write `demos/inspecao-pipeline/pipeline/embed.py`:
```python
"""Gera embeddings via OpenAI."""
import os

import numpy as np
from openai import OpenAI


def embed_observacoes(textos: list[str], model: str = "text-embedding-3-small") -> np.ndarray:
    """Retorna ndarray (N, dim) com embeddings dos textos."""
    client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))
    response = client.embeddings.create(model=model, input=textos)
    vectors = [item.embedding for item in response.data]
    return np.array(vectors, dtype=np.float32)
```

- [ ] **Step 4: Verificar passa**

Run:
```bash
pytest tests/test_embed.py -v
```
Expected: PASS (2 tests).

- [ ] **Step 5: Commit**

```bash
git add demos/inspecao-pipeline/pipeline/embed.py demos/inspecao-pipeline/tests/test_embed.py
git commit -m "Mod 2 demo · inspecao-pipeline: embed module (TDD)"
```

---

### Task 5: Pipeline — módulo `cluster`

**Files:**
- Create: `demos/inspecao-pipeline/pipeline/cluster.py`
- Create: `demos/inspecao-pipeline/tests/test_cluster.py`

`cluster_observacoes(embeddings, k)` aplica KMeans e retorna `np.ndarray` de labels (shape `(N,)`).

- [ ] **Step 1: Escrever o teste falhando**

Write `demos/inspecao-pipeline/tests/test_cluster.py`:
```python
import numpy as np

from pipeline.cluster import cluster_observacoes, suggest_k


def test_cluster_returns_labels_for_each_input():
    embeddings = np.random.rand(20, 64).astype(np.float32)
    labels = cluster_observacoes(embeddings, k=4)
    assert labels.shape == (20,)
    assert set(labels.tolist()) <= {0, 1, 2, 3}


def test_cluster_groups_similar_vectors_together():
    # Dois grupos sintéticos bem separados
    g1 = np.tile([1.0, 0.0, 0.0, 0.0], (10, 1)) + np.random.normal(0, 0.01, (10, 4))
    g2 = np.tile([0.0, 1.0, 0.0, 0.0], (10, 1)) + np.random.normal(0, 0.01, (10, 4))
    embeddings = np.vstack([g1, g2]).astype(np.float32)

    labels = cluster_observacoes(embeddings, k=2)

    # Cada grupo deve cair em um único cluster
    assert len(set(labels[:10].tolist())) == 1
    assert len(set(labels[10:].tolist())) == 1
    assert labels[0] != labels[10]


def test_suggest_k_returns_reasonable_value():
    embeddings = np.random.rand(30, 64).astype(np.float32)
    k = suggest_k(embeddings, k_min=2, k_max=8)
    assert 2 <= k <= 8
```

- [ ] **Step 2: Verificar falha**

Run:
```bash
pytest tests/test_cluster.py -v
```
Expected: FAIL.

- [ ] **Step 3: Implementar `pipeline/cluster.py`**

Write `demos/inspecao-pipeline/pipeline/cluster.py`:
```python
"""Clustering via KMeans com sugestão de k por silhouette."""
import numpy as np
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score


def cluster_observacoes(embeddings: np.ndarray, k: int) -> np.ndarray:
    """Aplica KMeans e retorna labels (N,)."""
    km = KMeans(n_clusters=k, random_state=42, n_init=10)
    return km.fit_predict(embeddings)


def suggest_k(embeddings: np.ndarray, k_min: int = 2, k_max: int = 10) -> int:
    """Sugere o melhor k entre k_min e k_max por silhouette score."""
    best_k = k_min
    best_score = -1.0
    for k in range(k_min, min(k_max, len(embeddings) - 1) + 1):
        km = KMeans(n_clusters=k, random_state=42, n_init=10)
        labels = km.fit_predict(embeddings)
        score = silhouette_score(embeddings, labels)
        if score > best_score:
            best_score = score
            best_k = k
    return best_k
```

- [ ] **Step 4: Verificar passa**

Run:
```bash
pytest tests/test_cluster.py -v
```
Expected: PASS (3 tests).

- [ ] **Step 5: Commit**

```bash
git add demos/inspecao-pipeline/pipeline/cluster.py demos/inspecao-pipeline/tests/test_cluster.py
git commit -m "Mod 2 demo · inspecao-pipeline: cluster module (TDD)"
```

---

### Task 6: Pipeline — módulo `summarize`

**Files:**
- Create: `demos/inspecao-pipeline/pipeline/summarize.py`
- Create: `demos/inspecao-pipeline/tests/test_summarize.py`

`summarize_cluster(textos)` retorna dict `{"titulo": str, "resumo": str, "exemplos": list[str]}` via LLM (gpt-4o-mini).

- [ ] **Step 1: Teste falhando (mock OpenAI)**

Write `demos/inspecao-pipeline/tests/test_summarize.py`:
```python
import json
from unittest.mock import MagicMock, patch

from pipeline.summarize import summarize_cluster


@patch("pipeline.summarize.OpenAI")
def test_summarize_cluster_returns_titulo_resumo(mock_openai_class):
    mock_client = MagicMock()
    mock_openai_class.return_value = mock_client
    mock_client.chat.completions.create.return_value = MagicMock(
        choices=[
            MagicMock(
                message=MagicMock(
                    content=json.dumps(
                        {
                            "titulo": "Refrigeração inadequada",
                            "resumo": "Lotes chegaram com temperatura acima da norma.",
                        }
                    )
                )
            )
        ]
    )

    result = summarize_cluster(
        ["Caminhão chegou a 15°C", "Refrigeração mal regulada", "Temperatura acima de 14°C"]
    )

    assert result["titulo"] == "Refrigeração inadequada"
    assert "temperatura" in result["resumo"].lower()
    assert "exemplos" in result
    assert len(result["exemplos"]) <= 3
```

- [ ] **Step 2: Verificar falha**

Run:
```bash
pytest tests/test_summarize.py -v
```
Expected: FAIL.

- [ ] **Step 3: Implementar `pipeline/summarize.py`**

Write `demos/inspecao-pipeline/pipeline/summarize.py`:
```python
"""Resume um cluster de observações via LLM."""
import json
import os
from typing import TypedDict

from openai import OpenAI


class ClusterSummary(TypedDict):
    titulo: str
    resumo: str
    exemplos: list[str]


_PROMPT = """Você recebe um conjunto de observações de inspeção de qualidade.
Identifique o tema principal e produza um título curto (3-5 palavras) e um resumo (1-2 frases).
Responda APENAS um JSON com as chaves "titulo" e "resumo".

Observações:
{observacoes}
"""


def summarize_cluster(textos: list[str], model: str = "gpt-4o-mini") -> ClusterSummary:
    """Retorna título, resumo e 3 exemplos do cluster."""
    client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))
    observacoes = "\n".join(f"- {t}" for t in textos)
    prompt = _PROMPT.format(observacoes=observacoes)

    response = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": prompt}],
        response_format={"type": "json_object"},
        temperature=0.2,
    )
    parsed = json.loads(response.choices[0].message.content)

    return ClusterSummary(
        titulo=parsed["titulo"],
        resumo=parsed["resumo"],
        exemplos=textos[:3],
    )
```

- [ ] **Step 4: Verificar passa**

Run:
```bash
pytest tests/test_summarize.py -v
```
Expected: PASS.

- [ ] **Step 5: Commit**

```bash
git add demos/inspecao-pipeline/pipeline/summarize.py demos/inspecao-pipeline/tests/test_summarize.py
git commit -m "Mod 2 demo · inspecao-pipeline: summarize module (TDD)"
```

---

### Task 7: Pipeline — orquestrador `pipeline.py`

**Files:**
- Create: `demos/inspecao-pipeline/pipeline.py`
- Create: `demos/inspecao-pipeline/tests/test_pipeline_smoke.py`

- [ ] **Step 1: Smoke test (não testa correção do LLM, só que roda end-to-end com mocks)**

Write `demos/inspecao-pipeline/tests/test_pipeline_smoke.py`:
```python
from pathlib import Path
from unittest.mock import MagicMock, patch

import numpy as np

from pipeline_runner import run_pipeline


@patch("pipeline.summarize.OpenAI")
@patch("pipeline.embed.OpenAI")
def test_run_pipeline_end_to_end(mock_embed_openai, mock_summ_openai, tmp_path):
    csv = tmp_path / "test.csv"
    csv.write_text(
        "id,lote_id,inspetor,data,aparencia,firmeza,calibre,observacao_livre\n"
        + "\n".join(
            f"{i},L{i:04d},Carla,2026-01-{(i%28)+1:02d},7,7,7,\"Observacao {i}\""
            for i in range(1, 11)
        )
    )

    mock_embed_client = MagicMock()
    mock_embed_openai.return_value = mock_embed_client
    mock_embed_client.embeddings.create.return_value = MagicMock(
        data=[MagicMock(embedding=np.random.rand(1536).tolist()) for _ in range(10)]
    )

    mock_summ_client = MagicMock()
    mock_summ_openai.return_value = mock_summ_client
    mock_summ_client.chat.completions.create.return_value = MagicMock(
        choices=[
            MagicMock(
                message=MagicMock(
                    content='{"titulo": "Cluster X", "resumo": "Resumo X"}'
                )
            )
        ]
    )

    report = run_pipeline(csv_path=csv, k=2)

    assert "# Relatório de Inspeções" in report
    assert "Cluster X" in report
```

- [ ] **Step 2: Implementar `pipeline_runner.py` (lógica) + `pipeline.py` (CLI entrypoint)**

Renomear: o módulo orquestrador será `pipeline_runner.py` (pra não colidir com `pipeline/` package).

Write `demos/inspecao-pipeline/pipeline_runner.py`:
```python
"""Orquestra ingest → embed → cluster → summarize → relatório markdown."""
from collections import Counter
from pathlib import Path

from pipeline.cluster import cluster_observacoes, suggest_k
from pipeline.embed import embed_observacoes
from pipeline.ingest import load_inspecoes
from pipeline.summarize import summarize_cluster


def run_pipeline(csv_path: Path, k: int | None = None) -> str:
    """Roda o pipeline e retorna o relatório em markdown."""
    inspecoes = load_inspecoes(csv_path)
    textos = [i.observacao_livre for i in inspecoes]

    embeddings = embed_observacoes(textos)
    if k is None:
        k = suggest_k(embeddings, k_min=2, k_max=8)
    labels = cluster_observacoes(embeddings, k=k)

    clusters: dict[int, list[str]] = {}
    for label, texto in zip(labels, textos):
        clusters.setdefault(int(label), []).append(texto)

    sizes = Counter(labels.tolist())
    total = len(inspecoes)

    lines = [
        "# Relatório de Inspeções",
        f"\n**Total de inspeções analisadas:** {total}",
        f"**Clusters identificados:** {k}",
        "",
    ]

    for label, textos_cluster in sorted(clusters.items(), key=lambda x: -sizes[x[0]]):
        summary = summarize_cluster(textos_cluster)
        pct = (sizes[label] / total) * 100
        lines.append(f"## {summary['titulo']}  ({sizes[label]} inspeções, {pct:.0f}%)")
        lines.append("")
        lines.append(summary["resumo"])
        lines.append("")
        lines.append("**Exemplos:**")
        for ex in summary["exemplos"]:
            lines.append(f"- {ex}")
        lines.append("")

    return "\n".join(lines)
```

Write `demos/inspecao-pipeline/pipeline.py`:
```python
"""CLI entrypoint: roda o pipeline contra data/inspecoes.csv e imprime o relatório."""
import sys
from pathlib import Path

from dotenv import load_dotenv

from pipeline_runner import run_pipeline


def main() -> int:
    load_dotenv()
    csv = Path(__file__).parent / "data" / "inspecoes.csv"
    if not csv.exists():
        print(f"CSV não encontrado em {csv}", file=sys.stderr)
        return 1
    report = run_pipeline(csv)
    print(report)
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

- [ ] **Step 3: Atualizar `tests/__init__.py` pra adicionar PYTHONPATH** (não necessário se rodar de dentro do `demos/inspecao-pipeline/`; documentar)

Append a `demos/inspecao-pipeline/pyproject.toml`:
```toml
[tool.pytest.ini_options]
testpaths = ["tests"]
python_files = ["test_*.py"]
addopts = "-v"
pythonpath = ["."]
```

(Substitui a seção anterior; mantém `pythonpath = ["."]`).

- [ ] **Step 4: Verificar smoke test passa**

Run:
```bash
pytest tests/test_pipeline_smoke.py -v
```
Expected: PASS.

- [ ] **Step 5: Rodar o pipeline real (consome OpenAI tokens — checar API key)**

Run:
```bash
python pipeline.py
```
Expected: relatório markdown impresso, com 4-6 clusters, cada um com título coerente (refrigeração, calibre, ferida na casca, etiquetagem, etc.).

- [ ] **Step 6: Commit**

```bash
git add demos/inspecao-pipeline/pipeline_runner.py demos/inspecao-pipeline/pipeline.py demos/inspecao-pipeline/tests/test_pipeline_smoke.py demos/inspecao-pipeline/pyproject.toml
git commit -m "Mod 2 demo · inspecao-pipeline: orquestrador + smoke test"
```

---

### Task 8: Poupix — Django command de export sanitizado

> **Atenção:** esta task altera o repositório `bills-manager` (separado). Os commits acontecem lá, não no `sbs-ai-presentation`.

**Files (no `bills-manager`):**
- Create: `backend/modules/userdata/management/__init__.py` (se não existe)
- Create: `backend/modules/userdata/management/commands/__init__.py`
- Create: `backend/modules/userdata/management/commands/export_sanitized_dump.py`

- [ ] **Step 1: Verificar estrutura management**

Run:
```bash
ls /Users/josepedrodasilvagomes/Projects/personal/bills-manager/backend/modules/userdata/management/ 2>/dev/null || echo "criar"
```

Se não existir, criar:
```bash
mkdir -p /Users/josepedrodasilvagomes/Projects/personal/bills-manager/backend/modules/userdata/management/commands
touch /Users/josepedrodasilvagomes/Projects/personal/bills-manager/backend/modules/userdata/management/__init__.py
touch /Users/josepedrodasilvagomes/Projects/personal/bills-manager/backend/modules/userdata/management/commands/__init__.py
```

- [ ] **Step 2: Implementar o command**

Write `bills-manager/backend/modules/userdata/management/commands/export_sanitized_dump.py`:
```python
"""Django management command que produz um dump SQL sanitizado pra demo MCP.

Uso:
    python manage.py export_sanitized_dump --output /path/to/snapshot.sql

Sanitização aplicada:
  - Substitui email/username por valores fictícios determinísticos.
  - Multiplica todos os valores monetários por um fator randomizado por usuário.
  - Substitui nomes de Actors por placeholders ficcionais (ACT_1, ACT_2…).
  - Substitui descrições de transações por descrições mockadas equivalentes.
"""
import random
import re
from pathlib import Path

from django.core.management.base import BaseCommand
from django.db import connection


SANITIZE_FACTORS = {}  # user_id -> fator


def _factor_for(user_id: int) -> float:
    if user_id not in SANITIZE_FACTORS:
        random.seed(user_id)
        SANITIZE_FACTORS[user_id] = round(random.uniform(0.5, 2.5), 2)
    return SANITIZE_FACTORS[user_id]


class Command(BaseCommand):
    help = "Exporta dump SQL sanitizado do Poupix para a demo MCP"

    def add_arguments(self, parser):
        parser.add_argument(
            "--output",
            type=Path,
            required=True,
            help="Caminho do arquivo SQL de saída",
        )

    def handle(self, *args, output: Path, **options):
        # Aviso: implementação simplificada. Em produção, usar pg_dump direto via subprocess
        # e pós-processar. Aqui geramos um dump lógico via cursor + INSERTs sanitizados.
        with output.open("w", encoding="utf-8") as f:
            self._dump_schema(f)
            self._dump_users(f)
            self._dump_actors(f)
            self._dump_transactions(f)
        self.stdout.write(self.style.SUCCESS(f"Dump sanitizado escrito em {output}"))

    def _dump_schema(self, f):
        # Tabelas que existem (introspecção)
        with connection.cursor() as cur:
            cur.execute(
                "SELECT table_name FROM information_schema.tables "
                "WHERE table_schema = 'public' AND table_name LIKE 'userdata_%' "
                "OR table_name LIKE 'transactions_%' ORDER BY table_name;"
            )
            tables = [r[0] for r in cur.fetchall()]

        f.write("-- Schema do Poupix (sanitizado)\n")
        for t in tables:
            with connection.cursor() as cur:
                cur.execute(
                    "SELECT column_name, data_type FROM information_schema.columns "
                    "WHERE table_name = %s ORDER BY ordinal_position;",
                    [t],
                )
                cols = cur.fetchall()
            f.write(f"\n-- Table: {t}\n")
            f.write(f"CREATE TABLE {t} (\n")
            f.write(",\n".join(f"  {name} {dtype}" for name, dtype in cols))
            f.write("\n);\n")

    def _dump_users(self, f):
        from modules.userdata.models import User

        f.write("\n-- Users (sanitizados)\n")
        for u in User.objects.all():
            email_fake = f"user{u.id}@exemplo.local"
            f.write(
                f"INSERT INTO userdata_user (id, email, is_active) "
                f"VALUES ({u.id}, '{email_fake}', {u.is_active});\n"
            )

    def _dump_actors(self, f):
        from modules.transactions.models import Actor

        f.write("\n-- Actors (sanitizados)\n")
        for a in Actor.objects.all():
            nome_fake = f"ACT_{a.id}"
            f.write(
                f"INSERT INTO transactions_actor (id, user_id, name) "
                f"VALUES ({a.id}, {a.user_id}, '{nome_fake}');\n"
            )

    def _dump_transactions(self, f):
        from modules.transactions.models import Transaction

        f.write("\n-- Transactions (valores randomizados)\n")
        DESC_BUCKET = ["Compra mercado", "Serviço", "Salário", "Transferência", "Investimento"]
        for t in Transaction.objects.all():
            factor = _factor_for(t.user_id)
            valor = round(float(t.amount) * factor, 2)
            random.seed(t.id)
            desc_fake = random.choice(DESC_BUCKET)
            f.write(
                f"INSERT INTO transactions_transaction (id, user_id, amount, description, date) "
                f"VALUES ({t.id}, {t.user_id}, {valor}, '{desc_fake}', '{t.date.isoformat() if hasattr(t, 'date') else '2026-01-01'}');\n"
            )
```

> **Nota:** este código tem **caráter ilustrativo** — a estrutura real das colunas (`amount`, `description`, `date`, `is_active`) precisa ser conferida olhando `bills-manager/backend/modules/userdata/models.py` e `transactions/models.py`. Ajustar nomes de coluna se diferirem.

- [ ] **Step 3: Conferir nomes de coluna nos models do Poupix**

Run:
```bash
grep -h "^\s*\(amount\|description\|date\|email\|name\)" /Users/josepedrodasilvagomes/Projects/personal/bills-manager/backend/modules/transactions/models.py /Users/josepedrodasilvagomes/Projects/personal/bills-manager/backend/modules/userdata/models.py | head -30
```

Ajustar o command Python se os nomes diferirem.

- [ ] **Step 4: Rodar o command localmente (no Poupix)**

Run (na pasta do bills-manager, com env Poupix configurado):
```bash
cd /Users/josepedrodasilvagomes/Projects/personal/bills-manager
python backend/manage.py export_sanitized_dump --output /tmp/poupix-snapshot.sql
head -50 /tmp/poupix-snapshot.sql
```

Expected: arquivo gerado com schema + INSERTs sanitizados. Inspecionar manualmente pra verificar que NÃO há email/valor/nome real.

- [ ] **Step 5: Commit no bills-manager**

Run:
```bash
cd /Users/josepedrodasilvagomes/Projects/personal/bills-manager
git add backend/modules/userdata/management/
git commit -m "Add export_sanitized_dump management command for MCP demo"
```

- [ ] **Step 6: Voltar ao repo da apresentação**

```bash
cd /Users/josepedrodasilvagomes/Projects/personal/sbs-ai-presentation
```

---

### Task 9: Importar snapshot + escrever handbook do Poupix

**Files (no sbs-ai-presentation):**
- Create: `demos/poupix-mcp-readonly/data/snapshot.sql`
- Create: `demos/poupix-mcp-readonly/data/poupix-handbook.md`
- Create: `demos/poupix-mcp-readonly/data/README.md`

- [ ] **Step 1: Copiar o dump sanitizado pra cá**

Run:
```bash
mkdir -p demos/poupix-mcp-readonly/data
cp /tmp/poupix-snapshot.sql demos/poupix-mcp-readonly/data/snapshot.sql
```

- [ ] **Step 2: Verificação manual de sanitização**

Run:
```bash
grep -iE "(@gmail|@hotmail|cpf|rg )" demos/poupix-mcp-readonly/data/snapshot.sql | head
```
Expected: vazio. Se aparecer algo, voltar à Task 8 e ajustar sanitização.

- [ ] **Step 3: Escrever o handbook do Poupix**

Write `demos/poupix-mcp-readonly/data/poupix-handbook.md`:
```markdown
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
```

- [ ] **Step 4: Escrever README de `data/`**

Write `demos/poupix-mcp-readonly/data/README.md`:
```markdown
# Dados da demo Poupix MCP

- **`snapshot.sql`** — dump SQL do schema + dados sanitizados do Poupix. Carregado automaticamente pelo Postgres do docker-compose (volume `./data:/docker-entrypoint-initdb.d`).
- **`poupix-handbook.md`** — documentação do domínio. Lida pelo `scripts/ingest_handbook.py` e indexada em pgvector. Acessada pela tool `search_docs`.

## Regerar o snapshot

No repositório `bills-manager`:

```bash
python backend/manage.py export_sanitized_dump --output /tmp/snapshot.sql
```

E aqui:

```bash
cp /tmp/snapshot.sql demos/poupix-mcp-readonly/data/snapshot.sql
```
```

- [ ] **Step 5: Commit**

```bash
git add demos/poupix-mcp-readonly/data/
git commit -m "Mod 2 demo · poupix MCP: snapshot sanitizado + handbook"
```

---

### Task 10: Postgres via Docker — `docker-compose.yml` + init SQL

**Files:**
- Create: `demos/poupix-mcp-readonly/docker-compose.yml`
- Create: `demos/poupix-mcp-readonly/sql/01-init-readonly-role.sql`
- Create: `demos/poupix-mcp-readonly/sql/02-init-pgvector.sql`
- Create: `demos/poupix-mcp-readonly/.env.example`

- [ ] **Step 1: Escrever docker-compose**

Write `demos/poupix-mcp-readonly/docker-compose.yml`:
```yaml
services:
  postgres:
    image: pgvector/pgvector:pg16
    container_name: poupix_mcp_pg
    environment:
      POSTGRES_USER: poupix_admin
      POSTGRES_PASSWORD: poupix_admin_pw
      POSTGRES_DB: poupix
    ports:
      - "55432:5432"
    volumes:
      - ./sql:/docker-entrypoint-initdb.d/init
      - ./data/snapshot.sql:/docker-entrypoint-initdb.d/zz_snapshot.sql:ro
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U poupix_admin -d poupix"]
      interval: 3s
      timeout: 5s
      retries: 10
```

> **Nota técnica:** o Postgres oficial carrega arquivos `*.sql` de `/docker-entrypoint-initdb.d/` em ordem alfabética. O snapshot vira `zz_snapshot.sql` pra rodar depois dos scripts de init. Os scripts em `./sql/` (mapeado pra subpasta `init/`) rodam antes — criando role e extensão.

Correção: o postgres carrega arquivos diretamente do `docker-entrypoint-initdb.d`, não de subpastas. Ajustar:

Write (versão corrigida) `demos/poupix-mcp-readonly/docker-compose.yml`:
```yaml
services:
  postgres:
    image: pgvector/pgvector:pg16
    container_name: poupix_mcp_pg
    environment:
      POSTGRES_USER: poupix_admin
      POSTGRES_PASSWORD: poupix_admin_pw
      POSTGRES_DB: poupix
    ports:
      - "55432:5432"
    volumes:
      - ./sql/01-init-readonly-role.sql:/docker-entrypoint-initdb.d/01-init-readonly-role.sql:ro
      - ./sql/02-init-pgvector.sql:/docker-entrypoint-initdb.d/02-init-pgvector.sql:ro
      - ./data/snapshot.sql:/docker-entrypoint-initdb.d/03-snapshot.sql:ro
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U poupix_admin -d poupix"]
      interval: 3s
      timeout: 5s
      retries: 10
```

- [ ] **Step 2: Escrever init de role**

Write `demos/poupix-mcp-readonly/sql/01-init-readonly-role.sql`:
```sql
-- Role read-only que o MCP usa pra todas as queries.
-- Não pode escrever, não pode alterar schema, não pode acessar tabelas de sistema.

CREATE ROLE mcp_readonly WITH LOGIN PASSWORD 'mcp_readonly_pw';

-- Conceder uso do schema public (necessário pra SELECT)
GRANT USAGE ON SCHEMA public TO mcp_readonly;

-- Permitir SELECT em todas as tabelas existentes
GRANT SELECT ON ALL TABLES IN SCHEMA public TO mcp_readonly;

-- Permitir SELECT em tabelas criadas posteriormente (snapshot vai criar tabelas DEPOIS desta init)
ALTER DEFAULT PRIVILEGES IN SCHEMA public GRANT SELECT ON TABLES TO mcp_readonly;
```

- [ ] **Step 3: Escrever init de pgvector**

Write `demos/poupix-mcp-readonly/sql/02-init-pgvector.sql`:
```sql
-- Habilita a extensão pgvector e cria a tabela de embeddings do handbook.

CREATE EXTENSION IF NOT EXISTS vector;

CREATE TABLE handbook_chunks (
    id SERIAL PRIMARY KEY,
    section TEXT NOT NULL,
    content TEXT NOT NULL,
    embedding vector(1536) NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE INDEX ON handbook_chunks USING hnsw (embedding vector_cosine_ops);

-- mcp_readonly precisa de SELECT também na tabela de embeddings
GRANT SELECT ON handbook_chunks TO mcp_readonly;
```

- [ ] **Step 4: Escrever `.env.example`**

Write `demos/poupix-mcp-readonly/.env.example`:
```
# Conexão admin (usada por ingest_handbook.py pra escrever embeddings)
POUPIX_DB_ADMIN_URL=postgresql://poupix_admin:poupix_admin_pw@localhost:55432/poupix

# Conexão read-only (usada pelas tools do MCP)
POUPIX_DB_READONLY_URL=postgresql://mcp_readonly:mcp_readonly_pw@localhost:55432/poupix

# OpenAI pra embeddings
OPENAI_API_KEY=sk-...
```

- [ ] **Step 5: Subir Postgres e validar**

Run:
```bash
cd demos/poupix-mcp-readonly
docker compose up -d
sleep 5
docker compose ps
```
Expected: `poupix_mcp_pg` em estado `healthy` em até 30s.

- [ ] **Step 6: Validar role read-only**

Run:
```bash
PGPASSWORD=mcp_readonly_pw psql -h localhost -p 55432 -U mcp_readonly -d poupix -c "\dt"
```
Expected: lista de tabelas (pelo menos `handbook_chunks` e as tabelas do snapshot).

Run:
```bash
PGPASSWORD=mcp_readonly_pw psql -h localhost -p 55432 -U mcp_readonly -d poupix -c "CREATE TABLE x (id INT);"
```
Expected: ERROR — `permission denied for schema public`. Confirma que role está bloqueada de criar coisas.

- [ ] **Step 7: Commit**

```bash
git add demos/poupix-mcp-readonly/docker-compose.yml demos/poupix-mcp-readonly/sql/ demos/poupix-mcp-readonly/.env.example
git commit -m "Mod 2 demo · poupix MCP: docker-compose + init SQL"
```

---

### Task 11: Helper de conexão e `requirements.txt`

**Files:**
- Create: `demos/poupix-mcp-readonly/requirements.txt`
- Create: `demos/poupix-mcp-readonly/tools/__init__.py`
- Create: `demos/poupix-mcp-readonly/tools/_db.py`
- Create: `demos/poupix-mcp-readonly/tests/__init__.py`
- Create: `demos/poupix-mcp-readonly/tests/conftest.py`
- Create: `demos/poupix-mcp-readonly/pyproject.toml`

- [ ] **Step 1: `requirements.txt`**

Write `demos/poupix-mcp-readonly/requirements.txt`:
```
mcp>=0.9.0
psycopg[binary]>=3.2.0
pgvector>=0.4.0
openai>=1.50.0
python-dotenv>=1.0.0
pytest>=8.0.0
pytest-asyncio>=0.23.0
```

- [ ] **Step 2: `pyproject.toml`**

Write `demos/poupix-mcp-readonly/pyproject.toml`:
```toml
[tool.pytest.ini_options]
testpaths = ["tests"]
python_files = ["test_*.py"]
addopts = "-v"
pythonpath = ["."]
asyncio_mode = "auto"
```

- [ ] **Step 3: Helper de conexão**

Write `demos/poupix-mcp-readonly/tools/__init__.py`:
```python
```

Write `demos/poupix-mcp-readonly/tools/_db.py`:
```python
"""Helpers de conexão ao Postgres. Duas conexões: admin (escrita) e readonly (queries do MCP)."""
import os
from contextlib import contextmanager

import psycopg


def _url(env_var: str) -> str:
    url = os.environ.get(env_var)
    if not url:
        raise RuntimeError(f"Variável de ambiente {env_var} não está setada")
    return url


@contextmanager
def admin_connection():
    """Conexão com privilégios de admin — usada SOMENTE por scripts/ingest_handbook.py."""
    conn = psycopg.connect(_url("POUPIX_DB_ADMIN_URL"))
    try:
        yield conn
    finally:
        conn.close()


@contextmanager
def readonly_connection():
    """Conexão read-only — usada por todas as tools do MCP."""
    conn = psycopg.connect(_url("POUPIX_DB_READONLY_URL"))
    try:
        yield conn
    finally:
        conn.close()
```

- [ ] **Step 4: Conftest pytest com fixture de DB**

Write `demos/poupix-mcp-readonly/tests/__init__.py`:
```python
```

Write `demos/poupix-mcp-readonly/tests/conftest.py`:
```python
"""Fixtures pytest. Os testes que tocam DB exigem docker compose up."""
import os

import psycopg
import pytest
from dotenv import load_dotenv

load_dotenv()


def _can_connect(url_env: str) -> bool:
    url = os.environ.get(url_env)
    if not url:
        return False
    try:
        conn = psycopg.connect(url, connect_timeout=2)
        conn.close()
        return True
    except Exception:
        return False


@pytest.fixture(scope="session")
def require_db():
    if not _can_connect("POUPIX_DB_READONLY_URL"):
        pytest.skip("DB Postgres não disponível — rode `docker compose up -d`")
    return True
```

- [ ] **Step 5: Setup venv local**

Run:
```bash
cd demos/poupix-mcp-readonly
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
# Editar .env e setar OPENAI_API_KEY
```

- [ ] **Step 6: Commit**

```bash
git add demos/poupix-mcp-readonly/requirements.txt demos/poupix-mcp-readonly/pyproject.toml demos/poupix-mcp-readonly/tools/ demos/poupix-mcp-readonly/tests/
git commit -m "Mod 2 demo · poupix MCP: requirements + db helpers + test fixtures"
```

---

### Task 12: Script `ingest_handbook.py`

**Files:**
- Create: `demos/poupix-mcp-readonly/scripts/__init__.py`
- Create: `demos/poupix-mcp-readonly/scripts/ingest_handbook.py`

Lê `data/poupix-handbook.md`, quebra por seção (cabeçalhos `##`), gera embedding via OpenAI, insere em `handbook_chunks`.

- [ ] **Step 1: Implementar o script**

Write `demos/poupix-mcp-readonly/scripts/__init__.py`:
```python
```

Write `demos/poupix-mcp-readonly/scripts/ingest_handbook.py`:
```python
"""Quebra o handbook em chunks por seção, gera embeddings e popula a tabela handbook_chunks.

Uso:
    python scripts/ingest_handbook.py
"""
import os
import re
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI

from tools._db import admin_connection

EMBEDDING_MODEL = "text-embedding-3-small"
HANDBOOK_PATH = Path(__file__).resolve().parent.parent / "data" / "poupix-handbook.md"


def _split_by_section(markdown: str) -> list[tuple[str, str]]:
    """Quebra o markdown em (section_title, content) por cabeçalhos H2.

    Retorna lista de (titulo, corpo). Tudo antes do primeiro H2 vai como 'Visão geral'.
    """
    sections: list[tuple[str, str]] = []
    current_title = "Visão geral"
    current_body: list[str] = []

    for line in markdown.split("\n"):
        h2 = re.match(r"^##\s+(.+)$", line)
        if h2:
            if current_body:
                sections.append((current_title, "\n".join(current_body).strip()))
                current_body = []
            current_title = h2.group(1).strip()
        else:
            current_body.append(line)

    if current_body:
        sections.append((current_title, "\n".join(current_body).strip()))

    return [(t, b) for t, b in sections if b]


def _embed(client: OpenAI, texts: list[str]) -> list[list[float]]:
    response = client.embeddings.create(model=EMBEDDING_MODEL, input=texts)
    return [item.embedding for item in response.data]


def main() -> int:
    load_dotenv()

    md = HANDBOOK_PATH.read_text(encoding="utf-8")
    sections = _split_by_section(md)
    print(f"Quebrando handbook em {len(sections)} seções")

    client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))
    embeddings = _embed(client, [body for _, body in sections])

    with admin_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("TRUNCATE handbook_chunks;")
            for (title, body), vector in zip(sections, embeddings):
                cur.execute(
                    "INSERT INTO handbook_chunks (section, content, embedding) VALUES (%s, %s, %s)",
                    (title, body, vector),
                )
        conn.commit()

    print(f"Inseridas {len(sections)} chunks em handbook_chunks.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
```

- [ ] **Step 2: Rodar o ingest**

Run:
```bash
cd demos/poupix-mcp-readonly
source .venv/bin/activate
python scripts/ingest_handbook.py
```
Expected: log de N seções e mensagem "Inseridas N chunks".

- [ ] **Step 3: Verificar no banco**

Run:
```bash
PGPASSWORD=poupix_admin_pw psql -h localhost -p 55432 -U poupix_admin -d poupix -c "SELECT section, LENGTH(content) FROM handbook_chunks;"
```
Expected: lista de seções (Visão geral, Módulos, Regras de negócio importantes, etc.).

- [ ] **Step 4: Commit**

```bash
git add demos/poupix-mcp-readonly/scripts/
git commit -m "Mod 2 demo · poupix MCP: ingest_handbook script"
```

---

### Task 13: Tool `describe_modules`

**Files:**
- Create: `demos/poupix-mcp-readonly/tools/describe_modules.py`
- Create: `demos/poupix-mcp-readonly/tests/test_describe_modules.py`

Devolve um JSON com cada tabela do snapshot, suas colunas + descrição curada por módulo.

- [ ] **Step 1: Teste falhando**

Write `demos/poupix-mcp-readonly/tests/test_describe_modules.py`:
```python
import pytest

from tools.describe_modules import describe_modules


def test_describe_modules_returns_modules(require_db):
    result = describe_modules()
    assert "modules" in result
    assert len(result["modules"]) >= 2  # ao menos userdata e transactions
    names = [m["name"] for m in result["modules"]]
    assert "userdata" in names
    assert "transactions" in names


def test_each_module_has_tables_and_description(require_db):
    result = describe_modules()
    for mod in result["modules"]:
        assert "description" in mod
        assert "tables" in mod
        assert len(mod["tables"]) > 0
        for table in mod["tables"]:
            assert "name" in table
            assert "columns" in table
            assert len(table["columns"]) > 0
```

- [ ] **Step 2: Implementar a tool**

Write `demos/poupix-mcp-readonly/tools/describe_modules.py`:
```python
"""Tool: introspecta o schema e retorna módulos + tabelas + colunas com descrições curadas."""
from typing import Any

from tools._db import readonly_connection

# Curadoria — descrições legíveis pra cada módulo
MODULE_DESCRIPTIONS = {
    "userdata": "Identidade do usuário. Tabelas com prefixo userdata_.",
    "transactions": "Transações financeiras, actors e subtransactions. Prefixo transactions_.",
    "ai": "Embeddings e dados de IA. Tabela handbook_chunks.",
}

TABLE_TO_MODULE = {
    "userdata_user": "userdata",
    "userdata_profile": "userdata",
    "transactions_transaction": "transactions",
    "transactions_actor": "transactions",
    "transactions_subtransaction": "transactions",
    "handbook_chunks": "ai",
}


def _list_tables_with_columns() -> list[dict[str, Any]]:
    """Introspecta o schema public via information_schema."""
    sql = """
        SELECT
            t.table_name,
            c.column_name,
            c.data_type,
            c.is_nullable
        FROM information_schema.tables t
        JOIN information_schema.columns c ON c.table_name = t.table_name
        WHERE t.table_schema = 'public'
          AND t.table_name NOT LIKE 'pg_%'
          AND t.table_name != 'spatial_ref_sys'
        ORDER BY t.table_name, c.ordinal_position;
    """
    with readonly_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(sql)
            rows = cur.fetchall()

    tables: dict[str, list[dict[str, str]]] = {}
    for table_name, col_name, dtype, nullable in rows:
        tables.setdefault(table_name, []).append(
            {"name": col_name, "type": dtype, "nullable": nullable == "YES"}
        )
    return [{"name": t, "columns": cols} for t, cols in tables.items()]


def describe_modules() -> dict[str, Any]:
    """Retorna a estrutura agrupada por módulo."""
    tables = _list_tables_with_columns()
    by_module: dict[str, list[dict[str, Any]]] = {}
    for t in tables:
        module = TABLE_TO_MODULE.get(t["name"], "unknown")
        by_module.setdefault(module, []).append(t)

    return {
        "modules": [
            {
                "name": module,
                "description": MODULE_DESCRIPTIONS.get(module, "(sem descrição curada)"),
                "tables": tables_in_mod,
            }
            for module, tables_in_mod in sorted(by_module.items())
        ]
    }
```

- [ ] **Step 3: Rodar testes**

Run:
```bash
pytest tests/test_describe_modules.py -v
```
Expected: PASS (2 tests).

- [ ] **Step 4: Commit**

```bash
git add demos/poupix-mcp-readonly/tools/describe_modules.py demos/poupix-mcp-readonly/tests/test_describe_modules.py
git commit -m "Mod 2 demo · poupix MCP: describe_modules tool (TDD)"
```

---

### Task 14: Tool `query`

**Files:**
- Create: `demos/poupix-mcp-readonly/tools/query.py`
- Create: `demos/poupix-mcp-readonly/tests/test_query.py`

Executa SQL arbitrário como `mcp_readonly`. Retorna `{"columns": [...], "rows": [...], "row_count": N}`. Limita a 100 linhas e usa timeout.

- [ ] **Step 1: Teste falhando**

Write `demos/poupix-mcp-readonly/tests/test_query.py`:
```python
import pytest

from tools.query import query


def test_query_select_returns_rows(require_db):
    result = query("SELECT id, name FROM transactions_actor LIMIT 3")
    assert "columns" in result
    assert "rows" in result
    assert result["columns"] == ["id", "name"]
    assert len(result["rows"]) <= 3


def test_query_caps_at_max_rows(require_db):
    # Existem >100 transactions no snapshot (presumindo)
    result = query("SELECT id FROM transactions_transaction", max_rows=10)
    assert len(result["rows"]) <= 10
    assert result["row_count_returned"] <= 10


def test_query_rejects_write(require_db):
    result = query("DELETE FROM transactions_transaction WHERE id = 1")
    assert "error" in result
    assert "permission" in result["error"].lower() or "read" in result["error"].lower()


def test_query_rejects_dangerous_keywords_upfront():
    # Sem precisar do banco, rejeita strings que mencionam DROP / TRUNCATE
    result = query("DROP TABLE handbook_chunks")
    assert "error" in result
```

- [ ] **Step 2: Implementar**

Write `demos/poupix-mcp-readonly/tools/query.py`:
```python
"""Tool: executa SQL como mcp_readonly. Segurança em camadas:
   (1) blocklist de keywords destrutivas (defesa em profundidade — DB já bloquearia, mas falha rápido aqui),
   (2) role no banco com SELECT only,
   (3) cap em max_rows,
   (4) timeout via statement_timeout.
"""
import re
from typing import Any

from tools._db import readonly_connection

_DANGEROUS = re.compile(
    r"\b(DROP|TRUNCATE|DELETE|UPDATE|INSERT|ALTER|CREATE|GRANT|REVOKE|COPY)\b",
    re.IGNORECASE,
)
DEFAULT_MAX_ROWS = 100
STATEMENT_TIMEOUT_MS = 5000


def query(sql: str, max_rows: int = DEFAULT_MAX_ROWS) -> dict[str, Any]:
    """Executa SQL read-only e retorna dict {columns, rows, row_count_returned} ou {error}."""
    if _DANGEROUS.search(sql):
        return {
            "error": (
                "Comando rejeitado: contém palavra-chave destrutiva (DROP/DELETE/UPDATE/etc). "
                "Esta tool é read-only."
            )
        }

    try:
        with readonly_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(f"SET statement_timeout = {STATEMENT_TIMEOUT_MS};")
                cur.execute(sql)
                if cur.description is None:
                    return {"error": "Statement não retornou resultado (não é SELECT)."}
                columns = [d[0] for d in cur.description]
                rows = cur.fetchmany(max_rows)
        return {
            "columns": columns,
            "rows": [list(r) for r in rows],
            "row_count_returned": len(rows),
        }
    except Exception as e:
        return {"error": str(e)}
```

- [ ] **Step 3: Rodar testes**

Run:
```bash
pytest tests/test_query.py -v
```
Expected: PASS (4 tests).

- [ ] **Step 4: Commit**

```bash
git add demos/poupix-mcp-readonly/tools/query.py demos/poupix-mcp-readonly/tests/test_query.py
git commit -m "Mod 2 demo · poupix MCP: query tool with safety layers (TDD)"
```

---

### Task 15: Tool `search_docs`

**Files:**
- Create: `demos/poupix-mcp-readonly/tools/search_docs.py`
- Create: `demos/poupix-mcp-readonly/tests/test_search_docs.py`

Recebe uma query string, gera embedding via OpenAI, faz busca vetorial em `handbook_chunks`, retorna top 3 chunks com similaridade.

- [ ] **Step 1: Teste falhando**

Write `demos/poupix-mcp-readonly/tests/test_search_docs.py`:
```python
import pytest

from tools.search_docs import search_docs


def test_search_docs_returns_chunks(require_db):
    result = search_docs("o que é uma subtransaction")
    assert "results" in result
    assert len(result["results"]) > 0
    for r in result["results"]:
        assert "section" in r
        assert "content" in r
        assert "similarity" in r
        assert 0.0 <= r["similarity"] <= 1.0


def test_search_docs_ranking_makes_sense(require_db):
    result = search_docs("soft delete deleted_at filtro")
    top_section = result["results"][0]["section"].lower()
    # A seção "Regras de negócio" deve aparecer no top
    assert "regra" in top_section or "soft" in result["results"][0]["content"].lower()
```

- [ ] **Step 2: Implementar**

Write `demos/poupix-mcp-readonly/tools/search_docs.py`:
```python
"""Tool: RAG sobre o handbook. Busca semântica via pgvector cosine similarity."""
import os
from typing import Any

from openai import OpenAI
from pgvector.psycopg import register_vector

from tools._db import readonly_connection

EMBEDDING_MODEL = "text-embedding-3-small"
TOP_K = 3


def _embed_query(text: str) -> list[float]:
    client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))
    response = client.embeddings.create(model=EMBEDDING_MODEL, input=[text])
    return response.data[0].embedding


def search_docs(query_text: str, top_k: int = TOP_K) -> dict[str, Any]:
    """Busca semântica no handbook. Retorna top_k chunks ordenados por similaridade."""
    if not query_text.strip():
        return {"results": [], "error": "Query vazia"}

    query_vec = _embed_query(query_text)

    sql = """
        SELECT section, content, 1 - (embedding <=> %s::vector) AS similarity
        FROM handbook_chunks
        ORDER BY embedding <=> %s::vector
        LIMIT %s;
    """

    with readonly_connection() as conn:
        register_vector(conn)
        with conn.cursor() as cur:
            cur.execute(sql, (query_vec, query_vec, top_k))
            rows = cur.fetchall()

    return {
        "results": [
            {"section": section, "content": content, "similarity": float(sim)}
            for section, content, sim in rows
        ]
    }
```

- [ ] **Step 3: Rodar testes**

Run:
```bash
pytest tests/test_search_docs.py -v
```
Expected: PASS (2 tests).

- [ ] **Step 4: Commit**

```bash
git add demos/poupix-mcp-readonly/tools/search_docs.py demos/poupix-mcp-readonly/tests/test_search_docs.py
git commit -m "Mod 2 demo · poupix MCP: search_docs tool (RAG via pgvector)"
```

---

### Task 16: Server MCP (`server.py`) + integração Claude Desktop

**Files:**
- Create: `demos/poupix-mcp-readonly/server.py`
- Create: `demos/poupix-mcp-readonly/claude_desktop_config.json`
- Modify: `demos/poupix-mcp-readonly/README.md`

Expõe as 3 tools via MCP usando `mcp.server.fastmcp.FastMCP`.

- [ ] **Step 1: Implementar `server.py`**

Write `demos/poupix-mcp-readonly/server.py`:
```python
"""Servidor MCP que expõe 3 tools sobre o snapshot do Poupix.

Roda em STDIO (padrão MCP). Conectado pelo Claude Desktop via config.
"""
from dotenv import load_dotenv
from mcp.server.fastmcp import FastMCP

load_dotenv()

from tools.describe_modules import describe_modules as _describe_modules
from tools.query import query as _query
from tools.search_docs import search_docs as _search_docs

mcp = FastMCP("poupix-mcp-readonly")


@mcp.tool()
def describe_modules() -> dict:
    """Lista módulos e tabelas do Poupix com descrições curadas.

    Use esta tool primeiro quando o usuário fizer uma pergunta sobre dados.
    Retorna a estrutura completa: módulos → tabelas → colunas.
    """
    return _describe_modules()


@mcp.tool()
def search_docs(query: str) -> dict:
    """Busca semântica no handbook do Poupix.

    Use quando precisar entender o SIGNIFICADO de uma entidade, módulo ou regra de negócio
    antes de construir uma query SQL. Retorna até 3 trechos mais relevantes do handbook.

    Args:
        query: pergunta em linguagem natural (ex: "o que é uma subtransaction").
    """
    return _search_docs(query)


@mcp.tool()
def query(sql: str) -> dict:
    """Executa SQL read-only contra o Postgres do Poupix.

    A conexão é feita como role mcp_readonly — só permite SELECT, limitado a 100 linhas e 5s.

    Args:
        sql: query SQL (apenas SELECT é permitido).
    """
    return _query(sql)


if __name__ == "__main__":
    mcp.run()
```

- [ ] **Step 2: Exemplo de config pro Claude Desktop**

Write `demos/poupix-mcp-readonly/claude_desktop_config.json`:
```json
{
  "mcpServers": {
    "poupix-readonly": {
      "command": "/AJUSTE_AQUI/sbs-ai-presentation/demos/poupix-mcp-readonly/.venv/bin/python",
      "args": [
        "/AJUSTE_AQUI/sbs-ai-presentation/demos/poupix-mcp-readonly/server.py"
      ],
      "env": {
        "POUPIX_DB_READONLY_URL": "postgresql://mcp_readonly:mcp_readonly_pw@localhost:55432/poupix",
        "POUPIX_DB_ADMIN_URL": "postgresql://poupix_admin:poupix_admin_pw@localhost:55432/poupix",
        "OPENAI_API_KEY": "sk-..."
      }
    }
  }
}
```

> Substituir `/AJUSTE_AQUI/` pelo path absoluto local. Copiar bloco `mcpServers.poupix-readonly` pra dentro de `~/Library/Application Support/Claude/claude_desktop_config.json`.

- [ ] **Step 3: Validar que o servidor sobe sem erro**

Run:
```bash
cd demos/poupix-mcp-readonly
source .venv/bin/activate
echo '{"jsonrpc":"2.0","method":"tools/list","id":1}' | python server.py 2>/dev/null
```
Expected: resposta JSON com as 3 tools. (O servidor MCP escuta em STDIO; esse smoke test envia um list e fecha.)

- [ ] **Step 4: Atualizar README com instruções de uso**

Write `demos/poupix-mcp-readonly/README.md` (substituir conteúdo):
```markdown
# Demo · Poupix MCP read-only (Caso B)

Servidor MCP em Python que expõe o sistema **Poupix** (sistema pessoal de finanças) ao Claude Desktop via 3 tools.

**Foco didático:** mostrar **schema-aware text-to-SQL** com segurança garantida na camada do banco (role + GRANT SELECT), não na aplicação.

## Arquitetura

```
Claude Desktop ←→ STDIO ←→ server.py ──┬→ describe_modules → information_schema (read-only)
                                       ├→ search_docs      → handbook_chunks  (pgvector)
                                       └→ query            → tabelas SELECT  (mcp_readonly)
```

## Setup

```bash
cd demos/poupix-mcp-readonly

# 1. Subir Postgres
docker compose up -d

# 2. Setup Python
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# 3. Configurar env
cp .env.example .env
# Editar .env — setar OPENAI_API_KEY

# 4. Popular embeddings do handbook
python scripts/ingest_handbook.py

# 5. Validar tools
pytest -v
```

## Conectar ao Claude Desktop

Editar `~/Library/Application Support/Claude/claude_desktop_config.json` adicionando o bloco de `claude_desktop_config.json` deste repo (substituir paths).

Reiniciar Claude Desktop. As 3 tools (`describe_modules`, `search_docs`, `query`) aparecem no painel.

## Perguntas pra testar

- "Quais módulos existem no Poupix?"
- "Quem são os 5 actors com mais transações?"
- "O que significa SubTransaction?"
- "Qual o total de transações por actor no último mês?"

Em cada caso, observe como o Claude **encadeia as tools**: `search_docs` → `describe_modules` → `query`.

## Tools

### `describe_modules`
Introspecta `information_schema.tables` + descrições curadas. Estrutural.

### `search_docs`
RAG via pgvector cosine similarity sobre `handbook_chunks` (preenchida por `scripts/ingest_handbook.py`). Semântico.

### `query`
SQL contra Postgres como `mcp_readonly`. Camadas de proteção:
1. Blocklist de keywords destrutivas (fail-fast no Python).
2. Role no banco com `GRANT SELECT` apenas.
3. Cap de 100 linhas.
4. `statement_timeout` de 5s.

## Regerar o snapshot

Ver `data/README.md`.

## Parar / limpar

```bash
docker compose down -v   # remove volume também
```
```

- [ ] **Step 5: Testar live com Claude Desktop**

Manual:
1. Atualizar config do Claude Desktop com o snippet.
2. Reiniciar Claude.
3. Conferir que `poupix-readonly` aparece como server conectado.
4. Pedir: *"Liste os 5 actors com mais transações no Poupix."*
5. Observar Claude chamar `describe_modules` → `query`.
6. Pedir: *"O que é uma subtransaction no Poupix?"*
7. Observar Claude chamar `search_docs`.

- [ ] **Step 6: Capturar screenshots de backup**

Tirar screenshots dos passos acima — salvar em `modulo-2/assets/poupix-mcp-claude-1.png`, `...-2.png` etc. Backup em caso de falha ao vivo.

- [ ] **Step 7: Commit**

```bash
git add demos/poupix-mcp-readonly/server.py demos/poupix-mcp-readonly/claude_desktop_config.json demos/poupix-mcp-readonly/README.md modulo-2/assets/
git commit -m "Mod 2 demo · poupix MCP: server.py + Claude Desktop integration + backup screenshots"
```

---

### Task 17: Módulo 2 — Setup do deck e Bloco 1 (Recap)

**Files:**
- Create: `modulo-2/slides.md`
- Create: `modulo-2/notas.md`
- Create: `modulo-2/assets/.gitkeep` (se não existe)

- [ ] **Step 1: Criar deck base do Mod 2**

Write `modulo-2/slides.md`:
```markdown
---
theme: seriph
title: "IA na Prática — Módulo 2"
info: |
  Módulo 2 — Engenharia
  Sítio Barreiras · Apresentação interna sobre IA
class: text-center
highlighter: shiki
lineNumbers: true
drawings:
  persist: false
transition: slide-left
mdc: true
---

# IA na Prática

Módulo 2 · Engenharia

<div class="pt-8 opacity-70">
Como construir.
</div>

<!--
Speaker: Os devs e a tech lead estão na sala. Tom: pragmático, técnico, sem mistério.
"O Módulo 1 deu o vocabulário. Hoje a gente desce no código."
-->

<!-- BLOCO 1 · Recap + ponte (3min) -->

---
layout: section
---

# 0 · Quick recap

---
layout: center
---

# Do Módulo 1, vocês saíram com

<v-clicks>

- **Famílias de IA** — generativa vs tradicional
- **LLM prevê próxima palavra** — erra com confiança
- **As 4 perguntas** — gerar/decidir · custo de erro · alternativa sem IA · o que precisa saber
- **Sinais vermelhos** — "aprende sozinho", "ChatGPT já faz", etc.

</v-clicks>

<v-click>

<div class="pt-12 text-xl text-center">
Hoje: <strong>como construir</strong>.
</div>

</v-click>
```

- [ ] **Step 2: Criar `modulo-2/notas.md`**

Write `modulo-2/notas.md`:
```markdown
# Módulo 2 · Roteiro de fala

> Audiência: devs juniors + tech lead. Tom: pragmático, técnico, sem reverência ao tema.

---

## Bloco 1 · Recap + ponte · 3min

**Tempo-alvo:** 3min

**Vibe:** rápido, sem perder tempo. Os devs estavam no Mod 1.

**Falas-chave:**
- "Recap rápido. Quem não estava no Mod 1, dá uma olhada na pasta `modulo-1/`."
- "Hoje a gente desce no código. Tudo que vocês ouviram lá vira concreto."

**Cronometragem:**
- 0:00 — 0:02 → recap visual (4 takeaways)
- 0:02 — 0:03 → entrar no bloco 2
```

- [ ] **Step 3: Garantir asset placeholder**

Run:
```bash
mkdir -p modulo-2/assets && touch modulo-2/assets/.gitkeep
```

- [ ] **Step 4: Renderizar**

Run:
```bash
pnpm dev:m2
```
Expected: deck Mod 2 sobe com cover + recap.

- [ ] **Step 5: Commit**

```bash
git add modulo-2/
git commit -m "Mod 2 · setup deck + Bloco 1 (Recap)"
```

---

### Task 18: Módulo 2 — Bloco 2 (Anatomia LLM, 5min)

**Files:**
- Modify: `modulo-2/slides.md`
- Modify: `modulo-2/notas.md`

**Estrutura (5min, 3 slides):**

1. **Request/response anatomy** — system prompt, user message, completion. Roles.
2. **Tokens, context window, custos** — token ≠ palavra, exemplos de custo (gpt-4o-mini vs gpt-4o vs gpt-4.5).
3. **Régua mental de custo** — "1 doc = X tokens; 1 request com RAG = Y; custo mensal estimado = Z".

- [ ] **Step 1: Adicionar slides do Bloco 2**

Append a `modulo-2/slides.md`:
````markdown

<!-- BLOCO 2 · Anatomia de uma chamada LLM (5min) -->

---
layout: section
---

# 1 · Anatomia de uma chamada LLM

---
layout: default
---

# Estrutura básica de uma request

```python {all|3-5|6-9|10-12}
from openai import OpenAI

client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])

response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {"role": "system", "content": "Você é assistente do Sítio Barreiras."},
        {"role": "user", "content": "Quantos pedidos vencem essa semana?"},
    ],
    temperature=0.2,
    max_tokens=500,
)

print(response.choices[0].message.content)
```

<div class="pt-4 text-sm opacity-70">
3 partes que importam: <strong>model</strong> · <strong>messages</strong> (system + user) · <strong>parâmetros</strong> (temperature, max_tokens)
</div>

---
layout: default
---

# Tokens, contexto e custos

<div class="grid grid-cols-2 gap-6 pt-4">

<div>

**Token** ≈ pedaço de palavra (4 caracteres em média no inglês, ~3 em português).

**"Quanto custa minha banana hoje"** ≈ 8 tokens.

**Context window** — quantos tokens cabem numa chamada (input + output).
- gpt-4o-mini: 128k tokens
- gpt-4o: 128k tokens
- Claude Sonnet 4.5: 1M tokens

</div>

<div>

**Custos (input + output, por 1M tokens, aproximado):**

| Modelo | Input | Output |
|---|---|---|
| gpt-4o-mini | $0.15 | $0.60 |
| gpt-4o | $2.50 | $10.00 |
| Claude Sonnet 4.5 | $3.00 | $15.00 |
| Claude Opus 4.6 | $15.00 | $75.00 |

</div>

</div>

<div class="pt-6 text-sm opacity-70">
<strong>Regra prática:</strong> escolha o modelo mais barato que resolve. Quase tudo passa com 4o-mini.
</div>

---
layout: center
---

# Régua mental de custo

<div class="pt-4 space-y-4 text-lg">

<v-clicks>

- **1 documento médio** (página A4 de texto) ≈ 500–1000 tokens
- **1 chamada com RAG** (3 chunks + pergunta + resposta) ≈ 3000–5000 tokens
- **1000 chamadas/mês com gpt-4o-mini** ≈ **US$ 1–3** (sem brincadeira, é isso)
- **1000 chamadas/mês com gpt-4o** ≈ US$ 30–70
- **1000 chamadas/mês com Opus** ≈ US$ 300+

</v-clicks>

</div>

<v-click>

<div class="pt-8 text-center">
<strong>Use o modelo mais barato que dá conta.</strong> Custo escala linear com uso.
</div>

</v-click>
````

- [ ] **Step 2: Adicionar seção em `modulo-2/notas.md`**

Append a `modulo-2/notas.md`:
```markdown

---

## Bloco 2 · Anatomia de uma chamada LLM · 5min

**Tempo-alvo:** 5min

**Falas-chave:**
- "Token ≠ palavra. Português tem mais tokens por palavra que inglês (custa mais)."
- Mostrar régua de custo: "1000 chamadas com 4o-mini é US$ 1. Não tem desculpa pra começar."
- "Maior pegadinha é ficar empilhando contexto sem precisar — explode custo e degrada qualidade."

**Cronometragem:**
- 0:03 — 0:04 → estrutura básica
- 0:04 — 0:06 → tokens e custos
- 0:06 — 0:08 → régua mental
```

- [ ] **Step 3: Renderizar e commit**

Run `pnpm dev:m2` pra validar. Então:
```bash
git add modulo-2/
git commit -m "Mod 2 · Bloco 2 (Anatomia LLM)"
```

---

### Task 19: Módulo 2 — Bloco 3 (Padrões de integração, 12min)

**Files:**
- Modify: `modulo-2/slides.md`
- Modify: `modulo-2/notas.md`

**Estrutura (12min, 5 slides):**

1. **O espectro** — visual com 6 padrões: prompt direto, few-shot, function calling, tool use, RAG, agents, MCP.
2. **Prompt direto e few-shot** — quando basta.
3. **Function calling e tool use** — pra interagir com sistemas.
4. **RAG** — pra dar contexto seu (slide curto, detalhe vai no MCP).
5. **Caso A · roteirização** — pattern matching: qual padrão aqui? Otimizador clássico chamado via tool use.

- [ ] **Step 1: Adicionar slides do Bloco 3**

Append a `modulo-2/slides.md`:
````markdown

<!-- BLOCO 3 · Padrões de integração (12min) -->

---
layout: section
---

# 2 · Padrões de integração

O espectro completo.

---
layout: default
---

# O espectro — do mais simples ao mais complexo

<div class="pt-4 space-y-3 text-sm">

<v-clicks>

<div class="flex items-center gap-4 border border-gray-700 p-3 rounded">
<div class="text-2xl">1️⃣</div>
<div><strong>Prompt direto</strong> — só uma instrução. Use quando o conhecimento geral basta.</div>
</div>

<div class="flex items-center gap-4 border border-gray-700 p-3 rounded">
<div class="text-2xl">2️⃣</div>
<div><strong>Few-shot</strong> — exemplos no prompt. Use quando quer formato específico ou ensinar padrão.</div>
</div>

<div class="flex items-center gap-4 border border-gray-700 p-3 rounded">
<div class="text-2xl">3️⃣</div>
<div><strong>Function calling / tool use</strong> — LLM chama funções suas. Use quando precisa agir no mundo.</div>
</div>

<div class="flex items-center gap-4 border border-gray-700 p-3 rounded">
<div class="text-2xl">4️⃣</div>
<div><strong>RAG</strong> — busca em base sua, injeta no prompt. Use quando precisa de conhecimento específico seu.</div>
</div>

<div class="flex items-center gap-4 border border-gray-700 p-3 rounded">
<div class="text-2xl">5️⃣</div>
<div><strong>Agent</strong> — LLM em loop com tools. Use quando a tarefa exige múltiplos passos planejados pelo LLM.</div>
</div>

<div class="flex items-center gap-4 border border-gray-700 p-3 rounded">
<div class="text-2xl">6️⃣</div>
<div><strong>MCP</strong> — protocolo padronizado pra expor tools. Coração do próximo bloco.</div>
</div>

</v-clicks>

</div>

---
layout: two-cols
---

# Prompt direto e few-shot

## Prompt direto

```python
"Resume este email em 2 frases:
{email}"
```

Bom pra: resumo, geração de texto, classificação simples.

::right::

## Few-shot

```python
"""Classifique a reclamação como:
- urgente, normal, baixa

Exemplos:
Reclamação: 'Não recebi'
Categoria: urgente

Reclamação: 'Embalagem amassada'
Categoria: baixa

Reclamação: {nova}
Categoria:"""
```

Bom pra: ensinar padrão sem fine-tuning.

---
layout: default
---

# Function calling / tool use

<div class="grid grid-cols-2 gap-6 pt-4">

<div>

**O que é:** você declara funções pro LLM. Ele decide quando chamar uma e com que argumentos.

```python
tools = [{
  "type": "function",
  "function": {
    "name": "listar_pedidos",
    "description": "Lista pedidos por status",
    "parameters": {
      "type": "object",
      "properties": {
        "status": {"type": "string"}
      }
    }
  }
}]
```

</div>

<div>

**Fluxo:**

1. LLM recebe a tool spec
2. Usuário pergunta algo
3. LLM responde *"chame `listar_pedidos(status='pendente')`"*
4. **Você** executa a função
5. Devolve o resultado pro LLM
6. LLM compõe a resposta final

**Lição:** o LLM **não executa nada**. Você executa, ele decide o quê e quando.

</div>

</div>

---
layout: default
---

# RAG · em uma frase

<div class="pt-6 text-center text-2xl">
Antes de perguntar pro LLM, <strong>busque no seu banco / base de conhecimento</strong> e <strong>cole no prompt</strong>.
</div>

<div class="pt-8 grid grid-cols-3 gap-4 text-sm">

<div class="border border-gray-700 p-3 rounded">

**1. Embed**

Cada doc seu vira vetor (embedding).

</div>

<div class="border border-gray-700 p-3 rounded">

**2. Index**

Vetores ficam num vector store (pgvector, FAISS, Pinecone).

</div>

<div class="border border-gray-700 p-3 rounded">

**3. Retrieve**

Pergunta vira vetor → busca vetores próximos → recupera top-k chunks.

</div>

</div>

<div class="pt-6 text-center opacity-70 text-sm">
Detalhes técnicos no próximo bloco — RAG aparece como uma das tools do MCP.
</div>

---
layout: default
---

# Caso A · Roteirização — qual padrão?

<div class="pt-4 grid grid-cols-2 gap-6">

<div>

**O problema:**

Roteirizar 15 entregas com restrições.

**Análise honesta:**

A parte difícil é otimização combinatória — algoritmo clássico (OR-Tools, etc.) faz melhor que qualquer LLM.

**LLM entra como:**

Interface conversacional sobre o otimizador.

</div>

<div>

**Padrão recomendado:**

**Tool use** com 2 tools:
- `gerar_rota(restricoes)` → chama OR-Tools por baixo, devolve rota.
- `explicar_rota(rota)` → texto humano.

LLM gerencia a conversa. **Otimizador faz o trabalho duro.**

**Lição genérica:**

Quando o problema é combinatório/numérico — LLM **não substitui** a matemática. **Compõe.**

</div>

</div>
````

- [ ] **Step 2: Notas do Bloco 3**

Append a `modulo-2/notas.md`:
```markdown

---

## Bloco 3 · Padrões de integração · 12min

**Tempo-alvo:** 12min (2-3min por slide)

**Falas-chave:**
- "Esse é o espectro completo. A maioria das propostas que chegarem caem em algum desses 6."
- No slide de function calling: **repetir** "o LLM não executa nada. Vocês executam."
- No caso A: "quando você ouvir 'IA pra roteirizar', a resposta é 'tool use sobre OR-Tools'."

**Cronometragem:**
- 0:08 — 0:10 → espectro
- 0:10 — 0:12 → prompt + few-shot
- 0:12 — 0:14 → function calling
- 0:14 — 0:16 → RAG (curto)
- 0:16 — 0:20 → Caso A
```

- [ ] **Step 3: Renderizar + commit**

Run `pnpm dev:m2`. Então:
```bash
git add modulo-2/
git commit -m "Mod 2 · Bloco 3 (Padrões de integração)"
```

---

### Task 20: Módulo 2 — Bloco 4 (MCP, 20min) — o coração

**Files:**
- Modify: `modulo-2/slides.md`
- Modify: `modulo-2/notas.md`

**Estrutura (20min, 8 slides):**

1. **O que é MCP** — protocolo padrão pra tools. Comparação: MCP é pra LLM o que USB é pra periféricos.
2. **Skill ad-hoc vs MCP completo** — quando vale cada.
3. **Um MCP por domínio** — auditoria-mcp, logistica-mcp, frutas-mcp. Modularização.
4. **Anatomia de um MCP server** — server + tools + descrições + execução.
5. **Demo · ver o código do Poupix MCP** — embed do `server.py`.
6. **Demo · as 3 tools** — code walk-through cada uma.
7. **Demo ao vivo · Claude usando o Poupix MCP** — abrir Claude Desktop, fazer 3 perguntas.
8. **Segurança no banco, não na app** — role read-only, lição transversal. Slide-ponte: "essa mesma arquitetura funciona no SBS".

- [ ] **Step 1: Adicionar slides do Bloco 4**

Append a `modulo-2/slides.md`:
````markdown

<!-- BLOCO 4 · MCP — coração do módulo (20min) -->

---
layout: section
---

# 3 · MCP

Model Context Protocol — o coração de hoje.

---
layout: center
---

# O que é MCP, em uma frase

<div class="pt-8 text-2xl text-center">
Protocolo padrão pra <strong>conectar LLMs a sistemas externos</strong>.
</div>

<div class="pt-12 grid grid-cols-2 gap-8 text-sm">

<div>

**USB é pra periféricos.**
Você pluga um teclado em qualquer computador, funciona.

</div>

<div>

**MCP é pra LLMs.**
Você pluga um MCP server no Claude / ChatGPT / Cursor, funciona em todos.

</div>

</div>

---
layout: default
---

# Skill ad-hoc vs MCP completo

<div class="grid grid-cols-2 gap-6 pt-4">

<div>

## Skill ad-hoc (script)

```python
# script.py
def listar_pedidos(status):
    return db.query(...)

def listar_normas(termo):
    return rag.search(...)

# E aí no prompt...
"""Aqui estão os pedidos: {listar_pedidos('pendente')}
Pergunta: ..."""
```

✓ Rápido de montar
✗ Acoplado a um caso/script
✗ Não reaproveitável
✗ Sem padrão

</div>

<div>

## MCP completo (server)

```python
# server.py
@mcp.tool()
def listar_pedidos(status: str) -> dict:
    """Lista pedidos por status."""
    ...

@mcp.tool()
def listar_normas(termo: str) -> dict:
    """Busca normas internas."""
    ...

mcp.run()
```

✓ Reaproveitável em qualquer LLM cliente
✓ Spec da tool gerada automaticamente
✓ Padrão da indústria
✗ Setup um pouco maior

</div>

</div>

---
layout: default
---

# Um MCP por domínio

<div class="pt-4">

No SBS hipotético, faria sentido ter **vários MCP servers**, cada um cuidando de uma área:

</div>

<div class="pt-4 grid grid-cols-3 gap-4 text-sm">

<div class="border border-gray-700 p-3 rounded">

### `auditoria-mcp`

Tools:
- `listar_inspecoes`
- `relatorio_nao_conformidades`
- `historico_lote`

</div>

<div class="border border-gray-700 p-3 rounded">

### `logistica-mcp`

Tools:
- `listar_pedidos`
- `status_rota`
- `disponibilidade_motorista`

</div>

<div class="border border-gray-700 p-3 rounded">

### `frutas-mcp`

Tools:
- `lotes_no_estoque`
- `classificacao_qualidade`
- `previsao_vencimento`

</div>

</div>

<div class="pt-8 opacity-70">
<strong>Por quê separar?</strong> Cada MCP tem suas permissões, suas dependências, sua equipe. Mesma lógica de microservices.
</div>

---
layout: default
---

# Anatomia de um MCP server

```python {all|1|3|5-9|11-15|17}
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("poupix-readonly")

@mcp.tool()
def describe_modules() -> dict:
    """Lista módulos do Poupix. Use primeiro pra entender estrutura."""
    return _introspect_schema()

@mcp.tool()
def query(sql: str) -> dict:
    """Executa SQL contra o Poupix. Role read-only."""
    if has_dangerous_keyword(sql):
        return {"error": "Comando proibido."}
    return _run(sql)

mcp.run()
```

<div class="pt-4 text-sm opacity-70">
3 elementos: <strong>FastMCP("nome")</strong> · <strong>@mcp.tool() + docstring</strong> (descrição vai pro LLM) · <strong>mcp.run()</strong>
</div>

---
layout: default
---

# Demo · o Poupix MCP, completo

<<< @/../demos/poupix-mcp-readonly/server.py {all|9-15|18-26|29-37}

---
layout: two-cols
---

# Tool · `describe_modules`

<<< @/../demos/poupix-mcp-readonly/tools/describe_modules.py {30-50}

::right::

# Tool · `search_docs`

<<< @/../demos/poupix-mcp-readonly/tools/search_docs.py {20-45}

<div class="pt-4 text-sm opacity-70">
<code>query</code> tem proteções extras — ver código.
</div>

---
layout: center
class: text-center
---

# Demo · ao vivo

<div class="pt-8 text-xl">
Vamos abrir o Claude Desktop e fazer 3 perguntas pro Poupix MCP.
</div>

<div class="pt-6 grid grid-cols-3 gap-4 text-sm">

<div class="border border-gray-700 rounded p-3">

**1.** "Quais módulos existem no Poupix?"

</div>

<div class="border border-gray-700 rounded p-3">

**2.** "Quem são os 5 actors com mais transações?"

</div>

<div class="border border-gray-700 rounded p-3">

**3.** "O que é uma SubTransaction?"

</div>

</div>

<div class="pt-8 opacity-70">
Observem o Claude <strong>encadeando</strong> as tools: <code>search_docs</code> → <code>describe_modules</code> → <code>query</code>.
</div>

<!--
DEMO AO VIVO. Se falhar, screenshots em assets/.
Tempo: até 8min. Pode estourar — combinado.
-->

---
layout: default
---

# Segurança · no banco, não na app

<div class="grid grid-cols-2 gap-6 pt-4">

<div>

## ❌ Não confie na app

```python
@mcp.tool()
def query(sql: str):
    if "DELETE" in sql.upper():
        return {"error": "..."}
    return execute(sql)
```

LLM pode contornar (concatenação, comentários, encoding).

</div>

<div>

## ✓ Confie no banco

```sql
CREATE ROLE mcp_readonly LOGIN ...;
GRANT USAGE ON SCHEMA public TO mcp_readonly;
GRANT SELECT ON ALL TABLES IN SCHEMA public TO mcp_readonly;
```

Mesmo que o LLM mande DELETE, o banco recusa.

</div>

</div>

<div class="pt-8 text-center text-xl">
<strong>Defesa em profundidade:</strong> as duas camadas, sempre.
</div>

<div class="pt-2 text-center opacity-70 text-sm">
Mesma arquitetura no Sítio Barreiras: role read-only no Postgres + tools modulares.
</div>
````

- [ ] **Step 2: Notas do Bloco 4 (com cronometragem de demo)**

Append a `modulo-2/notas.md`:
```markdown

---

## Bloco 4 · MCP — coração do módulo · 20min

**Tempo-alvo:** 20min — mas é flexível pra cima.

**Falas-chave:**
- "MCP é pra LLM o que USB foi pra periféricos. Pluga e funciona."
- No slide skill vs MCP: "skill é OK pra prototipar. MCP é OK pra ter em produção."
- Demo ao vivo: deixar Claude trabalhar. Não correr.
- Slide de segurança: "Read-only **no banco**. Não na app. **Sempre.**"

**Cronometragem:**
- 0:20 — 0:22 → o que é MCP
- 0:22 — 0:24 → skill vs MCP
- 0:24 — 0:26 → um MCP por domínio
- 0:26 — 0:28 → anatomia
- 0:28 — 0:30 → server.py walkthrough
- 0:30 — 0:32 → 2 tools walkthrough
- 0:32 — 0:38 → **DEMO AO VIVO** (6min, pode estourar)
- 0:38 — 0:40 → segurança no banco

**Plano B se a demo falhar:**
1. Mostrar screenshots em `modulo-2/assets/poupix-mcp-claude-*.png`
2. Mostrar a saída de cada tool diretamente via `psql` ou `python -c "from tools.query import query; print(query('SELECT ...'))"`
3. Última opção: vídeo curto gravado anteriormente.
```

- [ ] **Step 3: Render + commit**

Run `pnpm dev:m2`. O include `<<< @/../demos/poupix-mcp-readonly/server.py` precisa que o path esteja correto — Slidev resolve `@/` como `./` do `slides.md`. Verificar que o código aparece com syntax highlight no slide.

Então:
```bash
git add modulo-2/
git commit -m "Mod 2 · Bloco 4 (MCP — coração do módulo)"
```

---

### Task 21: Módulo 2 — Bloco 5 (Demo inspeção, 12min)

**Files:**
- Modify: `modulo-2/slides.md`
- Modify: `modulo-2/notas.md`

**Estrutura (12min, 4 slides):**

1. **Recap do caso C** — análise de inspeções.
2. **Arquitetura do pipeline** — diagrama ingest → embed → cluster → summarize.
3. **Code walk-through** — embed do `pipeline_runner.py`.
4. **Demo ao vivo** — rodar o pipeline e mostrar o relatório markdown gerado.

- [ ] **Step 1: Adicionar slides**

Append a `modulo-2/slides.md`:
````markdown

<!-- BLOCO 5 · Demo · análise de inspeção (12min) -->

---
layout: section
---

# 4 · Pipeline com IA

Demo · análise de inspeções (caso C).

---
layout: center
---

# Recap do caso C

<div class="pt-4 text-lg text-center">
80 formulários de inspeção. Texto livre. Hoje, leitura manual.
</div>

<div class="pt-8 text-center">
<strong>Pergunta:</strong> que padrões aparecem mais? Quais não-conformidades repetem?
</div>

---
layout: default
---

# Arquitetura

<div class="pt-6 flex justify-center">

<div class="space-y-3 text-center">

<div class="border border-gray-700 px-6 py-2 rounded">**Ingest** · CSV → lista de Inspecao</div>

<div class="text-2xl opacity-50">↓</div>

<div class="border border-gray-700 px-6 py-2 rounded">**Embed** · OpenAI text-embedding-3-small</div>

<div class="text-2xl opacity-50">↓</div>

<div class="border border-gray-700 px-6 py-2 rounded">**Cluster** · KMeans (k via silhouette)</div>

<div class="text-2xl opacity-50">↓</div>

<div class="border border-gray-700 px-6 py-2 rounded">**Summarize** · gpt-4o-mini gera título + resumo por cluster</div>

<div class="text-2xl opacity-50">↓</div>

<div class="border border-gray-700 px-6 py-2 rounded">**Relatório markdown**</div>

</div>

</div>

<div class="pt-6 text-center text-sm opacity-70">
O LLM é uma <strong>peça</strong> do pipeline. Não é o pipeline inteiro.
</div>

---
layout: default
---

# Walk-through · `pipeline_runner.py`

<<< @/../demos/inspecao-pipeline/pipeline_runner.py {all|13-15|17-21|23-32|34-44}

---
layout: center
class: text-center
---

# Demo · ao vivo

<div class="pt-4 text-xl">
<code>python pipeline.py</code>
</div>

<div class="pt-8 opacity-70">
Espera-se relatório com 4–6 clusters (refrigeração, calibre, ferida, etiquetagem...).
<br>Cada cluster com título, resumo, exemplos.
</div>

<!--
DEMO. Rodar do terminal compartilhado. Mostrar tempo de execução (deve ficar abaixo de 1min).
Se falhar: usar a saída salva em assets/inspecao-pipeline-output.md (gerar antes!).
-->
````

- [ ] **Step 2: Gerar saída de backup**

Run:
```bash
cd demos/inspecao-pipeline
source .venv/bin/activate
python pipeline.py > ../../modulo-2/assets/inspecao-pipeline-output.md
```

- [ ] **Step 3: Notas do Bloco 5**

Append a `modulo-2/notas.md`:
```markdown

---

## Bloco 5 · Demo · análise de inspeção · 12min (extensível)

**Tempo-alvo:** 12min — pode estender se a discussão render.

**Falas-chave:**
- "Esse é um exemplo de **IA como peça de software**. Não 'a IA fez tudo'."
- "K é escolhido por silhouette — não chuto. Métrica de qualidade do cluster."
- Apontar: "summarize_cluster usa gpt-4o-mini. Custo? <1 cent por execução."

**Cronometragem:**
- 0:40 — 0:42 → recap caso C
- 0:42 — 0:44 → arquitetura
- 0:44 — 0:48 → walk-through
- 0:48 — 0:52 → demo ao vivo (4min)

**Plano B:** abrir `modulo-2/assets/inspecao-pipeline-output.md` gerado previamente.
```

- [ ] **Step 4: Render + commit**

```bash
git add modulo-2/
git commit -m "Mod 2 · Bloco 5 (Demo análise de inspeção)"
```

---

### Task 22: Módulo 2 — Bloco 6 (Armadilhas, 5min)

**Files:**
- Modify: `modulo-2/slides.md`
- Modify: `modulo-2/notas.md`

**Estrutura (5min, 2 slides):**

1. **5 armadilhas mais comuns** — hallucination, custo descontrolado, falta de eval, drift, PII.
2. **Como propor escopo realista** — quando o chefe disser "bota IA pra X", a checklist do dev.

- [ ] **Step 1: Adicionar slides**

Append a `modulo-2/slides.md`:
````markdown

<!-- BLOCO 6 · Armadilhas + critério de escopo (5min) -->

---
layout: section
---

# 5 · Armadilhas e critério

---
layout: default
---

# 5 armadilhas que vão pegar você

<div class="grid grid-cols-2 gap-4 pt-4 text-sm">

<div class="border border-red-500 rounded p-3">

### 🚩 Hallucination
LLM inventa nomes, IDs, números. Sempre tenha validação a jusante.

</div>

<div class="border border-red-500 rounded p-3">

### 🚩 Custo descontrolado
Loop infinito, contexto crescente, modelo errado. Monitore tokens **desde dia 1**.

</div>

<div class="border border-red-500 rounded p-3">

### 🚩 Falta de eval
Você não sabe se ficou melhor sem medir. Eval set + métricas **antes** de subir pra produção.

</div>

<div class="border border-red-500 rounded p-3">

### 🚩 Drift
Modelos mudam (versão nova, deprecation). Pin versão, re-eval periódico.

</div>

<div class="border border-red-500 rounded p-3 col-span-2">

### 🚩 Vazamento de PII
Dado sensível foi parar no prompt, no log, na resposta. Sanitize antes; nunca registre prompts em produção sem máscara.

</div>

</div>

---
layout: default
---

# "Bota IA pra X" — sua checklist

Quando o chefe propuser, **antes de responder**, percorra mentalmente:

<div class="pt-4 space-y-3">

<v-clicks>

- [ ] É um problema de gerar ou de decidir? (família correta)
- [ ] Já tem solução sem IA? (custo de oportunidade)
- [ ] Qual o custo de erro? (define guard-rails)
- [ ] Que dados ela precisa acessar? (define RAG, MCP, tools)
- [ ] Como vou medir se funciona? (define eval)
- [ ] Quanto vai custar/mês? (define modelo + arquitetura)
- [ ] Quem revisa as respostas? (define humano-in-the-loop)

</v-clicks>

</div>

<v-click>

<div class="pt-6 text-center opacity-70">
Não precisa responder TUDO antes de começar. Mas tem que <strong>saber a pergunta</strong>.
</div>

</v-click>
````

- [ ] **Step 2: Notas + commit**

Append a `modulo-2/notas.md`:
```markdown

---

## Bloco 6 · Armadilhas + escopo · 5min

**Tempo-alvo:** 5min

**Falas-chave:**
- "Eval é a coisa mais pulada e mais importante. Sem eval, vocês estão no escuro."
- Na checklist: "leve isso pro chefe e responda junto. Não tem que ter resposta pra tudo — tem que ter a **pergunta**."

**Cronometragem:**
- 0:52 — 0:55 → armadilhas
- 0:55 — 0:57 → checklist
```

Commit:
```bash
git add modulo-2/
git commit -m "Mod 2 · Bloco 6 (Armadilhas + critério de escopo)"
```

---

### Task 23: Módulo 2 — Bloco 7 (Fechamento + Q&A)

**Files:**
- Modify: `modulo-2/slides.md`
- Modify: `modulo-2/notas.md`

- [ ] **Step 1: Adicionar slides finais**

Append a `modulo-2/slides.md`:
````markdown

<!-- BLOCO 7 · Fechamento + Q&A (resto) -->

---
layout: section
---

# 6 · Pra fechar

---
layout: center
---

# O que vocês levam pra casa

<v-clicks>

- **Padrões de integração** — espectro de 6: prompt, few-shot, function calling, tool use, RAG, agents, MCP.
- **MCP é o padrão da indústria** — escolham MCP completo quando o caso for de produção.
- **Segurança no banco, não na app** — role read-only, defesa em profundidade.
- **IA é peça** — pipeline com IA, agente com IA, MCP com IA. IA não é o sistema inteiro.
- **Eval é não-negociável** — mede ou tá no escuro.

</v-clicks>

---
layout: center
class: text-center
---

# Repositório

<div class="pt-6 text-lg">
<code>github.com/...</code>
</div>

<div class="pt-8 text-sm opacity-70">
Slides, demos, snapshot do Poupix MCP, playbook, referências.
</div>

<div class="pt-8 text-sm">
Issues e PRs bem-vindos. Especialmente pra adicionar casos novos do Sítio Barreiras.
</div>

---
layout: center
class: text-center
---

# Perguntas?

<div class="pt-12 opacity-70">
E se sobrar tempo: vamos abrir o Claude Desktop e brincar.
</div>
````

- [ ] **Step 2: Notas finais**

Append a `modulo-2/notas.md`:
```markdown

---

## Bloco 7 · Fechamento + Q&A · resto

**Falas-chave:**
- "Quem quiser contribuir caso novo, abre PR no repo."
- "Se sobrar tempo, abrimos o Claude e vocês perguntam o que quiserem ao Poupix."

**Cronometragem:**
- 0:57 — 0:60 → recap
- 0:60+ → Q&A
```

- [ ] **Step 3: Render full + commit**

```bash
pnpm dev:m2
# navegar todos os slides
git add modulo-2/
git commit -m "Mod 2 · Bloco 7 (Fechamento + Q&A) — deck Mod 2 completo"
```

---

### Task 24: Referências Mod 2 + README raiz

**Files:**
- Modify: `referencias.md`
- Modify: `README.md`

- [ ] **Step 1: Adicionar seção Mod 2 em `referencias.md`**

Substituir a seção `## (Módulo 2 — referências técnicas vão aqui)` por:

```markdown
## Módulo 2 — referências técnicas

### MCP (Model Context Protocol)

- **Spec oficial**: https://spec.modelcontextprotocol.io/
- **Python SDK**: https://github.com/modelcontextprotocol/python-sdk
- **Lista de servers da comunidade**: https://github.com/modelcontextprotocol/servers

### RAG

- **"Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks"** (Lewis et al., 2020) — paper original. https://arxiv.org/abs/2005.11401
- **pgvector**: https://github.com/pgvector/pgvector — extensão Postgres pra similarity search.
- **"Don't Build A General-Purpose RAG"** (Jason Liu) — quando RAG faz sentido e quando não. https://jxnl.co/writing/

### Function calling e tool use

- **OpenAI function calling**: https://platform.openai.com/docs/guides/function-calling
- **Anthropic tool use**: https://docs.anthropic.com/en/docs/build-with-claude/tool-use

### Agents

- **"Building Effective AI Agents"** (Anthropic, 2024) — sumário de patterns. https://www.anthropic.com/research/building-effective-agents
- **"LLM Agents"** (Lilian Weng) — overview técnico. https://lilianweng.github.io/posts/2023-06-23-agent/

### Eval

- **"Your AI Product Needs Evals"** (Hamel Husain) — por que e como. https://hamel.dev/blog/posts/evals/
- **OpenAI Evals**: https://github.com/openai/evals
- **Promptfoo**: https://www.promptfoo.dev/ — framework de eval prático.

### Custos e modelos

- **OpenAI pricing**: https://openai.com/pricing
- **Anthropic pricing**: https://www.anthropic.com/pricing
- **Comparar modelos**: https://artificialanalysis.ai/

### Segurança e produção

- **OWASP Top 10 for LLM Applications**: https://owasp.org/www-project-top-10-for-large-language-model-applications/
- **"Prompt Injection Explained"** (Simon Willison): https://simonwillison.net/2023/Apr/14/worst-that-can-happen/
```

- [ ] **Step 2: Atualizar README raiz com Setup das demos**

Append (antes da seção de conteúdo) a `README.md`:
```markdown

## Demos

Cada demo é auto-contida em `demos/<nome>/`. Veja o README de cada uma.

### `demos/inspecao-pipeline/` (Caso C)

Pipeline Python que analisa formulários de inspeção via embeddings + clustering + LLM.

```bash
cd demos/inspecao-pipeline
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env  # setar OPENAI_API_KEY
python pipeline.py
```

### `demos/poupix-mcp-readonly/` (Caso B)

Servidor MCP em Python que expõe um Postgres (snapshot sanitizado do Poupix) ao Claude Desktop. Requer Docker.

```bash
cd demos/poupix-mcp-readonly
docker compose up -d
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env  # setar OPENAI_API_KEY
python scripts/ingest_handbook.py
# Conectar ao Claude Desktop seguindo demos/poupix-mcp-readonly/README.md
```
```

- [ ] **Step 3: Commit**

```bash
git add referencias.md README.md
git commit -m "Mod 2 · Update references and root README with demo setup"
```

---

### Task 25: Render full Mod 2 + ensaio cronometrado

**Files:** ajustes inline conforme necessidade.

- [ ] **Step 1: Subir o deck Mod 2**

Run:
```bash
pnpm dev:m2
```

- [ ] **Step 2: Navegar todos os slides**

Esperado: ~28 slides. Conferir:
- Layouts renderizam (section, center, default, two-cols)
- `v-clicks` funcionam
- Includes `<<< @/...` mostram o código com syntax highlight
- Speaker notes acessíveis com `Alt+P`

- [ ] **Step 3: Conferir que o include de código funciona**

Bloco 4 tem `<<< @/../demos/poupix-mcp-readonly/server.py`. Verificar que Slidev resolve esse path — Slidev procura primeiro relativo ao `slides.md`. Se não funcionar, ajustar para path absoluto via `<<< @/../../demos/...` ou usar bloco markdown explícito.

- [ ] **Step 4: Ensaio cronometrado**

Cronometrar leitura das notas pra cada bloco:
- Bloco 1: 3min
- Bloco 2: 5min
- Bloco 3: 12min
- Bloco 4: 20min (+ demo até 8min, total ~28min se estourar)
- Bloco 5: 12min
- Bloco 6: 5min
- Bloco 7: ≥3min

Total previsto: 60–68min sem Q&A. Esperar 75–90min totais incluindo Q&A natural.

- [ ] **Step 5: Ajustes finais (se necessário) + commit**

```bash
git add -A
git commit -m "Mod 2 · ajustes finais pós-ensaio"
```

---

## Self-Review do Plano 2

**Cobertura do spec:**
- ✓ Demo `inspecao-pipeline` (Tasks 1–7) — 4 módulos Python + orchestrador + testes
- ✓ Snapshot Poupix + handbook (Tasks 8–9) — Django command + cópia + doc
- ✓ Demo `poupix-mcp-readonly` (Tasks 10–16) — Docker + init SQL + 3 tools + server MCP + Claude Desktop
- ✓ Módulo 2 — 7 blocos (Tasks 17–23)
- ✓ Referências e README (Task 24)
- ✓ Render + ensaio (Task 25)

**Placeholders:** nenhum. Todas as funções/classes referenciadas têm definição em tasks; todos os snippets de slide têm conteúdo concreto.

**Consistência de tipos/nomes:**
- Funções: `load_inspecoes`, `embed_observacoes`, `cluster_observacoes`, `suggest_k`, `summarize_cluster`, `run_pipeline`, `describe_modules`, `search_docs`, `query`. Usadas consistentemente entre tests e implementação.
- Variáveis de ambiente: `OPENAI_API_KEY`, `POUPIX_DB_ADMIN_URL`, `POUPIX_DB_READONLY_URL`. Mesmos nomes em `.env.example`, `_db.py`, `conftest.py`, `claude_desktop_config.json`.
- Tabelas do snapshot: `transactions_actor`, `transactions_transaction`, `userdata_user`, `handbook_chunks`. Mesmos nomes em SQL init, tests e tools.
- Modelo OpenAI: `text-embedding-3-small` consistente em `embed.py`, `ingest_handbook.py`, `search_docs.py`.

**Tempo total Mod 2:** 3+5+12+20+12+5+3 = **60min** (sem Q&A). Bate com spec ("1h+ demo estende").

**Riscos cobertos no plano:**
- Setup Docker pode falhar — task 10 inclui healthcheck + validação.
- Snapshot pode vazar dado real — task 9 inclui grep de verificação.
- Demo live pode falhar — tasks 16 e 21 incluem backup screenshots / saída pré-gravada.
- Tempo do Bloco 4 pode estourar — notas têm cronometragem e priorização explícita.
