---
name: research/models_computation/tao_power_rate/ternary_increments
title: Signed ternary increments in short intervals of binary logarithms
desc: |
  A signed sum at one or two depths has discrepancy of order at most
  the square root of the depth. Even after omitting small targets,
  intervals just wider than the inverse square root recover the
  full contribution from escaping paths.
tags: []
sources: []
created: 2026-12-24T05:45:42Z
updated: 2026-12-27T05:30:29Z
---

# Signed ternary increments in short intervals of binary logarithms

***

Use the odd map $Sz=(3z+1)/2^{g(z)}$, where $g(z)=v_2(3z+1)$.
For independent gaps $a_i$ of law $\Pr(a_i=k)=2^{-k}$ for
$k\ge1$, set $H_i=a_1+\cdots+a_i$ and
$$
 R_n(y)=3^n\Pr\left(\sum_{i=1}^n 3^{i-1}2^{-H_i}
                                \equiv y\bmod 3^n\right).
$$
The negative powers use the inverse of two modulo $3^n$.
Write $R(y)=\lim_n R_n(y)$ and put
$$
       c=\tfrac12\ln(4/3),\qquad D=\sum_{y>0\ {\rm odd}}\frac{R(y)}{y(3y+1)}.
$$
By [[theory/models_computation/tao_power_rate/L13797_positive_sampling_of_ternary_densities/_proof|L13797 (5)]],
$c-D$ is positive exactly when some positive orbit escapes,
meaning it leaves every finite set. The
[[research/models_computation/tao_power_rate/balanced_targets|balanced first visit test]]
takes the largest component contribution to this difference.

## Two depths and one interval

Let $q$ tend to infinity through denominators of continued
fraction convergents to $\theta=\log_2 3$. Set $N=q^2$. For
a half-open interval $I$ of length $\delta$ on
$\mathbb T=\mathbb R/\mathbb Z$ put
$$
 U_N(I)=\sum_{\substack{1\le y\le3^N,\ y\ {\rm odd}\\
                         \{\log_2 y\}\in I}}
                   \frac{R_{2N}(y)-R_N(y)}{y}.
$$
Uniformly in $I$,
$$
          U_N(I)=\delta U_N(\mathbb T)+O(\sqrt N).                \tag{1}
$$
If $q\delta\to\infty$ then
$$
 \frac1{N\delta}\sum_{\substack{N^{101/100}<y\le3^N,\ y\ {\rm odd}\\
                             \{\log_2 y\}\in I}}
                  \frac{R_{2N}(y)-R_N(y)}{y}\longrightarrow c-D . \tag{2}
$$
For example take $I=[0,(\ln q)/q)$. The signed sum is then
$O(q\ln q)$. An independent $o(q\ln q)$ estimate even along
a subsequence would exclude escape. Equation (1) by itself
only controls the deviation from the full sum. The last
section gives the same test at a single depth.

## One more digit

Put $G_t(z)=\sum_{j<t}g(S^jz)$ and
$$
 B_t(z)=\frac{3^t z}{2^{G_t(z)}S^t z}
       =\prod_{j<t}\frac{3S^jz}{3S^jz+1},\qquad Q(z)=\lim_t B_t(z).
$$
Use the signed sources $\overline\tau_i(z)$ of L13797 (3),
summed over durations. For $y\le3^n$ subtract (4) there at
two consecutive depths after summing durations. The new term
$\overline V_{n+1}$ vanishes on this range. By (2) there,
$$
 \frac{R_{n+1}(y)-R_n(y)}y
   =\sum_{i=0}^n\sum_z \overline\tau_i(z)
                  B_{n-i}(z)[S^{n-i}z=y].                         \tag{3}
$$
This is the increment in
[[theory/models_computation/tao_power_rate/L15575_bilinear_tests_on_ternary_rows/_proof|L15575 (5) to (8)]]
after summing over durations.
[[theory/models_computation/tao_power_rate/L15382_ternary_rows_and_escape/_index|L15382(a)]]
gives its limiting masses by component and level.

The sum over positive odd $y\le(3/2)^n$ tends to $c-D$.
Indeed $Sz+1\le(3/2)(z+1)$, with $Sz+1\le z+1$ when
$g(z)\ge2$. Consecutive unit gaps consume one factor of two
from $z+1$ per return, so infinitely many gaps are at least
two. Thus $S^t z=o_z((3/2)^t)$. For every fixed $(i,z)$ the
site eventually falls inside the cutoff. Absolute summability
and L13797 (5) give the limit $\sum_{i,z}Q(z)\overline\tau_i(z)=c-D$.
The same holds through any cutoff between $(3/2)^n$ and $3^n$.

## A block of returns

For $N\le n<2N$ sum (3) on $y\le3^N$ and telescope in $n$.
For each source $(i,z)$ we take $t=n-i\ge0$, a consecutive
interval of at most $N$ dates. We can first count without
the upper cutoff on $y$. Indeed $S^t z+1\le(9/4)^N(z+1)$,
so the omitted terms require $z+1>(4/3)^N$. Their absolute
cost is $O_P(N^{-P})$ for every $P>0$ by the log moments in
L13797 (3), allowing a factor $N$ for the number of dates.
In particular $U_N(\mathbb T)/N\to c-D$ by taking the mean
of $B_t(z)$ for each fixed source and using absolute summability.

