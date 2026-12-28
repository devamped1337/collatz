---
name: theory/models_computation/tao_power_rate/L15802_first_entries_with_prescribed_weights/_proof
desc: |
  Pass finite allocations to a constrained integral. Restore
  individual supplies after scalar rounding using a mean
  gap bound. Group the gaps by consecutive denominators.
tags: []
sources: []
created: 2026-12-27T00:28:47Z
updated: 2026-12-27T00:28:47Z
---

# theory/models_computation/tao_power_rate/L15802_first_entries_with_prescribed_weights/_proof

***

Use the notation of the [claim](_index.md). Let $b$ denote
an amplitude, reserving $b_0$ for the upper endpoint.
Use $\ln$ for the natural logarithm. The frequencies
$\pi_l$ and weights $w_l$ without a sample index denote
their limits.

## Limit through finite assignments

Let $\nu$ be the image of the measure in the integral for
experiment $i$ in (4) of the proof of [[theory/models_computation/tao_power_rate/L15801_optimal_sampling_of_first_entries/_index|L15801]]
under the amplitude $B_i$, restricted to the
positive half-line. It can have infinite mass, but
$\int b\,d\nu(b)=1$. Use kernels assigning to each $b$ a
probability on $n\in\mathbb Z_{\ge0}^d$. Write $\mathbb E_b$
for this expectation. Impose the budget constraints
$\int\mathbb E_b n_l\,d\nu(b)\le s\pi_l$. Then
$$
 D_{i,w,\pi}(s)
    =1-\sup \int \mathbb E_b\min(b,w\cdot n/s)\,d\nu(b).          \tag{1}
$$
The conditional randomness describes proportions of sites in a
limiting assignment. Each input still reports deterministically.

Replace each actual input mass by $w_l/m$, at total absolute
cost $o(1)$. For the finite target, each outcome of mass $p$
gets amplitude $b=M_i p$. Give each such outcome counting weight
$1/M_i$. Its contribution to overlap for $n_l$ inputs of type
$l$ is the integrand in (1) with $s=m/M_i$, times this weight.
Unassigned inputs may be placed anywhere without decreasing
overlap.

The distribution of these amplitudes under *mass* weight $p$
converges weakly to $b\,d\nu(b)$, by the first-entry laws used
in the proof of [[theory/models_computation/tao_power_rate/L15801_optimal_sampling_of_first_entries/_index|L15801]]. Testing by a Lipschitz function supported on
a compact subinterval of $(0,\infty)$ amounts to taking the
amplitude times that function, another Lipschitz test vanishing
at zero. For the timed experiments this follows by the same
cutoffs and phase average as in passing to the integrals there.
Both mass measures have total mass one. For counting weights
this gives convergence on every compact positive interval,
including its endpoints by absolute continuity.

Restrict to a compact interval $[u,v]\subset(0,\infty)$,
losing arbitrarily little target mass in both problems.
Cap each coordinate $n_l$ at $\lceil 2sv/\min_l w_l\rceil+1$.
This loses no overlap for all large samples. Partition the
interval into finitely many bins of width at most $\epsilon$
and replace each amplitude by a point of its bin. The change
is at most $\epsilon/u$ in either problem. There are now
finitely many bin and pattern pairs. Use variables for their
assigned counting weights, with the available weight in each
bin and the input budgets as upper bounds on totals.

These finite optima converge. A limit of feasible assignments
satisfies the limiting constraints, by compactness. In the
reverse direction shrink any limiting assignment by
$1-\delta$, $\delta>0$ fixed. Every used constraint with
positive bound then has slack. Round assigned site totals
down to multiples of $1/M_i$. This gives actual allocations of
the available inputs for all sufficiently large samples. Bins
of limiting mass zero use no assignments. Let $\delta$ tend
to zero and remove the two approximations. This gives (1).
The same argument with varying $s$ proves continuity at positive
finite $s$.

The overlap is positive by allocating a single input on a small
positive amount of counting measure. Write
$r(b)=\Pr_b(n\ne0)$. As $\int r\,d\nu\le s$, for each
$A>0$ the overlap is at most
$$
             As+\int_{b>A} b\,d\nu(b).
