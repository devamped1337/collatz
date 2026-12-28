---
name: theory/g0_cycles/L16082_denominators_near_odd_spread_two/evidence
desc: |
  Compare boundary enumeration with affine inequalities,
  test return parameters from opposite ends, and check
  both decoding lengths on rational cycles of both signs.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g0_cycles/L16082_denominators_near_odd_spread_two/evidence

[[theory/g0_cycles/L16082_denominators_near_odd_spread_two/_index|..]]

[[theory/g0_cycles/L16082_denominators_near_odd_spread_two/evidence/main.py|main.py]]: ...

***

From the repository root run
```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L16082_denominators_near_odd_spread_two/evidence/main.py
```
or add `--quick`. Both modes use Python integers,
`Fraction`, and the repository harness. Allow a few
seconds.

For Sections 1 and 2 of the [proof](../_proof.md) take
$M=1,2,8$, also $1/4$ for the positive sign, and
$X/M=7/4,2,9/4$. Enumerate real words of length seven
(four in quick mode) in each interval by intersecting
the affine bounds on the first value. Independently
extend from $M$ and $X$ at every date and compare the
sets of words. Check both branch ratios at actual splits
and the positive bound below two.

For Section 4 use every word of gaps one through four
of length one through four (through two in quick mode).
Solve for the signed parameter $c$ of an exact return
from $1$ or $2$ to either endpoint by reversing the path.
Check denominator parity, numerator parity, and disjointness
between the two sets of parameters. Intermediate sites
need not stay inside the interval in this test.

For the two decoding rules use every composition of
each shortcut period through eleven (eight in quick mode).
Generate the rational cycle by its fixed point, check the
lap and denominators, and test both word lengths whenever
the odd sites are distinct. The tests retain all rotations.

No finite range verifies the asymptotic rates in (a)–(c)
or the logarithm estimate L14700(a).
