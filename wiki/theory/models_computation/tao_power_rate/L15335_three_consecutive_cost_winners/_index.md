---
name: theory/models_computation/tao_power_rate/L15335_three_consecutive_cost_winners
desc: |
  Every component missing one contains three permanent unit
  cost winners joined by two decreasing odd returns. On escape
  their middle values meet every sufficiently large band
  [X,16X/3). Two adjacent duration differences give nested
  finite tests for convergence and for absence of escape.
  The same middle values give decreasing rational upper
  bounds on two component products. Their limits are unknown.
tags: []
sources: []
id: L15335
statement: |
  Use T(2x)=x, T(2x+1)=3x+2 on positive integers. On odd x put
  g(x)=v_2(3x+1), Sx=(3x+1)/2^g(x), H_i(x)=sum_(0<=j<i) g(S^j x).
  A unit is prime to six. At each unit y and integer i>=0 let
  z_i(y) be the unique unit minimizing x/2^H_i(x) at S^i x=y,
  allowing earlier visits. Write h_i=H_i(z_i(y)). A unit x
  wins permanently if z_i(S^i x)=x for every i. For d>=2 let
  C_d consist of the q=z_(d-1)(y) over unit y>1 with
  h_d-h_(d-1) in {2,4} and h_(d-1)-h_(d-2) in {2,3,4}.
  Let E_d require also distinct q,Sq,...,S^d q.
  Both sets decrease by inclusion and have computable minima
  <=1+6*4^(d-1). The minima of C_d tend to infinity iff every
  positive start reaches one. The minima of E_d tend to
  infinity iff no positive orbit escapes to infinity.
  The intersection of the C_d consists exactly of middles q
  of permanent winners p>q>z with Sp=q, Sq=z, g(p) in {2,4},
  g(q) in {2,3,4} in components missing one. The intersection
  of the E_d retains exactly those on escape. Components are
  defined by meeting at possibly different dates. In each
  component missing one take any two-sided unit path Sr_j=r_(j+1),
  periodic if cyclic. Mark j if a middle in the first intersection
  meets r_j at equal odd depth. In a least S-period of r returns
  and s shortcuts there are at least (2s-3r)/5>0 marks.
  On escape their lower limiting fraction in [-n,0) is at
  least (2 log_2(3)-3)/5. In each escaping component for all
  sufficiently large real X there is such a middle in [X,16X/3)
  and for every real Y>X there are more than log_(128/27)(Y/(6X))
  distinct such middles in [X,Y). No escape is equivalent to
  E_d missing [X,16X/3) for some d>=2 depending on X for
  arbitrarily large integer X.
  For either family U_d=C_d,E_d, put A=intersection U_d and
  A_d=U_d intersect [1,2^d). Use all components missing one
  for C_d and just escaping components for E_d. Their factors
  R_C are 2^s/3^r on a cycle, or the supremum over units x
  in C of the limiting reward 2^H_i(x) S^i x/(3^i x) on
  escape. With lambda=49/50 the sum of 1/q over A_d plus
  2 lambda^d/(1-lambda) decreases to sum_(q in A) 1/q.
  The rational J_d/(1-lambda^d)^2700 from the paths of
  passing middles decreases to the finite product of R_C.
  Each ln R_C is between the sums over A in that component
  of ln(1+1/(3q)) and 22/(q+5), respectively.
  The same limit holds on deleting intervals refuted by stored
  meetings, via the two rational comparisons in the proof.
  In finite lists of winners the direct gap strings 412 and
  4212 each occur repeated arbitrarily many times. The ratios
  across l mark intervals in the first and one interval in
  the second approach (128/27)^l and 16/3, respectively.
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-26T05:34:01Z
updated: 2026-12-26T09:29:59Z
---

# theory/models_computation/tao_power_rate/L15335_three_consecutive_cost_winners

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15335_three_consecutive_cost_winners/_products|_products]]: The reciprocal sum over permanent middles and the full product
over their components have decreasing rational upper bounds.
Intervals from just the passing middles suffice for the product.

[[theory/models_computation/tao_power_rate/L15335_three_consecutive_cost_winners/_proof|_proof]]: Compare adjacent depths, attain permanent winners by bounding
first meetings, and count two consecutive descents. A fourth
return rules out two patterns that would weaken the count.

