---
name: theory/models_computation/tao_power_rate/L16108_odd_tree_capacities/_proof
desc: |
  Build flows from strict arrivals. Charge gains at separated
  scales to bound arbitrary flows and control long jumps
  separately. Construct caps separating the tests.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16108_odd_tree_capacities/_proof

***

We prove [[theory/models_computation/tao_power_rate/L16108_odd_tree_capacities/_index|L16108]]. Use binary logs except for
$\ln$. Write $\theta=\log 3$, $\gamma=1-\theta/2$,
$b(x)=1+\lfloor\log x\rfloor$, $a_j=2^{-j}H(j)$,
$D_n=\sum_{j=1}^n1/H(j)$. A unit means $3\nmid x$.
The height stop has bounded depth by distinctness below the
threshold. Integrate flows as measures on paths by the ratios
of child to parent mass, with total the root mass. For
$Kh\ge h\ge0$ send $h(1)$ and split at each site under the
bounds $h(x)/x$ on children. Their sum suffices, even allowing
an infinite sum since then finitely many children suffice.
Conversely multiplying an infinite flow by the label gives
equality.

## 1. Strict paths

Put $\rho=1/128$. An arrival at $z$ in $l$ shortcut steps
is strict when $T^i x>2^{\rho(l-i)}z$ for $0\le i<l$.
Strict arrivals concatenate. By [[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814 (1)]],
for odd unit $z$ the number of odd units in $\lbrack X,2X)$
arriving strictly at $z$ is $\gg X/z$ uniformly as
$X/z\to\infty$, by differencing in a unit class modulo six.
The count of all odd strict starts through $2X$ is $O(X/z)$
uniformly. For bounded $2X/z\ge1$ use $l\le128\log(2X/z)$
and at most two parents per step. For a nonunit only the
empty odd arrival occurs. The upper bound holds for all
starts by summing over initial powers of two.

Give mass $1/X$ to each odd unit in $\lbrack X,2X)$ arriving
strictly at one. Write $q_X(y)$ for their total mass through
an odd $y$ on the way to one, including endpoints. For some
$c>0$, every $t\ge1$, and every bit length $b$,
$$
 \sum_{b(y)=b,\ yq_X(y)>t} q_X(y)\ll 1/t+2^{-cb}.               \tag{1}
$$
We justify using the pre-minimum bounds of
[[theory/models_computation/tao_power_rate/L14315_ancestry_of_heavily_visited_integers/_proof|L14315, proof (5)–(8) and (12)–(17)]]
for these finite samples. At large $y$ the visit is strictly
before the first global tilted minimum, which is one. The
start $x=y$ itself contributes at most $2/y$. Otherwise
take the last odd departure before entry, $k$ steps before
$y$. Let $w$ be the first tilted minimum through that
departure, $j$ steps before it. Then $w$ is an odd unit
because halving lowers the tilted value and odd sites here
are units. It satisfies L14315 (6), and the strict prefix
to $w$ costs $O(1/w)$. For $J=\lfloor\epsilon b\rfloor$
with sufficiently small fixed $\epsilon>0$, L14315 (7)
and its summation bound the terms $j+k>J$ by $O(2^{-cb})$
in total on the octave. On shorter terms drop the final
forward test, retaining the weak minimum tests. The resulting
upper bound is a constant times $F_J(y)$ of that proof,
since its coefficients $2b_w$ are bounded below on units.
Its (13) gives $yF_J(y)\ll G_J(y)$ on **all** these sites.
The function $G_J$ uses at most $129J+1$ trits and is
bounded Haar almost everywhere by a constant times the
stationary density $R$ by (12)–(17). The period is below
$2^{b-1}$. By [[theory/models_computation/tao_power_rate/L13779_sharp_ternary_density_tails_and_collision_growth/_index|L13779 (a)]] the Haar tail of
$R$ is $O(t^{-2})$. Counting residues and integrating the
tail bounds the reciprocal sum of $G_J$ above threshold $t$
by $O(1/t)$. Add the long part by
$(u+v)\mathbf1_{u+v>t}\le2u\mathbf1_{u>t/2}+2v$.
This proves (1), enlarging constants for bounded $b$.

## 2. Lower bounds at both stops

Take $X=2^{4n}$, so the paths of Section 1 have total mass
$\gg1$. Their shortcut lengths are at least $4n$ and at
most $128(4n+1)$. Except for exponentially little mass at
least $n$ of the first $3n$ departures are odd by parity
coding. Indeed each parity word of length $l$ specifies one
class modulo $2^l$ since lifting a prefix of length $i$ by
$2^i$ changes its output by an odd integer. Reverse the
paths and stop either at depth $n$ or at the first odd site
at least $2^n$. All bit lengths are $O(n)$ since $Tx\le2x$.

For height capacities discard paths hitting a site with
$yq_X(y)>A D_n H(b(y))$ through the stop. Above a fixed
large bit length $b_0$, (1) bounds the discarded mass by
$$
          O(2^{-c b_0}+D_{C n}/(A D_n))\ll 2^{-c b_0}+1/A
