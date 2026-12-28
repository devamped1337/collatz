"""Check finite counted meetings, clock comparisons, and sampling in L15390.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15390_optimal_meetings_of_translates/evidence/main.py

Allow twenty seconds for the full run and ten seconds with --quick.
Both use Python integers and fractions, tools, and Clang C11 with
128-bit integers and the undefined behavior sanitizer. The full
run checks exact adjacent counts at 47 steps and a restricted count
at 126. Quick mode stops both counts at 16. Both modes test tuples
through date 16, triple clocks at 12, and an eight-letter sampling
law. None of the finite examples tests an asymptotic conclusion.
"""

from __future__ import annotations

import os
import subprocess
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations
from pathlib import Path
from tempfile import TemporaryDirectory
from typing import NamedTuple

from tools import Checker, collatz_t, evidence_parser, parity_word, prefix_affine

Word = tuple[int, ...]


class Row(NamedTuple):
    """Class counts at one date, followed by the number of live keys."""

    merged: int
    discarded: int
    live: int
    keys: int


def replay(quick: bool) -> dict[int, list[Row]]:
    """Compile a fresh binary. The restricted run uses label zero."""
    source = Path(__file__).resolve().parent / 'util' / 'replay.c'
    with TemporaryDirectory() as tmp:
        binary = str(Path(tmp) / 'replay')
        env = dict(
            os.environ,
            TMPDIR=tmp,
            CLANG_MODULE_CACHE_PATH=str(Path(tmp) / 'modules'),
            UBSAN_OPTIONS='halt_on_error=1',
        )
        # Only the local C source and its temporary binary are used.
        subprocess.run(  # noqa: S603
            [  # noqa: S607
                'clang',
                '-std=c11',
                '-O3',
                '-Wall',
                '-Wextra',
                '-Werror',
                '-fsanitize=undefined',
                '-fno-sanitize-recover=all',
                str(source),
                '-o',
                binary,
            ],
            check=True,
            cwd=tmp,
            env=env,
        )
        output = subprocess.run(  # noqa: S603
            [binary, '--quick'] if quick else [binary],
            check=True,
            cwd=tmp,
            env=env,
            text=True,
            stdout=subprocess.PIPE,
        ).stdout

    rows: dict[int, list[Row]] = {1: [], 0: []}
    for line in output.splitlines():
        label, t, *values = map(int, line.split())
        if t != len(rows[label]) + 1:
            raise ArithmeticError(f'out-of-order row {line}')
        rows[label].append(Row(*values))
    return rows


def check_paths(checker: Checker, label: int, rows: list[Row], n: int) -> None:
    """Walk one complete period using positive representatives."""
    moves = Counter()
    gaps = Counter()
    merged = [0] * n
    discarded = [0] * n
    keys = [set() for _ in range(n)]
    for x in range(1, 2**n + 1):
        u, v = x, x + 1
        gap = 0
        dropped = False
        for i in range(n):
            if u % 2 != v % 2:
                moves[gap] += 1
            gap += v % 2 - u % 2
            u, v = collatz_t(u), collatz_t(v)
            g = abs(gap)
            b = v - 3**g * u if gap >= 0 else u - 3**g * v
            if not g:
                b = abs(b)
            if label:
                dropped |= g > len(rows) - (i + 1)
            else:
                dropped |= g > 9 or abs(b) > 16 * 3**g
            if dropped:
                discarded[i] += 1
            elif not g and not b:
                merged[i] += 1
            else:
                keys[i].add((g, b))
        gaps[gap] += 1

    # Each shorter prefix occurs once for each possible continuation.
    checker.check(
        f'direct positive lifts for label {label} through date {n}',
        all(
            row.merged << (n - i - 1) == merged[i]
            and row.discarded << (n - i - 1) == discarded[i]
            and row.keys == len(keys[i])
            for i, row in enumerate(rows[:n])
        ),
    )
    if label:
        checker.check(
            'moves from every level for adjacent inputs',
            sum(moves.values()) == sum(k**2 * w for k, w in gaps.items())
            and all(
                moves[j] == sum((abs(k - j) - abs(j)) * w for k, w in gaps.items())
                for j in range(-n, n + 1)
            ),
        )


