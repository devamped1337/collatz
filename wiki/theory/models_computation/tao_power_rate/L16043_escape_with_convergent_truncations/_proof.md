---
name: theory/models_computation/tao_power_rate/L16043_escape_with_convergent_truncations/_proof
desc: |
  Pair each permanent minimum with a nearby multiple of three.
  Override these repairs along a rounded escaping orbit.
  Use sparse first hits to select infinitely many places
  to stop, and sum the odd-parent difference by octave.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16043_escape_with_convergent_truncations/_proof

***

For [L16043](_index.md) we first construct an auxiliary map
$B$ sending every start to one. We then prescribe the odd
sites of an escaping orbit and show how to end the prescription
without creating another component. The ordinary-map inputs
enter in Sections 2, 3, and 6.

## 1. Repairs

Write $\theta=\log_2 3$, $L=3\cdot2^{18}$, and
$$
 D=\{u>1:3\nmid u,\ T^t u\ge u\ \text{for all }t\ge0\}.
$$
Every $u\in D$ is $3\bmod4$, since evens drop immediately
and at $1\bmod4$ the second step gives $(3u+1)/4<u$.
The [finite checks](evidence/_index.md) give a strict drop
for each $1<x<2^{22}$. For this reduction the first $t$
departure bits are fixed on a residue class modulo $2^t$.
If there are $k$ ones, the $t$th site is affine of slope
$3^k2^{-t}$ and nonnegative intercept. A drop at the least
tested representative therefore certifies the class above it.
At each binary refinement the two lifts have opposite next
bits since their sites differ by $3^k$. This also proves the
bijection between words and classes.

In the first $t\le18$ steps from $D$, $t\ge1$, necessarily
$3^k>2^t$. Otherwise $20\cdot3^k<19\cdot2^t$ in this range
and the intercept is at most $(3/2)^t<2^{22}/20$ by the
geometric sum. Starting with the empty word, append either
bit and drop all words failing this test at any prefix.
There are 7495 survivors at length 18, as checked by the
program. In every $L$ consecutive integers each surviving
binary class has just two representatives prime to three.

Process $D$ in increasing order. For each $u$ choose a fresh
$d_u\equiv3\bmod48$ in $(u,u+L]$. There are $L/48=16384$
choices. Only sites in $(u-L,u)$ could have used one, and
their number is at most $14990$. Exchange the two $T$ outputs
on each such pair to form $B$. Both gaps are one. The first
step from $u$ gives $w=T(d_u)\equiv5\bmod8$, a unit outside
$D$. Hence the next odd return is at most $(3w+1)/8<u$,
using $d_u\le19u/16$.

After an odd departure all subsequent sites are units. On a
$B$ orbit missing one take the least site $x$ on this unit
tail. If no subsequent site, including $x$, belongs to $D$,
the path from $x$ is ordinary and $x\in D$. Otherwise let
$u$ be the first such site. The ordinary continuation from
$u$ stays at least $u\ge x$, and the prefix up to $u$ is
ordinary. Again $x\in D$. Thus the first such site must be
$x$ itself, contradicting the drop just proved.

In $[2^b,2^{b+1})$ the affine formula gives
$T^b x\le3^{J_b}2^{-b}(x+2^b)$, where $J_b$ counts odd
departures. For $x\in D$ this requires $J_b\ge(b-1)/\theta$.
Since $1/\theta>1/2$, the binomial bound gives
$O(2^{(1-\eta)b})$ such sites for some $\eta>0$. For example,
for any $1/2<a<1/\theta$ the fraction with $J_b\ge ab$ is
at most $((1+t)/(2t^a))^b$ with base below one for $t>1$
near one. Thus the repairs are power sparse, meaning a count
$O(X^{1-\eta})$ through $X$.

## 2. A separated list of swaps

For the stated schedule $h$ put
$$
 s_i=\lfloor i\theta-h(i)\rfloor,\quad a_i=s_{i+1}-s_i,\quad
 Q_i=3^i2^{-s_i},\qquad w_i=\sum_{k\ge i}Q_k^{-1}.