$$
Take $s\to0$ and then $A\to\infty$ to get zero. At finite $s$ the loss is at least
$$
 \frac12\int\operatorname{dist}
       (b,s^{-1}\{w\cdot n:n\in\mathbb Z_{\ge0}^d\})\,d\nu(b).   \tag{2}
$$
Indeed the allocated mass is at most one, so missed mass
dominates half the integrated absolute error. This bound is
strictly positive by local finiteness of attainable values and
absolute continuity on the positive axis.

On any compact interval of positive measure the number of
attainable values in a slightly larger interval is $O(s^r)$
for $s\ge1$. Write the weights in a rational basis with fixed
common denominator. Nonnegative counts are $O(s)$, so each
of the $r$ resulting integral coordinates is $O(s)$ too.
The union of intervals of radius $\epsilon s^{-r}$ around the
values therefore has small measure for small enough $\epsilon$,
by absolute continuity. This proves the rational rank lower
bound for each of the observations.

## Rounding with a lattice of weights

Write $w=g a$ with positive integers $a_l$ of gcd one. For
any allocation one can regard $a\cdot n$ as a single count
with total budget $s/g$. Thus $D_i(s/g)$ is a lower bound.
For that scalar problem the optimal count $q$ at site $b$
is $\lfloor sb/g\rfloor$, increased by one at the largest
fractional parts until $\int q\,d\nu=s/g$. Indeed each first
unit of count up to the floor gains $g/s$, and the next gains
the fractional part times $g/s$. There is no atom at a
positive fractional part by absolute continuity. The fractional
parts are integrable, so a threshold $t\in(0,1)$ exists by
continuity on that interval, with interpolation at a tie if
necessary. This is also the maximizing cut in the formula
for $D_i(s/g)$ in [[theory/models_computation/tao_power_rate/L15801_optimal_sampling_of_first_entries/_index|L15801]]. The high resolution argument
there forces all such thresholds to tend to $1/2$, since
$t(1-t)$ has a unique maximum.

For each sufficiently large $q$ take a distribution on integer
vectors $n$ with $a\cdot n=q$ whose mean is $gq\pi$. Choose
one integer solution, possible by the gcd. Express the
displacement from it to $gq\pi$ in a fixed real basis of the
kernel consisting of integer vectors. Independently round
these coefficients to adjacent integers preserving their means.
The distance of every outcome from $gq\pi$ is bounded by a
constant depending only on the basis, so positivity of $\pi$
ensures nonnegativity. At $q=0$ use the zero vector. At the
bounded remaining $q$ round each entry of $gq\pi$ directly,
again preserving its mean. The integrals of the resulting
counts are exactly $s\pi_l$. For the site, $b$ is bounded
away from zero on its positive support by the one-odd
witness in the proof of [[theory/models_computation/tao_power_rate/L15800_distribution_of_first_site_masses/_index|L15800]], so no small positive $q$ occur
eventually. This proves eventual equality there.

For either clock, the cost of the extra rounding is bounded by
$$
        O\left(\int_{0<b\le C/s} b\,d\nu(b)\right)
            =o(D_i(s))                                           \tag{3}
$$
for some fixed $C$. Indeed small positive $q$ requires
$1/4\le sb/g\le C'$ for all sufficiently large $s$, and even
losing the entire overlap there costs at most the integral.
For clarity put $V(t)=\nu\{b\ge1/t\}$. For these clocks $V(t)$
is asymptotic to a positive constant times $(\ln t)^\alpha$,
with $\alpha=1/2$ except that observation 3 with starting
interval $(0,b_0X]$ has $\alpha=3/2$. This follows by the
same Gaussian volume argument as in [[theory/models_computation/tao_power_rate/L15801_optimal_sampling_of_first_entries/_index|L15801]]. More
explicitly, with finite phase range the amplitude is
$A\exp(-u^2/2)$ on a fixed phase space with integrable
positive $A$ and a constant multiple of $du$.
The length above $1/t$ is $2\sqrt{2(\ln(t A))_+}$. With an
unbounded negative phase there is one further coordinate
$v\ge0$ with constant measure factor and multiplier $e^{-v}$.
The area above $1/t$ is $(4\sqrt2/3)(\ln(tA))_+^{3/2}$.
Both limits follow by domination using integrability of $A$
on finite measure. Layer integration now gives
$$
 \int_{0<b\le C/s} b\,d\nu
  =\frac{C}{s}\int_0^1\big(V(s/(Cu))-V(s/C)\big)\,du
  =o(V(s)/s).
