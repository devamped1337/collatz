---
name: theory/models_computation/tao_power_rate/L15793_negative_gap_and_the_first_integer/_proof
desc: |
  Stop at denominator three. Compare canonical odd
  representatives by doubling. Truncate the ternary
  bias before clearing the remaining denominator and
  use the final parities to impose positivity.
tags: []
sources: []
created: 2026-12-27T03:30:54Z
updated: 2026-12-27T03:30:54Z
---

# theory/models_computation/tao_power_rate/L15793_negative_gap_and_the_first_integer/_proof

***

We prove [[theory/models_computation/tao_power_rate/L15793_negative_gap_and_the_first_integer/_index|L15793]].
Throughout, a denominator displayed in a grid may exceed
the reduced denominator. An odd return from an odd site
$x>0$ uses $h=v_2(3x+1)$ shortcuts, ending at
$(3x+1)/2^h$. Count leading halvings in elapsed time
when starting from an even site.

## 1. One return short

Use all $3^s$ odd representatives $K$ in $(0,2\cdot3^s)$
with equal probabilities. Call these representatives
canonical. After $r=s-1$ returns from $K/3^s$ write $t$
for the elapsed time and $z/3$ for the site, with $z$
odd. We first show that $(t-2s)/\sqrt{2s}$ tends to a
standard normal independently of a limiting discrete
law for $z$.

Put $F_0=\tfrac12{\bf1}_{(0,2]}$ and let $Q_h F$ give
mass $2F(y/3^h)/3^h$ at odd positive numerator $y$.
Use $p_i$ for the sum law of $i$ independent gaps
with mass $2^{-g}$ at $g=1,2,\ldots$, including $p_0$
at zero. Let $F_{i,t}$ be the real density obtained from
$F_0$ after $i$ independent updates $x\mapsto(3x+1)/2^g$,
including the probability of total time $t$. One gap
acts by $F(w)\mapsto F((2^g w-1)/3)/3$ with zero
extension. The same update on the grids is exact since
the unique inverse numerator is $2^g y-3^h$ at the
preceding denominator $3^{h+1}$, subject to positivity.

Write $*$ for convolution in time. With
$E_{i,t}=F_{i+1,t}-(p_1*F_{i,\cdot})(t)$ the joint
mass of $(t,z)$ therefore equals
$$
    p_r(t)Q_1 F_0(z)
       +\sum_{i<r}(p_{r-i-1}*Q_1 E_{i,\cdot})(t,z).
$$
By L13810 proof (5),
$\sum_{i,t}\|Q_1 E_{i,t}\|_1<\infty$.
Truncate $i$ and the shift in time before applying the
central limit theorem to each sum of gaps. Each gap
has mean and variance two. Every fixed shift and fixed
change in the number of gaps disappears on this scale.
Removing the truncation gives the asserted product,
with the discrete marginal converging in first norm.
For each bounded Lipschitz test of scaled time the
convergence holds uniformly over additional tests of
$z$ bounded in absolute value by one.

## 2. Doubling the canonical numerator