$$
The increments of $h$ are between zero and $1/4$. Thus
$a_i\in\{1,2\}$, $a_0=1$, and $R_i\le Q_i<2R_i$.
In particular $w_0<\infty$.

For $r\in[Y,2Y]$ let $u_i$ be the greatest integer at most
$Q_i(r-97w_i)$ with
$$
 3u_i+1\equiv2^{a_i}\pmod{2^{a_i+1}},\qquad
 2^{a_{i-1}}u_i\equiv1\pmod9\quad(i>0),
$$
using $u_0\equiv2\bmod3$ for the second condition at zero.
These coprime congruences put each $u_i$ in one progression
of step at most 72. Write $\epsilon_i$ for the rounding loss.
Then $0\le\epsilon_i<72$ and
$$
 v_i=(2^{a_i}u_{i+1}-1)/3,\qquad
 2^{a_i}u_{i+1}-3u_i
   =291-2^{a_i}\epsilon_{i+1}+3\epsilon_i\in(3,507).
$$
The identity follows from $Q_i(w_i-w_{i+1})=1$.
Hence $3\mid v_i$, $v_i$ is odd, $0<v_i-u_i<169$, and
$u_i,v_i$ have gap $a_i$. The swap sends $u_i$ to
$u_{i+1}$ under odd return. No $v_i$ is a repair partner
$d_u$. A gap two rules it out, and at gap one the next
odd site of $d_u$ under $T$ has gap at least three,
whereas that of $v_i$ has gap $a_{i+1}$.

Uniformly in the parameter,
$u_i=Q_i(r+O(w_i))\asymp Y R_i$. We claim that distinct
$u_i$ differ by more than 338. Otherwise, for some $k>i$,
$Q_k/Q_i=1+O(w_i/Y)$, using $Q_i^{-1}\le w_i$ and
$w_k\le w_i$. In particular $h(k)-h(i)\le2$ and
$$
             |(k-i)\theta-(s_k-s_i)|\ll w_i/Y.                 \tag{1}
$$
In the polynomial case $k-i\ll 1+i$ and
$w_i\ll(1+i)^{1-p}$ by the integral bound.
[[theory/g0_cycles/L14700_two_sided_log_bound/_index|L14700(a)]]
with $K=k-i$, $n=s_k-s_i$ gives a lower bound
$\gg(1+i)^{-79/19}$ in (1). Even at $p=98/19$ this is
impossible for sufficiently large $Y$.

For the square root schedule the integral bound gives
$w_i\ll (1+\sqrt{M+i})/R_i$ by the substitution
$v=\sqrt{M+t}$. Also $k-i\le\sqrt{M+i}/25+1$.
Since $3^{k-i}$ and $2^{s_k-s_i}$ are distinct integers,
the left side of (1) is $\gg2^{-2(k-i)}$ by taking logs
and using $s_k-s_i\le2(k-i)$. The product
$(1+\sqrt{M+i})2^{2\sqrt{M+i}/25+2}/R_i$ is bounded.
This gives the same contradiction.

The ray pairs are therefore disjoint. They are power sparse
by $u_i\asymp Y R_i$. Their successive odd dates are $s_i$,
so $s_i/i\to\theta$, and any intermediate even sites are
doubles of the following odd sites. The escape thus has
the claimed odd frequency.

## 3. Successful continuations

We need infinitely many indices $j$ at which the ordinary
path from $u_j$ reaches one without visiting any $u_i$
with $i<j$. We first establish two facts about ordinary
successes.

For a power sparse set $A$ above one write $f_A(x)$ for
the indicator of reaching one under $T$ without visiting
$A$ before arrival. This label changes under one ordinary
step only on $A$ or at one. Its natural mean exists by
[[theory/models_computation/tao_power_rate/L13806_sharp_threshold_for_defects/_index|L13806]],
since the square roots of the dyadic defect fractions
are summable. Write $\rho$ for the mean at $A=\varnothing$.
By [[theory/models_computation/tao_power_rate/L13795_explicit_first_visit_bound/_index|L13795]]
with $e=0$, the lower density of ordinary visitors to each
fixed odd unit $z$ is at least $2^{-3750000000}/z$. In
particular $\rho>0$.

