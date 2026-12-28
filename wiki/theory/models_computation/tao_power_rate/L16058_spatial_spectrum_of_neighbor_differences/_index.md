---
name: theory/models_computation/tao_power_rate/L16058_spatial_spectrum_of_neighbor_differences
desc: |
  The fair shift measure has full support and no atoms,
  yet gives full mass to a set of Hausdorff dimension zero.
  It controls spatial spectra of late length differences.
  An input bit flip preserves positive correlation for
  neighboring differences of Boolean marks.
tags: []
sources: []
id: L16058
statement: |
  Use T(2z)=z, T(2z+1)=3z+2, binary logs, J_n the odd count
  before n, e(t)=exp(2 pi sqrt(-1) t), a=(log 3)/2, gamma=1-a.
  With common fair low bits v put L(k)=lim_n E abs(J_n(v+k)-J_n(v)).
  The finite positive circle measure nu with Fourier coefficients
  (L(k-1)+L(k+1)-2L(k))/2 has, on any arc I of length 0<w<1/2
  at distance d from zero, mass between absolute positive multiples
  of w^2(w+d)^2/log^2(2/w) and 1/sqrt(log(2/w)), respectively.
  It is carried by the dimension-zero set of t with ||2^u t||<=2^(-l u)
  infinitely often in integer u for every positive integer l, using
  circle distance to zero. Fix alpha>0, M=ceil(2^(alpha u)), or
  alpha=0 and M any fixed positive integer. Set s=(a+alpha)/gamma.
  For every nonnegative g in L^1(nu), as u grows the lower limit of
  integral g abs(sum_(0<=h<M) p_h e(2^u h t))^2 dnu is at least
  (2/pi) arctan(1/sqrt s) integral g dnu for any probability weights
  p_h varying with u. The lower limit of the minimum over those h of
  integral g cos(2 pi 2^u h t) dnu is at least
  erfc(sqrt(s/pi)) integral g dnu.
  Let f be Boolean on positive integers with natural mean in (0,1)
  and f(Tx)=f(x) off a finite set. For integer B growing, x uniform
  on [2^B,2^(B+1)), u growing with u=o(B), Y(x)=f(x+1)-f(x),
  liminf E Y(x)Y(x xor 2^u)/E Y(x)^2 >= erfc(sqrt(a/(pi gamma))).
  For X growing, N=floor((log X)/gamma), I_X the integers in [X,2X),
  R(y)=3y+2^v_2(y), b_i(y)=2+floor(log R^i(y))-floor(log R^(i+1)(y)),
  V_i(x)=b_i(x)-b_i(x+1), U_i(t)=sum_(x in I_X) V_i(x)e(xt), put
  lambda_i=sqrt(N) abs(U_i)^2 dt / #I_X and
  sigma_i=sqrt(N) Re(U_i conjugate(U_(i+2))) dt / #I_X.
  Uniformly for i>=floor((log X)/8) and arcs as above,
  lambda_i(I)+abs(sigma_i)(I)<<N^(-1/16)+1/sqrt(log(2/w)),
  with abs denoting total variation. For i>=floor(log X-sqrt(log X))
  any subsequential weak limit of either measure has total variation
  dominated by 2 nu/sqrt(pi gamma).
  [map: shortcut T and odd-return map R]
status: proved
tier: 0
depends_on: [L14135, L15406, L15410, L15549]
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16058_spatial_spectrum_of_neighbor_differences

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16058_spatial_spectrum_of_neighbor_differences/_proof|_proof]]: Compare count thresholds on common fair bits. Isolate
a row to give mass to every arc and use two branch
identities to exclude atoms. Conditional count means
and family estimates transfer the bounds to differences.

[[theory/models_computation/tao_power_rate/L16058_spatial_spectrum_of_neighbor_differences/evidence/_index|evidence/]]: Enumerate fair prefixes to check the two branch comparisons,
threshold distances, and conditional binomial projections.

***

**The fair neighbor spectrum charges every open arc, has no
atoms, and gives full mass to frequencies exceptionally close
to dyadic rationals at infinitely many scales.**

