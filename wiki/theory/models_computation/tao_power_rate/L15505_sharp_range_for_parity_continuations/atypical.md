---
name: theory/models_computation/tao_power_rate/L15505_sharp_range_for_parity_continuations/atypical
desc: |
  A test of low binary digits of a numerator saves a further
  entropy factor. Nine later blocks supply the missing width
  when bounding the two-norm of the sum.
tags: []
sources: []
created: 2026-12-26T09:56:16Z
updated: 2026-12-26T09:56:16Z
---

# theory/models_computation/tao_power_rate/L15505_sharp_range_for_parity_continuations/atypical

***

Use the [notation of the proof](_proof.md) of
[[theory/models_computation/tao_power_rate/L15505_sharp_range_for_parity_continuations/_index|L15505]].
Fix any partition into a bounded number of intervals of lengths
at least $\eta L$ with $\eta>0$ fixed. Call a word atypical if
at least one interval has odd fraction differing from half by
more than a fixed $\delta>0$. We show that for some $c_*>0$
the number of starts for any prescribed continuation satisfies
$$
 \#\{u:J_L\ge .41L,\ \text{atypical},\
             T^Lx\equiv a\bmod 2^m\}\le 2^{L-m-c_*L}
                 \qquad(0\le m\le bL).                          \tag{8}
$$
It suffices to prove this at $m=\lfloor bL\rfloor$, since
shorter words are disjoint unions of their longer extensions.

## The counting problem

Put $n=L+m$, $G=\mathbb Z/2^n$. Each full word of length $n$
specifies one index $u\bmod 2^n$. We test whether it lies in
$[0,2^L)$. By the residue formula in the proof, after the fixed
translation $-3^{-K}x_0$ the contributions of the consecutive
blocks $B=[s,t)$ are
$$
                   C_B P_B,\qquad C_B=-2^s3^{-K-J_t}.
$$
The block counts fix the coefficients. In particular the
prescribed last $m$ letters contribute a fixed translate at
every fixed list of counts.

We use the partition and separation arguments of
`paper/parts/p03_long_parity_words/stopping_times_rates.tex`,
`lem_rate_partition` and `lem_rate_separation`, also given in the
[[theory/models_computation/tao_power_rate/L14501_stopping_and_continuation_ranges/_proof|proof of L14501]].
We include their derivations for this application.

**Partition.** For an interval of length $N$ and fraction $q$
of ones, its deviation is the maximum over its initial segments
of the absolute difference between their count and $q$ times
their length. Given $\epsilon>0$, partition each of the fixed
intervals into a bounded number of nearly equal parents with
sum of deviations at most $\epsilon$ times the original length.
Indeed, refine by a fixed integer factor $R_0>4/\epsilon$ at
each stage, rounding each division point of the original
interval down. The mean square of the current parent averages
on individual letters rises by the mean square of the change
of averages. It is at most one. In at most
$1+\lceil4/\epsilon^2\rceil$ refinements some rise is at most
$\epsilon^2/4$. Take the old parents at that step. Within each,
the deviation at a new boundary is at most the sum of absolute
changes of averages over the parent. Between boundaries add
one new length. By Cauchy the total is at most
$N\epsilon/2+N/R_0+O_\epsilon(1)\le N\epsilon$ for large $N$.
All parent lengths are bounded below by a fixed multiple of $L$.

**Separation.** Take a bounded number $l\ge1$ of coefficients
$C_i=-2^{s_i}3^{-b_i}$ with nonnegative integer exponents
$O(L)$, $s_{l+1}=n$, $b_0=0$. Let $D$ be a power of two dividing
$2^n$. Use integer intervals of lengths $H_i\ge2$. Suppose for
some fixed $\xi>0$ that
$$
 \log H_i+\xi L\le\min(s_{i+1}-s_i,\theta(b_i-b_{i-1})),
 \qquad \sum_i\log H_i+\xi L\le n-\log D .                      \tag{9}
$$
For large $L$ any two distinct tuples have sums at circular
distance greater than $D$ in $G$.

