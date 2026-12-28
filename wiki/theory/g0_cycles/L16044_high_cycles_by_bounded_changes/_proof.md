---
name: theory/g0_cycles/L16044_high_cycles_by_bounded_changes/_proof
desc: |
  Confine three controlled walks and extract simple cycles.
  Count correction words by folding each step into one octave.
  Round a rational cycle in blocks and fit each swap below
  the next larger cycle site.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g0_cycles/L16044_high_cycles_by_bounded_changes/_proof

***

For [L16044](_index.md), Sections 1–3 prove (a), Section 4
proves (b), and Sections 5–6 prove (c). The only logarithm
estimate is used in Section 4. The finite cover in Section 2
is supplied by the [evidence program](evidence/_index.md).

## 1. Walks and the increment one

At an odd site $x$ choose $c=1$ or $1+2b$. The next odd
site is $(3x+c)/2^a$ with $a=v_2(3x+c)$. A rise means
$a=1$. Every even string stays at least as high as its
final odd site.

It suffices to build an infinite walk in the asserted
finite band of odd sites, with infinitely many altered
moves from units. Choices during the walk may depend on
its history. Some such altered edge recurs. A shortest
path in the graph of traversed edges from its target back
to its source completes it to a simple odd cycle. Assign
only the choices of this cycle, using $T$ everywhere else.
A repeated intermediate even value would give the same
next odd site twice, which is impossible. Thus this
defines the required shortcut cycle.

For $b=1$ the choices are $1,3$. Exactly one is a rise,
ordinary at $3\bmod4$ and altered at $1\bmod4$. Start a
round at any odd site in $[Y,11Y)$ and rise until first
reaching $11Y$. This costs finite time and ends at $O(Y)$.

Force an ordinary move. At $3\bmod4$ use an ordinary rise.
At $1\bmod4$ with $16\mid x+3$, $3x+1$ has valuation three,
so take that ordinary move, ending above $Y$. Otherwise
rise to $3\bmod4$ and use an ordinary rise. At most two
preliminary rises suffice because an altered rise replaces
$x+3$ by $3(x+3)/2$ and the initial valuation was two
or three.

Now force an altered move. At $1\bmod4$ take the altered
rise. At $3\bmod4$ write $x+1=2^r d$ with $d$ odd and
$r\ge2$. Choose the least $i\ge0$ with $3^{i+1}d\ge Y$.
Then $i\le r-1$ since $3^r d>x$. Take $i$ ordinary rises,
each decreasing the valuation of $x+1$ by one, then the
altered move. The landing is $3^{i+1}d$. If $i>0$ this
is below $3Y$, and if $i=0$ it is at most $3(x+1)/4$.
The altered source is a unit since the last forced
ordinary move and all intervening rises were ordinary.
All block endpoints are $O(Y)$. During this block
$(3/2)^i\ll Y^{(\theta-1)/\theta}$ by minimality.

While the height is at least $11Y$, use the following
blocks until below that threshold.

* At $3\bmod4$ repeat the $r,d,i$ procedure. Its endpoint
  either contracts by a factor at most $3(x+1)/(4x)$ or
  is already below $3Y$.
* At $1\bmod4$ with ordinary gap at most five, take that
  move. The landing is above $Y$ since $33/32>1$, and
  the ratio is at most $(3x+1)/(4x)$.
* In the remaining case $64\mid3x+1$. The altered rise
  lands at $1\bmod32$. Take two ordinary moves of gap two,
  giving ratio $27/32+O(1/x)$ for the block. Both landings
  remain above $Y$.

For large $Y$ these contractions terminate the round. Repeating
proves the first height bound.

## 2. Increment two

Now the choices are $1,5$. Every odd image is a unit, with
the parity of the ordinary image. Call $x\equiv3\bmod4$
an anchor. At an anchor both moves are rises, and exactly
one lands at another anchor. Writing $r=v_2(x+1)$, use the
ordinary rise for $r\ge3$ and the altered rise for $r=2$.