**Avoiding high sites.** Uniformly for $A\subset\{u_i:i\ge0\}$
over our parameters, the mean of $f_A$ is at least $\rho/2$
for all sufficiently large $Y$. Otherwise choose failures
$A_n$ with $Y_n\ge2^n$ tending to infinity. The union $A_*$
is power sparse. Indeed the number of relevant $n$ through
$X$ is $O(1+\log X)$, and for each one the count is
$O(X^{1/p})$ or $O((1+\log X)^2)$ according to the schedule.
On ordinary successes label by the largest element of $A_*$
visited before one, with a dummy value on empty visits or
misses of one. The label has defects only in $A_*\cup\{1\}$.
L13806 gives a limiting probability on this countable space.
Its tail above $\inf A_n\gg Y_n$ tends to zero, yet each
failure puts mass at least $\rho/2$ there, a contradiction.

**Fixed progressions.** For fixed finite $A$ the same mean
holds on any fixed class modulo $2^a3^b$ in intervals whose
length tends to infinity and is comparable to their upper
endpoint. For a fixed odd modulus, apply
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897 (1)]]
with stride one on $D'$ consecutive integers at
$t=\lceil(\log D')/4\rceil$. The law of the endpoint
changes by $o(1)$ on conditioning. The initial label can
be read at the endpoint except for a prior hit of
$A\cup\{1\}$. This costs $O_A(2^t/D')$ even on a fixed
class, allowing a constant depending on the modulus, since
each site has at most two parents. The unrestricted interval
mean follows by subtraction of natural counts. To handle
the binary factor, first run $a$ departures fixed by the
class. The image is an interval of one progression of
step $3^{b+J_a}$ by the affine formula, with comparable
length and height. Early hits during these fixed steps
again have vanishing cost. This proves the assertion.

Now sample $r$ uniformly. The first rounding gives ordinary
success at $u_0$ on a fraction tending to $\rho$ as
$Y\to\infty$, by the progression assertion. For fixed
large $Y$ and fixed $l\ge1$, partition $[Y,2Y]$ into the
finitely many intervals on which $A=\{u_0,\ldots,u_{l-1}\}$
is fixed, ignoring endpoints of measure zero. On every
fixed positive-length subinterval of any cell, $u_i$ for
$i\to\infty$ is uniform up to vanishing boundary error on
a progression of the type just treated. Indeed its rounding
intervals have length equal to the progression step divided
by $Q_i$, and the steps and classes range over a finite set.
Consequently $f_A(u_i)=1$ occurs on a limiting fraction
at least $\rho/2$ there.

The set of parameters with infinitely many such successes
therefore occupies at least that fraction of every subinterval:
each union over $i\ge n$ does, so take the decreasing limit.
Its complement has measure zero by approximating a measurable
subset of an interval by finite unions of intervals in measure.
Intersecting over $l$ still gives full measure. For each $l$
take any such success at $i\ge l$. On its ordinary path to
one, choose the least index $j$ of a visited $u_j$. Then
$j\ge l$, and the remaining ordinary path from $u_j$ avoids
every earlier index. These are the required unbounded choices.

## 4. Protecting the inverse levels

For $W=T,B$ put
$$
 S_W=\{x\ {\rm odd}:\tau_W(x)\le(\log x)/1000\}.
$$
Every odd output satisfies $x<W(x)\le2x$ at odd input $x$,
using $u<d_u\le19u/16$ on repairs. The bound also holds for
the ray swaps at large $Y$. For each gap $g$ and odd return
target $y$ there is at most one parent, since its shortcut
image must be $2^{g-1}y$ and odd images are injective. This
parent is at least $2^g y/4$. Hence at $\sigma=1/100$
$$
 \sum_{\substack{x\ {\rm odd}\\\tau_W(x)\le n}}x^{-\sigma}
       \le (1+4^\sigma/(2^\sigma-1))^n \le 2^{10n}.
$$
Indeed the row at zero is just one and summing all inverse
gaps costs at most $4^\sigma/(2^\sigma-1)$ per level.
Thus $\#(S_W\cap[1,X])\le X^{1/50}$.

Exclude every parameter for which some $u_i$ is within $L$
of a member of $S_T\cup S_B$, or within $L$ of an odd
$q$ of ordinary gap one or two with $U_T q\in S_B$.
The latter set also has count $O(X^{1/50})$ through $X$
since $U_T q\le2q$ and there are at most two such parents.
The enlargement by $L$ costs a fixed factor. At index $i$
any specified value costs probability at most $72/(YQ_i)$.
The total probability excluded is at most
$$
                  O\left(Y^{-49/50}\sum_i Q_i^{-49/50}\right)
                       =o(1).
$$
We can thus keep ordinary success at $u_0$ and all the
full-measure conditions of Section 3. Fix such a parameter.

## 5. The dynamics and the inverse comparisons

Use only the ray pairs for $F_0$. For $F$ and $G_j$ start
from $B$, include the indicated ray pairs, and remove
any repair meeting them. The only possible conflict is at
$u_i\in D$ by Section 2. The even rule stays fixed, and
exchanging odd outputs of equal gap preserves every indicated
parent count. Differences between $F,G_j$ lie among
$u_i,v_i$ and, when present, $d_{u_i}$ for $i\ge j$.
Their heights tend uniformly to infinity, proving pointwise
convergence.

On units $F$ follows $B$ until it meets the ray. On that
ray it escapes. Since all odd departures give unit outputs,
this proves the assertion about every $F$ orbit. Under $G_j$
a unit follows $B$ until reaching one or entering $u_i$ with
$i<j$. In the latter case it goes along the list to $u_j$.
Its ordinary continuation reaches one without meeting any
earlier index. It cannot visit $D$, as no member of $D$
reaches one under $T$, and it stays on units. The continuation
is therefore unchanged under $G_j$. This proves universal
success for the selected $j$. A cycle of $F_0$ would have
to lie on units and avoid the ray, hence would be ordinary.

For each map the hit indicator changes along $T$ only on a
power sparse set. L13806 gives its density. The multiples
$2^k v$ of all nonunit partners $v$, $k\ge0$, have density
zero by geometric summation of the power bound, decreasing
$\eta$ to be below one if necessary. Outside this exception
ordinary successes avoiding all $u_i$ persist for both $F_0$
and $F$, since their ordinary paths avoid $D$. Section 3
gives the lower bounds. Every ordinary visitor to $u_0$
is an ordinary success and, off the same exception, escapes
under both modified maps, possibly entering at a different
$u_i$ first. L13795 gives the loss $\gg1/Y$. Under $F_0$
there are no new successes off this exception. These facts
give both upper bounds.

Consider an odd input where $F,G_j$ differ. It is within
$L$ of some $u_i$ with $i\ge j$, so has size at least
$Y R_j/2$ for large $Y$. Under $G_j$ it follows $B$ until
reaching one or a used $u_k$ with $k<j$. This is true also
of an initial nonunit partner, since its first step agrees
with $B$ and produces a unit. In the first case its odd
arrival count exceeds $H_j$ by exclusion of $S_B$. In
the second case the final continuation alone costs
$\tau_T(u_j)>H_j$. Under $F$ the input $u_i$ escapes.
At $v_i$ or a released $d_{u_i}$ the next odd site is
$U_T q$ with $q=u_i$ or $q=d_{u_i}$ respectively, of
gap one or two. This unit either joins the ray or follows
$B$ to one. Its $B$ count exceeds $H_j$ by the last
exclusion of Section 4, since $U_T q\ge3q/4$ and
$\log(3Y R_j/8)/1000>H_j$ for large $Y$.

For $T,F_0$ any difference occurs at $u_i$ or $v_i$.
The ordinary count exceeds $H_0$. Under $F_0$ the former
escapes and the latter either escapes or has the ordinary
count from $u_i$. Thus neither tree in either comparison
can use a differing input through the indicated depth.
The loop of the odd return at one is common if retained.

For the kernel, one swap contributes at most
$2|1/u_i-1/v_i|$ to the first norm on the constant
function, by comparing the weights at the two odd targets.
Summing gives $O(Y^{-2})$. Each kernel has sup norm at
most four by the gap bound and is a contraction in
$\|\cdot\|_*$ by summing over sources. A changed input $x$
costs at most $2/x$ in the latter norm on any test bounded
by one. Telescope the difference of powers with the
contraction on the left and the sup bound on the right,
using $\sum_{k<\ell}4^k<4^\ell$. This proves the second
estimate. For $\ell\le H_j$, $4^\ell\le(Y R_j)^{1/1000}$,
so the tail bounds of Section 2 give convergence to zero.

## 6. Odd first-visit mass

For any of the maps $W$ let $P(y)$ sum $1/x$ over odd
$x>1$ with $W(x)=y$. Initial halvings leave $\tau_W$
unchanged. Thus the sum of $1/y$ over all starts with
$\tau_W(y)=n$ equals $2B_n(W)$, and
$$
 B_{n+1}(W)-B_n(W)=
    \sum_{\tau_W(y)=n}\left(P(y)-\frac1{2y}\right).              \tag{2}
$$
All rows are finite in mass since $B_0=1$ and $P(y)\le2/y$.

Group the right side by octaves in $y$. In each octave
$[2^b,2^{b+1})$ the weight in parentheses equals
$$
 \frac{3{\bf1}_{y\equiv2\bmod3}-1}{2y}
$$
up to an error of exponentially small absolute sum in $b$.
Indeed the ordinary odd parent is $(2y-1)/3$ when present,
and changed parents are comparable to $y$ and power sparse.
Excluding $x=1$ affects only a bounded octave.

To bound the resulting vector of octave sums over all
$n$, split into consecutive blocks of $2^t$ sites with
$t=\lfloor\epsilon b\rfloor$, $0<\epsilon<\eta/4$.
Replacing $1/y$ by its value at the left endpoint of each
block costs $O(2^{t-b})$ in total. Above a bounded octave
$2^{b-t}>1$. Unless a change is seen before time $t$,
$\tau_W(y)$ is read from the ordinary pair $(T^t y,J_t(y))$
by adding $J_t(y)$ to the remaining $W$ count. The exceptional
fraction is $O(2^{t+(b+1+t)(1-\eta)-b})$ by counting up to
the first change with at most $2^t$ parents per date and
summing geometrically over dates. This is exponentially small.
For the remaining calculation use this pair test on the
whole blocks, assigning zero contribution to misses.
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897 (2)]]
at modulus three, stride one, block length $2^t$, and delay
$t$ gives total absolute error $O(t^{-3})$ across the
octave. Indeed the displayed numerator has mean zero under a
uniform independent trit, and grouping by a function of the
pair cannot increase the sum norm. Each block error is
weighted by $O(2^{t-b})$.

The octave vectors in (2) are therefore absolutely summable
in the sum norm over $n$. We may sum over $n$ first within
each octave and then take complete octave cutoffs $R$.
Writing $H(x)=\sum_{y\le x,\ \tau_W(y)<\infty}1/y$, we get
$$
 \lim_n B_n(W)=1+\lim_{R\to\infty}
 \left(H(2R/3)-\tfrac12 H(R/3)-1-\tfrac12 H(R)\right).
$$
In fact $W(x)\le R$ on odds differs from $x\le2R/3$
only in a bounded interval around that cutoff. The subtracted
one omits the odd start one. The even part of $H(2R/3)$
is $H(R/3)/2$. Partial summation on fixed-ratio intervals
now gives $\tfrac12\ln(4/3)d(W)$, as claimed.
