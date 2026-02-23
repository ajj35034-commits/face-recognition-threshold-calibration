# Face matching thresholds: FAR, FRR and EER

Choose a face matching threshold from your own score data instead of copying a number from a datasheet.

Every face recognition system ends in a threshold: score at or above it is a match. The right value depends on how bad a false accept is for you compared with a false reject, and it is only meaningful on data that looks like your users. Given two lists of similarity scores (same person pairs and different person pairs), this gives you the whole trade-off and a threshold for the false accept rate you can live with.

## Getting started

Needs Python 3.8 or newer and nothing else. From the repository folder:

```bash
cd face-recognition-threshold-calibration
python -m unittest discover -s tests
```

## Example

```python
from far_frr import evaluate

result = evaluate(
    [0.91, 0.88, 0.95, 0.79, 0.84, 0.97],
    [0.12, 0.31, 0.45, 0.22, 0.52, 0.18, 0.62, 0.35],
)
print(result)
```

Result:

```json
{
  "ok": true,
  "eer": 0.0,
  "eer_threshold": 0.79,
  "far_at_eer": 0.0,
  "frr_at_eer": 0.0,
  "d_prime": 4.415352535794969,
  "genuine_mean": 0.89,
  "impostor_mean": 0.34625,
  "counts": {
    "genuine": 6,
    "impostor": 8
  }
}
```

Or from the command line:

```bash
python -m far_frr '[0.91,0.88,0.95,0.79,0.84,0.97]' '[0.12,0.31,0.45,0.22,0.52,0.18,0.62,0.35]'
```

## What it does

- A score at or above the threshold is accepted. FAR is the share of impostor scores accepted, FRR the share of genuine scores rejected.
- `evaluate` sweeps every distinct score as a threshold and returns the equal error rate (where FAR and FRR are closest, averaged) along with the threshold and d-prime, a measure of how well the two distributions separate.
- `threshold_for_far` returns the lowest threshold whose FAR does not exceed your target, with the FRR you pay for it.
- Both functions are exact and need no plotting library. The numbers come straight from counting.

## Known limits

- Scores are only comparable inside one model. Do not mix scores from different recognition models.
- Small impostor sets cannot resolve small FARs. To claim a FAR of 1 in 100,000 you need well over 100,000 impostor comparisons.
- Your test pairs have to look like production: same cameras, lighting and demographics.

## Tests

Run `python -m unittest discover -s tests`. The cases in `tests/cases.json` come from published examples where those exist and from hand-checked values otherwise.

## When you outgrow this

FaceOnLive's face recognition SDK returns a similarity score for every comparison, so the lists this tool needs can come straight from your own test run on your own users.

[FaceOnLive](https://faceonlive.com) · [GitHub](https://github.com/FaceOnLive)

## License

MIT, see [LICENSE](LICENSE).
