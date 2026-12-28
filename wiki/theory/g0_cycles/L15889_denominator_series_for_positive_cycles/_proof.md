---
name: theory/g0_cycles/L15889_denominator_series_for_positive_cycles/_proof
desc: |
  Choose a single small site per cycle. At each complete block
  boundary its forward word satisfies a one-sided count test.
  Factoring lists of blocks at their first minimum saves a factor
  of the length. Strict entropy concavity pays for the last partial
  block.
tags: []
sources: []
created: 2026-12-27T02:31:30Z
updated: 2026-12-27T02:31:30Z
---

# theory/g0_cycles/L15889_denominator_series_for_positive_cycles/_proof

***

For [[theory/g0_cycles/L15889_denominator_series_for_positive_cycles/_index|L15889]]
use the spacing and height calculations of
[[theory/g0_cycles/L15888_total_period_below_half_odd_density/_proof|L15888, Section 1]],
and its Section 4 for lower examples. Write $\xi=\log_3 2$ and
$h=H_2(a)$. We give the word count for both ranges. It also
explains the extra logarithmic factor in passing from sites to
cycles below half density.

## 1. Selecting a starting site

Extend the parities $w_i$ periodically and let $J_0=0$,
$J_{i+1}-J_i=w_i$ for all integers $i$. Write $p$ for the odd
fraction of this particular cycle. We will select one site whose
preceding $r$ bits contain at most $\sigma r$ ones for every $r$,
with a fixed $\sigma<\xi$. As in (2) of L15888, iteration gives
height at most $1/(2(1-3^\sigma/2))$. The next
$t=\lceil d\log_2 B\rceil$ bits separate distinct starts by
$2^t/B^d\ge1$. Thus each word accounts for a bounded number of
cycles over **all** periods together, even if $t$ spans several
laps. This includes $t=0$.

**Lower range $0<p\le a<1/2$.** Fix $1/2<\rho<\xi$ and use
$\sigma=\rho$. Put $X_i=J_i-\rho i$. Let $I$ consist of those
$i$ with $X_i<X_j$ for every $j<i$. These strict records form
a nonempty periodic set since $X$ drops by $n(\rho-p)>0$ every
lap and tends to $+\infty$ into the past. Choose a member of $I$
maximizing the periodic function $J_i-pi$ on $I$. Take this
member as the new origin and recenter $J,X$. The past bound
holds by the record condition.

End a block at the first strict drop of $X$ below its value at
the start of that block. Equality stays inside the block. Starting
at the chosen origin these block ends are exactly the subsequent
records. At **every** completed block boundary $u$,
$$
 D(u,J_u):=au-J_u\ge0,                                         \tag{1}
$$
by maximality for $p$ and $p\le a$.

Suppose the prefix ends with $\ell>0$ bits of an incomplete block
after $u=t-\ell$ completed letters. Let $m\ge\ell+1$ be the length
of the entire next block. The last $\ell$ letters of our prefix
have at least $\rho\ell$ ones. The first $m-1$ letters of that
block have at least $\rho(m-1)$ ones. Applying (1) at $u+m$ gives
$$
 D(u,J_u)\ge \rho(m-1)-am\ge(\rho-a)\ell-a.                    \tag{2}
$$
This also applies when $u=0$. No choice of $m$ needs counting.

**Upper range $1/2<a\le p\le c<\xi$.** Use $\sigma=c$ and
take the origin at a global minimum of $J_i-pi$. The past bound
follows from $J_{-r}+pr\ge0$. Now take single bits as blocks and
put $D(u,j)=j-au$. Every prefix satisfies $D(u,J_u)\ge0$.
There is no incomplete block.

## 2. A count at all block boundaries

Use independent Bernoulli bits of mean $a$ to count words. This
law is only a counting device. We assume no randomness of the
chosen sites. The block length $T$ has an exponential moment.
In the lower range $T>v$ forces at least $\rho v$ ones in the
first $v$ bits, of probability at most
$(e^{-s\rho}(1-a+ae^s))^v$ for $s>0$, with base below one for
small $s$ since $a<\rho$. In the upper range $T=1$.

Let $P$ be the series in length and weight of one complete block,
each word contributing its Bernoulli probability. Products count
ordered lists with product mass. Let $q_{u,j}$ be the mass of
lists with $u$ letters, $j$ ones, and nonnegative cumulative
deficit at **every** block boundary. Include the empty list and
write $q$ for this series. For any fixed $\eta>0$ we claim
$$
 Q_u=\sum_j e^{-\eta D(u,j)}q_{u,j}
     \ll_\eta(1+u)^{-3/2},                                     \tag{3}
$$
with the fixed density parameters also allowed in constants.

