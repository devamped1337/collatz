---
name: theory/models_computation/tao_power_rate/L15801_optimal_sampling_of_first_entries/_proof
desc: |
  Optimize the rounding of masses by a common threshold.
  Apply the site profile and the two-clock local law before
  or after summing the hidden count. Evaluate the resulting
  integrals at high resolution.
tags: []
sources: []
created: 2026-12-27T00:28:47Z
updated: 2026-12-27T00:28:47Z
---

# theory/models_computation/tao_power_rate/L15801_optimal_sampling_of_first_entries/_proof

***

Use the notation in the [statement](_index.md).
Write $N$ for the number of starting integers. Each
of the three observations has finite support even when
absence is included.

## Exact variational identity

For $0\le t\le1$ put
$$
 \psi_t(x)=\min((1-t)\{x\},t(1-\{x\})).
$$
It is continuous, one-periodic and one-Lipschitz in $x$.
Its mean is $\bar\psi_t=t(1-t)/2$. For a law $P=(p_j)$
on a countable set,
$$
 \min_Q d_{\rm TV}(P,Q)
       =\frac1m\max_{0\le t\le1}\sum_j\psi_t(mp_j).               \tag{3}
$$
Indeed write $mp_j=n_j+r_j$ with $n_j=\lfloor mp_j\rfloor$
and $0\le r_j<1$. The integer $d=\sum_j r_j$ is the deficit
after rounding down. Rounding up the $d$ largest fractions
minimizes the absolute error. One can also see this by
maximizing $\sum_j\min(mp_j,mQ_j)$ one unit of available
mass at a time. Its increments on coordinate $j$ are $n_j$
ones, then $r_j$, then zeros. The optimum loss multiplied by
$m$ is $d$ less the sum of the $d$ largest fractions, hence
$$
 \max_{0\le t\le1}\left((1-t)d-\sum_j(r_j-t)^+\right).
$$
One may choose $t$ at the last selected fraction, or $1$
when $d=0$. This gives (3). Replacing $P$ by a nonnegative
array with total absolute error $\epsilon$ changes the right
side by at most $\epsilon$.

## The exact period at a finite starting interval

Let $N$ be the number of ordinary starts in the chosen interval.
For any of the three observations put $E_i(m)=m d_i(m)$ on positive
integers and extend by $E_i(0)=0$. Let $N_i$ be the least common
denominator of all the atom probabilities. It divides $N$. Then
$$
       E_i(m)=E_i(r),\qquad
       r=\operatorname{dist}(m,N_i\mathbb Z).                    \tag{3a}
$$
Indeed (3) is unchanged by adding $N_i$ to $m$. Negation replaces
$\psi_t$ by $\psi_{1-t}$ and leaves the maximum unchanged.
Its zeros are precisely the multiples of $N_i$, so the displayed
period is the least one. Rounding two samples separately and
combining them also gives $E_i(m+n)\le E_i(m)+E_i(n)$. This
implies the triangle inequality on the cyclic group, using
periodicity to choose positive representatives.

Consequently for $r>0$ the uniform approximation gives
$$
          d_i(m)=\frac r m \big(D_i(r/M_i)+o(1)\big).
$$
For bounded $r/M_i$ this is a relative equivalent on deleting
the $o(1)$, by continuity and positivity. In particular
$d_i(m)\sim r/m$ when $0<r=o(M_i)$. Since $N/M_i\to\infty$,
the choices $m=N$ and $m=N-1$ explain why relative accuracy at
arbitrary growing $m/M_i$ would fail. For $m=N$ the exact distance
is zero. For $m=N-1$ it is at most $1/(N-1)$ by deleting one input,
which is $o(D_i((N-1)/M_i))$ by (1) and (2).

There is also an exact lower bound from the low sites when $a=0$.
For all large $Y$ every integer $y\le Y/2$ occurs exactly once
as first site, at time zero. Indeed any later first visit must
come by halving a site above $Y$, since the odd branch increases.
This proves $N_i=N$ and, by (3) at $t=1/2$,
$$
   \frac{\lfloor Y/2\rfloor}{2}\,\|m/N\|_{\mathbb R/\mathbb Z}
      \le E_i(m) .
$$
Here the norm is distance to the nearest integer. Thus for
$m=\lfloor N/2\rfloor$ even the site alone has
$\liminf (m/Y)d_1(m)\ge1/8$, whereas the iterated limit in (1)
is $1/24$.

## Integral formulas

