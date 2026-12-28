---
name: theory/models_computation/tao_power_rate/L15459_fractional_bits_and_counted_agreement
desc: |
  Integer rounding and real rounding give the same leading
  disagreement probability exactly under full convergence.
  If there is a miss, the answers agree precisely when
  the number of fractional bits grows faster than the
  square root of the count offset. The unscaled count
  average has a second threshold at s^2/(2k) near
  ln k minus twice ln ln k.
tags: []
sources: []
id: L15459
statement: |
  Use T(2x)=x, T(2x+1)=3x+2, J_t the pre-t odd count, and
  parity at two on rationals of odd denominator. Let k>=1,
  0<=s<=2k be integers, q=3^k, n=2k-s, gamma=1-log_2(3)/2.
  For real b>=1 take x uniform on integers in [2^b,2^(b+1)),
  a independent uniform on integers in [0,2^s), and
  y=floor(4^k(x+a/2^s)/q). Let P_s be the probability no
  integer t>=0 gives T^t x=T^(t+2k)y and J_(t+2k)(y)=J_t(x)+k.
  P_R uses x=floor X,y=floor(4^k X/q) at one real uniform X
  in that interval. Write D=mean_(0<=j<q) J_n(floor(2^n j/q))-n/2.
  Uniformly in s as k tends to infinity with k=o(b),
  P_R~(2/pi)sqrt(gamma k/b), P_s/P_R=1+sqrt(pi/k)D+o(1).
  Under the finite-place rational Subspace Theorem each expected
  squared difference of a fixed bounded real mark with finitely
  many T defects and positive natural variance V is asymptotic
  to 2V times the respective probability. At fixed k,s the limits
  C_s,C_R of the probabilities times sqrt(pi b/(4 gamma)) exist
  as b tends to infinity and C_s-C_R=D+O(1) uniformly in k,s.
  With j uniform on integers in [0,q) independently of a, put
  J=J_(2k)(floor(4^k(j+a/2^s)/q)), Y~Bin(2k,1/2).
  E(J-k)=D, E[(J-k)^2]=O(k), sum_(0<=i<k)|Pr(J<=i)-Pr(Y<=i)|
  =O(k^(-1/2)), E|J-k|-E|Y-k|=D+O(k^(-1/2)).
  From uniform odd numerator in (0,2q) over q take date H_k
  and site Z_k at the odd input with k earlier odd departures.
  The measures Pr(Z_k=z), E[(H_k-2k)1_(Z_k=z)] tend in first
  norm to nu,eta on positive odd z with nu(z) comparable to z^(-2).
  Let R be the positive part of n minus a sum of k independent
  gaps of mass 2^(-g) on g>=1, p=Pr(R>0), delta_t(z)=J_t(z)-t/2,
  b_z=Pr(R>0 and T^(R-1)z odd), M=sum_z nu(z) E delta_R(z).
  Uniformly in s, D=M-sum_z(nu(z)+eta(z)) b_z+O(k^(-1/2)).
  Let tau(z) be the first time in {1,2}, infinity for a miss,
  A(u)=sum_(z>=1) min(tau(z),u)/z^2, rho=1+k/(sqrt k+s).
  For absolute c,C>0, c p A(rho)-C(p+k^(-1/2))<=D
  <=C p A(rho)+C(p+k^(-1/2)). If A(infinity) is finite then
  D=p(sum_z nu(z) bardelta(z)-(1+sum_z eta(z))/2)+o(1)
  uniformly, where bardelta is the mean of the two eventual
  values of delta. Otherwise D tends to +infinity at s=0.
  If every positive integer reaches one then P_s/P_R tends
  to one uniformly. If m is the least miss, this holds along
  a sequence exactly when s/sqrt k tends to infinity. For
  s/sqrt k tending to finite u the liminf is at least
  1+sqrt(pi)(1/log_2(3+1/m)-1/2)nu{miss} E(-u-sqrt(2)G)_+
  with G standard normal. All ratio assertions take k to
  infinity with k=o(b). For k>=2 set w=s^2/(2k)-ln k+2 ln ln k.
  When w stays bounded, D tends to zero exactly under full
  convergence. For w tending to +infinity D always tends to
  zero. Given a least miss m, D tends to zero iff w tends to
  +infinity and D tends to +infinity iff w tends to -infinity.
  For w tending to a finite lambda in this case, the liminf
  and limsup of D lie in the interval [1/log_2(3+1/m)-1/2,1/2]
  times nu{miss} exp(-lambda/2)/sqrt(pi). [map: shortcut T]
