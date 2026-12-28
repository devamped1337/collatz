---
name: research/models_computation/tao_power_rate/phrase_boundaries
title: Phrase boundaries on a cycle or an escaping path
desc: |
  Counting first occurrences forces many phrase boundaries in every
  sufficiently large multiplicative window. An escaping path or a
  primitive integer lap from its minimum needs more than any constant
  times the logarithm of its length. Short parses force large rational
  denominators.
tags: []
sources: []
created: '2026-12-24T06:36:14Z'
updated: '2026-12-24T06:36:14Z'
---

# Phrase boundaries on a cycle or an escaping path

***

A way to exclude a permanent component minimum would be to show that
its forward parities admit short descriptions by earlier substrings.
Here is the lower bound such an argument would face. It uses the
finite-place rational Subspace Theorem through
[[theory/g2_divergence/L13796_superlinear_parity_complexity/_index|the finite prefix estimate of L13796]].

## Words and cuts

Use the shortcut map on positive rationals of fixed odd denominator
$q$ along each orbit. The numerators satisfy $x_{i+1}=x_i/2$ for
even $x_i$ and $x_{i+1}=(3x_i+q)/2$ for odd $x_i$. Logs are binary.
Put $\theta=\log 3$ and $b=\theta-1$. Take the $n$ parity bits of
$x_0,\ldots,x_{n-1}$ with these numerators pairwise distinct.
The endpoint $x_n$ may repeat.

Partition the bits into nonempty consecutive phrases. A phrase is
one literal bit or a copy of an equal substring starting strictly
earlier in the word. Source and target may overlap. A boundary at
$t$ lies between positions $t-1$ and $t$, with positions numbered
from zero. Write $r$ for the number of phrases and put

$$
H=1+\log(x_0+q).
$$

The word, the initial state, the denominator and the parse may all
vary. For every fixed integer $D\ge5$, along any sequence of positive
integers $m$ with $Dm\le n$ and $H=o(m)$, the number of boundaries
strictly between $m$ and $Dm$ satisfies

$$
B(m,Dm)\ \ge\ \frac{D-1-2b}{4b}-o(1).                         \tag{1}
$$

In particular, whenever $n/H\to\infty$,

$$
\frac{r}{\log(n/H)}\longrightarrow\infty.                    \tag{2}
$$

## First occurrences in a window

Set $a=4b/(D-1-2b)$, so $0<a<1$ since $b<3/5$.
Let $k=\lfloor am\rfloor$ and $N=Dm-k+1$. Count the distinct
length-$k$ factors wholly in the first $Dm$ bits by $p_N(k)$.
Here $k/N$ tends to a positive constant below one and both
$\log x_0$ and $\log q$ are $o(k)$. Thus
[[theory/g2_divergence/L13796_superlinear_parity_complexity/_proof|the prefix case in the whole-period argument of L13796]]
gives

$$
p_N(k)\ge
\min\left(N,\frac{\sqrt{k^2+4Nk/b}-k}{2}\right)-o(m).
$$

The second entry divided by $m$ tends to the positive root $u$ of
$bu(u+a)=(D-a)a$. This root exceeds two since
$(D-a)a>(D-1)a=b\cdot 2(2+a)$. Also $N/m\to D-a>2$.
So there are at least $2m-o(m)$ distinct factors.

At most $m$ of their first occurrences start before $m$.
For large $m$, $k>1$. A first occurrence cannot fit inside a literal.
Inside a copy it would have an earlier occurrence by translation,
even if the two occurrences overlap. Thus every remaining first
occurrence straddles a boundary strictly inside $(m,Dm)$. Each
boundary has at most $k-1$ straddling starts. This proves (1).

For (2), start at $m_0=\lceil\sqrt{nH}\rceil$ and use the disjoint
open intervals $(D^jm_0,D^{j+1}m_0)$ ending by $n$. There are
$\log(n/H)/(2\log D)+O(1)$ of them. The error in (1) is uniform
over these intervals for fixed $D$, since any sequence of offending
intervals still has $H/m\to0$. Consequently

$$
\liminf\frac r{\log(n/H)}
\ge \frac{D-1-2b}{8b\log D}.
$$

