from unittest.mock import MagicMock, patch

import pytest

from tools.search_docs import search_docs


@pytest.fixture
def has_indexed_handbook(require_db):
    """Skip live RAG tests if handbook_chunks is empty."""
    from tools._db import readonly_connection
    with readonly_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT COUNT(*) FROM handbook_chunks")
            count = cur.fetchone()[0]
    if count == 0:
        pytest.skip(
            "handbook_chunks vazio — rode `python scripts/ingest_handbook.py` "
            "(precisa OPENAI_API_KEY) antes de testar search_docs"
        )
    return True


def test_search_docs_empty_query_returns_error():
    """Mesmo sem DB, query vazia deve falhar antes."""
    result = search_docs("")
    assert "error" in result
    assert "results" in result


def test_search_docs_returns_chunks(has_indexed_handbook):
    result = search_docs("o que é uma subtransaction")
    assert "results" in result
    assert len(result["results"]) > 0
    for r in result["results"]:
        assert "section" in r
        assert "content" in r
        assert "similarity" in r
        assert 0.0 <= r["similarity"] <= 1.0


def test_search_docs_ranking_makes_sense(has_indexed_handbook):
    result = search_docs("soft delete deleted_at filtro")
    assert len(result["results"]) > 0
    top = result["results"][0]
    # A "Regras de negócio" section deve aparecer no top, OU
    # o conteúdo do top deve mencionar soft/delete
    is_regras = "regra" in top["section"].lower()
    mentions_soft = "soft" in top["content"].lower() or "delete" in top["content"].lower()
    assert is_regras or mentions_soft