$$
The integrand divided by $V(s)$ tends to zero and is bounded
by $O(1+|\ln u|^{3/2})$. This proves (3) since the clock
losses in [[theory/models_computation/tao_power_rate/L15801_optimal_sampling_of_first_entries/_index|L15801]] have order $V(s)/s$.

## Rounding without a lattice of weights

For any $\epsilon>0$ find $d$ linearly independent integer
vectors $v_j$ with $|w\cdot v_j|\le\epsilon$. Indeed two
weights have irrational ratio. Pigeonholing multiples modulo
one gives an integer vector $v$ with $0<w\cdot v<\epsilon$
after choosing the sign. Keep $v$ and subtract suitable
integer multiples of it from $d-1$ coordinate vectors completing
it to a real basis. These give the claim.

For each $b$ round the coefficients of $sb\pi$ in this basis
to neighboring integers preserving their means. When $sb$ is
above a fixed $C_\epsilon$, all resulting vectors $n$ are
nonnegative and $|w\cdot n-sb|\le d\epsilon$. On the
remaining sites round the original coordinates independently,
again preserving means. This uses exactly the required budgets.
The cost is bounded by
$$
   \frac{d\epsilon}s \nu\{b\ge C_\epsilon/s\}
        +\int_{0<b<C_\epsilon/s} b\,d\nu.
$$
For the site the second term is eventually zero. For the clocks
use (3) at each fixed $\epsilon$ and
$V(s/C_\epsilon)\sim V(s)$. Send $\epsilon$ to zero to obtain
the little-oh statement.

In the two-weight case assume the irrational ratio $w_1/w_2$
has partial quotients bounded by $K$. For $s$ large and small
fixed $\delta>0$ take the last two convergents with denominator
at most $\delta s$. Their denominators are at least
$\delta s/(K+1)^2$, by the recurrence for denominators. Their
numerator and denominator pairs give independent vectors
$(q,-p)$, each of size $O_w(\delta s)$ and with dot product
against $w$ of size at most $w_2/q=O_{w,K,\delta}(s^{-1})$.
These elementary properties follow by multiplying the matrices
with rows $(a_j,1)$ and $(1,0)$ of the continued fraction.
Consecutive columns have determinant of magnitude one and
the number lies between adjacent convergents, giving error at
most $1/(q q_{\rm next})$. Since the positive site amplitudes
have a fixed lower bound, $\delta$ may be chosen small enough
that all rounded vectors are nonnegative on them. Their scaled
error is $O(s^{-2})$. Together with (2) this proves the order.
For $\sqrt2$ the partial quotients after the integer part
are all two, by $1/(\sqrt2-1)=2+(\sqrt2-1)$.

## An exact clock constant under a power estimate

Assume that there are constants $C,\delta>0$ such that for
each sufficiently large real $R$ there are $d$ linearly
independent integer vectors $v_l$ with
$$
       \|v_l\|_\infty\le R,\qquad |w\cdot v_l|\le CR^{-\delta}.   \tag{4}
$$
The two-weight bounded partial quotient case just treated has
$\delta=1$. Write $S=\{w\cdot n:n\in\mathbb Z_{\ge0}^d\}$.
For $x>0$, let $l(x),u(x)$ be its adjacent lower and upper
elements in $S$, including equality. Put
$$
  E_t(x)=\min\big((1-t)(x-l(x)),\,t(u(x)-x)\big),\qquad
  J(w)=\max_{0\le t\le1}\int_0^\infty E_t(x)\frac{dx}x .
$$
In both clock experiments
$$
 D_{i,w,\pi}(s)\sim C_i J(w)\frac{(\ln s)^{\alpha_i-1}}s.         \tag{5}
$$
Use the parameters $a,b_0$ for the starting interval
$(a X,b_0 X]$. In experiment two take
$\alpha_2=1/2$, $C_2=\sqrt2 c\min(1,h)/3$, where
$h=\log_2(b_0/a)/\theta$ if $a>0$, and $\min(1,h)=1$
otherwise. In experiment three for $a>0$ use $\alpha_3=1/2$
and $C_3=\sqrt2 c h/3$. At $a=0$ use $\alpha_3=3/2$ and
$C_3=2\sqrt2 c/(3\theta\ln2)$. The proportions affect the
constant via the common normalization of the weights.

