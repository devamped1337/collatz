---
name: theory/g0_cycles/L15582_cancellation_of_prime_powers_at_a_lag
desc: |
  For every lag on a positive integer cycle the sum of the
  logarithms of the common divisors costs at most half the
  total height, up to lower order terms. A smaller bound
  holds outside at most one pair of opposite lags.
tags: []
sources: []
id: L15582
statement: |
  Use binary logs. For a primitive cyclic word of p>1 positive
  gaps a_i with p log 3<S=sum a_i<=2p, take its positive
  reduced lap 2^a_i X_(i+1)=3X_i+Q with (X_i,Q)=1 and Q>0.
  At 0<l<p put g_i=log gcd(X_i,X_(i+l)), v_i=X_i/2^g_i,
  t_i=log X_i, T=sum t_i, H=max t_i, m=min X_i.
  (a) If Q=1 put E=sum t_i^(4/5) (log(2t_i))^(1/5).
  Uniformly in l, sum g_i<=T/2+O(E), E=o(T)
  as p grows. Outside at most one pair of opposite lags,
  sum g_i/T<=(1+log 3)/6+O(E/T+1/log m). The possible
  exception requires 5X_(i+l)=7X_i after orientation.
  If p/gcd(p,lS)=o(log m) then sum g_i=o(T).
  (b) For all Q and all sufficiently large H, at each lag
  some interval I of at most sqrt(H) cyclically consecutive
  dates has log lcm_(i in I) v_i >> H^(3/2). For every
  integer R>0, sum_i log gcd(X_i,R)<<p(1+(log R)^(2/3)).
  (c) Assume classical abc over the integers. The same I
  can have log rad(prod_(i in I) v_i) >> H^(3/2). For Q=1,
  sum_i log rad(X_i)=T-o(T), and for every R>0 integral,
  sum_i sum_(q prime dividing v_i but not R) log q
  >= T/2-o(T)-O(p(1+(log rad(R))^(2/3))).
  [map: odd returns of 3x+1 on positive rationals]
status: proved
tier: 0
depends_on: []
created: 2026-12-27T09:20:15Z
updated: 2026-12-27T09:20:15Z
---

# theory/g0_cycles/L15582_cancellation_of_prime_powers_at_a_lag

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L15582_cancellation_of_prime_powers_at_a_lag/_proof|_proof]]: A small polynomial through two sites also vanishes at the
correction pairs with large common divisors. Interpolation
at three bounds their number unless the pairs lie on one
line. A line cannot account for adjacent matches.

[[theory/g0_cycles/L15582_cancellation_of_prime_powers_at_a_lag/evidence/_index|evidence/]]: Verify the return equation, the shared divisors at each
shift and the paths attaining the finite comparison.

***

**Along positive integer cycles of growing least odd period,
at all but at most two lags shared prime powers account for at
most $(1+\log_2 3)/6$ of the total logarithmic height in the
limit. Even at the exceptional lag and its opposite they
account for at most half.**

## Statement

Use binary logarithms and a cyclic list of positive gaps
$a_i$ of least period $p>1$ and sum $p\log 3<S\le2p$.
Write $X_i/Q$ for the unique positive rational lap with those
gaps in lowest terms. Its common denominator is $Q$ and
$$
 2^{a_i}X_{i+1}=3X_i+Q.
$$
The numerators are distinct odd integers, coprime to $3Q$.
For any $0<l<p$ use the notation
$$
 z_i=X_{i+l}/X_i=u_i/v_i,\quad (u_i,v_i)=1,\qquad
 g_i=\log\gcd(X_i,X_{i+l}),\quad r_i=\log\max(u_i,v_i).
$$
Thus $g_i+r_i=\max(t_i,t_{i+l})$ for $t_i=\log X_i$.
Set $T=\sum_i t_i$, $H=\max_i t_i$ and $m=\min_i X_i$.
All sums without further limits are over one lap.

### Cancellation on integer cycles

Suppose $Q=1$. Then all $X_i>1$. Put
$$
 E=\sum_i t_i^{4/5}(\log(2t_i))^{1/5},\qquad A=T/p.
$$
Uniformly in $l$, one has
$$
\begin{aligned}
 E&\le p A^{4/5}(\log(2A))^{1/5}=o(T),\\
 \sum_i\min(g_i,g_{i+1})+\sum_i\min(g_i,r_i)&\ll E,\\
 \sum_{r_i>K}g_i&\ll E+T/K\qquad(K\ge1),\\
 \sum_i g_i&\le T/2+O(E).
\end{aligned}
$$
Here and below the asymptotic statements on integer cycles
apply as their least odd period tends to infinity, if there
is such a sequence.

Except at most one pair of opposite lags $\{l,p-l\}$,
$$
 \frac1T\sum_i g_i\le
 \frac{1+\log 3}{6}+O\left(\frac ET+\frac1{\log m}\right).
$$
An exception requires $5X_{i+l}=7X_i$ at some date after
choosing the orientation. In fact if the left side tends
to $1/2$, the dates with this exact ratio both there and
two dates later, together with their translates by $l$,
carry $1-o(1)$ of $T$. Whenever $z_i=z_{i+2}=7/5$, the gaps
at $i,i+l$ are respectively one and two.

Only $O(K4^K)$ lags can fail $\sum_i g_i\ll E+T/K$ for a
given $K\ge1$. If $p/\gcd(p,lS)=o(\log m)$ then
$\sum_i g_i=o(T)$ along that sequence.