$$
for a fixed integer $C$, using monotonicity. Choose $b_0$
and then $A$ large, covering also the finitely many smaller
sites. Scaling the remainder by $1/(A D_n)$ gives both
lower bounds.

For depth caps first delete paths visiting sites at large
bit length $b$ with depth $j\le b/64$. A list of $j$ gaps
of total $G$ to one has $G\le b+2j$ by $3x+1\le4x$. Each
list gives at most one site, so their number is bounded by
$\sum_{j\le b/64}\binom{b+2\lfloor b/64\rfloor}{j}\le 2^{b/3}$
for large $b$, by $\binom{m}{j}\le(em/j)^j$.
Splitting at $yq_X(y)=2^{b/3}$ in (1) makes the loss
exponentially small in $b$. On remaining large sites
$H(j)\ge H(\max(1,\lfloor b/64\rfloor))$. The same deletion
and scaling work since the corresponding reciprocal sum
for $b\le C n$ is $O(D_n)$. Small sites are covered by
increasing $A$. These lower bounds need no growth
hypothesis. At bounded $n$ a single sufficiently long jump
or a finite path of unit children gives positive mass.

When $D_\infty<\infty$ apply the depth-$n$ construction to
$\min(H(j),j^2)$ as a function of the chosen index.
The new reciprocal sum is finite. By a diagonal subsequence
the masses converge at every vertex with positive mass
remaining at one. At each site the child caps sum finitely.
There is at most one child of each bit length by the gap
formula, and the cap numerator is polynomial in that length
or fixed at that depth. Dominated convergence preserves
conservation, giving an infinite flow.

## 3. Large gains and separated ranges

For a parity word let $S_j=\theta J_j-j$ with $J_j$ ones
before date $j$. The affine formula, summing the odd additions,
gives $2^{S_j}x\le T^j x\le 2^{S_j}(x+2^j)$.
On fair bits, $2^{S_j}$ is a mean-one martingale. Hence a
prefix gain at least $A\ge2$ has probability at most $1/A$.
The probability of **no consecutive subword** with gain
at least $A$ in $l$ bits is at most
$$
                     e^{-c l/A}+O(e^{-c l}).                    \tag{2}
$$
Indeed the first drop to at most $1/2$ has exponential tail
by negative drift of $S_j$ and the binomial bound. Stop
also at $A$. The stopped mean is one by bounded convergence,
and overshoot is at most $3A/2$, so the chance of upper
exit is at least $1/(3A)$. Restart at each lower exit,
even if the upper exit occurred first. A sufficiently small
constant times $l$ independent excursions fit except with
exponentially small probability by the exponential moment.
Use their unconditional joint failure bound and add the
exception, adjusting constants for small $l$.

Let $P_f(d)$ be the uniform integer average on
$\lbrack 2^d,2^{d+1})$, allowing real $d\ge0$. For $N\le d\le4N$
the first $k=\lfloor\epsilon N\rfloor$ parities differ from
fair bits by $O(2^{k-d})$ in sum distance, by residue counting.
Take $f$ the indicator of ever visiting or of avoiding a set
of log heights below $N/3$, with arbitrary target sites in
that range. Conditional on any prefix of length $k$ its mean is
$$
                 P_f(d+S_k)+O(N^{-24}).                         \tag{3}
$$
Indeed the image is uniform in one class modulo $3^{J_k}$
in the affine image interval. Deleting its translation of at
most $3^{J_k}$ costs $O(2^{k-d})$. For another $\lfloor N/8\rfloor$
steps no target can be reached, so the test depends only on
the endpoint at that delay. Apply [[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897 (1)]]
to the whole untranslated interval of length $2^{d+S_k}+O(1)$
with step one, exponent 25, and delay at least $1/50$ of its
binary log. Choose $\epsilon$ small enough that $3^k$ is
below the allowed power of this length. This proves (3).
The same proof for a single bit allows any sufficiently
small fixed positive fraction of $d$ as delay if the targets
remain below the guaranteed height through that delay.

Use increasing scales $N_i$, powers of eight, marking odd $z$
at $N_i\le\log z<2N_i$ with a prefix gain at least $A_i\ge2$
in at most $\lfloor\epsilon N_i\rfloor$ bits. Let $f_i$
indicate avoidance of all marks through scale $i$ on the
entire orbit. Put $f_0=1$, $\delta_0=\epsilon\gamma/16$,
$\lambda_i=N_i/A_i$, and
$$
 P_i=\sup_{d\ge(2+\delta_0)N_i-1}P_{f_i}(d),\qquad P_0=1.
$$
For some absolute $c_0>0$ and $N=N_i$ large,
$$
             P_i\le e^{-c_0\lambda_i}P_{i-1}+O(N^{-22}).        \tag{4}
