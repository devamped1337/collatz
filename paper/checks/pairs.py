"""Verify the integer pair bound using Subbarao's two history counts.

Run python3 -I -B checks/pairs.py in paper/. All comparisons use integers.
F counts word pairs with multiplicity and V bounds single continuations.
The extension through depth 591 also shows where the square test fails.
"""

from __future__ import annotations

from collections import Counter


def _check(name: str, condition: bool) -> None:
    if not condition:
        raise ArithmeticError(name)


def _small() -> None:
    """Exclude small minima and verify the paired forward residues."""
    longest = 0
    for start in range(1, 100000, 2):
        x = start
        for i in range(222):
            if x == 1:
                longest = max(longest, i)
                break
            x = (3 * x + 1) // 2 if x % 2 else x // 2
        else:
            raise ArithmeticError(start)
    _check('Time to one', longest == 221)
    # T^j(a*x+b)=(c*x+d)/2^j on the class x=r mod 32.
    keep = []
    for r in range(1, 32, 2):
        possible = True
        for c, d in ((1, 0), (9, 2)):
            for j in range(6):
                scale = 2**j
                _check('Integral image', (c * r + d) % scale == 0)
                if 10 * c * 100000 + 9 * d < 9 * scale * 100000:
                    possible = False
                if j == 5:
                    break
                if (c * r + d) // scale % 2:
                    if c >= 10 * scale:
                        possible = False
                    c, d = 3 * c, 3 * d + scale
        if possible:
            keep.append(r)
    _check('Only one residue modulo 32', keep == [7])


def _pairs() -> int:
    """Extend both histories, storing all multiplicities at a common state."""
    prefix = 0
    states = {(0, 3): Counter({1: 1})}
    scale = 1
    for i in range(1, 592):
        scale *= 3
        levels = [
            j
            for j in range(scale.bit_length() - 1, scale.bit_length() + 4)
            if 9 * scale <= 10 * 2**j and 100 * 2**j <= 1001 * scale
        ]
        row: dict[tuple[int, int], Counter[int]] = {}
        for (a, b), counts in states.items():
            for u in levels:
                for v in levels:
                    if not (1 <= u - a <= 4 and 1 <= v - b <= 4):
                        continue
                    # Cancel 2^min(A+e,B+f) before testing divisibility by three.
                    t = min(u, v) - min(a, b)
                    factor = 2 ** (u - a + v - b - t)
                    shift = 2 ** max(v - u, 0) - 2 ** max(u - v, 0)
                    target = row.setdefault((u, v), Counter())
                    for z, multiplicity in counts.items():
                        w, rem = divmod(factor * z + shift, 3)
                        if not rem:
                            target[w] += multiplicity
        states = row
        total = sum(sum(counts.values()) for counts in row.values())
        _check(f'Square test at {i}', (total**2 <= scale) == (i <= 590))
        if i == 6:
            _check('Merged paths', total == 4 and sum(map(len, row.values())) == 3)
        if i == 256:
            _check('Companion prefix', (69 * total * 3**62) ** 200 < scale**149)
        if i == 590:
            prefix = total
        if i in (256, 590):
            print(f'F({i}) = {total}')
    return prefix


def _single(prefix: int) -> None:
    """Count increasing levels with a fixed phase cell on each block."""
    maximum = [1] * 513
    for left in range(400, 800):
        # At i=0 the gap between the left and right scales fixes a
        # least permissible level. It allows every continuation of a higher one.
        scale = 1
        low = -1 if left + 1 >= 796 else 0
        counts = {low: 1}
        for i in range(1, 513):
            scale *= 3
            new = {}
            for h in range(max(0, scale.bit_length() - 2), scale.bit_length() + 4):
                if (left + 1) * 2**h < 398 * scale or left * 2**h > 4004 * scale:
                    continue
                new[h] = sum(n for j, n in counts.items() if j < h)
            counts = new
            maximum[i] = max(maximum[i], sum(counts.values()))
    _check('Whole block', maximum[512] ** 200 < 3 ** (149 * 512))
    _check(
        'Remainders', all(n**200 <= 3 ** (149 * i + 200) for i, n in enumerate(maximum))
    )
    for i, n in enumerate(maximum[:512]):
        _check(
            f'Joint bound at remainder {i}',
            (23 * prefix * n * 3**141) ** 200 < 3 ** (149 * (590 + i)),
        )
    print(f'V(512) = {maximum[512]}')


def main() -> None:
    """Combine the certificates with the final exponent comparison."""
    _small()
    _single(_pairs())
    _check('Quadratic range', 49 * 287 < 14100 < 49 * 288)
    print('Both history estimates verified.')


if __name__ == '__main__':
    main()
