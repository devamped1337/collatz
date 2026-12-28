---
name: theory/models_computation/tao_power_rate/L16132_fixed_measures_for_two_ladder_kernels/_proof
desc: |
  Read each factor backwards to its first weak ascent.
  Bound long words by parity counting on a short source
  interval. Recover the support of a fixed measure from
  its atoms and count possible exit dates in the finite sums.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16132_fixed_measures_for_two_ladder_kernels/_proof

Use the [[theory/models_computation/tao_power_rate/L16132_fixed_measures_for_two_ladder_kernels/_index|score, kernels, and cutoffs of the statement]].
All arguments are elementary. Write $\log=\log_2$.

## 1. The forward transition

Every start through $16$ reaches one. To check the odd
starts it suffices to use the chains
$$
 \begin{gathered}
 3,5,8,4,2,1,\qquad 9,14,7,11,17,26,13,20,10,5,\\
 15,23,35,53,80,40,20.
 \end{gathered}
$$
The cycle through one loses one unit of score per lap.
On a miss every departure is at least $7$, so
$$
             1\le T^i x\le x\,2^{-i}(3+1/7)^{J_i}.
$$
Since $(3+1/7)^3<32$, this gives $S_i\to+\infty$.
Cutting at a global minimum of the score on any miss
produces a suffix starting in $E$. Conversely a start in
$E$ misses one and its first departure is odd.

Reading a permitted word backwards, its score is negative
at every proper positive time and first reaches a nonnegative
value at the end. Thus its final score lies between zero
and two and its first forward bit is one. For $x\in E$ take
the **first** minimum of $S_i(x)$ over $i\ge1$. Its date
ends a permitted word and the next site belongs to $E$.
Conversely, for a permitted word leading to $E$, the strict
interior inequalities and the subsequent nonnegative scores
force this same first minimum. Its source belongs to $E$.

On $2^b\le x<2^{b+1}$ the first $b$ parities run once through
the binary words of length $b$. Indeed adding $2^j$ preserves
the first $j$ bits and changes the image by $3^{J_j}$,
flipping the next bit. Hence $S_b\ge0$ costs $O(e^{-cb})$ in
reciprocal weight by the binomial tail at $3b/5$. This proves
summability on $E$. Below, exponential bounds of this type
follow by raising the moment generating function of one fair
step to the number of steps, using a small positive parameter
when the threshold exceeds the mean.

## 2. The two kernels

For a word of length $t$ put $j=J_t$. The inverse is
$$
 x_w(y)=l_w^{-1}y-C_w,\qquad
 C_w=\sum_{0\le i<t:\ w_{i+1}=1}2^i3^{-J_{i+1}},
$$
by composing the affine maps. Integrality is a single class
of $y$ modulo $3^j$. It guarantees every intermediate
division, since multiplying by two cannot cancel any factor
of three in a denominator. On positive integers the inverse
steps therefore give positive sites of the required parities.
On the ternary class the inverse sends the free digits to
Haar probability, by a translation and multiplication by
$2^t$. The class measure $3^{-j}$ times $l_w$ is $2^{-t}$,
proving (2) by nonnegative summation.

In the fair reversed walk $p$ is the probability of ever
returning to or crossing zero at positive time. For
$u=11/10$, $(u^2+u^{-3})/2<1$. Starting from score $-3$,
stop $u^{S_i}$ at a nonnegative score or a fixed horizon.
The expectation can only decrease, so the probability of
ever reaching zero or above is at most $u^{-3}$. The first
step is $-3$ half the time, giving $p<1$.

Put $a=1-(3/5)\log 3$. We have $0<a<1/10$ and
$$
 C_w\le \tfrac13\sum_{i<t}2^{ai}<10\cdot 2^{at},\qquad
 l_w\le 3^{2/5}2^{-at},\qquad l_w C_w<16.
$$
Indeed $S_i\ge0$ at each prefix, $2^a>31/30$ by taking
fifth powers, and $3^{2/5}<8/5$. At fixed $t$ the inequality
$0\le5j-3t\le2$ permits at most one $j$. At a common positive
integer target all admissible words of that length have
distinct sources by determinism. These lie in an interval
of length $10\cdot2^{at}$. With $b=\lfloor at\rfloor$,
cover the interval by a bounded number of blocks of length
$2^b$. Each source has $S_b\ge0$, so the number is
$O(2^{at}e^{-cb})$ by parity counting. The same word count
applies at each ternary target by using a positive
representative. Multiplication by $l_w$ proves the desired
row tail for $B$.

For $y>16$ the exact factor $y/x_w(y)$ is
$l_w/(1-l_w C_w/y)$, at most $17l_w$. This gives the tail
for $K$. For large $y$, $x_w(y)>(y-16)/2>16$ automatically
and the relative difference of the factors is $O(1/y)$.
Restricting the output of $K-B$ to $y\le Y$ thus approximates
it in operator norm to $O(1/Y)$ by finite rank operators,
as claimed.

