"""Rebuild official macro-F1 from aggregate truth-by-prediction counts."""
import csv
from pathlib import Path

for path in sorted((Path(__file__).parent / "results").glob("confusion_*.csv")):
    with path.open(encoding="utf-8") as stream:
        header, *rows = csv.reader(stream)
    assert header[1:] == [row[0] for row in rows]
    counts = [list(map(int, row[1:])) for row in rows]
    support = sum(map(sum, counts))
    assert support == 89
    f1 = [2 * row[i] / (sum(row) + sum(col[i] for col in counts))
          for i, row in enumerate(counts)]
    print(f"{path.stem.removeprefix('confusion_'):38} {support}   {sum(f1)/len(f1):.3f}")
