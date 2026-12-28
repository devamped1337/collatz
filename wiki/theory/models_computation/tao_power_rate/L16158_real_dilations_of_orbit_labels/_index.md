---
name: theory/models_computation/tao_power_rate/L16158_real_dilations_of_orbit_labels
desc: |
  For two starts related by a moving real multiplier,
  rational approximation determines the joint label law.
  Positive correlation forces proximity to a power of
  two times a power of three, with sharp spacing bounds.
tags: []
sources:
  - "Evertse and Ferretti, A further improvement of the Quantitative Subspace Theorem (2013), equation (1.1)"
id: L16158
statement: |
  Assume the rational Subspace Theorem at infinity, two and
  three. On positive integers take T(2n)=n, T(2n+1)=3n+2.
  Label by first hit of a fixed finite set, time zero included,
  or by tagged meeting component on avoidance. Let mu be its
  natural law. Use binary logs, X=2^B, B real tending to
  infinity, theta=log 3, gamma=1-theta/2. Take x=floor(XU),
  y=floor(rXU) with U uniform in [1,2), or y=floor(rx) with
  this x or x uniform on octave integers. For q=2^a 3^b with
  a,b integers let s be -log|r-q|/B clipped to [0,1], one at
  equality. Let P(s,t)=E erfc(sqrt(gamma/s) times
  |gamma t+sqrt((1-s)/(2 gamma)) G|) for G standard normal,
  P(0,t)=0. Put C_B(r)=sup_(a,b) P(s,b/sqrt B). Uniformly
  on any compact positive interval of r, the ordered label
  law is C_B(r) diag(mu)+(1-C_B(r)) mu x mu + o(1) in total
  variation. For any fixed bounded real mark invariant off
  the finite set with positive natural variance, the covariance
  divided by that variance is C_B(r)+o(1). Tending to one is
  equivalent to |r-q|<=X^(-1+o(1)), |b|=o(sqrt B) for some
  moving q. Fixed rationals outside 2^Z 3^Z and fixed irrationals
  of finite irrationality exponent give product labels. Every
  irrational has liminf zero for the normalized covariance, and
  some have limsup one. For 0<p<=1 write sigma=sin^2(pi p/2).
  For p<1 the set at or above p in any nondegenerate such
  interval has length X^(-sigma+o(1)). Positive limsup occurs on a set
  of Hausdorff dimension zero. For 0<p<=1 in [c,C], 0<c<C<2c,
  and spacing >=X^(-sigma+delta), 0<delta<sigma fixed, points
  at or above p-o(1) uniformly number O(sqrt B), and every
  nonzero coefficient vector of integers in [-2,2] gives a
  linear combination of magnitude >=2^(-O(sqrt B)). Among N
  terms of a progression there with that spacing at most
  2+floor(log_3(N-1)) terms qualify for large B, N>=2.
  For three terms of step X^(-u+o(1)), 0<=u<1, the minimum
  is at most (2/pi) arcsin sqrt u +o(1), sharply.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13806, L14135, L15458]
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16158_real_dilations_of_orbit_labels

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16158_real_dilations_of_orbit_labels/_proof|_proof]]: Locate a rational approximation scale, obtain independent counts
above it by averaging over translations and dilations, then use
common-point comparisons at the remaining height.

[[theory/models_computation/tao_power_rate/L16158_real_dilations_of_orbit_labels/evidence/_index|evidence/]]: Enumerate both signs of the count offset, measure
discrepancy of perturbed rational grids and check
sums and progressions of the approximants.

***

**A moving real multiplier can nearly preserve a mark of
positive variance only within $X^{-1+o(1)}$ of $2^a3^b$
with $b=o(\sqrt{\log X})$. These two conditions suffice.**

## Statement

Assume the finite-place rational Subspace Theorem as below.
Take $T(2n)=n$, $T(2n+1)=3n+2$ on positive integers. Fix a
finite set $F$ of such integers, possibly empty. Label each
start by the first site of $F$ visited, including time zero.
On avoidance use its $T$ component with a separate tag.
Two paths belong to the same component if they meet, possibly
at different dates. Let $\mu$ be the limiting law of this
label on uniform integers through a growing bound.

Use binary logs. Put $\theta=\log 3$, $\gamma=1-\theta/2$
and $X=2^B$ with $B\to\infty$ real. Take a uniform $U$ on
$[1,2)$ and $x=\lfloor XU\rfloor$, $y=\lfloor rXU\rfloor$.
One may also use $y=\lfloor rx\rfloor$ with the same $x$
or with $x$ uniform on the integers of $[X,2X)$.
Allow $r$ to move in any fixed compact subinterval of
$(0,\infty)$.

For $q>0$ set $s_B(r,q)=\min(1,\max(0,-B^{-1}\log|r-q|))$
with value one at equality. For standard normal $G$ define
$$
 \begin{aligned}
 P(s,t)&=\mathbb E\operatorname{erfc}\left(
   \sqrt{\gamma/s}\left|\gamma t+
       \sqrt{(1-s)/(2\gamma)}\,G\right|\right)
                         &&(0<s\le1),\\
 P(0,t)&=0,\qquad
 A(s)=P(s,0)=\frac2\pi\arcsin\sqrt s,\\
 C_B(r)&=\sup_{a,b\in\mathbb Z}P(s_B(r,2^a3^b),b/\sqrt B).
 \end{aligned}
$$
Here $\operatorname{erfc}(z)=(2/\sqrt\pi)\int_z^\infty e^{-t^2}\,dt$.
Uniformly in $r$, the ordered label law is
$$
 C_B(r)\operatorname{diag}(\mu)+(1-C_B(r))\mu\otimes\mu+o(1)
$$
in total variation. The diagonal law uses the same draw twice.