Use $\Omega=(1/2,1)\times\mathbb Z_3$ with ordinary length
times Haar probability. By [[theory/models_computation/tao_power_rate/L15800_distribution_of_first_site_masses/_index|L15800]] the entrance profile $F(r,u)$ is nonnegative,
has integral one, and is positive on mass $1/3$. Its
positive values have an absolutely continuous distribution.

Let $\varphi_c$ be the centered normal density of standard
deviation $c$. Put
$$
  k(z)=\frac{\ln2}{b-a}2^z\mathbf1_{a<2^z\le b},\qquad
  h_0(\alpha)=\theta\sum_{l\in\mathbb Z} k(\alpha-\theta l).
$$
The following rows list a space, its measure, and a density
$B_i$ with respect to it. Use the preceding measure on
$\Omega$, ordinary length for $w\in\mathbb R$, and the
indicated additional measures.
$$
\begin{array}{c|c|c}
 i& \text{additional coordinates beyond }\Omega & B_i \\ \hline
 1&\text{none}& F\\
 2&w,\ \alpha\in[0,\theta),\ d\alpha/\theta&
                 F\varphi_c(w) h_0(\alpha)\\
 3&w,\ z\in\mathbb R,\ dz/\theta&
                 F\varphi_c(w)\theta k(z).
\end{array}
$$
Write $\int_i$ for integration on these spaces. Each $B_i$
has integral one. For $s>0$ the formula is
$$
 D_i(s)=\frac1s\max_{0\le t\le1}\int_i \psi_t(s B_i).         \tag{4}
$$
All integrals are finite by $\psi_t(x)\le x$ for $x\ge0$.
Continuity, attainment and continuity of the maximum on
compact positive $s$ intervals follow by domination. The
value is strictly positive by the density of positive
values, using $t=1/2$. The value is below one because for
$t>0$ the integrand is at most $(1-t)s B_i$, and at
$t=0$ it vanishes. At $s\downarrow0$ use any fixed $t>0$,
dominated convergence and then $t\downarrow0$. At
$s\to\infty$ dominate by $\min(B_i,1/s)$ after division.
If $b\le3a$, at most one summand of $h_0$ is positive at
each phase. Therefore the two clock integrals coincide.

## Passage from the discrete laws

Write $p_y$ for the first-site probability in $(aX,bX]$.
By [[theory/models_computation/tao_power_rate/L15067_two_clocks_and_the_first_site/_index|L15067]], up to an error tending to zero in the sum of
absolute values over sites and both clocks, the joint law
at site $y$, time $n$ and count $j$ is
$$
 \frac{p_y\theta}{\sqrt v}\,\varphi_c(w_n)
       k(n-\theta j-v+\log r_y),\qquad
 w_n=\frac{n-v/\gamma}{\sqrt v},\quad r_y=y/Y.                 \tag{5}
$$
Here one may restrict to $Y/2<y\le Y$. To see the subtraction
at $a>0$, take counts through $bX$ and $aX$ separately.
The site laws differ by $o(1)$ in first norm by [[theory/models_computation/tao_power_rate/L14159_rate_of_first_entrance_into_a_finite_set/_index|L14159]]
since $X/Y\to\infty$. Thus one may replace both by $(p_y)$.
The phase kernels in [[theory/models_computation/tao_power_rate/L15067_two_clocks_and_the_first_site/_index|L15067]] shift by $\log b$ and $\log a$,
respectively, giving $k$ after weighting. Replacing
$v+\log b$ or $v+\log a$ by $v$ in the rescaled Gaussian
factor costs $o(1)$ in summed error by the Gaussian tails and
the bounded periodization of either kernel. Starts already
at or below $Y$ have vanishing fraction. Misses cost $o(1)$
by [[theory/models_computation/tao_power_rate/L15067_two_clocks_and_the_first_site/_index|L15067]]. Rounding interval endpoints also costs $o(1)$.

For $0<a<b\le3a$, at any fixed $n,y$ at most one $j$
has positive model mass in (5), proving recovery as stated.
For site and time, summing over $j$ replaces $\theta k$
by $h_0$ evaluated at $n-v+\log r_y$ modulo $\theta$.

First take $m/M_i\to s\in(0,\infty)$. The site assertion
follows immediately by the atom profile and (3). For the
two clock assertions, $Yp_y$ are uniformly integrable
with mass $1/Y$ per site, so one may clip them at a fixed
large value at arbitrarily small cost. The sum of the
Gaussian with mesh $1/\sqrt v$ against either periodized
kernel is bounded uniformly in phase, as used in (5).
Restrict $w_n$ to a fixed compact interval and truncate
$k$ on the left at a fixed negative constant. These errors
are uniformly small as the cutoffs grow by Gaussian and
geometric tails.

