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

    try:
        query_vec = _embed_query(query_text)
    except Exception as e:
        return {"results": [], "error": f"Falha ao gerar embedding: {e}"}

    sql = """
        SELECT section, content, 1 - (embedding <=> %s::vector) AS similarity
        FROM handbook_chunks
        ORDER BY embedding <=> %s::vector
        LIMIT %s;
    """

    try:
        with readonly_connection() as conn:
            register_vector(conn)
            with conn.cursor() as cur:
                cur.execute(sql, (query_vec, query_vec, top_k))
                rows = cur.fetchall()
    except Exception as e:
        return {"results": [], "error": f"Falha no DB: {e}"}

    return {
        "results": [
            {"section": section, "content": content, "similarity": float(sim)}
            for section, content, sim in rows
        ]
    }
