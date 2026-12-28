"""Exact shortcut arithmetic, layer slopes and cyclic delay calibration."""

from __future__ import annotations

from collections.abc import Sequence
from fractions import Fraction as F


def check(condition: bool, message: str) -> None:
    """Stop on a failed identity inside a finite sweep."""
    if not condition:
        raise RuntimeError(message)


def ceil_fraction(value: F) -> int:
    """Round a rational upwards."""
    return -((-value.numerator) // value.denominator)


def step(x: int, a: int = 3, c: int = 1) -> int:
    """Apply one shortcut step to a numerator."""
    return (a * x + c) // 2 if x & 1 else x // 2


def slope(bit: int) -> F:
    """Return the phase derivative for this bit."""
    return F(3**bit, 2)


def rotation(bits: tuple[int, ...], pos: int) -> tuple[int, ...]:
    """Start the word at a new marked position."""
    return bits[pos:] + bits[:pos]


def delay_list(bits: Sequence[int]) -> list[F]:
    """Close the affine delay recurrence and read each mark."""
    d = (1 << len(bits)) - 3 ** sum(bits)
    value = 0
    for j, bit in enumerate(bits):
        value = 3**bit * value + (2 << j)
    start = F(value, d)
    out = []
    x = start
    for bit in bits:
        out.append(x)
        x = 1 + slope(bit) * x
    check(x == start, 'periodic delay')
    return out


def errors(labels: list[int], bits: list[int]) -> list[F]:
    """Compare each cyclic edge with the native calibration."""
    return [
        4 * y + 2 - 1 - slope(bit) * (4 * x + 2)
        for x, y, bit in zip(labels, labels[1:] + labels[:1], bits)
    ]