status: proved
tier: 0
depends_on: [L13786, L13810, L14401]
created: 2026-12-26T08:42:41Z
updated: 2026-12-26T08:42:41Z
---

# theory/models_computation/tao_power_rate/L15459_fractional_bits_and_counted_agreement

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15459_fractional_bits_and_counted_agreement/_proof|_proof]]: The fractional bits supply an independent suffix. Match
the signed prefix to positive odd grids with its initial
delay retained. Expand the mean excess by translations of
a gap sum, then apply the relative agreement estimate on
the range of gaps it covers.

[[theory/models_computation/tao_power_rate/L15459_fractional_bits_and_counted_agreement/evidence/_index|evidence/]]: Compare direct counts with the signed rational grid and the
independent suffix. Check odd return inversion, the ternary
period, and the fair excess by exact integer arithmetic.

***

**A single average over $3^k$ starts measures the effect
of rounding before multiplication by $(4/3)^k$. If any
positive integer misses one, the effect persists at every
fixed multiple of $\sqrt k$ fractional bits.**

## Statement

Use $T(2x)=x$, $T(2x+1)=3x+2$ and write $J_t(z)$ for the
number of odd inputs among $z,\ldots,T^{t-1}z$. Include
$T(0)=0$ and read parity at two for rationals of odd
denominator. For integers $k\ge1$, $0\le s\le2k$ put
$$
 q=3^k,\quad n=2k-s,\quad \gamma=1-\tfrac12\log_2 3,\qquad
 D=D_{k,s}=\frac1q\sum_{j=0}^{q-1}
      J_n\!\left(\left\lfloor 2^n j/q\right\rfloor\right)-n/2 .
$$

### The two roundings

For real $b\ge1$ choose $x$ uniformly on the integers
in $[2^b,2^{b+1})$. Independently choose $a$ uniformly
on the integers in $[0,2^s)$ and set
$$
             y_s=\left\lfloor (4/3)^k(x+2^{-s}a)\right\rfloor .
$$
Let $P_s$ be the probability that there is **no** integer
$t\ge0$ satisfying both
$$
 T^t x=T^{t+2k}y_s,\qquad J_{t+2k}(y_s)=J_t(x)+k .
$$
Thus $P_0$ uses integer rounding. For $P_R$ use instead
$(\lfloor X\rfloor,\lfloor(4/3)^k X\rfloor)$ for one
real uniform $X$ on the same interval. This agrees with
$s=2k$ up to endpoint cost $O(2^{-b})$, exactly for
integral $b$. More fractional bits have no further effect.

As $k\to\infty$ with $k=o(b)$, uniformly in $s$,
$$
 P_R\sim\frac{2}{\pi}\sqrt{\frac{\gamma k}{b}},\qquad
 \frac{P_s}{P_R}=1+\sqrt{\frac{\pi}{k}}\,D+o(1).               \tag{1}
$$
Assume the finite-place rational Subspace Theorem for
the following assertion on marks. Let $f$ be a fixed
bounded real function on positive integers with
$f(Tz)\ne f(z)$ at only finitely many $z$, and with
positive natural variance $V$ under uniform initial
segments. The expectation of $(f(x)-f(y_s))^2$ is
asymptotic to $2V P_s$, and the corresponding real
expectation to $2V P_R$.

At fixed $k,s$ the limits
$$
 C_s(k)=\lim_{b\to\infty}\sqrt{\frac{\pi b}{4\gamma}}P_s,
 \qquad C_R(k)=\lim_{b\to\infty}\sqrt{\frac{\pi b}{4\gamma}}P_R
$$
exist and $C_s(k)-C_R(k)=D+O(1)$ uniformly in $k,s$.

If all positive integers reach one, the ratio in (1)
tends to one uniformly. If there is a least miss $m$,
the ratio tends to one along a sequence **if and only if**
$s/\sqrt k\to\infty$. More precisely, for
$s/\sqrt k\to u<\infty$, with $\nu$ defined below and
$G_0$ standard normal,
$$
 \liminf\frac{P_s}{P_R}\ \ge\
  1+\sqrt\pi\left(\frac1{\log_2(3+1/m)}-\frac12\right)
       \nu\{z:z\text{ misses one}\}\,
            \mathbb E(-u-\sqrt2G_0)_+>1 .                      \tag{2}
$$
At $s=0$ the increment is at least
$(1/\log_2(3+1/m)-1/2)\nu(m)$.

### The finite statistic