[[theory/models_computation/tao_power_rate/L15335_three_consecutive_cost_winners/evidence/_index|evidence/]]: Compare exact inverse searches by duration and last gap.
Check repeated visits, the fourth-return comparison, and
the least passing middles through depth nine. Check two
rational cycles and two decreasing bounds.

[[theory/models_computation/tao_power_rate/L15335_three_consecutive_cost_winners/finite_windows|finite_windows]]: Two rational cycles supply arbitrarily long strings of
direct returns between successive integer cost winners.
The gaps repeat 412 or 4212.

***

**Two adjacent duration differences detect three permanent cost
winners in every component missing one.**

## Statement

Use $T(2x)=x$, $T(2x+1)=3x+2$ on positive integers. For odd $x$
put $g(x)=v_2(3x+1)$, $Sx=(3x+1)/2^{g(x)}$, and
$H_i(x)=\sum_{0\le j<i} g(S^j x)$. Units are positive integers
coprime to six. For each unit $y$ and integer $i\ge0$ minimize
$x/2^{H_i(x)}$ over all units with $S^i x=y$, allowing earlier
visits. Write $z_i(y)$ for the unique winner and $h_i(y)$ for
its duration. A unit $x$ wins permanently if $z_i(S^i x)=x$
at every depth.

For integer $d\ge2$ take all unit terminals $y>1$ with
$$
 h_d-h_{d-1}\in\{2,4\},\qquad h_{d-1}-h_{d-2}\in\{2,3,4\}.
$$
Collect the middles $q=z_{d-1}(y)$ in $C_d$. For $E_d$ require
also that $q,Sq,\ldots,S^d q$ be distinct. Both families decrease
by inclusion and have computable minima at most $1+6\cdot4^{d-1}$.
Then
$$
 \begin{aligned}
 \min C_d\to\infty &\iff \text{every positive start reaches one},\\
 \min E_d\to\infty &\iff \text{no positive orbit tends to infinity}.
 \end{aligned}
$$

Components are defined by meeting at possibly different dates.
A unit $q$ belongs to every $C_d$ exactly when its component
misses one and it is the middle of a triple of permanent winners
$$
 p>q>z,\quad Sp=q,\quad Sq=z,\quad
 g(p)\in\{2,4\},\quad g(q)\in\{2,3,4\}.
$$
The intersection of the $E_d$ retains exactly these middles in
escaping components.

In a component missing one choose any doubly infinite unit path
$Sr_j=r_{j+1}$, periodic if cyclic. Mark $j$ if one of these
permanent middles meets $r_j$ at equal odd depth.

* For a cycle of least $S$-period $r$ and duration $s$, there
  are at least $(2s-3r)/5>0$ marks per period.
* On escape, the lower limiting fraction marked in $[-n,0)$
  is at least $(2\log_2 3-3)/5$.
* In each escaping component, for every sufficiently large
  real $X$ there is a permanent middle in $[X,16X/3)$. For
  every real $Y>X$ there are more than $\log_{128/27}(Y/(6X))$
  distinct permanent middles of that component in $[X,Y)$.

Consequently absence of escape is also equivalent to the following
condition. For arbitrarily large integers $X$ some $d\ge2$,
allowed to depend on $X$, has $E_d\cap[X,16X/3)=\varnothing$.

### Two decreasing bounds

For $U_d=C_d$ use all components missing one, and for $U_d=E_d$
only escaping components. Write $\mathcal C$ for this collection,
$A_d=U_d\cap[1,2^d)$, $A=\bigcap_{d\ge2}U_d$, and $\lambda=49/50$.
For $C\in\mathcal C$ let $R_C=2^s/3^r$ in the periodic case.
On escape use
$$
 R_C=\sup_{\substack{x\in C\\(x,6)=1}}\lim_{i\to\infty}
       \frac{2^{H_i(x)} S^i x}{3^i x}.
$$
The [product construction](_products.md) uses only the passing
middles in the successive $A_d$ and their paths. It gives rational
$J_d$ such that both sequences below decrease to finite limits.
One can also discard intervals using the comparisons at
stored meetings in (6) of that construction, preserving the
same limit and monotonicity.
$$
 \sum_{q\in A_d}1/q+\frac{2\lambda^d}{1-\lambda}
   \longrightarrow\sum_{q\in A}1/q,\qquad
 \frac{J_d}{(1-\lambda^d)^{2700}}
   \longrightarrow\prod_{C\in\mathcal C}R_C .