## 3. Atoms of fixed measures

In either equation, positive mass at $x$ requires a permitted
transition from $x$ to some atom of positive mass. Iteration
produces an infinite concatenation, all of whose prefix
scores are nonnegative. Thus $x\in E$. The unique successor
$y$ there gives
$$
         x\mu(\{x\})=y\mu(\{y\})\quad(K),\qquad
         \mu(\{x\})=l_w\mu(\{y\})\quad(B).
$$
These equations apply also at zero atoms in $E$. There is
no incoming contribution to the coordinate equation outside
$E$ by the converse in Section 1.

On an eventually periodic orbit the transitions eventually
repeat because they occur at a subset of the sites of a
finite cycle. Around one transition cycle the product of
slopes is strictly below one, by multiplying the actual
step ratios, with strict positive corrections on odd steps.
Thus $B$ forces zero mass there and on all its feeders, in
agreement with $D_B=0$.

Every other positive orbit consists of distinct sites and
escapes. Its reciprocal sum is finite. Indeed, in octave
$b$ the sites with $J_b>3b/5$ have summable weight by the
binomial bound. All other sites have distinct images after
$b$ steps bounded by $3\cdot3^{3b/5}$, since the affine
formula gives $T^b x\le 3^{J_b}(x2^{-b}+1)$.
This too gives summable weight as $3^{3/5}<2$.
Consequently the infinite product $D_B(x)$ is positive.
For a word from $x$ to $y$ the actual ratios give
$D_B(x)/x=l_wD_B(y)/y$. This proves (3) in both directions.
The assertions for $M_A$ follow by the suffix construction
and reciprocal summability.

## 4. Counting the exits

Expand the sums in (4) in forward order, from $x$ over $n$
words to $y=T^t x$ at total duration $t$. Each contribution
is $1/x$ for $K$ or $D_{B,t}(x)/x$ for $B$, with the
product stopped just before date $t$. The latter formula
again follows by multiplying step ratios. A fixed $x,t$
permits at most one factorization **over all $n$**. The
last word is recovered by the first weak ascent backwards,
and one repeats. A fixed $x,n$ may allow several exit dates.

All earlier sites are at least $7$ since the orbits through
$6$ never exceed $16$. Put $L=\log(3+1/7)<5/3$. Since each
word adds at most two to the score,
$$
 t\le \log x+LJ_t\le \log x+L(3t+2n)/5,
                   \qquad t\ll n+\log x.                           \tag{5}
$$
For fixed $x\in E$ this applies to its actual $n$ transitions,
so their lengths are eventually at most $n^2$ each. Moreover
$$
 y\le x\,2^{-t}(3+1/7)^{(3t+2n)/5}
       \le x((3+1/7)/2)^n < 2^n
$$
eventually, using $t\ge n$. The exit passes the test for $G_n$.

For $G_n$ there is at most one exit per $x$. On a finite
concatenation to date $t$, each boundary is the earliest
score minimum from just after the preceding boundary through
$t$, by the word inequalities. If another exit occurred at
$t'>t$, the terminal test at $t$ would keep all scores up to
$t'$ at least $S_t$, since $t'\le n^3$. The same earliest
minima would still apply and at least one more word would
be needed. Further, $x\le y\,2^{at}$ by the affine formula.
Thus for large $n$, $\log x\le n+an^3\le n^3$. The tests
guarantee nonnegative score through $\lfloor\log x\rfloor$,
a summable majorant after weighting by $1/x$ as in Section 1.
Each fixed $x$ outside $E$ eventually fails by a negative prefix.
Dominated convergence gives the claimed limit for $G_n$ and
$G_n\le F_n$ gives the lower bound.

For the untested sum, (5) and uniqueness at a fixed date
allow $O(N+\log x)$ exits with $n\le N$. For fixed $x$
outside $E$ only finitely many dates contribute. On $E$ the
limsup of the average contribution is $O(D_A(x)/x)$ since
the factor in the numerator tends to $D_A(x)$ with $t$.
To sum these bounds let $b=\lfloor\log x\rfloor$. Dates
$t\ge b$ admit the summable octave majorant
$O((1+b)e^{-cb})$ after averaging, again by $S_b\ge0$.
For $t<b$ one has $(1-a)b<\log y\le n$. There are $O(n)$
such octaves and $O(n)$ possible dates per octave. The
first $n$ bits in each octave require $S_n\ge0$, costing
$O(e^{-cn})$ in reciprocal weight. The total of these terms
over all $n$ is finite before averaging. This proves (4).

Finally each concatenation with $j$ ones ends on a single
odd class modulo $2\cdot3^j$. Since $j\ge n$ the cutoff
$2^n$ sees at most the least positive odd representative.
This explains why (2) alone does not estimate (4).
