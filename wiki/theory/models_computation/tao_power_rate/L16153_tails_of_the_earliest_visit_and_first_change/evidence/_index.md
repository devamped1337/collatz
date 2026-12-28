---
name: theory/models_computation/tao_power_rate/L16153_tails_of_the_earliest_visit_and_first_change/evidence
desc: |
  Compare forward lattice counts with a determinant
  and Pfaffian calculation from backward cuts. Check
  the constant shift using numerical Gaussian integrals.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16153_tails_of_the_earliest_visit_and_first_change/evidence

[[theory/models_computation/tao_power_rate/L16153_tails_of_the_earliest_visit_and_first_change/_index|..]]

[[theory/models_computation/tao_power_rate/L16153_tails_of_the_earliest_visit_and_first_change/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16153_tails_of_the_earliest_visit_and_first_change/evidence/main.py
```
or add `--quick`. Both modes use the standard library
and the repository checker and take a few seconds or less.

## Exact finite tests

For $n=1,\ldots,5$ start coalescing simple walks at
every even site from $-2n$ to zero. After $n$ steps
consider the cells between consecutive cuts in
$1-n,3-n,\ldots,1+n$. Earlier starting points cannot
reach these cells in $n$ steps. Every cell contains
one site of the final parity.

Count all final occupation masks by integer weights,
choosing independent arrows at distinct sites. When
there are $k$ live sites, multiply the weight for
each arrow assignment by $2^{n+1-k}$ so that each
step has the same denominator $2^{n+1}$.

Compare the resulting probability of no points in
each subset of cells with the Pfaffian on its ordered
ends, including repeated ends. For each pair take one
minus the sum of two-walk transition determinants over
ordered final positions with negative lower position.
Use exact binomial counts. This tests the sign of the
killed term and the deletion rule of the proof.
For retention $1/4,1/2,3/4$, compare direct thinning
of the occupied sites with summing void probabilities
over independently selected cells. Quick mode stops
at $n=3$.

## Numerical checks of the constants

Use $p=1/8,1/4,1/2,3/4,7/8$ and retain terms through
$n=12$ on both sides. Evaluate the grouped integrals
of Theorem 3 with the Gaussian densities, and compare
to the finite sums in (5) of the statement. Use
composite Simpson quadrature with 2048 subintervals.
The product integral runs from zero to twelve times
the smaller standard deviation. The two tilted moments
use $[-12,12]$ and $[-20,20]$ respectively. The negative
tilted integral uses $[-12\sqrt{2n},0]$. Compare the
grouped convolution terms to absolute tolerance $10^{-9}$
and the exponentiated constant difference to $\sqrt{1-p}$
to absolute tolerance $10^{-8}$. Quick mode uses the
middle three probabilities and truncates at four.

These floating point comparisons are diagnostics on
equal truncations. They provide no certified estimate
of the integral or series errors. The checks do not
establish the Brownian or arithmetic limits, or verify
the external Pfaffian asymptotics.