Otherwise take nonzero differences $z_i$ of the entries,
deleting the other positions and retaining the terminal
exponent. This can only enlarge the gaps. Take an integer
representative $w_0$ of the difference of sums with
$|w_0|\le D$, and let $w_j=w_0-\sum_{i\le j}C_i z_i$.
The last summand has strictly least three-adic valuation,
so $w_l\ne0$. Also $v_2(w_l)\ge n$. Working backwards gives
$$
 s_i\le v_2(w_{i-1})=s_i+v_2(z_i)<s_{i+1}-\xi L .
$$
These valuations are linearly separated. Use the coordinate
forms at two and three, and $w_0$ followed by successive
differences at infinity. Each list is a fixed basis. Since
$v_3(w_i)\ge-b_i$, the product of the absolute values is at most
$$
 2^{-n-\sum_i s_i}3^{\sum_i b_i}D
           \prod_i(2^{s_i}3^{-b_i}H_i)\le2^{-\xi L}.
$$
Clearing denominators by $3^{b_l}$ preserves the product
and gives a nonzero integer vector of norm at most $2^{O(L)}$.
Pass to a subsequence of fixed dimension $l+1\ge2$. The
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|rational Subspace Theorem]]
at these places with a sufficiently small fixed positive
exponent gives a fixed nonzero rational relation infinitely
often. The term of least two-adic valuation is unique for
large $L$, a contradiction.

## A ternary convolution bound

For $.68\le q\le .74$ take independent gaps with
$\Pr(g_i=j)=q(1-q)^{j-1}$ for $j\ge1$. Let $\nu_k$ be the
law modulo $3^k$ of
$$
          \sum_{i=1}^k3^{i-1}2^{-g_1-\cdots-g_i}.
$$
In uniform probability norms on this group,
$$
              \|f*\nu_k\|_2\le3^{1/6}\|f\|_{3/2}                \tag{10}
$$
for $f\ge0$, with convolution denoting an average of translates.

Fix any possible first $i-1$ low trits, $2\le i\le k$.
Condition further on gaps through $i-2$. This fixes precisely
the parity of $g_{i-1}$ among its possible values. Write
$g_{i-1}=a+2u$, where $a=1$ or $2$ and $u$ is geometric
from zero with ratio $(1-q)^2$. Since $4^{-u}=1-3u\bmod9$,
the next trit is a translate of a unit multiple of
$-u+2^{-g_i}\bmod3$. For $r=1-q$, the squared modulus of
either nonconstant Fourier coefficient is
$$
 \left(1-\frac{3r}{(1+r)^2}\right)
             \frac{(1-r^2)^2}{1+r^2+r^4}
        =\frac{q^2}{1+r+r^2}\le\frac{1369}{3319}<.413 .
$$
Here the first factor uses the two parities of $g_i$ and the
second sums a geometric series. The modulus bound survives
mixing over the earlier gaps.

On three equiprobable points and for $c=.45$,
$$
           (\mathbb Ef)^2+c\operatorname{Var} f\le\|f\|_{3/2}^2.
$$
To prove it maximize the left side at unit norm. No entry can
vanish, since increasing it gives linear gain and normalization
cost of order $3/2$. At a maximum each value $x$ solves
$A\sqrt x-cx=(1-c)\mathbb E f$ with the same multiplier $A$.
There are at most two values. Scale to $(1,1,u^2)$. The
logarithmic derivative of the ratio of right to left has sign
$$
            (u-1)((1-c)u^2-3cu+2(1-c)).
$$
The quadratic is positive since $9c^2<8(1-c)^2$.
The minimum ratio is one at $u=1$.

By Parseval the conditional trit laws above have norm at most
one from $3/2$ to $2$. To iterate, fix the low output and
input trit. This determines the noise trit and carry. Apply
induction to the upper digits after that noise trit and use
the triangle inequality over the possible input trits. The
two-norm on the upper output is bounded by convolution of the
low noise with the vector of $3/2$-norms of the input sections,
times the upper-digit constant. Apply the one-trit bound to
this vector. Only the first digit needs the elementary
$3^{1/6}$ inclusion factor, proving (10). A unit multiple of
the law has the same bound by change of variable.

### Replacement on the binary group