The rounding with preserved means applied at $x\pi$ with
$R=\epsilon x$ for a small fixed $\epsilon>0$ gives choices
on both sides of $x$ within $O(x^{-\delta})$, or an exact
choice. Thus $E_t(x)\ll\min(x,x^{-\delta})$ uniformly in $t$.
Continuity in $t$, finiteness of the integral and strict
positivity of the maximum follow, the last from $t=1/2$
on any interval between consecutive attainable values.

For any measurable $f$ with
$|f(x)|\le C'\min(x,x^{-\delta})$ one has
$$
 \frac1{(\ln s)^{\alpha_i-1}}\int f(sb)\,d\nu(b)
       \longrightarrow C_i\int_0^\infty f(x)\frac{dx}x ,          \tag{6}
$$
uniformly for fixed $C'$. To verify this, integrate in the
Gaussian coordinate first. In the variables of [[theory/models_computation/tao_power_rate/L15801_optimal_sampling_of_first_entries/_index|L15801]]
write it as $cu$, and write the amplitude as $Ae^{-u^2/2}$
on the positive support. In the last case of (5), include the
further factor $e^{-v}$ with $v=\ln b_0-z\ln2\ge0$ and measure
$dv/(\theta\ln2)$. On the finite remaining base $A$ is bounded
below by a positive constant, by the lower bound for $F$ and
the positive phase factors, and has finite integral. For fixed
$A$ the change of variable gives density with respect to $dx/x$
equal to
$$
 \sqrt2 c(\ln(sA/x))^{-1/2}
 \quad\text{or}\quad
 \frac{2\sqrt2 c}{\theta\ln2}(\ln(sA/x))^{1/2}
                 \quad(0<x<sA)
$$
respectively. The base measures are $\min(1,h)/3$ for the
periodized clock, $h/3$ for the bounded unfolded clock and
$1/3$ in the remaining case.

For exponent $-1/2$ on the logarithm restrict first to
$x\le\sqrt s$, where the normalized density is uniformly
bounded for large $s$. On $x>\sqrt s$ the integral after
normalization is bounded by a constant times
$s^{-\delta/2}\sqrt{\ln s}\sqrt{\ln s+|\ln A|}$, integrable
on the base and tending to zero in integral. For exponent
$1/2$ use the majorant $O(1+\sqrt{|\ln x|}+\sqrt{|\ln A|})$
after normalization. This proves (6) by dominated convergence
against the indicated envelope, including the uniformity.

For every admissible allocation the total scaled shortage
dominates total scaled oversupply. Weighting shortage by $1-t$
and oversupply by $t$ therefore gives
$$
       s D_{i,w,\pi}(s)\ge\max_t\int E_t(sb)\,d\nu(b).
$$
This and (6) give the desired lower bound.

For the upper bound fix large $K$. On $0<x=sb<K$ solve just
the scalar problem of rounding $x$ to $S$ with its total
preserved. At each $x$ choose $l(x)$ or $u(x)$ according
to the smaller cost in $E_t(x)$. Increase $t$ from zero to
one. Aggregate shortage increases continuously and aggregate
oversupply decreases continuously for $0<t<1$, by absolute
continuity, finite measure away from zero, and the lower
choice near zero. At the lower endpoint oversupply dominates
by monotone convergence, allowing infinity. At the upper
endpoint shortage dominates. Some cut thus gives equality.
The loss in these units is exactly
$\max_t\int_{sb<K} E_t(sb)\,d\nu$, by the lower bound applied
on that region. Use any representation of each chosen number
in $S$ to allocate types there.

