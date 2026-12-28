---
name: theory/models_computation/tao_power_rate/L15432_inverse_dimensions_at_every_unit/four_point
desc: |
  At a common endpoint, projections onto short parity windows
  distinguish the sources. Four-point counts bound the number
  of words with prescribed counts, using the rational
  Subspace Theorem at infinity, two, and three.
tags: []
sources: []
created: 2026-12-26T08:29:50Z
updated: 2026-12-26T08:29:50Z
---

# theory/models_computation/tao_power_rate/L15432_inverse_dimensions_at_every_unit/four_point

***

This proves the estimate used in the
[last two parameter ranges](_proof.md) of
[[theory/models_computation/tao_power_rate/L15432_inverse_dimensions_at_every_unit/_index|L15432]].
All logarithms are binary. Put $\theta=\log 3$, $r=1/\theta$,
$z(v)=1-\theta v$, and $I(v)=1-H_2(v)$, where $H_2$ is binary
entropy. The shortcut map sends $x$ to
$(3^e x+e)/2$ for $e=x\bmod2$.

## 1. The estimate

Use $(q,\rho,w_1,w_2)=(7,0.5427,1.11130,1.33497)$ or
$(6,0.543,1.11864,1.52)$. Put $c=(1+1/q)/3$ and
$\sigma=z(\rho)$. Use
$$
 \begin{aligned}
 V(w)&=\big((1+w^4)^q+3(2w^2)^q\big)^{1/q},\\
 d(v)&=\max_{w\in\{1,w_1,w_2\}}
      \left(v\log w+\frac{1+2/q-\log V(w)}4\right),\\
 R(v)&=I(v)/6+2d(v)/3 .
 \end{aligned}
$$

For $q=6$ replace $V(1.52)$ by $6.37675795$ in $d$.
In the following bounds $\mathcal E$ denotes zero if $q=7$
and the number of cells if $q=6$.

Consider a family of positive integer paths of length $n$.
Write $x_i$ for their successive states and $J_i$ for the
number of odd departures before date $i$ in **forward** order.
All starts lie in one interval of length $2^{\sigma n+o(n)}$.
The counts are fixed on a given list of consecutive cells of
lengths $h_j$ and frequencies $v_j$. Use $F_i=i-\theta J_i$.
For fixed $b$ assume the following properties.

* On each cell the gain in $F$ is in $[0,b]$ and at every
  internal date the gain from the cell start is at most $2b$.
* At each proper cell boundary $i$, $F_i\le\sigma i$.

Fix small $\epsilon>0$ and then sufficiently small
$\delta>0$ depending on $\epsilon$. Read from the start,
charging one per letter in cells of length at least $\delta n$
and $c$ per letter elsewhere. Stop when the charge reaches
$(\sigma+\epsilon)n$. Finish the current cell if short,
and round up to a whole letter if long. This stops strictly
before the end for large $n$ since $c>2\sigma$. Let $P$ be
the observed long cells, possibly truncating the last one,
and $S$ the observed short cells. Write $L_P,L_S$ for their
total observed lengths. Then the family size $N$ satisfies
$$
 \log N\le L_P+c L_S-I(r)L_P
           -\sum_{j\in S}h_jR(v_j)+O(\epsilon n+\mathcal E)+o(n).       \tag{1}
$$
The constant in $O(\epsilon n+\mathcal E)$ is absolute. The other error
may depend on $b,\epsilon,\delta$ and the interval bound.
No count is required on the truncated fragment.

## 2. A bound on four residues

A window of $B$ steps is a union of whole cells. Let
$\mathcal A\subseteq\mathbb Z/2^B$ be the starting residues
meeting their prescribed counts. Use counting measure for
$$
 Q(u,v)=\#\{x:x,x+u,x+v,x+u+v\in\mathcal A\}.
$$
Then
$$
 \begin{aligned}
 \log|\mathcal A|&\le B-\sum_j h_j I(v_j),\\
 \log\|Q\|_q&\le(1+2/q)B-4\sum_j h_jd(v_j)+O(\mathcal E).
 \end{aligned}                                                \tag{2}
$$
The first bound follows from parity lifting. The two lifts of
a word of length $i$ modulo $2^{i+1}$ give opposite next
parities since the coefficient after clearing $2^i$ is odd.
Thus the first $B$ parities give a bijection on residues.

