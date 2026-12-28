---
name: theory/g0_cycles/L16008_cycle_polynomial_escape
desc: |
  At fixed gcd of the counts, a long simple positive cycle
  requires high noncyclotomic degree or large spread. For
  summable infinite words, interior controls admit free bits
  while escape requires a positive integer at the maximum.
tags: []
sources: []
id: L16008
statement: |
  Use positive integer gaps g_i, A_j=sum_(i<j)g_i, lg=log_2.
  (a) For p>=1 gaps at an odd marking let S=A_p, D=2^S-3^p,
  f(Z)=sum_(j<p) 3^(p-1-j)Z^A_j, d=gcd(p,S), P=p/d, U=S/d,
  E_j=P A_j-U j, B=sum_(j<p) Z^(E_j-min E), W=deg B.
  M(f)=3^(p-1) and every root has modulus above one.
  Write B=R prod Phi_m^a_m removing all cyclotomic factors
  with multiplicities, r=deg R, b=max(1,lg p). For uP+vU=1
  in integers let t=2^u 3^v, D1=2^U-3^P. Gcds clear powers
  of 2 and 3. Sum a_m lg gcd(D1,Phi_m(t)) <= C(W), where
  C(0)=0, C(L)=48(lg 6)L^(3/4)b^(1/4)(1+lg(2L^2)) for L>=1.
  If p<=S<=2p, every integer 2<=H<P gives
  lg gcd(D1,f(2)) <= C(W)+r(1+2H)+Pb/H.
  On simple positive integer cycles with fixed d as p grows,
  either r >>_d p/lg p or lg(max odd/min odd)
  >>_d p^(1/3)/(lg p)^(5/3). For d=1, p<=S<=2p and
  r=o(p/lg p), W=o(p^(4/3)/(lg p)^(5/3)), lg gcd(D,f(2))=o(p).
  (b) On infinite schedules use w_i=2^A_i/3^(i+1) and
  X(e)=-sum w_i e_i in Z_2 for bits e_i. There is a positive integer
  orbit escaping iff some schedule has V=sum w_i finite in the
  reals and X(1,1,...) a positive ordinary integer.
  For every summable schedule and 0<z<V the controls
  with sum w_i e_i=z allow arbitrary bits at m+3j, j>=0,
  for every sufficiently large m, also m=0 at z=V/2.
  Their X image has positive logarithmic capacity and
  Hausdorff dimension >=1/(3 lg 3). At z=V only all ones
  works. If x=X(1,1,...) is a positive integer, X(e)=a/b'
  distinct from x in lowest terms, b'>0, H'=abs(a-b'x),
  l=lg 3, gamma=ln 3/ln l, then
  V-sum w_i e_i >= (H')^(-lg(3/2))/3 times the larger of 1
  and (((l-1)(10+lg H'))/(l(10+lg(x+1))))^gamma.
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-27T06:35:07Z
updated: 2026-12-27T06:38:41Z
---

# theory/g0_cycles/L16008_cycle_polynomial_escape

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L16008_cycle_polynomial_escape/_proof|_proof]]: Bound cancellation by pairing powers of two and three and
integrating near roots of unity. On an open path use the
same weights to locate the only possible escaping integer.

[[theory/g0_cycles/L16008_cycle_polynomial_escape/evidence/_index|evidence/]]: Check the power gap, cancellation in marked words, edited and
rational paths, two-place potentials and free digit schedules.

***

**The same weights bound the cancellation needed for a cycle
and locate a unique possible escaping start on each summable
schedule of odd returns.**

## Statement

Use $T(2x)=x$, $T(2x+1)=3x+2$ on positive integers.
Let $g_i\ge1$ count shortcut steps from odd site to odd site,
$A_j=\sum_{i<j}g_i$, and $\lg=\log_2$. We also consider arbitrary
lists of positive integer gaps without assuming realizability.

### Finite schedules

For $p\ge1$ gaps put $S=A_p$, $D=2^S-3^p$ and
$$
 f(Z)=\sum_{j<p}3^{p-1-j} Z^{A_j},\quad
 d=\gcd(p,S),\quad (P,U)=(p/d,S/d).
$$
At an odd marking $f$ has Mahler measure $3^{p-1}$ and all
roots outside the closed unit disk. This includes $f=1$ for
$p=1$. The marked rational return is $f(2)/D$. To bound its
cancellation put
$$
 E_j=PA_j-Uj,\quad B=\sum_{j<p} Z^{E_j-\min_{i<p}E_i}
 =R\prod_m\Phi_m^{a_m},\qquad W=\deg B,\quad r=\deg R,
$$
removing all roots of unity from $R$. Take $uP+vU=1$ in
integers, $t=2^u3^v$, $D_1=2^U-3^P$, $b=\max(1,\lg p)$.
Denominators in the following gcds are units modulo $D_1$.
With $C(0)=0$ and $C(L)=48(\lg6)L^{3/4}b^{1/4}(1+\lg(2L^2))$
for $L\ge1$, we have
$$
 \sum_m a_m\lg\gcd(D_1,\Phi_m(t))\le C(W).
$$
If $p\le S\le2p$, for every integer $2\le H<P$,
$$
 \lg\gcd(D_1,f(2))\le C(W)+r(1+2H)+Pb/H .
$$
For fixed $d$ and large $p$ on a simple positive integer cycle,
either $r\gg_d p/\lg p$ or the binary log of the ratio of largest
to smallest odd site is $\gg_d p^{1/3}/(\lg p)^{5/3}$.
For coprime totals with $p\le S\le2p$, if $r=o(p/\lg p)$ and
$W=o(p^{4/3}/(\lg p)^{5/3})$, then $\lg\gcd(D,f(2))=o(p)$.
The [proof](_proof.md) gives the finite alternative (6), (7)
and bounds for each homogeneous cyclotomic divisor of $D$.

### Infinite schedules

For bits $\epsilon_i$ set
$$
 w_i=2^{A_i}/3^{i+1},\qquad
 X(\epsilon)=-\sum_i w_i\epsilon_i\ \text{in }\mathbb Z_2.
$$
There exists a positive integer orbit tending to infinity exactly
when some schedule has $V=\sum_i w_i<\infty$ in the reals and
$x=X(\mathbf1)$ a positive ordinary integer on that same schedule.
The proof denotes the infinite sum by $U$ after the finite bounds.

For any summable schedule write $s(\epsilon)=\sum_i w_i\epsilon_i$
in the reals. Every $0<z<V$ permits arbitrary bits at all
$m+3j$, $j\ge0$, for each sufficiently large $m$ while keeping
$s=z$. At $z=V/2$ one may take $m=0$. The binary image of each
interior fiber has Hausdorff dimension at least $1/(3\lg3)$ and
positive logarithmic capacity. Only $\mathbf1$ attains $V$.
If $x$ is a positive integer and $X(\epsilon)=a/b'\ne x$ is
rational in lowest terms with $b'>0$, set $H'=|a-b'x|$,
$\lambda=\lg3$, and $\gamma=\ln3/\ln\lambda$. Then
$$
 V-s(\epsilon)\ge\frac{(H')^{-\lg(3/2)}}3
 \max\left\{1,\left(\frac{(\lambda-1)(10+\lg H')}
 {\lambda(10+\lg(x+1))}\right)^\gamma\right\}.
$$

## What it says

Cancellation by roots of unity costs at most a sublinear
number of bits in the indicated width range. This counts
repeated roots, including those of small order. The residual
degree measures the part still capable of large cancellation.
On open paths the binary representation of an initial value
and the ternary representation of a terminal value read the
same weighted digits from opposite ends.

## What it does not give

A single factor can have large degree. The disjunction allows
large excursions. Free positions concern auxiliary controls
with fixed gaps. They grant no choices at the maximum, and the
separation bound excludes that very point. Finite capacity
uses the real convex hull and truncated local disk kernels.
None of these tests rules out a positive integer maximizer.

## What was on file and what is new

The twisted evaluation in
[[theory/g0_cycles/literal_compensation/L10607_full_d_twisted_carry/_index|L10607]]
keeps the common divisor of the totals.
[[theory/g0_cycles/literal_compensation/L10616_path_polynomial_admission/_index|L10616]]
uses the coprime path polynomial to transfer divisibility.
[[theory/g0_cycles/shifted_gcd/L11932_polynomial_numerical_cancellation/_index|L11932]]
distinguishes polynomial cancellation from numerical cancellation.
Here we bound the contributions of all cyclotomic multiplicities
together. The fixed support condition of
[[theory/g0_cycles/L15356_gcd_at_fixed_residue_support/_index|L15356]]
and our degree and width conditions are incomparable, as shown
at the end of Section 5 of the proof.

[[theory/g2_divergence/L4835_endpoint_pullback_corrector/_index|L4835]]
already gives convergence of pullbacks on distinct positive
histories. [[theory/g0_cycles/L15502_cycles_and_escaping_components/_index|L15502]]
bounds the aggregate corrections more sharply. The added
conclusions here concern arbitrary summable schedules, interior
completion, and separation from a possible positive maximizer.

## Standing

Proved at tier 0. No independent verification is filed.
The statement and proof derive from joint work using GPT-6.3 Astra.
Separate readers using the same model examined the polynomial
and control arguments independently of the writers and the card
author. The full derivation is given here, including the slope
restriction, the cyclic width bound, and finite power separation.

**Dependency roles.** All estimates are proved directly. The
links above compare scope and supply no premises.

## How to verify

Read the [proof](_proof.md), especially the disjoint arcs in
(3), the irreducible binomial in (5), and the first omitted bit
in the final separation argument. From the repository root run

```sh
uv run --no-sync python wiki/theory/g0_cycles/L16008_cycle_polynomial_escape/evidence/main.py
```

The [evidence page](evidence/_index.md) gives the finite ranges.

## Roadmap

Both [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]]
on extra cycles and [[theory/spine_potential/L529_no_divergent_orbit/_index|L529]]
on escape remain open. The cycle bound leaves the large residual
degree and large spread cases. The escape criterion leaves the
integer incidence at the unique maximizing control.
