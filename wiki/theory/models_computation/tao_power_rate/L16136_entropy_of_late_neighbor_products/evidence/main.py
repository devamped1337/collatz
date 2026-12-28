"""Exercise the selector, lifted clocks, and rational bound in L16136.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16136_entropy_of_late_neighbor_products/evidence/main.py
A few seconds with integers only. Add --quick for shorter paths and
fewer denominators. Neither the transfer nor the limit is tested.
"""

from __future__ import annotations

from itertools import product

from tools import Checker, evidence_parser


def detector(check: Checker) -> None:
    """Try both orders of every dead or admissible high pair."""
    words = [(0,) * 11]
    for bits in product((0, 1), repeat=11):
        if any(sum(bits[i : i + 2]) > 1 for i in range(10)):
            continue
        if any(sum(bits[i : i + 3]) < 1 for i in range(9)):
            continue
        if any(sum(bits[i : i + 5]) < 2 for i in range(7)):
            continue
        words.append(bits)
        for i in range(9):
            check.check(
                f'triple {bits} {i}',
                bits[i] * bits[i + 2] == sum(bits[i : i + 3]) - 1,
            )
    check.check('allowed words including dead', len(words) == 22)
    for left, right in product(words, repeat=2):
        delta = [x - y for x, y in zip(left, right, strict=True)]
        signed = [delta[i] * delta[i + 2] for i in range(9)]
        keep = any(signed[i : i + 3] == [0, 1, 0] for i in range(7))
        check.check(f'selection {left} {right}', keep == (any(left) != any(right)))


def paths(limit: int, depth: int, check: Checker) -> None:
    """Compute the first odd arrivals and compare the two clocks."""
    dates = []
    for x in range(1, 33, 2):
        count = 0
        y = x
        while y > 1 and count < 100:
            y = 3 * y + 1
            y //= y & -y
            count += 1
        check.check(f'hit from {x}', y == 1)
        dates.append(count)
    check.check(
        'first odd dates', dates == [0, 2, 1, 5, 6, 4, 2, 5, 3, 6, 1, 4, 7, 41, 5, 39]
    )
    for x in range(1, limit + 1):
        y = lift = x
        for t in range(1, depth + 1):
            if y % 2:
                y = (3 * y + 1) // 2
                lift = 3 * lift + (lift & -lift)
            else:
                y //= 2
            check.check(f'lift {x} {t}', lift == y << t)


def separation(p: int, q: int, check: Checker) -> None:
    """Check the small-period exclusion threshold by comparing powers."""
    check.check(
        f'approximation {q}', 2 ** (p * q - 1) < 3 ** (q * q) < 2 ** (p * q + 1)
    )
    for m in range(1, (q - 1) // 3 + 1):
        value = 3 ** (3 * m)
        lower = value.bit_length() - 1
        radius = q - 3 * m
        power = value ** (q * q)
        check.check(
            f'separation {q} {m}',
            2 ** (lower * q * q + radius)
            <= power
            <= 2 ** ((lower + 1) * q * q - radius),
        )


def main() -> int:
    """Check the window law and the finite arithmetic inputs."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    detector(check)
    paths(128 if args.quick else 1024, 8 if args.quick else 24, check)
    fractions = [(19, 12), (65, 41), (84, 53)]
    for p, q in fractions[: 2 if args.quick else 3]:
        separation(p, q, check)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
