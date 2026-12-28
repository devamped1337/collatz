---
name: theory/g2_divergence/L15732_projection_costs_for_parity_cubes/evidence
desc: |
  Enclose both optima by derivative signs. Check the
  primal widths, the infinite tails and small cubes.
tags: []
sources: []
created: 2026-12-27T09:59:25Z
updated: 2026-12-27T09:59:25Z
---

# theory/g2_divergence/L15732_projection_costs_for_parity_cubes/evidence

[[theory/g2_divergence/L15732_projection_costs_for_parity_cubes/_index|..]]

[[theory/g2_divergence/L15732_projection_costs_for_parity_cubes/evidence/main.py|main.py]]: ...

***

Run from the repository root with Python, python-flint and
the shared tools. Allow ten seconds per run on an idle
host, longer on a busy one. The full run makes 27 checks
and the quick run makes 25.

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L15732_projection_costs_for_parity_cubes/evidence/main.py
uv run --no-sync python wiki/theory/g2_divergence/L15732_projection_costs_for_parity_cubes/evidence/main.py --quick
~~~

## Numerical proof

The [[theory/g2_divergence/L15732_projection_costs_for_parity_cubes/_proof|proof]] uses the
following strict comparisons. The program uses Arb balls
at 320 bits. For each price list it forms the layer masses
in (3), with exact zeros for repeated prices. It brackets
the derivative zero of the convex average, using only
strict comparisons at binary rationals. If the sign
is undecided the previous bracket is used. The program
checks both final signs and evaluates the functions on
a ball containing the entire bracket.

The stored integers are centers for bracketing the graph
price in trillionths. At two trillionths below and above
each such center it proves that the right side of (4)
minus the price has opposite signs. Both sides of the
optimum bounds in the statement are checked, along with
strict separation at every other finite depth in the table.
For every scalar depth except four, including the constant
tail, the program checks the stronger lower bound $0.89198$.
At depth four with a common width and common mean order
it checks the biases of Section 5 of the proof and brackets
the weighted entropy constant above $0.89347692$. It sums
the coefficient of the common mean as the exact fraction
$179/200$. The program prints the enclosures for (5).

For attainment the program evaluates all the layer
differences at the minimizing arguments, using an interval
covering the graph price. It checks the inequalities
needed for the order and the interior of the reciprocal
range. It solves for all the widths backwards, requiring
each to be strictly between zero and one. For arbitrary
larger depths it checks the scalar mean condition at
dimension nine and the eighth price. In the mixed case
it checks the split of the seventh mass and uses the
tangent in place of the last layer in both the objective
and its derivative. No estimate extrapolates numerical
convergence in depth.

## Controls

With two directions, check (1) of the proof at every
layer length and count with total length five, or three
in quick mode, on unthinned slices. This is a finite
test of the direction order and the powers in (1).

For the thinning test take all layer lengths summing to
$n$ in dimension $t$. For each vector of layer counts
enumerate every nonempty subset of its fiber. In each
layer use the projection of this subset as the set of
allowed words. Compute the retained fraction relative
to the product of those sets. For each shift tuple
intersect the retained set successively with its
translates to count bases of complete cubes. Check (1)
by rational arithmetic. The cases $(n,t)=(3,2),(4,2),(3,3)$
give 116, 630 and 216 tests respectively, for 962 in all.
Quick mode takes the first case only.

For the rounded lift use two initial blocks of length
163, then five letters with three odd departures. Use
the position pairs $(0,1),(0,1)$, then $(17,41),(32,96)$,
then $(0,162),(1,162)$ in the two blocks. Take each of
the scales $2^{-332},2^{-324},243/2$. For each corner
and suffix reconstruct its start modulo $2^{331}$,
iterate forward, and compute
its correction by exact fractions. Among the tested
values there are 40 half-integers, checked for downward
rounding. Within each box group the suffixes with a
common color on its corners by color and rounded suffix
contribution. Enumerate all ordered squares within each
group. Check the two sums of opposite vertices in both
coordinates and the four distinct residues modulo
$2^{326}$. There are 1,683 squares, including 30 with
both integer shifts nonzero. These samples test the
embedding, while Section 3 proves existence of a box
for arbitrary dimension.

A separate control explains why the order of taking
norms matters. Use $\ell=7$, weight $(151/100)^{J_7}$
and two directions. Fix the outer and inner shifts
modulo 32, use order five outside and eight inside,
and split each shift by its next bit. For a fixed outer
bit let $g_v(y)$ be the inner norm on inner bit $v$
at full outer shift $y$. Set $M_v=\|g_v\|_5$. Minkowski
in order $8/5$ gives

$$
(M_0^8+M_1^8)^{5/8}
 \le \sum_y (g_0(y)^8+g_1(y)^8)^{5/8}.
$$

Equality requires proportionality of the two positive
rows $(g_0(y)^5,g_1(y)^5)$, equivalently of the rows
of eighth powers. After clearing $100^{28}$ in each
cube sum, the latter test is an integer determinant.
Among the $1{,}024$ classes, $992$ give strict inequality
for some outer bit. The exceptions have inner shift
16 modulo 32. Combining the inner bit after the outer
norm gives the smaller expression. It cannot certify
the same upper bound for the larger one.