## Statement

Use binary logs, $a=(\log 3)/2$, $\gamma=1-a$,
$T(2z)=z$, $T(2z+1)=3z+2$, and $J_n$ the odd count before
date $n$. Write $e(t)=\exp(2\pi\mathrm i t)$ and $\|t\|$
for distance to zero on the circle $\mathbb R/\mathbb Z$.
Take common independent fair low bits of $v$, using any
sufficiently large positive lift at a finite horizon. For
$k\in\mathbb Z$ put
$$
 L(k)=\lim_n\mathbb E|J_n(v+k)-J_n(v)|,\qquad
 \widehat\nu(k)=\tfrac12\big(L(k-1)+L(k+1)-2L(k)\big).
$$
These coefficients specify a finite positive measure $\nu$.
For every arc $I$ of length $0<w<1/2$ at distance $d$
from zero, with absolute constants,
$$
 \frac{w^2(w+d)^2}{\log^2(2/w)}\ll \nu(I)
            \ll\frac1{\sqrt{\log(2/w)}}.                    \tag{1}
$$
It is carried by the set of Hausdorff dimension zero
$$
 \mathcal D=\bigcap_{\ell\ge1}
 \{t:\|2^u t\|\le2^{-\ell u}\text{ for infinitely many }u\},
$$
where $\ell,u$ are positive integers.

### Translations and flips

Fix $\alpha>0$ and $M=\lceil2^{\alpha u}\rceil$, or
$\alpha=0$ and any fixed integer $M\ge1$. Let
$s=(a+\alpha)/\gamma$. For any probability weights $p_h$
on $0\le h<M$ varying with $u$, and every nonnegative
$g\in L^1(\nu)$,
$$
 \begin{aligned}
 \liminf_{u\to\infty}\int g(t)
    \left|\sum_h p_h e(2^u h t)\right|^2\,d\nu(t)
 &\ge \frac2\pi\arctan(1/\sqrt s)\int g\,d\nu,\\
 \liminf_{u\to\infty}\min_{0\le h<M}
    \int g(t)\cos(2\pi 2^u h t)\,d\nu(t)
 &\ge \operatorname{erfc}(\sqrt{s/\pi})\int g\,d\nu .
 \end{aligned}                                             \tag{2}
$$
Here $\operatorname{erfc}(y)=2\pi^{-1/2}\int_y^\infty
\exp(-z^2)\,dz$.

