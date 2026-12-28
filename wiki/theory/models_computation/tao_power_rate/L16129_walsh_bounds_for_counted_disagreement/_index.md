---
name: theory/models_computation/tao_power_rate/L16129_walsh_bounds_for_counted_disagreement
desc: |
  On a block of low digits the Walsh mass of any bounded
  test supported on counted disagreement avoids small
  Hamming balls, uniformly in all higher digits. For
  neighboring length increments this excludes a part of
  the absolute sum at lag two. It gives no estimate on
  the complementary masks beyond the survival bound.
tags: []
sources: []
id: L16129
statement: |
  Take n>=r>=1, x=2^n+a with 0<=a<2^n uniform, T(2y)=y,
  T(2y+1)=3y+2 and J_r the odd count before step r.
  Let A_r be inequality of (T^r,J_r) on x,x+1. Refresh
  the bits of a in I=[u,v) independently with probability
  p in (0,1/20], using independent fair replacements and
  numbering from zero lowest, 0<=u<v<=r. With A'_r for the
  refreshed input, Pr(A_r and A'_r) is at most an absolute
  constant times r^(-1/2) ((1+u)/v)^(sqrt(p)/(2 pi)).
  For any real F(a) supported on A_r with abs(F)<=1, write
  Fhat(D)=E F(a)(-1)^(sum of bits in D). Let L=ln(v/(1+u)).
  For each mask S in I and integer k>=0 let M be all masks D
  on the n bits for which the symmetric difference of D
  intersect I and S has size at most k. The sum over M of
  Fhat(D)^2 is O(r^(-1/2) exp(-L^2/(32 pi^2 (k+L)))),
  with exponent zero at L=0 and an absolute constant.
  Put R(y)=3y+2^v_2(y), L_i(y)=floor(log_2 R^i(y)),
  b_i=2+L_i-L_(i+1), V_i(a)=b_i(x)-b_i(x+1).
  For r=floor(n/8), N=floor(n/(1-(log_2 3)/2)), L growing
  to infinity and k=o(L^2), the sum over r<=i<=N-3 and
  D in M of abs(Vhat_i(D) Vhat_(i+2)(D)) is o(sqrt N).
  [map: shortcut T and odd-return map R]
status: proved
tier: 0
depends_on: [L14135, L15406]
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16129_walsh_bounds_for_counted_disagreement

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16129_walsh_bounds_for_counted_disagreement/_proof|_proof]]: Couple the gaps with partly shared bits. A power on a
wedge gives negative drift away from ties. Sum the
remaining drift using the expected departures from zero
and apply Walsh orthogonality.

[[theory/models_computation/tao_power_rate/L16129_walsh_bounds_for_counted_disagreement/evidence/_index|evidence/]]: Compare direct refresh by flips and weighted Walsh
coefficients on every low block and pattern. Check
the support of neighboring length increments.

***

**Any bounded observation that vanishes after counted agreement
has little squared Walsh mass close to a prescribed pattern
on a sufficiently long block of low bits.**

## Statement

Take integers $1\le r\le n$, $x=2^n+a$ with $a$ uniform
on the integers in $[0,2^n)$. For $T(2y)=y$, $T(2y+1)=3y+2$,
write $J_t$ for the count of odd inputs before date $t$.
Let $A_t$ be the event that $(T^t,J_t)$ differs on $x,x+1$.
Bits are numbered from zero at the low end. Fix integers
$0\le u<v\le r$ and write $I=[u,v)$ for this set of indices.

In $I$ replace each bit of $a$ independently with probability
$p\in(0,1/20]$ by a fresh fair bit. Use the resulting input
in both positions of a new neighboring pair, adding one
for the second position. For its event $A'_r$,
$$
 \Pr(A_r\cap A'_r)\ll
 \frac1{\sqrt r}\left(\frac{1+u}{v}\right)^{\sqrt p/(2\pi)}.       \tag{1}
$$

For real $|F(a)|\le\mathbf1_{A_r}$ and sets $D$ of bit indices put
$$
 \chi_D(a)=(-1)^{\sum_{j\in D}a_j},\qquad
 \widehat F(D)=\mathbb E\,F(a)\chi_D(a).
$$
Take any $S\subseteq I$ and integer $k\ge0$, and set
$$
 \mathcal M=\{D: |(D\cap I)\triangle S|\le k\},\qquad
 L=\ln\frac{v}{1+u}.
$$
With the exponent interpreted as zero for $L=0$,
$$
 \sum_{D\in\mathcal M}|\widehat F(D)|^2
 \ll r^{-1/2}\exp\left(-\frac{L^2}{32\pi^2(k+L)}\right).           \tag{2}
$$
Both constants are absolute. There is no condition on the bits
of $D$ outside the block.

In particular let $v_2$ denote the exponent of two, and put
$$
 R(y)=3y+2^{v_2(y)},\quad L_i(y)=\lfloor\log_2 R^i(y)\rfloor,
 \quad b_i=2+L_i-L_{i+1},\quad V_i(a)=b_i(x)-b_i(x+1).
$$
Set $r=\lfloor n/8\rfloor$ and
$N=\lfloor n/(1-(\log_2 3)/2)\rfloor$. If $L\to\infty$
and $k=o(L^2)$ as $n\to\infty$, then
$$
 \sum_{i=r}^{N-3}\ \sum_{D\in\mathcal M}
       |\widehat V_i(D)\widehat V_{i+2}(D)|=o(\sqrt N).            \tag{3}
$$

## What it says

On the whole low block $[0,r)$ one may take any Hamming
radius $o((\ln n)^2)$. Both the empty pattern and the full
pattern qualify. Parseval expresses the signed lag product
as a sum over masks. This estimate takes absolute values
before summing over the indicated masks or the dates.

## What it does not give

The remaining masks may still contribute at order $\sqrt N$.
The result supplies no estimate of smaller order for the whole
lag sum and makes no assumption on eventual visitation.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L15457_low_digits_of_the_walsh_sample/_index|L15457]]
identifies low patterns for invariant marks with positive
variance. Here support alone suffices, the pattern and radius
can move, and the test may use every digit of the input.

**The search behind "new".** The local comparison covered
the claim ledger, theory, research, and library pages for
Walsh masks, Hamming balls, and noise stability, together
with the low-digit and affine pair results. It involved no
external literature search or outside priority assessment.

## Standing

GPT-6 derived this argument from a working proof of the
low-mask bound, including the behavior at tied counts and
the dependence on the refresh probability. The inputs below
are used at their stated scope. No independent verification
record is filed.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.** [[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
bounds survival from any integral intercept.
[[theory/models_computation/tao_power_rate/L15406_growth_of_the_affine_coalescence_metric/_index|L15406]],
proof Section 1, bounds the drift of the normalized intercept
and the expected number of departures from a count tie.
Only the fair integer case is used.

## How to verify

In the [proof](_proof.md) check the sign of each second
derivative, the uniformity as $p$ decreases, and the summation
of the drift at ties. The
[[theory/models_computation/tao_power_rate/L16129_walsh_bounds_for_counted_disagreement/evidence/_index|finite checks]]
compare refresh by enumeration with the weighted Walsh sum.

## Roadmap

For a bound on the whole lag sum one still needs control
away from these balls.
