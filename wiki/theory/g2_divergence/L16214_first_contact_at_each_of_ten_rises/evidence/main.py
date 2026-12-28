"""Check the inverse words and the three tree bounds for every rise.

From the repository root run
uv run --no-sync python wiki/theory/g2_divergence/L16214_first_contact_at_each_of_ten_rises/evidence/main.py

Allow a few seconds. The certificate uses only integer arithmetic.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

from tools import Checker, evidence_parser


def main() -> int:
    """Run the finite part of the proof from the paper."""
    evidence_parser(__doc__ or 'Check the three trees.', quick=False).parse_args()
    checker = Checker()
    program = Path(__file__).resolve().parents[5] / 'paper' / 'checks' / 'rises.py'
    command = [sys.executable, '-I', '-B', str(program)]
    result = subprocess.run(command, check=False)  # noqa: S603 -- local verifier
    checker.check(
        'Eleven progressions and thirty-three exclusions', result.returncode == 0
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
