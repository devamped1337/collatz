---
name: theory/g0_cycles/L15536_minima_at_the_first_coefficient_dip/_proof
desc: |
  Realize the returning parity word, count positive bridges, and
  choose the closing phase. Extra zeros keep the period near its
  minimum while leaving room for the sieve.
tags: []
sources: []
created: 2026-12-26T11:47:46Z
updated: 2026-12-26T11:47:46Z
---

# theory/g0_cycles/L15536_minima_at_the_first_coefficient_dip/_proof

***

We prove [[theory/g0_cycles/L15536_minima_at_the_first_coefficient_dip/_index|L15536]]
using the [positive bridge estimates](bridges.md).
Only Section 5 uses a bound on integer orbits.

## 1. Addresses and returns

Use the two formal branches $F_0(u)=u/2$ and $F_1(u)=(3u+1)/2$.
For a word $W$ let $F_W$ apply its letters in order. On its
prefix $W_i$ of length $i$, induction gives
$$
 F_{W_i}(u)=A_i(u+d_i)=\frac{3^{a_i}u+C_i}{2^i}.
$$
For $u\in\mathbb Z_2$ the first $k$ parities agree with $W_k$
exactly when $u\equiv-d_k\bmod 2^k$. Indeed this congruence
implies $u\equiv-d_i\bmod 2^i$ for every $i\le k$. Each branch
output then belongs to $\mathbb Z_2$, forcing the correct input
parity at that step. The converse follows at the last step.
Thus the address $z(w)$ exists and its parities are precisely $w$.
Convergence of addresses is equivalent to eventual agreement
of every fixed prefix.

If $a_N>0$ and $\Delta=2^N-3^{a_N}>0$, the fixed point
$r=C_N/\Delta$ realizes the whole word by the same congruence
since $\Delta$ is odd and $F_{W_N}(r)=r$. These calculations
recover the integer
[[../library/terras_1976_stopping_time_problem/theorem_1_2|parity coding of Terras]]
and the [[../library/bohm_sontacchi_1978_cycles_given_length/proposition_5|Böhm–Sontacchi return expression]]
with all one positions strictly below $N$. The
[[../library/lagarias_1990_rational_cycles/theorem_2_1|odd-denominator version of Lagarias]]
also allows repetitions. Here if all intermediate values
strictly exceed $r$, the period is least and the starting
rotation is unique. In particular two such words at the
specified length cannot count the same cycle.

At a first dip of positive weight the last letter must be zero.
The intermediate slopes exceed one, so the strict comparisons
hold. Since $1/2<A_N<1$, we have
$$
 N=\lceil\theta a_N\rceil,\qquad
 \delta=N-\theta a_N\in(0,1),\qquad
 r=\frac{d_N}{2^\delta-1}>d_N .
 \tag{1}
$$

## 2. Counting first dips

Use the card's $h,t,L$ and $a_N=a_k+t$. In particular
$L=h+\theta t+\delta$. Reserve $B\ge1$ final zeros and let
$n=L-B$. On the $n$ bits just before them require the log
slope to stay strictly above $B-1$, including the two endpoints.
This suffices since the last $B$ steps descend from $B-\delta$
to $-\delta$. For $B=1$ this is the exact first-dip test.

Subtract $B-1$ on the free interval. In the notation of
[the bridge count](bridges.md) we have
$$
 H=h-B+1,\qquad z=1-\delta,\qquad H-z=n-\theta t.
$$
For any fixed $B$, eventually $H\ge3$ and
$\rho\le t/n<\beta$. Formula (1) there counts
$\asymp_\rho (h/L)\binom{L-B}t$ paths for large enough $h$.
For $B=1$ this proves the entire count. For fixed larger $B$
the binomial ratio to the $B=1$ count stays bounded below
by a positive constant, by multiplying the $B-1$ successive
fractions of zeros, each eventually at least $(1-\beta)/2$.

At a one leaving the $i$th free height $V_i$ the increment
to $d$ is $2^{1-B}2^{-V_i}/3$. The last zeros cost nothing.
The test (2) of the bridge estimates keeps at least half the
positive paths and bounds the sum over all dates by $3M$,
with $M=M(\rho,1)$ independent of $B$. Choose $B$ with
$2^{1-B}M\le\varepsilon$. This gives the small-carry count
without a logarithmic scale assumption.

For full denominator take $L/(\ln N)^4\to\infty$. The modulus
$\Delta$ is prime to six and below $2^N$. Apply the
[conditional sieve (6)](bridges.md) with $B=1$ and no
occupation test to get the whole-row proportion. Apply it
again to the subset just constructed with both the larger
$B$ and the test. The latter subset has positive relative
size, and $\varphi(\Delta)/\Delta\ge1/(N+1)$ absorbs the error.
This proves the joint lower bound. The entire row supplies
the joint upper bound.

