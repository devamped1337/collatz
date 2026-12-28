---
name: theory/models_computation/tao_power_rate/L15661_agreement_along_powers_of_three
desc: |
  The exponent range determines the limiting chance of agreement
  along powers of three. A separate pair estimate gives the run
  count. Failure by the deadline allows later agreement.
tags: []
sources: []
id: L15661
statement: |
  Use T(2x)=x, T(2x+1)=3x+2, J_t the odd count before t.
  Let H tend to infinity, B=floor(log_2 H), 1<=M<=B integral,
  M/B -> 1. Sample j uniformly in any H consecutive positive
  integers I with any positive odd n fixed in the sample.
  For fixed C>0 take any nonempty finite deterministic list
  Y_i=3^(j+h_i)n+c_i, |h_i|<=C sqrt B, c_i in {0,1,2},
  h_i integral of range R. The probability all (T^M Y_i,
  h_i+J_M(Y_i)) agree is erfc(R/sqrt B)+o(1), counting negative
  exponents as failure. For x_j=3^j n split I into maximal runs
  of equal (T^M x_j,j+J_M(x_j)). Their number is
  (C_n+o(1))H/sqrt B, where C_n=sum_w L(d_w,q_w)/sqrt(pi),
  w in {n,3n} mod 8, L as in L14558, and (d_w,q_w) are
  (1,-2),(1,-1),(3,-1),(1,2) at w=1,3,5,7 respectively.
  The numbers of positions strictly left and right of j in its
  run, divided by sqrt B, converge jointly to U,V>=0 with
  Pr(U>=x,V>=y)=erfc(x+y) for x,y>=0. All limits are uniform
  in I,n and the lists for fixed C. [map: shortcut T]
status: proved
tier: 0
depends_on: [L14135, L14558, L15456]
created: 2026-12-26T23:11:48Z
updated: 2026-12-26T23:11:48Z
---

# theory/models_computation/tao_power_rate/L15661_agreement_along_powers_of_three

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15661_agreement_along_powers_of_three/_proof|_proof]]: Compare the family to its extreme pair, then complete shorter binary periods.

[[theory/models_computation/tao_power_rate/L15661_agreement_along_powers_of_three/evidence/_index|evidence/]]: Enumerate binary periods and verify oriented pairs, signed
gaps and the residual width after the extremes agree.

***

**One pair of extreme exponents controls agreement along
a fixed sequence of powers of three.**

## Statement

Use positive $T(2x)=x,T(2x+1)=3x+2$, with $J_t$ counting odd
departures before $t$. For integers $H\to\infty$ put
$B=\lfloor\log_2 H\rfloor$ and take integers $1\le M\le B$
with $M/B\to1$. Sample $j$ uniformly in any interval $I$ of
$H$ consecutive positive integers. All limits are uniform in
$I$ and positive odd $n$ fixed within each sample.

For fixed $C>0$ choose any finite nonempty list of integers
$|h_i|\le C\sqrt B$, $c_i\in\{0,1,2\}$ before sampling. Put
$R=\max h_i-\min h_i$ and $Y_i=3^{j+h_i}n+c_i$. Uniformly
in the list, counting negative exponents as failure,
$$
 \Pr((T^M Y_i,h_i+J_M(Y_i))\text{ constant in }i)
 =\operatorname{erfc}(R/\sqrt B)+o(1).                         \tag{1}
$$
Here $\operatorname{erfc}(x)=2\int_x^\infty e^{-t^2}dt/\sqrt\pi$.

For $x_j=3^j n$ split $I$ into maximal consecutive runs of
equal $(T^M x_j,j+J_M(x_j))$. Their number is
$$
 (C_n+o(1))H/\sqrt B,\quad
 C_n=\frac1{\sqrt\pi}\sum_{w\in\{n,3n\}\bmod8}L(d_w,q_w),
 \quad\begin{array}{c|rrrr}
 w&1&3&5&7\\ \hline
 d_w&1&1&3&1\\
 q_w&-2&-1&-1&2
 \end{array} .                                                \tag{2}
$$
$L(d,q)$ is the distance between $z$ and $3^d z+q$ in L14558.
Count positions strictly left and right of $j$ in its run,
dividing each count by $\sqrt B$ to obtain $U_H,V_H$. Then
$$
 (U_H,V_H)\Longrightarrow(U,V),\quad
 \Pr(U\ge x,V\ge y)=\operatorname{erfc}(x+y)\quad(x,y\ge0).    \tag{3}
$$

## What it says

Only the exponent is sampled. The multiplier can be arbitrarily
large and may vary between samples. The law in (3) samples
a position, giving longer runs more weight. Its density on
the quadrant is $4(u+v)e^{-(u+v)^2}/\sqrt\pi$.

## What it does not give

The error in (1) is absolute. Failure at $M$ allows later agreement.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L15493_descent_in_geometric_progressions/_index|L15493]]
treats descent and parity words. The relative fair survival law
in L15456 requires a smaller width scale. Here first moments
give the comparison at square root width on exponent intervals.
Related work on optimal meetings of translates uses a common
slope and samples an integer or its low bits. The rows in (1)
can have different slopes and initial count offsets.

**The search behind "new".** On 2026-12-26 the ledger, theory,
research, library, paper parts and pending work were searched
for $3^j n$, exponent intervals, fixed rays and consecutive
exponents. No outside literature search was made.

## Standing

Proved at tier 0. An Astra writer supplied the family and run
arguments in a working note. An Astra reader independent of
the writer and the card's author examined the source argument
and suggested using the first moments of L15456. The Astra
author of this card read the full argument and derived the
proof for the stated dates, including the comparison with the
extreme pair. The inputs are used at tier 0 without rederiving
their proofs. No independent verification record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L15456_splits_of_growing_families/_index|L15456]]
bounds the width and number of classes through
[[theory/models_computation/tao_power_rate/L15456_splits_of_growing_families/_proof|its proof (1)–(3)]].
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
gives the extreme pair limit.
[[theory/models_computation/tao_power_rate/L14558_coalescence_metric_on_affine_maps/_index|L14558 (c)]]
gives the fixed pair constants.

## How to verify

Check that the signed gap has mean equal to its initial
value even when the extreme rows cross. In the [proof](_proof.md)
compare the different accuracies needed for (1) and (2).
The [[theory/models_computation/tao_power_rate/L15661_agreement_along_powers_of_three/evidence/_index|finite checks]]
test the two residue classes, the four oriented pairs and
the residual width after the extreme pair agrees.

## Roadmap

The deadline law and the run count are proved. Determining
the eventual labels on a specified sequence of powers
requires more than agreement by this deadline.
