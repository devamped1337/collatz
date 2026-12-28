"""Finite checks for the centered-disc obstruction.

Run from the repository root with
uv run --no-sync python wiki/theory/g2_divergence/gf/L15478_centered_meromorphic_radii/evidence/main.py
The repository tools are required. No escaping orbit is assumed known.
The quick option reduces the length of the period words.
"""

from itertools import product

from tools import Checker, evidence_parser

MAPS = ((3, 1), (5, 1), (3, -1), (5, -3), (9, 9))


def period(a, k, clock, word):
    """Return u, d, v for the affine map x -> (u x + d) / v."""
    u, d, v = 1, 0, 1
    for label in word:
        if label:
            u, d = a * u, a * d + k * v
            v *= 2 ** (label if clock == 'odd' else clock)
        else:
            v *= 2
    return u, d, v


def follows(a, k, clock, word, x):
    """Compare the actual orbit to three prescribed periods."""
    for label in word * 3:
        if clock == 'odd':
            if x % 2 == 0:
                return False
            y = a * x + k
            if (y & -y) != 2**label:
                return False
            x = y >> label
        else:
            if x % 2 != label:
                return False
            x = (a * x + k) >> clock if label else x // 2
    return True


def periods(check, limit):
    slopes = set()
    for a, k in MAPS:
        for clock in (0, 1, 'odd'):
            labels = (1, 2, 4) if clock == 'odd' else (0, 1)
            # Common input of the affine branches, written c/f.
            c, f = {0: (-2 * k, 2 * a - 1), 1: (-k, a - 1), 'odd': (-k, a)}[clock]
            directed = runs = 0
            for length in range(1, limit + 1):
                for word in product(labels, repeat=length):
                    u, d, v = period(a, k, clock, word)
                    slopes.add((u, v))
                    directed += (u * c + d * f - v * c) * k > 0
                    if clock == 0 and any(
                        bit and word[i - 1] for i, bit in enumerate(word)
                    ):
                        continue
                    # Three periods of divisibility and a spare parity bit.
                    modulus = 2 * v**3
                    x = d * pow(v - u, -1, modulus) % modulus
                    if (v - u) * x == d:
                        x += modulus
                    runs += follows(a, k, clock, word, x)
            # Cyclic unshortened words cannot have adjacent odd bits.
            expected = sum(len(labels) ** i for i in range(1, limit + 1))
            valid = sum((1, 3, 4, 7)[:limit]) if clock == 0 else expected
            check.check(
                f'periods at a={a}, k={k}, clock={clock}',
                (directed, runs) == (expected, valid),
                str((directed, runs)),
            )
    return slopes


def valuation(n, p):
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e


def separation(check, slopes):
    for p in (2, 3, 5, 7, 11, 13):
        modulus = 4 if p == 2 else p
        hits = 0
        for u, v in slopes:
            if u * v % p:
                f = next(i for i in range(1, modulus) if (u**i - v**i) % modulus == 0)
                base = valuation(u**f - v**f, p)
            for d in range(1, 49):
                if u * v % p == 0:
                    expected = 0
                elif d % f:
                    expected = int(p == 2)
                else:
                    expected = base + valuation(d // f, p)
                hits += valuation(u**d - v**d, p) == expected
        check.check(f'power separation at {p}', hits == 48 * len(slopes), str(hits))


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    separation(check, periods(check, 2 if args.quick else 4))
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
