# Dados da demo Poupix MCP

- **`snapshot.sql`** — schema + seed sintético do Poupix. Carregado automaticamente pelo Postgres do docker-compose (volume `./data:/docker-entrypoint-initdb.d`).

  **Por enquanto este é um snapshot SINTÉTICO de demonstração** (dados inventados). O dump real sanitizado virá quando o Django management command for executado (Plano 2 · T08, atualmente adiado).

- **`poupix-handbook.md`** — documentação do domínio. Lida pelo `scripts/ingest_handbook.py` e indexada em pgvector. Acessada pela tool `search_docs`.

## Regerar o snapshot real (quando T08 estiver pronto)

No repositório `bills-manager`:

```bash
python backend/manage.py export_sanitized_dump --output /tmp/snapshot.sql
```

E aqui:

```bash
cp /tmp/snapshot.sql demos/poupix-mcp-readonly/data/snapshot.sql
```
