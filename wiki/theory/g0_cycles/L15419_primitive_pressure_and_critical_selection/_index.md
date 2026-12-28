---
name: theory/g0_cycles/L15419_primitive_pressure_and_critical_selection
desc: |
  Primitive negative histories select the large-denominator phase
  throughout a window of order one over the square root of the
  horizon. Below criticality the pressure formula holds in uniform
  density. The unrestricted balancing field is determined to smaller
  than transition width by a sum over lengths and prime powers.
tags: []
sources:
  - "S. Sharma, A denominator-weighted thermodynamic formalism for the Collatz map, arXiv:2612.19161v1, Theorems 5.6, 5.8, 6.1 and Corollary 6.2."
id: L15419
statement: |
  Use natural logs, h=log 2, g=log 3, theta=g/h. Fix beta>0 and
  0<eps<g/2. Sum exp(-beta h(K-r)) b^t over all distinct binary words
  of weight r, length K and theta J_i>i for the number J_i of ones in
  every nonempty prefix. Here b is the reduced denominator of the
  negative shortcut fixed point. Write Z_r(t) for the sum, Z_r^pr(t)
  for the restriction to words that are not proper powers. In each
  case the balancing field t_r or t_r^pr equates sums on log b/r<eps
  and log b/r>g-eps (low and high). Normalize weights to probabilities.
  Put S(x)=x log x-(x-1)log(x-1), S(1)=0, x*=min(theta,1/(1-2^-beta)),
  zeta=(S(x*)-beta h(x*-1))/g, t_c=-zeta. For small fixed xi>0 let
  F_r(t) sum N_(r,K) exp(-beta h(K-r)) D^t E gcd(U,D)^(-t) over
  r<=K<theta r with |K/r-x*|<xi, where D=3^r-2^K, U is uniform mod D,
  and N counts unrestricted surviving words. Set A_r=F_r(t_c).
  Uniformly near t_c, low is 1+O(exp(-c sqrt r)) with powers and
  O(exp(-c sqrt r)) without. High in either case is F_r(t) up to
  relative O(exp(-c r^a)) for some c,a>0. At t_c the same approximation
  holds for Z_r-1 and Z_r^pr. For fixed zeta<v<1, r^-C << A_r
  <=exp(C r^v), (log F_r)'=gr+O(r^v) sufficiently near t_c. For
  large r the unique t_r differs by o(1/r) from the unique nearby
  root F_r=1, with gr(t_r-t_c)=-(1+O(r^(v-1)))log A_r+o(1).
  If zeta<1/2 this is -log A_r+o(1). At t_c the law conditional
  on a nonconstant word selects (K/r,log b/r)=(x*,g) in probability.
  Primitive selection of that point holds uniformly throughout
  |t-t_c|<=c'/sqrt r for some c'>0.
  For fixed real t, r^-1 log Z_r^pr tends to max(0,g(t-t_c)) in
  uniform density (fraction of exceptions at any tolerance tends to
  zero uniformly over intervals of N consecutive positive integers
  as N grows), ordinarily for t>=t_c. The same limit holds ordinarily
  for r^-1 log of the sum of Z_n^pr over r<=n<r+L if L tends to
  infinity and L=o(r). For each delta>0 the primitive crossing exists
  uniquely with c'/sqrt r <= t_c-t_r^pr <= delta in uniform density.
  For fixed t<t_c, log Z_r^pr <= -c_t sqrt r for large r and
  >=-C_t sqrt(r) (log r)^(3/2)/loglog r infinitely often. On the latter
  sequence t_r^pr exists, and if zeta<1/2, c'/sqrt r <= t_c-t_r^pr
  <= C' (log r)^(3/2)/(sqrt(r) loglog r).
  For pairwise coprime integers q_i>=2 (1<=i<=s, s>=1), Q=prod q_i,
  integer P>=s, A=P+s<theta P, there is a primitive survivor at
  (r,K)=(PQ,AQ) with prod B_i | b | F_1 prod B_i where
  F_j=3^(Pj)-2^(Aj) and B_i=F_(q_i)/F_1.
  [map: shortcut T on negative rational cycles]
status: proved
tier: 0
depends_on: [L328, L15418]
created: 2026-12-26T08:16:58Z
updated: 2026-12-26T08:16:58Z
---

# theory/g0_cycles/L15419_primitive_pressure_and_critical_selection

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L15419_primitive_pressure_and_critical_selection/_proof|_proof]]: Backward windows count small denominators over all periods.
The unrestricted crossing follows from relative cancellation.
Superposed slot exchanges certify a primitive word by its
denominator and give the subcritical lower bounds.

[[theory/g0_cycles/L15419_primitive_pressure_and_critical_selection/evidence/_index|evidence/]]: Direct orbit checks through length 18 and exact least periods,
carries, denominators, and surviving rotations of five superpositions.

