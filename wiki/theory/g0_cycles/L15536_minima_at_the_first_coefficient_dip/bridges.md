---
name: theory/g0_cycles/L15536_minima_at_the_first_coefficient_dip/bridges
desc: |
  Count positive paths with a prescribed weight and control their
  occupation near zero. The probability of a forced order in a
  mixed pair pays for the loss of that pair in a Fourier bound.
tags: []
sources: []
created: 2026-12-26T11:47:46Z
updated: 2026-12-26T11:47:46Z
---

# theory/g0_cycles/L15536_minima_at_the_first_coefficient_dip/bridges

***

This supplies the path estimates for
[[theory/g0_cycles/L15536_minima_at_the_first_coefficient_dip/_index|the first coefficient dip]]
and [[theory/g0_cycles/L15537_cycle_minima_in_a_prescribed_prefix/_index|the count at a prescribed real value]].
The bits outside the free interval can be fixed arbitrarily.
The estimates below are uniform in those bits.

## 1. Positive paths of fixed weight

Write $\theta=\log_2 3$ and $\beta=1/\theta$. Fix $0<\rho<\beta$
and $Z>0$. Choose $n$ bits with $q$ ones, $p=q/n\in[\rho,\beta)$.
For $0<z\le Z$ let
$$
 H=z+n-\theta q\ge1,\qquad
 V_i=H+\theta\sum_{j<i}w_j-i\quad(0\le i\le n).
$$
The bits are indexed from zero, so $V_0=H$ and $V_n=z$.
A positive path has $V_i>0$ throughout. We claim that
$$
 \#\{\text{positive paths}\}\asymp_{\rho,Z}\frac Hn\binom nq .
 \tag{1}
$$
For a constant $M=M(\rho,Z)$ at least half of these paths satisfy
$$
 \sum_{\substack{0\le i\le n\\i\ {\rm even}}}2^{-V_i}\le M.
 \tag{2}
$$
On (2) the sum over all dates is at most $3M$. Each odd date
costs at most twice the preceding even date, including when
the endpoint has odd index.

Use independent bits of mean $p$ before imposing their sum.
The weight condition gives the uniform word and has probability
$\asymp_\rho n^{-1/2}$. More generally the largest atom for a sum
of $l$ bits has order $l^{-1/2}$, uniformly also at $p=\beta$.
Indeed the ratio of consecutive masses at $i,i+1$ is
$(l-i)p/((i+1)(1-p))$. This gives a mode at
$\lfloor(l+1)p\rfloor$, in particular at $q$ for $l=n$.
Throughout a distance $\sqrt l$ from the mean the ratios are
$1+O_\rho(l^{-1/2})$ for large $l$, so these masses are comparable.
Their sum is bounded below by Chebyshev's inequality.

Reverse the bits. The increments from $z$ to $H$ are $1-\theta w_j$
with mean $\mu=1-\theta p=(H-z)/n>0$. For a fixed list with
sum $s=H-z$, let $S_0=0,S_1,\ldots,S_n$ be its partial sums
and $m$ their minimum. For each integer $0\le j<s$ cut after the
last $i$ with $S_i\le m+j$. We have $i<n$ and
$m+j-1<S_i\le m+j$ since steps are at most one. Thus these cuts
are distinct. The rotated sums are positive before wrapping by
the choice of $i$ and afterwards by $s+m-S_i>0$.
Averaging rotations with multiplicity gives conditional survival
probability at least $\lceil s\rceil/n\gg_Z H/n$. This includes
$0<s<1$ because $H=s+z\le s+Z$.

## 2. The upper bound

Let $K_l(u,v)$ be the probability of reaching exactly $v>0$
from $u>0$ in $l$ independent reversed steps, staying positive.
At zero steps use the identity kernel. For $l\ge1$,
$$
 K_l(u,v)\ll_\rho l^{-1/2}
 \min\{1,(1+u)(\mu+l^{-1/2})\}
 \min\{1,(1+v)l^{-1/2}\}.
 \tag{3}
$$
This includes $\mu=0$. We give the survival estimate first.

For increments of absolute value at most one, mean $\mu\ge0$,
and variance bounded below by a positive constant, start at
$0<u<\sqrt j$. Stop at the first exit from $(0,\sqrt j)$
or at step $j$, whichever comes first. For the stopping time
$\tau$ and stopped position $X_\tau$, summing conditional
increments gives
$$
 \mathbb E X_\tau=u+\mu\mathbb E\tau,\qquad
 c_0\mathbb E\tau\le\mathbb E X_\tau^2
 \le C\sqrt j(1+u+\mu\mathbb E\tau).
