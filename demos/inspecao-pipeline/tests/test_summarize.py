import json
from unittest.mock import MagicMock, patch

from pipeline.summarize import summarize_cluster


@patch("pipeline.summarize.OpenAI")
def test_summarize_cluster_returns_titulo_resumo(mock_openai_class):
    mock_client = MagicMock()
    mock_openai_class.return_value = mock_client
    mock_client.chat.completions.create.return_value = MagicMock(
        choices=[
            MagicMock(
                message=MagicMock(
                    content=json.dumps(
                        {
                            "titulo": "Refrigeração inadequada",
                            "resumo": "Lotes chegaram com temperatura acima da norma.",
                        }
                    )
                )
            )
        ]
    )

    result = summarize_cluster(
        ["Caminhão chegou a 15°C", "Refrigeração mal regulada", "Temperatura acima de 14°C"]
    )

    assert result["titulo"] == "Refrigeração inadequada"
    assert "temperatura" in result["resumo"].lower()
    assert "exemplos" in result
    assert len(result["exemplos"]) <= 3
