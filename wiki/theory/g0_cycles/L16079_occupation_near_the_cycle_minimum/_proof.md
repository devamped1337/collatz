---
name: theory/g0_cycles/L16079_occupation_near_the_cycle_minimum/_proof
desc: |
  Recover a final state modulo a power of three. Count both
  signs of the integer levels by a geometric weight, and use
  four future steps to bound the loss in reciprocal height.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g0_cycles/L16079_occupation_near_the_cycle_minimum/_proof

***

Use the notation of the [statement](_index.md). Put
$\theta=\log 3$, $p=\theta-1$, and
$\epsilon_i=\log(1+1/(3x_i))<1/x_i$.

## 1. What a window determines

Use levels $h_i$ and phases $w_i$ relative to $L>0$, with
$\log(x_i/L)=h_i+w_i$, $h_i$ integral and $0\le w_i<1$. Then
$$
  f_i=\lfloor w_i+p+\epsilon_i\rfloor,\qquad
  w_{i+1}=w_i+p+\epsilon_i-f_i,\qquad
  e(x_i)=1+f_i+h_i-h_{i+1}.                                    \tag{4}
$$
Thus $h_{i+1}\le h_i+f_i$. In $r$ steps from index zero, the
exponents determine $x_r$ modulo $3^r$, since
$$
       2^{G_r}x_r=3^r x_0+\sum_{i<r}3^{r-1-i}2^{G_i},
                  \qquad G_j=\sum_{i<j}e(x_i).
$$
With $x_r<U$ there are at most $1+U/3^r$ possibilities.
For a fixed offset each terminal value identifies at most one
window by distinctness.

