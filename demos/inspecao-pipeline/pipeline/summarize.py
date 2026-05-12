"""Resume um cluster de observações via LLM."""
import json
import os
from typing import TypedDict

from openai import OpenAI


class ClusterSummary(TypedDict):
    titulo: str
    resumo: str
    exemplos: list[str]


_PROMPT = """Você recebe um conjunto de observações de inspeção de qualidade.
Identifique o tema principal e produza um título curto (3-5 palavras) e um resumo (1-2 frases).
Responda APENAS um JSON com as chaves "titulo" e "resumo".

Observações:
{observacoes}
"""


def summarize_cluster(textos: list[str], model: str = "gpt-4o-mini") -> ClusterSummary:
    """Retorna título, resumo e 3 exemplos do cluster."""
    client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))
    observacoes = "\n".join(f"- {t}" for t in textos)
    prompt = _PROMPT.format(observacoes=observacoes)

    response = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": prompt}],
        response_format={"type": "json_object"},
        temperature=0.2,
    )
    parsed = json.loads(response.choices[0].message.content)

    return ClusterSummary(
        titulo=parsed["titulo"],
        resumo=parsed["resumo"],
        exemplos=textos[:3],
    )