On a block of length $d$ retain any subset of words with
$k$ ones, giving each its original independent $q$-biased
mass. Let $\mu$ be their measure on numerators $P_B$.
Read backwards to the $k$th one. Omitting the remaining
zero probabilities only increases the mass, so modulo
$\Omega=3^k$ this measure is dominated by the pushforward
of $\nu_k$ by $2^d$. Suppose $P_B<2^E\Omega$ on the subset
with $E\ge0$. Let $U_\Omega$ here denote uniform probability
on the integers in $[0,\Omega)$ and write $C\mu$ for the
pushforward by multiplication by $C\in G$. For $f\ge0$,
in counting norms on $G$,
$$
 \|f*(C\mu)\|_2\ll 2^E\|f\|_2^{2/3}
                         \|f*(CU_\Omega)\|_2^{1/3}.             \tag{11}
$$

First work on the integer line with $C=1$ and $f$ supported
on an interval of length $M\Omega$, $M=\lceil2^E\rceil$.
Fold it to
$F(u)=(\sum_{j\in\mathbb Z} f(u+j\Omega)^2)^{1/2}$.
By the triangle inequality the folded convolution is bounded
pointwise by the convolution of $F$ with the reduced measure.
Indeed a carry only shifts the index $j$. Apply (10) and
$\|F\|_{3/2}\le\|F\|_2^{2/3}\|F\|_1^{1/3}$ in counting norms
to get
$$
 \|f*\mu\|_2\ll\Omega^{-1/6}\|f\|_2^{2/3}\|f\|_1^{1/3}.
$$
Use $\|f\|_1\le\sqrt{(M+1)\Omega}\|f*U_\Omega\|_2$
by the support length. This even gives a factor $O(2^{E/6})$.
For general finite support split into successive such intervals.
Outputs overlap at most twice. Sum squares by Hölder, using
positivity to bound the sum of the squared smoothed norms
by the full squared smoothed norm. On each coset of
$\langle C\rangle$ take arbitrarily many periods in $C$ order
on the line and extend by zero. Squared norms divided by the
number of periods tend to the squared norms on that coset
since only a bounded length at the ends is affected. Sum
over cosets by Hölder to obtain (11).

## Allocating the widths

For a parent of odd fraction $q$ write $H=H_2(q)$,
$y=\theta q$, $a=\max(1,y)$, and $c=\min(1,y)$. The following
table assigns a width and a saving per letter from the trivial
one-bit count. A test is allowed only for $.68\le q\le .74$.
Set $\Delta(q)=.024(1-H-(2/3)^9)$.

| Choice | Width $w$ | Saving |
|---|---|---|
| Freeze | $0$ | $1-H$ |
| Ordinary | $c$ | $1-H+cH/a$ |
| Test | $b$ | $1-H+bH/a+\Delta(q)$ |

We may mix these choices within each parent, subject to total
width at most $m$, summing widths and savings with length
weights. More precisely, at each fixed profile the log count
is at most $L$ minus the resulting saving, up to any prescribed
positive multiple of $L$. We justify the error and the table.

### Pieces

Choose a large integer $R$ and then a small $\tau>0$. Choose
$\epsilon$ sufficiently small after both, and finally take $L$
large. Use the partition above and fix the parent divisions,
counts and ceilings of deviations. The number of profiles
is polynomial in $L$ at fixed parameters.

In each parent take $R$ parts of length
$d=\lfloor|\text{parent}|/R\rfloor$, freezing any remainder
and the first and last parts. Allocate ordinary and test parts
by rounding their desired proportions of $R-2$ down. This
costs $O(L/R)+O_{\epsilon,R}(1)$ in savings. If the ceiling
of the deviation exceeds $\tau^2d$, freeze the whole parent.
Such parents cost $O(R\epsilon L/\tau^2)+O_{\epsilon,R,\tau}(1)$
by the deviation sum. Freeze also ordinary parts with $c<5\tau$,
losing $O(\tau L)$. Width never increases. In each active part,
counts on all subintervals differ from $q$ times length by
at most $2\tau^2d$.