Take $j$ uniform on the integers in $[0,q)$ independently
of $a$ and put
$$
 J=J_{2k}\!\left(\left\lfloor(4/3)^k(j+2^{-s}a)\right\rfloor\right),
 \qquad Y\sim\operatorname{Bin}(2k,1/2).
$$
Uniformly in $s$,
$$
 \begin{aligned}
 \mathbb E(J-k)&=D,\qquad \mathbb E[(J-k)^2]=O(k),\\
 \sum_{i=0}^{k-1}|\Pr(J\le i)-\Pr(Y\le i)|&=O(k^{-1/2}),\\
 B=\mathbb E|J-k|-k\binom{2k}k4^{-k}&=D+O(k^{-1/2}).
 \end{aligned}                                                  \tag{3}
$$

Start on the positive grid of odd numerators in $(0,2q)$
over $q$, with equal weights. Let $H_k,Z_k$ be the date
and site of the odd input with $k$ earlier odd departures.
On positive odd integers $z$ the following limits exist in
summed absolute mass,
$$
 \nu(z)=\lim_k\Pr(Z_k=z),\qquad
 \eta(z)=\lim_k\mathbb E[(H_k-2k){\bf1}_{Z_k=z}] .
$$
Here $\nu$ is a probability with $\nu(z)\asymp z^{-2}$,
and $\eta$ is signed. Let $H_k^*$ sum $k$ independent
gaps with probabilities $2^{-g}$ at $g=1,2,\ldots$.
Put
$$
 \begin{aligned}
 R&=(n-H_k^*)_+,\qquad p=\Pr(R>0),\qquad
 b_z=\Pr(R>0,\ T^{R-1}z\text{ odd}),\\
 \delta_j(z)&=J_j(z)-j/2,\qquad M=\sum_z\nu(z)\mathbb E\delta_R(z).
 \end{aligned}
$$
The test defining $b_z$ reads the site only for $R>0$.
Sums with $\nu$ or $\eta$ run over positive odd integers.
Uniformly in $s$,
$$
 D=M-\sum_z(\nu(z)+\eta(z))b_z+O(k^{-1/2})
      =M+O(p+k^{-1/2}).                                        \tag{4}
$$

For all positive integers $z$ put
$\tau(z)=\inf\{j\ge0:T^j z\in\{1,2\}\}$, allowing infinity.
For $1\le v\le\infty$ set
$$
  A(v)=\sum_{z\ge1}\frac{\min(\tau(z),v)}{z^2},
             \qquad \rho=1+\frac{k}{\sqrt k+s}.
$$
With absolute constants $c,C>0$,
$$
 c p A(\rho)-C(p+k^{-1/2})\le D
             \le C p A(\rho)+C(p+k^{-1/2}).                    \tag{5}
$$
If $A(\infty)<\infty$, put
$\bar\delta(z)=\delta_{\tau(z)}(z)
 +(2{\bf1}_{T^{\tau(z)}z=1}-1)/4$. Then uniformly in $s$,
$$
 D=p\left(\sum_z\nu(z)\bar\delta(z)
                       -\frac{1+\sum_z\eta(z)}{2}\right)+o(1).
                                                               \tag{6}
$$
If $A(\infty)=\infty$, then $D_{k,0}\to+\infty$.

### The threshold for the unscaled count

Let $k\to\infty$ and put
$$
                w=\frac{s^2}{2k}-\ln k+2\ln\ln k .
$$
For bounded $w$, $D$ tends to zero exactly when all
positive integers reach one. For $w\to+\infty$ it tends
to zero unconditionally. In the presence of a least miss
$m$ one has both equivalences
$$
 D\to0\quad\Longleftrightarrow\quad w\to+\infty,\qquad
 D\to+\infty\quad\Longleftrightarrow\quad w\to-\infty .
$$
More precisely, given such a miss, if $w\to\lambda\in\mathbb R$
put $K=\nu\{z:z\text{ misses one}\}e^{-\lambda/2}/\sqrt\pi$.
Then
$$
   \left(\frac1{\log_2(3+1/m)}-\frac12\right)K
        \le\liminf D\le\limsup D\le K/2 .
$$
All these conclusions hold for $B$ too by (3).

## What it says

At $s=0$, each of $D$, $B$, and $C_0(k)-C_R(k)$ is
bounded below, and one plus its positive part is comparable
to $1+A(\sqrt k)$. Thus
$$
 \text{all positive integers reach one}
 \quad\Longleftrightarrow\quad
       \liminf_{k\to\infty} D_{k,0}/\sqrt k=0 .
