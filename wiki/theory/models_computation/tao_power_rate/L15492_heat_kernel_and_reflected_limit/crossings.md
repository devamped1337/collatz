---
name: theory/models_computation/tao_power_rate/L15492_heat_kernel_and_reflected_limit/crossings
desc: |
  Identify the law of the killed potential at both terminals.
  Compare counts of successful departures with counts on time
  grids to control excursions of the logarithmic height.
created: 2026-12-26T08:46:59Z
updated: 2026-12-26T08:46:59Z
---

# theory/models_computation/tao_power_rate/L15492_heat_kernel_and_reflected_limit/crossings

***

We finish [[theory/models_computation/tao_power_rate/L15492_heat_kernel_and_reflected_limit/_index|L15492]].
Use the notation and equation numbers of
[[theory/models_computation/tao_power_rate/L15492_heat_kernel_and_reflected_limit/_proof|the proof]]. In particular $p>0$ is fixed.

## 1. Boundary charges

For $0<a<b$ fixed put $A=\{z\le a\}$, $D'=\{z\ge b\}$ within
the component or fixed piece under study. Let $h$ be the
strip minimizer, $H$ its linear comparison profile, and
$C_{ab}=\mathcal E(h)$ the unscaled conductance. By
[[theory/models_computation/tao_power_rate/L15491_resistance_to_a_high_boundary/_proof|L15491 (11),(12)]]
we have $L_N C_{ab}\to1/(b-a)$, and the trial $f_{ab,N}$
approximates $h$ in scaled energy with positive excess over
$H(z)$ tending to zero in second norm. The fixed-cut case is
covered by [[theory/models_computation/tao_power_rate/L15491_resistance_to_a_high_boundary/pieces|L15491, pieces §1]].

First we prove
$$
 \mathcal E_N(h,u_p)\longrightarrow
          \frac{e^{-pa}-e^{-pb}}{b-a}.                         \tag{7}
$$
Replace $h$ by $f_{ab,N}$ at cost $o(1)$ in the mixed energy
by Cauchy and the bounded scaled energy of $u_p$. Then (1)
and (2) give lower limit at least
$$
 p-p^2\int_0^\infty H(v)e^{-pv}\,dv
       =\frac{e^{-pa}-e^{-pb}}{b-a}.
$$
The sign in (1) after solving for mixed energy is the reason
positive excess suffices here.

For disjoint closed strips $[a_i,b_i]$ let $h_i$ be their
minimizers and $w_i=e^{-pa_i}-e^{-pb_i}$. Their edge gradients
have disjoint supports for large $N$. The lower bound gives
$$
 \limsup_N\mathcal E_N\left(u_p-\sum_i w_i h_i\right)
 \le p/2-\sum_i w_i^2/(b_i-a_i).
$$
The right side can be made arbitrarily small by taking a fine
partition of a long interval with sufficiently short gaps,
since $\int_0^\infty(pe^{-pv})^2\,dv=p/2$. Require each strip
strictly inside $(a,b)$ or disjoint from $[a,b]$, losing
arbitrarily little. In the former case $h_i-h$ vanishes on the
two terminals of $h$, so $\mathcal E_N(h,h_i)=L_N C_{ab}$.
In the latter case it is the mixed energy that vanishes, by
disjoint gradients. The sum of $w_i$ on the interior strips
tends to $e^{-pa}-e^{-pb}$. Cauchy gives (7).

For integers $k\ge1$ we also have
$$
 \mathcal E_N(u_p^k-u_{kp})\longrightarrow0 .                   \tag{8}
$$
For $x,y\ge0$ Cauchy's inequality applied to the integral
of $k t^{k-1}$ between $x$ and $y$ gives
$$
 (x^k-y^k)^2\le
 \frac{k^2}{2k-1}(x-y)(x^{2k-1}-y^{2k-1}).
$$
Sum edgewise and apply (1) with $f=u_p^{2k-1}$. Since $u_p$
lies in $[0,1]$, (2) gives
$$
 \limsup_N\mathcal E_N(u_p^k)
 \le \frac{k^2}{2k-1}\left(p-p^2\int_0^\infty e^{-2kpv}dv\right)
 =kp/2 .