Suppose over at most $t$ steps the sum of the errors $\epsilon_i$
is at most $\delta<2^{-53}t^{-5}$. Then the cumulative carries
are the floors of $w'+jp$ for a common $w'\in[0,1)$, with
$0\le w'-w_0\le\delta$. Indeed, by
[[theory/g0_cycles/L14700_two_sided_log_bound/_index|L14700(a)]]
the circular cuts $\{-jp\}$ for $0\le j\le t$ are separated by
more than $2^{-53}t^{-79/19}$. At most one of the floors of
$w_0+jp$ can change upon adding the cumulative errors. Take
$w'$ at its cut if this happens and otherwise at $w_0$. The cut
at zero prevents a wrap past one in the first case. Thus there
are at most $t+1$ carry lists, all bits, their sum at most
$pt+1$. Also $|w_j-\{w'+jp\}|\le\delta$ since the floors agree.

## 2. Excursions on both sides

For the first count in (1) use $L=m$. For the second use $L=Y$,
unless $2Y$ is an odd integer. Then $Y$ is not an integer and
an arbitrarily small upward shift gives $L\le17m$ with the
same odd integers in $[L,2L)$ as in $[Y,2Y]$. In either case
call sites outside $[L,2L)$ exceptional and let $D$ count them.
We may take $D<n/10$. Let
$$
        t=\lceil\log_3(2L+1)\rceil,\qquad B=\log n\ge2^{24}.
$$
Counting the distinct ordinary sites gives $n<2\cdot3^t$. Also
$2L+1\le35m<16\cdot 2^a n^E$. Hence
$$
   10^7<t\le T=(EB+a+6)/\theta<4B.
$$

Weight each of the $n-t$ windows of $t+1$ sites by $u^j$ with
$j$ the number of exceptional sites. In this section $u$ denotes
a weight, $0<u\le0.102$. The sum of the weights is at least
$$
                  (n-t)u^{(t+1)D/(n-t)}                         \tag{5}
$$
by convexity and the multiplicity bound $t+1$. The windows
missing the interval contribute at most $nu^{t+1}<1$.
Otherwise trim $i$ initial and $j$ final exceptional sites up
to the first and last ordinary sites. Each retained word of
$t-i-j$ exponents accounts for at most $2\cdot3^{i+j}$ starts,
by Section 1 with $U=2L$.

Every retained site is at least $L2^{-t}$ since the last site
is at least $L$ and a step increases a site by at most two.
Since $L>3^t/8$, the error sum on this segment is at most
$8t(2/3)^t<2^{-53}t^{-5}$. For the last inequality
$t^6(2/3)^t$ decreases from $t=20$ onwards and
$(2/3)^2<1/2$. Apply Section 1 to the retained segment.

For a fixed carry list with sum $F$, sum the weights of the level
lists with both endpoint levels zero. The nonnegative levels
$\max(h_i,0)$ obey the same upper step rule as $h_i$. So do
$\max(-h_i,0)$ read in reverse with the reversed carries. Each
list starts at zero, and together they determine the exponents.
Charging $u$ at each positive arrival on either list counts each
retained exception exactly once. Dropping compatibility between
the lists only increases the sum. With $v=(1-u)^{-1}$, for each
step from level $k$ with bit $f$ we have
$$
               1+\sum_{s=1}^{k+f}u v^s=v^{k+f}.
$$
By iteration, even summing over all end levels with final factor
$v^s\ge1$, the weight from zero is at most $v^F$. For $L=m$
only the first list is needed.

Take $(\sigma,u)=(1,0.102)$ in the first test and $(2,0.0424)$
in the second. The window sum is at most
$$
  1+\frac{2(t+1)v^{\sigma(pt+1)}}{(1-3u)^2}
     \le 8(t+1)v^{\sigma pt},
$$
summing the trim costs $(3u)^{i+j}$. If $D/n\le q$ with $q=c$
or $d$ respectively, (5) gives
$$
 B\le 4+\log(4B+1)+\sigma pT\log v
          +(T+1)q(1+1/B)\log(1/u).
$$
Here $n-t>n/2$ and $n/(n-t)\le1+1/B$ by $n=2^B$ and $t<4B$.
At $B=2^{24}$ even replacing $\log(4B+1)$ by $27$ makes the
right side strictly smaller than $B$ in all four tests. Each
term divided by $B$ decreases thereafter. Section 5 gives the
finite checks. This proves (1).

## 3. A weighted estimate for reciprocal height

Use $L=m$ and write
$$
 D(s,w)=2^{-w}(1-2^{-s}),\qquad
 D_i=D(h_i,w_i)=2^{-w_i}-m/x_i .
$$
We show that for $m\to\infty$ in either row,
$$
         \liminf\frac1n\sum_i D_i\ \ge\
                  \frac{\theta/E-0.0966}{8}.                    \tag{6}
$$
Put $t=\lceil\log_3(8m)\rceil$. We have $t=O(\log n)$.
On every window of $t+1$ sites the error sum is at most
$t/m<2^{-53}t^{-5}$ eventually. Thus Section 1 applies.

For any fixed bounded piecewise continuous function of the
phase, its average on a rotation of length $t$ converges to its
integral uniformly in the starting phase. Indeed for each
nonconstant Fourier character the geometric sum is bounded
since $p$ is irrational. Approximate continuous functions by
trigonometric polynomials and bound the finitely many jumps
using intervals of arbitrarily small total length. The same
argument works with $o(1)$ phase perturbations. Partitioning
the segment into consecutive windows with a final remainder
of at most $t$ sites gives
$$
                 \frac1n\sum_i 2^{-w_i}=\frac1{2\ln2}+o(1).
$$
For $n>m^{3/2}$, all but $o(n)$ sites have $h_i\ge3$ by
distinctness, and there $D_i\ge7/16$, sufficient for (6).

Suppose then $n\le m^{3/2}$. Weight a window by
$2^{-8\sum D_i}$, summing over its sites. The windows without
a level below three contribute in total at most
$n2^{-7(t+1)/2}<1$. Otherwise trim both ends up to levels
below three. For $i+j$ sites trimmed the multiplicity at a
fixed exponent list is at most $2\cdot3^{i+j}$ by Section 1
with $U=8m$. Each trimmed site's weight is at most $2^{-7/2}$,
so this loss is absorbed.

Subdivide the phase circle at all cuts of Section 1 and at
multiples of $1/t^2$. For a fixed cell containing $w'$ the
carries are fixed, and the phases differ from the ideal
rotation of its left endpoint by at most $1/t^2+t/m$ in
ordinary distance, since no floor changes within a half-open
cell. Using those ideal phases throughout the retained part
changes the weight by a factor $2^{o(t)}$, uniformly in the
levels. There are $O(t^2)$ cells.

For a transition arriving at phase $w$, let
$$
       c(w)={\bf1}_{w<p},\qquad u(s,w)=2^{-8D(s,w)} .
$$
The carry on the ideal rotation is exactly $c(w)$. To sum the
weights backwards over levels, begin at the end with the
constant function one. At each step replace a positive function
$F$, normalized by $F(0)=1$, by
$$
  G(b)=\sum_{s=0}^{b+c(w)}u(s,w)F(s),\qquad F_{\rm new}(b)=G(b)/G(0).
$$
Retain the scalar factor $G(0)$ separately. This counts every
allowed transition. We can drop the final level restriction and
the initial site's weight for an upper bound.

All these functions satisfy $F(b+1)\le2F(b)$. Indeed the
summands $a_s=u(s,w)F(s)$ obey $a_0=1$, $a_1\le1/2$ and
$a_{s+1}\le2a_s$ by the incoming ratio bound and decreasing
weights. Thus $a_j\le\sum_{s<j}a_s$ for $j\ge1$ by induction,
so the partial sums at most double. In particular $G(0)\le2$.
Summing over initial levels zero through two costs at most seven
after normalization.

If one incoming function divided by another is nondecreasing,
the same holds after a step and normalization. Indeed the
ratio of partial sums is a weighted average over growing
prefixes. Since the normalized functions agree at zero, the
larger in this order dominates pointwise. The function
$F(b)=2^b$ dominates every possible future function in this
order. Thus a factor $G(0)$ is bounded above by the one computed
from just four steps, replacing the future after them by $2^b$.
The last three factors, if needed, cost at most eight together.

More precisely let $g(w)$ be the binary log of the factor at
$w$ when the four arrivals have phases $\{w+jp\}$ for
$j=0,1,2,3$ and the terminal function is $2^b$. It belongs
to $[0,1]$ and is piecewise continuous. Section 5 gives
$$
                       \int_0^1 g(w)\,dw<0.0966 .                \tag{7}
$$
Extend the sum of these nonnegative bounds to the entire window.
Uniform rotation averaging and the polynomial number of cells
and trims show that the sum of all window weights is at most
$2^{0.0966t+o(t)}$. On the other hand the same convexity
argument as in (5) gives the lower bound
$$
                 (n-t)2^{-8(t+1)(\sum_i D_i)/(n-t)}.
$$
Taking logs, using $t=o(n)$ and $\log n\ge(\theta t-O(1))/E$,
proves (6). Finally
$$
      \frac1{2\ln2}-\frac{\theta/E-0.0966}{8}<3b\ln2
$$
for each row. This gives (2).

## 4. Cycles and the balanced comparison

Multiplying around the lap gives
$$
       0<\Delta\ln2=\sum_{i<K}\ln(1+1/(3x_i))
                           <\frac13\sum_{i<K}\frac1{x_i}.
$$
For $n=K$ or $u$, put $a'=nA/K$, an integer. Then
$0<a'\ln2-n\ln3<n/(3m)$. The bound of L14700(a) from below
by $2^{-53}n^{-79/19}$ gives the first height row. For the
second use [[theory/g0_cycles/L15504_adaptive_slices_for_odd_spread/_index|the logarithm estimate of L15504]]
under its prime hypothesis at $\log n\ge2^{24}$, with lower
bound $2^{-512}n^{-4.12}$. Every circular $n$-block has distinct
sites. As $K\to\infty$, $m\to\infty$ since any bounded site
determines at most one least cycle. Thus $u\to\infty$ by the
first height row. Applying (2) over the lap yields the first
inequality in (3).

We next prove $\Delta=o(1)$. For $Y$ a power of two and
$r=\log Y$ positive, consider odd cycle sites in $[Y,2Y)$
and their first $r$ shortcut parities, using the shortcut
$x/2$ at even $x$ and $(3x+1)/2$ at odd $x$. Equal parity
words force starts congruent modulo $2^r$ by the affine
identity with odd slope numerator. Hence the number with
more than $3r/5$ odd departures is at most
$$
                  (5/2)^r(3/2)^{-3r/5}
$$
by weighting each odd bit by $3/2$. The others reach integers
below $2\cdot3^{3r/5}+(3/2)^r$ after $r$ steps by the affine
formula, since each offset at a step is at most $1/2$.
All these images are distinct because the shortcut permutes
the expanded cycle. Both bounds are $O(Y^{1-\delta})$ for
some fixed $\delta>0$, by raising the bases to the fifth
power. Summing reciprocals over the dyadic bands meeting
$[m,\infty)$ gives $O(m^{-\delta})$, as needed.

For the exponent word with prefix sums $\lfloor jA/K\rfloor$,
the affine formula gives the positive fixed site $Z$ in (3).
The denominator $2^A-3^K$ is odd and the numerator at each
rotation is odd, so all exponents are exact. Every rotation
has prefix sums at least the displayed floors, proving
minimality of $Z$ in this rational cycle. Equivalently
$$
        Z=\frac{\sum_{j<K}2^{j\Delta/K-\{jA/K\}}}
                {3(2^\Delta-1)}.
$$
The fractional parts sample the grid of denominator $u$ with
equal multiplicities. As $\Delta\to0$ and $u\to\infty$ we
obtain $Z\Delta/K\to1/(6(\ln2)^2)$. Since $6b(\ln2)^2<0.964$
in each row, the second inequality in (3) follows.

## 5. Finite comparisons

The [[theory/g0_cycles/L16079_occupation_near_the_cycle_minimum/evidence/_index|integer calculation]]
evaluates the four strict tests in Section 2 and the two
inequalities involving $b$ with outward bounds. It computes
(7) as follows. Split the unit interval into $512$ equal
parts and add cuts on both sides of the possible jumps
$\{-jp\}$ for $-1\le j\le3$. If an interval cannot certify
a common choice of all four bits and wrap counts, bound $g$
there by one. Else replace the four phases by their respective
upper bounds, keeping the bits fixed. This increases the
factor: the ratio of new to old weights is nondecreasing in
$s$ since $1-2^{-s}$ increases. The partial sum argument in
Section 3 applies also to products of such ratios. Compute the
factor at those phases as a quotient of unnormalized positive
sums, bounding the numerator up and the denominator down.

In units $S=2^{64}$ use $24$ terms of
$\ln x=2\sum_{j\ge0}z^{2j+1}/(2j+1)$,
$z=(x-1)/(x+1)$, for $1\le x\le2$. Adding $25$ units to
the sum rounded down term by term covers all roundings and
the tail since $0\le z\le1/3$. For $0\le x\le6$ and $N=2^{24}$,
$$
              (1-x/N)^N\le\exp(-x)\le(1+x/N)^{-N}.
$$
Round both positive powers down on repeated squaring, then
the reciprocal up. This bounds $2^{-w}$ and the weights at
every required level. The integral upper sum is below $0.0966$.
