---
name: theory/models_computation/tao_power_rate/L16031_effective_deadline
desc: |
  Explicit powers through 0.051728 for missing a floor by a
  finite deadline on both signs, uniformly in every odd offset.
  A separate radical hypothesis gives 0.05367126 at 158 steps
  per bit and 0.0579932 at a longer deadline.
tags: []
sources: []
id: L16031
statement: |
  Let q be any odd integer, Q=|q|, T_q(x)=x/2 on evens and
  (3x+q)/2 on odds. For real X,m>=1 put u=m/Q. Let E count
  integers 1<=|x|<=X with |T_q^i x|>=m for all 0<=i<=N.
  Use binary logs except ln. Take an integer N>=0 with
  N>=r log(X/m)+L log u or N>=r log(X/Q).
  Write d=1-H_2((1-1/r)/log 3) for binary entropy
  H_2 in bits. Then E<=2^223 X u^(-d), E<=2^B X u^(-g)
  with B=223+(g-d)(H+1), and for u>=2^(H+1) also
  E<=2^222 X u^(-g), under either set of hypotheses below.
  (a) Assume the prime estimates of Broadbent, Kadiri, Lumley,
  Ng, and Wilk in L16030(a). Use H=47000000000, L=45/37,
  and (r,g)=(1000,0.0512114), (2000,0.05146938),
  (4000,0.05159863), (10000,0.05167627), or (10^7,0.051728).
  One can also use (1000,0.0512) or (10000,0.0516).
  (b) Assume for some real Y>=10^13 that coprime positive
  integers a,b with c=a+b and ln c>=Y have rad(abc)>c^(1-10^-6),
  where rad multiplies distinct prime factors. Use H=ceil(3Y),
  L=3/2, and (r,g)=(158,0.05367126) or (10^7,0.0579932).
  [map: shortcut T_q on the integers]
status: proved
tier: 0
depends_on: [L16028, L16030]
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16031_effective_deadline

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16031_effective_deadline/_proof|_proof]]: Apply the record bound with one fewer bit at each shell.
Below the height for the stronger prefix count use the
single-block saving, paying only the difference of powers.

[[theory/models_computation/tao_power_rate/L16031_effective_deadline/evidence/_index|evidence/]]: Check the entropy and geometric factors, the ceilings in
the prime rows, and both halves of signed progressions
with and without a factor of three in the offset.

***

**The exponent $0.0512114$ holds by $1000$ steps per bit of
$X/|q|$ with an explicit constant for every odd $q$.**

## Statement

For an odd integer $q$ of either sign put $Q=|q|$ and take
$T_q(x)=x/2$ on evens and $(3x+q)/2$ on odds. For real
$X,m\ge1$ put $u=m/Q$ and
$$
 E=\#\{x\in\mathbb Z:1\le|x|\le X,\ |T_q^i x|\ge m
                                      \text{ for }0\le i\le N\}.
$$
Use binary logs except $\ln$. Given a row below, take an
integer $N\ge0$ with
$$
                  N\ge r\log(X/m)+L\log u .                       \tag{1}
$$
In particular $N\ge r\log(X/Q)$ suffices for the estimates.
Set $d=1-H_2((1-1/r)/\log 3)$, using binary entropy in bits,
and $B=223+(g-d)(H+1)$. Then
$$
 \begin{aligned}
 E&\le2^{223}X u^{-d},\\
 E&\le2^B X u^{-g},\\
 E&\le2^{222}X u^{-g} \qquad (u\ge2^{H+1}).
 \end{aligned}                                                     \tag{2}
$$

**(a)** Assume the prime estimates of Broadbent, Kadiri,
Lumley, Ng, and Wilk in
[[theory/models_computation/tao_power_rate/L16030_effective_prefix_count/_index|L16030 (a)]].
Take $H=47\cdot10^9$ and $L=45/37$.

