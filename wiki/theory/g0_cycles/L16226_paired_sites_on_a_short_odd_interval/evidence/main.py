"""Check the integer pair bound and the two history recurrences.

From the repository root run
uv run --no-sync python wiki/theory/g0_cycles/L16226_paired_sites_on_a_short_odd_interval/evidence/main.py
Allow fifteen seconds. The check uses only integer arithmetic.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

from tools import Checker, evidence_parser


def main() -> int:
    """Run the two path counts in the paper."""
    evidence_parser(__doc__ or 'Check paired sites.', quick=False).parse_args()
    checker = Checker()
    program = Path(__file__).resolve().parents[5] / 'paper' / 'checks' / 'pairs.py'
    command = [sys.executable, '-I', '-B', str(program)]
    result = subprocess.run(command, check=False)  # noqa: S603 -- local verifier
    checker.check(
        'Small cycles, forward residues, and history counts', result.returncode == 0
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
