"""Check first-visit counts, lifted endpoints, and the phase and cutoff algebra.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15850_offsets_at_every_power_of_four/evidence/main.py
Both modes use integers, fractions, the standard library and tools. Use
--quick for starts through 64 and 8 exponents in the algebra tests instead
of 512 and 32. Expect a few seconds or less. No asymptotic or hypothetical
positive cycle is checked.
"""

from fractions import Fraction

from tools import Checker, evidence_parser


def orbit(x: int, steps: int) -> tuple[list[int], list[int]]:
    """List the sites and cumulative odd counts including time zero."""
    sites = [x]
    counts = [0]
    for _ in range(steps):
        counts.append(counts[-1] + x % 2)
        x = (3 * x + 1) // 2 if x % 2 else x // 2
        sites.append(x)
    return sites, counts


def visits(s: int, check: Checker) -> int:
    """Compare both choices of target on one actual cycle with direct iteration."""
    sites, counts = orbit(s, 256)
    rows = 0
    for y in (1, 2):
        if not check.check(f'visit from {s} to {y}', y in sites):
            continue
        t = sites.index(y)
        i, a = divmod(t, 2)
        for j in range(1, 129):
            if t > 2 * j:
                continue
            laps, tail = divmod(2 * j - a, 2)
            d = laps + (tail if y == 1 else 0)
            k = counts[t] + d - i
            check.check(f'clock {s=} {y=} {j=}', k == counts[2 * j])
            rows += 1
    for j in (3, 27, 89):
        for b in (0, 1, 3):
            lifted, odd = orbit(4**j * 3**b * 5 + s, 2 * j)
            k = counts[2 * j]
            check.check(
                f'lift {s=} {j=} {b=}',
                odd[-1] == k and lifted[-1] == 3 ** (k + b) * 5 + sites[2 * j],
            )
    return rows


def substitution(word: str, t: int, r: int, j: int) -> bool:
    """Test affine identities with rational parameters on both sides of the cutoff."""
    theta = Fraction(317, 200)
    gamma = 1 - theta / 2
    period = len(word)
    odd = word.count('1')
    rho = Fraction(odd, period)
    beta = 1 - theta * rho
    u = Fraction(29, 3)
    v = u - 1
    i, a = divmod(t, period)
    laps, tail = divmod(2 * j - a, period)
    d = laps * odd + word[:tail].count('1')
    c = d + rho * a - 2 * rho * j
    # Sum forward, or subtract the intervening letters in the extended grid.
    duration = 2 * j - t
    span = range(min(0, duration), max(0, duration))
    count = sum(int(word[h % period]) for h in span)
    k = r + (count if duration >= 0 else -count)
    z = t - theta * r - v
    m = 2 * rho * j + (Fraction(1, 2) - rho) * u / gamma
    cutoff = (2 * j - u) / theta
    return (
        k == r + d - odd * i
        and z == period * beta * i + a - theta * (k - d) - v
        and beta * (t - u / gamma) == theta * (k - m - c) + z - 1
        and cutoff - m == beta / theta * (2 * j - u / gamma)
        and (t <= 2 * j) == (k <= cutoff + c + (1 - z) / theta)
    )


def main() -> int:
    args = evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    last, limit = (64, 8) if args.quick else (512, 32)
    print('Starts through', last, 'and algebra tests through exponent', limit)
    rows = sum(visits(s, check) for s in range(1, last + 1))
    check.check('admissible triples', rows == (15350 if args.quick else 114050))
    print('Target, start and admissible deadline triples', rows)
    for bits in range(1, limit + 1):
        n = -pow(3, -1, 2**bits) % (2**bits)
        x = orbit(4 * n + 1, 2)[0][-1]
        check.check(
            f'small visit set {bits=}',
            x == 3 * n + 1
            and orbit(3 * n, bits)[1][-1] == bits
            and orbit(x, bits)[1][-1] == 0,
        )
    words = ('10', '11100', '0011010', '110' * 5 + '10100')
    for word in words:
        for j in range(1, limit + 1):
            for t in (0, 2 * j - 1, 2 * j, 2 * j + 1, 2 * j + 5):
                for r in {0, t // 2, t}:
                    check.check(
                        f'phase and cutoff {word=} {t=} {r=} {j=}',
                        substitution(word, t, r, j),
                    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
