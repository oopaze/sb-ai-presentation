"""CLI entrypoint: roda o pipeline contra data/inspecoes.csv e imprime o relatório."""
import sys
from pathlib import Path

from dotenv import load_dotenv

from pipeline_runner import run_pipeline


def main() -> int:
    load_dotenv()
    csv = Path(__file__).parent / "data" / "inspecoes.csv"
    if not csv.exists():
        print(f"CSV não encontrado em {csv}", file=sys.stderr)
        return 1
    report = run_pipeline(csv)
    print(report)
    return 0


if __name__ == "__main__":
    sys.exit(main())