$$
First take $(2+\delta_0)N-1\le d\le(2+\delta_0)N$.
True log heights lie in $[d+S_j,d+S_j+2]$ through $k$
steps. Except with exponentially small probability, the
second half lies between $N$ and $2N$ by binomial concentration.
Any successful subword there forces a mark by dropping
initial even steps. Thus there is a necessary prefix test of
probability bounded by (2) plus exponential error. Apply (3)
to $f_{i-1}$ since earlier marks lie below $N/3$ and the
new log height parameter exceeds the preceding restart
threshold. This proves the boundary estimate.

Above the boundary use the one-bit version with delay
$\lfloor\delta_0 d/10\rfloor$ to give
$$
 P_{f_i}(d)=\tfrac12(P_{f_i}(d-1)+P_{f_i}(d+\theta-1))
                    +O_{\delta_0}(d^{-24}).
$$
Iterate the fair walk down to first passage at or below
$(2+\delta_0)N$. It lands in the boundary interval almost
surely by negative drift and the bound one on downward
steps. Expected visits to any unit interval are uniformly
bounded, since after first entry a return at lag $j$
requires $S_j\ge-1$, exponentially unlikely for large $j$.
Truncate the iteration, then pass to the limit for bounded
tests. Total error is $O(N^{-23})$, proving (4).

Charge paths with marks at their lowest indexed marked scale
along the path from a crossing back to one. A witness $z$
at scale $N_i=N$ then has $f_{i-1}(z)=1$.
At first threshold passage the last departure is odd,
from some $v\ge(2/3)A_i z$, with $b(v)\le4N$.
It is on the path since one cannot be reached this early.
Paths through this witness have mass at most
$3H(4N)/(2 A_i z)$. On each whole octave in the range,
the fraction of possible witnesses is at most
$A_i^{-1}(P_{i-1}+O(N^{-24}))$ by the prefix bound and (3).
Summing over witnesses, possibly overcounting paths, gives
$$
       O\left(\frac{H(4N)}N \lambda_i^2
                    (P_{i-1}+N^{-24})\right).                  \tag{5}
$$

## 4. A terminal crossing

At a final scale $N$ stop at the first odd $x\ge2^{3N}$ in
the inverse direction. Put $\delta=\epsilon/1000$, and
charge overshoots $\log x>(3+\delta)N$ separately. Suppose
we still require avoidance of the earlier marks, or more
generally a visit or avoidance test as in (3) that holds
from every witness used below and from the crossing.
Let $P$ bound that test's mean on every fresh octave in (3)
used here. The remaining mass costs at most
$$
                   C H(4N)(P+N^{-22})/N .                      \tag{6}
$$

To see this, place consecutive intervals with integer endpoints
in $\lbrack (3-2\delta)N,(3-\delta)N)$, in increasing order of log
height, of widths $w_i=w_*2^{J-i}$, $1\le i\le J$, starting
at the first available integer with $J$ maximal. Thus
$2^J\asymp N$. At odd sites in interval $i$ test for prefix
gain $L_i=a_* w_i\ge2$ within $w_i$ steps. Choose $a_*>0$
small then the integer $w_*$ large enough that (2) in
$\lfloor w_i/8\rfloor$ bits at $L_i$ is at most $p=1/16$.

From an octave in interval $i$, a witness there with none
in lower intervals requires a prefix test of fair probability
at most
$$
                     L_i^{-1}p^{i-1}+O(e^{-cN}).
$$
First test for the gain, costing at most $1/L_i$. After its
first passage the fair log walk $d+S_j$ is still above
all lower midpoints. Run it to or below the midpoint of
each lower interval in descending order, reading
$\lfloor w_r/8\rfloor$ bits from each such passage at
interval $r$. The walk lands within one of the midpoint
and moves by at most one per bit. Thus the tested bits fit
before the next passage and the corresponding true sites
stay in interval $r$ by the affine bound through date $k$.
Any successful subword yields an odd witness there.
On an infinite fair sequence the failure probabilities
are at most $p$ conditional on each passage by independence.
All these tests finish by $k$ except at exponential cost:
even from a starting octave as high as $(3+\delta)N$ the
walk at date $k$ is below $(3-3\delta)N$ except with
exponentially small probability by concentration. This
terminal distance forces every required block to fit.
All gain witnesses occur before reaching one. From the
crossing with no witness anywhere, the same argument
without the initial gain gives $p^J+O(e^{-cN})$.

Applying (3) multiplies these bounds by at most $P+O(N^{-24})$.
Charging witnesses at their lowest interval as in (5), and
paths with no witness at the crossing, gives the factor
$O(H(4N)(P+N^{-24}))$ times
$$
        \sum_{i\le J} w_i L_i^{-2}p^{i-1}+Np^J+O(Ne^{-cN})
                      \ll 1/N ,
$$
since $w_1\asymp N$ and $2p<1$. This proves (6). The argument
also works for a shortcut crossing with capacities on both
parities. The crossing is then even, no overshoot charge
is needed, and the all-bit count bounds the even subset.

## 5. Height caps

Assume for some $\eta>0$
$$
              \sum_{j\ge b}a_j\ll_H a_b^\eta.                  \tag{7}