For a Boolean $f$ on positive integers with natural mean
in $(0,1)$ and $f(Tx)=f(x)$ outside a fixed finite set,
put $Y(x)=f(x+1)-f(x)$. For integer $B\to\infty$ sample
an integer $x$ uniformly on $[2^B,2^{B+1})$. Flip its
bit $u$ counting from zero at the low end to get $x'$.
For $u\to\infty$ with $u=o(B)$,
$$
 \liminf_{B\to\infty}\frac{\mathbb E Y(x)Y(x')}
                             {\mathbb E Y(x)^2}
 \ge\operatorname{erfc}\left(\sqrt{\frac{a}{\pi\gamma}}\right).
                                                               \tag{3}
$$
The new pair starts at $x',x'+1$.

### Spectra on integer intervals

Take $X\to\infty$, $B=\log X$, $N=\lfloor B/\gamma\rfloor$,
$I_X=[X,2X)\cap\mathbb Z$, $m=\#I_X$. Write
$$
 \begin{aligned}
 R(y)&=3y+2^{v_2(y)},&
 b_i(y)&=2+\lfloor\log R^i(y)\rfloor-\lfloor\log R^{i+1}(y)\rfloor,\\
 V_i(x)&=b_i(x)-b_i(x+1),&
 U_i(t)&=\sum_{x\in I_X}V_i(x)e(xt).
 \end{aligned}
$$
With $dt$ normalized circle length define
$$
 d\lambda_i=\frac{\sqrt N}m|U_i|^2\,dt,\qquad
 d\sigma_i=\frac{\sqrt N}m\operatorname{Re}(U_i\overline{U_{i+2}})\,dt .
$$
Uniformly for integer $i\ge\lfloor B/8\rfloor$ and all
arcs in (1),
$$
 \lambda_i(I)+|\sigma_i|(I)\ll
 N^{-1/16}+\frac1{\sqrt{\log(2/w)}}.                         \tag{4}
$$
Here $|\sigma_i|$ is total variation. For
$i\ge\lfloor B-\sqrt B\rfloor$ every subsequential weak
limit of either measure has total variation dominated
by $2\nu/\sqrt{\pi\gamma}$.

## What it says

The signed mass is $\sqrt N\,\mathbb E V_i(x)V_{i+2}(x)$
for uniform $x\in I_X$. At $i=N-3$, vanishing of this mass
would follow, for any one fixed $\alpha>0$, from
$$
 \liminf_{u\to\infty}\limsup_{X\to\infty}
 \sqrt N\,\mathbb E\left|M^{-1}\sum_{h=0}^{M-1}
                V_i(x+2^u h)\right|^2=0.                     \tag{5}
$$
The proof uses the first bound in (2) on densities of
weak limits. The same domination concentrates those limits
on $\mathcal D$, although each finite measure has a density
with respect to circle length. For (3), retaining all
bits except $u$ and taking the conditional expectation
preserves at least half of one plus the stated correlation
bound in limiting squared norm ratio, by averaging the
two orientations.

## What it does not give

The results do not show (5) or evaluate a signed limit.
A set carrying the limiting measure can have zero length
and still be dense. Vanishing on shrinking arcs does not
force the total mass to vanish.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L15457_low_digits_of_the_walsh_sample/ordinary_frequencies|L15457]]
relates translations to a measure on the punctured circle.
Here $\nu$ is its product with $1-\cos(2\pi t)$, constructed
directly on fair bits. The bounds give both its concentration
set and quantitative mass on arbitrary arcs.
[[theory/models_computation/tao_power_rate/L14562_independence_of_affine_sections/_index|L14562]]
gives strict positivity for fixed sections. The lower bound
here controls the loss as the number of translations grows.

**The search behind "new".** The local comparison covers
the ledger, theory on affine sections and Walsh digits,
research pages, and library cards for the punctured circle,
spatial spectra, signed lag, and dyadic approximation.
No outside priority is claimed.

## Standing

Proved, tier 0. Working notes supplied the arc estimates,
conditional projection, and flip argument. The card author
(GPT-6) derived the proof here, using the metric maximum
directly for aligned counts. The inputs below were read
at their stated scope and taken as premises. No independent
verification record is filed.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
bounds the chance of distinct records after a restart.
[[theory/models_computation/tao_power_rate/L15406_growth_of_the_affine_coalescence_metric/_index|L15406]]
gives the affine distance, its increment bound in proof
Section 1, and the uniform maximum on a box.
[[theory/models_computation/tao_power_rate/L15410_oriented_splits_and_lifetimes/_index|L15410]]
supplies the fair fixed-family split and gap law.
Only (3) uses the two-row mark estimate in
[[theory/models_computation/tao_power_rate/L15549_singleton_columns_of_affine_marks/_index|L15549]],
[[theory/models_computation/tao_power_rate/L15549_singleton_columns_of_affine_marks/pairs|Pairs, Section 1]].
No permanent-label comparison is used for (1), (2), or (4).

## How to verify

In the [proof](_proof.md) check the use of two consecutive
branches at odd denominators, the treatment of all other
rows when isolating a coefficient, and the restriction to
surviving families before taking limits. For (4) check
the rate for three records and the degree of the arc test.
The [[theory/models_computation/tao_power_rate/L16058_spatial_spectrum_of_neighbor_differences/evidence/_index|finite checks]]
use threshold strings, conditional binomial means, and
exact congruences.

## Roadmap

The weak-limit test (5) is sufficient for decay at a late
date. Neither its premise nor a matching upper estimate for
the bit-flip correlation follows here.
