"""Gera embeddings via OpenAI."""
import os

import numpy as np
from openai import OpenAI


def embed_observacoes(textos: list[str], model: str = "text-embedding-3-small") -> np.ndarray:
    """Retorna ndarray (N, dim) com embeddings dos textos."""
    client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))
    response = client.embeddings.create(model=model, input=textos)
    vectors = [item.embedding for item in response.data]
    return np.array(vectors, dtype=np.float32)