Take an initial block $A$ of length
$\lfloor(w-4\tau)d/a\rfloor$ in each active part. Then
$P_A<2^W$ for $W=\lceil(w-2\tau)d\rceil$. Indeed in any
subblock of length $l$ the number of ones after a given
position $i$ is at most $q(l-i-1)+2\tau^2d$, giving a log
numerator bound $al+2\theta\tau^2d+\log(L+1)$ for a nonzero
numerator. In an ordinary part set $t=0$. In a test part
mark the first $t=\lfloor.048d\rfloor$ letters of $A$ and
take nine blocks $B_g$ starting at positions
$$
 \lfloor(.587+.045(g-1))d\rfloor,\qquad
      |B_g|=\lfloor(.048-4\tau)d/y\rfloor,\quad 1\le g\le9 .
$$
Here $1.077<y<1.174$. Thus the marked letters fit, $A$ ends
before $.544d$, the nine blocks are disjoint, and the last
ends before $.992d$ for large $d$. For such a block with
$k$ ones we have
$$
 \log\Omega=\theta k=(.048-4\tau+O(\tau^2))d+O(1),\qquad
 E=O(\tau^2d+\log(L+1))
$$
in (11), by the same log numerator bound since $a=y$.

Fix all piece counts including the marked counts, again at
polynomial cost. Freeze the letters outside the $A$ and $B_g$
blocks, including the prescribed continuation. On a fully
frozen parent use the binomial bound $2^{H|\text{parent}|}$.
In a remaining part each frozen piece of length at least
$\tau d$ has odd fraction within $2\tau$ of $q$. Use
continuity of entropy on $[0,1]$ and charge shorter pieces
one bit per letter. Thus the frozen free letters cost at most
the sum of their parent entropies plus an error per letter
tending to zero with $\tau$, and $O_{\epsilon,R}(1)$ for the
remainders. The same entropy bound applies to the number
of choices of the marked bits. In upper bounds keep all
these separate count, size, and marker restrictions and drop
any remaining joint restrictions.

Write $\mathcal E$ in log estimates for an error bounded by
an arbitrarily small multiple of $L$ in the order of choices
above. All lengths $d$ are at least a fixed multiple of $L$
once the parameters are fixed.

### Two applications of separation

Enlarge the target interval to length $D=2^{n-e}$, where
$e=\lceil\sum_{\rm active}wd\rceil\le m$. If all parts are
frozen the entropy estimate already suffices. Otherwise
$\sum_A W\le e-\tau\sum_{\rm active}d$ for large $L$.
We use (9) on two families.

* First take all $C_A$ with variables in $[0,2^W)$.
* Then take all $2^t C_A$ with variables in $[0,2^{W-t})$
  and optionally one $C_{B_g}$ per test part with variable
  in $[0,\Omega)$. Here $\log\Omega\le t$ so the total log
  width does not increase.

The binary gap from the start of $A$ is at least $d$, except
when followed in the same part by a selected $B_g$, whose
start is at least $.587d-1>bd$. Shifting the $A$ coefficient
by $t$ reduces its gap and its log width by the same amount.
After a selected $B_g$ the gap is at least $.053d$.

Within a parent having only ordinary and frozen parts the
ends of successive $A$ blocks are at least $d$ apart.
The ternary log increment is at least
$yd-O(\tau^2d)$, sufficient for width $(c-2\tau)d+O(1)$.
In a parent with tests, even an ordinary $A$ ends before
$.929d$ locally. Any preceding part ends its last selected
block by $.992d$. Thus the increment at $A$ includes
at least $.008d$ extra dates before its own length. Its own
log increment is $(w-4\tau+O(\tau^2))d+O(1)$ since $a=y$.
At a selected $B_g$ the increment includes at least $.042d$
extra dates after $A$. These extra lengths suffice for
small fixed $\tau$ by the subinterval count bounds. The
first and last frozen parts give the required margins across
parent boundaries and at the ends. The common $K$ only
increases the first denominator exponent.

All margins in (9) thus exceed a fixed positive multiple of
$L$. In the first application, once the $B_g$ words are
fixed, at most one tuple of $A$ numerators can succeed.
Each determines its word at the fixed count.

### Low binary digits

Give each $B_g$ its restricted $q$-biased mass as in (11).
Let $\mu$ be the convolution on $G$ of all those measures
after their coefficient maps. A tuple before taking its sum
has mass
$$
                 2^{-\sum_{B_g}|B_g|H+\mathcal E},
