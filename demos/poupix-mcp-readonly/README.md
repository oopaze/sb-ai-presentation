# Demo · Poupix MCP read-only (Caso B)

Servidor MCP em Python que expõe o sistema **Poupix** (sistema pessoal de finanças) ao Claude Desktop via 3 tools. Demonstra **schema-aware text-to-SQL** com segurança garantida no banco (role + GRANT SELECT), não na aplicação.

## Arquitetura

```
Claude Desktop ←→ STDIO ←→ server.py ──┬→ describe_modules → information_schema (read-only)
                                       ├→ search_docs      → handbook_chunks  (pgvector)
                                       └→ query            → tabelas SELECT  (mcp_readonly)
```

## Setup

```bash
cd demos/poupix-mcp-readonly

# 1. Subir Postgres
docker compose up -d

# 2. Setup Python
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# 3. Configurar env
cp .env.example .env
# Editar .env — setar OPENAI_API_KEY=sk-<sua-key>

# 4. Popular embeddings do handbook (precisa OPENAI_API_KEY)
python scripts/ingest_handbook.py

# 5. Validar tools
pytest -v
```

## Conectar ao Claude Desktop

Editar `~/Library/Application Support/Claude/claude_desktop_config.json` (macOS) adicionando o bloco do arquivo `claude_desktop_config.json` deste repo (ajustar paths absolutos e setar `OPENAI_API_KEY`).

Reiniciar Claude Desktop. As 3 tools (`describe_modules`, `search_docs`, `query`) aparecem no painel.

## Perguntas pra testar

- "Quais módulos existem no Poupix?"
- "Quem são os 5 actors com mais transações?"
- "O que significa SubTransaction?"
- "Qual o total de transações por categoria no último mês?"

Em cada caso, observe como o Claude **encadeia as tools**: `search_docs` → `describe_modules` → `query`.

## Tools

### `describe_modules`
Introspecta `information_schema.tables` + descrições curadas. Estrutural.

### `search_docs`
RAG via pgvector cosine similarity sobre `handbook_chunks` (preenchida por `scripts/ingest_handbook.py`). Semântico.

### `query`
SQL contra Postgres como `mcp_readonly`. Camadas de proteção:
1. Blocklist de keywords destrutivas (fail-fast no Python).
2. Role no banco com `GRANT SELECT` apenas.
3. Cap de 100 linhas.
4. `statement_timeout` de 5s.

## Regerar o snapshot

Ver `data/README.md`. Por enquanto o snapshot é sintético — o dump real virá quando o Django management command for executado (Plano 2 · T08).

## Parar / limpar

```bash
docker compose down       # mantém volume (dados persistem)
docker compose down -v    # remove volume também (snapshot recarrega na próxima vez)
```

## Status atual

- ✅ Docker / Postgres + pgvector
- ✅ Tools `describe_modules` e `query` rodam contra DB real
- ⚠️ Tool `search_docs` precisa de embeddings — rode `scripts/ingest_handbook.py` (com OPENAI_API_KEY)
- ⚠️ Snapshot é sintético — substituir pelo real quando T08 (Django command) estiver pronto