$$
Before stopping, the conditional increment of the square is at
least the variance. The upper bound follows from
$-1\le X_\tau\le\sqrt j+1$ by bounding $X_\tau^2$ by
$1+(\sqrt j+1)(X_\tau+1)$.
When $\mu\sqrt j$ is sufficiently small, absorption gives
$\mathbb E\tau\ll(1+u)\sqrt j$. The probability of reaching
the upper level is at most $\mathbb E(X_\tau+1)/\sqrt j$.
Survival for $j$ steps thus has probability at most this plus
$\mathbb E\tau/j$, hence $O((1+u)/\sqrt j)$.

For $l$ steps use $j=\min(l,\lfloor c/\mu^2\rfloor)$ for small
fixed $c$, or $j=l$ at zero drift. If $j=0$ or $u\ge\sqrt j$
the trivial probability bound suffices. This proves the first
survival factor in (3) up to constants. For reversed and negated
increments $\theta w_j-1$ the walk is bounded above by the
centered one, using the same independent uniforms to sample bits
of means $p$ and $\beta$. The centered survival bound gives the
last factor. Variances here are uniformly positive in terms of
$\rho$. Use these two bounds for the first and last thirds,
working backwards from $v$ in the last. After fixing the two
outer blocks the middle must hit one specified displacement.
Its binomial atom supplies the remaining factor. This is the
three-block argument of the
[[research/models_computation/survival_sturmian_cocycle_l47/doors/sharp_survival/positive_walk_toolkit|centered walk estimate (9a)]],
with drift allowed. Bounded lengths cost only a constant.

Since $\mu l\le H$ for $l\le n$ and $H\ge1$, (3) gives
$$
 K_l(u,H)\ll_\rho (1+u)H(l+1)^{-3/2}\qquad(0\le l\le n).
 \tag{4}
$$
Indeed $(1+\mu\sqrt l)\min(1,H/\sqrt l)\le 2H/\sqrt l$
for $l>0$. Taking $u=z,l=n$ and dividing by the weight
probability proves the upper bound in (1).

## 3. Occupation near zero

Uniformly for $j\ge0$,
$$
 \sum_{x>0}(1+x)2^{-x}K_j(z,x)\ll_{\rho,Z}(j+1)^{-3/2}.
 \tag{5}
$$
At $p=\beta$, (3) bounds the kernel by
$O_{\rho,Z}((1+x)(j+1)^{-3/2})$ and the points have spacing
$\theta$ at each fixed time. For $p<\beta$ put
$\Lambda(\eta)=\ln\mathbb E_\beta \exp(\eta(1-\theta w))$.
The ratio of path weights to those at $\beta$ is
$$
 \exp(\eta(x-z)-j\Lambda(\eta)),\qquad
 e^{\theta\eta}=\frac{\beta(1-p)}{p(1-\beta)} .
$$
This ratio depends only on the endpoint. We have $\eta>0$,
$\Lambda(0)=\Lambda'(0)=0$, and $\Lambda''>0$ by the positive
variance under each finite tilt. Put $a=(\ln 2)/2$ and
$c=\Lambda'(a)>0$. For $x-z\le cj$ the ratio is at most
$e^{ax}$. This follows directly for $\eta\le a$ and by
monotonic decrease on $[a,\infty)$ otherwise. The centered
sum with weight $2^{-x/2}$ still converges uniformly. For
$x-z>cj$ the supremum of $(1+x)2^{-x}$ decays exponentially
in $j$. This proves (5).

On the reversed positive bridge the expected sum over all dates is
$$
 \frac{\displaystyle\sum_{j=0}^n\sum_{x>0}
      2^{-x}K_j(z,x)K_{n-j}(x,H)}
      {K_n(z,H)}\ll_{\rho,Z}1 .
$$
The denominator is $\gg_{\rho,Z} H(n+1)^{-3/2}$ by the rotation
bound. In the numerator apply (4) and (5), splitting the convolution
of $(j+1)^{-3/2}$ with itself at $n/2$. The full sum is unchanged
on reversal. Markov's inequality gives (2).

## 4. A sieve for the free interval

