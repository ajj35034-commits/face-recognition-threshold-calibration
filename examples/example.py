import pathlib
import sys

# lets `python examples/example.py` run from a fresh clone, no install needed
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))

from far_frr import evaluate

result = evaluate(
    [0.91, 0.88, 0.95, 0.79, 0.84, 0.97],
    [0.12, 0.31, 0.45, 0.22, 0.52, 0.18, 0.62, 0.35],
)
print(result)