Take any one class modulo $3^b$, including the case
$b=0$ of no restriction, with $b$ fixed. For canonical
$K$ let $K'$ be the canonical lift of $2K$ modulo $3^s$.
Then
$$
        (2K-K')/3^s\in\{-1,1,3\}.
$$
For $m=\lfloor s/2\rfloor$ the doubled rational runs in
steps $4/3^{s-b}$ over $3^{s-b}$ values. Each residue
modulo $2^m$ has mass at most
$4\cdot2^{-m}+3^{b-s}=O(2^{-m})$ for large $s$.
For each possible integer shift L14135 with zero
count offset gives probability $O(m^{-1/2})$ of failure
of agreement of both site and count by date $m$.
Indeed this event depends only on the binary residue.
Lifting the two inputs by the same multiple of $2^m$
in $\mathbb Z[1/3]$ keeps the parities through the
first $m$ steps. For equal counts both final sites
then change by the same amount. Thus one may test
each residue on large positive integer representatives.
Take the union over the three shifts before using the
one determined by $K$.

As $m<r$, counted agreement makes the site and date
at the end of $r$ returns identical for $2K/3^s$ and
$K'/3^s$, including the leading halving of the former.
The outputs for $K$ and $K'$ thus have equal $z$ and
dates differing by one except on mass $o(1)$.

To remove real weights consider the product test $B(K)$
of Section 1 bounded by one. The coordinate
$x(K)=(K/3^s-1)/2\bmod1$ doubles exactly under $K\mapsto K'$.
Some fixed power $2^p$ preserves the class. For any
nonzero integer $j$ and every fixed $l\ge1$, changing
variables by $pl$ applications of this permutation gives
$$
 \mathbb E B(K)e^{2\pi i j x(K)}
     =\mathbb E B(K)e^{2\pi i j2^{pl}x(K)}+o(1).
$$
The error follows from the agreement just proved along
the finitely many intermediate classes and the Lipschitz
bound in time. Average over $1\le l\le M$. These frequencies
are distinct modulo $3^{s-b}$ for large $s$ at fixed $M$.
On the equally spaced class grid Cauchy-Schwarz and
orthogonality bound the right average by
$M^{-1/2}+o_M(1)$ as $s\to\infty$ with $M$ fixed.
Let $M$ grow. Trigonometric approximation and then
Riemann approximation show that for bounded Riemann
integrable $F$ on $[0,2]$,
$$
 \mathbb E B(K)F(K/3^s)
       =\mathbb E B(K)\cdot \frac12\int_0^2 F(x)\,dx+o(1).
$$
Indeed any discontinuity at the cut of the circle
can be covered by an arbitrarily short interval with
the correct limiting grid mass.

## 3. Clearing one last power

In the unrestricted sample we can now reweight by twice
a continuous probability density of bounded variation
supported on $[1,2]$. L13786 with final denominator
three identifies the discrete law of Section 1 as
$$
                     \pi_1(z)=\tfrac23 f(z/3)
                         \qquad(z>0\text{ odd}).              \tag{5}
$$
At each return from displayed denominator $3^h$,
$h\ge2$, an odd numerator $k$ becomes
$(k+3^{h-1})/2^g$ where $g=v_2(k+3^{h-1})$.
Thus $3\nmid z$ exactly when $3\nmid K$, an event of
probability $2/3$. Multiplication by two is transitive
on the units modulo $3^b$ for every $b\ge1$. Indeed
$4-1=3$, and cubing increases the valuation of the
difference from one by exactly one by expansion.
So the order of two is $2\cdot3^{b-1}$. Section 2
shows that the bounded tests have asymptotically equal
means on these finitely many classes. Their common limit
is the limit conditioned on $3\nmid z$. On this event
the very next shortcut gives the first integer
$W=(z+1)/2$, at time $t+1$. This proves (1) and (2)
for the canonical unit classes.

For general representatives in a bounded range write
$K/3^s$ as the canonical rational plus an integer.
There are only boundedly many shifts. Compare each
against the canonical rational, which now has step
$2/3^{s-b}$. The same residue estimate and L14135
apply. Counted agreement by $m$ makes $C,W$ identical
since at least $s$ odd departures are needed. For
each shift, positivity and the weight are functions
of the canonical real coordinate. Apply Section 2
and sum. The corresponding quadrature on each piece
has mesh $2\cdot3^{b-s}$. The translated intervals
of length two cover the ray twice, or once if only
even shifts are used to require odd $K$. This gives
(2) after normalization.

L13786 gives $f(x)\asymp(1+x)^{-2}$ for $x>0$.
The quadratic upper bound permits uniform truncation.
Left continuity implies Riemann integrability on
compact intervals here. For each fixed positive
oscillation threshold, each point above the threshold
has a left neighborhood below it, so there are at most
countably many such points. Translating the argument
of $f$ by $O(3^{-s})$ changes the grid weights by
$o(1)$ in summed absolute mass after mesh weighting,
by the same tail estimate and upper and lower sums
on a fixed partition. Finally, in the uniform sample
$1\le K\le3^s$, first fix $j=v_3(K)$. For fixed $j$
this reduces to the two unit classes at exponent $s-j$
with the indicator of $(0,1]$ as weight. The change
in centering and scale is negligible, and the discarded
tail $j\ge B$ costs $3^{-B}$ for $s\ge B$.

## 4. From the gap to a grid

The two inverse choices are the two inverse branches
of $T$ with specified forward parity. Their reverse
order gives the forward word. Each word specifies one
binary class modulo $2^n$ since changing the next
binary digit flips the next parity. Hence the prefix
statistics in L15792 have exactly their fair law here.
In particular L15792(a) gives the first sign mass.

Condition on $D_n<0$. The identity row is upper, so
the intercept $A$ satisfies $v=3^d X+A$. By L15792(b)
we may work up to $o(1)$ in total variation with
$d=\lceil\sqrt n Z\rceil$ and, given $d$, integer
intercepts with normalized weights
$$
                3^{-d} f(-A/3^d) R_d(A),\qquad
            R_d(A)=3^d\Pr(V\equiv A\bmod 3^d).               \tag{6}
$$
We can retain any fixed number of last identity bits
in reverse order by drawing them fairly and conditioning
$V$ on those initial series bits in $R_d$. Use the
same notation for this conditional version. In the
model $A<0$ and $X=(v-A)/3^d>0$.

By L13779 the ternary law is absolutely continuous,
since the successive one positions are the partial
sums of independent gaps of mass $2^{-g}$. The law
given any fixed bit string is also absolutely continuous
by domination. The functions $R_d$ are the corresponding
density averages on ternary classes. These converge in
first norm by approximation with functions constant
on classes. For $d\ge b$ replace $R_d$ by $R_b$ in
(6) at a cost tending uniformly to zero as $b$ grows.
Indeed, for each $A$ modulo $3^d$ the sum of $f(-A/3^d)$
over all its integer lifts is bounded uniformly by the
quadratic envelope. Thus the cost before normalization
is bounded by a constant times the Haar first norm
of $R_d-R_b$.

Fix $b$ first. Put $K_0=v-A$. For each class of $K_0$
modulo $3^b$, summing the translated real density with
mesh $3^{b-d}$ gives $1+o(1)$ as $d\to\infty$.
The resulting class masses tend to the probabilities
of $v-V$ modulo $3^b$, so normalization is harmless.
Discard the zero class. Its limiting mass tends to
zero as $b$ grows. On any remaining class set
$$
   j=v_3(K_0)<b,\qquad s=d-j,\qquad K=K_0/3^j.
$$
Then $e=s$ for $d\ge b$ and $K$ is in a fixed unit
class modulo $3^{b-j}$. The real weight is
$f(K/3^s-v/3^d)$. Section 3 allows this shift, so (2)
applies on every such class of positive weight.
Centering at $2d$ and scaling by $\sqrt{2d}$ instead
costs $o(1)$ in distribution for fixed $b$.

Since $d$ tends to infinity in probability and the
same limit holds along every sequence of growing
$d$, the pair $(G,W_*)$ separates from the class and
from $Z$. The limiting class probabilities are also
independent of $Z$. Send $b$ to infinity. This gives
(3) without positivity of the starts, retaining any
fixed number of the bits defining $V$.

## 5. Selecting positive starts

Write $U_n$ for the image of zero by the affine
updates of the identity word. Thus
$$
                u=2^n3^{-J_n(u)}(v-U_n).
$$
The offset is the first $n$ terms of the series for
$Y$ read from the last parity backwards. We justify
truncating this series under the sign conditioning.

Put $m=n-\lfloor n^{3/4}\rfloor$. By L15792(a)
the sign events at $m,n$ differ on $o(n^{-1/2})$
mass. Given the negative sign at $m$, the remaining
identity parities are fresh fair bits. Unconditionally
$\mathbb E U_m=m/4$ by the fair affine recursion, so
$U_m$ is at most $n^3$ with conditional probability
tending to one. Its multiplier over the remaining
steps is exponentially small in $n-m$ with high
probability by the law of large numbers and
$(\log_2 3)/2<1$. The contribution from the new
bits alone has the ordinary real series law truncated
after $n-m$ bits. By almost sure convergence its tail
beyond a fixed number of final bits tends to zero in
probability as that number increases, uniformly for
large $n$. The sign comparison transfers the same
approximation to conditioning at $n$.

Consequently Section 4 gives the joint limit with
$U_n$ retained as $Y$, using the same bits for $V$.
There is no atom at $v$. Moreover
$2^n3^{-J_n(u)}$ tends to infinity conditionally,
since the fair count has exponentially small tails
outside any fixed proportional window about $n/2$.
Thus $|u|$ tends to infinity in probability under the
negative sign. As $g$ has fixed positive slope,
requiring $gu>0$ as well as $u>0$ costs vanishing
conditional mass. Selecting $Y<v$ proves the remaining
mass assertion and (3). The event has positive limit
under the sign by positivity of $f$. In (2) and (3),
weak convergence of the discrete marginals on their
countable spaces gives total variation by truncation
to finite sets.

## 6. Invariant averages

One further odd return from (5) gives masses $2f(x)$
at positive odd $x$, by summing over the inverse
numerators $2^h x-1$, $h\ge1$, and using L13786's
fixed point. On the third of (5) with $3\mid z$,
the starting site $z/3$ already has that law
conditionally. Its return preserves $A$. On the
other two thirds the return gives the odd part of
$W_*$, which has the same $A$ value as $W_*$.
Subtract the first contribution to obtain (4).
If $3\mid x$ then every $2^h x-1$ is a unit, so
the conditional mass at $x$ from this second part
is $2f(x)/(2/3)=3f(x)$ as claimed.
