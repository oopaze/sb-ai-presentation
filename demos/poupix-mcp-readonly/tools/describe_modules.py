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
