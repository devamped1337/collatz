"""Check prediction by messages and site recovery from the final record.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16033_entropy_of_low_digit_messages/evidence/main.py
Use tools, Python integers, and fractions. Allow a few seconds for
low blocks through 7 bits (4 with --quick) and 5 high bits. These
finite checks do not certify asymptotic loss or memory estimates.
"""

from __future__ import annotations

from collections import defaultdict
from fractions import Fraction

from tools import Checker, evidence_parser


def record(x: int, length: int) -> tuple[int, int]:
    """Count odd departures and keep the final site."""
    j = 0
    for _ in range(length):
        j += x % 2
        x = (3 * x + 1 if x % 2 else x) // 2
    return j, x


def visit_five(x: int) -> int:
    """Test a finite-defect mark, including its extension at zero."""
    for _ in range(512):
        if x == 5:
            return 1
        if x <= 1:
            return 0
        x = 3 * (x // 2) + 2 if x % 2 else x // 2
    raise ArithmeticError('visit to five unresolved')


def check_recovery(n: int, full: list[tuple[int, int]], check: Checker) -> int:
    """Check reconstruction at every cut and count ambiguous reduced states."""
    ambiguous = 0
    for length in range(n + 1):
        size = 1 << length
        modulus = 1 << (n - length)
        decoded = {}
        choices = defaultdict(set)
        for r, (_, final) in enumerate(full):
            w, v = divmod(r, size)
            j, y = record(v, length)
            state = j, y % modulus
            choices[state].add(y)
            key = w, state, final
            check.check(f'recovery {n}, {length}, {r}', decoded.setdefault(key, y) == y)
        ambiguous += sum(len(group) > 1 for group in choices.values())
    return ambiguous


def check_intercepts(full: list[tuple[int, int]], check: Checker) -> None:
    """Vary the first site on each count slice against every second record."""
    sites = defaultdict(set)
    for j, y in full:
        sites[j].add(y)
    for k, z in set(full):
        for j, group in sites.items():
            scale = 3 ** abs(j - k)
            values = {z - scale * y if j <= k else y - scale * z for y in group}
            check.check(f'intercepts {k}, {z}, {j}', len(values) == len(group))


def check_loss(n: int, full: list[tuple[int, int]], check: Checker) -> int:
    """Compare the conditional mean error and half the paired difference."""
    total = 0
    for m in range(32):
        groups = defaultdict(list)
        for r, (j, y) in enumerate(full):
            mark = visit_five((m << n) + r)
            if m > 5:
                check.check(f'lift {n}, {m}, {r}', visit_five(3**j * m + y) == mark)
            groups['all', 0].append(mark)
            groups['count', j].append(mark)
            groups['record', (j, y)].append(mark)
            groups['top', (j, r >> (n // 2))].append(mark)
        for key, marks in groups.items():
            size = len(marks)
            mean = Fraction(sum(marks), size)
            error = sum((value - mean) ** 2 for value in marks)
            paired = sum((a - b) ** 2 for a in marks for b in marks)
            check.check(f'variance {n}, {m}, {key}', 2 * size * error == paired)
            if m > 5 and key[0] == 'record':
                check.check(f'perfect {n}, {m}, {key}', error == 0)
            total += error > 0
    return total


def main() -> int:
    """Include both strict losses and prefixes with distinct lifts."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    maximum = 4 if args.quick else 7
    ambiguous = losses = 0
    for n in range(1, maximum + 1):
        full = [record(r, n) for r in range(1 << n)]
        ambiguous += check_recovery(n, full, check)
        check_intercepts(full, check)
        losses += check_loss(n, full, check)
    print(
        'Maximum length, ambiguous states, nonconstant cells',
        maximum,
        ambiguous,
        losses,
    )
    check.check('residue loses information', ambiguous > 0)
    check.check('imperfect prediction', losses > 0)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