def check_census(checker: Checker, quick: bool) -> None:
    """Check all output rows, small direct counts and the deep numerators."""
    data = replay(quick)
    for label, horizon in ((1, 47), (0, 126)):
        rows = data[label]
        if len(rows) != (16 if quick else horizon):
            raise ArithmeticError(f'incomplete census for label {label}')
        previous = Row(0, 0, 1, 1)
        valid = True
        for t, row in enumerate(rows, 1):
            valid &= (
                row.merged + row.discarded + row.live == 2**t
                and row.merged >= 2 * previous.merged
                and row.discarded >= 2 * previous.discarded
                and 0 <= row.keys <= row.live
                and (row.keys == 0) == (row.live == 0)
            )
            previous = row
        checker.check(f'mass and absorption for label {label}', valid)
        check_paths(checker, label, rows, 12 if quick else 16)

    exact, restricted = data[1], data[0]
    checker.check(
        'restricted and unrestricted unit shifts at common dates',
        all(
            r.merged <= e.merged <= r.merged + r.discarded
            for e, r in zip(exact, restricted)
        ),
    )
    checker.check(
        'merger counts at date 16',
        exact[15].merged == 25241,
    )
    if quick:
        print('Quick run stops at date 16. The deep counts are omitted.')
        return

    checker.check(
        'unit shift at dates 46 and 47',
        exact[-2].merged == 32495066257855
        and exact[-1].merged == 65211163757147
        and exact[-1].merged - 2 * exact[-2].merged == 221031241437,
    )
    final = restricted[-1]
    checker.check(
        'restricted unit shift at date 126',
        final.merged == 43102153277468366528971476013092262898
        and final.discarded == 36254168473998108800903336145993359186
        and 50_000 * final.merged > 25_333 * 2**126,
    )


def check_atoms(checker: Checker, t: int) -> None:
    """Group nonties by the two counts and the signed intercept."""
    size = 2**t
    valid = True
    for d in (-37, 1, 12, 37, 2**110 + 1):
        atoms = Counter()
        for x in range(1 + abs(d), 1 + abs(d) + size):
            u, v = x, x + d
            _, j, a = prefix_affine(u, t)
            _, k, b = prefix_affine(v, t)
            if j == k or max(a, b) > 2 * size:
                continue
            for _ in range(t):
                u, v = collatz_t(u), collatz_t(v)
            g = abs(k - j)
            scale = 3**g
            carry = v - scale * u if k > j else u - scale * v
            center = 3 ** max(j, k) * (d if k > j else -d)
            valid &= abs(size * carry - center) <= 2 * size * scale
            valid &= (size * carry - (b if k > j else a)) % scale == 0
            atoms[j, k, carry] += 1
        valid &= bool(atoms) and all(
            w <= 1 + 2 * size // 3 ** abs(k - j) for (j, k, _), w in atoms.items()
        )
    checker.check(f'centered intercepts and restricted atom counts at {t}', valid)


def check_words(checker: Checker, t: int) -> None:
    """Count accepted shifts per weight and next word before normalization."""
    valid = True
    for x in (1, 47, 2**80 + 7):
        for r in (4, 8):
            bins = Counter()
            for d in range(2**r):
                y = x + d
                _, j, a = prefix_affine(y, t)
                z, remainder = divmod(3**j * y + a, 2**t)
                valid &= remainder == 0
                if a <= 2 * 2**t:
                    bins[j, parity_word(z, 3)] += 1
            for (j, _), count in bins.items():
                width = Fraction(2**r * 3**j, 2**t)
                valid &= count <= (1 + (width + 2) / 8) * (1 + Fraction(2 * 2**t, 3**j))
    checker.check(f'restricted next-word counts at {t}', valid)


def check_consecutive(checker: Checker) -> None:
    """Count equal affine maps on a complete period of anchors."""
    period = 2**16
    rows = []
    for x in range(1, period + 8):
        _, j, offset = prefix_affine(x, 16)
        rows.append((j, 3**j * x + offset))

    # At lift x + period * h the endpoint increases by 3**j * h.
    for size, target in ((3, 9422), (4, 3131), (5, 1468), (8, 27)):
        count = sum(len(set(rows[i : i + size])) == 1 for i in range(period))
        checker.check(f'{size} consecutive starts at date 16', count == target)


