---
name: theory/g0_cycles/L14602_unconditional_balanced_state_exclusion/_proof
desc: |
  Below K=4096 the finite check of L2824 applies. Above it, L14600
  gives a minimum below 2^8 K^15 and the spread bound of L2824 a
  maximum below 2^64 K^15, so windows of length 64+15b are all
  distinct, more than the complexity bound of L2824 allows.
tags: []
sources: []
created: 2026-12-24T10:07:46Z
updated: 2026-12-24T10:07:46Z
---

# theory/g0_cycles/L14602_unconditional_balanced_state_exclusion/_proof

***

This is the proof of
[[theory/g0_cycles/L14602_unconditional_balanced_state_exclusion/_index|L14602]].
It uses the statements of
[[theory/g0_cycles/L2824_balanced_state_exclusion/_index|L2824]],
of L2818, L2819 and L2820, and clause (c) of
[[theory/g0_cycles/L14600_one_sided_linear_form_floor/_index|L14600]].
Logarithms are natural.

## Setup

Let $w$ be a word of one of the three families, with $K$ letters and
total $A$, and suppose it is the exponent word of a positive integer
cycle $x_0,\dots,x_{K-1}$ of $2^{e_i}x_{i+1}=3x_i+1$. L2818 and L2820
state that their balanced words are primitive, and L2819 states that
its balanced sources have coprime counts, so they are primitive too.
So the $K$ points $x_i$ are distinct, and $K$ is the actual period.

If $K<4096$, the word is one of the 91 words that the statement of
L2824 excludes by exact checks, with no hypothesis. Assume from here
on $K\ge4096$, and put $b=\lceil\log_2K\rceil\ge12$.

## The minimum

Multiplying $2^{e_i}=(3x_i+1)/x_{i+1}$ around the cycle gives
$2^A/3^K=\prod_i(1+1/(3x_i))>1$, so
$\Lambda=A\ln2-K\ln3>0$, and since $\ln(1+t)<t$ for $t>0$,

$$\Lambda<\sum_i\frac1{3x_i}\le\frac K{3x_{\min}},\qquad
x_{\min}<\frac K{3\Lambda}.$$

Clause (c) of L14600 at $(n,K)=(A,K)$ gives
$\Lambda>1/(512K^{14})$, so $x_{\min}<\tfrac{512}3K^{15}<2^8K^{15}$.

## The maximum

The statement of L2824 gives $\max/\min<2^{56}$ on any ordinary
member of the families, so the largest point satisfies

$$M<2^{56}x_{\min}<2^{64}K^{15}\le2^{64}2^{15b}=2^{n},\qquad
n=64+15b.$$

## Window separation

Let $x_i\ne x_j$ be two points of the cycle whose next $n$ exponents
agree, with sum $S\ge n$. The $n$-step map is
$x\mapsto(3^nx+c)/2^S$ with the same $c$ for both, and both images
are integers, so $2^S$ divides $3^n(x_i-x_j)$, hence $x_i-x_j$. Then
$|x_i-x_j|\ge2^S\ge2^n>M$, which is impossible for two points in
$[1,M]$. So the $K$ cyclic windows of $n$ letters are distinct, and
the factor complexity of $w$ satisfies $p_w(n)=K$.

## The contradiction

The statement of L2824 gives $p_w(n)\le\tfrac{15}2n+630$, that is,

$$p_w(n)\le\tfrac{15}2(64+15b)+630=1110+\tfrac{225}2b.$$

At $b=12$, which means $K=4096$, the right side is $2460<4096$. For
$b\ge13$, $K>2^{b-1}$, and $1110+\tfrac{225}2b<2^{b-1}$: at $b=13$
it reads $5145/2<4096$, and from there the left side grows by
$225/2$ per step and the right side doubles. So $p_w(n)<K$, against
$p_w(n)=K$. No word of the families is a cycle word.

## The route through L328

[[theory/g0_cycles/L2640_integer_gap_source_bound/_index|L2640]]
applies to the cycle, which is primitive, positive and nontrivial
with $K>1$, and gives $x_{\min}<180K^{14.3}$ through
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]]. Since
$180<2^8$ and $K^{14.3}<K^{15}$, this gives $x_{\min}<2^8K^{15}$
again, and the rest is unchanged. Directly, L328 gives
$\Lambda>\ln2/(360K^{13.3})$, so
$x_{\min}<(120/\ln2)K^{14.3}<180K^{14.3}$ from $\ln2>2/3$. This route
rests on Rhin's 1987 Proposition as published.

## Remarks

The proof of L2824 restricts its tail to cycles of minimum above
$33000$, for its printed hypothesis. Neither route here needs that
floor. The positive cycles of $3x-1$ have $D<0$ and are outside the
claim, as are rational cycles at other forcings.
