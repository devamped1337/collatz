---
name: theory/models_computation/tao_power_rate/L15853_central_trits_of_a_signed_cut/_proof
desc: |
  Express the signed sum by first crossings. Central
  crossings at a unit exceed all possible losses. A
  finite cover restricts the cut, and a count of short
  suffixes treats the remaining rational cases.
tags: []
sources: []
created: 2026-12-27T02:22:18Z
updated: 2026-12-27T02:22:18Z
---

# theory/models_computation/tao_power_rate/L15853_central_trits_of_a_signed_cut/_proof

***

For [[theory/models_computation/tao_power_rate/L15853_central_trits_of_a_signed_cut/_index|L15853]]
we use the signed history assumption only in Section 2.
All bounds there are uniform in the positive integer target.
Throughout, a unit means an integer prime to three.

## 1. A crossing formula including ties

Let $T(2v)=v$, $T(2v+1)=3v+2$, and let $J_i(x)$ count
odd departures in $i$ steps. For $1\le x\le2^p$ put
$r_p(x)=3^{-J_p(x)}T^p x$. Its denominator in lowest terms
is exactly $3^{J_p(x)}$, since an odd step ends at a unit
and halving preserves units. Also $r_p(x)\le1$. Indeed,
$x$ and $x-2^p$ agree in parity for $p$ departures, their
difference at date $i\le p$ being $2^{p-i}3^{J_i(x)}$
by induction, and the second orbit stays nonpositive.

Add one for each odd start and subtract one for each even
start at $r_p(x)$ to give the mass $s_p(r)$ at each $r$.
Write $S_p(t)$ for the sum through $t$ and $D_p(t)$ for
the sum after moving each positive net mass right by the
reciprocal of its denominator. The only atom at one has
mass $-1$ from $x=2^p$. Both sums vanish at zero and one.

For $y\ge1$ let $C_{i,j}(y)$ count **all** positive starts
with $J_i(x)=j$ and $T^i x=y$, with zero for impossible
counts. Set $C_{i,j}(0)=0$. Define
$$
    E_{i,j}(y)=2C_{i-1,j}(y)-C_{i,j}(y)\qquad(i\ge1).
$$
At this target and count the even starts number exactly
$C_{i-1,j}(y)$, by removing the first halving. Also
$V_i=2^i3^{-J_i(x)}T^i x$ starts at $x$, stays constant
at an even step, and increases by $2^i3^{-J_i(x)-1}$ at
an odd step. In particular $r_p(x)\ge x/2^p$.

Fix $0\le t\le1$. Set $M=2^p t$ and
$H(u)=[\lfloor u\rfloor\ \text{odd},\ \{u\}<1/3]$.
A first crossing $V_i\le M<V_{i+1}$ occurs precisely
when, for $j=J_i(x)$ and $u=2^{p-i}3^jt$, the site is
$\lfloor u\rfloor$ and $H(u)=1$. Every start counted
there satisfies $x\le M$. Removing all crossings from
the initial alternating sum gives
$$
 \begin{aligned}
 S_p(t)&=[\lfloor M\rfloor\ \text{odd}]-H(M)\\
       &\quad+\sum_{i=1}^{p-1}\sum_{j=0}^i
           H(u)E_{i,j}(\lfloor u\rfloor),\qquad
           u=2^{p-i}3^jt .                                  \tag{1}
 \end{aligned}
$$
The first line is nonnegative. For each $j\ge1$ the
displacement can lose mass only from the atom with
numerator $\lfloor3^jt\rfloor$ at denominator $3^j$.
Its signed mass is $-E_{p,j}(\lfloor3^jt\rfloor)$ by
the same start bound and reduction. A missing atom gives
zero, including at a multiple of three. Thus
$$
 S_p(t)-D_p(t)=
     \sum_{j=1}^p\big(-E_{p,j}(\lfloor3^jt\rfloor)\big)_+ .    \tag{2}
$$

## 2. A single central crossing suffices