$$
Indeed $A(v)/v$ tends to the sum of $z^{-2}$ over misses
by dominated convergence. Boundedness of $D_{k,0}$ on
one unbounded subsequence is equivalent to $A(\infty)<\infty$.

The signed grid in the proof records the rounding error.
After $k$ odd departures a remaining positive duration
can test the orbit of a positive integer. Supplying $s$
fractional bits replaces the last $s$ parities by fair
bits independent of the prefix. This changes both the
probability $p$ of a positive remainder and its typical
length $\rho$ when present. For example, along
$s/\sqrt k\to\infty$, (5) gives $D\to0$ exactly when
$pA(\rho)\to0$, whereas (1) gives $P_s/P_R\to1$
throughout this range. Taking $s$ to be the nearest integer
to $\sqrt{2k(\ln k-2\ln\ln k)}$ for large $k$ gives $w\to0$.
Then $D$ still detects a miss even though the relative
probability tends to one.

## What it does not give

There is no upper bound here proving $D_{k,0}=o(\sqrt k)$
on any unbounded subsequence. Agreement requires both
equalities at the prescribed offset. Failure allows a
meeting at another offset. The bounded error for
$C_s-C_R$ does not give that difference a limit.
The mark ratio requires positive variance.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13810_entry_times_from_one_parity_bit/_index|L13810]]
measures truncated entry time by a parity bit with weights
of both signs.
[[theory/models_computation/tao_power_rate/L13811_harmonic_sum_over_binary_words/_index|L13811]]
uses reciprocal weights on word residues.
[[theory/models_computation/tao_power_rate/L14330_odd_return_prediction_with_retained_trits/_index|L14330]]
compares return sites with a prediction from retained
trits. The statistic here is an unweighted average of
counts at one date. It controls a relative probability
for positive integer pairs and identifies the precision
needed to recover the real answer.

**The search behind "new".** On 2026-12-26 the ledger,
theory, research, and library were searched for integer
rounding, fractional bits and precision, signed and
negative grids, truncated entry times, L13810,
$J_{2k}$ on floors, $(4/3)^k$, $4^k/3^k$, $2^{2k-s}$,
$s^2/(2k)$, and $\ln k-2\ln\ln k$.
The search found no earlier statement of this precision
threshold there. No outside literature search was made.

## Standing

Recorded at tier 0 by Plasma AI. An Astra writer studying
agreement at two ages supplied the real comparison. A
second Astra writer developed the signed grid, the
precision criterion, the lower-half estimate, and the
limit for finite mean at a fixed limiting value of
$s/\sqrt k$. A separate Astra reader, independent of
both writers and of this card's author, examined those
arguments and the required truncation. The author of
this card (Astra) read the threshold argument in full
and derived the comparison for both samplers from the
inputs below, including the signed inversion and time
estimates. The author also derived the correction (4),
the moving cutoff (5), the uniform form of (6), and
the threshold for the unscaled count.
The author checked the cited parts of the three input
proofs without rederiving those results. No independent
verification record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13786_real_offset_density/_index|L13786]]
supplies the stationary density and the squared Fourier
integral in Section 2 of its proof.
[[theory/models_computation/tao_power_rate/L13810_entry_times_from_one_parity_bit/_index|L13810]]
supplies the joint time and site telescope, both weighted
error bounds in (5) of its proof, and the limiting odd
site weights.
[[theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_index|L14401]]
gives the affine intercept bound and the relative
probability in a prescribed ternary class. Its label
conclusion alone uses the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
through the separated scales argument with fixed rational
forms at infinity, two, and three. This use is in
`paper/parts/p02_two_starts/shifts_and_residues.tex`,
`lem_separated_scales` via `lem_occupied_cells`. The
library checked the statement against the page image
and imports the classical theorem.

## How to verify

In the [[theory/models_computation/tao_power_rate/L15459_fractional_bits_and_counted_agreement/_proof|proof]]
keep the initial delay until mixing the forced first
odd bits. Check the signs of both time shifts in (11)–(13)
and the cutoff on the affine gap before (16). For the
second threshold, check both the first mass and the
spacing in the sum over positive remainders. The
[[theory/models_computation/tao_power_rate/L15459_fractional_bits_and_counted_agreement/evidence/_index|finite checks]]
compare complete periods and signed returns by two
calculations.

## Roadmap

The threshold and the entry time comparison are proved.
An upper bound $D_{k,0}=o(\sqrt k)$ on one unbounded
sequence would prove full convergence.
