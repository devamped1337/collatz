---
name: theory/models_computation/tao_power_rate/L15343_critical_records_in_every_escaping_component/_proof
desc: |
  A bound on inverse depth selects the minimum completed height
  over a tail of levels. The successive minima have bounded ratios.
  An elementary occupation estimate transfers them to integer bands.
tags: []
sources: []
created: 2026-12-26T02:28:05Z
updated: 2026-12-26T05:02:01Z
---

# theory/models_computation/tao_power_rate/L15343_critical_records_in_every_escaping_component/_proof

***

Proof of [[theory/models_computation/tao_power_rate/L15343_critical_records_in_every_escaping_component/_index|the finite comparison and band count]].

## 1. A finite test at every depth

Every unit $y$ has a unit predecessor $(2^g y-1)/3$ with
$1\le g\le4$. Choose $g=1$ or $2$ to get $2^gy=1\bmod 3$.
If this gives $1\bmod 9$, add two to $g$. The resulting
predecessor is positive, odd and prime to three. Consequently
$m_k(y)\le4k$. Enumerating positive gap lists with sum at most
$4k$ suffices, starting at the target and testing each predecessor.

At a fixed depth the greatest multiplier uses a shortest path.
A tie at two different depths would equate a positive power of
three to a power of two. Comparing the maximum at $n$ to each
shorter maximum gives the stated strict inequalities.

For the value test inspect the finitely many unit starts through
$v$ for $0\le k\le n$. A smaller start or a visit by $v$ itself
at $k<n$ defeats $v$. For either test a defeating comparison
at an earlier depth persists when one appends the common suffix. This proves nesting. If an orbit
repeats, some nonempty segment of odd returns is a lap. Its
affine map has positive constant term and fixes a positive
integer, so its multiplier is less than one. Deleting the lap
wins at the later depth on multiplier, and gives an earlier
visit by the same start on value. On a nonrepeating positive
integer path each bounded set is visited only finitely often, so permanent winners escape.

There is also a local restriction for permanent multiplier
winners. The empty path forces
$p_n(v)>1$ at every positive depth, hence the multiplier exceeds
one at each nonempty shortcut prefix, including inside a gap.
The initial odd run therefore has length $d\ge2$. If at least
two even steps follow, write $v+1=2^d u$ with $u$ odd.
The paths with parity words $1^d00$ from $v$ and $1^{d-2}01$
from $w=(3v-1)/4$ meet at $(3^d u-1)/4$. Indeed
$w+1=3\cdot2^{d-2}u$ and $3^{d-1}u-1=2\bmod4$.
The second path uses one fewer odd step and has $4/3$ times
the multiplier. Its start is prime to three. For $d=2$ drop
the initial even step of the second path, increasing the ratio.
For $d>2$ the start is already odd. Append common even steps
to the next odd site if needed. This contradicts the comparison
among unit starts. Thus exactly one even step follows the first
odd run.

## 2. Occupation on sets with injective iterates

Use the $a$ and $\Phi$ of the statement. We need two bounds
for any set $U$ on which each fixed iterate of $T$ is
injective. In particular one may take the union of one
simple forward path per escaping component. Uniformly,
$$
 \#(U\cap[1,Y])\ll\Phi(Y),\qquad
 \sum_{x\in U,\ x\ge Y}1/x\ll\Phi(Y)/Y.                       \tag{1}
$$
The second follows from the first by dyadic summation.
With the optional input [[theory/g2_divergence/L15072_translated_images_with_two_orders/_index|L15072]], even on any interval
of $2^m$ consecutive integers the images at its stated
common time number $O(2^{\xi m})$ for some $\xi<.906311$.
This proves the first bound for the optional exponent and
allows the logarithmic factor. The translated version will
also be used in Section 4.

### An elementary count of words

Here $p=1/\theta$, $\theta=\log_2 3$, $a=\mathcal H(p)$ and logs
are binary. We have $.9<a<.95$. Indeed $.6309<p<2/3$, so
$\mathcal H(2/3)=\theta-2/3<a<\mathcal H(.6309)$. The integer inequalities
$$
 3^{6309}<2^{10000},\quad 3^{12}>2^{19},\quad
 10000^{10000}<2^{9500}6309^{6309}3691^{3691}