For the second bound allow all paths and assign a positive
weight $w$ per odd departure at each date, common across the
four paths but allowed to vary with the date. Sum the product
over $x$ before taking the norm in $u,v$. We claim an upper
bound of the product of the original $V(w)$ over the dates.
The change at $q=6,w=1.52$ is addressed below. Enlarge
the supremum to quadruples
$$
 x,\quad a_1x+u,\quad a_2x+v,\quad a_3x+A u+B'v+C
$$
with $a_j=3^{r_j}$ for integer $r_j$, both $A,B'$ odd,
and $C$ arbitrary. Fix the low bits of
$u,v$. For each parity $e$ of $x$, replace $x$ by
$x'=T(x)$, a bijection to the smaller ring. For instance
the second input, of parity $e_1$, now has coefficient
$3^{e_1-e}a_1$ and free shift
$$
 u'=(3^{e_1}u+e_1-3^{e_1-e}a_1e)/2.
$$
Use odd denominators in the residue ring and halve the even
numerator before reducing precision. The shifts $u',v'$
independently permute the smaller rings on this branch.
After substitution, the fourth input again has the indicated
form. Its three coefficients are the old ones times powers of
three, and the constant is integral at two by the parity choice.

The two values of $e$ give complementary quadruples of
parities. Apply the triangle inequality on each low-bit class
of $(u,v)$ before combining the four classes in $q$th power.
For even $C$ the four costs are $1+w^4,2w^2,2w^2,2w^2$.
For odd $C$ they are all $w+w^3$. The latter sum of powers
is no larger. After division by $(2w^2)^q$ this follows from
convexity of $t\mapsto\cosh(\sqrt t)^q$ on $[0,\infty)$
by its nonnegative power series, at $0,(\ln w)^2,4(\ln w)^2$.
Iterate to zero precision, where the cost is one.
On a successful quadruple the contribution from a cell of
weight $w$ is $w^{4h_jv_j}$. Divide this out and optimize
over the three choices separately in each cell. This gives (2)
with the original values of $V$.

### The order-six input

For a contiguous interval of dates at $q=6,w=38/25$ we
can instead pay $6.37675795$ per date and a fixed factor
for the whole interval. We give the details because the
weights after the interval can be different.

Write $d_1,d_2,d_3$ for the three shifts in the nonroot
points. Their norm ranges over a plane
$\sum a'_j d_j=H$ modulo the current power of two, with
odd $a'_j$. Solving for $d_3$ gives exactly the class above.
Follow [[theory/g2_divergence/L13886_descent_with_adaptive_corrections/_index|the plane construction of L13886]]
in its [[theory/g2_divergence/L13886_descent_with_adaptive_corrections/_proof|local proof]].
At precision at least five keep the labels
$(r_j\bmod16,d_j\bmod32)$, choosing one representative
under changes of root and permutations before lifting.
Changing root to point $i$ replaces the exponents and shifts by
$$
       r_j-r_i,\qquad d_j-3^{r_j-r_i}d_i ,
$$
including $r_0=d_0=0$ for the old root. The new coefficient
of the old root's shift in the plane is
$-\sum a'_j3^{r_j}$, still odd. The changes are bijections
and preserve the norm since the four points have common
weights at each date.

At precision greater than five a lift replaces the low shift
$D_j$ by $D_j+32\beta_j\bmod64$. The plane fixes the parity
of $\sum\beta_j$, leaving four lifts. The two branches on
each lift send the exponents and shifts to
$$
      r_j'=r_j+e_j-e,\qquad
      d_j'=(3^{e_j}d_j+e_j-3^{r_j'}e)/2 .
$$
These are injections on shifts into planes with coefficients
$a'_j3^{-e_j}$ after division by two. The child labels depend
only on the lift, labels and branch since $3^{16}=1\bmod64$.

Use exactly the four-point vector inequality (2) of the
[[theory/g2_divergence/L14098_fewer_images_by_changing_pair_order/_proof|proof of L14098]],
with its [[theory/g2_divergence/L14098_fewer_images_by_changing_pair_order/evidence/_index|integer certificate]].
It supplies a positive vector $X$ on $5{,}658{,}372$
representatives. Write $i$ for a representative, $s$ for
its odd count on branch zero, and $I(i,\beta,e)$ for the
child representative. For either parity class of lifts,
$$
 \sum_\beta
 \left(w^s X_{I(i,\beta,0)}+w^{4-s} X_{I(i,\beta,1)}\right)^6
 \le (6.37675795 X_i)^6 .
$$

