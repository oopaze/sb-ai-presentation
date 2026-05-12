"""Carrega o CSV de inspeções em objetos tipados."""
import csv
from dataclasses import dataclass
from datetime import date
from pathlib import Path


@dataclass
class Inspecao:
    id: int
    lote_id: str
    inspetor: str
    data: date
    aparencia: int
    firmeza: int
    calibre: int
    observacao_livre: str


def load_inspecoes(csv_path: Path) -> list[Inspecao]:
    """Lê o CSV e retorna a lista de Inspeção."""
    with open(csv_path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        return [
            Inspecao(
                id=int(row["id"]),
                lote_id=row["lote_id"],
                inspetor=row["inspetor"],
                data=date.fromisoformat(row["data"]),
                aparencia=int(row["aparencia"]),
                firmeza=int(row["firmeza"]),
                calibre=int(row["calibre"]),
                observacao_livre=row["observacao_livre"],
            )
            for row in reader
        ]
