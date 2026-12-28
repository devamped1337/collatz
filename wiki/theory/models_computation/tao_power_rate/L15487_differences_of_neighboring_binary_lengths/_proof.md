---
name: theory/models_computation/tao_power_rate/L15487_differences_of_neighboring_binary_lengths/_proof
desc: |
  Compare the two corrections through their predicted arrival
  counts. Conditional moment bounds give the whole-octave
  limits. A strictly increasing ratio of Gaussian integrals
  detects an additional cycle.
created: 2026-12-26T08:44:06Z
updated: 2026-12-26T08:44:06Z
---

# theory/models_computation/tao_power_rate/L15487_differences_of_neighboring_binary_lengths/_proof

***

Proof of [[theory/models_computation/tao_power_rate/L15487_differences_of_neighboring_binary_lengths/_index|the length differences]].
We use the [pair estimates](pair.md), including (1)–(3)
there. The one-step calculation is [here](increments.md)
and the two finite tests are [here](tests.md).

## 1. Products on the paths

Every component is invariant and has a natural density $d_C$
by [[theory/models_computation/tao_power_rate/L14130_first_hits_and_masses_of_tilted_minima/_index|L14130]].
These densities sum to one since the limiting measure there
is a probability on the integers. Each is positive. Every
path contains an odd site $z$ prime to three after its first
odd departure. All visitors to that $z$ are in its component,
and [[theory/models_computation/tao_power_rate/L13795_explicit_first_visit_bound/_index|L13795]]
gives a positive lower density of visitors by taking modulus
one with $z$ fixed.

At an even departure $2^tT^t y$ stays unchanged on advancing
the date. At an odd departure it updates by $\mathcal R$.
Thus $\mathcal R^j(y)=2^tT^t y$ whenever $J_t(y)=j$.
The odd part $z_j(y)$ of this iterate is the next odd site.
Consequently
$$
 F_j(y)=\log\frac{\mathcal R^j(y)}{3^j y}
        =\sum_{i<j}\log\left(1+\frac1{3z_i(y)}\right).
$$
Each summand belongs to $(0,c]$. On a cycle the mean per odd
departure is $p_C/q_C-\theta=ca_C$ by taking the product over
a lap. It is $c$ at one and at most $\log(10/9)<c$ on any
other cycle.

Write $r_0(y)$ for the first index with $z_{r_0}$ periodic,
infinity on escape. Uniformly in $j,y$,
$$
 F_j(y)=ca_{C(y)}(j-r_0(y))_++O(1),                         \tag{4}
$$
with zero main term on escape. Indeed any segment of distinct
sites contributes $O(1)$, and the part from sites above $K$
contributes $O(K^{-\eta})$ for an absolute $\eta>0$ by
dyadic summation of the elementary occupation bound in
[[theory/g2_divergence/L14150_occupation_of_distinct_orbit_segments/_index|L14150]].
Use this on the transient and on one lap with the endpoint
omitted. The incomplete lap and its length times the mean
are both bounded by the full lap contribution. This is the
argument of `lap_correction` in the paper's
`paper/parts/p01_one_random_start/critical_time.tex`.

The escape mark $r=F_\infty(y)$ therefore exists on escape.
Replace it there by $F_\infty$ from the first site in $[1,K]$,
or zero on a miss. This is a function of the label in
[pair estimates, Section 3](pair.md), with uniform error
$O(K^{-\eta})$. The limiting measure $\nu$ exists on the
escape part of the octave, by uniform approximation against
continuous tests on a compact interval of marks. Its total
mass is $e$. On $A_X$ we may likewise use these marks jointly
with (3) and the angle. The two rows have independent limiting
marks, with each mark associated to its own component. For a
single periodic phase below we need conditioning only on the
two components and the scaled counts.

The mark is supported on $[0,\log(7/6)]$. To see this, in
[[theory/g0_cycles/L13889_distinct_odd_product/_proof|the proof of L13889]],
“After the second cut” gives arrival at one from every odd
site below $2^{24}$. Escape stays above that cut, so the
natural log of the product on any prefix is below $1451/10000$
by the estimate **before** the second cut. Use
$\ln(7/6)\ge1/6-1/72>1451/10000$. These uses retain the
finite checks in that proof as inputs. If $e>0$, choose
an odd $z$ prime to three on any escape. The positive lower
density of visitors to $z$ gives positive density on each
large octave by the single-target limit of L14130. Thus
the limiting measure has positive mass on
the closed interval $r\ge\log(1+1/(3z))$. Hence
$\kappa=\int 2^{-r}\,d\nu(r)$ satisfies $0<\kappa<e$
in this case.