$$
Fix an integer $A\ge8$ with $\eta A>5$. Write $D=D_n$.
For bounded $D$ the root suffices. For large $D$ use the
powers $N_i$ of eight in $[D^{1/3},c_*n]$, where
$0<c_*<1/A$ will be fixed small. Keep those with
$$
       d_i=N_i/H(A N_i)\ge 1/N_i,\qquad H(A N_i)\le n .
$$
Then $S=\sum_i d_i\asymp D$. Before exclusions cover the
sum for $D$ from $AN_i$ to the next $AN_{i+1}$ by monotonicity,
with bounded ratio also for the final interval to $n$.
The omitted initial indices cost $O_A(D^{1/3})$. For the
reverse comparison use the disjoint intervals
$(AN_i-N_i,AN_i\rbrack$. The exclusions cost at most
$\sum_i(1/N_i+N_i/n)=O(1)$ over all original powers.

Write $S_i=\sum_{j\ge i}d_j$ on the retained list and stop
at the first $I$ with $2d_I\ge S_I$. For $i<I$ choose
$$
       \lambda_i=(2/c_0)\ln(S_i/S_{i+1}),\qquad
                     A_i=N_i/\lambda_i .
$$
Thus $\lambda_i\ll d_i/S_i\ll1$ and $A_i\ge2$.
Equation (4) gives $P_{i-1}\ll(S_i/S)^2$ for $i\le I$.
Indeed its multiplier is $(S_{i+1}/S_i)^2$ and
$S_{i+1}\ge S_i/2\ge1/(2N_i)$ for $i<I$ with
$S\le D\le N_i^3$, so normalized errors are summable.
By (5) each such scale costs $O(d_i/S^2)$ using
$H(4N_i)\le N_i/d_i$.

At $N=N_I$ apply (6) with $P=P_{I-1}$ to remaining paths.
The fresh octaves exceed the required restart height.
This costs $O(S_I^2/(d_I S^2))\ll1/D$. For crossings
with $\log x>(3+\delta)N$ the parent $Ux<2^{3N}$
gives at most one child per bit length. Use
$H(AN)\le N^2$ through $AN$ and (7) beyond. The overshoot
cost is
$$
       O_H\left(N^2 2^{-\delta N}+N^{2\eta}2^{3N-\eta AN}\right)
                        \ll_H 1/D .                             \tag{8}
$$
This proves the upper bound for paths ever reaching this
crossing, including the flow to first height $2^n$.
For later use the same scale argument works on any finite
list with $d_i\ge1/N_i$, $S\le N_i^3$, and $S$ large,
giving $O(1/S)$ plus the actual overshoot cost.

For depth-$n$ paths staying below the crossing, partition
the forward path from the terminal site $x$ into blocks.
At odd $y>1$ take $l=\lfloor\log y\rfloor$ shortcut steps
and strip remaining twos. No hit of one is skipped since
$y>2^l$. Each block uses at most $l$ odd departures.
Call the site bad for bounded $l$ or $J_l>p l$, with
$1/2<p<1/\theta$. At other sites log height falls by at
least $c_1 l$ by the affine bound for some $c_1>0$.
Even in a bad block the rise is at most $l$. Thus
$$
 c_1 n\le\log x+(1+c_1)\sum_{y\ {\rm bad\ on\ path}}\lfloor\log y\rfloor .
                                                                    \tag{9}
$$
The fraction of bad sites in an octave of index $l$ is
$O(2^{-\beta l})$, $\beta=1-H_2(p)>0$, by the fair
binomial bound. Choose $3c_*<c_1/2$. Then the sum in
(9) is $\gg n$ on these paths. Its integral is at most
$$
 C\sum_{b\le3N}bH(b)2^{-\beta b}\ll n/D .
$$
For $b\le D/2$ use $D\le b+n/H(b)$, giving $H(b)\le2n/D$.
For larger $b$ use $H(b)\le n$ by selection and exponential
decay. This proves the other upper bound.

Condition (7) holds if $H(b)\ll2^{qb}$ for fixed $q<1$
since $a_b\ge2^{-b}$. It also holds when $H(b+1)\le2H(b)$
and the tail on the left of (7) is $O(b^{-\sigma})$ for
some $\sigma>0$. Indeed $a_j$ is then nonincreasing. Split
at $m=\lceil a_b^{-1/(1+\sigma)}\rceil$. Terms before $m$
cost at most $m a_b$, the rest $O(m^{-\sigma})$, giving
$\eta=\sigma/(1+\sigma)$.

## 6. Depth caps

Assume $H(j)\ll j^{1+\xi}$ for $0\le\xi<1/H_2(1/\theta)-1$.
Choose $p$ in (9) so that $\beta/(1-\beta)>\xi$, then
$\xi/\beta<a<1/(1-\beta)$. Fix an integer $C>2/c_1$.
For any dyadic $R$ the mass of paths to depth $m$ failing
$j(y)\le C b(y)$ somewhere at depths $R\le j(y)\le m$
is bounded both by
$$
                  O_H(R^{-\zeta}),\qquad
                  O(H(m) R^{-1-\lambda})                       \tag{10}
$$
for some $\zeta>0$ and any fixed $0<\lambda<a\beta$.
Indeed a failure in $\lbrack R,2R)$ requires $\gg R$ bad log
height up to that point by (9). The distinct bad sites
with $l\le a\log R$ contribute at most
$O(R^{a(1-\beta)}\log R)=o(R)$ per path by the bad-site
count. Integrating on larger octaves costs
$O(H(\min(m,2R))R^{-a\beta}\log R)$ by summing the bad
fraction times $l$ and the cap numerator. Divide by $R$,
using either $H(2R)\ll R^{1+\xi}$ or $H(m)$, and sum
dyadic ranges upwards to obtain (10).