### Logarithms of least common multiples

Allow any $Q$. For sufficiently large $H$, for each lag
there is an interval $I$ of at most $\sqrt H$ consecutive
odd dates, read cyclically, with
$$
 \log\operatorname{lcm}_{i\in I}v_i\gg H^{3/2}.
$$
For every positive integer $R$,
$$
 \sum_i\log\gcd(X_i,R)\ll p(1+(\log R)^{2/3}).
$$
These estimates have absolute constants.

### Distinct primes under abc

For this part assume that for every $\epsilon>0$ and all
positive coprime integers $a+b=c$,
$$
 \log c\le (1+\epsilon)\log\operatorname{rad}(abc)
             +O_\epsilon(1).
$$
The radical is the product of distinct prime factors, with
$\operatorname{rad}(1)=1$. Then the same interval can be
chosen so that
$$
 \log\operatorname{rad}\left(\prod_{i\in I}v_i\right)
       \gg H^{3/2}.
$$
On integer cycles,
$\sum_i\log\operatorname{rad}(X_i)=T-o(T)$ and
$$
 \sum_i\sum_{\substack{q\mid v_i,\ q\ \mathrm{prime}\\q\nmid R}}\log q
 \ge \frac T2-o(T)-O\left(p(1+(\log\operatorname{rad}(R))^{2/3})\right)
$$
uniformly in $R$ and $l$. The first term can be $T$ along
sequences with $p/\gcd(p,lS)=o(\log m)$. Distinct primes in
the interval are counted only once. In this last sum each
prime counts once per date where its valuation drops.

## What it says

At a fixed lag, the prime powers shared by the two dates
give the exact common divisor. For the reduced ratio the
valuation identity is
$$
 \sum_{q\ \mathrm{prime}}|\nu_q(z_i)|\log q
   =t_i+t_{i+l}-2g_i .
$$
Thus the sum of absolute changes over all prime valuations
and dates is at least $T-O(E)$ on an integer cycle. There is
no choice of a set of primes to make in advance.

The short interval gives a different conclusion. It requires
many prime powers in the denominators of the ratios, even on
positive rational cycles. The interval may depend on the lag.
A height $H$ here means a numerator with size $2^H$.

## What it does not give

Section 4 also bounds the ratio of shared height to total
first-path height on two finite paths. Their corresponding
sites must differ, both paths must have total gap sum linear
in their length, and the mean log height on the first must
be comparable to the maximum log height across both. As
length and maximum log height tend to infinity the upper
limit is at most one half. A pair with bounded gaps attains
this limit. The example need not occur at two shifts of one
lap. Even with abc,
the lower bound on the logarithm of the radical gives neither
that many distinct primes nor that much multiplicative rank.

No upper bound conflicting with the necessary conditions on a
second positive integer cycle has been established.

## What was on file and what is new

[[theory/g0_cycles/L13703_cycle_prime_support_and_arbitrary_circuit_radical_floors/_index|L13703(c1,c2)]]
bounds the cycle radical and the geometric mean of the site
radicals under its effective abc hypothesis.
[[theory/g2_divergence/L14369_rational_valuation_rank_in_short_intervals/_index|L14369]]
compares valuations and prime support in short intervals.
[[theory/g0_cycles/L15374_prime_support_at_a_peak/_index|L15374]]
gives a rank and radical estimate for the sites in a window
at a peak. It needs no abc hypothesis.
[[theory/g0_cycles/L15375_multiplicative_rank_at_every_lag/_index|L15375]]
bounds the rank of ratios at every lag.
[[theory/g0_cycles/L15373_lag_excess_and_denominators/_index|L15373]]
uses the denominator of a difference and averages over lags.

Here the whole common divisor of the two numerators at one
lag enters an interpolation argument. Large divisors force
the correction points onto one line unless there are few such
dates. The line excludes neighboring matches and restricts
the ratios two dates apart. This gives the bound for the
sum of the log gcds and the possible ratio $7/5$. Taking a
least common multiple over a short window counts each prime
power only up to its maximum multiplicity there. Under abc,
a separate estimate controls the loss in passing to radicals.

## Standing

Proved, tier 0, recorded by Plasma AI. Sections 1 to 5 of
the proof use no external estimates. Section 6 proves an
implication from the stated classical abc inequality. Its
hypothesis is not used in the interpolation argument or the
lower bound for the least common multiple.

The proof and the example with two finite paths come from
the authors' work on shifted cycles. No independent
verification record is filed. Other cards are cited only
for comparison.

## How to verify

In the [[theory/g0_cycles/L15582_cancellation_of_prime_powers_at_a_lag/_proof|proof]],
check the interpolation denominators at the multiplier
prime, then the accounting on each band of heights and the
orientation of the exceptional lag. The argument using abc
first fixes the number of consecutive gaps. Its constants
can depend on that fixed list.

The [[theory/g0_cycles/L15582_cancellation_of_prime_powers_at_a_lag/evidence/_index|finite checks]]
include the closing step in every cyclic comparison. From
the repository root run

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L15582_cancellation_of_prime_powers_at_a_lag/evidence/main.py
~~~

## Roadmap

To turn these estimates into an obstruction for
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|a second positive integer cycle]],
one could seek a lag at which all the ratio denominators
over every interval of length $\sqrt H$ have log least common
multiple $o(H^{3/2})$. This would still leave bounded heights.
The estimates do not supply such a lag.
