---
name: theory/g0_cycles/L16164_height_and_mechanical_edits
desc: |
  In every nontrivial positive integer cycle the normalized height
  at odd departures exceeds 1.27 somewhere and reaches one at
  more than one rank in 34. Rational returns satisfy edit and
  exchange bounds against mechanical words. These tests leave
  larger heights possible.
tags: []
sources: []
id: L16164
statement: |
  Use T(x)=x/2 for even reduced numerator and (3x+1)/2 otherwise
  on positive rationals of odd denominator. Take a least lap of
  length S with common reduced denominator q, parity word w,
  p ones, and j_i ones before date i. Put lg=log_2, lambda=lg 3,
  s=S/p, D=2^S-3^p, X=p 2^S/(3D), y=max(0,ceil(lg(qX))).
  Normalize s j_i-i by subtracting its minimum over the lap
  to obtain H_i. Put W=max H_i and let H^o_j be H at the jth
  one starting at zero. A ceiling lap has 0<S-p lambda<1.
  (a) At q=1 except for the cycle through one, the lap is
  on the ceiling, p/gcd(S,p)>=4961, max H^o_j>1.27 and more
  than p/34 ranks have H^o_j>=1. On ceiling laps with
  max H^o_j<=1.27 and p tending to infinity,
  liminf lg(q)/lg(p)>=lambda/0.27-5.65>0.22.
  (b) On every least lap the S cyclic factors at length
  y+ceil(W) are distinct. Compare to the length-S word of
  successive floor differences of i p/S+phi for any real phi,
  also allowing ceiling differences. Allow independent rotations.
  Let d count unit insertions, deletions, and substitutions in
  any alignment and K count cyclic adjacent exchanges in any
  exchange realization. Then S<=(1+d)(y+ceil(s(1+d/2)))+1
  and S<=(1+2K)(y+ceil(s(1+sqrt(2K))))+1.
  (c) On ceiling laps as S tends to infinity with polynomially
  bounded q in S, d=Omega(sqrt S) and K=Omega(S^(2/3)).
  If W=O(lg S) the edit distance is Omega(S) to any length-S
  binary reference whose periodic extension has at most C(k+1)^C
  factors at every length k>=1 with fixed C>=1.
  (d) For integers p>=1 and p<=S<=2p,
  abs(S ln 2-p ln 3)>2^(-111) p^(-93/20).
  [map: rational shortcut T]
status: proved
tier: 0
depends_on: [L16161]
created: 2026-12-27T10:45:01Z
updated: 2026-12-27T10:55:41Z
---

# theory/g0_cycles/L16164_height_and_mechanical_edits

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L16164_height_and_mechanical_edits/_proof|_proof]]: Use both directions of parity separation to count factors and odd
endpoints. Bound the width and frequency of lifted heights by coding
the incoming words. A symmetric integral and finite continued
fractions supply the required block lengths.

[[theory/g0_cycles/L16164_height_and_mechanical_edits/evidence/_index|evidence/]]: Check rational returns, edited paths, heights, mechanical
alignments, logarithm intervals and odd endpoint visibility.

***

**In a nontrivial positive integer cycle, more than one odd
departure in 34 lies at least one height unit above the minimum.**

## Statement

On positive rationals with odd denominator take $T(x)=x/2$ for
even reduced numerator and $T(x)=(3x+1)/2$ otherwise. Let $w$
be the parity word on a least lap of length $S$, with $p$ ones
and common reduced denominator $q$. Write
$$
 \lg=\log_2,\quad \lambda=\lg 3,\quad s=S/p,\quad
 D=2^S-3^p,\quad X=\frac{p2^S}{3D},\quad
 y=\max(0,\lceil\lg(qX)\rceil).
$$
Here $p,D>0$. Call $0<S-p\lambda<1$ the ceiling condition.
Let $j_i$ count ones before date $i$, and $A_j$ be the position
of the $j$th one, starting at zero. Put
$$
 H_i=sj_i-i-\min_{0\le l<S}(sj_l-l),\qquad
 W=\max_{0\le i<S}H_i,\qquad H^o_j=H_{A_j}.
$$

**(a) Odd departures.** At $q=1$ outside the cycle through one,
the ceiling condition holds and
$$
 \frac p{\gcd(S,p)}\ge4961,\quad
 \max_{0\le j<p}H_j^o>1.27,\quad
 \#\{0\le j<p:H_j^o\ge1\}>p/34.
$$
Along ceiling laps with $\max_j H_j^o\le1.27$ and $p\to\infty$,
$$
 \liminf\frac{\lg q}{\lg p}\ge\frac{\lambda}{0.27}-5.65>0.22.
$$

**(b) Edits.** For every least lap the $S$ cyclic factors
starting at the $S$ dates are distinct at length $y+\lceil W\rceil$.
Take any mechanical reference
$$
 u_i=\lfloor(i+1)p/S+\phi\rfloor-\lfloor ip/S+\phi\rfloor
 \qquad(0\le i<S,\ \phi\in\mathbb R)