On the retained range split $w$ into small fixed intervals.
For $n$ in each, the phases $(n-v+\log r_y)\bmod\theta$
become uniform as $v\to\infty$, even uniformly in the
starting shift, since $1/\theta$ is irrational. This holds
for step functions on a fixed partition, hence for the
truncated kernels in (3), with just finitely many jumps
and uniform continuity on the pieces. The estimate is
uniform in the clipped site mass and in $t$ by a finite
grid, using the Lipschitz bounds for $\psi_t$. For the
third experiment, sum the finitely many translates at a
given phase **after** applying $\psi_t$, thereby unfolding
the phase integral to $dz/\theta$. For the second, sum
before applying $\psi_t$. Let the mesh of the $w$ partition
decrease. The resulting integrals are bounded Lipschitz
functions of the clipped $Yp_y$. Apply the profile and
undo the cutoffs. This proves (4) and convergence of
the maxima, uniformly in $t$ before maximization.

For $m/M_i\to0$ every set of $m$ atoms has mass $o(1)$.
Indeed after the same truncations the model probabilities
are bounded by a fixed constant times $1/M_i$, and the
discarded total can be made arbitrarily small. This also
proves the distance tends to one for arbitrary reports
supported on that many atoms, regardless of their weights.
For $m/M_i\to\infty$, the same cutoffs leave $O(M_i)$ atoms
up to arbitrarily small total error. Their rounding cost
in (3) is $O(M_i/m)$. These arguments also work with the
simpler site clipping alone when $i=1$. Taking subsequences
in the compactified ratio interval proves the stated
uniformity.

## High resolution constants

For $i=1$ the distribution at positive values is absolutely
continuous. Integration of a continuous periodic test on
a dilation of such a measure tends to its period mean
times the mass, by approximating the density in first norm
by step functions. The convergence for $\psi_t$ is uniform
in $t$ by its Lipschitz dependence. The contribution at
zero vanishes. Therefore $sD_1(s)\to(1/3)(1/8)$.

For $i=2$ fix $F>0$ and write
$w=c\sqrt{2\ln s}\,u$. Then
$$
 sF\varphi_c(w)=\frac{F s^{1-u^2}}{c\sqrt{2\pi}}.
$$
For $|u|<1$ this tends to infinity, for $|u|>1$ to zero.
On uniform phase the positive part of $h_0$ has an
absolutely continuous distribution, since it is a
positive multiple of $2^\alpha$ between its finitely
many breaks wherever positive. Its positive support
has measure $\min(1,h)$, or one for $a=0$. Thus the
phase integral tends to $\bar\psi_t$ times that measure
inside $(-1,1)$ and to zero outside, uniformly in $t$.
For $s\ge e$ an integrable majorant is one for $|u|\le1$
and $C F e^{1-u^2}$ outside. Integrate over $u$ and
$\Omega$, then maximize. The same argument for $i=3$ and
$a>0$ uses measure $h$ for the positive support of
$\theta k$ with respect to $dz/\theta$, proving (1).

Finally if $a=0$, the inner integral for the third row is
$$
 \frac1{\theta\ln2}\int_0^{A}\psi_t(x)\frac{dx}{x},\qquad
 A=sF\varphi_c(w)\theta\ln2.
$$
Through $1$ the integral without the prefactor is at most
$\min(1,A)$. For $A\ge1$ it equals
$\bar\psi_t\ln A+O(1)$ by summing over whole periods or
integrating the bounded primitive of $\psi_t-\bar\psi_t$.
The constant is uniform in $t$. Substitute the same $w$
as above and divide the inner integral by $\ln s$. On
$F>0$ the result differs from
$\bar\psi_t(1-u^2)^+/(\theta\ln2)$ by a quantity tending
to zero uniformly in $t$. On $F=0$ it vanishes.
An integrable majorant is $C(1+F)$ for $|u|\le1$ and
$C F e^{1-u^2}$ otherwise. Use
$\int_{-1}^1(1-u^2)\,du=4/3$, the measure $1/3$ of $F>0$
and the maximum $1/8$ of $\bar\psi_t$. This yields (2).

## A cutoff on the number of retained outcomes

Dropping the equal-weight condition, the best law on
at most $m$ outcomes has distance one minus the mass
of the $m$ largest atoms. At $m/M_i\to s>0$ this tends
to
$$
       1-\inf_{\tau\ge0}\left(s\tau+
                         \int_i(B_i-\tau)^+\right).            \tag{6}
