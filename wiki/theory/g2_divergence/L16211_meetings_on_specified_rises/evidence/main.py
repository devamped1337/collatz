"""Certify the small visitors at the four examples of Subbarao.

From the repository root run
uv run --no-sync python wiki/theory/g2_divergence/L16211_meetings_on_specified_rises/evidence/main.py

Allow several minutes. Use --quick for the bounded trees and affine
checks only. The complete computation uses one core and requires c++
with C++20 and unsigned 128-bit integers. Neither run proves transfer.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

from tools import Checker, evidence_parser


def main() -> int:
    """Check every visitor and lift with the verifier in the paper."""
    args = evidence_parser(__doc__ or 'Check smaller odd visitors.').parse_args()
    checker = Checker()
    program = Path(__file__).resolve().parents[5] / 'paper' / 'checks' / 'meetings.py'
    command = [sys.executable, '-I', '-B', str(program)]
    if args.quick:
        command.append('--quick')
    result = subprocess.run(command, check=False)  # noqa: S603 -- local verifier
    label = 'Peak cutoff only' if args.quick else 'Full visitor lists and exclusions'
    checker.check(label, result.returncode == 0)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
