---
name: research/g0_cycles/odd_prime_support/peak_support
title: Prime divisors near a cycle maximum
desc: |
  The product of distinct primes near a sufficiently large maximum
  odd site X exceeds X squared. A decomposition into nested intervals
  also gives a bound at records on an escaping orbit.
tags: []
sources: []
created: 2026-12-24T09:08:55Z
updated: 2026-12-24T09:16:43Z
---

# Prime divisors near a cycle maximum

***

Use the shortcut map, which halves even inputs and sends odd $x$
to $(3x+1)/2$. Let $X>e$ be the largest odd site on a positive
integer cycle. Put
$$
 H=\ln X,\quad N=\left\lfloor H/\sqrt{\ln H}\right\rfloor,\quad
 a=\ln3,\quad b=\ln(3/2),\quad
 c=\frac{4\ln2}{a}\left(1-(b/a)^{a/(a-b)}\right).
$$
Among the last $N$ odd sites up to and including $X$, let $w$
count the distinct prime divisors and $R$ be their product.
Uniformly as $X\to\infty$,
$$
 w\ge(c-o(1))\frac H{\ln H},\qquad R\ge X^{c-o(1)}.             \tag{1}
$$
Here $2.0038<c<2.0039$. In particular $R>X^2$ for all sufficiently
large $X$. Both bounds hold for the whole cycle as well.

The proof uses the
[[research/g0_cycles/odd_prime_support/six_sites|common divisor bound for two sites]].
We first remove small valuations close to larger ones for the same
prime. On each of several scales we pass just the largest remaining
valuation per prime from each interval to its parent. This limits
how much large gaps between odd sites can contribute on successive
scales.

## The window and its common divisors

All that is needed is a window of $N$ positive odd integers
$y_0,\ldots,y_{N-1}=X$ with $y_i\le X$ and
$$
             2^{g_i}y_{i+1}=3y_i+1,\quad g_i\ge1\quad(i<N-1)
$$
for integer $g_i$. A record with enough predecessors also qualifies.
On a cycle read the sites cyclically, allowing repetitions for now.
Every odd return at most doubles its input. Hence
$H-N\ln2\le\ln y_i\le H$.

Set $e_i=(g_i-1)\ln2$ for $i<N-1$ and $e_{N-1}=0$.
For an interval $I$ of indices write $n_I=|I|$ and
$E_I=\sum_{i\in I}e_i$. For the whole window $W$,
$$
 E_W=(N-1)b+\ln(y_0/X)+\sum_{i<N-1}\ln(1+1/(3y_i))
       \le bN+o(1).                                            \tag{2}
$$
For $i<j$ put $G_{ij}=\sum_{i\le s<j}g_s$. The common divisor
of $y_i,y_j$ divides the positive integer
$$
 2^{G_{ij}}y_j-3^{j-i}y_i
       =\sum_{i\le h<j}3^{j-1-h}2^{G_{ih}}.
$$
The logarithm of each summand is bounded by the sum over
$i\le s<j$ of $\ln2+e_s$ before $h$ and $a$ thereafter.
Thus with lengths $a+e_s$ per index we have
$$
 \ln\gcd(y_i,y_j)\le \sum_{i\le s<j}(a+e_s)+\ln N.             \tag{3}
$$
The right side is $O(N)=o(H)$ by (2), ruling out repetitions
for large $X$. In particular a cyclic window fits in a least lap.

If an interval is partitioned into consecutive children $J$, give
each child instead the length
$$
 \ell_J=\max(a n_J,(\ln2)n_J+E_J)=a n_J+(E_J-b n_J)_+ .
$$
Here $v_+=\max(v,0)$. Scale the old lengths within $J$
proportionally to sum to $\ell_J$. On a complete child entirely
before or after the split at $h$, this length covers the sum
for that term. On a partial child or the child containing the
split, the loss is at most $b n_J$, the most removed from the
old lengths. At most three such children occur. Consequently
for $i,j$ in the parent with $i<j$,
$$
 \ln\gcd(y_i,y_j)\le t_j-t_i+3b\max_J n_J+\ln N,               \tag{4}
$$
where $t_i$ is the position just before index $i$ in these
rescaled lengths. This bound does not require bounded individual
$g_i$.

## Removing close pairs

At each prime $p$ order its occurrences by decreasing
$m_i(p)=v_p(y_i)\ln p$, breaking ties arbitrarily. Start with
an empty list and keep an occurrence unless it has index distance
at most $L=\sqrt H/\ln H$ from an earlier kept occurrence for
this prime. Assign a discarded occurrence to one such pair.

For each unordered pair the total assigned over all primes is
at most the logarithm of the gcd. Each assignment uses the smaller
valuation and a prime uses each pair at most once. There are
$O(NL)$ pairs, and any one spacing in (3) is counted in at most
$O(L^2)$ of their intervals. By (2) the total loss is
$$
                   O(NL^2+NL\ln N)=o(NH).                     \tag{5}
$$

## Inserting points in an interval

For $m\ge1$ distinct points in an interval of length $T$,
insert them in any order. The sum of distances to the nearest
previous point, omitting the first insertion, is at most
$$
                        T+\frac{T\ln m}{2\ln2}.                \tag{6}
$$
Extensions of the occupied interval cost at most $T$ in total.
For interior insertions follow the sum of $s\ln s$ over gaps $s$
between consecutive inserted points. A split into $u,v$ decreases
the sum by at least $2\ln2\min(u,v)$. Indeed for $v\ge u$ the
decrease increases with $v$ and equals $2u\ln2$ at $v=u$.
If the final span is $D>0$, extensions add at most $D\ln D$
and the final sum is at least $D\ln(D/(m-1))$ by convexity.
This proves (6), with $m=1$ immediate.

