---
name: theory/g0_cycles/L15582_cancellation_of_prime_powers_at_a_lag/evidence
desc: |
  Verify the return equation, the shared divisors at each
  shift and the paths attaining the finite comparison.
created: 2026-12-27T09:20:15Z
updated: 2026-12-27T09:20:15Z
---

# theory/g0_cycles/L15582_cancellation_of_prime_powers_at_a_lag/evidence

[[theory/g0_cycles/L15582_cancellation_of_prime_powers_at_a_lag/_index|..]]

[[theory/g0_cycles/L15582_cancellation_of_prime_powers_at_a_lag/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L15582_cancellation_of_prime_powers_at_a_lag/evidence/main.py
uv run --no-sync python wiki/theory/g0_cycles/L15582_cancellation_of_prime_powers_at_a_lag/evidence/main.py --quick
~~~

Allow a few seconds per mode using the shared tools and
Python integers. The program enumerates primitive cyclic
lists of positive gaps with $3^p<2^S$ and $S\le2p$, keeping
the least rotation. Full mode checks $2\le p\le7$, giving
645 laps and 3,577 nonzero shifts. Quick mode stops at five
and checks 65 laps and 234 shifts.

For every pair of rows check both recurrences on every
edge, including the return to the first site, before
comparing dates on a circle. Test the exact denominator
products, the pairwise losses in the least common multiple,
the correction congruences and the slope equalities in
[[theory/g0_cycles/L15582_cancellation_of_prime_powers_at_a_lag/_proof|Sections 1 and 2 of the proof]].
For rows with every numerator at least the common
denominator, test the bound (9) with constant 18 at the
six levels $2,4,8,16,32,64$. The program compares integer
powers to avoid rounding the logarithms.

For the open paths in Section 4 check every gap and every
common divisor for $1\le n\le64$, or through eight in
quick mode. The paths end after $2n$ steps and have no
closing edge. Both runs check the exponential comparisons
for the octave count by raising to power 320.

There is no nontrivial positive integer lap in this
test. The rational and finite tests check identities used
in the argument. They do not certify the asymptotic
estimates, the interpolation proof or the abc hypothesis.