$$
For each such $C$,
$$
 \sum_{q\in A\cap C}\ln(1+1/(3q))\le\ln R_C
 \le\sum_{q\in A\cap C}\frac{22}{q+5}.
$$
Thus either test has empty intersection exactly when its first
limit is zero, equivalently when its second limit is one.

### Finite windows

There are arbitrarily long finite lists of consecutive winners
whose forward gaps are repeats of $412$, and others for $4212$.
In the first the ratio of middle values across any fixed $l$
successive mark intervals can approach $(128/27)^l$ from below.
In the second the ratio across a single such interval can
approach $16/3$ from below. Both examples allow any prescribed
finite number of further winning returns on either side.

## What it says

A candidate middle fixes its two neighbors. Write $q=12u+1$ for
$u\ge1$. Then $z=Sq$ and $p$ is $64u+5$ if $u\equiv2\pmod3$
and $16u+1$ otherwise. This includes $3\mid u$. To eliminate a
fixed triple one may show entry to one or find a cheaper unit at
equal depth for any one of its three members.

## What it does not give

The band concerns only the middle. The winners can lie off
a cycle or outside a prescribed forward orbit. The backward
frequency alone gives no forward frequency. Sharp examples
for finite lists need not extend to permanent winners. A different passing
middle at every depth need not give any permanent winner.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13828_adjacent_inverse_maxima/_index|L13828]]
constructs one permanent winner per level and uses adjacent
ratios. [[theory/models_computation/tao_power_rate/L14166_duration_of_an_optimal_inverse_path/_index|L14166]]
compares consecutive durations, and
[[theory/models_computation/tao_power_rate/L14189_direct_steps_between_adjacent_minima/_index|L14189]]
counts single direct returns.
[[theory/models_computation/tao_power_rate/L13888_paired_unit_criterion/_index|L13888]]
selects pairs with $3\nmid u$, and
[[theory/models_computation/tao_power_rate/L14413_first_improvements_after_unit_gaps/_index|L14413]]
tests early improvements on those pairs. Here the selection
requires two consecutive descents and counts the resulting
triples by level and by middle value.

[[theory/models_computation/tao_power_rate/L13830_product_on_one_ternary_period/_index|L13830]]
controls increases in a finite product over a ternary period.
[[theory/models_computation/tao_power_rate/L14080_deciding_orbits_from_a_gap_sum/_index|L14080]]
gives upper approximations to component totals, and
[[theory/models_computation/tao_power_rate/L14168_product_of_adjacent_inverse_optima/_index|L14168]]
works with adjacent optima. The construction here uses just
middle values that pass the two duration tests. It retains their
earlier paths, including those of candidates that cease to pass.

**The search behind "new".** On 2026-12-26 the ledger,
theory cards, research, and library were searched for permanent
winners, consecutive minima, L13828, L13888, $12u+1$, $64u+5$,
and $128/27$. The comparison is local. No outside literature
search or priority claim is made.

## Standing

Proved at tier 0. An Astra working proof gave the criterion and
the level count. A separate Astra reader, independent of the
writer and the card author, checked the original argument,
including the periodic lifts, and derived a spacing estimate.
Related working arguments gave the rational weights and the
interval count. The card author derived the comparisons,
attainment, witness, and bounds here, grouping consecutive
fours for the interval estimate. The proof includes all inputs.
Separate readers checked the rational cycles, the phase intervals
and the finite computations. No independent verification record
is filed.

## How to verify

In the [[theory/models_computation/tao_power_rate/L15335_three_consecutive_cost_winners/_proof|proof]]
check the first meetings, the lift across a full lap, and the
fourth return used to exclude consecutive gaps. The
[[theory/models_computation/tao_power_rate/L15335_three_consecutive_cost_winners/evidence/_index|finite checks]]
compare two exact searches and test the boundary examples.
Check the treatment of discarded paths in the
[product bounds](_products.md) and the transfer of the
[rational cycles](finite_windows.md) to integer targets.
Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15335_three_consecutive_cost_winners/evidence/main.py
```

## Roadmap

The remaining task for convergence is to eliminate each fixed
middle. The [[research/models_computation/tao_power_rate/paired_delay|delay examples for pairs]]
show why tests of bounded depth on the first two members alone
can miss improvements.
