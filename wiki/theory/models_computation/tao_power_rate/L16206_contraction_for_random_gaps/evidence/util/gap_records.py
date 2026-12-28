"""Exact native odd records, ternary indexing and empirical gap probabilities."""

from __future__ import annotations

from collections import Counter
from fractions import Fraction as F


def check(condition: bool, message: str) -> None:
    """Stop on a failed identity inside an enumeration."""
    if not condition:
        raise RuntimeError(message)


def v2(x: int) -> int:
    """Count the factors of two."""
    check(x != 0, 'zero valuation argument')
    return (x & -x).bit_length() - 1


def step(x: int) -> int:
    """Apply the shortcut once."""
    return (3 * x + 1) >> 1 if x & 1 else x >> 1


def odd(x: int, a: int = 3, c: int = 1) -> tuple[int, int]:
    """Return the next odd label and duration."""
    num = a * x + c
    g = v2(num)
    return num >> g, g


def phases(k: int) -> dict[int, int]:
    """Index the units modulo a power of three by repeated halving."""
    mod = 3**k
    size = 2 * (mod // 3)
    labels = [1]
    for _ in range(1, size):
        labels.append((labels[-1] * ((mod + 1) // 2)) % mod)
    check(labels[-1] == 2, 'wrap')
    pos = {y: t for t, y in enumerate(labels)}
    check(sorted(pos) == [x for x in range(mod) if x % 3], 'phase group')
    return pos


def record(x: int) -> tuple[list[int], list[int], list[int], list[int]]:
    """Keep at most 70 odd returns, including all shortcut outputs."""
    xs, ys, gaps, arrivals = [], [], [], []
    for _ in range(70):
        if x in xs:
            break
        xs.append(x)
        y, g = odd(x)
        z = x
        for _ in range(g):
            z = step(z)
            arrivals.append(z)
        check(z == y, 'clock')
        ys.append(y)
        gaps.append(g)
        x = y
        if x == 1:
            break

    return xs, ys, gaps, arrivals


def probabilities(xs: list[int], gaps: list[int], k: int) -> list[F]:
    """Evaluate the conditional empirical gap law at each observed gap."""
    states = [a % (3 ** (k - 1)) for a in xs]
    pairs = Counter(zip(states, gaps))
    rows = Counter(states)
    return [F(pairs[u, g], rows[u]) for u, g in zip(states, gaps)]
