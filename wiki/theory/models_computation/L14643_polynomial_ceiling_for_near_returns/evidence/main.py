#!/usr/bin/env python3
"""Exact checks for L14643 (a polynomial ceiling for near-returns).

Notation: T is the shortcut map, T(x) = x/2 for even x and (3x + 1)/2 for
odd x, and T_q replaces 3x + 1 by 3x + q. For a start m, a_j counts the odd
steps among the first j, chi(m) is the least k >= 1 with 3^(a_k) < 2^k, and
a near-return is a start m with chi(m) = k finite and T^k(m) >= m.

What is checked:

 1. The scan of 3x + 1. For every start m below 10^6 (10^5) chi(m) is
    finite, every iterate T^j(m) with 1 <= j < chi(m) exceeds m, and
    there is no near-return with m >= 2. The start 1 is a near-return
    with a = 1. The helper of the repository agrees on chi below 10^4.
 2. The steps of the proof on maps where near-returns exist. For odd
    q from 3 to 99 and starts m below 20000 (4000) coprime to q, every
    near-return of T_q has 3^a < 2^k, 2^k (3m)^a <= 3^a (3m + q)^a, and
    m < (q 2^53 / 3) a^(31/6), decided as 3^6 m^6 < q^6 2^318 a^31. The
    count of near-returns found is positive.
 3. The arithmetic of clause (b): (2^53/3) a^(31/6) > 1 for a >= 1.

Both modes take a few seconds. The input L13505 (b) is taken as stated;
check 2 tests only the inequalities that precede it.
"""

from __future__ import annotations

from math import gcd

from tools import Checker, coefficient_stopping_time, evidence_parser


def step(x: int, q: int = 1) -> int:
    """Return T_q(x)."""
    return (3 * x + q) // 2 if x % 2 else x // 2


def near_return(m: int, q: int, max_steps: int) -> tuple[int, int, int, bool] | None:
    """Return (k, a, T^k(m), all earlier iterates exceed m) at k = chi(m), or None."""
    x, a, above = m, 0, True
    for k in range(1, max_steps + 1):
        a += x % 2
        x = step(x, q)
        if 3**a < 2**k:
            return k, a, x, above
        above &= x > m
    return None


def main() -> int:
    """Run the checks."""
    args = evidence_parser(__doc__).parse_args()
    chk = Checker()
    mmax = 10**5 if args.quick else 10**6
    print(f'1. 3x + 1 for starts below {mmax}')
    finite = above = True
    returns = []
    for m in range(1, mmax):
        res = near_return(m, 1, 2000)
        if res is None:
            finite = False
            continue
        k, a, xk, earlier = res
        above &= earlier
        if xk >= m:
            returns.append((m, a))
    chk.check('chi(m) is finite', finite)
    chk.check('Every iterate before chi(m) exceeds m', above)
    chk.check('The only near-return is the start 1, with a = 1', returns == [(1, 1)])
    agree = all(
        near_return(m, 1, 2000)[0] == coefficient_stopping_time(m, max_steps=2000)
        for m in range(1, 10**4)
    )
    chk.check('chi agrees with the repository helper below 10^4', agree)
    mq = 4000 if args.quick else 20000
    print(f'2. Near-returns of 3x + q for odd 3 <= q <= 99, starts below {mq}')
    count = 0
    ok = True
    for q in range(3, 100, 2):
        for m in range(1, mq):
            if gcd(m, q) != 1:
                continue
            res = near_return(m, q, 2000)
            if res is None or res[2] < m:
                continue
            k, a, _, earlier = res
            count += 1
            ok &= earlier and a >= 1 and 3**a < 2**k
            ok &= 2**k * (3 * m) ** a <= 3**a * (3 * m + q) ** a
            ok &= 3**6 * m**6 < q**6 * 2**318 * a**31
    chk.check(
        f'Every one of {count} near-returns satisfies the steps of the proof',
        ok and count > 0,
    )
    print('3. Clause (b)')
    chk.check(
        '(2^53/3) a^(31/6) > 1 for a >= 1, so the range starts above 1', 2**53 > 3
    )
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