$$
suffice.

Give the bits of a word independent bias $p$ for one. Let
$J_t$ be the number of ones through the first $t$ bits,
$Z_t=\theta J_t-t$, $\omega(t)=(1+t)^{-3/2}$. For either
sign of this centered walk the probability of remaining
nonnegative from zero through $t$ and ending at a prescribed
$b\ge0$ is
$$
 O((1+b)\omega(t)).
$$
Indeed from $s\ge0$ the survival probability alone is
$O((1+s)/\sqrt{1+t})$. For $0\le s<\sqrt t$ stop on
leaving $[0,\sqrt t)$ or at time $t$. The stopped height
plus one is between zero and $\sqrt t+2$, has mean $s+1$,
and has second moment $(s+1)^2$ plus the positive step
variance times the expected stopping time, by conditioning
each increment. The first moment controls upper exit and
the second bounds the probability of running to the deadline.
Larger $s$ is immediate. Now apply survival on the first
third and in reverse with negated steps from $b$ on the last
third. Conditional on those disjoint blocks the middle sum
must hit one value. Its largest binomial atom is
$O((1+t)^{-1/2})$ by the ratio of successive masses and
Stirling's formula. This proves the endpoint bound.

Fix a positive integer $A$, and for words of length $m$ put
$b_t=A+\lceil3\log(1+\min(t,m-t))\rceil$.
There are $O_A(2^{am}\omega(m))$ words with
$Z_t\ge-b_t$ throughout. To see this, fix the endpoint
$z\ge-A$ and split at a time $t$ of the minimum $-u$.
The reversed negated prefix and the suffix, started from
zero, stay nonnegative and end at $u,z+u$. Their probability
is at most a constant times
$$
 (1+u)(1+z+u)\omega(t)\omega(m-t).
$$
At fixed $t$ the possible $u$ lie on a grid of spacing
$\theta$ in $[0,b_t]$. Summing costs at most a factor
$O((1+\max(0,z))(1+b_t)^3)$ in front of the two $\omega$
terms. Sum over $t$, using $\omega$ of the longer part
bounded by $O(\omega(m))$ and convergence of
$\sum_{k\ge0}\omega(k)(1+\log(1+k))^3$. Each word ending
at $z$ has probability $2^{-am+\chi z}$, where
$\chi=\log(p/(1-p))/\theta>0$. Divide by this mass and
sum the geometric tail with its linear factor on the
endpoint grid. This gives the claimed count.

### Induction at a scale

