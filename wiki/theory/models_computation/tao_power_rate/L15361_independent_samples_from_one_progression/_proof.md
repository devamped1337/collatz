---
name: theory/models_computation/tao_power_rate/L15361_independent_samples_from_one_progression/_proof
desc: |
  Average each new line against indicators of earlier events.
  A copied visit to one transfers the time fluctuation. A copied
  miss adds a linear delay. Prefix counts distinguish these cases
  and separate escape from entry into any fixed cycle. The
  size of the delay identifies the last earlier miss.
created: 2026-12-26T09:31:04Z
updated: 2026-12-26T09:31:04Z
---

# theory/models_computation/tao_power_rate/L15361_independent_samples_from_one_progression/_proof

***

We prove [[theory/models_computation/tao_power_rate/L15361_independent_samples_from_one_progression/_index|L15361]]
using the ordinary label and time laws and the weighted line
estimate. In all limits $m$ is fixed. We first use independent
coefficients without conditioning.

## 1. The interval of indices

Let $\mathcal I$ contain the integers in $[V/2,2V]$. Write
$x_i=q_i v+r_i$ with $q_0=1$, $r_0=0$. For $i\ge1$,
$$
 q_i=2^{D_i}b_i+q_{i-1},\qquad r_i=2^{D_i}c_i+r_{i-1}.
$$
In particular $q_i$ is odd. Both choices of $B_i$ give
$L_i/n$ tending to a finite positive constant. Indeed
$L_i=16L_{i-1}+n+\log B_i$, where $\log B_i$ is either
$16C_0 L_{i-1}$ or $o(n)$. The same conclusion for $S_i/n$
follows since $L_i-\gamma D_i=\log R_i+\theta D_i/2$.

Induction in the coefficient equations gives
$$
 2^{L_i}/V\le q_i\le 3\cdot2^{L_i}/V,\qquad
 0\le r_i<2^{L_i}/4.
$$
Indeed the new terms are less than $2\cdot2^{L_i}/V$ and
$2^{L_i}/8$ respectively, and $L_i-L_{i-1}\to\infty$.
Thus $\log x_i=L_i+O(1)$ throughout $\mathcal I$.
For $q=q_m$, $r=r_m$, the sampling interval is exactly
$$
 V-r/q\le v<2V-r/q.
$$
It lies in $\mathcal I$, contains $V$ integers, and gives every
member of the prescribed class once. Also $\log X=L_m+O(1)$
and $\log q=\log X-n-1$, so one can take
$\epsilon_m=1/(2\lim_n L_m/n)$.

The event of both coprimalities has probability bounded away
from zero. Fix all but the last pair of coefficients and write
$B=B_m$, $R=R_m$. The chance of $3\mid q$ is $1/3+O(1/B)$.
For each prime $5\le p\le B$, the two divisibilities by $p$
restrict $b_m$ and $c_m$ separately to one class each. Their
joint probabilities sum to at most
$$
 \sum_{5\le p\le B}(1/p+1/B)(1/p+8/R)
 \le\sum_{k\ge5}k^{-2}+o(1)\le1/4+o(1).
$$
Given $b_m$, at most $\log q/\log B=O_m(n/\log B)$ prime
divisors of $q$ exceed $B$. Each divides $r$ with probability
at most $1/B+8/R$. The total is $o(1)$ even for $B\ge n$
of order $n$. This proves the assertion. We may condition
after proving all convergences in probability.

## 2. One more label and one more time

For an interval $I$ of indices in $\mathcal I$ measure any
event $A$ by
$$
 M_I(A)=V^{-1}\sum_{v\in I}\mathbf1_A(v).
$$
Every error below is uniform over these intervals in absolute
mass and tends to zero in probability over the coefficients,
unless quantified otherwise. The total mass is $|I|/V$. We
can therefore choose the final sampling interval last.

Let $G(x)$ be the label in (a), for a fixed finite target
set $F$. By
[[theory/models_computation/tao_power_rate/L14130_first_hits_and_masses_of_tilted_minima/_index|L14130]]
the component has a limiting probability law in total variation
for ordinary starts. It is the component of the site at the
earliest minimum of $2^{t/16}T^t x$. The first site hit in
$F$ has a limiting law too. Each such site determines the
component and the full list of visit flags. Subtract these
finitely many hit masses from the component masses to get
the law on misses. Write $\mu$ for the resulting label law.

At level zero the limiting mass of a label event $A$ is
$(|I|/V)\mu(A)$ up to vanishing error. For a fixed target
$a$ define on its visitors
$$
 N_0(a)=\frac{\gamma H_a(v)-n}{\sigma\sqrt n}.
