"""Check finite instances of singleton separation and all nine-map certificates.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15333_deciding_singleton_splits/evidence/main.py

Uses the repository checker, exact Python integers and rational numbers.
Allow a few CPU seconds. Quick mode reduces the singleton parameter ranges.
The general obstruction construction and nonattainment over infinite
inputs use the proof. No conclusion on convergence follows from the tests.
"""

from tools import Checker, evidence_parser
from util.nine import nine_maps
from util.singleton import run as singleton_checks


def main():
    args = evidence_parser(
        'Check singleton and nine-map split calculations.'
    ).parse_args()
    check = Checker()
    singleton_checks(check, args.quick)
    nine_maps(check)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
