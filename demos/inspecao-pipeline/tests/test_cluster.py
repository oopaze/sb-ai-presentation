import numpy as np

from pipeline.cluster import cluster_observacoes, suggest_k


def test_cluster_returns_labels_for_each_input():
    embeddings = np.random.rand(20, 64).astype(np.float32)
    labels = cluster_observacoes(embeddings, k=4)
    assert labels.shape == (20,)
    assert set(labels.tolist()) <= {0, 1, 2, 3}


def test_cluster_groups_similar_vectors_together():
    # Dois grupos sintéticos bem separados
    g1 = np.tile([1.0, 0.0, 0.0, 0.0], (10, 1)) + np.random.normal(0, 0.01, (10, 4))
    g2 = np.tile([0.0, 1.0, 0.0, 0.0], (10, 1)) + np.random.normal(0, 0.01, (10, 4))
    embeddings = np.vstack([g1, g2]).astype(np.float32)

    labels = cluster_observacoes(embeddings, k=2)

    # Cada grupo deve cair em um único cluster
    assert len(set(labels[:10].tolist())) == 1
    assert len(set(labels[10:].tolist())) == 1
    assert labels[0] != labels[10]


def test_suggest_k_returns_reasonable_value():
    embeddings = np.random.rand(30, 64).astype(np.float32)
    k = suggest_k(embeddings, k_min=2, k_max=8)
    assert 2 <= k <= 8
