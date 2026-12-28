"""Check the finite signed graph in the Christoffel classification.

From the repository root run
uv run --no-sync python wiki/theory/g0_cycles/L16209_christoffel_words_in_both_orientations/evidence/main.py

Allow a second. This runs the signed interval check in the paper using
integer arithmetic. The reduction to the graph is in the proof.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

from tools import Checker, evidence_parser


def main() -> int:
    """Run the cutoff, descent, and cycle checks for all signed starts."""
    evidence_parser(__doc__ or 'Check the signed interval.', quick=False).parse_args()
    checker = Checker()
    program = Path(__file__).resolve().parents[5] / 'paper' / 'checks' / 'signed.py'
    result = subprocess.run(  # noqa: S603 -- run the paper's certificate
        [sys.executable, '-I', '-B', program], check=False
    )
    checker.check(
        'Height cutoff, signed laps, exits, and basin counts', result.returncode == 0
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