| $r$ | $g$ | $\lceil B\rceil$ |
| ---: | ---: | ---: |
| $1000$ | $0.0512114$ | $77727482$ |
| $2000$ | $0.05146938$ | $78426186$ |
| $4000$ | $0.05159863$ | $78776895$ |
| $10000$ | $0.05167627$ | $78988074$ |
| $10^7$ | $0.051728$ | $79128295$ |
| $1000$ | $0.0512$ | $77191682$ |
| $10000$ | $0.0516$ | $75403384$ |

**(b)** Instead assume for some real $Y\ge10^{13}$ that
$\operatorname{rad}(abc)>c^{1-10^{-6}}$ for all coprime positive
integers $a,b$ with $c=a+b$ and $\ln c\ge Y$, where
$\operatorname{rad}$ multiplies the distinct prime factors.
Take $H=\lceil3Y\rceil$, $L=3/2$, and
$$
             (r,g)=(158,0.05367126)\quad\text{or}\quad
                   (10^7,0.0579932).
$$
In these rows $B<223+(H+1)/125$.

## What it says

The estimate depends on the size of the floor relative to
the offset and permits $3\mid q$. Near $m=X$, (1) shortens
the time required. For $u$ below $2^{H+1}$ the first estimate
in (2) avoids the large factor $2^B$. Above that threshold,
the bound with $2^{222}$ uses the full prefix test.

## What it does not give

The bound can exceed the total number of starts. It gives
no individual guarantee of descent. The radical hypothesis
is separate from the prime estimates and no threshold $Y$
is proved here.

## What was on file and what is new

The ledger and related theory and research pages were searched
for explicit deadlines, signed offsets, and powers for missing
a floor. The comparison is internal.
[[theory/models_computation/tao_power_rate/L15379_count_errors_with_an_explicit_deadline/_index|L15379]]
gives explicit constants and saving $0.048$ for a scale test
at $256$ steps per bit.
[[theory/models_computation/tao_power_rate/L15323_maximal_visit_sums_for_every_offset/_index|L15323]]
uses an ineffective constant to count starts missing the floor
forever when $3\nmid q$. Here the longer prefix test gives
effective constants at a finite deadline. Each saving $g$
exceeds $0.050045$, an upper bound for the limiting saving
from a single block.

## Standing

Proved at tier 0. The working text proposed a finite deadline
using a prefix test. A separate GPT-6 reader examined the
working argument independently of its writer and the card author.
The card author (GPT-6) derived the application at the shorter
deadline and computed all factors, using the progression and
record estimates at their stated scope. No independent
verification record is filed for this card.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
This focused reading confers no tier.

**Dependency roles.** [[theory/models_computation/tao_power_rate/L16028_finite_deadlines_uniform_in_the_offset/_index|L16028]]
transfers each prefix count to signed starts by testing one
fewer bit of scale. Only its record and single-block estimates
are used, with tilt $1/r$.
[[theory/models_computation/tao_power_rate/L16030_effective_prefix_count/_index|L16030]]
supplies the stronger prefix counts in both parts. Through
part (a) it imports
[[../library/broadbent_kadiri_lumley_ng_wilk_2021_explicit_bounds_theta/theorem_1_table_14|Theorem 1 and Table 14 at $\ln X_0=20$]]
and [[../library/broadbent_kadiri_lumley_ng_wilk_2021_explicit_bounds_theta/corollary_2_1|Corollary 2.1]]
for the lower and upper bounds on the Chebyshev function.
The library records the claims as checked on arXiv:2002.11068v2
without verification of their proofs. Part (b) uses only the
radical hypothesis in place of the prime input. Neither part
uses a Subspace Theorem estimate.

## How to verify

Read the [proof](_proof.md), checking the one-bit shortening
and the transition at $u=2^{H+1}$. Run the
[[theory/models_computation/tao_power_rate/L16031_effective_deadline/evidence/_index|constant and signed progression checks]]
and the separate finite certificates of L16030.

## Roadmap

Both implications are proved with the stated inputs.