$$
since the biases stay in $[.68,.74]$ and the counts differ
from their means by $O(\tau^2d)$. Call a tuple successful
if some allowed $A$ words complete it.

Let $f$ be the convolution of the uniform law on $[0,D)$
and all the uniform $A$ terms of the second application.
Adding the support of $f$ to the sums of successful tuples
gives a set $S_0$ with
$$
               |S_0|\le 2^{n-\sum_A t(1-H)+\mathcal E}.          \tag{12}
$$
Indeed a successful sum belongs to a fixed translate of the
target interval minus $\sum_A C_A P_A$. Adding the support
at most doubles the interval length and replaces each $P_A$
by an integer of absolute value below $2^W$ with the same
low $t$ bits. These bits depend only on the marked letters
and the total count of $A$, by the formula for $P_A$.
There are at most $2^{tH+\mathcal E}$ choices for them over
each part, with the entropy errors summed over all parts
still of size $\mathcal E$. The remaining bits give at most
$2^{W-t+1}$ choices per part and $\log D+\sum_A W\le n$,
proving (12).

Apply (11) successively to all $B_g$ in $\|f*\mu\|_2$.
If a measure vanishes there is nothing to count. Taking logs
bounds the result by $\mathcal E$ plus the expected log norm
when each $B_g$ is independently replaced by its uniform
interval with probability $1/3$ and omitted otherwise.
The sum of the log losses is $O(\tau^2L)+O_{\epsilon,R}(\log L)$.
For each outcome keep just one replacement per part having
any, deleting others by convolution contraction. The second
application of (9) gives disjoint translates of $[0,D)$, so
the squared norm after these deletions equals
$$
       \left(D\,2^{\sum_A(W-t)}
           \prod_{\rm kept}\Omega\right)^{-1}
             \le 2^{-n+\sum_{\rm empty}t+\mathcal E}.
$$
Here $e-\sum W$ and $\sum_{\rm kept}(t-\log\Omega)$ are
$O(\tau L)+O_{\epsilon,R}(1)$. A test part is empty with
probability $(2/3)^9$. Therefore
$$
 \log\|f*\mu\|_2\le
             \frac{-n+(2/3)^9\sum_A t}{2}+\mathcal E.
$$
Every successful tuple sends its entire smoothed mass into
$S_0$. By Cauchy and (12) the total mass of successful
tuples is at most
$$
 |S_0|^{1/2}\|f*\mu\|_2
          \le2^{-\sum_{\rm test}d\Delta(q)+\mathcal E}.
$$
Convert masses back to counts. The frozen letters and the
$B_g$ letters together cost at most their summed parent
entropies before this last saving. The $A$ letters cost
nothing by uniqueness, saving $|A|H=dwH/a+O(\tau d+1)$.
This proves the table.

## Optimizing the widths

For $0\le\rho\le1$ define
$$
 \phi_\rho(q)=1-H+\max\{0,\ c(H/a-\rho),\
                         b(H/a-\rho)+\Delta(q)\},
$$
omitting the last term outside the test range. At a fixed
parent profile the best saving under the width constraint is
$$
       \min_{0\le\rho\le1}
          \left(\rho m+\sum_P|P|\phi_\rho(q_P)\right).            \tag{13}
$$
Each choice saves at most its value in this expression, by
subtracting $\rho$ times its width. For equality take the
upper concave hull of the choices in each parent, scale by
length, and use all positive-slope pieces in order of decreasing
slope until the budget runs out. Take $\rho$ equal to the
last used slope if the budget binds, zero otherwise. The
slopes used are at most one since the ordinary slope from
zero width is $H/a\le1$, and in test parts the slope to
the test point is at most $1/1.077+.024/b<1$.

We claim that at mean count at least $.41$,
$$
        \sum_P |P|\phi_\rho(q_P)
                       \ge(1-\rho)(b+.0003)L .                  \tag{14}
$$
Write $v=1/\theta$, $F=1-(1-y)H$ and
$G_\rho=1-H+c(H/a-\rho)$. For $\rho=0,1/2$ respectively
take $s=.54,.163$. We have
$$
       \frac{G_\rho}{1-\rho}\ge b+.007+s(q-.41).                \tag{15}
