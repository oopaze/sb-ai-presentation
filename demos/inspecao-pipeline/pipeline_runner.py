"""Orquestra ingest → embed → cluster → summarize → relatório markdown."""
from collections import Counter
from pathlib import Path

from pipeline.cluster import cluster_observacoes, suggest_k
from pipeline.embed import embed_observacoes
from pipeline.ingest import load_inspecoes
from pipeline.summarize import summarize_cluster


def run_pipeline(csv_path: Path, k: int | None = None) -> str:
    """Roda o pipeline e retorna o relatório em markdown."""
    inspecoes = load_inspecoes(csv_path)
    textos = [i.observacao_livre for i in inspecoes]

    embeddings = embed_observacoes(textos)
    if k is None:
        k = suggest_k(embeddings, k_min=2, k_max=8)
    labels = cluster_observacoes(embeddings, k=k)

    clusters: dict[int, list[str]] = {}
    for label, texto in zip(labels, textos):
        clusters.setdefault(int(label), []).append(texto)

    sizes = Counter(labels.tolist())
    total = len(inspecoes)

    lines = [
        "# Relatório de Inspeções",
        f"\n**Total de inspeções analisadas:** {total}",
        f"**Clusters identificados:** {k}",
        "",
    ]

    for label, textos_cluster in sorted(clusters.items(), key=lambda x: -sizes[x[0]]):
        summary = summarize_cluster(textos_cluster)
        pct = (sizes[label] / total) * 100
        lines.append(f"## {summary['titulo']}  ({sizes[label]} inspeções, {pct:.0f}%)")
        lines.append("")
        lines.append(summary["resumo"])
        lines.append("")
        lines.append("**Exemplos:**")
        for ex in summary["exemplos"]:
            lines.append(f"- {ex}")
        lines.append("")

    return "\n".join(lines)