## 2. Two arrivals

Work conditionally on $A_X$. For each ordered row write
$j_i^*=N/2+WB_i/c$ as in the pair estimates. On its cyclic
part,
$$
                  r_0(y_i)=j_i^*+o_{\Pr}(W).
$$
For the upper bound, a visit to $[1,K]$ within $\epsilon W$
of the predicted count suffices up to an additive constant
depending on $K$. There are only finitely many cyclic starts
in this set and each takes finitely many further odd steps
to arrive. Use the visit conclusion of the pair estimates
and then decrease $\epsilon$. For the lower bound first
retain finitely many cyclic components carrying all but
arbitrarily small cyclic mass. Their odd cycle sites are
bounded. Through the crossing in (2) of the pair estimates
all sites exceed this bound outside negligible probability,
and that crossing count is $j_i^*+o(W)$. The same argument
gives the lower bound even if the first periodic odd site
occurs just after the crossing without another odd departure.

On either row before its predicted count by at least
$\epsilon W$, (2) gives $F_j,F_{j+1}=o_{\Pr}(1)$ there.
On the escaping part after the predicted count by at least
$\epsilon W$, both corrections are $F_\infty+o_{\Pr}(1)$.
Indeed take a bounded visit within $\epsilon W/2$ of the
prediction. The remaining number of odd departures tends
to infinity, so the sum of the terms still omitted tends
to zero on each of the finitely many escaping paths from
the visited set. The excluded probability can be made
arbitrarily small. Throughout, errors on a specified event
bound the probability of that event and a large error together.

Fix a deterministic sequence of counts with
$u_j=(j-N/2)/W\to u$ finite. Using (3) and (4),
$$
 (F_j(y_+),F_j(y_-))/W
   \Longrightarrow
 (a(cu-G-R)_+,b(cu-G+R)_+).                                 \tag{5}
$$
Here $a,b$ are independent component slopes and $G,R$
are independent of them. Their use in the display does
not require the cycle phases. The log ratio of initial
starts and the change from flooring cost $O(1)$ in the
length difference. The positive part of the difference
on the right of (5) is
$$
 \mathbf1_{\{a>b\}}\big((a-b)(cu-G)-(a+b)R\big)_+ .
$$
Indeed for $cu-G\le R$ the first term in (5) vanishes.
Otherwise both ramps are positive before multiplication
by the slopes.

## 3. Passing to whole-octave moments

First suppose $j\ge N/2-B^{0.6}$. Off $A_X$ the rows agree
in counted site at $m$. Except at probability smaller than
every inverse power of $B$, both counts there are below $j$
by (2). Thus the lifts agree exactly from count $j$ onward.
For either row, on the good set of (2), the increment bound
on $F_j$ gives
$$
 0\le F_j(y_i)\le \big(c(j-N/2)-WB_i\big)_++O(B^{0.475}).
$$
Consequently for bounded $u_j$ the scaled lengths after
subtracting $B+\theta j$, divided by $W$, have bounded
conditional moments of every fixed order by (3) and its
moment bound. On the discarded sets the crude $F_j\le cj$
suffices since the scaled error is polynomial in $B$ and
$\Pr_X(A_X)$ has order $1/W$. This proves convergence of
the stated moments by uniform integrability and multiplication
by $W\Pr_X(A_X)$. It holds along every sequence with $u_j$
converging to a finite $u$. Continuity of the limiting
expectations gives uniformity on compact intervals.

If $u_j\to-\infty$ in the same range, the positive-part
bound tends to zero after division by $W$ in every fixed
conditional moment by the same bounds. For $u_j\to+\infty$,
put $h=j-N/2$. Equation (4) and the entrance estimate give
$F_j(y_i)/h=ca_{C(y_i)}+o_{\Pr}(1)$ on survival. The envelope
divided by $h$ gives the moment bounds also in this case,
since $j/h=1+O(\sqrt N)$ even for arbitrarily large counts.
This ratio controls the whole error on discarded sets.
Thus $W h^{-p}\mathbb E_X|D_j|^p$ has the stated limit.

