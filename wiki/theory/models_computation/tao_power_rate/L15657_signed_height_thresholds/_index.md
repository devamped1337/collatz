---
name: theory/models_computation/tao_power_rate/L15657_signed_height_thresholds
desc: |
  Odd starts outnumber even starts below a height threshold
  near the peak for the component of one. A separate cutoff
  on the start may be arbitrarily small or large relative
  to the height. The other side of the peak requires an
  extra lower bound on the source interval beyond the center.
tags: []
sources: []
id: L15657
statement: |
  Use positive T(2x)=x, T(2x+1)=3x+2 and
  U(x)=(3x+2^v_2(x))/2, Q_m=(2/3)^m U^m, Q=lim Q_m.
  Count x<=X with Q_m(x)-alpha x<=B, where X,B>0,
  0<=alpha<=1 and (1-alpha)X<=B. Write R for odd minus
  even, A_R and L_R for retained and removed counts.
  With log binary set theta=log 3, d=2-theta, lambda=X/B,
  h=max(0,-log lambda), n=m-h/d, Delta=log B-dm, p=2n+Delta,
  tau=ln(2(1-n/p)), I=p ln(2)(1-H_2(n/p)) for entropy in bits.
  Take integer m with n tending to infinity. For sufficiently
  large absolute A,C and small c>0 put w=exp(-A sqrt(ln n)),
  W=exp(-A sqrt(ln ln n)). Uniformly at 0<=Delta<=n w,
  2 sqrt(pi n) exp(I) R/X equals the sum over cycles D of
  d_D exp(-d tau z_D-d^2 z_D^2/(4n)) plus the integral of
  max(0,1-q/(lambda(1-alpha q))) dmu_E(q), plus o(1).
  Here d_D is basin density, z_D=h(1/(P_D/k_D-theta)-1/d)
  for least period P_D and odd count k_D. mu_E is the limiting
  measure of q=x/Q(x) on escape with its actual mass.
  For n^(-1/40)<=u=Delta/n<=W, R=(Delta/p+O(u^2))L_R
  and ln(L_R/X)=-I+O(n exp(-c ln^2(1/u))+ln n).
  In particular R>0 for 0<=Delta<=n W. For -n W<=Delta<=0,
  lambda>=1 and ln lambda>=C I also R>0. Here if lambda tends
  to infinity and |Delta|<=n w then 2 sqrt(pi n) exp(I) R/X
  tends to one. For n^(-1/40)<=u=-Delta/n<=W the same wider
  estimates hold with -Delta and A_R replacing Delta and L_R
  in the ratio, and A_R replacing L_R in the logarithm.
  At X=B, alpha=0 the nonnegative-displacement statements
  also hold for strict threshold. For integral p in that range
  the cancelled signed cumulative at 3^(-m) shifted by one
  reduced cell on positive mass is strictly positive.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13778, L14150, L15656]
created: 2026-12-26T23:09:15Z
updated: 2026-12-26T23:09:15Z
---

# theory/models_computation/tao_power_rate/L15657_signed_height_thresholds

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15657_signed_height_thresholds/_proof|_proof]]: Count deletions at the first tilted minimum or cut instead
at the prescribed odd return. The signed kernel is a binomial
mass times its slope. Average the threshold over the irrational
phases, and use strict suffixes farther from the center.

[[theory/models_computation/tao_power_rate/L15657_signed_height_thresholds/evidence/_index|evidence/]]: Compare direct heights with the cuts at the first
tilted minimum and the prescribed odd return. Check
the tilted weights, the two boundary conventions,
and the shifted cumulative after cancellation.

***

**Near the height of the component of one, odd starts
outnumber even starts for every ratio between the starting
interval and the height scale on the early side.** The
relative formula distinguishes the different periodic
components when this ratio tends to zero.

## Statement

On the positive integers use $T(2x)=x$, $T(2x+1)=3x+2$.
Write $\log=\log_2$, $\theta=\log3$, $d=2-\theta$,
and
$$
 U(x)=\frac{3x+2^{v_2(x)}}2,\qquad
 Q_m(x)=(2/3)^m U^m(x),\qquad Q(x)=\lim_{m\to\infty}Q_m(x).
