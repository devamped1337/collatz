---
name: theory/models_computation/tao_power_rate/L15793_negative_gap_and_the_first_integer/evidence
desc: |
  Compare individual shortcuts with denominator clearing
  by odd returns. Reconstruct the ordered affine intercept
  on every short inverse word from two positive endpoints.
tags: []
sources: []
created: 2026-12-27T03:30:54Z
updated: 2026-12-27T03:30:54Z
---

# theory/models_computation/tao_power_rate/L15793_negative_gap_and_the_first_integer/evidence

[[theory/models_computation/tao_power_rate/L15793_negative_gap_and_the_first_integer/_index|..]]

[[theory/models_computation/tao_power_rate/L15793_negative_gap_and_the_first_integer/evidence/main.py|main.py]]: ...

***

Run from the repository root with Python and the shared
tools. The full check takes a few seconds.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15793_negative_gap_and_the_first_integer/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15793_negative_gap_and_the_first_integer/evidence/main.py --quick
~~~

These checks cover finite identities in the
[[theory/models_computation/tao_power_rate/L15793_negative_gap_and_the_first_integer/_proof|proof]].
They do not prove the sign law, the limiting weights,
the normal approximation or the independence assertions.

## Clearing a denominator

For $1\le s\le7$ (quick mode through five) enumerate
$1\le K\le2\cdot3^s$. Use reduced rational arithmetic to
follow shortcuts from $K/3^s$ to the first integer.
Separately remove any common powers of three, allow
leading halvings, use one numerator update per complete
return and end with the single shortcut from denominator
three. Check the date and site, including date zero
for integral starts. Record the residues modulo six
for nonintegral starts.

At each depth check that powers of two run through
the units. For canonical odd unit numerators compare
the doubled rational with the odd representative of
its doubled residue. Check all three possible shifts
occur and the circle coordinate doubles. Test counted
agreement at $s-1$ steps to include as many agreements
as possible in these small grids. Neither input can
reach an integer before $s$ steps. On agreement require
the same first integer and one additional step from the
new representative relative to the original odd start.

## Inverse words

From $v=1,5$ enumerate all inverse words of length
nine (quick mode six). Check every binary residue
occurs, the root and count are recovered, the offset
matches the reverse bit sum and the sign of $u$ agrees
with the offset test. For each of the rows
$u-1,(u+1)/3,3u-2$ on a negative adjusted gap,
calculate the intercept using the two word offsets
and the initial translation. Require $v=3^d X+A$.
For $X>0$ and integral $A$ check the reduced fraction
by cancelling powers of three from $(v-A)/3^d$.
Both zero and positive losses must occur.

| Check | Quick | Full |
| --- | ---: | ---: |
| Nonintegral inputs | 716 | 6,544 |
| Agreements before clearing | 10 | 381 |
| Negative gaps | 146 | 1,094 |
| Positive sites with integral intercept | 117 | 943 |
| Positive losses among them | 60 | 485 |
