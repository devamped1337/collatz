"""Finite controls for compressed parity prefixes and their endpoints.

Run at the repository root with
uv run --no-sync python wiki/theory/g2_divergence/L15472_height_after_a_compressed_prefix/evidence/main.py
Exact integers and repository tools. Both modes take a few seconds or less.
Test every 10-bit word (7 bits with --quick) and each factor length at
least two, with three denominators. The proof supplies the asymptotic
steps, including the Subspace Theorem. No infinite trajectory is tested.
"""

from itertools import product

from tools import Checker, evidence_parser


def require(condition, detail):
    if not condition:
        raise ArithmeticError(str(detail))


def first_occurrences(word, m):
    n = len(word)
    r = m // 2
    factors = set()
    excluded = set()
    for i in range(n - m + 1):
        block = word[i : i + m]
        if block in factors:
            excluded.add(i + r - 1)
        factors.add(block)
    copies = []
    ends = set()
    for i in range(0, n, r):
        piece = word[i : i + r]
        start = word.index(piece)
        stop = start + len(piece)
        require(excluded.isdisjoint(range(start, stop)), (word, m, start))
        copies.append((start, stop))
        ends.update((start, stop))

    pieces = []
    for start, stop in copies:
        left = start
        for right in sorted(t for t in ends if start < t <= stop):
            pieces.append(word[left:right])
            left = right
    require(''.join(pieces) == word, ('refinement', word, m))
    require(sum(map(len, set(pieces))) <= m - 1 + len(factors), ('length', word, m))
    return pieces


def outside(value):
    for p in (2, 3, 5):
        while value % p == 0:
            value //= p
    return value


def offset(word):
    return sum(
        (1 << i) * 3 ** word[i + 1 :].count('1')
        for i, bit in enumerate(word)
        if bit == '1'
    )


def numerators(word, q):
    n = len(word)
    x = -offset(word) * q * pow(3 ** word.count('1'), -1, 1 << n) % (1 << n)
    if q == 45:
        x -= 1 << n
    states = [x]
    for bit in word:
        require(x % 2 == int(bit), ('parity', word, q))
        x = (3 * x + q) // 2 if x % 2 else x // 2
        states.append(x)
    return states


def pieces_check(pieces, states, q):
    i = 0
    for piece in pieces:
        m = len(piece)
        k = piece.count('1')
        value = q * offset(piece)
        require(
            states[i + m] * 2**m == 3**k * states[i] + value,
            ('piece', piece, i, q),
        )
        if k:
            require(value & -value == 1 << piece.index('1'), ('valuation', piece, q))
            require(outside(value) <= outside(q) * 3**m, ('product', piece, q))
        i += m


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    n = 7 if args.quick else 10
    total = 0
    for bits in product('01', repeat=n):
        word = ''.join(bits)
        rows = {q: numerators(word, q) for q in (1, 45, 77)}
        for i in range(n):
            cross = 77 * rows[45][i] - 45 * rows[77][i]
            require(cross % (1 << (n - i)) == 0, ('cross difference', word, i))
        for m in range(2, n + 1):
            pieces = first_occurrences(word, m)
            for q, states in rows.items():
                pieces_check(pieces, states, q)
                total += 1
    check.check('partition and endpoint grid', total == 3 * (n - 1) * 2**n, str(total))

    x = 3 ** (1 << n)
    states = []
    for _ in range(n):
        states.append(x)
        x = (3 * x + 1) // 2 if x % 2 else x // 2
    check.check(
        'distinct inputs without the total height assumption',
        len(set(states)) == n and all(x % 2 == 1 - i % 2 for i, x in enumerate(states)),
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