$$
By [[theory/models_computation/tao_power_rate/L14131_joint_landing_time_and_label/_index|L14131]]
with the singleton $\{a\}$ the mass of visitors with
$N_0(a)\le s$ is $(|I|/V)d_a\Phi(s)+o(1)$ for fixed $s$.
Both assertions follow by subtracting counts at the endpoints
of $I$. Their logs are $n+O(1)$, so the shift in the
standardized threshold is uniformly $o(1)$. The normalization
here multiplies the visit time by $\gamma$.

Now fix the coefficients through level $i-1$, and put
$x=x_{i-1}(v)$, $D=D_i$, $R=R_i$. Retain both the count
$j=J_D(x)$ and the site $z=T^D x$. For $u=b_i v+c_i$,
$$
 \begin{aligned}
 T^t x_i&=T^t x+2^{D-t}3^{J_t(x)}u\quad(0\le t\le D),\\
 J_D(x_i)&=j,\qquad T^D x_i=3^j u+z.
 \end{aligned}                                                   \tag{1}
$$
The difference is even before date $D$, proving the formula
by induction. Keeping the site alone would lose the exponent
in the slope. Writing $e_t$ for the odd indicator at $T^t x$
gives the uniform bound
$$
 \frac z{3^j}
 =\frac x{2^D}+\sum_{t<D}\frac{e_t 2^{t-D}}{3^{J_{t+1}(x)}}
 \le\frac x{2^D}+\frac13=o(R).
$$
This uses $D=16L_{i-1}$ and works also for the smaller $B_i$.
The lift stays at least $R/2$ through date $D$ by (1).
Thus its label equals the label at $3^j u+z$ for large $n$,
and all first visits to fixed targets are delayed by $D$
relative to that site.

Set $w_i=\log R+\theta j$. On visitors to $a$ define
$$
 N_i(a)=\frac{\gamma(H_a(x_i)-D)-w_i}{\sigma\sqrt{w_i}}.
$$
Take $A$ to be a fixed label event at $x_i$, or the event of
a visit to $a$ with $N_i(a)\le s$ for fixed real $s$. Put
$p_A=\mu(A)$ in the first case and $p_A=d_a\Phi(s)$ in the
second. For any event $P$ on indices specified using only
earlier coefficients,
$$
 M_I(P\cap A)=p_A M_I(P)+o_{\Pr}(1).                          \tag{2}
$$
Indeed the centered indicator at $3^j u+z$ satisfies the
fixed-modulus tests by
[[theory/models_computation/tao_power_rate/L15360_timed_arrivals_at_sparse_moduli/_proof|§2 of the proof of L15360]].
Here $D=O_m(n)$, $n\le\log R=O_m(n)$, $0\le j\le D$, and
(1) gave the required uniform offset bound. For $C_0=2^{200}$
we have $\log R\ge2^{27}D$, so the elementary comparison
there suffices. For $B_i=2^{\lceil\log n\rceil}$ use the
fixed-prime comparison there under the finite-place rational
Subspace Theorem. In particular $\log R/w_i$ stays bounded
away from zero for fixed $m$ even in this case.

Apply [[theory/models_computation/tao_power_rate/L15360_timed_arrivals_at_sparse_moduli/_index|L15360(a)]]
with weights $\mathbf1_P(v)$. The test data $j,z,w_i$ and
the weights are fixed before drawing $b_i,c_i$. The mean
square bound for the maximum over $I$ is uniform in all
these earlier choices, so averaging proves (2). There is no
maximum over weights chosen after the draw.

Use (2) successively with $P$ prescribing the previous labels.
The mass of a tuple equals $|I|/V$ times its product probability
up to vanishing error. Retain a finite set of tuples with
product probability arbitrarily close to one and use the total
mass for the remainder. This proves (a), including the case of
the random sampling interval. Also the $N_i(a)$ are tight on
hits in the sense of finite measures. Indeed the mass of
hits outside $(-s,s]$ in $N_i(a)$ is
$$
 \frac{|I|}V d_a\big(1-\Phi(s)+\Phi(-s)\big)+o_{\Pr}(1).
$$
Let $s\to\infty$ after the size limit. This uses no division
by $d_a$.

## 3. Which times propagate

Write $U_i(a)=\gamma H_a(x_i)-L_i$ and
$E_i=\theta(J_{D_i}(x_{i-1})-D_i/2)$ for $i\ge1$. On a hit
at level $i\ge1$,
$$
 \begin{aligned}
 w_i&=L_i-\gamma D_i+E_i,\\
 U_i(a)&=E_i+\sigma\sqrt{w_i}\,N_i(a).
 \end{aligned}                                                   \tag{3}
