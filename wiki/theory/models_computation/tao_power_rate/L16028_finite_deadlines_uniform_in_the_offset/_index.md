---
name: theory/models_computation/tao_power_rate/L16028_finite_deadlines_uniform_in_the_offset
desc: |
  For every odd offset q the proportion of starts through X
  staying above m in absolute value for a fixed multiple of
  log(X/|q|) steps is O((|q|/m)^0.094053). With coefficient
  158 the saving can be 0.075071. A single parity block gives
  a fully explicit estimate at the same deadline.
tags: []
sources: []
id: L16028
statement: |
  Let T_q halve evens and take (3x+q)/2 on odds on the integers,
  q any signed odd integer, Q=|q|, A=3^v_3(Q), T=T_1. Use binary
  logs, theta=log 3, H_2 binary entropy, J_i the odd count in
  i steps. Let E count 1<=|x|<=X with |T_q^i x|>=m for all
  0<=i<=N, X,m>=1 real, N>=0 integral. Put u=m/Q.
  (a) Fix 0<a<1-theta/2, L>=1, 0<g<1, c0>=1 and integer h0>=1.
  Suppose each interval of 2^h integers for h>=h0 integral
  contains <=c0 2^((1-g)h) starts for T with J_i>=(1-a)i/theta
  for every i<=floor(Lh). For u>=max(2^h0,2C_a),
  C_a=1/(3(2^a-1)), put B=2^(1+g)c0 C5(a)/(1-2^(-g)),
  with effective C5 from proof Section 1, <=2^216 throughout
  2^(-24)<=a<=1/16. Then E<=B X u^(-g) if aL<=1 and
  N>=log(2X/m)/a+L log u, or if kappa>1, aL<=kappa,
  u>=kappa/(3a(kappa-1)ln 2) and N>=kappa log(X/m)/a+L log u.
  If aL<=1 and u>=max(4/a^2,2^(h0+1)), E<=2^g B X u^(-g)
  for N>=log(X/m)/a+L log u.
  (b) This applies at L=c0=h0=1, g=1-H_2((1-a)/theta).
  At N>=158 log(X/Q), E<=2^224 X u^(-0.047004).
  At m>=160Q, N>=158 log(X/A) one has E<=2^224 X (A/m)^0.047004.
  (c) Let I(K,h) be the maximum number of pairs (T^(Kh)x,J_(Kh))
  on 2^h consecutive integers. If K>=1 integral,
  limsup_h log I(K,h)/h < s, 1/2<=s<1, 0<g<1-s,
  (1-s-g)/K<1-theta/2, then E<<_(K,s,g) X u^(-g)
  for N>=K log(X/Q)/(1-s-g). In particular an absolute
  coefficient of log(X/Q) works at g=0.094053.
  (d) E<<_(d,g) X u^(-g) for N>=d log(X/m)+L log u,
  any 0<g<1-L R, with L=44/25 except L=9/5 for d=79,
  and (d,10^12 R) any of (10,554872854053),(79,515587361445),
  (157,525538852729),(158,525527659179),(249,524874830632),
  (999,524028509108),(4999,523805258203),(65536,523769205109).
  Use the digit and walk bounds of L15379. The numerical
  application in (c) and (d) use the finite-place rational
  Subspace Theorem at infinity, 2 and 3 and have ineffective
  implied constants. [map: shortcut T_q on the integers]
status: proved
tier: 0
depends_on: [L13533, L13609, L13630, L13632, L15379, L15440]
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16028_finite_deadlines_uniform_in_the_offset

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16028_finite_deadlines_uniform_in_the_offset/_proof|_proof]]: Split at the first maximum of the tilted parity sum. Count
the remaining prefixes on progressions at each height and
charge their predecessors by the mass of a unit strip.
The spacing of the targets cancels the ternary multiplicity.

[[theory/models_computation/tao_power_rate/L16028_finite_deadlines_uniform_in_the_offset/evidence/_index|evidence/]]: Reconstruct positive matrices and check them with integers.
Interpolate prices and slopes and verify the bound over the
full density interval. Test both cuts on signed offsets.

