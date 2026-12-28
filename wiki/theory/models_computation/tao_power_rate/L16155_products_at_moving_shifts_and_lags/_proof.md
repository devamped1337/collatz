---
name: theory/models_computation/tao_power_rate/L16155_products_at_moving_shifts_and_lags/_proof
desc: |
  Restrict to permanent disagreement. Approximate late rows
  by fixed periodic words and translated rotations, and
  average their products on every lag interval.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16155_products_at_moving_shifts_and_lags/_proof

***

Use the notation of [[theory/models_computation/tao_power_rate/L16155_products_at_moving_shifts_and_lags/_index|L16155]].
The probability inputs are separated by shift in Sections 1
and 2. Only the extension to general shifts uses the rational
Subspace Theorem at the three stated places.

## 1. Surviving pairs and the early counts

Write $\tau$ for the first shortcut date of both equal sites
and equal odd counts, with $\tau=\infty$ on failure. Set
$\gamma=c/2$,
$$
 m=\lfloor(B-B^{0.90})/\gamma\rfloor,\qquad
 m'=m-\lceil4B^{0.60}\rceil.
$$
For the unit shift use [[theory/models_computation/tao_power_rate/L16115_delayed_pair_restart/_index|L16115 (1)]].
For the general shift apply the integer law of
[[theory/models_computation/tao_power_rate/L15410_oriented_splits_and_lifetimes/_index|L15410]]
to two rows at $0,k$. Its size parameter $1+\log(1+k)$ is
$o(N)$, and its range constant is $C_k\sqrt\pi/2$.
Both give
$$
 \Pr(\tau>m')\sim\Pr(\tau=\infty)\sim C_k/\sqrt N .              \tag{3}
$$
The fair limits are finite. They are at least one before
multiplication by $2/\sqrt\pi$. Indeed the first differing
low bit makes the counts differ by one. Each row's next
parity is fair given the common bits read so far, because
its unread slope is odd. Thus the count difference is a
martingale and its mean absolute value is nondecreasing.

By [[theory/models_computation/tao_power_rate/L16115_delayed_pair_restart/_proof|L16115, Section 3, bounded visits and high prefixes]],
outside a set of probability smaller than any inverse power
of $B$, both rows satisfy
$$
 |J_t-t/2|\le B^{0.51},\qquad T^t y\ge2^{B^{0.90}/2}
 \quad(0\le t\le m).
$$
Use the one-row bound, translating the sampled interval
at cost $O(k/X)=X^{-1+o(1)}$.

At an even departure $2^t T^t y$ stays fixed and at an odd
departure it updates by $R$. Thus $R^{J_t(y)}(y)=2^t T^t y$.
Writing $u_i$ for the odd part of $R^i(y)$ gives
$$
 F_j(y)=\log\frac{R^j(y)}{3^j y}
       =\sum_{i<j}\log\left(1+\frac1{3u_i}\right).
$$
These $u_i$ are precisely the successive odd shortcut sites.
Through $J_m$ the corrections are $O(B2^{-B^{0.90}/2})$.
For each $0\le i\le N$, the probability that $\log x+i\theta$
lies within $a$ of an integer is $O(a+1/X)$, by counting
in the octave. Use $a$ a sufficiently large constant times
$k/X+B2^{-B^{0.90}/2}$ and sum over $i$. All floors up to the
smaller of the two $J_m$ then agree outside another error
smaller than every inverse power.

In particular the bits agree before $m/2-B^{0.60}$ on this
event. If $\tau\le m'$, the lifts agree from the common
count at $m'$ onwards. This count is less than $m/2-B^{0.60}$
for large $B$. Thus the whole product sum vanishes on these
pairs. Finite $\tau>m'$ costs $o(C_k/\sqrt N)$ by (3).
Writing $\mathbb E_\infty$ for conditioning on permanent
disagreement, the left side of (1) is consequently
$$
 \frac1N\mathbb E_\infty\sum_{r\le i<N-h}V_iV_{i+h}+o(1),         \tag{4}
$$
uniformly in $h$. Each product has magnitude at most one
because $3<R(y)/y\le4$. The good early event still has
conditional probability tending to one by (3).

## 2. Clocks, phases, and escape corrections

For $k=1$ use L16115 (2)–(3). For general $k$ use
[[theory/models_computation/tao_power_rate/L15409_permanent_disagreement_at_all_shifts/_index|L15409 for labels]]
and [[theory/models_computation/tao_power_rate/L15412_arrival_times_and_meeting_lags/_index|L15412, Section 1 for visits]]
on the same two rows under $\tau=\infty$. The first visits
through $K_0$, meaning to $\{1,\ldots,K_0\}$, have counts
$N/2+o_{\Pr}(N)$, taking $X$ to infinity first and then
$K_0$. Here absence counts as an error. In fact the predicted
counts in the two laws are
$$
 N/2+(J_m(y)-m/2)/\gamma
$$
up to errors $o_{\Pr}(\sqrt N)$ in those limits. Section 1
bounds the displayed correction by $O(B^{0.51})$ with
conditional probability tending to one. This step does not
require a centered normal limit at the larger shifts.

Each component under meeting at arbitrary dates has positive
natural mass, and these masses sum to one by L16115. Fix
finitely many cyclic components retaining all but an arbitrarily
small cyclic mass. On each such cycle $A$ of odd period $q_A$
choose a reference odd site. Record the negative of the count
to that reference modulo $q_A$, well defined since subsequent
meetings differ by whole laps. Each odd departure advances
the recorded phase by one. Thus after entry the bit at
index $i$ is read at this phase plus $i$ from the reference
word. The multiplication factor over a lap of $q_A$ odd steps
is $2^{n_A}$ for shortcut period $n_A$, so the bit word is
periodic and $\lambda_A=2-n_A/q_A$ by summing the floors.

On escape the odd sites are distinct, and the elementary
occupation bound of [[theory/g2_divergence/L14150_occupation_of_distinct_orbit_segments/_index|L14150]]
gives $O(Y^{1-\eta})$ shortcut sites up to $Y$ for an absolute
$\eta>0$. Sum over dyadic bands with weight $O(1/Y)$.
Then $F_j$ increases to a bounded limit $F$, and the contribution
from sites above $K_0$ is $O(K_0^{-\eta})$. Approximate $F$
by the future correction from the first visit through $K_0$,
taking zero on no visit. The error is uniformly $O(K_0^{-\eta})$.
This approximation takes finitely many values.

On one row use a finite label consisting, according to type,
of the chosen cycle and phase, an omitted cycle symbol, or
the escape symbol with its approximating value. Above $K_0$
this label evolves by a fixed permutation on odd steps and
is unchanged on even steps. Thus L16115 gives a natural law
with uniform cycle phases, also the octave law by subtraction.
On escape the uniformly good finite approximations imply the
weak limit $\mu$ by testing continuous functions on a fixed
compact interval. For $k=1$, L16115 gives two independent
limiting draws of the label under $\tau=\infty$. For general
$k$, use L15409 with first entries through $K_0$. On an entry
leading to a retained cycle add its count to the count from
that site to the reference and negate modulo $q_A$. With
no entry take the same negative count difference at a meeting
with the reference. The odd-count quotient kills the period
vector as required there. All other labels are projections
of the entry or no-entry data. Hence the same independent
draws apply. The convergence for each fixed finite label
is in total variation.

## 3. Products on the late interval

Put $f(s)=\mathbf1_{\{\{s\}<c\}}$, where the inner braces
mean fractional part. Fix a small $a>0$. The terms with
$i<N/2+aN$ in (4) cost at most $a+o(1)$ by Section 1.
For later dates replace each cyclic row by its phase word
and each escaping row by
$$
 f(\log x+i\theta+F(y)).
$$
Here are the error bounds. With conditional probability
arbitrarily close to one, both first visits through a
sufficiently large fixed $K_0$ have count below $N/2+aN/2$.
Each visited site has a fixed continuation, so by $N/2+aN$
a cyclic continuation has entered its cycle. On all escaping
continuations from these finitely many sites, the error of
$F_i$ and $F_{i+1}$ relative to $F$ tends uniformly to zero
at these dates. The unperturbed floor increment gives exactly
the bit $f$. Errors can change it only near a seam at zero
or $c$, allowing also the difference $\log(1+k/x)=o(1)$.

We use the following uniform interval estimate. For irrational
$\alpha$, a sum of arc indicators along $s+i\alpha$ on any
interval of at most $N$ indices equals its length times the
arc length, up to $o(N)$ uniformly in $s$, the interval,
and the arc. Indeed take arbitrarily large coprime $p,q$
with $|\alpha-p/q|<q^{-2}$ by pigeonholing fractional
multiples and reducing. Blocks of $q$ points are within
$1/q$ of translated uniform grids. The error is
$O(N/q+q)$, and $q$ can be taken large after the limit in
$N$. This applies to a bounded number of arcs and also to
each fixed arithmetic progression, using its step times
$\theta$.

Consequently the rotation replacements change $o(N)$ bits
on the retained events. Replacing $F$ by its finite approximation
changes at most $O(K_0^{-\eta}N)+o(N)$ more. A changed bit
affects at most two products at any given lag. Sending $X$,
then $K_0$ and the finite cyclic selection to their limits,
and $a$ to zero, permits these replacements with $o(1)$ error
in (4). Equivalently, fix all cutoffs first with arbitrarily
small allowed error and use the estimates below before
removing them.

The remaining number of terms is $(N/2-h)_++O(aN+1)$.
Each self product of a cyclic row averages to $R_A(h)$
up to $O(q_A)$ error in the sum. On an escaping row the
self product averages to $K(h\theta)$, since $K$ is the
overlap of two arcs of length $c$. The error in the sum is
$o(N)$ even for a varying lag by the uniform interval estimate.
For a cyclic and an escaping row the cross average is
$c\lambda_A$ by the same estimate on the residue classes
modulo $q_A$. For two escaping rows with approximations
$u,v$ the cross average is $K(h\theta+v-u)$. All dependence
on the initial angle has disappeared in these estimates.
For two cyclic rows take expectation using the independent
uniform phases, including when the components agree. This
gives the cross average $\lambda_A\lambda_{A'}$. Total
variation at the fixed truncation permits any bounded function
of the changing phase indices and lag. Finally $K$ is Lipschitz,
so passing from approximate marks to the true law is uniform
in $h$. The two self terms minus the two cross terms give
$2G(h)$ times the retained length divided by $N$ in (4).
This proves (1).

## 4. Two escaping rows and the sign at lag two

Set $\delta=1-2c$ and $b=136923/1000000$. By
[[theory/g0_cycles/L15502_cycles_and_escaping_components/_index|L15502 for an escaping path]],
$0\le F_i\le F<b<\delta$. Indeed $5/12>c$ since
$3^{12}>2^{19}$. For two escaping starts as in the statement,
take the smaller log as origin. At every index the two log
corrections, including the initial difference, lie in one
interval $[0,w]$ with $w<\delta$. A bit difference requires
one of the two corresponding floors to differ. The uncorrected
phase must therefore be within $w$ immediately before zero
or $c$. Translation by $2\theta$ modulo one adds $\delta$.
It moves these two arcs off their union since
$\delta<c-\delta$ and $\delta<1-c-\delta$. Here $c>2/5$
by $3^5<2^8$. This proves individual vanishing.

For the integral in $G(2)$ we have $|u-v|\le b<\delta$
and $\delta+b<2\delta<c$, so $K(2\theta+u-v)=c-\delta-u+v$.
Its integral is $e^2(3c-1)$. The cycle of one has zero bits.
Every other cycle has odd sites at least 17, since starting
at any odd number through 15 leads to one by direct iteration.
Hence its factors lie in $(3,52/17]$, precluding two adjacent
ones or three zeros by the growth in two or three steps.
The outside product on each triple is the number of ones
minus one. Thus $R_A(2)=3\lambda_A-1$ on these cycles,
proving (2).

For strict positivity, let $Z$ equal $\lambda_A$ on a cycle
basin and $c$ on escapes, with the natural masses. Equation
(2) equals
$$
 \operatorname{Var}(Z)+
 \sum_{A\text{ extra}}d_A(3\lambda_A-1-\lambda_A^2)
 +e(1-e)(3c-1-c^2).
$$
We have $23/60<2-\log(52/17)\le\lambda_A<c$ on extra cycles
by $52^{60}<17^{60}2^{97}$. The increasing polynomial
$3z-1-z^2$ is positive at $23/60$. Since the basin of one
has positive mass, any extra cycle or escape makes the
expression strictly positive. If there are none all terms
vanish.