$$
For $X,B>0$, $0\le\alpha\le1$, $(1-\alpha)X\le B$,
retain $1\le x\le X$ if $Q_m(x)-\alpha x\le B$.
Set
$$
 R=\sum_{1\le x\le X}(-1)^{x+1}[Q_m(x)-\alpha x\le B].
$$
Write $A_R$ for the number retained and $L_R$ for the
number removed from this interval. Put
$$
 \begin{gathered}
 \lambda=X/B,\qquad a_-=(-\log\lambda)_+,\qquad n=m-a_-/d,\\
 \Delta=\log B-dm,\qquad p=2n+\Delta,\qquad
 \tau=\ln(2(1-n/p)),\qquad I=p\ln2\,(1-H_2(n/p)),
 \end{gathered}
$$
where $H_2$ is binary entropy in bits. Let $m$ be a positive
integer and take $n\to\infty$ through real values.
For sufficiently large absolute $A,C$ and sufficiently
small absolute $c>0$ use
$$
 w_A(n)=e^{-A\sqrt{\ln n}},\qquad W_A(n)=e^{-A\sqrt{\ln\ln n}},
                      \qquad E(u)=e^{-c\ln^2(1/u)}.
$$

For a cycle $C'$ of least period $P_{C'}$ with $k_{C'}$
odd departures per period let $d_{C'}$ be its basin
density and put
$$
        \tau_{C'}=P_{C'}/k_{C'}-\theta,\qquad
            \omega_{C'}=a_-(1/\tau_{C'}-1/d).
$$
Use $d_1$ for the component of one. Write $\mu_E$ for
the weak limit as $Z\to\infty$ of
$Z^{-1}\sum_{x\le Z,\ x\ {\rm escapes}}\delta_{x/Q(x)}$.
Escape means the orbit tends to infinity. The measure
uses the actual density of escapes as its mass.

**Early side.** Uniformly at $0\le\Delta\le n w_A(n)$,
$$
 \begin{aligned}
 \frac{2\sqrt{\pi n}\,e^I}{X}R
   &=\sum_{C'} d_{C'}
         \exp\left(-d\tau\omega_{C'}-\frac{d^2\omega_{C'}^2}{4n}\right)\\
   &\quad+\int\left(1-\frac{q}{\lambda(1-\alpha q)}\right)_+
                                    d\mu_E(q)+o(1).
 \end{aligned}                                                  \tag{1}
$$
The coefficient is at least $d_1>0$. It tends to $d_1$
when $\lambda\to0$ and $a_-(\tau+1/\sqrt n)\to\infty$.
There is no upper bound on $m/n$ or on $\lambda$.

Uniformly for $n^{-1/40}\le u=\Delta/n\le W_A(n)$,
$$
    R=\left(\frac{\Delta}{p}+O(u^2)\right)L_R,\qquad
          \ln(L_R/X)=-I+O(nE(u)+\ln n).                        \tag{2}
$$
In particular $R>0$ throughout $0\le\Delta\le n W_A(n)$
for all sufficiently large $n$.

**Late side.** For $\lambda\ge1$, $-n W_A(n)\le\Delta\le0$
and $\ln\lambda\ge C I$ we also have $R>0$ for sufficiently
large $n$. Under these conditions when
$|\Delta|\le n w_A(n)$ and $\lambda\to\infty$,
$$
                         R\sim\frac{Xe^{-I}}{2\sqrt{\pi n}}.    \tag{3}
$$
For $n^{-1/40}\le u=-\Delta/n\le W_A(n)$ under the same
source lower bound,
$$
      R=\left(\frac{-\Delta}{p}+O(u^2)\right)A_R,\qquad
          \ln(A_R/X)=-I+O(nE(u)+\ln n).                        \tag{4}
$$
In the central case $-\Delta=O(\sqrt n)$, $\Delta\le0$,
(1) holds for all $\lambda\ge1$ without the extra
lower bound on $\ln\lambda$.

**Ordinary height.** Take $X=B$, $\alpha=0$. Equations
(1) and (2) hold in their early ranges for either
$U^m(x)\le B(3/2)^m$ or its strict version, counting
all positive starts. For $L_R$ still count deletions
from $[1,B]$. The coefficient in (1) is
$1-\int q\,d\mu_E(q)$.

At integral $p$ in this early range consider
$r=T^p(x)/3^{J_p(x)}$ on $1\le x\le2^p$, with $J_p$
the number of odd departures. Cancel odd and even
starts at each $r$ and move each remaining positive
mass to $r+1/N(r)$, where $N(r)$ is the reduced
denominator. The signed sum through $3^{-m}$ after
this shift is strictly positive throughout
$0\le p-2m\le m W_A(m)$ for large $m$. In (1)'s
range it has the same relative estimate as ordinary
height with $X=B=2^p/3^m$.

## What it says

The height $Q_m$ accumulates the factors $1+1/(3v)$
at successive odd sites $v$. With $\alpha=1$ the
test bounds the amount added to the start. At fixed
height scale the displacement $\Delta$ is positive
before the peak at $\log B=dm$. On this side the
comparison uses the removed starts. Far enough on the
other side, with the stated source bound, it uses
the retained starts. The transition is centered at a
different effective length $n$ when $X<B$.

## What it does not give

The estimates do not determine the sign throughout the
late side at a fixed source ratio or for all grid points
of depth proportional to $p$. The logarithmic estimates
(2) and (4) need not recover the relative prefactor.
The density on escape is left undetermined.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14316_product_measure_on_components/_index|L14316]]
studies product laws on components.
[[theory/models_computation/tao_power_rate/L15469_harmonic_sums_in_one_octave/_index|L15469]]
uses weighted sums on a logarithmic octave, and
[[theory/models_computation/tao_power_rate/L15479_parity_sums_and_remaining_delay/_index|L15479]]
weights terminal parity by reciprocal starts.
[[theory/models_computation/tao_power_rate/L15552_compensated_first_visit_rows/_index|L15552]]
compensates rows of first visits. Here the sign comes
from the starting parity under two simultaneous bounds.
The narrow estimates give the relative signed size and
the wider ones compare directly with an unsigned count.
[[theory/models_computation/tao_power_rate/L15655_signed_order_on_ternary_grids/_index|L15655]]
treats every point of a grid of smaller depth by a
different argument.

