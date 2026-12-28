---
name: theory/models_computation/tao_power_rate/L15498_optimal_matching_and_nearest_visitors/profile
desc: |
  The Gaussian weights on coalescing intervals give an explicit
  rare-mark equivalent. Poisson and normal limits describe the
  transition near the largest distance scale.
created: 2026-12-26T08:46:59Z
updated: 2026-12-26T08:46:59Z
---

# theory/models_computation/tao_power_rate/L15498_optimal_matching_and_nearest_visitors/profile

***

All limits here are for the profile of [[theory/models_computation/tao_power_rate/L15498_optimal_matching_and_nearest_visitors/_index|part (a)]].
They apply after passage to the integer limit. Write $\phi,\Phi$
for the standard normal density and distribution function, and
$\phi_r(t)=\phi(t/r)/r$.

## 1. The random intervals

Use the finite coalescing system in `def_staged_partition` of
`paper/parts/p02_two_starts/polynomial_samples.tex` with a single
group. Giving a sublist priority preserves its paths on deleting
the others, and the strong Markov property makes the law independent
of priority. Construct the consistent system on rationals first.
Its classes at time one are ordered intervals on those points.
For two points at distance $z$, reflection for their difference of
variance rate two gives separation probability
$\operatorname{erf}(z/2)\le\kappa z$ with $\kappa=1/\sqrt\pi$.

On a bounded rational interval exhaust the points by increasing
finite lists. The expected count of transitions is bounded by
$\kappa$ times the length by summing over neighbors. Fine regular
grids attain that bound in the limit. Thus the cuts are locally
finite almost surely. No fixed point is a cut by shrinking an
interval about it. No cell is unbounded, by taking either endpoint
to infinity in the pair formula for each rational point. Extend
to half-open intervals in the real line. Approximating any finite
list by rational points gives its prescribed partition law, since
the probability of separation from a nearby point tends to zero.
This also gives stationarity.

Write $L_0$ for a random length with the law obtained by counting
cells whose left endpoint lies in $[0,1)$, taking the expectation,
and dividing by $\kappa$. Stationarity gives, for nonnegative
measurable $F$,
$$
 \mathbb E\sum_{I=[u,u+l)}F(u,l)
     =\kappa\int_{\mathbb R}\mathbb E F(t,L_0)\,dt .           \tag{2}
$$
Indeed for any fixed length set the expected counting measure
on locations is translation invariant and locally finite. Extend
from rectangles by integration. Testing whether $0,z$ share a
cell gives, for $z\ge0$,
$$
 \kappa\mathbb E(L_0-z)_+=\operatorname{erfc}(z/2),\qquad
 \Pr(L_0>z)=e^{-z^2/4}
$$
by a right derivative. Right endpoints obey the same rule by
reflection. Adjacent lengths need no independence.