For each anchor with $2\le r<12$ there is a path of at most
24 shortcut steps to an anchor, with $3^k<2^t$ for the
number $k$ of odd departures and the length $t$. Here is
the finite reduction. Begin with $3\bmod4$ and the state
$(3,0)$ recording the endpoint and count. At length $t$
use starting classes modulo $2^{t+2}$. To extend by one,
split each unresolved class in two. The upper child adds
$4\cdot3^k$ to each endpoint by the affine formula on the
chosen steps. Advance each state by all possible choices,
including compulsory halving at evens. All parities and
anchor tests apply throughout their classes since the
affine displacement at every earlier date is divisible
by four. Retire classes with an acceptable state and
omit $-1\bmod2^{12}$ once the modulus reaches $2^{12}$.
The program finds no unresolved class at length 24.
Since only finitely many words occur, their slopes below
one imply uniform contraction for large $x$. Every
intermediate value is at least $2^{-24}x$.

For $r\ge12$ write $x+1=2^r d$ with $d$ odd. Use $\ell$
ordinary anchor rises with $0\le\ell\le r-2$ and
$\ell\equiv r\bmod2$, then an altered rise. The landing is
$$
                  1+2^{r-\ell-1}3^{\ell+1}d.
$$
Follow by $(r-\ell-2)/2$ ordinary moves of gap two.
Each replaces $1+2^h v$ by $1+2^{h-2}3v$ for odd $v$
and odd $h\ge3$. Thus the final anchor is
$$
                  z=1+2\cdot3^{(r+\ell)/2}d.
$$
Choose the least admissible $\ell$ with $z\ge Y$.
At $\ell=r-2$ one has $z>x$, so this is possible.
At the minimum admissible $\ell$ of zero or one the ratio
$(z-1)/(x+1)$ is at most $3(3/4)^6<3/5$. For any larger
chosen $\ell$, minimality gives $z<3Y$. This is a uniform
contraction for $x\ge2^{25}Y$. The odd sites rise and then
decrease to $z$, so the floor holds. In the latter case
squaring the formula for $z-1$ gives
$$
            3^\ell\ll (Y/(x+1))^2(4/3)^r .
$$
For $x=O(Y)$ we have $r\le\log_2(x+1)$. Raising this
bound for $3^\ell$ to $(\theta-1)/\theta$ bounds the
factor $(3/2)^\ell$. Including the last altered rise
gives the asserted peak bound. For $\ell=0,1$ the
peak is directly $O(Y)$.

Start at a unit anchor in $[Y,2^{25}Y)$ and rise between
anchors to the first crossing of $2^{25}Y$. At $r<12$
take $r-2$ ordinary anchor rises and one altered anchor
rise. At $r\ge12$ use the large-valuation contraction,
which contains an altered rise. Return below the threshold
by the two kinds of contracting blocks above. Their initial
heights are $O(Y)$, since the crossing and the extra
bounded number of rises have this bound. All intermediate
sites from the finite cover stay above $Y$, and each
round includes a changed departure from a unit. Repeat
to obtain the cycle.

## 3. Increment three and the periods

Here $c=1,7$ and every odd image is $2\bmod3$. Exactly
one move rises. The other has gap $a\ge2$. If $a\le5$
the latter move contracts large $x$ by a factor at most
$4/5$. If $a\ge6$, first rise. The odd landing $z$ is
$3$ or $-3\bmod32$ according as the original highly
divisible numerator was $3x+1$ or $3x+7$. Respectively
$3z+7\equiv16$ or $3z+1\equiv-8\bmod32$. Thus the
nonrising move now has gap four or three, and the two
moves together give ratio at most $9/16+O(1/x)$.

From a unit in $[Y,11Y)$ rise to the first crossing
of $11Y$, below $17Y$ for large $Y$. If $a\ge6$ rise
once, so the nonrising gap at the new site is at most
five. Now force an altered move in either direction.
The possible two rises after the crossing stay below
$40Y$. While still at least $11Y$ use the contracting
blocks. A direct contraction has factor at least $3/32$
and a two-move block at least $9/32$, so all landings
stay above $Y$. Even intermediate rises stay below
$62Y$. Each round terminates and the altered sources
are units.

In all three cases the ordinary odd images have spacing
three, so increments one and two preserve strict order.
The parity and residue assertions follow by addition.
For a cycle with $q$ odd sites and shortcut period $p$,
multiplication around the lap gives
$$
 p\ln2-q\ln3=\sum_{x\ {\rm odd\ on\ cycle}}
                       \ln(1+c_x/(3x)).                         \tag{1}
$$
For the three walks the right side is positive and
$O(q/Y)$. Bounded $q$ is impossible as $Y\to\infty$,
since $\theta$ is irrational and the positive distance
to the next multiple of $\ln2$ has a positive minimum
over finitely many $q$.