Taking arbitrarily large fixed $D$ proves (2). This argument gives
no rate for taking $D$ to infinity with $n$.

## A bound from the running maximum

There is a second bound without the Subspace Theorem. Put
$M_t=\max_{0\le i\le t}\log(x_i+q)$. At a copy starting at $t$
with source $s<t$ and length $L$, cancellation along the common
word gives $2^L\mid x_t-x_s$, as in
[[theory/g0_cycles/L13519_cycle_repeat_separation/_index|the separation argument of L13519]].
Thus $L<M_t$. A literal has length at most $M_t$. For any integers
$0\le u<v\le n$,

$$
 B(u,v)+1\ge (v-u)/M_v.
$$

Indeed every phrase meeting $[u,v)$ starts before $v$.
Writing $J_i$ for the number of odd inputs before $i$ gives

$$
 M_v\le \log x_0+\max_{0\le i\le v}(\theta J_i-i)
 +\sum_{j<v,\ x_j\ \mathrm{odd}}\log(1+q/(3x_j))
 +\log(1+q).
$$

This follows by multiplying the step ratios up to each $i$.
For $q=1$ the sum is at most $\log(v+1)$ by distinctness and
telescoping the larger factors $1+1/j$ for $1\le j\le v$.
Thus on a fixed integer escape with $\log x_i=o(i)$, or just
$\max_{i\le v}(\theta J_i-i)=o(v)$, the boundary count tends
to infinity in every window $(m,\lfloor Dm\rfloor)$ for fixed
real $D>1$. Without this extra control, (1) gives a lower bound
growing with the ratio $D$.

## Consequences for a permanent minimum

On a fixed escaping integer path every prefix has distinct departures
and $H$ is fixed. Thus $r/\log n\to\infty$ for every choice of
parses, including independent choices at each length. This applies
to every fixed starting point on that path.

On a primitive rational cycle start the lap at its least value $z=x_0/q$
and let $K$ count odd inputs. The logarithmic gap in
[[theory/g0_cycles/L13505_cycle_spread_five_halves/_index|L13505(b)]]
concerns integers $n,K$ and applies also here. With $\ln$ denoting
the natural logarithm, the product identity gives

$$
 2^{-53}K^{-25/6}< n\ln 2-K\ln 3
 =\sum_{j<n,\ x_j\ \mathrm{odd}}\ln(1+q/(3x_j))
 \le K/(3z).
$$

Hence $H\le\log q+O(\log n)$. Along any sequence of primitive
integer cycles with $n\to\infty$, (2) gives $r/\log n\to\infty$.
The same holds for rational cycles with $\log q\le n^{1-\epsilon}$
for any fixed $\epsilon>0$. Equivalently, if $r=O(\log n)$ along
a family of such minimum-start laps, then for every fixed
$\epsilon>0$ eventually $\log q>n^{1-\epsilon}$. No spread
restriction is used.

A component minimum in a cyclic component can lie off the cycle.
The lap bound concerns the cycle's own minimum. For an integer
component minimum $y$ whose path first enters a cycle after $t$
steps, all $t+n$ departures through one full period from the entry
site are distinct, so (2) applies directly with $H=1+\log(y+1)$.
Since $y\le z$, this also forces
$r/\log(t+n)\to\infty$ as $t+n\to\infty$ for integer components.

[[theory/g0_cycles/L13562_block_power_cycle_word_length/_index|L13562 bounds laps built from powers with intervening words]].
[[theory/g2_divergence/L14201_total_period_cost_of_distinct_departures/_index|L14201 prices a fixed number of periodic pieces]],
and [[theory/g2_divergence/L14345_parity_order_from_two_window_lengths/_index|L14345 bounds the combined length of two disjoint copies]].
Here the number of pieces can grow and their sources need only
start earlier. The extra step beyond L13796 is to count first
occurrences separately in disjoint windows.

To turn this into an exclusion, one would need an upper bound from
the minimum condition, for example $O(\log n)$ phrases on arbitrarily long
prefixes of an escape. For cycles a uniform upper bound of that
order would only give finiteness. One would also need to exclude
the finite remainder, and these asymptotic estimates supply no
computable cutoff. Repeating a lap does not furnish longer words
with distinct departures.
