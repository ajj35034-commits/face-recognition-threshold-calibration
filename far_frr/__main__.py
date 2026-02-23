"""Command line entry point: python -m far_frr ..."""
import argparse
import json
import sys

from . import evaluate


def _text(value):
    """'-' reads stdin, '@path' reads a file, anything else is used as given."""
    if value is None:
        return None
    if value == "-":
        return sys.stdin.read()
    if value.startswith("@"):
        with open(value[1:], encoding="utf-8", newline="") as fh:
            return fh.read()
    return value


def _json(value):
    return json.loads(value)


def main(argv=None):
    parser = argparse.ArgumentParser(prog="far-frr", description='Face matching thresholds: FAR, FRR and EER')
    parser.add_argument('genuine', type=_json, help='JSON array of same-person scores')
    parser.add_argument('impostor', type=_json, help='JSON array of different-person scores')
    args = parser.parse_args(argv)

    result = evaluate(args.genuine, args.impostor)
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