***

**The saving $0.094053$ for orbits that stay high holds after
a fixed multiple of $\log(X/|q|)$ steps, uniformly over every
signed odd offset. A coefficient of $158$ gives the saving
$0.075071$.**

## Statement

Let $q$ be any odd integer of either sign, $Q=|q|$,
$A=3^{v_3(Q)}$. On the integers $T_q$ takes $x$ to $x/2$ on
evens and $(3x+q)/2$ on odds. Put $T=T_1$ and let $J_i$ count
the odd departures in the first $i$ steps. Logs are binary
except $\ln$. For real $X,m\ge1$ and integer $N\ge0$ put $u=m/Q$ and
$$
 E=E_q(X,m;N)=\#\{1\le |x|\le X:
                    |T_q^i x|\ge m\text{ for }0\le i\le N\}.
$$

**(a) Transfer of a parity test.** Fix $0<a<1-\theta/2$ with
$\theta=\log 3$, and let $p=(1-a)/\theta$, $C_a=1/(3(2^a-1))$.
Fix $L,c_0\ge1$, $0<g<1$ and an integer $h_0\ge1$. Suppose
that for every integer $h\ge h_0$ each interval of $2^h$
integers contains at most $c_0 2^{(1-g)h}$ starts satisfying
$$
        J_i\ge pi\quad(0\le i\le\lfloor Lh\rfloor)
                         \qquad\text{under }T.
$$
Put $B=2^{1+g}c_0 C_5(a)/(1-2^{-g})$, where Section 1 of the
proof gives $C_5$ effectively. One can take $C_5=2^{216}$
for $2^{-24}\le a\le1/16$.

For $u\ge\max(2^{h_0},2C_a)$ we have $E\le B X u^{-g}$ under
either of the following conditions.

- $aL\le1$ and $N\ge a^{-1}\log(2X/m)+L\log u$.
- $\kappa>1$, $aL\le\kappa$,
  $u\ge\kappa/(3a(\kappa-1)\ln2)$ and
  $N\ge(\kappa/a)\log(X/m)+L\log u$.

For $aL\le1$ and $u\ge\max(4/a^2,2^{h_0+1})$ we have
$$
             E\le2^g B X u^{-g}
           \qquad(N\ge a^{-1}\log(X/m)+L\log u).
$$

**(b) A single block.** Part (a) applies with
$L=c_0=h_0=1$, $g=1-H_2(p)$ for binary entropy $H_2$.
In particular
$$
 \begin{aligned}
 E&\le2^{224}X(Q/m)^{0.047004} &&(N\ge158\log(X/Q)),\\
 E&\le2^{224}X(A/m)^{0.047004} &&(m\ge160Q,\ N\ge158\log(X/A)).
 \end{aligned}
$$

**(c) Pair counts.** For positive integers $K,h$ let $I(K,h)$
be the largest number of pairs $(T^{Kh}x,J_{Kh}(x))$ on an
interval of $2^h$ consecutive integers. Suppose
$\limsup_h h^{-1}\log I(K,h)<s$, $1/2\le s<1$.
If $0<g<1-s$ and $(1-s-g)/K<1-\theta/2$, then
$$
 E\ll_{K,s,g}X(Q/m)^g
          \qquad(N\ge K\log(X/Q)/(1-s-g)).
$$
In particular an absolute coefficient of $\log(X/Q)$ suffices
for $g=0.094053$.

**(d) Specified deadlines.** For each row below,
$$
 E\ll_{d,g}X(Q/m)^g\quad
 \big(0<g<1-LR_*,\quad N\ge d\log(X/m)+L\log(m/Q)\big).
$$
In particular $N\ge d\log(X/Q)$ suffices. The third column
gives the density threshold used in the proof.

