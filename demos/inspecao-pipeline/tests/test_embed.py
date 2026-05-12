from unittest.mock import MagicMock, patch

import numpy as np

from pipeline.embed import embed_observacoes


@patch("pipeline.embed.OpenAI")
def test_embed_observacoes_returns_array(mock_openai_class):
    mock_client = MagicMock()
    mock_openai_class.return_value = mock_client
    mock_client.embeddings.create.return_value = MagicMock(
        data=[
            MagicMock(embedding=[0.1] * 1536),
            MagicMock(embedding=[0.2] * 1536),
        ]
    )

    result = embed_observacoes(["texto 1", "texto 2"])

    assert isinstance(result, np.ndarray)
    assert result.shape == (2, 1536)
    mock_client.embeddings.create.assert_called_once()


@patch("pipeline.embed.OpenAI")
def test_embed_observacoes_uses_text_embedding_3_small(mock_openai_class):
    mock_client = MagicMock()
    mock_openai_class.return_value = mock_client
    mock_client.embeddings.create.return_value = MagicMock(
        data=[MagicMock(embedding=[0.1] * 1536)]
    )

    embed_observacoes(["t"])

    call_kwargs = mock_client.embeddings.create.call_args.kwargs
    assert call_kwargs["model"] == "text-embedding-3-small"
    assert call_kwargs["input"] == ["t"]