$$
At level zero $U_0(a)=\sigma\sqrt n\,N_0(a)$ on hits.
Since $n\le w_i=O_m(n)$, each term involving $N_i$ is
$o(n)$ outside vanishing mass, for example after restricting
$|N_i|\le n^{1/4}$. Hence all but vanishing mass of visitors
to each fixed $a$ have $H_a(x_i)\le9L_i$. Indeed
$E_i\le\theta D_i/2\le\theta L_i/2$ and
$9\gamma>1+\theta/2$ since $\theta<8/5$. This bound precedes
any restriction on earlier visits.

For the next comparison put $L=L_{i-1}$, $D=16L$, and
$x=x_{i-1}$. Use $W_t(x)=t-\theta J_t(x)$. The product of
the updates gives
$$
 W_h(x)=\log x-\log T^h x+
 \sum_{\substack{t<h\\ T^t x\ {\rm odd}}}
 \log\left(1+\frac1{3T^t x}\right).                           \tag{4}
$$
For distinct sites before $h$ the sum lies in $[0,\log(h+1)]$
by comparison to $\prod_{j=1}^h(1+1/j)$.

If $h=H_1(x)\le9L$, the preceding sites are distinct. After
$h$ the departures alternate, so
$$
 \begin{aligned}
 E_i&=\gamma h-W_h(x)+O(1)\\
    &=U_{i-1}(1)+O_m(\log(2+n)).
 \end{aligned}                                                   \tag{5}
$$
If $x$ misses one forever, each odd site is at least nine.
Indeed $3$ reaches $5$, $5$ reaches $8$, and $7$ reaches
$5$ via $11,17,26,13,20,10$. Thus each odd update multiplies
by at most $(28/9)/2$. Positivity at date $D$ yields
$$
 2^D\le x(28/9)^{J_D(x)},\qquad
 J_D(x)\ge9D/16-O(1)
$$
since $\log x=D/16+O(1)$ and $(28/9)^3<2^5$. Consequently,
using $3^{12}>2^{19}$,
$$
 E_i\ge\theta D/16-O(1)\ge n,\qquad
 W_D(x)\le7D/64+O(1)<D/8                                    \tag{6}
$$
for all sufficiently large $n$.

## 4. The central mass and the delay

On the event that $x_0,\ldots,x_{i-1}$ visit one and $x_i$
visits $a$, the measure of $U_i(a)/\sqrt n$ approaches a
centered normal with variance $\sigma^2\lim_n S_i/n$ and
total mass $\rho^i d_a$, multiplied by $|I|/V$. This means
convergence against each fixed interval, in the absolute
error convention of §2. At $i=0$ it follows from the time
law there.

For the induction take $P$ in (2) to require visits to one
through $i-1$ and to restrict $U_{i-1}(1)/\sqrt n$ to an
interval. By the induction hypothesis with $a=1$, its normal
law has mass factor $\rho^i$. Equation (2) gives the product
with a fresh standard normal of mass $d_a$ on rectangles.
On bounded rectangles, (5) replaces $E_i/\sqrt n$ by the
previous variable up to $o(1)$, and
$$
 \sqrt{w_i/n}=\sqrt{(L_i-\gamma D_i)/n}+o(1)
$$
by (3). The latter deterministic square root has a positive
limit. Both variables are tight on this event. On a large
fixed square, approximate the half-plane in (3) by unions
of grid rectangles. Its boundary has zero limiting measure.
Refining the grid and then removing the square gives the
law of the sum of the two scaled independent normals.
The variances add by the recursion for $S_i$. This proves
the induction, also for zero hit mass.

On every other history with a final hit, let $k<m$ be the
last earlier level missing one. At $k+1$, (6) and (3) give
a shift at least $n-o(n)$ for the visit to one if $k+1<m$,
or to $a$ if $k+1=m$. Each further step carries this shift
by (5) and (3), losing only $o(n)$. The exceptional sets are
covered by the finitely many bounds in §3 for targets $1,a$.
Thus $U_m(a)\ge n/2$ outside vanishing mass on these histories.

Now select the actual sample interval, with $|I|/V=1$.
On the first set of histories the normal limit gives the
stated distribution at each fixed $z$, and tightness puts
all but vanishing mass below $n/4$. On the second set the
linear lower bound excludes both deadlines. The eventual
mass follows from (a), and the upper bound for the delay
from $H_a(x_m)\le9L_m$ outside vanishing mass. This proves (b).

## 5. Tests on one word

For every $i$ the later lifts preserve the residue of
$x_{i-1}$ modulo $2^{D_i}$. By (1) the first $D_i$ departure
bits of $x_m$ therefore give $J_{D_i}(x_{i-1})$ exactly.
Again write $x=x_{i-1}$, $L=L_{i-1}$, and $D=16L$.

