---
name: theory/g0_cycles/L15514_primitive_weight_below_the_critical_field/_proof
desc: |
  A reversed gap word fixes a congruence on its start.
  Use spacing of starts to sum denominator ranges near
  length r. Away from r use fixed denominators and an
  entropy bound. A surviving rotation gives the lower tests.
tags: []
sources: []
created: 2026-12-26T11:42:40Z
updated: 2026-12-26T11:42:40Z
---

# theory/g0_cycles/L15514_primitive_weight_below_the_critical_field/_proof

***

We prove [[theory/g0_cycles/L15514_primitive_weight_below_the_critical_field/_index|L15514]] in the card's
notation. Since $S'(x)=\log(x/(x-1))$ decreases strictly
from infinity, $x_*>1$ is the unique maximizer and $t_c<0$.

## Counting negative cycles

Fix $1<x<\theta$ and $Y_x=(3-2^x)^{-1}$. Use negative
rational cycles whose mean shortcut gap between odd sites
is at most $x$, counting each once up to rotation at its
least period. The [[theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/_proof|cycle formula]]
makes the common reduced denominator prime to six.
Restrict the denominators to a set in which the least
common multiple of any pair, equal pairs included, is at
most $M\ge1$. With $\ell=\lceil\log_3 M\rceil$ the count
is at most
$$
                          (1+Y_x)e^{\ell S(x)}.                  \tag{5}
$$
In particular one may take $M=B$ for denominators dividing
a fixed positive integer $B$, and $M=B^2$ for all denominators
at most $B\ge1$.

Trace the odd sites backwards and denote their magnitudes by
$y_i$. For gaps $e_i\ge1$ in that order we have
$$
                        3y_{i+1}=2^{e_i}y_i+1 .
$$
End a window of $\ell$ gaps at a site where the preceding
$j$ gaps sum to at most $xj$ for every $j\ge0$. Indeed take
a minimum of the partial sums of $e_i-x$ over one period,
including both endpoints. Moving a full period backwards
cannot decrease a partial sum. Label the chosen site $\ell$
and the window $u=(e_0,\ldots,e_{\ell-1})$. Write
$W=x\ell-\sum u\ge0$. The $j$ gaps before site zero have
sum at most $xj+W$. Iterating from the infinite past gives
$$
           y_0\le 2^W \sum_{j\ge0}\frac{2^{xj}}{3^{j+1}}
                       = Y_x 2^W.
$$
The initial term vanishes by periodicity and $2^x<3$.

In $3^\ell y_\ell$ the coefficient of $y_0$ is a power
of two and the remaining integer depends only on $u$.
Thus $u$ fixes $y_0$ modulo $3^\ell$ in rationals with
denominator prime to three. Two distinct starts differ by
at least $3^\ell/M\ge1$ by clearing their least common
denominator. The negative start determines its cycle by
forward iteration. Hence at most $(1+Y_x)2^W$ cycles use
$u$. For independent geometric gaps on the positive integers
with success probability $1/x$, the probability of $u$ is
$$
              \exp\{-\ell S(x)+W\log(x/(x-1))\}.
$$
Since $x<2$ this is at least $2^W e^{-\ell S(x)}$ on our
windows. Sum the bound over these windows to obtain (5).
It applies also to the empty window and to windows longer
than a period.

## Away from length $r$

For $K>r$ use $x=K/r$ in (5). We first show
$Y_x\le\exp(o(r))$ uniformly in $K$. On $(3^r,2^K)$ take
the forms $X-Y,Y$ at infinity and the coordinate forms at
two and three. Their product of absolute values is
$1-2^K/3^r$. The vector is primitive with sup norm $3^r$,
and each proper rational line contains at most one such pair
by independence of two and three. The
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|rational Subspace Theorem in dimension two]]
therefore gives $1-2^K/3^r\ge \exp(-o(r))$ uniformly.
Since $1-z^r\le r(1-z)$ for $z=2^x/3<1$,
$$
                     Y_x\le\frac{r}{3(1-2^K/3^r)} .
$$

Put $a=\log b/(rG)$. We have $0\le a\le1$ since
$b\mid 3^r-2^K$. For a fixed pair $(K,b)$ apply (5) with
$M=b$, allowing at most $K$ marks per cycle. The contribution
of that pair is at most $\exp(r F_t(x,a)+o(r))$, where
$$
 \begin{aligned}
 F_t(x,a)&=a S(x)-\beta h(x-1)+taG\\
         &=(1-a)(-\beta h(x-1))
                +a\big(S(x)-\beta h(x-1)+tG\big).
 \end{aligned}                                                    \tag{6}
$$
The row $K=r$ is absent for $r>1$. There are only
$\exp(o(r))$ pairs, since every integer $D\le3^r$ has
$\exp(o(r))$ divisors uniformly. For any fixed $\delta>0$
the prime power $p^j$ contributes $j+1\le p^{\delta j}$
for all sufficiently large primes. For each remaining prime
$\sup_{j\ge0}(j+1)p^{-\delta j}$ is finite. This gives
$O_\delta(D^\delta)$ and proves the assertion.