For $j<N/2-B^{0.6}$, both $j,j+1$ are before the counts
in (2) except for negligible probability. The two log
readings at either index differ by
$O(X^{-1}+B2^{-B^{1/4}/2})$ there. To differ after flooring,
$\log x+\theta j$ or $\log x+\theta(j+1)$ must be within this
order of an integer. The probability is bounded by a constant
times the same error by counting in the octave. This is
uniform in $j$ and the readings are polynomially bounded,
which finishes the negative end. Taking $p=1/2$ gives the
vanishing square-root moment for $(j-N/2)_+=o(N)$ by taking
subsequences of $u_j$ on the extended real line.

## 4. Strict comparison of the normalized readings

Put $\lambda=(a+b)/(a-b)$ on $a>b$. For $p>0$ the
oriented limit is
$$
 H_p(u)=A\mathbb E[\mathbf1_{\{a>b\}}(a-b)^p T_{p,\lambda}(u)] .
$$
For $p=1$, bounded difference quotients and zero probability
of a threshold tie imply
$$
 H_1'(u)=Ac\mathbb E[\mathbf1_{\{a>b\}}(a-b)T_{0,\lambda}(u)] .
$$
These functions are continuous. For $p\ge0$ the expression
$T_{p,1}$ is strictly positive at every finite $u$.

Write $f_p(s)=\int_0^\infty z^p\phi(s-z)\,dz$, with $\phi$
the standard normal density. Its logarithmic derivative
is strictly decreasing. For $p>0$ integrate by parts to get
$f_p'/f_p=p\mathbb E_s(1/z)$ under density proportional to
$z^p\phi(s-z)$ on $z>0$. When $s$ increases this density
is tilted by a strictly increasing exponential in $z$.
The mean decreases strictly. For $p=0$, $f_0'/f_0$ is the
reciprocal of $\int_0^\infty e^{sz-z^2/2}\,dz$, giving
the same monotonicity.

For $\lambda>1$ the ratio $T_{p,\lambda}(u)/T_{p,1}(u)$
is the expectation of
$\lambda^{-2}\exp((1-\lambda^{-2})r^2/2)$ under density
proportional to $r e^{-r^2/2}f_p(cu-r)$ on $r>0$.
Indeed the function averaged is the density ratio of
$\lambda R$ to $R$. It increases strictly in $r$. For
$v>u$ the tilt $f_p(cv-r)/f_p(cu-r)$ also increases
strictly by the logarithmic derivative calculation.
Both strict mean comparisons follow by writing covariance
as half the expected product of differences on two
independent copies. All products are integrable by their
defining integrals. The ratio therefore increases strictly
in $u$ for $\lambda>1$, and equals one for $\lambda=1$.

For completeness its endpoint limits are $\lambda^{-2}$
and one. At the positive end divide both integrals by
$(cu)^p$ and use dominated convergence. At the negative
end put $t=-cu$ and substitute $r=s/t$ in the density of
$\lambda R$ and $z=y/t$ in $f_p$. Then
$$
 T_{p,\lambda}(u)=\frac{\phi(t)}{\lambda^2t^{p+3}}
 \int_0^\infty\!\!\int_0^\infty
 sy^p e^{-s-y}
 \exp\left(-\frac{(s+y)^2+s^2/\lambda^2}{2t^2}\right)\,dy\,ds .
$$
The integral tends to $\Gamma(p+1)$ by domination. All
ratios are bounded by one since $\lambda R\ge R$. Thus
the endpoint limits pass through the slope average. The
increase of the normalized reading between the two ends
is
$$
 4A\mathbb E\left[\mathbf1_{\{a>b\}}
       \frac{(a-b)^{w_p}ab}{(a+b)^2}\right],
 \qquad w_p=p\ (p>0),\qquad w_0=1,
$$
with the integrand set to zero off $a>b$.
A strictly increasing term occurs precisely for $a>b>0$,
of positive probability exactly when there is an additional
cycle. Without one the sole contributing pair of slopes
is $1,0$, of mass $de$. In all cases a second component
gives positive probability to $a=1>b$, hence a positive
reading even at a fixed negative value of $u$.
