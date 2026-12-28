---
name: theory/models_computation/tao_power_rate/L15455_sampling_many_starts/covariance
desc: |
  Bound the covariance of smooth terminal count tests in
  two groups with well separated initial exponents. The
  estimate is uniform over their displacements.
tags: []
sources: []
created: 2026-12-26T08:42:41Z
updated: 2026-12-26T08:42:41Z
---

# theory/models_computation/tao_power_rate/L15455_sampling_many_starts/covariance

***

This is the probabilistic estimate for
[[theory/models_computation/tao_power_rate/L15455_sampling_many_starts/_index|L15455]]. Use the fair block experiment
of the [[theory/models_computation/tao_power_rate/L15455_sampling_many_starts/_proof|proof]] with two groups $A,C$,
any fixed sizes and shifts. Fix
$\eta=10^{-5}$ and $S=b^{1/2-2\eta}$.
Use a deterministic schedule with $O(b^{3\eta})$ blocks
of lengths at least $3b^{.8}$ and duration $t=O(b)$.
Assume all initial exponents have modulus at most
$b^{.61}/2$ and every absolute cross gap is at least
$d\ge b^{.45}$. For terminal functions $H_A,H_C$ of their
own exponents, bounded by one and Lipschitz with constant
$K/S$ for the sum norm,
$$
 |\operatorname{Cov}(H_A,H_C)|\ll_K t/d^2+b^{-.0003}.       \tag{1}
$$
Use real functions, or expand complex ones into real and
imaginary parts. The result permits any fixed number of
mutually separated groups by separating one from the rest
at a time. The constants may depend on all fixed sizes.

## Counting moves without an intercept bound

In a single segment of length $h$ suppose a pair starts at
$x,3^g x+I$ with $x$ fair, $h^{.54}\le g\le h^{.78}$ and
$I$ any integer. Such relations hold conditionally inside
a block, since at every date the slopes in the unread
quotient are powers of three with exponent differences
the current count gaps. Write $Q_l$ for the number of
parity mismatches in $l$ steps. We have
$$
 \max_{l\le h}|Q_l-l/2|\ll h^{.95}
   \quad\text{except with probability }O(h^{-8}).         \tag{2}
$$
First keep the absolute gap in $[h^{.3},h^{.8}]$ and, from
$l_0=\lceil h^{.85}\rceil$ on, both counts at least
$h^{.8}$. The costs are smaller than every inverse power by
the marginal maximal bounds. Require both word offsets
$U_i(l)$ to be at most $h^{10}$ at all such dates. This
costs $O(h^{-8})$ since their means are $l/4$.

At a deterministic $l\ge l_0$ fix both counts and the
ordering, with current gap $g'$. The ordered intercept is
$$
 I'=B_0+U_{\rm upper}(l)-3^{g'}U_{\rm lower}(l),