For $t<t_c$, (6) is strictly negative on the compact
rectangle $[1,\theta]\times[0,1]$ except at $(1,0)$.
At $t=t_c$ the only other zero is $(x_*,1)$. Thus for fixed
$t<t_c$ the sum outside any fixed neighborhood of $(1,0)$
is exponentially small in $r$. The same holds outside any
two fixed neighborhoods of the two zeros for $t=t_c+o(1)$,
uniformly because $|F_t-F_{t_c}|\le G|t-t_c|$.

## Summing the small lengths

Use any fixed compact interval of negative fields and set
$\tau=\min |t|>0$ there. Choose $\delta>0$ with
$1+\delta<\theta$ and $2S(1+\delta)/G<\tau/2$.
For $K/r\le1+\delta$ and $j\le\log b<j+1$, $j\ge0$ integral,
apply (5) at $x=1+\delta$ with $M=e^{2(j+1)}$. The weight
of the entire cell for fixed $K,j$ is
$$
                     \ll r e^{-\beta h(K-r)-\tau j/2}.            \tag{7}
$$
This step avoids the divisor count, whose subexponential
cost could exceed the desired saving.

Here $K<2r$, so the minority count is exactly $K-r$.
By [[theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/_index|the minority bound in L15512]],
the minimum $m_r$ of $K-r+j$ over nonempty primitive cells
in (7) satisfies $m_r/\sqrt r\to\infty$. Otherwise selecting
one word per violating horizon would contradict
$(K-r+\log b)/\sqrt K\to\infty$. Treat an empty minimum
as infinity. The sum of (7) is at most a constant times
$$
                  r\sum_{u\ge m_r}(u+1)e^{-cu},
             \qquad c=\min(\beta h,\tau/2)>0.
$$
Thus it is smaller than $e^{-A\sqrt r}$ eventually for
every fixed $A>0$, uniformly on the interval of fields.
Together with (6) this proves (1).

## A surviving rotation and a large row

Every word with $K<\theta r$ has a passing rotation. Start
at a minimum of the prefix sums $\theta J_i-i$, omitting
the final index. Before wrapping, the sums relative to that
minimum are nonnegative, and wrapping adds the positive
total. For (2) take the
[[theory/g0_cycles/L15513_balanced_edits_and_small_denominators/_index|majority-one sequence in L15513]].
Then $K=n$, $r=n-d\sim n$, and $K<\theta r$ eventually.
The word remains primitive on rotation and its single
weight has logarithm
$$
        -\beta h d+t\log b
             \ge -C_{\beta,t}\frac{\sqrt r(\log r)^{3/2}}{\log\log r}.
$$
This proves (2).

Take now $K=\lfloor x_* r\rfloor$. There are at least
$\binom Kr/K$ passing words before excluding proper powers,
by the rotation argument. For $x=K/r$,
$$
          \frac{e^{rS(x)}}{K+1}\le\binom Kr\le e^{rS(x)} .
$$
Indeed $r$ is a mode of the binomial law with parameters
$K,r/K$, whose mass there is $\binom Kr e^{-rS(x)}$.
Proper powers contribute at most $K e^{rS(x)/2}$ words by
summing the upper estimate at $(K/j,r/j)$ over common divisors
$j\ge2$. As $x_*>1$ this loss is negligible. For $t$ near
$t_c$ we have $t<0$, so $b^t\ge e^{rGt}$. Since $x=x_*+O(1/r)$
and $S'$ is bounded near $x_*$, this primitive row has weight
at least
$$
                     r^{-C}e^{rG(t-t_c)}                         \tag{8}
$$
for some fixed $C$ and all large $r$. This includes the
endpoint $x_*=\theta$.

For any neighborhood of $(x_*,1)$ in $(x,a)$ coordinates,
use (6) outside this neighborhood and a neighborhood of
$(1,0)$ contained in $x\le1+\delta$. Use (7) on the latter.
The total outside the first neighborhood is eventually below
$e^{-B\sqrt r}$ for every fixed $B>0$. In the window of (3)
the lower bound (8) is at least $r^{-C}e^{-GA\sqrt r}$.
Dividing proves (3) in the stated coordinates.

Finally write high and low for the sums over the two cuts
of the statement. Whenever both are present, their ratio
high over low is strictly increasing from zero to infinity.
Indeed the logarithmic derivative is the difference of the
weighted means of $\log b$, greater than $(G-2\epsilon)r$.
By (3) the ratio exceeds one at $t_c-A/\sqrt r$ for all
sufficiently large such horizons. Thus the unique crossing
lies below this point for every fixed $A$, proving (4).
High is nonempty for every large $r$ by (3), and the word
for (2) has $\log b=o(r)$, so low is nonempty along that
sequence as well.
