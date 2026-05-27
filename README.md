# Apresentações sobre IA — Sítio Barreiras

Material das duas apresentações internas sobre Inteligência Artificial para o time do **Sítio Barreiras** (agro/distribuidora de frutas).

## Módulos

| Módulo | Audiência | Duração | Arquivos |
|---|---|---|---|
| **1 · Núcleo de Gestão** | Auditores, comunicação, suporte de TI, gerente, produto, devs juniors, tech lead | 1h | [modulo-1/](modulo-1/) |
| **2 · Engenharia** | Devs juniors + tech lead | 1h+ (demo estende) | [modulo-2/](modulo-2/) |

## Rodar localmente

Requer Node.js 18+ e pnpm.

```bash
pnpm install
pnpm dev:m1   # abre Módulo 1 em http://localhost:3030
pnpm dev:m2   # abre Módulo 2
```

## Estrutura

```
modulo-1/, modulo-2/        Slides Slidev (slides.md) e roteiro (notas.md)
demos/                       Demos Python rodáveis (Mod 2)
todo-api-sdd/                API de tarefas construída com SDD (demo Mod 2)
todo-api-vibe-coding/        Mesma API construída via vibe coding (comparação)
minissistema/                Descrição do SBS fictício (framing dos slides)
playbook/                    Guia rápido de avaliação de propostas de IA
referencias.md               Leituras recomendadas
docs/superpowers/            Spec e planos (processo de design)
```

## Demos

Cada demo é auto-contida em `demos/<nome>/`. Veja o README de cada uma.

### `demos/inspecao-pipeline/` (Caso C)

Pipeline Python que analisa formulários de inspeção via embeddings + clustering + LLM.

```bash
cd demos/inspecao-pipeline
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
echo 'OPENAI_API_KEY=sk-...' > .env
python pipeline.py
```

### `demos/poupix-mcp-readonly/` (Caso B)

Servidor MCP em Python que expõe um Postgres (snapshot sintético do Poupix) ao Claude Desktop. Requer Docker.

```bash
cd demos/poupix-mcp-readonly
docker compose up -d
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env  # setar OPENAI_API_KEY
python scripts/ingest_handbook.py
# Conectar ao Claude Desktop seguindo demos/poupix-mcp-readonly/README.md
```

## Conteúdo

Spec completa: [docs/superpowers/specs/2026-05-11-sbs-ai-presentation-design.md](docs/superpowers/specs/2026-05-11-sbs-ai-presentation-design.md)