For large $D=D_n$ use exponents $s_0=1/2$,
$s_{i+1}=(1+\lambda)s_i$ through the first $s_k\ge1/\zeta$.
One interval $(D^{s_i},D^{s_{i+1}}\rbrack$ or $(D^{s_k},\infty)$
contributes $\ge cD$ to $D_n$, since initial indices cost
$O(\sqrt D)$. Call its ends $L,U$. For finite $U$ take
the last index $m\le n$ in it with $H(m)\le 2U/(cD)$.
Indices failing this test cost at most $cD/2$. Otherwise
take $m=n$. In both cases $D_m-D_{\lfloor L\rfloor}\gg D$.
Truncate the flow at $m$ and choose a dyadic $R$ in
$[L/(8C),L/(4C)]$. Equation (10) costs $O_H(1/D)$,
using $U=L^{1+\lambda}$ when finite.

All surviving paths reach log height $m/C-1$ and obey
height caps $H_R(b)=H(\max(R,Cb))$. Their reciprocal sum
through $\lfloor m/(2C)\rfloor$ is $\gg D$. Indeed sum
first through $\lfloor m/C\rfloor$ by grouping indices
above $L$ in blocks of $C$, using each left multiple of
$C$ to cover the block. Halving this range loses at most
a constant by monotonicity. Apply Section 5's crossing
bound to $H_R$ uniformly. Its only dependence on growth
is the overshoot at the retained terminal scale $N$.
There $H_R(AN)\le N^2$, and for $b\ge AN$ one has
$H_R(b)\ll_H N^2+b^{1+\xi}$ by monotonicity and the
definition. Thus the parent count directly makes (8)
exponentially small. This proves the depth upper bound.
Together with Section 2, sending $n\to\infty$ proves both
tests for infinite flows.

## 7. A general stage for irregular caps

We next construct examples with $D_\infty=\infty$ and
positive infinite flow. At a stage an entrance site $y$
is an odd unit strictly arriving at one, carrying prescribed
mass $\mu\le1$. Fix a large integer $M>20+10/c$ for the
exponent in (1). Suppose for parameters $u,P,B,N$ that
$$
 \begin{gathered}
 u\le b(y)\le2u,\qquad
 Mu<P<B/2,\qquad130B<N,\\
 H(b)2^{-b}\ge\mu\quad(u\le b\le Mu),\qquad
 H(b)\ge2^{b/2}\quad(Mu\le b\le P),\\
 H(b)=V\quad(P\le b<N),\qquad B/V\le2^{-10u}.
 \end{gathered}                                                 \tag{11}
$$
The constants below are uniform for large $u$.
Take all odd unit strict arrivals at $y$ from
$\lbrack X,2X)$ with $X=2^B$, giving each mass $1/X$. Their
total is at least $c_0/y$ for an absolute $c_0>0$
by Section 1. They belong to the paths counted by $q_X$
by concatenation. In reverse stop each at the first odd
$x\ge2^B$. Through that crossing the sites are units
strictly arriving at one, of bit lengths at least $u$
and below $N$, since the duration is at most $128(B+1)$
and heights grow by at most two per shortcut step.

Delete every path meeting a site $z$ in this segment at
bit length $b\ge Mu$ with $zq_X(z)>H(b)/(C y)$, where
$C=2/c_0$. These thresholds exceed one. By (1) the
discarded mass is
$$
 \ll y\sum_{b\ge Mu}2^{-b/2}+y\,130B/V+2^{-cMu}=o(1/y).
$$
The first sum bounds the part through $P$, the second
term the later plateau. Normalize the remainder to mass
$\mu$ by a factor at most $Cy$. The tested sites respect
their capacities, and the earlier ones do so just by (11).
Merge paths with the same crossing. The resulting sites
are incomparable and each carries at most $V2^{-B}$.

A jump from any such site $x$ to $(2^g x-1)/3$ with
$2^g x=4\bmod9$ and $g\ge4$ gives a unit child and a
strict forward arrival. The child is at least $2^{g-2}x$
and the intermediate shortcut sites are doublings of $x$
in reverse. The congruence holds every six exponents.
Thus at any bit length $l$ sufficiently far above $b(x)$
we have a child with bit length in $[l,l+7]$ and
$\gg l$ children in $[l,2l]$ when $b(x)=o(l)$.
This also supplies initial jumps from one. Incomparable
sites have disjoint descendant trees.

## 8. Caps under an arbitrary envelope of exponent one