def track(x: int) -> tuple[tuple[int, int], set[int]]:
    """Include date zero and all twelve shortcut arrivals."""
    sites = {x}
    j = 0
    for _ in range(12):
        j += x % 2
        x = collatz_t(x)
        sites.add(x)
    return (j, x), sites


def check_clocks(checker: Checker) -> None:
    """Minimize over all triples with counted, common, and separate clocks."""
    period = 2**12
    paths = [track(x) for x in range(1, period + 8)]
    lifts = [track(x + 2**50) for x in range(1, period + 8)]
    table = {}
    same = True
    for a, b, c in combinations(range(8), 3):
        counted = common = separate = 0
        for i in range(period):
            (p, u), (q, v), (r, w) = paths[i + a], paths[i + b], paths[i + c]
            counted += p == q == r
            common += p[1] == q[1] == r[1]
            separate += bool(u & v & w)

            # At this height even the arbitrary-clock test agrees pointwise.
            (l1, u), (l2, v), (l3, w) = lifts[i + a], lifts[i + b], lifts[i + c]
            same &= (p == q == r) == (l1 == l2 == l3) == bool(u & v & w)
        table[a, b, c] = counted, common, separate

    checker.check('triple (1, 4, 7) at date 12', table[1, 4, 7] == (26, 27, 66))
    checker.check(
        'minima at date 12', tuple(map(min, zip(*table.values()))) == (26, 27, 66)
    )
    checker.check('all triples after translation by 2^50', same)


def history(word: Word) -> Word:
    """Keep completed two-letter counts and the unfinished block verbatim."""
    n = len(word) // 2
    return tuple(sum(word[2 * i : 2 * i + 2]) for i in range(n)) + word[2 * n :]


def check_flip(checker: Checker) -> None:
    """Toggle each fresh bit on all sixteen offsets before conditioning."""
    words = [parity_word(x, 8) for x in range(1, 256 + 16 + 128)]
    for t in range(8):
        good = True
        for i in range(256):
            for h in range(16):
                first, other = words[i + h], words[i + h + 2**t]
                good &= first[:t] == other[:t] and first[t] != other[t]
        checker.check(f'anchor bit {t} flips every sign', good)


def check_sampling(checker: Checker, tilt: Fraction) -> None:
    """Enumerate the reconditioned histories and the tilted likelihoods."""
    bias = [Fraction(0)] * 8
    cross = {(t, u): Fraction(0) for t, u in combinations(range(8), 2)}
    energy = Fraction(0)
    law = normalized = True
    spliced = False
    for x in range(1, 257):
        words = [parity_word(x + h, 8) for h in range(16)]
        # Keep distinct histories until the end, even when counts agree.
        paths = [((), Fraction(1), Fraction(1), ())]
        for t in range(8):
            rows = defaultdict(Counter)
            for word in words:
                rows[history(word[:t])][word[t]] += 1

            extensions = []
            for prefix, p, q, means in paths:
                counts = rows[history(prefix)]
                mu = Fraction(counts[1] - counts[0], counts.total())
                for bit, count in counts.items():
                    prob = Fraction(count, counts.total())
                    factor = 1 + tilt * (2 * bit - 1 - mu)
                    extensions.append(
                        ((*prefix, bit), p * prob, q * prob * factor, (*means, mu))
                    )
            paths = extensions

        masses = defaultdict(Fraction)
        for word, p, q, means in paths:
            masses[history(word)] += 16 * p
            spliced |= word not in words
            for t, mu in enumerate(means):
                if mu:
                    bias[t] += q * mu
                    energy += q * mu**2
                    for u in range(t):
                        cross[u, t] += q * means[u] * mu
        law &= masses == Counter(map(history, words))
        normalized &= sum(row[2] for row in paths) == 1

    checker.check(f'{tilt} count law with new words', law and spliced)
    checker.check(f'{tilt} anchor marginal', normalized)
    checker.check(
        f'{tilt} centered orthogonal biases',
        not any(bias) and not any(cross.values()) and energy > 0,
    )


def main() -> int:
    """Run the adjacent census and the finite sampling tests."""
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    for t in (4, 8, 10):
        check_atoms(checker, t)
        check_words(checker, t)
    check_census(checker, args.quick)
    check_consecutive(checker)
    check_clocks(checker)
    check_flip(checker)
    for sign in (-1, 1):
        check_sampling(checker, Fraction(sign, 4))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