$$
or the corresponding ceiling differences. Allow independent
rotations. Write $d$ for the cost of any alignment by unit
insertions, deletions, and substitutions. Write $K$ for the number
of exchanges of cyclically adjacent letters in any transformation
by those exchanges alone. Then
$$
 \begin{aligned}
 S&\le(1+d)(y+\lceil s(1+d/2)\rceil)+1,\\
 S&\le(1+2K)(y+\lceil s(1+\sqrt{2K})\rceil)+1.
 \end{aligned}
$$

**(c) Growth.** On ceiling laps as $S\to\infty$ with $q$ bounded
by a fixed polynomial in $S$, one has $d=\Omega(\sqrt S)$ and
$K=\Omega(S^{2/3})$. If also $W=O(\lg S)$, the edit distance
is $\Omega(S)$ even to any length-$S$ binary reference with
at most $C(k+1)^C$ distinct length-$k$ factors in its periodic
extension for every $k\ge1$. Constants may depend on the fixed
$C\ge1$ and the two growth bounds.

**(d) Logarithm estimate.** For all integers $p\ge1$ and
$p\le S\le2p$, without a cycle hypothesis,
$$
 |S\ln2-p\ln3|>2^{-111}p^{-93/20}.
$$

## What it says

Rotate to an odd date of minimum height. Then the integer part
of $H^o_j$ counts how many dates earlier the departure occurs
than $\lfloor sj\rfloor$. The density bound counts distinct
displaced ranks even if a single displacement is very large.
At sufficiently large coprime upper principal or intermediate
convergents $S/p$ of $\lambda$ on the ceiling, start with
$A_j=\lfloor sj\rfloor$. Moving any subset of the dates with
$0<\{sj\}\le0.27$ one step earlier produces
$2^{\lfloor0.27p\rfloor}$ distinct marked lists excluded by (a).
The binary word encoded by each list has exactly $S-p$ cyclic
runs of ones.

## What it does not give

Larger heights and many edits do not imply divisibility of the
return numerator by $D$. The list count retains the marked origin.
The tests allow a cycle with all the required displacements.

## What was on file and what is new

[[theory/g0_cycles/L2551_balanced_word_conductor/_index|L2551]]
handles the mechanical denominator even for repeated bases.
The cycle register also includes
[[theory/g0_cycles/L13130_fixed_count_mechanical_minimax/_index|L13130 on the exact mechanical denominator]],
[[theory/g0_cycles/L13575_repeat_discrepancy_denominator_floor/_index|L13575 on perturbations of a balanced word]],
and [[theory/g0_cycles/L13629_circular_factor_complexity_cycle_ceilings/_index|L13629 on circular factor counts for integers]].
[[theory/models_computation/unit_return_trace/L8158_mechanical_edit_exclusion/_index|L8158]]
treats exchanges of unequal gaps on the alphabet $\{1,2\}$.
[[theory/g0_cycles/L14703_denominator_floor_quadratic_height/_index|L14703(3)]]
treats ordered moves of ones by a single place.
Here incoming gaps distinguish low endpoints even if the
intermediate heights are unbounded. The alignment can change
length between matches, and cyclic exchanges can move one
letter many times.

[[theory/g0_cycles/L15485_all_period_odd_spread_above_three/_index|L15485]]
with its additional inputs controls the ratio of extreme odd
sites. Part (a) counts displaced ranks even at unbounded height.
[[theory/g0_cycles/L14700_two_sided_log_bound/_index|L14700(a)]]
gives a stronger exponent with published inputs. Part (d)
supplies its own arithmetic for the numerical bounds.

## Standing

Proved, tier 0. The statement and argument come from working
notes on height, phase order, and reduced denominators. A
GPT-6.3 Astra reader independent of the source writer and card
author checked the source argument, including both height
counts and the arithmetic behind (d). The [proof](_proof.md)
derives the claims from the return identities, the coding
bounds, and the symmetric integral. The finite comparisons
use the accompanying arithmetic. The source reading did not
certify this rewrite or replay the full numerical tables.
No formal proof or independent verification record is filed.

**Dependency roles.**
[[theory/g0_cycles/L16161_periodic_excess_clock/_index|L16161 supplies the integer ceiling and minimum-site floor]]
for (a). The proof uses the floor to bound the reduced direction.
The rational estimates and (d) do not require integer descent.

## How to verify

Check incoming gap separation, the coding cost when only the
two ends of a block have bounded height, and both signs of the
logarithm estimate. From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L16164_height_and_mechanical_edits/evidence/main.py
~~~

The [finite checks](evidence/_index.md) cover controls, small
necklaces, mechanical costs, and the arithmetic for the logarithm
and visibility bounds. Finite words alone cannot establish (c).

## Roadmap

Parts (a) to (d) are complete. To reach
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526, exclusion of additional cycles]],
one still needs an obstruction for words outside the narrow
height range and far from mechanical references.