Let $E(b)\ge1$ with $\liminf(\log E(b))/b\ge1$. Put
$$
 F(b)=\inf_{j\ge b}\min(E(j),2^{j-\sqrt j}),\quad
 d(n)=8+\left\lceil\max_{1\le b\le Mn}(b-\log F(b))\right\rceil,
 \quad B(n)=4\lceil d(n)+\log(2n)\rceil .
$$
Then $F$ is nondecreasing, $1\le F\le E$, and $\log F(b)\sim b$
by bounding each term below by $2^{(1-\epsilon)j}$ eventually
for any $\epsilon>0$. Hence $d(n),B(n)=o(n)$ and
$d(n)\ge\sqrt n$.

Start with $N_1$ large. Given $N_i$, take $P_i>2MN_i$
so large that $N_{i+1}=\lfloor F(P_i)\rfloor$ and
$B=B(N_{i+1})$ satisfy
$$
          2P_i<B,\qquad130B<N_{i+1},\qquad
                    B/F(P_i)\le2^{-10 N_i}.
$$
This is possible since $F(P_i)$ grows exponentially and
$B(n)/n\to0$. Set $H=1$ before $N_1$ and
$H(b)=F(\min(b,P_i))$ on $\lbrack N_i,N_{i+1})$.
It is nondecreasing and the plateau from $P_i$ contributes
$1-o(1)$ to $D_\infty$ at each stage.

Use (11) with $u=N_i$, $P=P_i$, $V=F(P_i)$,
$N=N_{i+1}$, and $\mu\le 2^{-d(N_i)}$.
All conditions follow from the definitions and
$F(b)\ge2^{b/2}$ eventually. Take a single initial jump
with mass $2^{-d(N_1)}$. At each crossing the mass is
at most $F(P_i)2^{-B}\le2^{-d(N_{i+1})}$, enough to
use one jump into bit lengths $N_{i+1}$ through $N_{i+1}+7$
for the next stage. The resulting positive flow respects
$H(b)\le\min(E(b),2^{b-\sqrt b})$.

## 9. Nonincreasing normalized capacities

Now fix any real $\psi(t)=o(t)$ on $t\ge0$. Define
$$
 p(k)=\left\lceil\sqrt k+\max_{1\le b\le2^k}
                         \max(0,\psi(\log b))\right\rceil,
 \qquad
 F(b)=\inf_{j\ge b}\max\left(1,
              \frac{2^j}{j\,2^{p(\lceil\log j\rceil)}}\right)
$$
for integral indices $k\ge0$, $b,j\ge1$. Thus $p$ is
nondecreasing and $o(k)$. Shifting the infimum by one
shows $F(b)\le F(b+1)\le2F(b)$. Also
$\sum_b 2^{-b}F(b)<\infty$ by dyadic grouping and
$p(k)\ge\sqrt k$. For large $b$ we have
$$
 F(b)\ge2^{b/2},\qquad 2^{-b}F(b)\ge
           (2b)^{-1}2^{-p(\lceil\log b\rceil+1)}.
$$
For the latter use the formula through $j=2b$ and the
first bound beyond it.

Take
$$
 d(n)=\lceil2p(n+2)+10\log(2n)+2\log M+20\rceil,\quad
 J(n)=2^{n-d(n)},\qquad B(n)=4d(n).
$$
Then $d(n)=o(n)$, $d(n)\ge\sqrt n$. For $n$ large,
$$
         2^{-b}F(b)\ge2n\,2^{-n}\qquad(n\le b\le2M J(n)).       \tag{12}
$$
Indeed at $2M J(n)$ use the second bound with
$p(n+2)$, and use monotonicity of $2^{-b}F(b)$.

Start with $H=1$ before a large $N_1$. Write $J_i=J(N_i)$,
$V_i=H(N_i-1)$, $a_i^*=V_i2^{-N_i}$. Inductively
$1\le V_i\le2N_i$. Choose $P_i>4MJ_i$ with
$2^{-P_i}F(P_i)\le a_i^*$ so large that for
$N_{i+1}=\lfloor F(P_i)\rfloor$, $B=B(N_{i+1})$,
$$
        2P_i<B,\qquad130B<N_{i+1},\qquad B/F(P_i)\le2^{-10J_i}.
$$
This is possible as in Section 8. Use
$$
 H(b)=\begin{cases}
     \min(a_i^*2^b,F(b)),&N_i\le b\le P_i,\\
     F(P_i),&P_i<b<N_{i+1}.
 \end{cases}
$$
The entrance value equals $V_i$ by (12) and
$V_{i+1}=F(P_i)\le2N_{i+1}$. Thus $H\le F$,
$H(b)\le H(b+1)\le2H(b)$ and $D_\infty=\infty$ by
the plateaux.

