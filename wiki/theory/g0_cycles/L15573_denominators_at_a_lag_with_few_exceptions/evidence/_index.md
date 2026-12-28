---
name: theory/g0_cycles/L15573_denominators_at_a_lag_with_few_exceptions/evidence
desc: |
  Check both signs of the lag identity, the distance to the
  exceptions after rotation and the examples separating the
  lag and support hypotheses. Include primitive noncoprime lists.
created: 2026-12-27T09:20:15Z
updated: 2026-12-27T09:20:15Z
---

# theory/g0_cycles/L15573_denominators_at_a_lag_with_few_exceptions/evidence

[[theory/g0_cycles/L15573_denominators_at_a_lag_with_few_exceptions/_index|..]]

[[theory/g0_cycles/L15573_denominators_at_a_lag_with_few_exceptions/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L15573_denominators_at_a_lag_with_few_exceptions/evidence/main.py
uv run --no-sync python wiki/theory/g0_cycles/L15573_denominators_at_a_lag_with_few_exceptions/evidence/main.py --quick
~~~

Allow a few seconds per mode using Python integers and the
shared tools package. The full run takes all compositions of
$\ell\le12$ into $1<k<\ell$ positive parts with $\gcd(k,\ell)=1$.
Quick mode takes $\ell\le9$. For every $0<h<k$, $0<b<\ell$
the program forms the signed sum from the exceptional dates.
It checks nonvanishing, the congruence and the denominator in
[[theory/g0_cycles/L15573_denominators_at_a_lag_with_few_exceptions/_proof|Section 1 of the proof]].
It finds a largest interexception distance $s$ and checks that
the middle cut leaves $\lfloor(s-1)/2\rfloor$ dates clear at the
nearer end. Full mode has 111512 comparisons, quick mode 8358.

Two full-mode examples illustrate why the proof treats small
periods separately. With prefix positions $(0,1,2,3,7,11)$
including the total, $h=2$ and $b=8$, one gets $d=1805$,
$q=95$ and $Q=5$. With positions $(0,1,2,3,5,6,7,11)$ and
$h=b=1$, the return is $-17$ and $d=139$ divides the nonzero
signed sum.

For the [[theory/g0_cycles/L15573_denominators_at_a_lag_with_few_exceptions/_index|examples on the card]],
the program checks the following ranges.

- At $k=13,17,23,47,101,257$ use both roundings of $k\log_2 3$
  from the bit length of $3^k$. Check the complete exceptional
  residue sets at shifts one and two. Quick mode uses the first
  three primes.
- Check the single exceptional window for $2\le n\le32$,
  through 8 in quick mode.
- For the same primes $s$ test $k=2s$ and $h=s+1$ with both
  roundings at the critical slope. Check the two exceptional
  starts, their sums, coprimality and the even-date discrepancies.
- For both signs in the primitive noncoprime example take
  $n=6i+1$, $1\le i\le32$, through $i=8$ in quick mode.
  Check the unique gap three, the exact exception count $2h+1$,
  the factorization, the common divisor and $q^4\le d^3$.

These tests do not check the theorem on a translated torus
or supply an effective cutoff.