$$
where the first term is fixed by $I,g,l$ and the counts.
Thus $\lfloor I'/3^{g'}\rfloor$ has only $O(h^{10})$
possible values under the offset bounds, regardless of
$B_0$. The unconditional mass of a given quotient, counts
and remainder satisfying these bounds is
$O(h^{10}3^{-g'})$. Indeed use any integral common lift.
Since the upper count is at least $g'$, its numerator
$2^l U_{\rm upper}(l)$ has prescribed residue modulo
$3^{g'}$ and lies in $[0,2^l h^{10}]$. At fixed count
it determines the word. In the sum
$\sum_{j=1}^a3^{a-j}2^{t_j}$ with $t_j$ the increasing
odd positions numbered from zero, the first position is
the binary valuation, and subtraction recovers the rest.
Each word has probability $2^{-l}$ and $3^{g'}\le2^l$
for large $h$.

Divide the segment after $l_0$ into pieces of length
$q=\lceil h^{1/4}\rceil$ and a remainder. At a piece start
the conditional chance that the mismatch fraction differs
from $1/2$ by more than $h^{-.05}$ depends only on $g',I'$.
Averaged over any run of $3^{g'}$ consecutive intercepts
it is at most
$$
 2\exp(-2q h^{-.1})+2^q3^{-g'}.
$$
The lower site has fair low bits, and a uniform intercept
in that run supplies an independent uniform residue modulo
$2^q$ up to the indicated error. Multiply this average by
the polynomial loss in the preceding atom bound and sum
over quotient choices, counts and pieces. The result is
smaller than every inverse power. Only start data enter the
atom bound. No conditioning on later success is used.
The first $l_0$ steps and the remainder fit in (2).

## Separated rows in a piece

Suppose all pair gaps start in the range of (2). Write
$X$ for the centered vector of count increments divided
by $\sqrt h$. For independent $N(0,1/4)$ coordinates $Z$
and a bounded smooth test with bounded derivatives,
$$
 |\mathbb Ef(X)-\mathbb Ef(Z)|
 \ll h^{-.01}(\|D^2f\|_\infty+\|D^3f\|_\infty).           \tag{3}
$$
Reveal a new fractional part before the first bit, if
needed. For the normalized martingale the one-step
diagonal predictable variance is $1/(4h)$. The cross
term is $(1-2B)/(4h)$ with $B$ the mismatch indicator
known before that bit. Thus the predictable covariance
sum on every deterministic subinterval differs from the
diagonal target by $O(h^{-.05})$ in first mean by (2).

Divide the steps into $O(h^{.02})$ pieces of lengths at
most $\lceil h^{.98}\rceil$. Replace pieces from last to
first by independent normals with the diagonal covariance
for their length. Taylor expand around the preceding sum
plus later normals. The linear terms have conditional
mean zero. The conditional quadratic moments are conditional
expectations of the predictable sums by orthogonality, so
their first-mean errors are $O(h^{-.05})$. Both third
absolute moments per piece are $O(h^{-.03})$ by marginal
binomial or Gaussian tails. This proves (3).

For tests on disjoint groups vanishing at zero with
Lipschitz constants at most $K$, it follows that
$$
 |\operatorname{Cov}(f_A(X_A),f_C(X_C))|
       \ll_K h^{-.0005}.                                  \tag{4}
$$
Clip inputs coordinatewise at $\ln h$ at cost smaller than
every inverse power by the tails. Smooth with a compactly
supported smooth probability density at scale $h^{-.001}$.
The product error is $O_K((\ln h)h^{-.001})$. The second
and third derivative bounds for the functions and their
product are $O_K((1+\ln h)^2 h^{.003})$. Apply (3) to
all three and use independence for the normals. If a
fresh fractional part is needed, average (3) over it
before taking covariances.

## Continuity of the conditional expectations

Let $U_v^A$ be the conditional expectation of $H_A$ given
the entire revealed history of both groups through $v$.
At a boundary it depends only on the current exponents of
$A$ by sublist consistency. For comparing two histories
use the bound from `pair_absolute_gap` in
`paper/parts/p02_two_starts/pair_law.tex`,
$$
 \mathbb E|D_j|\le g+
      O\!\left(\sqrt{\ln(2+|I|/(1+3^g))}\right)           \tag{5}
$$
for any ordered pair with initial gap $g$ and integral
intercept $I$ at any later date. At a fresh block use a
common minimum for the two versions and the same fair
variables. For one row the real arguments then differ by
the power of three for the exponent difference, so the
normalized intercept is at most one. By (5) the expected
absolute exponent difference increases by $O(1)$ per
block.

For $u<v$ in a block, including its endpoints, compare
histories agreeing through $u$. Call them good if all
absolute exponents through $v$ are at most $b^{.61}$ and
all word offsets since their respective block starts at
most $b^{100}$. The probability of any failure through
the schedule is $O(b^{-90})$ by marginal tails and offset
means. For two good histories with exponent vectors $p,p'$
in group $A$ at $v$,
$$
 |U_v^A-U_v^{A\prime}|
    \ll_K S^{-1}(\|p-p'\|_1+b^{.31}).                     \tag{6}
$$
At a boundary this follows from the fresh block coupling.
Inside a block let $q$ be the elapsed steps, $y$ the prefix
integer, $\phi$ the fractional part and $h_i$ the count.
In the notation of the block experiment the current row
is affine in a common unread quotient $Y$ and equals
$$
 3^{e_i+h_i}(Y+2^{-q}(y+\phi))
   +3^{h_i}2^{-q}(C_i-\epsilon_i)+U_i(q),\qquad
 \epsilon_i=\{3^{e_i}\phi+C_i\}.
$$
Only the integral affine constant is expanded in ordinary
real arithmetic. The primed formula has the same starting
$e_i,C_i$. Let $m$ be the minimum of the $e_i+h_i$ and
$e_i+h_i'$ in the group. Couple
$Y'=Y+l/3^m$ with $l$ the nearest integer to
$3^m2^{-q}(y+\phi-y'-\phi')$. This preserves Haar law
and all constants on the compared group remain integral.
When matching slopes in a row, the terms containing $C_i$
cancel exactly. The largest slope exponent exceeds $m$
by $O(b^{.61})$ since
$e_i+h_i=p_i+q/2-\min p_{\rm start}$.
Also $3^{h_i}2^{-q}\le3^{2b^{.61}}$, and likewise in
the other history. Hence the rounding of $l$, floor
errors and word offsets leave a normalized intercept at
most $3^{O(b^{.61})}$. By (5) the expected absolute gap
in that row increases by $O(b^{.305})$ over the remaining
part of the block. Subsequent blocks cost $O(b^{3\eta})$.
The Lipschitz bound gives (6).

Given the history at $u$, let $h=v-u$ and let $X_A$ be
the increments from $u$ to $v$ normalized as before. There
is a function $f_A$ vanishing at zero with Lipschitz
constant $O_K(1)$ and a constant $|a_A|\le1$ such that
on good continuations
$$
 U_v^A=a_A+(\sqrt h/S)f_A(X_A)+O_K(b^{.31}/S).            \tag{7}
$$
Take the infimum over good continuations of the conditional
value plus $C_K\sqrt h/S$ times distance to their normalized
increment, then clip to $[-1,1]$. By (6) this works after
subtracting the value at zero and rescaling. Use zero if
there are no good continuations. The clipped approximant
is bounded everywhere and is measurable since only finite
words and finitely many floor values at each fractional
draw are needed. Use the same construction for $C$.

## Summing the covariances

Subdivide each block into deterministic pieces of lengths
$h$ between $b^{.8}$ and $3b^{.8}$ up to rounding. At
piece boundaries stop on failure of goodness or if any
cross gap drops below $d/2$ in modulus. Stopping costs
$O(t/d^2+b^{-90})$ by the gap maximal inequality. The
initial conditional expectations are constants. On each
active piece $[u,v]$ the conditional expected change of
$U^A U^C$ equals the conditional covariance of the two
values at $v$. Activity is known at $u$.

Within each group join rows with absolute gaps at most
$b^{.45}$ at the start of the piece. In each connected
component choose one representative and replace the
increments by that representative's increments, giving
$\widetilde X$. All gaps among representatives lie in
$[h^{.54},h^{.78}]$ for large $b$, since
$.8\cdot.54<.45$ and $.8\cdot.78>.61$. Moreover
$$
 \sum_{[u,v]} h\,\mathbb E\big[\mathbf1_{\rm active}
                     \|X-\widetilde X\|_2^2\big]\ll b^{.95}. \tag{8}
$$
Indeed each chosen pair starts at distance at most
$k b^{.45}$ for $k$ total rows. It remains within
$(k+1)b^{.45}$ over the piece except with conditional
probability $O(\exp(-c b^{.1}))$. Its conditional mean
squared change of gap is the expected number of moves.
Enlarge the sum to all fixed pairs at all dates within
that distance, with negligible error. From each integer
level $l$ the expected number of moves is
$\mathbb E|D_t-l|-|D_0-l|\le\mathbb E|D_t-D_0|\ll\sqrt b$.
This identity includes moves from zero. Summation over
levels gives (8).

For $a=A,C$ put $Y_a=a_a+(\sqrt h/S)f_a(\widetilde X_a)$
and $R_a=U_v^a-Y_a$. By (4) the sum of first means of the
absolute conditional covariances of the two approximants
on active pieces is
$$
 \ll_K\sum (h/S^2) h^{-.0005}\ll_K b^{4\eta-.0004}.
$$
The sum of both expected conditional variances is
$O_K(b/S^2)$ by Lipschitz continuity and marginal second
moments. By (7) and (8), the summed second moments of the
remainders on active pieces are
$$
 \ll_K (b^{.2} b^{.62}+b^{.95})/S^2+O(b^{-89}),
$$
using boundedness on failures and $O(b^{.2})$ pieces.
Cauchy–Schwarz on conditional covariances and again over
the pieces bounds all terms with a remainder by
$O_K(b^{.975}/S^2+b^{-40})$. These errors fit in (1).

## Using the estimate on real tests

For terminal heights at least $b^{1-\eta}/3$ with
exponents bounded by $b^{.61}$, smooth any one of the
real tests by averaging its exponents over independent
integer shifts from $0$ through $\lfloor S\rfloor$.
For every fixed point the resulting function satisfies
the Lipschitz condition by translating the averaging box.
After integration over the point the error is
$O(S/b^{(1-\eta)/2})=O(b^{-\eta})$ by
[[theory/models_computation/tao_power_rate/L15455_sampling_many_starts/transfer|the single-row comparisons]], equation
(2). The same holds for terminal means. In particular
(1) factors expectations over the count process at a
common fixed point with this additional integrated
error. We can also use a different point for each group.
The averaging in this argument is in first absolute
mean over the point, so projecting the resulting bounded
functions onto cells still gives an error tending to zero
in second norm. Exponents outside the indicated range have
negligible probability under the initial bounds.