To see this, cut an unrestricted list at the first minimum of
its cumulative deficit on block boundaries, including the initial
zero. Reverse the order of the blocks on the left, leaving each
block intact. This produces a list with strictly negative partial
deficits at positive block counts and a list with weakly
nonnegative partial deficits. Conversely reversing the first list
back and joining gives the first minimum at that join. The
product mass, length, and weight are unchanged. With $q_-$ the
series for the first list including the empty one, we have
$$
 (1-P)^{-1}=q_-q,\qquad
 \sum_{r\ge1}\frac{P^r}{r}=\log q_-+\log q .
$$
These are formal series with finitely many terms at each fixed
length. Since deficits add, the nonconstant terms of the first
logarithm have strictly negative deficit and those of the second
have nonnegative deficit. Thus restricting the left side to total
deficit at least zero gives exactly $\log q$.

Multiply each coefficient by $e^{-\eta D(u,j)}$ and sum over $j$
at each length. This respects multiplication. Let $W_u$ denote
the resulting coefficients of $\log q$. They are nonnegative,
$W_0=0$, and the series of $Q$ is the exponential of the series
of $W$.

For $u\ge1$ and $r\le\epsilon u$, the mass from $P^r$ at length
$u$ is at most
$e^{-su}(\mathbb E e^{sT})^r$ for fixed sufficiently small $s>0$.
Choose $\epsilon>0$ small enough for exponential decay after
summing, since the tilt is at most one on the retained terms.
For $r>\epsilon u$ use $1/r\le1/(\epsilon u)$. At each $(u,j)$
the mass summed over all numbers of blocks is at most
$\binom uj a^j(1-a)^{u-j}$, since parsing a word is deterministic
and admits at most one complete list. The maximum is
$O_a(u^{-1/2})$ by Stirling's formula. The weights
$e^{-\eta D(u,j)}$ sum to at most $(1-e^{-\eta})^{-1}$ over
the admissible $j$, even if $au$ is an integer. Hence
$W_u\ll_\eta u^{-3/2}$.

In a convolution of $r$ copies of $W$ at length $u>0$ one
length is at least $u/r$. Choose its position and sum freely
over the other lengths. The selected length is then fixed.
The coefficient is at most
$C_\eta r^{5/2}u^{-3/2}\|W\|_1^{r-1}$. Sum with the factor
$1/r!$ to obtain (3), with $Q_0=1$.

## 3. Converting to a number of prefixes

Write $\gamma=|\ln((1-a)/a)|>0$. A word of length $u$ and weight
$j$ has Bernoulli probability $2^{-uh}e^{\gamma D(u,j)}$ in
the corresponding range. For $0<\eta<\gamma$, (3) therefore
bounds the number of complete lists passing **all** boundary
tests and ending with $D(u,j)\ge s$ by
$$
 O_\eta\left(2^{uh}(1+u)^{-3/2}e^{-(\gamma-\eta)s}\right).     \tag{4}
$$
For a complete prefix use $u=t$, $s=0$. This settles the upper
range.

For the partial block in the lower range take $s$ from (2).
The $\ell$ bits have at most $2^{\ell H_2(\rho)}$ possibilities
by the Bernoulli-$\rho$ bound for weight at least $\rho\ell$.
By strict concavity,
$$
 (H_2(\rho)-h)\ln 2<\gamma(\rho-a).
$$
Choose $\eta$ small enough to retain the inequality with
$\gamma-\eta$ on the right. Multiplication by (4) gives
$O(2^{th}(1+t-\ell)^{-3/2}e^{-\delta\ell})$ for some
$\delta>0$. Sum over $\ell$, splitting at $t/2$. Both ranges
have at most $O(2^{th}(1+t)^{-3/2})$ prefixes. The bounded
multiplicity from Section 1 gives the claimed cycle count.

For another deduction in the lower range take large $B$. The
periods below $(dh/2)\log_2 B$ give $O(B^{dh/2})$ cycles by
counting all binary words, each determining at most one periodic
point by the affine return equation. For all other cycles divide
the total period bound in L15888 by this threshold.

## 4. The endpoint and the examples

Take $d=2$. In the shell $2^j\le b(C)<2^{j+1}$, $j\ge0$,
multiply the upper count at $B=2^{j+1}$ by $2^{-2hj}$.
The result is $O((1+j)^{-3/2})$, summable in $j$.

For $d=1$ use Section 4 of the proof of L15888 with $\alpha=a$.
Round $am$ down in the lower range and up in the upper range.
If $a<c$ the upper approximation is within the interval for
all large $m$. If $a=c$ is rational, take multiples of its
reduced denominator. For each allowed large $m$ the site count
in (8) divided by $m$ gives the reverse order for cycles. The
same section gives a positive fraction of the sites at exact
denominator and least period $m$ for a set of allowed $m$ of
positive lower density. Divide by $m$ again. At an irrational
singleton no rational $p$ qualifies.
