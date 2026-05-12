-- Habilita a extensão pgvector e cria a tabela de embeddings do handbook.

CREATE EXTENSION IF NOT EXISTS vector;

CREATE TABLE handbook_chunks (
    id SERIAL PRIMARY KEY,
    section TEXT NOT NULL,
    content TEXT NOT NULL,
    embedding vector(1536) NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE INDEX ON handbook_chunks USING hnsw (embedding vector_cosine_ops);

-- mcp_readonly precisa de SELECT também na tabela de embeddings
GRANT SELECT ON handbook_chunks TO mcp_readonly;