Read the phase modulo one as
$$
       \log_2(S^tz)\equiv \log_2 z+t\theta-\log_2 B_t(z).
$$
Within a block of $q$ dates write $b,d$ for the initial and
last weights $B_t(z)$. Freezing at $b$ costs at most $q(b-d)$
in the weights. For the phases, write $p/q$ for the convergent.
Starting at the actual initial phase, successive steps $p/q$
give one point in every cell of a translated grid of mesh $1/q$.
The true points differ from these by at most
$1/q+\log_2(b/d)$ since $|\theta-p/q|<q^{-2}$.
Only points within this distance of an endpoint can change
membership. Thus the error against $\delta$ times the sum
of weights on this block is
$$
       O\big(1+q(b-d)+qb\min(1,\log_2(b/d))\big)=O(1+q(b-d)).
$$
For the last inequality split at $d=b/2$. There are at most
$q$ complete blocks and one shorter block. The drops $b-d$
sum to at most one by monotonicity. This gives error $O(q)$
uniformly for each source, proving (1) by absolute summability.

## Removing small targets

Since $q\delta\to\infty$, the preceding block bound makes
the sum of the weights selected by $I$ at most $O(N\delta)$
per source. To remove the small sites it therefore suffices
to bound the loss by $o(N\delta)$ for each fixed source.
On any orbit entering a cycle the entire sum of $B_t(z)$
is finite, since each circuit multiplies the weight by a
constant less than one.

On an escaping path every interval of length $H$ contains
at most $O((1+H)^s)$ sites, where $s=\log_2(63/32)$.
Here is the argument of the manuscript at `endpoint_count`
applied to this path. Cover the interval by at most two
blocks of $2^l$ consecutive integers with $2^l\asymp 1+H$.
For the shortcut map $T(2x)=x$, $T(2x+1)=3x+2$, the
$l$-step parity words in a block occur once each, by lifting
one binary digit at a time. At a fixed number $j$ of odd
departures the images have slope $3^j/2^l$ and additive
terms between zero and $(3/2)^j-1$, by putting the odd
steps last for the largest intercept. The images on the
escaping path are distinct. Thus $j\le3l/5$ gives at most
$O(3^{3l/5})$ sites after summing over $j$. For larger $j$
bound the count by summing $(3/2)^{j-3l/5}$ over every word,
giving $(5/2)^l(2/3)^{3l/5}$. Both bases are below $63/32$.

In $[2^k,2^{k+1})$ the selected sites lie in at most two
intervals of length $O(\delta 2^k)$. Summing the last estimate
over octaves gives at most
$$
        O\big(\log N+(\delta N^{101/100})^s\big)=o(N\delta)
$$
sites through the lower cutoff in (2). Indeed $\delta\ge N^{-1/2}$
eventually and $51s<50$ since $(63/32)^{51}<2^{50}$.
Each weight is at most one. This proves (2).

## A single depth

Both (1) and (2) hold also with $R_{2N}(y)-R_N(y)$ replaced
by $R_N(y)-1$. In particular without any interval restriction,
for **all** integers $N\to\infty$,
$$
           \sum_{1\le y\le3^N,\ y\ {\rm odd}}
                    \frac{R_N(y)-1}{y}=(c-D)N+o(N).              \tag{4}
$$

Indeed $R_0=1$. Sum the increments for $0\le n<N$.
The source terms in (3) work exactly as above, with the
dates for source $(i,z)$ now $0\le t<N-i$. The mean of
$B_t(z)$ still gives $Q(z)$, and for (4) no approximation
by a rational rotation is needed. On $y>3^n$ one must add
the term
$$
 \overline V_{n+1}(y)=[y>3^n]\,e_n(y)/y,\qquad
 e_n(y)=R_{n+1}(y)-R_n(y).
$$
By [[theory/models_computation/tao_power_rate/L13783_one_more_parity_bit/_proof|L13783 (1)]]
after summing durations, $e_n$ has mean zero and mean
absolute value $O((1+n)^{-2})$ on residues modulo $3^{n+1}$.
The odd integers run through all residues in one period.
Thus every interval sum of $e_n$ on odds is
$O(3^{n+1}(1+n)^{-2})$, by removing whole periods.

On an octave $[2^k,2^{k+1})$ the restrictions on $y$ in
either sum select at most two intervals, even with the
extra cutoff $y>3^n$. By partial summation their contribution
from $\overline V_{n+1}$ is $O(2^{-k}3^{n+1}(1+n)^{-2})$.
Only $2^{k+1}>3^n$ contributes. Summing first in $k$ and
then in $n$ gives $O(1)$ uniformly in both cutoffs and
the interval. This proves the single depth assertions.