Assume [[../library/bobcik_2026_uniform_exact_depth_limits/histories|Bobčík's signed estimate, Lemma 3.1]]
with block size $2^{60}$. Put $q=3/4$, $R_{i,j}=q^i C_{i,j}$,
and $b_{i,j}=\binom ij(1/4)^j q^{i-j}$, zero outside the row.
For $y\ge1$ let $\beta_{0,0}=1$ and
$$
 \beta_{i,j}=R_{i,j}-qR_{i-1,j}-(1-q)R_{i-1,j-1}
                      \qquad(i\ge1).
$$
The full inverse tree gives $C$ because all legal inverses
of positive targets stay positive. Appending a doubling
costs weight $q$. The odd inverse costs the same but
requires residue two at the previous leaf. By
[[theory/models_computation/tao_power_rate/L15075_leaf_residues_given_the_history_of_counts/_index|L15075 at one trit]],
summing over histories with a given total before taking
absolute values gives
$$
     \sum_j|\beta_{i,j}|\ll \exp(-c_1\ln^2(i+2)).
$$
Here $q/3=1-q$. By
[[theory/models_computation/tao_power_rate/L15076_uniform_derivatives_at_one_quarter/_index|L15076 at derivative zero in the full shortcut tree]],
$\sum_j R_{i,j}$ tends uniformly to a bounded function
$F_0(y)$ bounded below by a positive constant on units.
Summing the increment formula gives $\sum_{a,d}\beta_{a,d}=F_0(y)$.
Iteration gives
$$
              R_{i,j}=\sum_{a=0}^i\sum_{d=0}^a
                                 \beta_{a,d} b_{i-a,j-d}.   \tag{3}
$$

There are absolute $\eta,c_2>0$ such that for large $i$
$$
 q^i E_{i,j}(y)=
 \begin{cases}
 b_{i,j}\big(F_0(y)/2+o(1)\big),
                  &|j-i/4|\le\eta\sqrt i\ln i,\\
 O(\exp(-c_2\ln^2 i)),&\text{otherwise}.
 \end{cases}                                                 \tag{4}
$$
Indeed truncate (3) for both $R_{i,j}$ and $R_{i-1,j}$ at
$a\le i^{1/4}$. The omitted sums are $O(\exp(-c_3\ln^2 i))$
for some $c_3>0$. In the band, Stirling's formula gives
$b_{i,j}\gg i^{-1/2}\exp(-C\eta^2\ln^2 i)$, so the tails
are negligible relative to $b_{i,j}$ for small enough $\eta$.
With falling factorials,
$$
 \frac{b_{i-a,j-d}}{b_{i,j}}=
   \frac{(j)_d(i-j)_{a-d}}{(i)_a(1/4)^d q^{a-d}}=1+o(1)
$$
uniformly for $0\le d\le a\le i^{1/4}+1$. The logarithm
is $O(a\ln i/\sqrt i+a^2/i)$. This includes the previous
row by increasing $a$ by one. Use $2q-1=1/2$. Outside
the band the retained binomial terms are all at distance
at least $(\eta/2)\sqrt i\ln i$ from their means, so
the binomial tail bound gives the second line. At nonunits
in the band the value is exactly zero because $j>0$.

Consequently all negative contributions to $q^p D_p(t)$
in (1) and (2) cost together $O(\exp(-c_4\ln^2 p))$.
For $i\ge p/2$ use (4) and absorb the polynomial number
of terms. Earlier rows have uniformly bounded $q^i E_{i,j}$
by (3) and an extra factor $q^{p-i}$.

Put $n=\lfloor p/4\rfloor$ and $L=\lfloor c\sqrt p\ln p\rfloor$.
Suppose for some integers $0\le l\le12$, $|k-n|\le2L$,
$$
 \{2^l3^k t\}\in G=[1/6,2/9)\cup[5/6,8/9).                  \tag{5}
$$
Take $i=p-l-1$, $j=k+1$. Multiplication by six gives
$H(u)=1$ with integer part one or five modulo six.
This is a unit. For small absolute $c>0$ the count is
in the band in (4), and the contribution in normalized
units is at least a constant times
$q^{13}p^{-1/2}\exp(-C'c^2\ln^2 p)$ by Stirling's formula.
Fix $c$ small enough that $C'c^2<c_4$. For all sufficiently
large $p$ the contribution exceeds the entire error.
In particular (5) implies $D_p(t)>0$.

## 3. Tracking the six possible centers

Write $\mathcal B=\{0,1/8,1/4,3/8,1/2,3/4\}$. On $[0,1)$
take $G_0=G$ and
$$
 G_{a+1}=\bigcup_{m=1}^3\{x:\{mx\}\in G_a\}.
$$
The [[theory/models_computation/tao_power_rate/L15853_central_trits_of_a_signed_cut/evidence/_index|exact interval calculation]]
gives 58 half-open intervals in the complement of $G_{12}$.
Each lies within $10^{-5}$ of one point
$z=b/72$, $0\le b\le72$, with $\{9z\}\in\mathcal B$.
For the calculation replace each $[u,v)$ by the intervals
$[(u+i)/m,(v+i)/m)$ for $0\le i<m$, $1\le m\le3$,
merge overlaps and touching intervals, and test both
endpoints of each remaining gap against the same center.

If $D_p(t)\le0$, then (5) fails for all its indices.
For $n-L\le k\le n+L$, the point $\{3^kt\}$ therefore
misses $G_{12}$ since $L\ge12$ eventually. Its center
is unique modulo one. Consecutive centers are related
by tripling modulo one, since their discrepancy is at
most $4\cdot10^{-5}<1/72$. Signed errors from the centers
thus triple at each step. Removing two initial digits
places the center in $\mathcal B$ and gives
$$
   \operatorname{dist}_{\mathbb R/\mathbb Z}
       (3^{n-L+2}t,\mathcal B)
       \le 10^{-5}3^{-(2L-2)}<3^{-2L}.                       \tag{6}
$$
The nonzero centers have distance at least $3^{-L}/8$
from every wall of the grid of step $3^{-L}$. Their
first $L$ trits are therefore forced. Around zero use
the two sides of the circle. This allows repetitions of
$0,2,01,02,10,1,20$, truncated to $L$ places, with either
expansion at a terminating cut.

## 4. A shallow sign estimate for the rational cases

For the remainder we only need counts with
$1\le j\le\sqrt p\ln p$ and $p/100\le i\le p$. We prove
uniformly at every positive unit $y$ that, for large $p$,
$$
          E_{i,j}(y)\ge\tfrac12 C_{i,j}(y)
                    \ge\tfrac12\binom{\lfloor i/4\rfloor}{j}. \tag{7}
$$
Undo the $j$ odd steps, each with the halvings following
it, as $z\mapsto(2^g z-1)/3$ for a positive gap $g$.
A list is allowed if all outputs are integral. Each output
except the last must be a unit for continuation. Lists of
total cost at most $i$ count $C_{i,j}(y)$, padding with
doublings. Exact cost counts the odd starts.

At each step take the zero-based rank $u$ of an allowed
gap. Before the last step two classes of a given parity
modulo six work, since $2^g z$ must be four or seven
modulo nine. At the last step just one parity is required.
Thus $du\le g\le du+4$, with $d=3$ before the last
step and $d=2$ at the last. Every vector of nonnegative
ranks gives a unique list. Positive ranks $u+1$ with
sum at most $\lfloor i/4\rfloor$ prove the binomial
bound. Also the boxes of coordinates $[du,du+d)$ for
all allowed rank vectors of total gap cost at most $i$
contain the positive simplex of radius $i-4j$ and lie
in that of radius $i+3j$, where radius bounds the sum
of the coordinates. Therefore
$$
 \frac{(i-4j)_+^j}{2\cdot3^{j-1}j!}\le C_{i,j}(y)
                       \le\frac{(i+3j)^j}{2\cdot3^{j-1}j!}. \tag{8}
$$

Let $K=\lceil\ln^3 p\rceil$. If $j\le K$, (8) at $i-1$
and $i$ gives $C_{i-1,j}/C_{i,j}=1-o(1)$ since $K^2/i=o(1)$.
If $j>K$, choose a uniform admissible list under budget $i$
and let $P$ be the budget left for its last $K$ gaps.
The probability of $P<iK/(4j)$ is $o(1)$. Indeed the
first $j-K$ coordinates in any such box have sum greater
than $i-iK/(4j)-4j$, which is at least
$(i+3j)(1-K/(2j))$ since $j^2/i=O(\ln^2 p)=o(K)$.
In the outer simplex the fraction above this threshold
is at most $\Pr(\operatorname{Bin}(j,K/(2j))\ge K)$:
the successive coordinate sums divided by $i+3j$ are
the ordered values of $j$ independent uniform variables
on $[0,1]$, by the constant density on that region.
The probability is $\exp(-\Omega(K))$ by a binomial
tail bound. The volume ratio of the two simplices is
$\exp(O(j^2/i))$, which preserves the saving.

Conditional on a fixed prefix, the suffix is uniform at
its new unit target and remaining budget. On the good
event $K^2/P\le4Kj/i=o(1)$, so (8) at $P-1$ and $P$
again makes exact cost have probability $o(1)$. Thus
at most one quarter of all starts are odd for large $p$,
proving (7). The argument allows targets larger than $3^j$.

## 5. Rational separation and the remaining crossings

For a rational cut with reduced denominator $Q\le3^L$,
(6) forces equality with a center since unequal values
are separated by at least $1/(8Q)$. Therefore unless
$D_p(t)>0$ we have $Q=2^h3^m$ with $0\le h\le3$,
$0\le m\le L$, and $\{3^m t\}\in\mathcal B$. Indeed
$n-L+2\ge L$ eventually, and tripling permutes both
$\mathcal B$ and the grid of eighths.

Take such a cut in $(0,1)$ and write $t=b/(2^h3^m)$
in lowest terms. In (1) let $\ell=p-i$. Terms with
$j>m$ vanish. For $\ell\ge h$ the tested site is
divisible by three. For $1\le\ell<h$, denominator four
gives a half after doubling. At denominator eight the
possible odd numerators modulo eight are one and three.
Doubling gives a quarter with even integer part or three
quarters, and quadrupling gives a half. None passes $H$.

When $h,m\ge1$ take $J=m$. At $\ell=h,j=J$ the site is
the odd unit $b$ and the crossing test holds. When $h=0$,
$j=m$ gives an even integer and $j=m-1$ a fractional
part at least $1/3$. For $m\ge3$ take $J=m-2$. Some
$1\le\ell\le18$ gives $2^\ell b\equiv10\bmod27$, since
two has order eighteen modulo 27. The remainder modulo
nine is one and the quotient is a unit. It is odd
since $2^\ell b$ is even, so this gives a crossing at $J$.
In both cases no positive depth above $J$ contributes.

For these two choices of $J$, (7) gives a term of size
at least $\tfrac12\binom{\lfloor(p-18)/4\rfloor}{J}$.
All terms with $i\ge p/100$ are nonnegative, as are
the first line of (1) and all terms at $j=0$. In earlier
rows a negative term costs at most the number of odd
starts, bounded by $\binom{i-1}{j-1}$ by counting all
compositions. Their total cost is at most
$$
       \sum_{j=1}^J\binom{\lfloor p/100\rfloor}{j}
                           \le2\binom{\lfloor p/100\rfloor}{J}
$$
eventually, by ratios of consecutive terms. The single
positive term dominates since its upper binomial argument
is at least twenty times $\lfloor p/100\rfloor$. At
$h=0,m\le2$ or $m=0$ there are no positive depths to
consider. This proves $S_p(t)\ge0$ in every case.

For $h=0$ there is no loss in (2). At $j\le m$ use (7)
or a zero count, and at $j>m$ the target is divisible by
three. Thus a negative shifted sum requires $h\ge1$.
