---
name: theory/g0_cycles/L16194_two_logarithms_and_reduced_period/evidence
desc: |
  Check the clearing factor, cubic enclosure and exponent comparisons.
tags: []
sources: []
created: 2026-12-27T11:48:46Z
updated: 2026-12-27T11:55:10Z
---

# theory/g0_cycles/L16194_two_logarithms_and_reduced_period/evidence

[[theory/g0_cycles/L16194_two_logarithms_and_reduced_period/_index|..]]

[[theory/g0_cycles/L16194_two_logarithms_and_reduced_period/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L16194_two_logarithms_and_reduced_period/evidence/main.py
~~~

Allow a few seconds. The program uses Python integers and exact
fractions, the repository checker and the guard in `util/cycle_words.py`.

For each $1\le n\le100000$ the bit length of the least common multiple
through $n$ must be at most $\lfloor391n/250\rfloor$. With `--quick`
this loop ends at 1000. Both modes check the floor weights with
denominators $2,3,7,43,1806$, the multinomial cost and the divisibility
identities for clearing the Laurent coefficients.

On $[0,25]$ and $[25,49]$ take signs $+1$ and $-1$, respectively.
The code proves positivity of the cubic
$$
(397448/10^8)(1225-t)^2-\sigma t(t-25)(t-49)
$$
by bisection. On each subinterval the endpoint values and derivatives
determine four coefficients in the cubic Bernstein basis up to positive
factors. All four must be positive. The required leaf counts are 11 and
4 at maximum depths 10 and 3.

The residue estimate uses $v=2648/10000$. Clearing powers and
denominators checks the effective exponent $89/20$ and constant
$2^{-160}$. Summing the exponential series through order 12 with a
rational tail bound gives the comparison for the exponent below
$33/8$. These checks certify numerical steps. The integral identity
and the asymptotic for the clearing factor require the proof. No
starting period for the asymptotic estimate is computed.
