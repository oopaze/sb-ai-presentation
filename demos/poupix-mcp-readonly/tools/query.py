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