A uniform bound $B_0$ on the norm for the suffix after this
interval bounds each low norm by $B_0 X_i/\min X$.
The triangle inequality within each lift, followed by the
display, multiplies the common prefactor by at most
$6.37675795$ at each step. If precision reaches five within
the interval, use the original estimate on the last at most
five dates at fixed cost before starting this induction.
Sum sixth powers over the at most $32^3$ low classes at
fixed exponents to recover the unrestricted norm. Thus
each such interval costs only a fixed extra factor. There
are at most as many intervals as cells. This proves (2).

## 3. Which residues to keep

Use each observed long cell or fragment as one window. In
each run of observed short cells group whole cells greedily
until reaching $\delta n$, allowing a shorter last window.
Every such window has length at most $2\delta n$ and there
are $O(1/\delta)$ windows in all. In each window record the
starting state modulo two to the power of its length. This
determines its whole parity word.

Fix the residues on the long windows and all windows beginning
before $10\epsilon n$. Call these the fixed windows. The extra
short windows fixed this way have total length at most
$(10\epsilon+2\delta)n$. Divide the others into groups
$A_1,A_2,C$, each with $q$ lists. At every window boundary
we can give each list its equal share of the length so far
outside the fixed windows up to $\epsilon^2 n$. Require the
same accuracy for the final totals of $h_j I(v_j)$ and
$h_j d(v_j)$ over cells in each list.

Indeed give each remaining window an independent uniform
choice of one of the $3q$ lists. The variance of each total
is $O(\delta n^2)$ since each summand is bounded by a
constant times the window length. The same bound divided by
$\epsilon^4 n^2$ controls failure at any prefix for lengths.
To see this, stop at the first violation by the centered sum.
The expected square of the final sum on that event is at least
the expected square at the stop on that event by independence
and centering. A union bound gives the required assignment
for small enough $\delta$.

A projection keeps all fixed windows, one whole group, and
one list of a different group, or any superset. Its observed
length is at least $(\sigma+\epsilon-O_q(\epsilon^2))n$.
Through each window boundary $i$ its length is at least
$ci-O_q(\epsilon^2 n)$, and it contains at least the first
$10\epsilon n$ steps. These conclusions use
$c=(q+1)/(3q)$.

## 4. Separation at the window boundaries

Within a family with the fixed residues, take the difference
of two paths or the difference of two such differences.
Apply the same signed combination at each date, obtaining
$U_i$ on the actual integers. At window starts $i$ set
$$
                 X_i=2^i3^{-J_i}U_i.
$$
For $i<j$ among the starts we have
$$
          |X_j-X_i|\le 2^{F_j+o(n)}.                          \tag{3}
$$
On each path the scaled value increases in step $t$ by
$e_t2^t3^{-J_{t+1}}$ with $e_t$ the parity there. At every
$t<j$ we have $F_t\le F_j+2b$ by the cell assumptions.
Summing at most $4n$ terms gives (3).

Suppose the signed combination vanishes on the residues in
a projection. Then $X_0=0$ for all sufficiently large $n$.
Otherwise take a sequence of counterexamples with
$|X_0|=2^{un}$. By the interval hypothesis $u\le\sigma+o(1)$.
Throughout the initial fixed windows the parity words are
common, so the increments of the scaled values cancel.
At the last such window start $i$, of width $w_i$, we have
$X_i=X_0$ and $2^{w_i}\mid U_i$. This gives
$un\ge i+w_i\ge10\epsilon n$ since $X_0$ is a nonzero integer.

Retain the projected starts up to but excluding the first
with $F_i\ge(u-\epsilon)n$, or all if none. They include
zero and their coordinates are nonzero by (3). The widths
retained total at least $(u+\epsilon/2)n$. If there is an
excluded start $i$, then $i\ge(u-\epsilon)n/\sigma$. The
prefix length bound, $c>2\sigma$, and $u\ge10\epsilon$
give the assertion for small enough $\epsilon$. Otherwise
use the total length bound.

At two and three take the coordinate forms on the retained
vector. At infinity keep $X_0$ and take successive differences.
These are independent forms at each place. For start $i$
the finite factors are at most $2^{-i-w_i}3^{J_i}$,
and the log cost of each real difference is bounded by
$F_i+o(n)$ at its **later** index. Thus the log of the
product is at most
$$
                 un-\sum_i w_i+o(n)\le-\epsilon n/2+o(n).
$$
Multiplying by $3^n$ clears the denominators and preserves
the product. The resulting integer vector has height
$2^{O(n)}$ by (3) and the bound on $X_0$. The dimension
is bounded at fixed $\delta$. Pass to a subsequence of fixed
dimension. In dimension at least two the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
gives a fixed nonzero rational relation on a further subsequence.
Indeed the product is bounded by the height to a fixed negative
power, with the same systems of forms throughout.

