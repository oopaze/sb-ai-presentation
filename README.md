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
minissistema/                Descrição do SBS fictício (framing dos slides)
playbook/                    Guia rápido de avaliação de propostas de IA
referencias.md               Leituras recomendadas
docs/superpowers/            Spec e planos (processo de design)
```

## Conteúdo

Spec completa: [docs/superpowers/specs/2026-05-11-sbs-ai-presentation-design.md](docs/superpowers/specs/2026-05-11-sbs-ai-presentation-design.md)