## 3. Necessity and the closing phase

The least periods of any sequence of distinct returning
minima tend to infinity, since bounded lengths give only
finitely many words. If $(r,r)\to(z,v)$ then for the
parities $w$ of $z$ each fixed prefix is eventually shared
and has all nonempty slopes above one. By (1),
$r>d_N\ge d_k$ once $N\ge k$. Thus $D(w)\le v$.

Conversely take such a rising path with $D<\infty$. It has
infinitely many ones. Since their contributions
$1/(3A_{s_j})$ tend to zero, $A_{s_j}\to\infty$. From one
departure of a one to the next the slope first rises then
falls. Hence $A_k\to\infty$ through all dates.

The phases $\delta=\lceil\theta(a_k+t)\rceil-\theta(a_k+t)$
visit any fixed open subinterval of $(0,1)$ a positive
proportion of the time in every sufficiently long interval
of consecutive $t$, uniformly in $a_k$. Indeed $\theta$ is
irrational by unique factorization. Pigeonholing multiples
gives a positive step count with nonzero circular displacement
smaller than half the interval length. Repeating this step
in its direction through one turn leaves gaps smaller than
the interval. Thus every block of a fixed sufficient length
hits, independently of the initial phase.

For instance, appending $t$ ones followed by zeros until
the first dip gives exactly
$$
 r=\frac{d_k+A_k^{-1}(1-(2/3)^t)}{2^\delta-1}.
 \tag{2}
$$
The increment is a geometric sum. Its size goes to zero
uniformly in $t$. Choosing $1\le t\le\sqrt k$ with phase
tending to $\log_2(1+D/v)$ yields convergence, including
at $v=D$ by approaching phase one from below. This explicit
tail alone gives no control of cancellation.

## 4. Full minima in a real interval

Let $J$ be an open interval meeting $(D,\infty)$. Choose
$v_0\in J$ with $v_0>D$. The phase
$\log_2(1+D/v_0)$ is strictly between zero and one since
$D>0$. By continuity there are a fixed open interval of
phases and an $\varepsilon>0$ such that
$$
 d/(2^\delta-1)\in J\quad\text{if}\quad
 |d-D|\le 2\varepsilon
$$
for all phases there. Eventually $|d_k-D|\le\varepsilon$.
With $k\le t\le2k$, we have $h\le(\theta-1)k$ and
$L=h+\theta t+\delta$, so any fixed
$\rho<1/(2\theta-1)$ suffices for large $k$.
The scale condition holds since $N\asymp L\asymp k$.
For a positive proportion of these $t$, Section 2 and
(1) now give the asserted count in $J$. Its lower bound
uses the small-carry subset and its upper bound the full row.

To retain the shorter period, first extend the prescribed
prefix by
$$
 u=\max(0,\lfloor h-\sqrt k\rfloor)
$$
zeros. No dip occurs. The carry $d_k$ is unchanged and the
remaining height $h-u$ tends to infinity while bounded by
$\sqrt k+1$. Take $\sqrt k\le t\le2\sqrt k$. Now the free
length is $h-u+\theta t+\delta\asymp\sqrt k$, the weight
fraction is bounded below, and $N\asymp k$. The same argument
gives a full minimum in $J$ for every sufficiently large $k$
with $N=\theta a_k+O(\sqrt k)$. For $v\ge D$ apply this to
$J=(v,v+1/j)$ for each positive integer $j$ in turn, increasing
$j$ only after its threshold on $k$ is reached. This proves
the full approximation from above. The periods tend to infinity,
so one can extract distinct minima.

## 5. Integer diagonal points

If $z(w)=m$ is a positive integer with every nonempty
slope above one, its orbit cannot repeat. A repeated site
would give a positive cycle, whose slope per lap must be
below one by the positive additive term. A lap of all zeros
cannot return a positive value. Repeating a contracting lap
would eventually put the overall slope below one. Distinct
positive integer sites tend to infinity.

Conversely write $x_i=T^i x_0$ on an escaping positive integer
orbit. All sites are distinct, so
[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000 with lower bound one]]
gives $\sum_i1/x_i<\infty$ by its uniform bound on finite
segments. Thus
$$
 \frac{x_i}{x_0}=A_i\prod_{\substack{j<i\\x_j\ {\rm odd}}}
                       \left(1+\frac1{3x_j}\right)
$$
forces $A_i\to\infty$. Choose a tail on which the infinite
product is below two, then an index of minimum $A_i$ on that
tail. There are no ties by unique factorization. From the site
$m$ at this index every nonempty relative slope exceeds one.
In these suffix coordinates $m+d_i$ equals $m$ times the
corresponding partial product, so $D<m$. Section 4 gives
the required diagonal point.