Use (11) with $u=J_i$, $P=P_i$, $V=F(P_i)$,
$N=N_{i+1}$, and $\mu\le a_i^*$. The first size bound
follows from (12), and both terms defining $H$ exceed
$2^{b/2}$ from $MJ_i$ through $P_i$. Jump initially
from one with mass $a_1^*$. At the crossing split equally
among the $\gg J_{i+1}$ unit children with bit lengths
from $J_{i+1}$ to $2J_{i+1}$, using Section 7.
Each receives at most
$$
       O(F(P_i)2^{-B}/J_{i+1})
               =O(a_{i+1}^*2^{-3d(N_{i+1})})\le a_{i+1}^* .
$$
This supplies the next stage. The bound
$H(b)\ll_\psi 2^b/(b\,2^{\psi(\log b)})$ follows by
taking $j=b$ in the definition of $F$.

## 10. An elementary splitting construction

There is a version with no arrival or ternary density input.
Fix $s=3/10$ and $0<\sigma<s$. At an odd unit $y\ge5$ keep
the children $x=(2^g y-1)/3$ for $2\le g\le13$ with
$2^g y\bmod9$ equal to four or seven. Each is a unit and
$5y/4\le x<2^{12}y$. In each run of six exponents exactly
two of the three of the allowed parity work. Thus there
are four choices with ordered gaps at most $5,7,11,13$.
Split in proportions $49,32,14,9$. Each fraction is less
than $(3/2^g)^s\le(y/x)^s$, since for the respective
numerators $a$ and upper gaps $G$,
$a^{10}2^{3G}<100^{10}3^3$ and the sum of numerators is 104.
A descendant at $z$ receives at most $(y/z)^s$ of the mass.

Choose an integer $L$ with $s(L-2)>\sigma L$. From a large
$N_1$ use $P_i=L N_i$ and
$N_{i+1}=\lceil 2^{P_i}/P_i^{1+\sigma}\rceil$.
Set $H=1$ before $N_1$ and $H(b)=2^d/d^{1+\sigma}$ with
$d=\min(b,P_i)$ on $\lbrack N_i,N_{i+1})$. It is nondecreasing,
bounded by $2^b/b^{1+\sigma}$, and the plateaux make
$D_\infty=\infty$.

At stage $i$ enter at bit lengths from $N_i$ to $2N_i$
with masses at most $P_i^{-1-\sigma}$, using one initial
jump from one. Apply the four-way split up to first bit
length at least $P_i-12$. It occurs after boundedly many
steps by growth, and no site exceeds bit length $P_i$.
Every capacity thus suffices, and the mass at each stopping
site is at most $2^{-s((L-2)N_i-13)}$. Split equally among
$\gg N_{i+1}$ unit children in the next entrance range
by the congruence in Section 7. The individual masses are
$O(2^{-s(L-2)N_i}/N_{i+1})=o(P_{i+1}^{-1-\sigma})$ by
the choice of $L$. This gives a positive infinite flow
using only elementary arithmetic.

## 11. Expanding the odd edges

Assume $\sum a_b<\infty$. Put
$$
            G(b)=2^b\sum_{j\ge\max(1,b-1)}a_j .
$$
Then $G\ge H$ is nondecreasing, by writing it as a sum
of translates of $H$ for $b\ge2$ and observing $G(2)=2G(1)$.
Expand an odd crossing flow into shortcut steps.
At an even $v$ of bit length $b$ every path continues
in reverse along doublings until reaching an odd
$(2^g v-1)/3$ for some $g\ge1$. Each such site has bit
length at least $b-1$ and there is at most one per bit
length. Hence the mass at $v$ is at most
$2\sum_{j\ge\max(1,b-1)}a_j\le2G(b)/v$. Stop the expanded
paths at the first shortcut crossing of $2^n$, which
occurs by doubling in reverse. Apply Sections 3–5 with
$2G$ and $A=8$. There is no overshoot charge since the
crossing of $2^{3N}$ is below $2^{3N+1}$. No use of (7)
or depth comparison is needed. Thus
$$
                    E_n\ll_H \left(\sum_{b\le n}1/G(b)\right)^{-1}.
                                                                    \tag{13}
$$
In particular none of the positive flows above with
divergent $D_\infty$ can satisfy a uniform bound
$O(H(b(v))/v)$ also at all inserted even vertices.

## 12. The expanded test is insufficient

Let $W_N$ be the odd sites reaching one with
$N\le b(y)\le2N$ and $Uy<2^{N/2}$. Let $p_N$ be the
supremum over real $X\ge1$ of the fraction of all integers
in $\lbrack X,2X)$ visiting $W_N$. We first prove
$$
                            p_N\to0 .                           \tag{14}
$$
Each parent gives at most one child per bit length, so
$|W_N|\le(N+1)2^{N/2}$. Consider the first global minimum
of $2^{\rho i}T^i x$ at a site $z$. It occurs by first
arrival at one on every path in question. Such $z$ are
odd and satisfy $T^i z\ge2^{-\rho i}z$ for every $i$.
Their reciprocals sum finitely. Indeed at $l=\lfloor\log z\rfloor$
the affine upper bound forces $J_l\ge3l/5$ for large $l$,
an exponentially small fraction per octave. The strict
arrival bound of Section 1 now gives uniform tightness
of $z$. For each fixed $z$ reaching one its further path
is bounded. Thus visits after the minimum cost $o(1)$
uniformly in $X$.