### Consequences for marks

Fix a bounded real mark $f$ with $f(Tx)=f(x)$ for $x\notin F$
and positive natural variance $V$. Write
$\rho_B(r)=\operatorname{Cov}(f(x),f(y))/V$. Then uniformly
$$
 \rho_B(r)=C_B(r)+o(1),\qquad
 \mathbb E|f(x)-f(y)|^2=2V(1-C_B(r))+o(1).
$$
For $0<p\le1$ put $\sigma=\sin^2(\pi p/2)$. If
$\rho_B(r)\ge p-o(1)$ there exist integers $a,b$ with
$$
 |r-2^a3^b|\le X^{-\sigma+o(1)},\qquad |b|=O_p(\sqrt B).
$$
At $p=1$ replace the second bound by $|b|=o(\sqrt B)$,
and the two conditions are then necessary and sufficient.
At $r=1+X^{-u}$ for $0<u<1$ one has $\rho_B(r)\to A(u)$.

For fixed rationals outside $2^{\mathbb Z}3^{\mathbb Z}$
and fixed irrationals of finite irrationality exponent the
labels tend to the product law. Finite exponent means that
for some finite $K$, all rationals of sufficiently large
reduced denominator $q$ have distance at least $q^{-K}$
from the irrational. Every irrational has $\liminf_B\rho_B=0$,
and some have $\limsup_B\rho_B=1$. For $p<1$ the Lebesgue
measure of $\{r:\rho_B(r)\ge p\}$ in any nondegenerate
compact positive interval is $X^{-\sigma+o(1)}$. The set
of fixed positive $r$ with positive limsup has Hausdorff
dimension zero.

### Spacing and progressions

Fix $0<c<C<2c$, $0<p\le1$ and $0<\delta<\sigma$. Consider
any family $S_B\subset[c,C]$ with mutual separation at least
$X^{-\sigma+\delta}$ and $\rho_B\ge p-o(1)$ uniformly.
Then $|S_B|\ll_{p,c,C}\sqrt B$ and for some $D=D(p,c,C)$,
eventually
$$
 \left|\sum_{r\in S_B}m_r r\right|\ge2^{-D\sqrt B}
$$
for all integers $|m_r|\le2$ not all zero. In an arithmetic
progression of $N\ge2$ terms in this interval with positive
step at least $X^{-\sigma+\delta}$, at most
$2+\lfloor\log_3(N-1)\rfloor$ terms meet the uniform
threshold for large $B$. In a three-term progression with
step $X^{-u+o(1)}$, $0\le u<1$, the minimum of the three
values of $\rho_B$ is at most $A(u)+o(1)$. Examples around
one attain this bound.

## What it says

The precision of approximation determines how much of the
logarithmic height remains when the two paths start to
behave like a rational pair. The exponent of three controls
the mismatch of their odd counts at that remaining height.

## What it does not give

The error is absolute. The result does not give a relative
law near perfect correlation, prove the existence of a mark
of positive variance for every choice of $F$, or rule out
cycles or escape.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L15458_counted_agreement_at_two_ages/_index|L15458]]
gives rational comparisons of subexponential height and a
law with a shared binary prefix. The manuscript
`paper/parts/p02_two_starts/decoding_first_visits.tex`
uses `decode_bins` and `decode_restart` for first visits,
with a subsequence for a fixed irrational ratio. Here the
denominator estimates apply to arbitrary moving multipliers.
The resulting law on the entire sequence gives an inverse
criterion and a sharp restriction on progressions.

**The search behind "new".** The comparison covers the local
ledger, theory, research and library indexes for real
dilations, moving multipliers, counted agreement, shifts
and two starts. In particular
[[theory/models_computation/tao_power_rate/L14553_moving_multipliers_and_meeting_lags/_index|L14553]]
treats specific powers and meeting lags, and
[[theory/models_computation/tao_power_rate/L15790_agreement_at_one_date_for_translates/_index|L15790]]
treats translates. No outside priority claim is made.

## Standing

Author-recorded, tier 0. The card author (GPT-6) reconstructed
the argument from a working note on real dilations, deriving
the zero-exponent endpoint by a second moment and using
affine pairs for the unbounded normalized gap. The inputs
below are used at statement level. No independent verification
record is filed.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13806_sharp_threshold_for_defects/_index|L13806]]
gives the natural law.
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
bounds failure of finite comparisons.
[[theory/models_computation/tao_power_rate/L15458_counted_agreement_at_two_ages/_index|L15458]]
gives the
common-point, affine and rational laws at the terminal
height. The manuscript `paper/parts/p02_two_starts/shifts_and_residues.tex`,
“Low frequencies of joint counts” (`prop_low_frequency_mass`),
supplies the Fourier estimate in Section 3 of the proof.

Assume the
[[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|finite-place rational Subspace Theorem]]
used by these inputs. In fixed dimension $d\ge2$, for fixed
$d$ independent rational linear forms at each of $\infty,2,3$
and fixed $\eta>0$, nonzero rational vectors with product of
the normalized local form values at most $H^{-d-\eta}$
lie in finitely many proper rational subspaces. Here divide
each value by the local maximum coordinate norm, with $H$
the product of those norms over all places. The library
checks the statement on journal pages 513–514, equation (1.1).
The result here gives no effective threshold.

## How to verify

In the [proof](_proof.md) check the two denominator margins
in Section 2, the order of resampling and replacement of
counts in Section 3, and the large-gap case in Section 4.
The [[theory/models_computation/tao_power_rate/L16158_real_dilations_of_orbit_labels/evidence/_index|finite checks]] test the lifts,
the discrepancy argument and the additive restrictions.

## Roadmap

The absolute profile and spacing bounds are obtained under
the stated input. The behavior of any smaller residual
correlation is left open.