For one prime insert positions in decreasing valuation order.
Every valuation mass after the first is bounded by the logarithm
of the gcd with the nearest earlier point. Thus (3) or (4)
bounds their sum by (6) plus the additive error per insertion.

## Passing one valuation per prime to the next scale

Fix an integer $k\ge2$ independently of $H$. Start at the root
$W$ at level $k$. At each level down to level two divide every
interval into $\lfloor H^{1/(2k)}\rfloor$ consecutive children of
sizes differing by at most one. At level $j$, sizes are uniformly
asymptotic to $H^{1/2+j/(2k)}/\sqrt{\ln H}$. Work upwards from
level one. In each interval $I$ retain only the largest remaining
mass for each prime. Let $M_I$ be the sum retained, divided by $H$.

Suppose along a sequence of windows that for a fixed $\alpha>0$,
$$
                 w\le 4\ln2\,\alpha H/\ln H.
$$
Put $h=\alpha/k$. There are nonnegative errors $\epsilon_I$
with sum $o(N)$ over the entire tree for fixed $k$, such that
at level one
$$
 M_I\ge n_I-h(a n_I+E_I)-\epsilon_I,                            \tag{7}
$$
and at higher levels
$$
 M_I\ge\sum_{J\text{ child of }I} M_J
         -h\sum_{J\text{ child of }I}\ell_J-\epsilon_I.          \tag{8}
$$

Indeed at level one the initial mass divided by $H$ equals
$n_I$ up to total error $o(N)$ by the site sizes and (5).
For a prime present in $I$, (3) and (6) apply with
$T=a n_I+E_I$ and at most $1+n_I/L$ points. At higher levels
use (4) and (6) with $T=\sum_J\ell_J$ and at most one point
per child. In both cases
$\ln m\le(\ln H)/(2k)+O_k(\ln\ln H)$.
The logarithmic term in (6), summed over primes and divided by $H$,
therefore costs at most $hT$ up to $o(N)$ over the level, since
the lengths sum to $O(N)$. The extra $T$ in (6) costs $O(N/\ln H)$.
The additive errors in (3) total $O((1+N/L)\ln N)$ per prime
over level one. In (4) they total $O_k(N)$ per prime per level
since the children have comparable sizes much larger than $\ln N$.
After multiplication by $w/H$ these too are $o(N)$. This proves
(7) and (8).

## The remaining mass

Define $A_0=1$, $B_0=0$ and
$$
 A_{j+1}=A_j-ha,\qquad
 B_{j+1}=B_j+h(1-b B_j/A_j).
$$
As long as $A_j>b B_j\ge0$ and $A_j>hb$ at the steps used,
an interval at level $j\ge1$ satisfies
$$
              M_I\ge (A_j n_I-B_j E_I)_+
                     -\sum_{K\subseteq I}\epsilon_K,            \tag{9}
$$
where the sum runs over tree intervals including $I$.
At level one this follows from (7) and nonnegativity.
For the induction use $u=E_J/n_J$ on each child and
$$
 (A_j-B_j u)_+-h(a+(u-b)_+)\ge A_{j+1}-B_{j+1}u
                      \qquad(u\ge0).
$$
For $0\le u\le b$ the difference is $h(1-b B_j/A_j)u$.
For $b\le u\le A_j/B_j$ it is $hb(1-B_j u/A_j)$.
Past that point the difference has slope $B_j(1-hb/A_j)\ge0$.
The case $B_j=0$ follows directly. Sum over the children in (8)
and use $M_I\ge0$.

Take $0<\alpha<c/(4\ln2)$. The recursion is Euler approximation
at times $t=j/k$ to
$$
 A=1-\alpha a t,\qquad B'=\alpha(1-bB/A),\qquad B(0)=0.
$$
Direct differentiation gives $B=(A^{b/a}-A)/(a-b)$. On $[0,1]$,
$$
           A>bB\quad\Longleftrightarrow\quad
           A>(b/a)^{a/(a-b)},
$$
which holds with a positive margin by choice of $\alpha$.
The discrete $A_j$ are exact. The smooth solution for $B$ has
one-step error $O_\alpha(k^{-2})$ and the update multiplies earlier
errors by $1-hb/A_j\in[0,1]$ for large $k$. Thus the discrepancy
is $O_\alpha(1/k)$ uniformly. Fix $k$ large enough that (9) applies
and $A_k-bB_k>0$.

By (2) and (9) we have $M_W\ge(A_k-bB_k)N-o(N)$. Yet $M_W\le w$
because only one mass at most $H$ per prime remains. This is
impossible since $w=O(H/\ln H)=o(N)$. Taking $\alpha$ arbitrarily
close to the threshold proves the bound for $w$. Now $R\ge w!$
and $\ln(w!)\ge w\ln w-w$, proving (1).

For the displayed decimal bounds one can enclose $\ln2,\ln3$
and $\ln(b/a)$ using the first 40 terms of
$\ln x=2\sum_{j\ge0}v^{2j+1}/(2j+1)$, $v=(x-1)/(x+1)$,
with error at most $2|v|^{81}/(81(1-v^2))$. For the exponential
of $(a/(a-b))\ln(b/a)\in(-2,0)$ the degree 30 Taylor error
is at most $2^{31}/31!$.

The [[theory/g0_cycles/L13703_cycle_prime_support_and_arbitrary_circuit_radical_floors/_index|whole-cycle radical estimates in L13703(b,c)]]
use provisional inputs. The window bound above is elementary.
It gives no lower bound of this order for a specified site.
It permits the site logarithms to be spread over many primes.
To exclude large cycles by this argument one would need a
competing restriction on their primes.