The used count of every type is $o(s)$ because the total
weight assigned is $\int_{sb<K}sb\,d\nu=o(s)$ at fixed $K$.
Divide each remaining type budget by $\int_{sb\ge K}sb\,d\nu$
to obtain a vector $\pi'$ with $w\cdot\pi'=1$ tending to $\pi$.
At each remaining point round the vector $x\pi'$ using (4) with
$R=\epsilon x$ and the same mean preservation. For small fixed
$\epsilon$ and large $K$, the outcomes are nonnegative and have
weight within $O(x^{-\delta})$ of $x$ for each sufficiently
large fixed $K$ and $s\ge s_0(K)$. The implied constant is
independent of $K$, since we can take $s_0(K)$ so that
$\pi'_l\ge\pi_l/2$ for every $l$. This fills all budgets
exactly. By (6) the scaled
residual loss divided by $(\ln s)^{\alpha_i-1}$ has upper limit
$O(K^{-\delta})$. Send $K$ to infinity to prove (5).

## A scalar equivalent for every finite list

The clock formula has a version without a condition of
arithmetic approximation. Keep $E_t$ and put
$R_i(s)=\max_t\int E_t(sb)\,d\nu(b)$. For either clock
$$
      sD_{i,w,\pi}(s)=R_i(s)
                    \left(1+O_{w,\pi}\big((\ln s)^{-\alpha_i}\big)\right).
                                                                    \tag{7}
$$
Constants may depend on the fixed starting interval.
If $\int_1^\infty\operatorname{dist}(x,S)\,dx/x<\infty$,
formula (5) holds without (4). If that integral diverges,
the ratio of $sD_{i,w,\pi}(s)$ to $(\ln s)^{\alpha_i-1}$
tends to infinity.

### Uniform rounding from the mean gap on one scale

For $R$ larger than a fixed $R_*$ put
$$
      e_R=\frac1R\int_R^{2R}\operatorname{dist}(x,S)\,dx.
$$
The distance is at most $w_1$, and $e_R>0$. For any real
$u$ with $|u|\le H_0$ there is a signed integer vector $n$
of norm at most $H_1R$ with
$$
                    |w\cdot n-u|\le 16 e_R.
$$
Here $H_0$ can be any fixed constant on taking $R_*$ large
enough. In fact choose $z,z+u$ in $[R,2R]$ both within
$8e_R$ of $S$. This is possible by the integral bound as
the excluded total length is at most $R/4+2H_0$. Subtract
representations of nearest values in $S$. Their nonnegative
coordinates are individually $O_w(R)$.

