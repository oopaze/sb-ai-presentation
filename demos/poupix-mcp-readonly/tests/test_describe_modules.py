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