## 4. Cost of confinement

Now take the setting of (b), with arbitrary positive odd
corrections on the cycle. Fix a word of $L$ corrections.
For a real site $x\in[m,2m)$ fold $3x+c$ back into that
interval by dividing by the unique appropriate power
of two. In the coordinate $w=\log_2(x/m)$ this is
$$
             w\longmapsto\{\log_2(3\cdot2^w+c/m)\}.
$$
Before taking fractional part the function is strictly
increasing with range of length below one. Thus every
step is injective and has at most one cut. A composition
of $L$ steps has at most $L$ cuts because each new one
has at most one preimage. With the half-open convention
the exponent words are constant on at most $L+1$ pieces,
including each left endpoint by right continuity. Actual
cycle steps realize exactly these foldings.

Given both words there is at most one starting cycle
site. In fact if $A$ is the exponent sum, subtracting
the affine endpoint equations shows that the difference
of two starts is divisible by $2^{A+1}$, since their
endpoints are odd. But $2^{A+1}>3^L>m$ by positive
corrections, the initial lower bound $m$, and the final
upper bound $2m$. At most $rL$ starting positions see
a change within $L$ steps. The rest have the ordinary
correction word and hence at most $L+1$ possible starts.
This proves $q\le(r+1)L+1$.

For the cap estimates only, apply
[[theory/g0_cycles/L14700_two_sided_log_bound/_index|L14700(a)]]
to $n=p$, $K=q$ in (1). Writing $\nu=79/19$ gives
$$
                    m\ll(q+rC)q^\nu .                           \tag{2}
$$
For $r=1$ the finite bound gives $m\ge3^{(q-3)/2}$,
so (2) yields the asserted lower bound on $C$, decreasing
the constant for bounded $q$.

If $C>q$, then $L\ll\ln C$ by (2), and the finite bound
gives $q/r\ll\ln C$. For $3\le C\le q$ one has
$L\ll\ln q$. Draw a starting site uniformly on the lap.
Given the length $L$ correction word at most $L+1$ sites
are possible. Its entropy in natural units is therefore
at least $\ln q-\ln(L+1)$. By subadditivity it is at
most $L$ times the entropy of one correction, since
every position has the same marginal. With $u=r/q$
and $H(u)=-u\ln u-(1-u)\ln(1-u)$ by continuity at the
endpoints, this proves
$$
           H(u)+u\ln C\ge\frac{\ln q-\ln(L+1)}L .
$$
Here specifying a change takes at most $\ln C$ additional
units of information. The right side is bounded below
by an absolute positive constant for all sufficiently
large $q$. Either $H(u)$ supplies at least half that
constant, forcing $u$ away from zero, or $u\ln C$ does.
As $C\ge3$, both give $u\ln C\gg1$. Bounded periods
are covered by decreasing the constant.

## 5. Rounding a balanced schedule

Fix $D,p,q,r$ as in (c), with $\Delta=p-q\theta$.
There are arbitrarily large such pairs: for the simple
continued fraction of the irrational $\theta$ the
convergent columns $(p,q),(p',q')$ have determinant
alternating between $1$ and $-1$ by the column
recurrence. Substituting the next complete quotient
$v>1$ gives $\theta=(vp+p')/(vq+q')$. Thus the errors
alternate with $|p-q\theta|<1/q$ and the denominators
grow without bound.

Set
$$
 a_i=\lfloor(i+1)p/q\rfloor-\lfloor ip/q\rfloor,\qquad
 B=2^{3D+1}3^{2D+1}.
$$
The $a_i$ are periodic of period $q$, in $\{1,2\}$ for
large $q$, and sum to $p$ in one lap. Solve
$2^{a_i}z_{i+1}=3z_i+1$ cyclically over the rationals.
Composition from each site gives a unique positive
solution with denominators dividing $2^p-3^q$, coprime
to $B$. Thus $s_i=z_i\bmod B$ are defined, odd, and
prime to three by the equations on both sides of a site.

Split one lap into $r$ successive nonempty blocks of
lengths $\lfloor q/r\rfloor$ and $\lceil q/r\rceil$.
On a block of length $\ell$ starting at $i$, let $A$
be its exponent sum and $(3^\ell y+P)/2^A$ the ordinary
composed formula. For each positive integer $y\equiv s_i$
modulo $B$, choose the unique $1\le e\le2^A$ with
$$
       3^\ell y+P+3^{\ell-1}Be
                       \equiv2^A s_{i+\ell}\pmod{2^A B}.
