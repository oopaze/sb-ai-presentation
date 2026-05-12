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