For the iteration group consecutive retained starts, initially
as singletons. Keep the first coordinate $X_i$ of each group
through start $j$, with its own bound at three and a bound
$O(2^{-j-w_j})$ at two. When a relation occurs, its first
participant has a later participant by nonvanishing. Solving
for it improves its bound at two to that of the next group,
up to a fixed factor, since all later bounds are at least as
strong. Merge it with that next group, even if the latter had
coefficient zero. The bounds at infinity persist by (3).
A group contributes at most
$$
            -j-w_j+\theta J_i+F_i+o(n)=-(j+w_j-i)+o(n)
$$
in the log product, counting $un$ separately for the initial
coordinate. This still saves all retained widths in the group.
Thus the argument repeats until dimension one contradicts
the product formula for a nonzero integer. This proves
$X_0=0$.

For two paths this proves injectivity of the projected
residues since the start determines the path. For two
pairs with equal projected differences it gives
$|U_i|\le 2^{o(n)}$ at **every** window start by (3).
Consequently a vector of differences of residues on any such
projection has at most $2^{o(n)}$ completions to a full
difference vector. Compare to one realization and use the
bounded number of windows.

## 5. The count

For a fixed choice of fixed residues let $N_0$ count the
paths. Write $A_1,A_2,C$ also for the product alphabets of
allowed residues in their windows. Count ordered pairs
agreeing on $C$ and group them by the vector $s$ of shifts
on $A_1,A_2$ from first to second member. With $N_s$ the
number at shift $s$, Cauchy–Schwarz gives
$$
                     N_0^2\le |C|\sum_s N_s .
$$

At fixed $s$ form a bipartite graph on $A_1,A_2$ with one
edge for each first member in these pairs. It is simple and
has $N_s$ edges. The two coordinates together determine a
path by Section 4 and the shift then determines the partner.
Let $P_i(s)$ count ordered pairs of vertices on side $i$ with
a common neighbor, counting each such pair once. We have
$N_s^2\le P_1(s)P_2(s)$. In fact the number of vertices
sharing a neighbor with $x$ is at least the average degree
of its neighbors if $x$ has any. Summing gives the two
lower bounds $\sum_{xy}\deg(y)/\deg(x)$ and its counterpart
with the ratio inverted, over edges. Use Cauchy–Schwarz.

On side $i$ fix the shift $u$ within a pair with a common
neighbor. Its two vertices and their partners give four
residues in each window on this side. Thus the number of
such ordered pairs at $u$ is bounded by
$\prod_{j\in A_i}Q_j(s_j,u_j)$ with $j$ now indexing
windows. The two witnessing first members have zero shift
on the opposite side. By Section 4, any one list of $u$
therefore determines the full $u$ up to $2^{o(n)}$ choices.
Hölder on the set of realized shifts with one factor per
list gives
$$
 P_i(s)\le 2^{o(n)}\prod_{j\in A_i}
               \left(\sum_{u_j}Q_j(s_j,u_j)^q\right)^{1/q}.
$$
Indeed in each $q$th power sum keep only the corresponding
list of shift coordinates, pay the completion bound, and
sum those coordinates freely. Now sum the square root of
the product of the two bounds over $s$. Any one of its $2q$
lists determines $s$ up to $2^{o(n)}$ choices by the zero
shift on $C$. The same argument with exponent $2q$ gives
$$
 N_0^2\le 2^{o(n)} |C|
               \prod_{j\in A_1\cup A_2}\|Q_j\|_q^{1/2}.
$$
This includes empty lists. If all windows are fixed,
injectivity already gives $N_0\le1$.

Use (2) and the balance of the groups. In $\log N_0$
the contribution per unfixed letter before subtracting the
savings is $1/6+(1+2/q)/6=c$. The saving on a cell is
$h_j(I(v_j)/6+2d(v_j)/3)$ up to total error
$O_q(\epsilon^2 n+\mathcal E)+o(n)$. Summing over the fixed short
windows costs $O(\epsilon n)$, also allowing their removal
from this calculation.

At each long window of observed length $l$, even a truncated
one, the count is at least $rl-2b/\theta$. By parity lifting
and the binomial bound the number of possible residues is
at most $(l+1)2^{l(1-I(r))+O(b)}$, using the tangent of
$I$ at $r$ at every possible frequency. The number of
windows is bounded at fixed $\delta$. This proves (1).