For an escape, (4) and distinctness imply
$W_D(x)\le L+O_m(\log(2+n))$. For a fixed cyclic component
choose a site $a$ on its cycle. Except for vanishing mass,
$h=H_a(x)\le9L$ there. Then $W_h(x)\ge L-O_a(1)$ by (4).
Each lap of length $l$ with $k$ odd steps adds $l-\theta k>0$
by (4) on the lap, since a positive cycle has an odd site.
There are at least $7L$ steps left, with bounded loss from
an incomplete lap. Thus $W_D(x)>L+\lceil\sqrt n\rceil$ for
large $n$ on this component outside the exceptions. Keep a
finite list of cycles first and then let the omitted cyclic
mass tend to zero by (a). No uniform drift over cycles is
needed.

For a miss of one use (6). On a visit to one by $h\le9L$,
alternation gives
$$
 W_D(x)\ge L+7\gamma L-O(1)>D/8
$$
for large $n$ by (4). These comparisons and (a) give the
joint law in (c), since the finitely many errors together
have vanishing mass.

Finally every component has positive density. Follow a start
through an odd departure to a site prime to three. All later
sites remain prime to three. The earliest tilted minimum
from there is odd, since halving an even site decreases the
tilted value. Its site selects itself at date zero and so is
a head of positive mass by
[[theory/models_computation/tao_power_rate/L14130_first_hits_and_masses_of_tilted_minima/_index|L14130]]. The component contains
that head and every start selecting it. Any orbit that does
not escape repeats a site and enters a cycle. Therefore
$\eta>0$ exactly when some start escapes, and $1-\rho>0$
exactly when some start misses one. Taking the indicated
successive limits proves the last assertion of (c).

## 6. Separating the delayed visits by time

We prove (d) for the sample of §1. The bands $[L_k,13L_k]$
are disjoint since $L_{k+1}\ge16L_k$. Each split is interior
for large $n$, since $L_k\ge n$, $1/5<\gamma<1/2$, and
$n^{3/4}=o(n)$. The final hits with no earlier miss lie
outside all these bands except on vanishing mass, by tightness
on the $\sqrt n$ scale in §4.

On a final hit with last earlier miss $k$, put $D=D_{k+1}$
and $L=L_k$. By §2 we can restrict all the residuals on
hits of $1$ and $a$ to $|N_i|\le n^{1/8}$ at a cost of
vanishing mass. Also discard the exceptional late hits in §3.
At $k+1$ use (3) with target one if $k+1<m$, and with
target $a$ otherwise. At each subsequent lift (5) transmits
the preceding centered time at one, and (3) adds a term of
size $O_m(n^{5/8})$ since $w_i=O_m(n)$. The total error
from (5) is $O_m(\log(2+n))$. Consequently
$$
 \begin{aligned}
 U&=E_{k+1}+O_m(n^{5/8})\\
  &=\gamma D-W_D(x_k)+O_m(n^{5/8}).
 \end{aligned}                                                  \tag{7}
$$
There was no need to divide by the probability of this history.
By (6) and $J_D(x_k)\le D$,
$$
 \theta L-O(1)\le E_{k+1}\le 8\theta L.
$$
Since $1<\theta<8/5$, both margins to the ends of $[L,13L]$
dominate the error in (7). This identifies the level.

On escape, §5 gives $W_D(x_k)\le L+O_m(\log(2+n))$.
Thus (7) gives $U\ge\lambda_k$ for large $n$ since
$n^{5/8}=o(n^{3/4})$. In a fixed extra cycle component $C$,
write $d>0$ for the increment in $W$ per lap divided by
the lap length. The estimate in §5 gives
$$
 W_D(x_k)\ge L+7dL-O_C(1)
$$
outside vanishing mass. Hence $U<\lambda_k$ for large $n$
on the retained visits, since $7dL$ dominates $n^{3/4}$.
Apply this first to any fixed finite list of extra cycles.
By (a) the limiting mass of the omitted cyclic components can
be made arbitrarily small. This proves both identifications.

Finally (a) gives the factor $d_a$ for the final hit and
$\rho^{m-1-k}$ for the intervening visits to one. The level
$k$ contributes $1-\rho-\eta$ for an extra cycle or $\eta$
for escape. Earlier levels are unrestricted. These products
give the two limits in (d). Summing over both parts and all
levels recovers the full delayed mass of (b),
$$
 d_a\sum_{k=0}^{m-1}(1-\rho)\rho^{m-1-k}=d_a(1-\rho^m).
$$
At $m=a=1$ the two parts have masses $\rho(1-\rho-\eta)$
and $\rho\eta$, while (b) gives $\rho^2$ by the first cutoff.
