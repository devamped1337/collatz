"""Test the runs, bit corrections and exact discounted maxima of L16142.

From the repository root run
uv run --no-sync python wiki/theory/g2_divergence/L16142_odd_runs_and_discounted_depth/evidence/main.py
Both modes use tools and integer arithmetic. Full mode tests k through
40 at four discounts. Use --quick for k through 10 at two discounts.
Both take a few seconds or less. These checks test the constructions
and the witness u(x)=v_2(x+1), not arbitrary potentials or limits.
"""

from __future__ import annotations

from tools import Checker, evidence_parser


def step(x: int) -> int:
    """Take a shortcut step."""
    return (3 * x + 1) // 2 if x % 2 else x // 2


def depth(x: int) -> int:
    """Return v_2(x+1)."""
    y = x + 1
    return (y & -y).bit_length() - 1


def representative(word: str) -> int:
    """Lift the residue one bit at a time, tracking the final iterate."""
    start = y = 0
    scale = 1
    for j, letter in enumerate(word):
        if y % 2 != int(letter):
            start += 1 << j
            y += scale
        y = step(y)
        if letter == '1':
            scale *= 3
    return start


def discounted(x: int, p: int, q: int) -> int:
    """Compute q D_(p/q), stopping once the log bound covers every later site."""
    if 3**q >= 2 ** (p + q):
        raise ValueError('insufficient discount')
    best = j = 0
    while True:
        best = max(best, q * depth(x) - p * j)
        if 1 << (best + p * j) >= (x + 1) ** q:
            return best
        x = step(x)
        j += 1


def check_run(check: Checker, k: int) -> None:
    """Follow the entire run from 2^k-1 independently of the closed formula."""
    x = (1 << k) - 1
    run = [x]
    for _ in range(k):
        run.append(step(run[-1]))
    check.check(
        f'run sites and depths k={k}',
        all(y + 1 == 3**j << (k - j) and depth(y) == k - j for j, y in enumerate(run)),
    )


def check_chain(check: Checker, k: int, sign: int) -> None:
    """Test both successor branches and the jumps of the depth witness."""
    jump = 1 << k
    modulus = 2 * jump
    x = 3 * modulus - 1
    corrections = 0
    for _ in range(40):
        z = step(x)
        if depth(x) != depth(z) + 1:
            break
        y = z
        if (z + 1) % modulus:
            if z % modulus != jump - 1:
                break
            y += sign * jump
            if depth(y) <= depth(z):
                break
            corrections += 1
        if y <= x or (y + 1) % modulus:
            break
        x = y
    else:
        check.check(f'chain k={k}, sign={sign}', 0 < corrections < 40)
        return
    check.check(f'chain k={k}, sign={sign}', False, f'failed at x={x}')


def check_words(check: Checker, k: int, p: int, q: int) -> None:
    """Realize both words, replay their parities and compute the two maxima."""
    target = 3 ** (q * k) << (2 * q)
    first = ((target - 1).bit_length() + p - 1) // p
    second = k + p * (k + 1) // q + 1
    words = ('1' * k + '0' * first, '1' * k + '0' + '1' * second + '0')
    for i, word in enumerate(words, 1):
        x = representative(word)
        path = [x]
        for _ in word:
            path.append(step(path[-1]))
        parities = ''.join(str(y % 2) for y in path[:-1])
        endpoint = path[k]
        ok = (
            (1 << k) - 1 <= x < 1 << len(word)
            and parities == word
            and endpoint << k >= 3**k * x
        )
        start_depth = discounted(x, p, q)
        end_depth = discounted(endpoint, p, q)
        if i == 1:
            ok &= path[-1] < 3**k and end_depth == 0 and start_depth == q * k
        else:
            ok &= depth(path[k + 1]) == second and start_depth - end_depth == -p * k
        check.check(f'word {i}, k={k}, discount {p}/{q}', ok)
    check.check(
        f'power of two k={k}, discount {p}/{q}',
        discounted(1 << k, p, q) == max(0, q - p * k),
    )


def main() -> int:
    """Test the two ordinary runs and both signs, including bit zero."""
    args = evidence_parser(__doc__ or '').parse_args()
    check = Checker()
    rates = ((2, 3), (3, 5)) if args.quick else ((2, 3), (3, 5), (1, 1), (5, 2))
    for k in range(11 if args.quick else 41):
        for sign in (-1, 1):
            check_chain(check, k, sign)
        if k:
            check_run(check, k)
            for p, q in rates:
                check_words(check, k, p, q)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
