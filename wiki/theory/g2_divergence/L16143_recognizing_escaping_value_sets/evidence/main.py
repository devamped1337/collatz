"""Check the two rotation identities, parity counts, and accepted extensions.

From the repository root run
uv run --no-sync python wiki/theory/g2_divergence/L16143_recognizing_escaping_value_sets/evidence/main.py
Use Python integers, rational products, and the shared checker. Allow a few
seconds. These checks cover finite segments and small automata. They cannot
verify a limiting occupation law or supply an escaping Collatz orbit.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import product
from math import comb

from tools import Checker, evidence_parser


def check_rotations(steps: int, check: Checker) -> None:
    """Recover the logarithmic identity before reducing modulo one."""
    for a, b, d, i, j in (
        (3, 3, 1, 0, 1),
        (3, 6, 1, 1, 1),
        (3, 18, 1, 1, 2),
        (9, 6, 2, 2, 1),
        (3, 4, 1, 2, 0),
        (5, 8, 1, 3, 0),
    ):
        for c in (-1, 1, 5):
            x = start = 27
            correction = Fraction(1)
            odds = 0
            previous = -1
            for t in range(steps):
                if j or x % 2:
                    index = j * t + i * odds if j else odds
                    gap = index - previous
                    if previous >= 0:
                        check.check('rotation indices', 1 <= gap <= (i + j if j else 1))
                    previous = index
                    if j:
                        left = Fraction(x, start) ** j * 2**index
                        right = correction**j * b ** (d * odds)
                    else:
                        left = Fraction(x, start) ** i * b ** (d * t)
                        right = correction**i * a ** (i * odds)
                    check.check(f'phase {a}, {c}, {b}, {t}', left == right)
                if x % 2:
                    odds += 1
                    correction *= Fraction(a * x + c, a * x)
                    x = (a * x + c) // 2
                else:
                    x //= 2


def check_parities(n: int, check: Checker) -> None:
    """All words on one binary octave for each sign of the additive term."""
    for c in (-1, 1, 5):
        words = set()
        busy = 0
        for start in range(1 << n, 2 << n):
            x, mask = start, 0
            for k in range(n):
                mask += (x % 2) << k
                x = (3 * x + c if x % 2 else x) // 2
            words.add(mask)
            busy += 5 * mask.bit_count() > 3 * n
            check.check('image', 0 < x <= (2 + abs(c)) * 3 ** mask.bit_count())
        check.check('parity bijection', len(words) == 1 << n)
        check.check(
            'odd tail', busy == sum(comb(n, k) for k in range(3 * n // 5 + 1, n + 1))
        )
        check.check('word bound', busy**5 * 108**n <= 3125**n)


def check_automata(b: int, q: int, check: Checker) -> None:
    """Compare continuation counts with accepted words on complete small machines."""
    totals = [0, 0]
    for edges in product(range(q), repeat=b * (q - 2)):
        rows = [(q - 1,) + (1,) * (b - 1)]
        rows += [edges[j : j + b] for j in range(0, len(edges), b)]
        rows.append((q - 1,) * b)
        for mask in range(1, 1 << (q - 2)):
            final = {j + 1 for j in range(q - 2) if mask >> j & 1}
            live = final.copy()
            seen = {0}
            for _ in range(q):
                live |= {j for j, row in enumerate(rows) if live.intersection(row)}
                seen |= {nxt for j in seen for nxt in rows[j]}
            safe = live.copy()
            for _ in range(q):
                safe = {j for j in safe if safe.issuperset(rows[j])}
            dense = bool(safe & seen)
            totals[dense] += 1

            # Simulate every word, starting at the most significant digit.
            states = [0]
            accepted, prefix = [0], [0]
            for _ in range(2 * q):
                states = [nxt for j in states for nxt in rows[j]]
                accepted.append(accepted[-1] + sum(j in final for j in states))
                prefix.append(sum(j in live for j in states))
            for n in range(1, q + 2):
                check.check(
                    'short extension',
                    prefix[n] <= accepted[n + q - 1] - accepted[n - 1],
                )
                if not dense:
                    check.check(
                        'lost extension',
                        prefix[n + q - 1] <= (b ** (q - 1) - 1) * prefix[n],
                    )
            if dense:
                for h in range(2 * q - 2, 2 * q + 1):
                    check.check(
                        'accepted below a power', accepted[h] >= b ** (h - 2 * q + 2)
                    )
    check.check('both cases', min(totals) > 0)
    check.check('all machines', sum(totals) == q ** (b * (q - 2)) * (2 ** (q - 2) - 1))
    print(
        'Base, states, machines without and with a reachable safe state', b, q, *totals
    )


def main() -> int:
    """Run the finite checks for the requested ranges."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    steps, depth = (16, 7) if args.quick else (48, 11)
    print('Shortcut steps and maximum parity length', steps, depth)
    check_rotations(steps, check)
    for n in range(1, depth + 1):
        check_parities(n, check)
    check_automata(2, 3, check)
    check_automata(3, 3, check)
    if not args.quick:
        check_automata(2, 4, check)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