$$
Use the exact top-mass variational formula with threshold
$\tau/M_i$ and the same approximations to the discrete
integrals. On compact positive $\tau$ this is uniform by
the cutoffs and the Lipschitz property. An escaping
minimizer cannot go to infinity since $s>0$, while
$\tau\to0$ gives lower limit one for the expression in
parentheses by first bounding below with any fixed
positive threshold and then decreasing it to zero.
Thus the two limiting approximation problems are distinct.
For site alone any ratio at least $1/3$ gives zero
in (6), while the equal-weight loss stays strictly positive
at every finite ratio.

## Lists of possible odd counts

Suppose the first site and its date are revealed.
Among all rules giving a list of at most $l$ possible
odd counts at each such observation, the largest success
probability is
$$
             \frac{b-\max(a,b\,3^{-l})}{b-a}+o(1)
                      \quad(l\ge1).                              \tag{7}
$$
A miss counts as a failure. The error is uniform over all
positive integers $l$.

Indeed take the $l$ largest masses in each column indexed
by site and date. Their total changes by at most the sum
of the absolute errors in (5). In the model column set
$z=n-\theta j-v+\log r_y$. The points $z$ lie on a
translate of $\theta\mathbb Z$. In its support $k(z)$
increases with $z$. Thus keep exactly the positive
terms with
$$
                        \max(a,b\,3^{-l})<2^z\le b .
$$
If the column contains fewer than $l$ positive terms,
retain them all. We can use all integral $j$ since the
mass at inadmissible counts is included in the vanishing
error of (5). Alternatively first keep bounded $w_n$
and truncate the left tail of $k$. The remaining $j$
lie strictly between zero and $n$ for large $v$.

For each fixed $l$, the same phase summation as for the
site and time unfolds the retained kernel. The factor
$\theta$ cancels the phase normalization. The remaining
integral of $k$ is exactly the fraction in (7). Since
the site masses sum to $1+o(1)$ and the Gaussian has
integral one, this proves (7). The limiting values tend
to one with $l$. Monotonicity in $l$ therefore gives
the claimed uniformity. In particular the best single
guess succeeds with limiting probability $2/3$ on an
initial interval. It succeeds with probability tending
to one exactly when $0<a<b\le3a$.

## Critical size on a progression

For $a=0$, $b=1$, every stated class has
$m=X/q+O(1)\asymp Y$ equally probable inputs. Its
site error is at least $d_1(m)$, bounded away from
zero since $m/Y$ stays in a compact positive interval.
Its site and date error is at least $d_2(m)$, tending
to one since $m/(Y\sqrt v)\to0$.

## Two classes at the same even modulus

For the site alone even the two extremes of overlap can differ
at one modulus. Take $Y=2^e$, $X=Y^2$, $q=3Y$. In class zero
the inputs are $Ym$ with $3\mid m$, $1\le m\le Y$. All paths
first enter at some multiple of three $y$ in $(Y/2,Y]$, since
halving suffices through that visit. Every such $y$ occurs by
taking $m=y$. The ordinary inputs first entering at $y$ are
exactly $2^j y$ for $0\le j\le e$. Indeed any preceding odd
departure would give an image prime to three, a property
preserved by further halvings. Thus each such site has ordinary
mass $(e+1)/Y^2$, less for large $Y$ than the mass of a single
class input. The overlap, one minus total variation, is exactly
$$
    \frac{e+1}{Y^2}\left(\left\lfloor Y/3\right\rfloor
                       -\left\lfloor Y/6\right\rfloor\right).
$$
It tends to zero.

In class $Y$ modulo $3Y$ take just $m\equiv1\bmod3$ in
$(Y/2,Y]$. Each input $Ym$ first enters at $m$, and these
give $\asymp Y$ different sites. Each has ordinary mass
$\gg1/Y$, uniformly. Indeed choose $4\le g\le9$ with
$2^g m\equiv4\bmod9$. Then $(2^g m-1)/3$ is an odd unit above
$Y$, with a final path to $m$ staying above $Y$ until its last
halving. The uniform strict-arrival bound (7) in the proof of
[[theory/models_computation/tao_power_rate/L15800_distribution_of_first_site_masses/_index|L15800]] gives the stated mass. Overlap is therefore bounded
below by a positive constant. This example uses a large
power of two in the modulus. It leaves the analogous question
for a prescribed odd prime power open.
