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
