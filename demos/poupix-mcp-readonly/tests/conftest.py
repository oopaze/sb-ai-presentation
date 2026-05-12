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