***

**Removing proper powers forces the large-denominator phase at
criticality. With powers present, an arithmetic sum locates the
crossing of the two phases to within $o(1/r)$.**

## Statement

Write $h=\log2$, $g=\log3$, $\theta=g/h$, with natural logs.
A history is a binary word of weight $r$ and length $K$ with
$\theta J_i>i$ at every nonempty prefix of length $i$, where $J_i$
counts its ones. Equivalently each one starts a gap that ends just
before the next one or at the end of the word. The first $j$ gap
lengths sum to less than $\theta j$. A proper power in either
encoding is one in the other. Keep distinct rotations that pass.

Use the shortcut branches $y/2,(3y+1)/2$ on rationals of odd
denominator. Put $D=3^r-2^K$, and let $b$ be the reduced denominator
of the negative fixed point of the indicated composition. For fixed
$\beta>0$ and real $t$ put
$$
 Z_r(t)=\sum_w e^{-\beta h(K-r)}b^t,\qquad
 Z_r^{\rm pr}(t)=\sum_{w\ {\rm primitive}} e^{-\beta h(K-r)}b^t .
$$
Primitive means no proper power. The word $1^r0$ qualifies for
$r\ge2$ and $1$ qualifies for $r=1$. Dividing by the corresponding
sum defines the law. For a fixed $0<\epsilon<g/2$ call
$\log b/r<\epsilon$ low and $\log b/r>g-\epsilon$ high. The fields
$t_r,t_r^{\rm pr}$ equate low and high in the two sums respectively.

Put $S(1)=0$, $S(x)=x\log x-(x-1)\log(x-1)$ for $x>1$, and
$$
 x_*=\min\{\theta,(1-2^{-\beta})^{-1}\},\qquad
 \zeta=\frac{S(x_*)-\beta h(x_*-1)}g,\qquad t_c=-\zeta.
$$
The two candidate limits in $(K/r,\log b/r)$ are $(1,0)$, the
frozen phase, and $(x_*,g)$, the fluid phase.

**Arithmetic reduction.** For $U$ uniform modulo $D$ write
$M_z(D)=\mathbb E\gcd(U,D)^z$. For sufficiently small fixed
$\xi>0$ form the sum using just the survival count $N_{r,K}$
before removing powers,
$$
 F_r(t)=\sum_{\substack{r\le K<\theta r\\ |K/r-x_*|<\xi}}
 N_{r,K}e^{-\beta h(K-r)} D^t M_{-t}(D),\qquad A_r=F_r(t_c).
$$
Uniformly in a neighborhood of $t_c$, low equals
$1+O(e^{-c\sqrt r})$, or $O(e^{-c\sqrt r})$ for primitive words.
High in either sum is $F_r(t)(1+O(e^{-c r^\alpha}))$ for some
$c,\alpha>0$. At $t_c$ the same approximation holds for both
$Z_r-1$ and $Z_r^{\rm pr}$. For each fixed $\zeta<v<1$,
$$
 r^{-C}\ll A_r\le e^{Cr^v},\qquad
 (\log F_r)'(t)=gr+O(r^v)
$$
after shrinking the neighborhood if necessary. For large $r$ the
unique $t_r$ differs by $o(1/r)$ from the unique nearby root
$F_r(t)=1$, and
$$
 gr(t_r-t_c)=-(1+O(r^{v-1}))\log A_r+o(1).
$$
For $\zeta<1/2$ this simplifies to $-\log A_r+o(1)$.

**Primitive pressure.** At $t_c$ the full law conditioned on a
nonconstant word concentrates at $(x_*,g)$. For some $c'>0$ the
primitive law concentrates there uniformly in $|t-t_c|\le c'/\sqrt r$.
For each fixed $t$,
$$
 r^{-1}\log Z_r^{\rm pr}(t)\longrightarrow\max(0,g(t-t_c))
$$
in uniform density. At each tolerance the fraction of exceptions in
any $N$ consecutive positive integers tends to zero uniformly in the
start as $N\to\infty$. Convergence is ordinary for $t\ge t_c$.
The same limit holds ordinarily for $r^{-1}\log\sum_{r\le n<r+L}
Z_n^{\rm pr}(t)$ whenever $L\to\infty$, $L=o(r)$.

For every $\delta>0$ the primitive crossing exists uniquely with
$c'/\sqrt r\le t_c-t_r^{\rm pr}\le\delta$ in uniform density.
For each fixed $t<t_c$ and some positive constants,
$$
 \log Z_r^{\rm pr}(t)\le-c_t\sqrt r\quad(r\ {\rm large}),\qquad
 \log Z_r^{\rm pr}(t)\ge-C_t\frac{\sqrt r(\log r)^{3/2}}{\log\log r}
 \quad\text{infinitely often}.
