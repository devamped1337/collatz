---
name: theory/g0_cycles/L15951_counts_at_fixed_prime_support/evidence
desc: |
  Check induced phases, all counts from two through
  five letters, primitive moments and the distinction
  between complete counts and positive gaps.
tags: []
sources: []
created: 2026-12-27T09:20:15Z
updated: 2026-12-27T09:20:15Z
---

# theory/g0_cycles/L15951_counts_at_fixed_prime_support/evidence

[[theory/g0_cycles/L15951_counts_at_fixed_prime_support/_index|..]]

[[theory/g0_cycles/L15951_counts_at_fixed_prime_support/evidence/main.py|main.py]]: ...

***

Run from the repository root with Python and the
shared tools. Both modes took under one second locally.

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L15951_counts_at_fixed_prime_support/evidence/main.py
uv run --no-sync python wiki/theory/g0_cycles/L15951_counts_at_fixed_prime_support/evidence/main.py --quick
~~~

The checks use integers. They test the
[[theory/g0_cycles/L15951_counts_at_fixed_prime_support/_proof|proof]]
on small moduli. The general period assertion uses
the primitive frequency argument.

## Moments and counts

Quick mode takes the moduli coprime to six from five
through sixty together with $127,275,1375$. Full mode
extends the interval through $325$. These give $22$
and $109$ moduli respectively.

Compare the order ratio with the lift size. For the
primitive moment, sum over pairs of powers $x,y$ the
quantity
$$
 \sum_{t\mid\gcd(m,x-y)} t\mu(m/t).
$$
This is the unit character sum at $x-y$ by inclusion
and exclusion of frequencies divisible by primes.
Check equality with $n_m G_m$, the positivity test
and the vanishing for excess denominators. Also check
the individual phases at frequency five modulo $35$
against the induced frequency one modulo seven.
The squared moment alone cannot distinguish a
permutation of unit frequencies.

Starting at one, append powers $y$ by replacing each
$x$ with $3x+y\bmod m$ and summing multiplicities.
For $2\le r\le5$ check (1) in all entries and reject
each period $D/p$ for $p\mid D$. A smaller period
would give one of these by taking a greatest common
divisor with $D$ and then a multiple. For $r=3,5$
multiply (2) by $n^{r-1}$ and check the integer
bound. At three letters compare equality with
membership of $-3$ in the orbit.

## Coverage

Test $55$ against $275$ at two and three letters and
check the missing count at $1375$. At $127$ test
full coverage at five letters despite the large
moment factor. At $25$ compare the complete count
with the $35$ triples of increasing positive prefix
sums below eight, checking the missing classes and
the zero counts both before and after reduction to
five.
