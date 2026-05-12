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

    from pgvector.psycopg import register_vector

    with admin_connection() as conn:
        register_vector(conn)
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
