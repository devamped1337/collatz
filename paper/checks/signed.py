"""Check Subbarao's signed interval and the height cutoff for mixed orientations.

The shortcut is defined on all integers. Stop on exit, even if a later
iterate might return. Run with python3 -I -B checks/signed.py in paper/.
"""

from __future__ import annotations

from collections import Counter

_RADIUS = 9464
_LAPS = {0: '0', -1: '1', 1: '10', -5: '110', -17: '11110111000'}


def _step(x: int) -> int:
    return (3 * x + 1) // 2 if x % 2 else x // 2


def _lap(x: int) -> str:
    """Read the parity word until the first return to x."""
    start = x
    bits = ''
    while abs(x) <= _RADIUS and len(bits) <= 11:
        bits += str(x % 2)
        x = _step(x)
        if x == start:
            return bits
    raise ArithmeticError(start)


def main() -> None:
    """Test descent from each remaining site, then count the five basins."""
    if (
        any(2 ** ((n - 1) // 2) <= 4 * n**2 + 5 * n for n in (25, 26))
        or _RADIUS < 4 * 24**2 + 5 * 24
    ):
        raise ArithmeticError('length cutoff')
    for start, word in _LAPS.items():
        if _lap(start) != word:
            raise ArithmeticError(start, word)

    counts: Counter[int] = Counter()
    for start in range(-_RADIUS, _RADIUS + 1):
        x = start
        if start not in _LAPS:
            for _ in range(59):
                x = _step(x)
                if abs(x) < abs(start) or abs(x) > _RADIUS:
                    break
            else:
                raise ArithmeticError('no descent or exit', start)

        # The descent test excludes any other cycle, by its least magnitude.
        x = start
        while abs(x) <= _RADIUS and x not in _LAPS:
            x = _step(x)
        if x in _LAPS:
            counts[x] += 1

    if counts != {0: 1, -1: 1953, 1: 5816, -5: 1750, -17: 1783}:
        raise ArithmeticError(counts)
    print('Five cycles in the signed interval. All 18,929 starts checked.')


if __name__ == '__main__':
    main()