Consequently any vector $v\in\mathbb R^d$ with all coordinates
at least $H_2 R$ is a convex combination of nonnegative integer
vectors $n$ with $|w\cdot(n-v)|\le 48e_R$. Here are details.
Use Euclidean norm, and let $P$ project orthogonally onto
$w^\perp$. For any vector $u'$ in this hyperplane of length
$H_3R$, round $v+u'$ to a nearest integer vector $z'$.
For each sign use the preceding result to correct $z'$ by
an integer vector approximating $w\cdot(v-z')\pm32e_R$.
The required $H_0$ depends only on $w,d$.

Choose $H_3>H_1+2\sqrt d$, then $H_2>2H_3$. The resulting
$n$ are nonnegative, with $w\cdot(n-v)$ of the chosen sign and
magnitude between $16e_R$ and $48e_R$. Also
$\|P(n-v)-u'\|<H_3R$. Given any nonzero real functional,
align $u'$ with its projected direction if nonzero, and choose
the sign to give a nonnegative contribution in the remaining
direction, positive when required. In dimension one just take
$u'=0$. Thus the functional is positive on some $n-v$.
The set of allowed integer choices within distance $2H_3R$ is
finite, proving the convex hull assertion by separation.
The combinations can be chosen measurably by enumerating
affinely independent tuples of integer points and using the
barycentric coordinates on the first eligible simplex. Indeed
an affine dependence permits deleting a positive coefficient
while keeping the same convex combination.

### Absorbing the remaining budgets

Take the best $e_R=e_*$ among dyadic $R\in[R_*,s^{1/4}]$.
The change of variable used in (6), restricted to a finite
positive amount of the base on which $A$ is bounded above
and below, gives
$$
 R_i(s)\ge\int E_{1/2}(sb)\,d\nu(b)
   \gg(\ln s)^{\alpha_i-1}\sum_R e_R
   \gg(\ln s)^{\alpha_i}e_* .                                   \tag{8}
$$
Indeed $E_{1/2}$ is half the distance to $S$, and the
logarithm in the density stays comparable to $\ln s$ on
all these disjoint intervals $[R,2R)$.

Perform optimal scalar rounding as in (5) on $b<\eta$ with
$\eta>0$ fixed so that
$\int_{b<\eta}b\,d\nu<\min_l(w_l\pi_l)/2$.
The type $l$ count used there is at most the assigned
weight divided by $w_l$, hence at most $s\pi_l/2$.
The remaining proportional budgets $\pi'$ all stay
bounded away from zero. For $b\ge\eta$
use the convex rounding with $v=sb\pi'$ at the chosen $R$.
It costs $O(e_*)$ in integrated unscaled units because that
region has finite measure. The lower part costs at most
$R_i(s)$, while the same scalar lower bound applies on the
whole space. Now (8) gives (7).

If the indicated integral diverges, so does the partial sum of
$e_R$ in (8). If it converges then
$e_*=o(1/\ln s)$ by using only the upper half of the dyadic
scales. For $x=sb\ge\sqrt s$ the convex rounding from $x\pi$
implies $E_t(x)\le48e_*$ simultaneously in $t$. The measure
there is $V(\sqrt s)=O((\ln s)^{\alpha_i})$. At smaller $x$
use (6) with the envelope $\operatorname{dist}(x,S)$ instead.
For $x\ge1$ the normalized density is dominated on the base by
$O(1+\sqrt{|\ln A|})$. Near zero the distance is at most $x$.
Dominated convergence therefore gives the limit uniformly
in $t$. For $x$ near zero, the factor involving
$\sqrt{|\ln x|}$ for exponent $1/2$ is harmless since
$\int_0^1\sqrt{|\ln x|}\,dx<\infty$. This proves (5)
in the claimed generality. The maximum defining $J(w)$
is positive by considering $t=1/2$ in the first gap.
It is infinite in the divergent case at the same $t$.

## All irrational pairs

Let $w_1/w_2=\alpha>0$ be irrational. Write $p_k/q_k$ for its
regular continued fraction convergents, omitting any initial
repetition of the denominator one. The constants below may
depend on the weights, proportions and fixed starting interval.
Then the integral criterion above is exactly
the Brjuno condition
$$
            \sum_k \frac{\ln q_{k+1}}{q_k}<\infty .              \tag{9}
$$
Consequently the leading equivalent (5) holds for both
clocks precisely under (9), with the interpretation that if
(9) fails the ratio to $(\ln s)^{\alpha_i-1}/s$ tends to
infinity.

For the site alone put $D(s)=D_{1,w,\pi}(s)$ and
$\Lambda=\limsup_k(\ln q_{k+1})/\ln q_k\in[1,\infty]$.
Then
$$
 \liminf_{s\to\infty}\frac{-\ln D(s)}{\ln s}=1+1/\Lambda,\qquad
 \limsup_{s\to\infty}\frac{-\ln D(s)}{\ln s}=2,                \tag{10}
$$
using $1/\infty=0$. In particular $D(s)\asymp s^{-2}$
holds exactly for bounded partial quotients.

For the proof let $S=\{w_1 n+w_2 m:n,m\ge0\text{ integers}\}$.
Use
$$
       e_R=R^{-1}\int_R^{2R}\operatorname{dist}(x,S)\,dx.
$$
There are fixed $C>1>c>0$ for which
$$
 \begin{array}{ll}
   e_R\ll 1/q_k       & (R\ge Cq_k),\\
   e_R\gg 1/q_k       & (1\le R\le c q_{k+1}) .
 \end{array}                                                     \tag{11}
$$
It suffices throughout to treat all sufficiently large $k$.
For the first estimate, the fractional parts $n\alpha$ for
$0\le n<q_k$ are within $1/q_{k+1}$ of the grid
$n p_k/q_k\bmod1$, which is a permutation of the full grid.
For $x\ge C q_k$ choose $n$ closest on this grid to $x/w_2$
modulo one. Rounding $x/w_2-n\alpha$ to an integer gives a
nonnegative $m$ when $C$ is large enough, and total error
$O_w(1/q_k)$.

For the second estimate, a nearest value of $S$ to a point of
$[R,2R]$ has $n\le(2R+w_2)/w_1\le C_0R$. Thus its distance to
the lattice $(w_2/q_k)\mathbb Z$ is at most
$C_0w_2R/(q_k q_{k+1})$ using
$|\alpha-p_k/q_k|\le1/(q_kq_{k+1})$. For $c$ sufficiently small
this is at most $1/16$ of the spacing. An absolute positive
fraction of $[R,2R]$ has distance at least a quarter spacing
from the lattice, proving the lower estimate. The dyadic sums
of $e_R$ and the distance integral above converge together. Group
the dyadic $R$ between $Cq_k$ and $Cq_{k+1}$ for the upper
estimate and between $c q_k$ and $c q_{k+1}$ for the lower.
The number in a group is $\log_2(q_{k+1}/q_k)+O(1)$.
Because $q_{k+2}\ge2q_k$, both $\sum 1/q_k$ and
$\sum(\ln q_k)/q_k$ converge. This gives (9).

For the site take $R=\epsilon s$ with a sufficiently small
fixed $\epsilon>0$. Every positive site's amplitude $b$ is at
least a fixed $b_*>0$. The vectors $sb\pi$ therefore satisfy
the coordinate lower bound $H_2R$ in the convex rounding lemma
above. Applying that lemma and integrating over the finite
site measure gives $D(s)\ll e_R/s$. Hence
$$
               D(s)\ll (sq_k)^{-1}\qquad(s\ge C' q_k).          \tag{12}
$$
For a matching lower bound take a compact interval of positive
amplitudes having positive counting measure. On it, any nearest
value of $S/s$ uses $n=O(s)$ for $s\ge1$. All such values lie
within a fixed small fraction $\delta$ of a spacing of the
lattice $(w_2/(s q_k))\mathbb Z$ whenever $s\le c' q_{k+1}$,
on taking $c'$ small enough depending on $\delta$. The union
of neighborhoods of twice that radius around these lattice
points occupies $O(\delta)$ length on the compact interval.
Absolute continuity leaves a fixed positive counting measure
off these neighborhoods. Formula (2) gives
$$
             D(s)\gg(sq_k)^{-1}\qquad(1\le s\le c' q_{k+1}).
                                                                    \tag{13}
$$
The rank bound also gives $D(s)\gg s^{-2}$ at every large $s$.
Apply (12) on $C' q_k\le s<C' q_{k+1}$ for the lower bound on
the exponent in (10), and on $s=C' q_k$ to attain exponent two.
Use (13) at $s=c' q_{k+1}$ along the subsequence defining $\Lambda$
for the other direction. The bound $D(s)=O(s^{-2})$ forces
$q_{k+1}/q_k$ bounded by (13). Conversely bounded ratios suffice
by (12), and are equivalent to bounded partial quotients by
the denominator recurrence.

## The maximizing threshold in the finite-integral case

For any finite list whose distance integral converges, enumerate
the consecutive distinct values $l<u$ of $S$, beginning at zero.
Put $m_t=(1-t)l+tu$. Direct integration over a gap yields
$$
 \int_l^u E_t(x)\,\frac{dx}x
       =(1-t)l\ln l + t u\ln u -m_t\ln m_t ,                  \tag{14}
$$
with $0\ln0=0$. Each term is strictly concave in $0<t<1$
and the sum converges uniformly by $E_t\le\operatorname{dist}(x,S)$.
Thus $J(w)$ is the value of a strictly concave function at its
unique maximizing argument $t_*$. This argument satisfies
$$
                    1/e<t_*<1/2.
$$
Indeed the derivative on a gap divided by $u-l$ equals
$\frac1{u-l}\int_l^u\ln x\,dx-\ln m_t$. It is strictly negative
at $1/2$ by strict concavity of $\ln$. At $1/e$ it is zero for
$l=0$ and positive otherwise. To see this, the function
$G(a)=\exp(\int_0^1\ln(a+x)\,dx)$ satisfies $G(0)=1/e$ and
$G'(a)=G(a)\int_0^1(a+x)^{-1}\,dx>1$ for $a>0$ by strict
arithmetic-geometric mean. Take $a=l/(u-l)$. Termwise
differentiation on compact interior $t$-intervals is justified
by bounding each derivative by a constant times its uniformly
summable maximum via concavity and the zero endpoint values.
