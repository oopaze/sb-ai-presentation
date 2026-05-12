"""Clustering via KMeans com sugestão de k por silhouette."""
import numpy as np
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score


def cluster_observacoes(embeddings: np.ndarray, k: int) -> np.ndarray:
    """Aplica KMeans e retorna labels (N,)."""
    km = KMeans(n_clusters=k, random_state=42, n_init=10)
    return km.fit_predict(embeddings)


def suggest_k(embeddings: np.ndarray, k_min: int = 2, k_max: int = 10) -> int:
    """Sugere o melhor k entre k_min e k_max por silhouette score."""
    best_k = k_min
    best_score = -1.0
    for k in range(k_min, min(k_max, len(embeddings) - 1) + 1):
        km = KMeans(n_clusters=k, random_state=42, n_init=10)
        labels = km.fit_predict(embeddings)
        score = silhouette_score(embeddings, labels)
        if score > best_score:
            best_score = score
            best_k = k
    return best_k