| $d$ | $L$ | $10^6p_0$ | $10^{12}R_*$ |
| ---: | ---: | ---: | ---: |
| 10 | $44/25$ | 567836 | 554872854053 |
| 79 | $9/5$ | 622943 | 515587361445 |
| 157 | $44/25$ | 626911 | 525538852729 |
| 158 | $44/25$ | 626936 | 525527659179 |
| 249 | $44/25$ | 628395 | 524874830632 |
| 999 | $44/25$ | 630298 | 524028509108 |
| 4999 | $44/25$ | 630803 | 523805258203 |
| 65536 | $44/25$ | 630920 | 523769205109 |

All estimates are uniform in $q$. The application at $0.094053$
and the estimates of (d) use the finite-place rational Subspace
Theorem. Their implied constants are ineffective.

## What it says

The cutoff for the first part of an orbit depends on its decline
from $X$ to the selected site. The remaining test runs on a
scale set by that site. Charging these two lengths together
allows the coefficient $L$ on the second logarithm even for
an arbitrarily small tilt. At $d=158$ the upper endpoint for
$g$ is $0.07507131984496$. At $d=65536$ it is $0.07816619900816$.

## What it does not give

None of these estimates decides the behavior of every start.
The bounds with $Q/m$ can be trivial near the offset height.
Part (c) supplies no numerical coefficient at $0.094053$.
The explicit coefficients in (d) do not make its thresholds
or implied constants effective.

## What was on file and what is new

L15324 and L15440 (d) count orbits that stay high forever
for offsets prime to three. L15440 (c) treats a finite
deadline at offset one with a power of the start as the floor
and allows corrections. L15379 gives explicit constants at
$256\log X$ with saving $0.048$ and includes a statement on
arbitrary intervals. Here the finite cut handles all signed
odd offsets and the floor is a free parameter. The single
block gives a family of explicit estimates. The seven smaller
coefficients in (d) use a continuous cover by price segments
and only eight binary moment bounds.

The comparison uses the ledger entries for finite deadlines,
high orbits, the two numerical image thresholds, and the
parity and image estimates named here. It makes no claim of
external priority.

## Standing

Author-recorded at tier 0. The finite cut and the projection
parameters come from working arguments on finite survival.
A GPT-6 reader independent of the writers and the card author
examined the source transfer and the short projection bounds.
The GPT-6 author derived the combined deadline, the estimates
for arbitrary odd offsets, the uniform constant, and the price
cover here. The earlier digit estimates, the large moment
checks of the cited claims, and the image theorem are used
as inputs. No independent verification tier or Lean declaration
is claimed.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
This focused reading confers no tier.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L15379_count_errors_with_an_explicit_deadline/_index|L15379]]
supplies its variable cut, digit prediction, fair walk bound,
and count at a target for (a). This part does not need an
image estimate. In (c)
[[theory/g2_divergence/L15440_weighted_projections_of_parity_windows/_index|L15440 (a)]]
supplies the strict image exponent at offset one.
In (d)
[[theory/spine_potential/L13533_joint_projection_half_floor/_index|L13533 (c)]]
gives the interval count and its proof gives the dual formula.
[[theory/spine_potential/L13609_base3_dual_submultiplicative_moments/_index|L13609 (e)]]
adjoins ternary moments,
[[theory/spine_potential/L13630_base2_spectral_transfer_operator/_index|L13630 (b),(c)]]
turns the integer matrices into binary moment bounds, and
[[theory/g2_divergence/L13632_dual_spectral_occupation_exponent_9219/_index|L13632]]
supplies Lemma 1.2 for the ternary bounds and Proposition 2.1
for the last row. L15440 and L13533 use the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
at infinity, two, and three at fixed dimension (library status
“claims checked”).

## How to verify

In the [[theory/models_computation/tao_power_rate/L16028_finite_deadlines_uniform_in_the_offset/_proof|proof]]
check the common majorant in (1), the count of eligible
progressions at each fixed odd count, and the one-bit loss
in (6a). Check the density and price quantifiers of (9).
Run the [[theory/models_computation/tao_power_rate/L16028_finite_deadlines_uniform_in_the_offset/evidence/_index|full certificate]]
from the repository root.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16028_finite_deadlines_uniform_in_the_offset/evidence/main.py
~~~

## Roadmap

An explicit coefficient at the saving $0.094053$ remains open.
