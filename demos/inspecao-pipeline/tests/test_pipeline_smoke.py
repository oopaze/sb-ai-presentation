from unittest.mock import MagicMock, patch

import numpy as np

from pipeline_runner import run_pipeline


@patch("pipeline.summarize.OpenAI")
@patch("pipeline.embed.OpenAI")
def test_run_pipeline_end_to_end(mock_embed_openai, mock_summ_openai, tmp_path):
    csv = tmp_path / "test.csv"
    csv.write_text(
        "id,lote_id,inspetor,data,aparencia,firmeza,calibre,observacao_livre\n"
        + "\n".join(
            f"{i},L{i:04d},Carla,2026-01-{(i%28)+1:02d},7,7,7,\"Observacao {i}\""
            for i in range(1, 11)
        )
    )

    mock_embed_client = MagicMock()
    mock_embed_openai.return_value = mock_embed_client
    mock_embed_client.embeddings.create.return_value = MagicMock(
        data=[MagicMock(embedding=np.random.rand(1536).tolist()) for _ in range(10)]
    )

    mock_summ_client = MagicMock()
    mock_summ_openai.return_value = mock_summ_client
    mock_summ_client.chat.completions.create.return_value = MagicMock(
        choices=[
            MagicMock(
                message=MagicMock(
                    content='{"titulo": "Cluster X", "resumo": "Resumo X"}'
                )
            )
        ]
    )

    report = run_pipeline(csv_path=csv, k=2)

    assert "# Relatório de Inspeções" in report
    assert "Cluster X" in report