$$
Indeed the required difference is divisible by $B$
from the rational solution, and $3^{\ell-1}$ is odd.
Use correction $1+Be$ on the first step and one on
the others. Since $A<\ell\theta+2$, all corrections
are at most $1+4B3^{\lceil q/r\rceil}$.

The prescribed endpoint is integral in the required
class. Every intermediate numerator after composition
of a prefix is divisible by the corresponding power of
two: in the final numerator the remaining multiplier is
odd and the added suffix terms are divisible by that
power. All intermediate sites are positive. The classes
modulo $3^{2D+1}$ propagate from the start by dividing
by powers of two. Those modulo $2^{3D+1}$ propagate
from the endpoint by dividing by three. Thus each
site has the required class, and its odd successor
certifies the exact gap.

As $y$ increases by $B$, the new $e$ is the old $e-3$
reduced into $[1,2^A]$. The increase in the endpoint is
therefore nonnegative. The return over all blocks is
nondecreasing on the initial progression and takes it
into itself. It is $3^q2^{-p}y+O_{p,q,B}(1)$, with
slope below one in the leading term. Iteration from the
least positive member is nondecreasing and bounded, so
stabilizes. This gives a closed list of odd integers
$y_i$ with the prescribed corrections $c_i$.

## 6. Separating all the partners

Put $\delta_i=\log_2(1+c_i/(3y_i))>0$. By (1) the sum
over the closed list is $\Delta<1/q$. For any $0<l<q$
and the cyclic exponent sum $A$ over the next $l$ steps,
$$
 \log_2(y_{i+l}/y_i)
  = lp/q-A-l\Delta/q+\sum_{k=0}^{l-1}\delta_{i+k}.              \tag{3}
$$
By the floor schedule and coprimality, $lp/q-A$ is a
nonzero multiple of $1/q$ with magnitude at most $1-1/q$.
The remaining terms together have magnitude below $1/q$.
Thus the sites are distinct, of spread below two, and
$m=\min y_i\gg q/\Delta>q^2$ up to an absolute factor,
since each $\delta_i\ge 1/((6m+1)\ln2)$.

At an altered site define
$$
         d_i=(c_i-1)/3,\qquad v_i=y_i+d_i .
$$
This is an odd partner with $T(v_i)=(3y_i+c_i)/2$.
If $y_{i+l}>y_i$, (3) has $lp/q-A\ge1/q$, so
$$
 \log_2(y_{i+l}/y_i)>\delta_i>\log_2(v_i/y_i).
$$
Each partner therefore fits strictly above its own site
and below every larger cycle site, including when $r$
varies with $q$. All pairs are disjoint. Exchange their
outputs. This realizes the list and its least periods
because every odd site is distinct. Also $v_i/y_i<2^\Delta$
is below $3/2$ for large $q$, so even $W(v_i)=T(y_i)>v_i$.

Every $d_i$ is divisible by $2^{3D+1}3^{2D}$.
The output displacement $3d_i/2$ is divisible by
$2^{3D}3^{2D}$. From the same start, at most one factor
of two in the congruence is lost at each step, since
parities still agree. This proves the forward assertion
through $2D$.

Let $P$ denote the permutation of the pairs. The even
parent of $z$ is $2z$. An odd parent exists just at
$z\equiv2\bmod3$ and is $(2z-1)/3$ for $T$ and that
value permuted by $P$ for $W$. At odd roots an inverse
odd edge of gap $g\ge1$ has the corresponding formula
$(2^g z-1)/3$ when integral, again followed by $P$ for
$W$. These formulas are positive and give odd parents
whenever integral. Starting with identical roots, matched
vertices at depth $j\le D$ agree modulo $2^{3D}3^{2D-j}$
by induction. The tests for the next edge therefore
agree, and each specified edge has multiplicity one
when present.

From each altered cycle site the next $D$ odd sites occur
within $2D$ shortcuts for $W$. The same holds for both
maps from either site of the pair by the forward argument,
which also works for starts differing by $d_i$. Each site
reached through that duration is at least $m/2^{2D}$,
since no step falls below half its input. Thus no inverse
path of at most $D$ odd edges at a lower root uses any
change in either map. Its integer labels agree throughout.