Set $w_I=\int_I\phi_r$ and let $B_I$ be the independent colors, so
$Q_r=\sum_I w_I B_I$. Two independent positions of density $\phi_r$
are in one cell with probability $\Pr(r|Z|\le |Z'|)$ for independent
standard normals $Z,Z'$, by the pair formula. Rotational symmetry
therefore gives
$$
 \mathbb E Q_r=p,\qquad
 \operatorname{Var} Q_r=p(1-p)(2/\pi)\arctan(1/r).
$$
At infinity $Q_r\to p$ in second mean and at zero $Q_r$ tends
almost surely to the central color. In between use first-norm
continuity of the densities. The infinitely many positive weights
give $0<Q_r<1$ almost surely, while the variance is positive.
Thus $M_p$ has the asserted endpoint and strict interior bounds.
Increasing $r$ averages translates by Gaussian convolution, so
stationarity and concavity of $b_p$ give monotonicity.

## 2. Small radius at fixed density

For fixed $p$, as $r\downarrow0$,
$$
 M_p(a)\sim 2\kappa\phi(\Phi^{-1}(p))r .
$$
Freeze the coloring beyond $\pm Rr$ at the nearer endpoint color.
The expected error after applying $b_p$ is
$O_p(r\int_{|t|>R}|t|\phi(t)\,dt)$ by the pair bound. For fixed $R$
the expected number of cuts in this interval on events of at least
two cuts is $O_R(r^3)$. Indeed it is at most twice the expected
number with a next cut within $2Rr$, by (2) and the length law.
If there is just one cut at $rt$, the average over colors gives
$$
 p(1-p)\{b_p(\Phi(t))+b_p(1-\Phi(t))\}.
$$
If there is no cut it gives zero. Sum the single-cut expression
over all cuts, with error $O_R(r^3)$, and apply the intensity.
After dividing by $r$, send $r$ to zero and $R$ to infinity.
For $s=\Phi^{-1}(p)$ the integrals of $\Phi(t)$ below $s$ and
$1-\Phi(t)$ above $s$ are $sp+\phi(s)$ and $\phi(s)-s(1-p)$.
Dividing respectively by $p,1-p$ gives the stated coefficient.

## 3. Small density

By symmetry take $p\le1/2$. Put $h_0=p\max(1,r)$,
$u=\sqrt{2\ln(1/h_0)}$, and $R=ru$ when $h_0\le1/2$. Then
$$
 M_p(a)\ll pR,\qquad M_p(a)\sim2\kappa pR\quad(h_0\to0).      \tag{3}
$$
Use $M_p=(\mathbb E\min(Q_r/p,1)-p)/(1-p)$. The central color
being one contributes at most $p$ before subtraction. On the other
event clip each summand separately. This bounds $M_p$ by
$\mathbb E\sum_{I\not\ni0}\min(w_I,p)$. Index noncentral cells by
the nearer endpoint. Those through distance $R$ cost at most
$2\kappa pR$. By (2) the others cost at most
$$
 2\kappa\int_R^\infty\phi_r(t)\mathbb E\min(L_0,t-R)\,dt
 \ll\min\{\phi(u)/u,r\phi(u)/u^2\}.
$$
Use $\phi(u+z)\le\phi(u)e^{-uz}$ for $z\ge0$. The first estimate
for $r\ge1$ and second for $r<1$ give $O(pR)$ and even $o(pR)$
as $h_0\to0$.

For the reverse estimate a central weight below $p$ requires
a cut within $4pr$ when $p$ is small, by integration of $\phi$
from zero to $4p$. Thus the central deficit costs $O(p^2r)$.
Among the other cells let $D_0$ count those with length at least
$\epsilon$ and nearer endpoint at distance at most $(1-\zeta)R$,
for fixed $\epsilon,\zeta\in(0,1)$. Each has weight at least
$$
 \phi((1-\zeta/2)u)\min\{\epsilon/r,\zeta u/2\}>p
$$
for small $h_0$. The ratio to $p$ grows at least as a constant
times $h_0^{(1-\zeta/2)^2-1}$. Disjointness gives
$D_0\le2+2R/\epsilon$, and
$\mathbb E D_0=2\kappa(1-\zeta)R e^{-\epsilon^2/4}$.
Since $pR\le h_0u\to0$, the chance of any such favorable color
given the cells is $(1+o(1))pD_0$ uniformly. Condition on central
color zero and then send $\epsilon,\zeta$ to zero. This proves (3).

In particular
$$
 \int_0^1 M_p(a)\,da\sim \sqrt{2\pi}\,p\sqrt{\ln(1/p)}
 \quad (p\downarrow0).
$$
Divide by $p\sqrt{\ln(1/p)}$. The ratio tends pointwise to
$2\sqrt{2/\pi}\,r$ and is dominated by a constant times $r$ by
(3) or the bound one for $pr>1/2$. The integral of $r$ is $\pi/2$.

## 4. Transition near the largest power

Keep $0<p\le1/2$ and let $r\to\infty$. If $pr\to\lambda\in(0,\infty)$,
take a Poisson process $(Y_i)$ on the line of intensity $\kappa\lambda$
with independent marks $L_i$ of law $L_0$, independent of the process.
Then
$$
 M_p(a)\longrightarrow\mathbb E\min(1,Z_\lambda),\qquad
 Z_\lambda=\lambda^{-1}\sum_i L_i\phi(Y_i).
$$
The limit lies strictly between zero and one, since $Z_\lambda$
is positive almost surely, has mean one, and has variance
$2/(\pi\lambda)$ by independence of Poisson counts on disjoint
sets and $\mathbb E L_0^2=4$. If $pr\to\infty$, then
$$
 1-M_p(a)\sim\frac{1}{\pi\sqrt{p(1-p)r}}.                      \tag{4}
$$

First, for continuous compactly supported $F$,
$$
 \frac1r\sum_{I=[u,u+l)} F(u/r,l)
 \longrightarrow\kappa\int_{\mathbb R}\mathbb E F(y,L_0)\,dy
 \quad\text{in first mean}.                                   \tag{5}
$$
The partition is mixing under integer translations. Two fixed
finite rational lists at increasing separation can use independent
motions up to first contact between lists. Its probability tends
to zero by reflection and a finite union bound. Approximation by
events on finite lists extends this to all partition events.
For a bounded length test sum it over left endpoints in each unit
interval. Truncate the resulting integrable random variable first.
Mixing makes the variance of consecutive averages tend to zero by
averaging the covariances. Undo truncation by (2). This proves
(5) for interval indicators in location times bounded length tests,
then by uniform approximation for the stated $F$. Integrable
tails controlled by (2) may also be included.

For $I=[u,u+l)$ write $v_I=l\phi_r(u)$. Then
$$
 \mathbb E\sum_I(1+l)|w_I-v_I|\ll r^{-1},\qquad
 \mathbb E\sum_I w_I^k\ll_k r^{1-k}\quad(k=2,3).
$$
For the first integrate the first norm of the change in $\phi_r$
under translation by $t$, at most $C t/r$, through $0\le t\le L_0$
in (2). For the second apply Hölder on each interval and use
$\kappa\mathbb E L_0^k\int\phi_r^k$. As $w_I+v_I\ll l/r$,
(5) applied to $l^2\phi(y)^2$ now yields
$$
 r\sum_I w_I^2\longrightarrow
 \kappa\mathbb E L_0^2\int\phi^2=2/\pi
 \quad\text{in first mean}.                                   \tag{6}
$$

Condition on the cells. When $pr\to\lambda$, the log Laplace
transform of $Q_r/p$ at $t>0$ is
$$
 \sum_I\ln(1-p(1-e^{-tw_I/p}))
   =-p\sum_I(1-e^{-tw_I/p})+O(tp).
$$
The subtracted terms are at most $p$ and sum to at most $t$.
Replacing $w_I$ by $v_I$ costs $O(t/r)$ in first mean. By (5)
the exponent tends to
$$
 -\kappa\lambda\int_{\mathbb R}\mathbb E(1-e^{-tL_0\phi(y)/\lambda})\,dy.
$$
After multiplication by $pr$, the summand in (5) is dominated
by $tl\phi(y)$, with uniform convergence on compact sets.
This is the Poisson exponent by first testing simple functions.
Integrating the bounded transforms gives convergence in law,
then the clipped expectation gives the asserted limit.

For $pr\to\infty$ normalize $Q_r-p$ by $\sqrt{r/(p(1-p))}$.
The independent conditional summands have variance sum (6).
Their absolute third moments sum to $O((pr)^{-1/2})$ in expectation
by the bound with $k=3$. From every subsequence extract one where
both conditional estimates hold almost surely. Truncating the
series to discard vanishing conditional variance, apply the
Lyapunov central limit theorem and integrate bounded tests.
The unconditional limit is normal with variance $2/\pi$. Bounded
second moments give convergence of first absolute moments to
$2/\pi$. Now use
$1-M_p=\mathbb E|Q_r-p|/(2p(1-p))$ to get (4).
