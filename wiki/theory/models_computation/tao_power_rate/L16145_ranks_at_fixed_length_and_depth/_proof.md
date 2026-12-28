---
name: theory/models_computation/tao_power_rate/L16145_ranks_at_fixed_length_and_depth/_proof
desc: |
  Keep the slopes of the affine iterates between one half
  and three halves. Count visits from exact parity totals.
  Increasing subsequences at the same length and depth
  obstruct mixtures of coordinates.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

***

For [[theory/models_computation/tao_power_rate/L16145_ranks_at_fixed_length_and_depth/_index|the rank obstruction]]
we construct the finite orbit segments before considering
any proposed functions on their sites.

## 1. The class of starts

Put $\theta=\log_3 2$. Choose a word of $N$ departure parities
by the following recursion, starting at $M_0=1$.
$$
  w_s=\begin{cases}1&M_s<1,\\0&M_s\ge1,\end{cases}
  \qquad M_{s+1}=\frac{3^{w_s}}2 M_s .
$$
Induction gives $1/2\le M_s<3/2$. A zero therefore forces
the next letter, if present, to be one. Write
$J_s=\sum_{j<s}w_j$. For $s\ge1$ we have
$$
             M_s=3^{J_s}2^{-s},\qquad
             J_s=\lceil(s-1)\theta\rceil .
$$
Indeed $J_1=0$. At date $s$ we add one precisely if
$J_s<s\theta$, which advances the ceiling by the necessary
amount since $0<\theta<1$.

Call a date selected if its two consecutive parities are $10$
within the word. Every zero except the first letter has a
preceding one, so there are exactly
$$
             N-J_N-1=m(N)
$$
selected dates. There $M_s<1$ and $3M_s/2\ge1$.

Each prescribed parity word selects a unique class modulo
$2^N$. Having prescribed the first $s$ parities, the two
lifts of the current class differ by $2^s$ in the start,
so their sites at date $s$ differ by $3^{J_s}$ and have
opposite parity. This proves the assertion inductively.
Throughout that class,
$$
         T^s x=M_s x+e_s,\qquad
         e_s=\frac12\sum_{\substack{j<s\\ w_j=1}}
                      \frac{M_s}{M_{j+1}} .
$$
Each odd step adds $1/2$ which the subsequent multipliers
transport to date $s$. Thus $0\le e_s\le 3s/2$.

The interval in the statement has length $2^{L-2}$, a
multiple of $2^N$. Every representative stays at least
$3\cdot2^{L-2}>2$ through date $N$. At a selected date,
$$
  2^L\le T^s x<7\cdot2^{L-2}+3N/2<2^{L+1},
$$
where $N\le L-2$ and $L\ge10$. Also $T^s x$ is odd with
even successor, so it is one modulo four.

A repeat through date $N$ implies $T^N x=T^r x$ for some
$r<N$ by continuing the repeated pair to the last date.
For each $r$ this affine equality has at most one solution
in the prescribed class because $M_N/M_r$ has denominator
$2^{N-r}$ in lowest terms. This loses at most $N$ starts.
For $N=L-2-\lceil\log_2 L\rceil\ge4$ there are at least $L$
starts in the class, proving the distinct-site assertion.

## 2. Joint values

Take $N=L-2$. The segment from any selected date to any later
selected date satisfies the hypothesis of (1) on the card.
Consequently the tuples at these dates are pairwise different.
This proves the lower bound without any assumption on the
coordinate formats.

## 3. Mixing the two forms

For every fixed positive integer $p$, arbitrarily long words
from Section 1 contain selected dates
$s_1<\cdots<s_p$ with
$$
               2/3<M_{s_1}<\cdots<M_{s_p}<1 .
$$
In fact for $s\ge2$ the ceiling formula gives
$M_s=(3/2)3^{-\{(s-1)\theta\}}$, using irrationality of
$\theta$ by unique factorization. The fractional parts of
every tail of the multiples of $\theta$ are dense. To see it,
pigeonhole arbitrarily many multiples into equal arcs to get
$q\ge1$ with arbitrarily small $\delta=\|q\theta\|>0$, the
distance to the nearest integer. Starting anywhere in a tail,
the next $\lfloor1/\delta\rfloor+1$ points at spacing $q$ in
the index leave gaps of length at most $\delta$ on the circle.
Now choose successively one multiplier in each of $p$ disjoint
ordered open subintervals of $(2/3,1)$. Each chosen date has
parities $10$ once the word includes its successor.

Fix these dates. With $N=L-2$ and $L$ sufficiently large, the
sites at the chosen dates are strictly increasing for every
representative in the interval. Their positive slope differences
times $x$ dominate the fixed additive errors. All belong to $A_L$.

Take the common finite partition by all the first-form labels
and all the second-form cells. On a cell where a coordinate is
eventually nonincreasing, it must be eventually constant. Infinitely
many strict drops there would give an infinite descending chain.
Thus on every cell all second-form coordinates are nondecreasing
above one common threshold, using finiteness of the partition
and of the family.

Choose $p$ larger than the number of cells and $L$ large enough
for the increasing sites to exceed the threshold. Two are in
the same cell. Their first-form values agree by equality of
length, depth, and labels. No second-form coordinate decreases
from the earlier to the later site. This contradicts (1).