Let $M_m$ be the largest size of such a set in $[1,2^m]$.
The first $m$ parities distinguish starts there, since equal
words give output difference $3^{J_m}(x-x')/2^m$. Also
$x-2^m$ has the same first $m$ parities as $x$ by successive
division and stays nonpositive under the integer formula.
Thus $T^t x\le2^{m+Z_t}$ through $m$. A violation at $t$
maps the corresponding starts into $[1,2^{m-b_t}]$. The
map at time $t$ is injective on them, and all iterates
are still injective on the image. Consequently
$$
 M_m\le O_A(2^{am}\omega(m))+\sum_{t=1}^m M_{m-b_t}
$$
for large $m$. All $b_t\le m/2$ eventually. After division
by $2^{am}\omega(m)$ the induction coefficients sum to
at most $2^{5/2-aA}\sum_{j\ge1}j^{-3a}$. Fix $A$ making
this less than one half. Induction, then rounding up to
the next power of two, proves (1).

## 3. The completed height and the labels

On escape define
$$
 A(v)=\lim_{n\to\infty}\frac{S^nv}{p_n(v)}
   =v\prod_{i\ge0}\left(1+\frac{1}{3S^iv}\right).
$$
Section 2 at $Y=1$ gives $v\le A(v)\le C v$ with $C$ absolute.
Cancelling factors yields $A(S^nv)=p_n(v)A(v)$.

Every shortcut path reaches an odd unit. Two paths that meet
have such a site in common. Fix a unit $r$ in the component.
If $S^b r=S^d w$ for nonnegative $b,d$, give $w$ the labels
$$
 j=b-d,\qquad h=H_b(r)-H_d(w).
$$
There is no repetition, so any two meetings differ by
a common forward shift. These labels are well defined and
increase by $1,g(w)$ under a return. Every integer level
exists by the predecessor construction. We have
$$
 A(w)=A(r)3^j2^{-h}.
$$
At each level the largest label $K_j$ exists, since $h$
is integral and $A(w)\ge1$. Put $A_j=A(r)3^j2^{-K_j}$.
These minima are distinct across levels by unique
factorization. Only finitely many can lie below any fixed
bound, since their starts are distinct and $A(w)\ge w$.

If $v$ at level $j$ meets $w$ at $S^nv=S^kw$, $k\le n$,
then $w$ has level $j+n-k$ and
$p_k(w)/p_n(v)=A(v)/A(w)$. Conversely every unit on level
$s\ge j$ meets $v$ with this order of the indices.
Thus winning on multiplier at every depth is equivalent to attaining the
least $A$ over levels $s\ge j$. The distinctness of $A_s$
gives exactly the strict future inequality in the statement.

For value, nonrepetition excludes an earlier visit by $v$.
The same meeting comparison therefore picks out the least
ordinary unit over that tail. Put
$$
 V_j=\min_{\text{level }j}v,\qquad I_j=\min_{s\ge j} V_s,
 \qquad B_j=\min_{s\ge j} A_s.
$$
The $V_j$ are also distinct and tend to infinity at both ends.
The sequences $I_j,B_j$ increase weakly, are constant far to
the left and tend to infinity on the right. They jump from
$j$ to $j+1$ exactly at their respective records.

Allowing $k\le n+M$ at every $n$, including zero, replaces
$s\ge j$ by $s\ge j-M$. Between consecutive records the later
one minimizes over the tail starting immediately after the
earlier one. Including the earlier one introduces a strictly
better competitor. At the very first record the minimum is
global. This proves the extra-return assertion for both tests.

## 4. Crossing an ordinary threshold

Let $E$ be an escaping component with a unit below $3X/2$.
If the least unit is at least $X$, take it as $y$. Otherwise
let $i$ be the last level with $V_i<X$. This is a value
record and the next one has value
$$
 y=I_{i+1},\qquad X\le y\le SV_i\le(3V_i+1)/2\le3X/2-1.
$$
Here integrality of $X$ matters. In both cases $y$ is a
permanent value winner in the required band. On its level
$j$ and all later ones every unit is at least $y$.

Write $E$ for a component. Use level minima $A_j$ relative
to the reference in each component and put
$$
 N_E(Y)=\#\{j:A_j\le Y\},\qquad e_E(Y)=\sum_{j:A_j\ge Y}1/A_j.
$$
Choosing one unit attaining $A_j$ per level per component
gives a set on which each shortcut iterate is injective.
Indeed a meeting after equal shortcut times continues to an
odd unit with the same additional time. The original time
labels then agree. The chosen labels are $K_j$, strictly
increasing by forwarding. Thus even within a component the
two original levels, and hence the selected starts, coincide.
Apply (1) to the ordinary representatives for the counts,
then sum over shells of completed heights. This gives
$$
 \sum_E N_E(Y)\ll\Phi(Y),\qquad
 \sum_E e_E(Y)\ll\Phi(Y)/Y.                                   \tag{2}
$$
This selection uses one representative even in a tie.

If $I_j\ge Y$, all units $w$ at levels $s\ge j$ and their
odd futures stay at least $Y$. Telescoping consecutive
ratios $S^t w/A(S^t w)$, which tend to one, gives
$$
 1-w/A(w)=\tfrac13\sum_{t\ge0}1/A(S^t w)\le e_E(Y)/3.
$$
Use $A(w)\le Cw$ to conclude
$$
 1\le A(w)/w\le1+O(e_E(Y)).
$$
In particular at a large multiplier record of scale $B=B_j$
all these units are at least $B/C$ and each winner lies in
$[B-O(\Phi(B)),B]$. At the value record $y$ constructed
above, a multiplier winner $w$ attaining $B_j$ has
$$
 X\le y\le w\le B_j\le A(y)\le y+O(y e_E(y)).
$$
This proves the band with slack for real $X$ by using
its ceiling once $X$ exceeds the least unit of $E$.

We count pairs $(E,X)$ missed by the multiplier test with
integer $X\in[Y,2Y]$ and a unit of $E$ below $3X/2$.
Each miss forces
$$
 1/2\le 3X/2-y\le A(y)-y\ll Y e_E(Y),\qquad Y\le y<3Y .
$$
Thus a fixed $y$ accounts for $O(Y e_E(Y))$ such integers,
including the rounding error. Only a bounded number of $y$
can occur per component. Apart from its first value record,
each has an incoming jump from a value below $X$ to
$y\ge3X/2-O(\Phi(Y))$, hence by a factor above $4/3$ for
large $Y$. The record values increase and range over a
factor of three. Summing over components gives $O(\Phi(Y))$
by (2), with bounded $Y$ absorbed by counting units.
Summing over dyadic scales after weighting by $Y^{-a}$
now converges.

At one integer $X$, set $U=X^{a/(1+a)}$. At most
$O(\Phi(X)/U)$ misses have $3X/2-y>U$, by (2).
The rest use distinct value winners $y$ in an interval of
length $U$. With the optional exponent use the translated
image estimate of Section 2, since we need only one start
per missed component. Elementarily, take $m=\lceil\log_2(2U)\rceil$
parities, which distinguish the starts in that interval.
A value winner stays at least at its start through all
shortcuts. This follows at odd sites by the restart
comparison and between them by the subsequent halvings.
Thus for $t\le m$,
$$
  1\le T^t y/y\le 2^{Z_t}(1+1/(3y))^t,
$$
so the parity word satisfies the lower boundary in Section 2
with a fixed $A$, since $y\ge X$. In either case the count
is $O(\Phi(U))$. Adding the two bounds proves the pointwise
estimate.

## 5. Taking the limits

The graph at fixed $X$ has finitely many vertices. Edges
are only added and passing vertices are only lost. Taking
connected classes on the full graph keeps a failed vertex
available as a link. The number of classes with a pass
therefore cannot increase. Eventually every pair from the
same component has met and all nonpermanent vertices have
failed. The limit counts the escaping components represented
by permanent winners in this band.

Section 4 gives $D^v(X)=N(3X/2)$ and counts exactly the
pairs missing from the multiplier limit. As the cutoff rises,
each escaping component is eventually counted by $N$ and
remains counted thereafter. This includes divergence to infinity
if there are infinitely many. No limits have been exchanged.

## 6. Density of records

Let $\beta=\theta-1$. At a multiplier record $j$,
$$
 B_j=A_j<B_{j+1}\le A_{j+1}\le 3B_j/2
$$
by forwarding a winner. Since $K_{j+1}\ge K_j+1$ and a rise
of two would make $A_{j+1}<A_j$, the rise is one. All winners
there advance by a gap of one to label maximizers. If the next
record is $d$ levels later then
$$
 0<\log_2(B_{j+1}/B_j)=\theta d-(K_{j+d}-K_j)
   =\{\theta d\}\le\beta .
$$
The braces denote fractional part. Write $P(n)$ for the number
of multiplier records in $[0,n)$ and $J(n)=\log_2(B_n/B_0)$.
For any integer $D\ge1$ put
$\eta_D=\min_{1\le d\le D}\{\theta d\}>0$. Summing the jumps gives
$$
 J(n)/\beta\le P(n)\le J(n)/\eta_D+n/(D+1)+1,
$$
since at most one outgoing gap runs beyond $n$. Thus $P(n)/n$
tends to zero along a subsequence exactly when $J(n)/n$ does,
by taking $D$ large after the subsequential bound.

Now $\Lambda\le\theta$ since $A_j\ge1$, and
$\liminf J(n)/n=\theta-\Lambda$. For the upper bound use
$B_n\le A_n$. For the lower bound use the eventual inequality
$\log_2 A_s\ge(\theta-\Lambda-\epsilon)s+\log_2 A(r)$ on
$s\ge n$ when $\theta-\Lambda>0$ and $\epsilon$ is small.
At equality monotonicity suffices.

## 7. How often record levels differ

For a level $i$ in either record set, with $Y=I_i$,
use $A_i\le A(I_i)$ by level minimality for a value record
and by tail minimality for a multiplier record. Section 4 gives
$$
 I_i\le A_i\le A(I_i)\le Y(1+O(e_E(Y))).                     \tag{3}
$$
For value records use $V_i=I_i$, and for multiplier records
use $A_i=B_i$. At every sufficiently high value record
$I_i$ itself attains $A_i$, since $A(I_i)/A_i$ is a power
of two between one and $1+o(1)$.

Let $i$ be in just one record set, $c>i$ the next record of
either kind, $b>i$ the first of the other kind. If $i$ is
value only then $A_b=B_i<A_i$. If $i$ is multiplier only
then $I_b=I_i$. In both cases $Y\le I_c\le I_b\le A(Y)$.
Apply (3) at $i,c$ to get
$$
 0<|\theta(c-i)-(K_c-K_i)|
      =|\log_2(A_c/A_i)|\ll e_E(Y).                           \tag{4}
$$

Put $\nu=91/20$, $\delta=\nu/(1+\nu)$. By
[[theory/g1_tower/L15339_rank_in_arbitrary_plateau_windows/_proof|L15339, Section 8]],
$|\theta d-h|\gg d^{-\nu}$ for integral $d\ge1,h$.
Consider any $n$ consecutive levels, for large $n$.
There are $O(\Phi(n))$ disagreements with $I_i<n$, by
(2) and (3). Fix $D>\nu/(1-a)$. Those with $I_i>n^D$
have $c-i>n$ by (2) and (4), so there is at most one.

In the middle range $n\le I_i\le n^D$ put
$t_i=\log_2 I_i-\log_2 A(r)$, where $r$ is the reference.
This list in order of index is nondecreasing with total variation
$O(\log n)$. At selected indices (3) gives
$$
 |\theta i-K_i-t_i|\ll e_E(n).
$$
Take $Q=\lfloor n^\delta\rfloor$. By pigeonholing and
reducing, there are coprime $u,b$ with $1\le b\le Q$,
$|b\theta-u|\le1/Q$. Thus $b\gg Q^{1/\nu}$.
In a block of $b$ consecutive levels the rotation differs
modulo one from a translated grid of spacing $1/b$ by at
most $1/b$. If the chosen $t_i$ vary by $w$ in that block
then at most $O(1+bw+b e_E(n))$ grid points qualify,
including when the arc wraps. Sum over the blocks, including
a final partial block, to obtain
$$
 O(n/b+1+b\log n+n e_E(n))
   =O(n^\delta\log n+\Phi(n))=O(\Phi(n)).
$$
Here $\delta=91/111<a$ in both versions. This proves the
uniform count and, by another dyadic summation, the weighted
bound. It transfers the density conclusion of Section 6
to the value records.

Finally suppose $A_j/j^{1+\nu}\to\infty$ towards the
right. For nonnegative levels the largest index with
$A_j\le Z$ is $o(Z^{1/(1+\nu)})$. The reciprocal tail
over these levels is $o(Y^{-\delta})$ by dyadic summation.
For a late disagreement, Section 4 and (3), (4) can use just
this tail. Then $c-i\gg Y^{1/(1+\nu)}$, yet $A_c\le2Y$
eventually and $c=o(Y^{1/(1+\nu)})$. This rules out late
disagreements. The value winner at every sufficiently late
common record also minimizes $A$ on its own level by the
power-of-two observation above. Thus the integer band
crossing supplies a multiplier winner too. The growth
condition holds in particular when $\Lambda<\theta$.
