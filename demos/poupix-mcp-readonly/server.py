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