$$
The primitive crossing exists along the latter sequence, with
$$
 c'/\sqrt r\le t_c-t_r^{\rm pr}
 \le C'\frac{(\log r)^{3/2}}{\sqrt r\log\log r}\qquad(\zeta<1/2).
$$

**Primitive construction.** Let $s\ge1$, $q_1,\ldots,q_s\ge2$
be pairwise coprime integers with product $Q$, and $P\ge s$ an
integer with $A=P+s<\theta P$. At $(r,K)=(PQ,AQ)$ some primitive
history satisfies
$$
 \prod_i B_i\mid b\mid F_1\prod_i B_i,\qquad
 F_j=3^{Pj}-2^{Aj},\qquad B_i=F_{q_i}/F_1 .
$$
Here the subscripted integers $F_j$ are separate from the function
$F_r(t)$.

## What it says

The normalized sum assigns the constant word $1^r$ weight one.
That single word accounts for the low phase up to an error
exponentially small in $\sqrt r$. Without it, many horizons still
have a small enough denominator to give the correct exponential
rate below $t_c$. The construction certifies least period even if
$P$ and $A$ share factors.

## What it does not give

The primitive pressure below $t_c$ on every individual sequence
remains open here. In particular the construction does not settle
prime horizons. The crossing formulas are for fixed positive
$\beta$ and fixed cuts. They give no assertion about termination
on positive integers.

## What was on file and what is new

[Sharma's Theorems 5.6 and 5.8 and Remark 5.7](https://arxiv.org/abs/2612.19161v1)
give the pressure formula with powers and its primitive version
for $t\ge t_c$. Our normalization adds $\beta h$ to the pressure
with weight $e^{-\beta hK}b^t$. His Theorem 6.1 and Corollary 6.2
give the balancing field and the transition around it. Here the
arithmetic sum locates that field. The primitive density result,
selection window, and deficit bounds address the effect of removing
every proper power.

The [[theory/g0_cycles/L14456_critical_products_and_cancellation/_proof|superposition in L14456]]
uses coprime length and weight to certify period on the positive
side. [[theory/g0_cycles/L1143_decorated_denominator_family/_index|L1143]]
decorates two periods, and
[[theory/g0_cycles/L13061_paired_rational_period_superposition/_index|L13061]]
constructs long paired rational cycles. Both use positive returns.
Here the reduced denominator certifies the period.
[[theory/models_computation/tao_power_rate/L14497_zero_classes_for_cycle_divisors/_index|L14497]]
forces divisors on negative classes. The
[[research/models_computation/tao_power_rate/critical_cycle_counts|critical counting argument]]
estimates denominators near the limiting ratio. Neither result
gives the primitive pressure at the frozen end.

**The search behind "new".** On 2026-12-26 the ledger, theory,
research, and library were searched for primitive cycles, critical
products, primitive pressure, balancing fields, frozen phases,
denominator weights, and Sharma. The comparison includes the
cited paper. There was no wider literature search or priority check.

## Standing

Proved at tier 0. An Astra writer gave the counting, reduction,
and primitive construction. Separate Astra readers examined the
counts, the crossing, the witness, and the complete argument
independently of the writer and card author. The Astra card author
read and derived the arguments, including the pairwise coprime
version and the case $q_i=2$. These readings give no independent
verification tier.

**Dependency roles.** [[theory/g0_cycles/L15418_cancellation_after_every_prefix_test/_index|L15418]]
supplies the weighted cancellation estimate on a fixed neighborhood
of $x_*$, with and without proper powers.
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]]
gives $\|r\theta\|>1/(360r^{133/10})$ for integer $r\ge1$. It
uses [[../library/rhin_1987_pade_effective_measures/proposition|Rhin's Proposition]]
with claims checked and proof unverified in the library. Only the
polynomial loss is needed here. The card author read the cited
pressure passages for comparison and the superposition proof
for its method. We derive the counts and period test below.

## How to verify

The [[theory/g0_cycles/L15419_primitive_pressure_and_critical_selection/_proof|proof]] counts small denominators
over all periods before summing the low phase. Check the
separation after clearing denominators, the relative error at the
crossing, and the period congruence. The
[[theory/g0_cycles/L15419_primitive_pressure_and_critical_selection/evidence/_index|finite tests]] check the cycle
inequality and the constructed periods by integer arithmetic.

## Roadmap

[[theory/g0_cycles/L15420_the_law_of_the_balancing_field/_index|L15420]] evaluates the arithmetic sum
in law when the maximizing length is at the boundary with
positive slope and $\zeta<1/2$. The primitive lower bound below
$t_c$ still needs new input for horizons with few large factors.
