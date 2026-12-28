---
name: theory/models_computation/tao_power_rate/L15936_copying_dates_at_the_least_minimizer/_proof
desc: |
  Fix one lag on each pair of high intervals, then align the
  two rotation partitions. Bound low pieces by parity coding
  and count high excursions by their initial climbs.
tags: []
sources: []
created: 2026-12-27T07:43:02Z
updated: 2026-12-27T07:43:02Z
---

# theory/models_computation/tao_power_rate/L15936_copying_dates_at_the_least_minimizer/_proof

***

Use the notation of [[theory/models_computation/tao_power_rate/L15936_copying_dates_at_the_least_minimizer/_index|L15936]].
All logs are binary. Fix minimizing partitions and write $F_*$
for the common limiting value. Constants may depend on
$P,C,\varepsilon$.

## 1. Projecting bad dates

The escape estimate in the
[[theory/g2_divergence/L14065_copied_cuts_before_shorter_arrivals/_proof|proof of L14065]]
gives finite $F$ on every escape. Since $F(x)\ge x$, the
minimum exists and has finitely many ties. For $p\in P$,
$$
 F(T^i p)=G_i(p)F_*,\qquad 1\le F_i(p)\le F_*,\qquad
 F_{i+1}(p)-F_i(p)=\frac{\mathbf 1_{\{T^i p\ {\rm odd}\}}}{3G_i(p)}.
$$
The first identity follows by splitting the gain at $i$, and
the increment by applying $T$. Thus $H_i(p)>0$ for $i>0$ by
minimality and unique factorization, and $H_i(p)\to\infty$
since the orbit escapes.

At any date counted in $D(N)$ choose one law giving probability
above $\varepsilon$. Except for a bounded number of initial dates,
(4) of the proof of L14065 supplies $p\in P$, integers $d,b$ and
$K=k+d\ge0$ with $d\le L$ and
$$
 \lambda=2^d3^{-b}\in[1/2,1],\quad H_K(p)\ge H_k(a)-C_0,\quad
 |F_K(p)-\lambda F_k(a)|\le C_0\,2^{-H_k(a)}.               \tag{2}
$$
Indeed its simultaneous bound on witnesses costs probability
at most $\varepsilon/2$ for failure, uniformly over lengths and
the two kinds of conditioning. Hence at least one bad word
survives. The threshold and $C_0\ge1$ are uniform. The sign
convention here uses $b=-e$ from that proof. If $d=0$ the
projection requires $p<a$, impossible. Select one comparison
per counted date. Since $H_k(a)\le(\theta-1)k$,
$$
 -N/2\le d\le(\theta-1)N/4<N/4,\qquad 0\le K<3N/4.
$$
Thus both dates are in the partitions, and two lags differ
by less than $N$ in absolute value.

## 2. One lag per pair of high intervals

Take $h\ge15\log(2N)$, or $h\ge3\log(2N)$ when $N=q-1$
for a convergent denominator $q$ of $\alpha$. On each path
$p$ take the maximal intervals in $[0,N)$ with $H_i(p)>h$.
Keep those reaching above $3h/2$ and let $I_p$ count them.
For large $N$, if $H_k(a)>2h$ then both ends of (2) lie in
kept intervals.

On each such interval $F_i$ varies by at most $N2^{-h}/3$.
For any fixed pair of intervals, one on $a$ and one on $p$,
(2) gives $\lambda=F_K(p)/F_k(a)+O(2^{-h})$. Since the $F_i$
lie in $[1,F_*]$ and $\lambda\ge1/2$, the diameter of the log
ratios $\log\lambda$ for this pair is $O(N2^{-h})$.

Different lags with $l=|d-d'|$ would give log distance at least
$\theta\|l\alpha\|$, using distance to the nearest integer.
Here $1\le l<N$. The nearest integer $r$ to $l\alpha$ satisfies
$1\le r\le l$. By
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]],
$$
 \theta\|l\alpha\|=|l-r\theta|>1/(360r^{13.3})\gg N^{-13.3}.
