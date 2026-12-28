"""Compare clocked predecessor classes, path legality, and a lifting obstruction.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16068_profinite_predecessor_coverage/evidence/main.py
Both modes use exact integers, the standard library, and tools. Allow a
few seconds. Use --quick for three of the eight covering examples and
one of two offsets at multiplier 21. No infinite coverage or null-set
assertion is tested.
"""

from __future__ import annotations

from collections import deque
from math import gcd, lcm

from tools import Checker, evidence_parser


def order(base: int, m: int) -> int:
    """Calculate the multiplicative order by trying successive powers."""
    n = 1
    while pow(base, n, m) != 1 % m:
        n += 1
    return n


def covering(
    q: int, d: int, y: int, modulus: int, s: int, t: int, check: Checker
) -> None:
    """Find actual inverse words for every predicted label and replay forward."""
    g = gcd(modulus, d)
    labels = {
        (a, i % s, j % t)
        for a in range(modulus)
        for i in range(lcm(s, order(2, g)))
        for j in range(lcm(t, order(q, g)))
        if (pow(2, i, g) * y - pow(q, j, g) * a) % g == 0
    }
    missing = labels.copy()
    queue = deque([(y, 0, 0)])
    for _ in range(8000):
        x, h, k = queue.popleft()
        label = (x % modulus, h % s, k % t)
        check.check(f'permitted {q=} {d=} {x=}', label in labels)
        if label in missing:
            v = x
            odd = 0
            for _ in range(h):
                odd += v % 2
                v = (q * v + d) // 2 if v % 2 else v // 2
            check.check(f'replay {q=} {d=} {x=}', v == y and odd == k)
            missing.remove(label)
            if not missing:
                break
        queue.append((2 * x, h + 1, k))
        if (2 * x - d) % q == 0:
            queue.append(((2 * x - d) // q, h + 1, k + 1))
    check.check(f'coverage {q=} {d=} {modulus=}', not missing, str(missing))
    print('Multiplier, offset, target, modulus, labels', q, d, y, modulus, len(labels))


def composite(d: int, check: Checker) -> None:
    """Compare the two-block test at 21 with finite forward residues."""
    q = 21
    m = q**2
    period = order(2, m)
    allowed = {d * pow(2, i, q) % q for i in range(order(2, q))}
    # Forward images of two odd blocks modulo q^2 forget the initial site.
    forward = {
        d * (2**b + q) * pow(2, -a - b, m) % m
        for a in range(1, period + 1)
        for b in range(1, period + 1)
    }
    check.check(f'number of successful classes {d=}', len(forward) == 84)
    for y in range(m):
        one = {
            ((y << a) - d) // q % q
            for a in range(1, period + 1)
            if ((y << a) - d) % q == 0
        }
        check.check(f'two odd steps {y=} {d=}', bool(one & allowed) == (y in forward))
        if y not in forward:
            # Only the first odd block is possible. Include arbitrary doublings.
            for n in (1, 3, 6):
                residues = {y * 2**i % (2**n) for i in range(n + 1)}
                for a in range(1, max(n, order(2, q)) + order(2, q) + 1):
                    if ((y << a) - d) % q == 0:
                        x = ((y << a) - d) // q
                        residues.update(x * 2**i % (2**n) for i in range(n + 1))
                bound = n + 1 + n * (n + 1) // 2
                check.check(f'short paths {d=} {y=} {n=}', len(residues) <= bound)


def main() -> int:
    """Run successful and obstructed examples."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    cases = [
        (3, -5, 1, 30, 4, 4),
        (7, 3, 3, 21, 2, 2),
        (21, 1, 11, 21, 2, 2),
        (3, 5, 1, 60, 4, 4),
        (7, 1, 2, 14, 2, 2),
        (9, 5, 1, 15, 4, 2),
        (25, 3, 1, 12, 2, 2),
        (15, 1, 1, 15, 2, 2),
    ]
    for case in cases[:3] if args.quick else cases:
        covering(*case, check)
    for d in (1,) if args.quick else (1, -5):
        composite(d, check)
    p = 1093
    check.check('lifting fails', order(2, p) == order(2, p**2))
    for a in range(1, p):
        if (2**a - 1) % p == 0:
            check.check(f'first odd block {a=}', ((2**a - 1) // p) % p == 0)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
