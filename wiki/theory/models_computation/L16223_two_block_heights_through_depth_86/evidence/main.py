"""Count all starts through depth 86 in the two-block problem.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/L16223_two_block_heights_through_depth_86/evidence/main.py

Allow about half an hour on one core with a C++17 compiler supporting
unsigned 128-bit arithmetic. The short run with --quick checks through 73.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

from tools import Checker, evidence_parser


def main() -> int:
    """Use the same height search as the paper."""
    args = evidence_parser(__doc__ or 'Check two-block heights.').parse_args()
    checker = Checker()
    program = Path(__file__).resolve().parents[5] / 'paper' / 'checks' / 'heights.py'
    command = [sys.executable, '-I', '-B', str(program)]
    if args.quick:
        command.append('--quick')
    result = subprocess.run(command, check=False)  # noqa: S603 -- local verifier
    label = 'Through depth 73' if args.quick else 'Through depth 86'
    checker.check(label, result.returncode == 0)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