$$
On $[0,1/2]$ the left side is $(F-\rho y)/(1-\rho)$, convex
because $H$ is increasing and concave there. On $[v,1]$
it is $1-(1-1/y)H/(1-\rho)$, again convex. Indeed the
factor $1-1/y$ is nonnegative, increasing, and concave
and $H$ is nonnegative, decreasing, and concave. The
second derivative of their product is nonpositive. On
$[1/2,v]$ use the lower bound $y\ge\theta/2$, which suffices
even at the largest right side in this interval. The tangent
checks below cover the two outer intervals. Multiply (15)
by $1-\rho$, sum over parents and use the lower bound on the
mean. Since $G_\rho$ is affine in $\rho$, interpolation proves
(14) through $\rho=1/2$.

For $1/2\le\rho<1$ and $q\le v$,
$(F-\rho y)/(1-\rho)$ increases weakly with $\rho$ because
$F\ge y$. On $[0,1/2]$ use $2F-y\ge b+.0004$.
On $[1/2,v]$ again use $y\ge\theta/2$. For $q\ge v$ take
the test at width $b$ when available, and otherwise mix
ordinary and frozen choices to that width. The saving before
subtracting $\rho b$ is
$$
   W_s(q)=1+s(1-(2/3)^9)-(1+s-b/y)H,\qquad
     s=.024\,\mathbf1_{[.68,.74]}(q).
$$
On each interval of constant $s$ it is convex by the same
product rule and is at least $b+.0004$ by the tangent checks.
Thus $\phi_\rho(q)\ge(1-\rho)b+.0004$ here. This proves (14)
also for higher prices, including one by continuity.

### Tangent checks

The table gives the function, interval, point of tangency, and
a strict lower bound for the tangent at both interval ends.
For (15) write $D_{\rho,s}=G_\rho/(1-\rho)-b-s(q-.41)$
using the indicated low or high formula. For upper intervals
starting at $v$, evaluate the same tangent line down to $.63<v$.
Convexity is needed only from $v$.

| Function | Ends | Point | Lower bound |
|---|---|---|---|
| $D_{0,.54}$ low | $0,.5$ | $.2732$ | $.009$ |
| $D_{0,.54}$ high | $.63,1$ | $.896$ | $.009$ |
| $D_{1/2,.163}$ low | $0,.5$ | $.3166$ | $.009$ |
| $D_{1/2,.163}$ high | $.63,1$ | $.8464$ | $.009$ |
| $2F-y-b$ | $0,.5$ | $.305$ | $.0004$ |
| $W_0-b$ | $.63,.68$ | $.68$ | $.0004$ |
| $W_{.024}-b$ | $.68,.74$ | $.70788$ | $.0004$ |
| $W_0-b$ | $.74,1$ | $.74$ | $.0004$ |

The [rational check](evidence/_index.md) uses
$H'(q)=\log((1-q)/q)$. Scale each log argument by a power
of two to $x\in[1,2]$ and write $t=(x-1)/(x+1)$. Enclose
$\ln x$ by
$$
  2\sum_{j=1,3,\ldots,25}t^j/j
  \quad\text{with remainder in}\quad
             [0,2t^{27}/(27(1-t^2))].
$$
Divide by the enclosure for $\ln 2$. At each specified point
the tangent value at an end is affine in each of $\theta$,
$v$, $H$, and $H'$ separately, using $b/y=(1-v)/q$.
Taking all corners therefore suffices.

### Strict saving

The fixed interval witnessing atypicality is a union of
parents. Entropy concavity there gives
$\sum_P|P|(1-H_2(q_P))\ge c_1 L$ for some fixed $c_1>0$.
By (14) and the frozen choice, the expression in (13) exceeds
$m$ by at least
$$
 L\max\{.0003(1-\rho),\ c_1-b(1-\rho)\}
              \ge L\frac{.0003c_1}{b+.0003}
$$
at every price. Take the table errors smaller than half this
margin. Summing over the polynomial number of profiles still
leaves a fixed positive margin. This proves (8).