$$
On the stated convergent horizons let $q'$ precede $q$.
Best approximation gives $\|l\alpha\|\ge\|q'\alpha\|>
1/(q+q')>1/(2q)$. Indeed the two successive convergent vectors
form a unimodular basis with errors of opposite signs. For a
positive denominator below $q$, either it is a multiple of $q'$
with zero coefficient on the second vector, or the coefficients
have opposite signs. The errors then add in magnitude. The
determinant identity and the smaller error at $q$ give the
strict bound for $q'$.

In both cases the separation exceeds the diameter for large $N$.
This fixes $d$, and $-1\le d-b\theta\le0$ fixes $b$ because
$\theta>1$.

## 3. Aligned pieces

Translate the second interval by $-d$ and intersect it with
the first. Throughout the overlap put
$$
 X_i=T^i a,\qquad Y_i=T^{i+d}p,\qquad
 j_i=J_{i+d}(p)-J_i(a)-b.
$$
Then $G_{i+d}(p)/G_i(a)=3^{j_i}/\lambda$, so
$$
 3^{-j_i}Y_i-X_i
   =G_i(a)\big(F_{i+d}(p)/\lambda-F_i(a)\big).
$$
At the chosen comparisons the absolute value is at most $2C_0$.
At any aligned date, including the endpoint after the last
departure, equality of the two sites would imply equality of
the gains by the identity with $F_*$. Unique factorization
would force $d=0$.

Cut the overlap by both partitions. Subwords of rotation words
are rotation words by advancing the phase. On each resulting
piece the increment of $j_i$ is the second bit minus the first.
Thus
[[theory/g2_divergence/L14069_two_paths_along_a_critical_rotation/_index|L14069 (1)]]
bounds the distance between any two chosen dates by $O_{C_0}(1)$,
uniformly in the initial count offset. There are $O_{C_0}(1)$
such dates per piece.

For each interval pair the number of common pieces is at most
the sum of the two clipped piece counts. Summed over the kept
intervals on $p$, the clipped count is at most $I_p+R_p$,
since each internal partition boundary is used at most once.
Writing $U_a(s)=\#\{1\le k\le N/2:H_k(a)\le s\}$ gives
$$
 D(N)\ll 1+U_a(2h)+
 \sum_{p\in P}(R_a I_p+I_a R_p+I_a I_p).                    \tag{3}
$$

## 4. The cost of a climb

Any subword of a rotation piece has odd count differing from
$\alpha$ times its length by less than one. Its log gain has
absolute value below $\theta$. Start at the date preceding
each kept interval, of height at most $h$ since $H_0=0$, and
stop on first exceeding $3h/2$. Each such stretch of departures
uses at least $h/(2\theta)-1$ internal partition boundaries.
These stretches are disjoint. Thus $I_p\ll R_p/h$.

For a rotation piece of any path in $P$ with all departure sites
below $2^\ell$, its length is at most $2\ell$. Indeed no two
length-$\ell$ factors in it can agree. The same affine word
would make their starting sites congruent modulo $2^\ell$ since
the multiplier has odd numerator. Distinct dates on an escape
have distinct sites. There are at most $\ell+1$ factors available
because the $\ell$ prefix floors have at most $\ell$ internal
phase cuts. Counting starting positions gives the bound, also
trivial on shorter pieces.

A piece containing a date in $U_a(2h)$ has all departure sites
at most $3F_*2^{2h}$ by the subword gain bound. Taking
$\ell=\lceil2h+\log(3F_*)\rceil+1$ gives $U_a(2h)\ll R_a h$.
Thus (3) yields
$$
 D(N)\ll R_a(h+R/h).
$$
Alternatively (3) gives $D(N)=O(R)$ if each $I_p=O(1)$ and
$U_a(2h)=O(R)$ at some admissible height.

Finally every prefix of the partition on $p$ gains at most
$\theta R_p$ in log height. All sites through $N$ are at most
$F_*3^{R_p}$. Applying the same factor count with
$\ell=\lceil\log F_*+\theta R_p\rceil+1$ gives
$N\le2\ell R_p\ll R_p^2$. Hence $\sqrt R\gg N^{1/4}$
and $h=\sqrt R$ is admissible for all sufficiently large $N$.
This proves (1), enlarging the constant for bounded horizons.
The density implication follows from $R_a\le R$.