For a visit at or before the minimum, take the first tilted
minimum through the visit at a site $w$, necessarily odd,
with $j$ steps remaining to $y\in W_N$. The arrival at
$w$ costs $O(1/w)$ and
$$
       T^j w=y,\quad T^i w\ge2^{-\rho i}w\ (i\le j),
                         \quad w\ge2^{\rho j}.
$$
The last bound follows by comparison with the global
minimum. For $j\le N/16$ there are at most $2^j$ choices
of $w$ per $y$ and $1/w\le2^j/y$, costing exponentially
little by the bound on $|W_N|$. For larger $j$ take
$l=\min(j,\lfloor\log w\rfloor)\ge\rho j-1$.
Again $J_l\ge3l/5$ for large $N$ by the affine bound.
Since $w\le2^{\rho j}y$ only $O(N+j)$ octaves occur.
Each $w$ determines $y$ at fixed $j$, and summing the
exponentially small reciprocal weights proves (14).

Take $N_1$ a large power of eight, $\epsilon_0=2^{-10}$.
Given $N_i$, if $r-1$ indices have been selected and
$p_{N_i}\le2^{-3r}$, select $i$ as the $r$th. Define
$\epsilon_i=2^{-i-10}$ plus $2^{-r-10}$ if selected.
Use the **preceding** parameter for the next height:
$$
             N_{i+1}=8^{\lfloor(1-\epsilon_{i-1})N_i/3\rfloor}.
$$
These scales grow at least exponentially, so infinitely
many are selected by (14), and $\sum_i\epsilon_i<\infty$.
Let $H=1$ before $N_1$, and $H(b)=N_{i+1}$ on
$\lbrack N_i,N_{i+1})$. This gives $D_\infty=\infty$ and
$$
            \sum_{b\ge N_{i+1}}a_b\ll 2^{-\epsilon_i N_{i+1}} .
                                                                    \tag{15}
$$
Indeed the first plateau in this sum uses $N_{i+2}$,
giving at most twice that bound. Later exponents at least
double, by $\epsilon_{j+1}\ge2^{-j-11}$ and the growth
of $N_j$. In particular $\sum a_b<\infty$. On plateau $i$,
$G(b)\ge N_{i+1}$ and $G(b)\ge2^{b-\epsilon_i N_{i+1}-3}$
from the first term of the next plateau. Splitting where
the bounds meet gives reciprocal sum
$O(\epsilon_i+(1+\log N_{i+1})/N_{i+1})$ there. Thus
$\sum 1/G(b)<\infty$.

Suppose a positive infinite flow exists. Every ray eventually
crosses any height by distinctness. At selected $i$ put
$K_i=N_i/8$ and call a ray exceptional if its first odd
crossing of $2^{3K_i}$ occurs at bit length at least $N_i$.
We show their masses are summable over selected $i$.
For crossings beyond bit length $2N_i$ use the parent count
and (15). The cost is
$$
 O\left(2^{3K_i}(N_{i+1}2^{-2N_i}
                           +2^{-\epsilon_i N_{i+1}})\right),
$$
which is summable. Every other exceptional crossing lies
in $W_{N_i}$ since its parent is below $2^{3K_i}$.

For rays with such a crossing, apply (6) at $M'$, the
largest power of eight at most $\epsilon_i N_{i+1}/16$.
Then $M'\gg\epsilon_i N_{i+1}$ and $M'/N_i\to\infty$.
Every witness and the crossing at this later scale visit
$W_{N_i}$ going forward. Indeed all earlier inverse sites
before the specified exceptional crossing were below
$2^{3K_i}$, and that crossing had at most $2N_i$ bits.
The target set lies below $2^{M'/3}$. Thus (3) applies
with $P=p_{N_i}$, and capacities through bit length
$4M'$ have numerator at most $N_{i+1}$. For overshoots
use the plateau bound before $N_{i+1}$ and (15) thereafter.
The resulting cost is
$$
 O\left(\frac{N_{i+1}}{M'}(p_{N_i}+(M')^{-22})
       +N_{i+1}2^{-\delta M'}+2^{3M'-\epsilon_i N_{i+1}}\right).
$$
The main term at the $r$th selected index is $O(2^{-2r})$
and the errors are summable by the scale growth.

Take $k$ selected indices sufficiently far out that the
exceptional mass totals at most $1/k$, with all $K_i\ge k$
and $i\ge2$. On the remaining rays apply the list argument
of Section 5 at these $K_i$ with $A=4$ for the scale charges.
It only uses $H(4K_i)=N_i$ here, so $d_i=1/8$ and $S=k/8$.
The bound before the overshoot is $O(1/k)$. At whichever
scale is terminal, the crossing has bit length below $N_i$.
The overshoot thus costs $O(N_i2^{-\delta K_i})$ by the
preceding plateau. This tends to zero uniformly along these
lists. Sending $k\to\infty$ forces zero flow, proving failure
of the converse to (13).
