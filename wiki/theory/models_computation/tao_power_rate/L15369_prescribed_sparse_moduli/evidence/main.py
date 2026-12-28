"""Test the cuts, strict rows and conditional pair weights of L15369.

Run uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15369_prescribed_sparse_moduli/evidence/main.py
from the repository root. Allow a few seconds with integer and rational
arithmetic and tools. Both modes test short inverse trees. Full mode also
tests longer words and more choices of the prescribed multiplier.
No limiting law or uniform analytic estimate is tested.
"""

from __future__ import annotations

from collections import defaultdict
from fractions import Fraction
from itertools import product

from tools import Checker, collatz_t, evidence_parser, prefix_affine, t_step


def cut(v: int, depth: int) -> tuple[list[int], int, int]:
    """Maximize the ideal multiplier score, comparing sixteenth powers."""
    states = [v]
    best = 0
    count = 0
    h = 0
    for i in range(1, depth + 1):
        x = states[-1]
        states.append(t_step(x, b=-1))
        count += x % 2
        if 2 ** (15 * (i - best)) > 3 ** (16 * (count - h)):
            best = i
            h = count
    return states, best, count


def check_cuts(checker: Checker, size: int, depth: int, invert: bool) -> None:
    """Compare signed cuts with strict positive arrivals, including time zero."""
    label = f'V={size} D={depth}'
    total = 3**depth << (15 * depth + 9)
    indices = range(size // 2, 2 * size + 1)
    seen = set()
    rows = set()
    groups = defaultdict(list)
    for v in indices:
        states, t, j = cut(v, depth)
        y = states[t]
        z = total - y
        if not (0 < y <= v and z > 0 and (z + y) % 3**depth == 0):
            raise ArithmeticError((label, v, y, z))

        # Build the positive path from the same reverse bits. Accumulate
        # the offset with denominator 2^i, independently of either orbit.
        s = z
        h = 0
        offset = 0
        threshold = z**16
        for i, x in enumerate(reversed(states[:t]), 1):
            bit = x % 2
            h += bit
            s, rem = divmod(2 * s - bit, 3**bit)
            offset = 2 * offset + (3 ** (h - 1) if bit else 0)
            if not (
                rem == 0
                and s % 2 == bit
                and 3 ** (16 * h) < 2 ** (15 * i)
                and s > 0
                and s**16 > threshold << i
                and 0 <= offset < 8 << i
                and x * 3**h == (y << i) + offset
                and s * 3**h == (z << i) - offset
            ):
                raise ArithmeticError((label, v, t, i))

        bits, count, numerator = prefix_affine(s, t)
        tail, extra, _ = prefix_affine(y, depth - t, b=-1)
        if not (
            bits + tail == tuple(x % 2 for x in states[:-1])
            and (count, numerator, count + extra) == (h, offset, j)
            and s * y <= 2 * size * z
            and y * 2**t <= 2 * size * 3**h
            and (z, s) not in seen
        ):
            raise ArithmeticError((label, v, t, s))
        k = 0
        for i, bit in enumerate(tail, 1):
            k += bit
            if 3 ** (16 * k) <= 2 ** (15 * i):
                raise ArithmeticError((label, v, t, i))
        seen.add((z, s))
        mark = (j, states[-1])
        rows.add((y, t, h, offset, mark))
        groups[mark].append(v)

    checker.check(
        f'injective strict lifts {label}', len(seen) == len(rows) == len(indices)
    )
    # Select a most crowded closed interval for each final count.
    # Use the positive row weight to transform its endpoints.
    width = size // 16
    windows = {}
    selected = {}
    for mark, group in groups.items():
        count, left = max((sum(a <= w <= a + width for w in group), a) for a in group)
        selected[mark] = count
        windows[mark] = left
    recovered_count = defaultdict(int)
    for y, t, h, offset, mark in rows:
        weight = Fraction(3**h, 2**t)
        left = windows[mark]
        lower = weight * left - y
        upper = weight * (left + width) - y
        if (upper - lower) * size > 2 * (y + 8) * width:
            raise ArithmeticError((label, y, t, h))
        recovered_count[mark] += lower <= Fraction(offset, 2**t) <= upper
    checker.check(f'offset windows {label}', recovered_count == selected)
    if not invert:
        return

    # Grow all positive strict rows, without using the selected words.
    # Reject a cut when the signed continuation beats its score.
    recovered = set()
    for y in range(1, 2 * size + 1):
        z = total - y
        level = [(z, 0)]
        threshold = z**16
        for t in range(depth + 1):
            tail, extra, shift = prefix_affine(y, depth - t, b=-1)
            end = (3**extra * y + shift) >> (depth - t)
            valid = all(
                3 ** (16 * sum(tail[:i])) > 2 ** (15 * i)
                for i in range(1, len(tail) + 1)
            )
            parents = []
            for s, h in level:
                offset = (z << t) - s * 3**h
                v, rem = divmod((y << t) + offset, 3**h)
                if rem:
                    raise ArithmeticError((label, y, t, s))
                if valid and v in indices:
                    recovered.add((y, t, h, offset, (h + extra, end)))
                if t < depth:
                    parents.append((2 * s, h))
                    odd, rem = divmod(2 * s - 1, 3)
                    if not rem and odd**16 > threshold << (t + 1):
                        parents.append((odd, h + 1))
            level = parents
    checker.check(f'complete inverse rows {label}', recovered == rows)


def check_pairs(checker: Checker, n: int, depth: int, base: int, b: int) -> None:
    """Test the conditional second moment on a signed table of finite visits."""
    size = 2**n
    radius = size // 8
    indices = range(size // 2, 2 * size + 1)
    intercepts = range(base * size // 8)
    groups = defaultdict(list)
    values = {}
    starts = {}
    horizon = 16 * (n + 1)
    for v in indices:
        states, t, _ = cut(v, max(horizon, depth))
        if t >= horizon:
            raise ArithmeticError((n, depth, v, t))
        if t > depth:
            continue
        y = states[t]
        h = sum(x % 2 for x in states[:t])
        _, extra, shift = prefix_affine(y, depth - t, b=-1)
        end, rem = divmod(3**extra * y + shift, 2 ** (depth - t))
        j = h + extra
        if rem or end != states[depth] or j != sum(x % 2 for x in states[:depth]):
            raise ArithmeticError((n, depth, v))
        groups[j, end].append(v)
        starts[v] = 3**j * b * v - end
        row = []
        for c in intercepts:
            x = starts[v] + 3**j * c
            for _ in range(5 * depth):
                if x == 5:
                    break
                x = collatz_t(x)
            row.append((-1) ** v * (1 if x == 5 else -1))
        values[v] = row

    checker.check(
        f'visits vary with the intercept n={n} D={depth} b={b}',
        any(min(row) < max(row) for row in values.values()),
    )

    # Scale every expectation by the number of intercepts.
    direct = sum(
        sum(abs(sum(values[v][c] for v in group)) for group in groups.values()) ** 2
        for c in intercepts
    )
    conditional = Fraction()
    close = Fraction()
    far = Fraction()
    maxima = 0
    for (j, end), group in groups.items():
        length = len(group)
        block = sum(sum(values[v][c] for v in group) ** 2 for c in intercepts)
        signed = 0
        near = 0
        distant = 0
        for v, w in product(group, repeat=2):
            inner = sum(x * y for x, y in zip(values[v], values[w], strict=True))
            signed += inner
            if abs(v - w) <= radius:
                near += abs(inner)
            else:
                shift = starts[w] - starts[v]
                if shift != 3**j * b * (w - v) or abs(shift) <= 3**j * base * radius:
                    raise ArithmeticError((n, depth, b, v, w))
                distant += abs(inner)
        if signed != block:
            raise ArithmeticError((n, depth, b, j, end))
        conditional += Fraction(block, length)
        close += Fraction(near, length)
        far += Fraction(distant, length)
        maxima += max(sum(a <= w <= a + 2 * radius for w in group) for a in group)

    label = f'n={n} D={depth} B={base} b={b}'
    checker.check(
        f'conditional squares {label}',
        direct <= len(values) * conditional <= len(values) * (close + far),
    )
    checker.check(
        f'close pair weights {label}',
        0 < close <= len(intercepts) * maxima,
    )


def main() -> int:
    """Run the finite boxes and a control distinguishing the two choices of cut."""
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    states, t, _ = cut(9, 5)
    actual = [x**16 << i for i, x in enumerate(states)]
    checker.check(
        'state minimum can miss the ideal cut',
        t == 0 and actual.index(min(actual)) == 5,
    )
    for depth in range(11):
        check_cuts(checker, 64, depth, True)
    check_pairs(checker, 5, 5, 1, 1)
    check_pairs(checker, 5, 29, 1, 1)
    if not args.quick:
        for n, depth in ((5, 96), (7, 43), (8, 47), (9, 53)):
            check_cuts(checker, 2**n, depth, False)
        check_pairs(checker, 5, 97, 1, 1)
        for b in range(3, 6):
            check_pairs(checker, 6, 37, 3, b)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