Embed the $n$ bits in a word of length $N\ge n$, starting at
position $f$ with all exterior bits fixed. Put
$$
 C=\sum_{i:w_i=1}2^i3^{\#\{j>i:w_j=1\}}
$$
using positions of the **whole** word here. Let $1\le\Delta<2^N$
be fixed and prime to six. Impose weight $q$, positivity, and
optionally (2) on the free bits, with $M$ as above. Write $E$
for this event. In the independent model,
$\Pr(E)\gg_{\rho,Z} n^{-3/2}$ by (1) and (2).
If $n/(\ln N)^4\to\infty$, then
$$
 \Pr(\gcd(C,\Delta)=1\mid E)
   =\frac{\varphi(\Delta)}{\Delta}+O_{\rho,Z}(N^{-3}).
 \tag{6}
$$

The argument adapts the adjacent pairs credited to Hong in
[[theory/g0_cycles/L14507_rational_cycles_with_a_prescribed_numerator/_proof|Lemma 2 of L14507]].
Pair the free bits from the left, exposing each pair total $X_j$
and the last singleton if present. Before the tests, mixed
pairs have independent fair orders. Given the totals, the heights
at pair boundaries and (2) are known. A mixed pair entering at a
height above one admits both orders if its endpoints pass.
At a lower positive height at most one order passes. When all
endpoints pass, the remaining positivity checks concern individual
pair interiors, so they separate over pairs.

For $1<d\mid\Delta$ and $m\not\equiv0\bmod d$, let $y_j$ be
the centered representative modulo $d$ of
$m2^{f+2j}3^{b_j}$, where $b_j$ counts ones strictly after
pair $j$, starting with pair zero. This is $m$ times the change
in $C$ from switching $10$ to $01$ in a mixed pair. The totals
fix all other exponents affected by earlier or later pairs,
so distinct switches add. Write $e(u)=\exp(2\pi\mathrm i u)$.
At the exposed totals,
$$
 \left|\mathbb E\left[{\bf1}_E e(mC/d)\mid
                \text{totals and singleton}\right]\right|
 \le\prod_{j:X_j=1}\max\{1/2,|\cos(\pi y_j/d)|\}.
 \tag{7}
$$
Two permitted orders give the cosine factor. One permitted
order contributes just $1/2$ because the indicator is inside
the expectation. If a test fails on all orders the left side
vanishes. This avoids any loss for a long sequence of low pairs.

Read pairs right to left, with the singleton known. Each $y_j$
is known before drawing $X_j$. None is zero, even for a
nonprimitive frequency, and
$$
                  4y_{j-1}\equiv 3^{X_j}y_j\pmod d .
$$
In every block of $l=\lceil\log_4 d\rceil+1$ successive pairs
some $|y_j|\ge d/13$. Otherwise the differences have absolute
value below $d$, giving integer equalities. The first
representative read would be divisible by $4^{l-1}\ge d$,
which is impossible. At the first such large phase the pair
has conditional probability $2p(1-p)\gg_\rho1$ of being mixed.
Its factor in (7) is then at most $\cos(\pi/13)<1$. All other
factors are at most one. Thus each complete block has expected
product at most $1-c_\rho$ given all preceding blocks in this
order. Iterating, dividing by $\Pr(E)$, and averaging characters
gives
$$
 \left|\Pr(C\equiv0\bmod d\mid E)-1/d\right|
 \ll_{\rho,Z} n^{3/2}\exp(-c_\rho n/\ln d).
 \tag{8}
$$

For large primes take $h=\lceil C_\rho\ln N\rceil$ free bits
at the left of the interval, with $C_\rho$ large enough that
$\max(p,1-p)^h\le N^{-14}$. Choose fixed $P\ge12$ with
$3^h<N^P$ for all sufficiently large $N$. For a prime
$l\mid\Delta$ above $N^P$, fix everything outside this block.
Its weight is determined on $E$. Its carry enters $C$ with a
unit multiplier modulo $l$, by splitting the sum defining $C$
at the two ends of the block. At fixed weight the carry
determines the word by the
[[theory/g0_cycles/L15536_minima_at_the_first_coefficient_dip/_proof|address calculation in Section 1]].
It lies between zero and $3^h-2^h$ by comparison with all ones.
Thus at most one block can give divisibility and $E$, of
independent probability at most $N^{-14}$. Conditioning and
summing over at most $N$ primes costs $O_{\rho,Z}(N^{-10})$
in total.

For primes $l\mid\Delta$ at most $N^P$, truncate inclusion-exclusion
at adjacent even and odd orders around $100\ln N$. These sums
bound the probability of avoiding all those primes from the two
sides, by the alternating partial sums of $(1-1)^r$ when $r$
primes divide $C$. There are $\exp(O((\ln N)^2))$ terms at
$\ln d=O_\rho((\ln N)^2)$. Thus (8) sums to $O_{\rho,Z}(N^{-8})$
under the scale assumption. For the uniform residue law the gap
between the truncations at the larger order $j$ is bounded by
$$
 \frac1{j!}\left(\sum_{l\mid\Delta,\ l\ {\rm prime}}l^{-1}\right)^j
 \le\left(\frac{e(1+\ln(N+1))}{j}\right)^j=O(N^{-8}),
$$
using $j!\ge(j/e)^j$ by integral comparison. The uniform
probability lost above $N^P$ is at most $N^{1-P}$. This proves
(6). Finally $\varphi(\Delta)/\Delta\ge1/(N+1)$ by bounding
the $i$th distinct prime below by $i+1$ and telescoping. Thus
(6) has relative error $O_{\rho,Z}(N^{-2})$.
