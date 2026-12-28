---
name: theory/g0_cycles/L15912_prime_factors_of_the_raw_cycle_denominator/evidence
desc: |
  Enclose the logarithms at the range boundaries, check both
  numerical examples, and compare the formal return with actual
  odd-denominator trajectories for short words.
tags: []
sources: []
created: 2026-12-27T09:20:15Z
updated: 2026-12-27T09:20:15Z
---

# theory/g0_cycles/L15912_prime_factors_of_the_raw_cycle_denominator/evidence

[[theory/g0_cycles/L15912_prime_factors_of_the_raw_cycle_denominator/_index|..]]

[[theory/g0_cycles/L15912_prime_factors_of_the_raw_cycle_denominator/evidence/main.py|main.py]]: ...

***

Use the shared Python tools from the repository root. Allow about
one second in either mode.

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L15912_prime_factors_of_the_raw_cycle_denominator/evidence/main.py
uv run --no-sync python wiki/theory/g0_cycles/L15912_prime_factors_of_the_raw_cycle_denominator/evidence/main.py --quick
~~~

For each logarithm of a positive integer write the integer as
$2^a u$ with $1\le u<2$. Apply the following rule to $u$ and
to two, using exact fractions. With $t=(u-1)/(u+1)$,
$$
 0\le\ln u-2\sum_{j=0}^{11}\frac{t^{2j+1}}{2j+1}
 \le\frac{2t^{25}}{25(1-t^2)}.
$$
The upper error follows by bounding every denominator in the
remaining series below by 25. Both modes test the place-three
cutoff, the real lower estimates, both small-prime losses,
the summation constants, and the two examples in the
[[theory/g0_cycles/L15912_prime_factors_of_the_raw_cycle_denominator/_proof|proof]].

Test every binary word starting odd of length 3 through 12
(through 8 in quick mode) with positive raw denominator.
Compute its affine return, reduce the fixed point, then step
the rational map and check each parity, denominator, and return.
Repeating the gap word $(1,1,3)$ twice cancels the new prime
$59$ on reduction. At five repetitions the raw valuation at
five is two.

The finite samples do not verify the height hypothesis, the
general valuation theorem, or the prime and period estimates
imported in the proof.
