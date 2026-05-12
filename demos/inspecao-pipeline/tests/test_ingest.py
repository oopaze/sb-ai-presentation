from pathlib import Path

import pytest

from pipeline.ingest import Inspecao, load_inspecoes


@pytest.fixture
def sample_csv(tmp_path):
    csv = tmp_path / "sample.csv"
    csv.write_text(
        "id,lote_id,inspetor,data,aparencia,firmeza,calibre,observacao_livre\n"
        "1,L0001,Carla,2026-01-15,7,8,6,\"Calibre irregular.\"\n"
        "2,L0002,Roberto,2026-01-16,9,9,9,\"Lote excelente.\"\n"
    )
    return csv


def test_load_inspecoes_returns_list_of_inspecao(sample_csv):
    inspecoes = load_inspecoes(sample_csv)
    assert len(inspecoes) == 2
    assert all(isinstance(i, Inspecao) for i in inspecoes)


def test_load_inspecoes_parses_fields(sample_csv):
    inspecoes = load_inspecoes(sample_csv)
    first = inspecoes[0]
    assert first.id == 1
    assert first.lote_id == "L0001"
    assert first.inspetor == "Carla"
    assert first.aparencia == 7
    assert "Calibre irregular" in first.observacao_livre