**The search behind "new".** The targeted comparison
on 2026-12-26 covered the ledger, related theory
and research, and library cards. Terms included
signed height, height threshold, odd minus even,
signed rectangle, tilted minimum, and ternary grid.
The comparison is internal. No outside literature
search was made.

## Standing

Proved, tier 0. The GPT-6 card author wrote the working
height and rectangle estimates using the strict suffix
method of a separate GPT-6 researcher on density.
A GPT-6 reader working on orbit rays, independent of the
writers, read the working proofs and Sections 1–10
of the draft here. The reader identified the need
to separate the two truncation lengths in (11) when
the upper endpoint depends on the gaps. The card author
derived the proof here, including the central range and
the marked limit measure. The second reading concerned
the sources. No independent verification record is filed.

**Dependency roles.** The proof uses
[[theory/models_computation/tao_power_rate/L15656_parity_in_strict_inverse_rows/_index|L15656]]
for the single and averaged duration bounds, including
the marked convolution, interval bounds and signed
comparison. It uses
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]]
for convergence of the minimum site in total variation
and its positive mass at one.
The elementary distinct-orbit bound of
[[theory/g2_divergence/L14150_occupation_of_distinct_orbit_segments/_index|L14150]]
gives convergence of the product on escape by summing
reciprocals on dyadic intervals. All three inputs are
at tier 0. The last two were read for the indicated
results and are used at their recorded standing.

## How to verify

Check the prefactors (9) and (24) in the
[proof](_proof.md). In (11) retain the shorter prefix
unchanged and take the longer one only after fixing
the interval decay constant. For (15) sum the phase
average before passing to the limiting gap measure.
In (21) the additive error is needed even at a fixed
duration. In Section 11 keep the comparison block fixed
through the remaining lengths. The
[[theory/models_computation/tao_power_rate/L15657_signed_height_thresholds/evidence/_index|finite checks]] compare both
cuts and the shifted cumulative with forward iteration.

## Roadmap

The sign at bounded scaled height as the number of
odd returns tends to infinity would require control
outside these ranges. The tests here leave that
question open.