$$
By (1) for $kp$ with $f=u_p^k$ the mixed energy tends to
$kp-(kp)^2\int_0^\infty e^{-2kpv}dv=kp/2$. This equals the
limiting energy of $u_{kp}$ and proves (8).

For $y\in A$ let $q_A(y)$ be the probability of hitting $D'$
before the next visit to $A$, and let $q_{D'}$ have the
opposite meaning on $D'$. A hold counts as a next visit.
By the harmonic equation the signed charges of $h$, that is
$\mu(y)(I-P)h(y)$, vanish off the terminals and equal
$\mu q_A$ and $-\mu q_{D'}$ there. Indeed the finite interior
reaches one terminal or the other almost surely and $h$ gives
the chance of reaching $A$ first. The charges sum to zero
and their sum against $h$ gives $C_{ab}$. Thus
$$
 \sigma_A=\mu q_A/C_{ab},\qquad
 \sigma_{D'}=\mu q_{D'}/C_{ab}
$$
are probabilities. Testing the charges against $u_p^k$ and
using (7),(8) shows that the difference of the $k$th moments
under these two laws tends to $e^{-kpa}-e^{-kpb}$. For
$k=0$ the difference is zero. By polynomial approximation
on $[0,1]$ the signed limit law is the difference of point
masses at $e^{-pa}$ and $e^{-pb}$. Since the points differ,
a probability difference can attain these coefficients only
by assigning all the respective masses there. Thus
$$
 (u_p)_*\sigma_A\to\delta_{e^{-pa}},\qquad
 (u_p)_*\sigma_{D'}\to\delta_{e^{-pb}}.                         \tag{9}
$$
This passage to boundary values needs more than convergence in
the bulk norm (2).

## 2. Discounted departures

Record a successful upcrossing at the last visit to $A$ before
the walk reaches $D'$. Equivalently record every date at which
the site is in $A$ and $D'$ will be hit before another visit
to $A$. Use the symmetric definition for downcrossings.
In units of $t_N$, the expected upcrossing count discounted
at date $j$ by $(1+\lambda_p)^{-j}$ is
$$
\begin{aligned}
 \sum_{j\ge0}(1+\lambda_p)^{-j}
           \sum_{y\in A}P^j(m,y)q_A(y)
 &=\frac{(1+\lambda_p)C_{ab}}{C_{\lambda_p}}
                      \int u_p\,d\sigma_A\\
 &\longrightarrow \frac{e^{-pa}}{p(b-a)}.                       \tag{10}
\end{aligned}
$$
The equality uses reversibility in the resolvent series.
The limit uses (1),(9). For downcrossings replace $a$ in
the exponential by $b$. The same limits hold with discounts
$e^{-p^2 j/t_N}$ by squeezing with nearby parameters.

These are the transforms for $Z_s=|\sqrt2 B_s|$ from zero.
We verify this using successful excursions. For $x\le y$ the
transform of the first hitting time of $y$ at parameter $p^2$
is $\cosh(px)/\cosh(py)$. For $x\ge y$ it is $e^{-p(x-y)}$.
Indeed before hitting $y$ use respectively the stopped martingales
$e^{-p^2s}\cosh(p Z_s)$ and $e^{-p^2s}e^{-p Z_s}$.
The first is the symmetrization of exponential Brownian
martingales. For the second, the sign before reaching the
lower positive level is fixed. The stopped variables are
bounded, and on non-hitting the discounted term vanishes.
These formulas also give almost sure hitting as $p\downarrow0$.

For $0<\delta<b-a$ record visits to $a+\delta$ after $a$,
waiting for a return to $a$ before trying again. Retain each
visit only when $b$ is hit before that return, an event of
probability $\delta/(b-a)$ by the bounded stopped linear
martingale between the levels. At the successive hitting
times the strong Markov property gives a geometric series of
discounted expectations. Its first visit has transform
$1/\cosh(p(a+\delta))$, and a round trip has transform
$e^{-p\delta}\cosh(pa)/\cosh(p(a+\delta))$. The retained
transform is therefore
$$
 \frac{\delta}{(b-a)(\cosh(p(a+\delta))-e^{-p\delta}\cosh(pa))}
 \longrightarrow\frac{e^{-pa}}{p(b-a)} .
$$
For downcrossings use $b-\delta$ after $b$, with a return
to $b$ before the next attempt. The first visit has transform
$e^{-p\delta}/\cosh(pb)$ and the round trip has transform
$e^{-p\delta}\cosh(p(b-\delta))/\cosh(pb)$. This gives
$$
 \frac{\delta e^{-p\delta}}
 {(b-a)(\cosh(pb)-e^{-p\delta}\cosh(p(b-\delta)))}
 \longrightarrow\frac{e^{-pb}}{p(b-a)} .
$$
Each completed excursion between the two levels contributes
precisely its first such intermediate visit after its last
departure. Those dates decrease to the departure dates as
$\delta\downarrow0$ by continuity. Monotone convergence
gives the transforms of the last-departure counts.

For each fixed $T>0$, expected last-departure counts through
time $T$ now converge. Indeed weight the measures of expected
counts by $e^{-s}$ and push them to $[0,1]$ by $s\mapsto e^{-s}$.
Equation (10) and its reverse give convergence of all moments,
including the masses, by setting $p^2=1,2,\ldots$. Polynomial
approximation gives weak convergence and the discount can be
removed on $[0,T]$. Neither endpoint is an atom of the limiting
counts since $Z_0=0<a$ and $Z_T$ has a density.

## 3. From completed grid crossings to tightness

On a finite time grid through $T$ record the lower or upper
terminal if visited at a grid point. Omit intermediate values
and consecutive repeats of the same terminal. Count the
switches left in this list, in either direction. This counts
completed crossings on the grid and is bounded by the total
number of last departures through $T$ on the entire path,
including any departure before $T$ whose success comes later.

Use observations at integer dates $\lfloor s t_N\rfloor$.
For each fixed grid their expected count converges to the
Brownian grid expectation by the joint laws, as the positive
levels have no mass at the observation times. For nested grids
of vanishing mesh, the Brownian counts increase to the full
completed count almost surely. There are finitely many complete
crossings through $T$ by uniform continuity. After the successive
alternating hits of the two levels the process immediately
visits the strict side almost surely, by the strong Markov
property at these countably many stopping times and the
immediate two-sided oscillation of Brownian motion at zero.
The latter follows, for example, by reflecting increments
after the first hit of a positive level, giving
$\Pr(\max_{s\le u}B_s\ge x)=2\Pr(B_u\ge x)$ for $x>0$,
then sending $x\downarrow0$ and applying symmetry.
No alternating hit occurs at the fixed endpoint $T$ almost
surely. The excess of Brownian last departures over completed
crossings through $T$ is at most $[a<Z_T<b]$ almost surely.
Its expectation is $O((b-a)/\sqrt T)$.

Fix $T_0>0$ and tolerance $\eta>0$. Use an arbitrarily small
error probability. First choose $R$ large so that $Z$ stays
below $R$ on $[0,T_0]$ with probability close to one. Choose
finitely many adjacent strips with strictly positive endpoints
on a regular vertical grid of spacing less than $\eta/20$,
starting one spacing above zero and reaching past $R+2\eta$.
Take $T>T_0$ large, then a sufficiently fine time grid through
$T$ containing $T_0$, with equal mesh on $[0,T_0]$. The
previous paragraph and (10) make the limiting upper expectation
of full last departures minus grid completions arbitrarily
small on every strip. By the union bound and Markov's inequality
all these integer excesses vanish with probability arbitrarily
close to one for large $N$.

On the grid through $T_0$ the heights are also below $R$ and
consecutive heights differ by less than $\eta/10$ with high
probability, by continuity of $Z$ and the joint laws. A
deviation from the left endpoint by more than $\eta/3$
within a mesh interval would then cross some entire strip and
return to the same terminal side. Inserting those visits into
the grid adds at least two switches for that strip, which
contradicts the vanishing excess. This argument applies to the
step process. Interpolation changes it by at most $\ln2/N$.
Thus two dates within one mesh length have height difference
at most $2\eta/3+\eta/10+2\ln2/N$ on the good event, by using
the left endpoints of their intervals. This proves tightness
on every compact time interval and completes the path limit.
