---
name: theory/g0_cycles/L15600_cost_of_sparse_edits_to_a_mixed_word/_proof
desc: |
  A charge for each pole group bounds the edit cost. A cut estimate
  uniform in the fixed scale excludes two groups above the square root
  range. Independent swaps give the upper examples.
tags: []
sources: []
created: 2026-12-26T19:32:53Z
updated: 2026-12-26T23:01:27Z
---

# theory/g0_cycles/L15600_cost_of_sparse_edits_to_a_mixed_word/_proof

***

We prove
[[theory/g0_cycles/L15600_cost_of_sparse_edits_to_a_mixed_word/_index|L15600]].
Use the tiling and series of
[[theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/_index|L15512]].
The independent swaps at the end need neither the series nor its
arithmetic inputs.

For a word $W=w_0\ldots w_{n-1}$ with $k=\sum w_i$, write
$$
x_W=\frac{\sum_{i:w_i=1} 2^i3^{\sum_{j>i}w_j}}{2^n-3^k},
\qquad b=b(W)=\operatorname{den}(x_W).
$$
Here $\operatorname{den}$ denotes the positive reduced denominator.
The shortcut map acts on rationals with odd denominator by
$x\mapsto x/2$ for even numerator and $x\mapsto(3x+1)/2$ for odd
numerator. The displayed fixed point has parity sequence repeating
W. We require W to be primitive, so its least cyclic period is n.

Fix a mixed word B and put $h=k(B)/|B|$ and
$\beta=\max(\log 2,h\log 3)$. Write $d=d_B(W)$ for the minimum
number of single-letter insertions, deletions and substitutions
turning some rotation of W into a nonnegative power of B.

## Method

For the lower bounds take $d\to\infty$ with $d=o(n)$. We may
restrict to a subsequence approaching a finite lower limit of
$d\log b/n$, so
$$
F=n/d,\qquad \log b=O(F).
$$
Let $B_*$ denote the original word. For the rest of the proof
write $B$ for its primitive root. Passing to the root can only
decrease the distance. Conversely, append fewer than $|B_*|$
letters to a power of the root to make a power of $B_*$. Thus
$0\le d_{B_*}-d_B<|B_*|$. Recompute $d,F$ with the root.
The relative errors tend to zero since $d\to\infty$.
Write $l=|B|$, $g=\gcd(l,k(B))$,
$a=l/g$, $c=k(B)/g$ and
$$
q=A_0/B_0=\min(2^a/3^c,3^c/2^a)
\quad\text{in lowest terms},\qquad \log B_0=a\beta.
$$

The sparse edit argument
[[theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/_index|L15512]]
gives a rational series encoding the defects of a periodic tiling.
Its denominator has factors along primitive lattice directions. We
separate the factors in one direction further according to the
absolute values of their roots. Each resulting group has a number
$u_i>0$ measuring its degree on the original scale. We will prove,
for each fixed $\varepsilon>0$ on a suitable subsequence, that
$$
\frac{\log b}F\longrightarrow\beta\sum_i u_i,
\qquad \sum_i\frac1{u_i}\le1+\varepsilon .   \tag{1}
$$
The number of groups is at least two, or at least three in the
second regime. Cauchy's inequality will then give the claimed
squares.

## An origin that counts actual edits

Use a circular tiling by B and single-letter defects minimizing the
number of defects, as in
[[theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/_proof|the tiling argument of L15512]].
Use the orientation of that proof, so the regular exponent increment
is $g>0$. Fix an optimal alignment for the edit distance to a power
of B. Mark each substituted or deleted source letter and each gap
where a target letter is inserted, counting multiplicities. A gap
can be charged to an adjacent letter. The n resulting nonnegative
counts have sum d. Initial and terminal insertions are counted at
the circular cut.

**Lemma 1.** Every defect is within a bounded letter distance of a
mark. There is a tile boundary satisfying the origin conditions in
[[theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/_proof|the cut estimates (4)–(6) of L15512]]
with constants depending on $\varepsilon,B$, such that an interval
of t letters from that boundary in the chosen direction contains at
most
$$
(1+\varepsilon)(t+2l)/F
$$
marks, for every positive integer t on the periodic extension.

**Proof.** Any stretch without marks, with its endpoints trimmed by
two letters, agrees with the periodic extension of B in forward
orbit order. This holds across the cut as well, since the target
length is a multiple of l. In a matching stretch of $4l$ consecutive
letters there is a full B tile. Otherwise discarding two possible
partial end tiles leaves at least $2l$ consecutive singles, which
contain a copy of B. Retiling it contradicts minimality. Two full B
tiles in a match are in the same phase by primitivity of B. The
interval from one to the other can contain no defect by minimality.
This places every defect within $5l+4$ letters of a mark.

For nonnegative counts $m_i$ on a circle with average $1/F$ and
$u>1/F$, the fraction of starting positions having any forward
average greater than u is at most $1/(uF)$. Indeed put
$$
H_i=\max_{t\ge0}\sum_{j=0}^{t-1}(m_{i+j}-u).
$$
These numbers are finite by the strict mean inequality. On
$\{H_i>0\}$ one has $m_i-u=H_i-H_{i+1}$, and on the complement
$H_i-H_{i+1}\le0$. Summing proves the bound. Apply it forward with
$u=(1+\varepsilon)/F$ and backward with $u=C_\varepsilon/F$ for
$C_\varepsilon$ large enough. A positive fraction satisfy both
bounds. Such a position has no mark within $\delta F$ in either
direction for some fixed $\delta>0$. Move forward to the next tile
boundary, changing distances by at most l. The forward bound
follows. The preceding proximity property gives a defect-free
neighborhood of radius $\gg F$ and $O_{\varepsilon,B}(1+L)$ defects
within $LF$ letters, since each mark can account for only boundedly
many single letters. These are the required origin conditions after
conversion to tiles.

We recall how to read the formal series at this origin. All uses of
[[theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/_proof|the cut estimates (4)–(6) of L15512]]
after the origin selection need only the indicated bounds. In
particular the choice of distant cuts follows from the same covering
argument. Work along the subsequence of
[[theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/returns|the zero-slope argument of L15512]].
For the jth defect at a positive distance $t_j$ in letters, write
$m_j$ for its exponent. Each fixed j has $t_j=O_j(F)$, and
$$
m_j=t_j/a+O_j(1).
$$
Indeed each regular tile has length l and exponent g and there are
boundedly many intervening defects for fixed j. An exponent class is
taken modulo eventually constant integer sequences, after diagonal
extraction. Its weight here is the limit of $a m_j/F$, hence also of
$t_j/F$. This is a fixed rescaling of the weights in
[[theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/_index|L15512]],
after taking a limit of the ratio of the scales.

The positive series $\mu_+$ in
[[theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/translations|the exponent lattice in L15512]]
collects the original defect terms $c_j\lambda^{E_j}X^{m_j}$ using
$X^{m+b'}=q^{b'}X^m$ for a fixed integer $b'$. Here $c_j$ ranges
over a fixed finite set of nonzero rationals, and $q,\lambda$ are
multiplicatively independent rational units outside two and three.
Each $E_j$ stabilizes on the subsequence for fixed j. There are
$O_{\varepsilon,B}(1+L)$ uncollected terms through weight L, no
class disappears by cancellation, and different classes have letter
distances tending to infinity. All these statements concern fixed
finite lists before going to the limit. We retain the uncollected
terms for counting edits.

## The order at every fixed cut scale

For the reduced denominator $b$ put $R=\operatorname{ord}_b(q)$, the
multiplicative order of $A_0B_0^{-1}$ modulo $b$. The sparse lower
bound gives $b>1$ eventually. We claim that for each fixed positive
integer s, eventually $R\gg\min(n,sF^2)$ with the same constant for
every s. The threshold may depend on s. In the minimizing tiling
from
[[theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/_proof|the proof of L15512]],
the circular word has $M\asymp n$ tiles, consisting of copies of the
root and $D\asymp d$ single-letter defects. Put
$N_0=\lfloor M/D\rfloor\asymp F$. Use the orientation of that proof,
and let $z_H$ be the state minus $x_B$ at tile boundary H, on the
periodic extension. The segment identity
[[theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/_proof|(3) of L15512]]
gives
$$
z_0-q^{T_H}\lambda^{E_H} z_H\in K^{-1}\mathbb Z[1/6]
\qquad (H\ge0)   \tag{2}
$$
for a fixed integer K, integer exponents $T_H,E_H$ and a fixed unit
$\lambda$ of $\mathbb Z[1/6]$. On a regular tile the recurrence is
$z_i=q^g z_{i+1}$ for a fixed $g\ge1$. All cycle denominators are
prime to six, since they divide a difference of powers of two and
three with both exponents positive. Every $z_H$ has denominator
dividing $b\,b(B)$.

The origin satisfies the counting bound
$$
\#\{\text{defects in }[-L N_0,L N_0]\}\le C_1 L \qquad(L\ge1)
$$
and has a defect-free neighborhood of radius $\delta_0 N_0$. Here
[[theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/_proof|the boundary estimate (6) of L15512]]
gives $0<|z_0|\ll q^{g\delta_0 N_0}$, proving $\log b\gg F$. The
same estimate applies at any cut satisfying a translated counting
bound, with constants depending on that bound.

Fix s. In $[sN_0^2,2sN_0^2]$ a positive proportion of the integer
cuts H satisfy the translated counting bound with a constant
independent of s and have no defects within $\delta_1 N_0$ for some
fixed $\delta_1>0$. Indeed the covering argument in
[[theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/_proof|the cut estimates (4)–(6) of L15512]]
discards fewer than half the centers for the counting bound. For the
second condition it suffices to discard at most
$3 C_1 sN_0(2\delta_1 N_0+1)$ more, which works for small enough
$\delta_1$. Thus for all retained H,
$$
|z_H|\ll q^{g\delta_1 N_0}.   \tag{3}
$$

We record explicitly why there is a constant $C_2$ independent of s
such that all these H satisfy $|E_H|\le C_2$ eventually for each
fixed s. Use the subsequence of
[[theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/poles|L15512 at a pole]]
where a root for each pole factor is fixed, prior to the choice of
s. There is at least one factor. Its transverse slope $\ell$ is zero
by the common-step contradiction in
[[theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/returns|the progression argument in L15512]].
For any sequence of the retained cuts with s fixed, the local
identity
[[theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/poles|(13) of L15512]]
and
[[theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/poles|the unit projection of L15512]]
apply after further extraction. Specifically the first expression
immediately before
[[theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/poles|(20) of L15512]]
is $E_H-\ell(m+\tau)$, in a fixed finite set independent of s. Here
m is the quotient of the long exponent by the factor exponent and
$\tau$ is the rational shift in that projection. Since $\ell=0$,
only the fixed finite set matters. A sequence of offending cuts for
any fixed s would contradict this statement on the further
subsequence. This proves the uniform bound with the asserted order
of quantifiers.

Choose one retained H per distinct residue modulo M. There are
$\gg\min(M,sN_0^2)$ such residues since the full interval meets each
residue at most $1+sN_0^2/M$ times. For two representatives H and J
with the same pair
$$
(E_H,T_H\bmod R)
$$
we get $z_H-z_J\in (K b(B))^{-1}\mathbb Z[1/6]$ by (2). Indeed
$q^{T_H-T_J}-1$ is in $b\mathbb Z[1/6]$. Both states have
denominators prime to six, so their difference belongs to
$(K b(B))^{-1}\mathbb Z$. By (3) it is zero for large indices. But
different boundaries modulo M have distinct states by primitivity.
There are at most $(2C_2+1)R$ possible pairs, which proves the
claimed lower bound.

## The cost of the reduced denominator

Choose a basis of
[[theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/translations|the exponent lattice in L15512]],
with integer representative sequences $U_1,\ldots,U_m$. Write
$\mu_+=Q/P$ in lowest Laurent terms. For a primitive direction v in
P put $U_v=v\cdot(U_1,\ldots,U_m)$, oriented to have
$$
w_v=\lim aU_v/F>0 .
$$
By
[[theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/directions|the direction argument of L15512]]
the factors of P are univariate polynomials in $X^v$ with nonzero
constant term. In the notation of
[[theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/poles|the root formula (19) of L15512]],
every root has form $\zeta q^{k_i}$ with $k_i$ rational and $\zeta$
a root of unity. The transverse slope is zero. The simple-fraction
description in
[[theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/returns|the progression argument in L15512]]
shows there are no multiplicities in the reduced denominator, since
each individual binomial is squarefree.

Form a group i for each pair $(v,k_i)$ occurring in P, and write
$P_i(X^v)$ for the product of those factors, with primitive integer
coefficients. This is over the rationals since all conjugates of a
root have the same modulus. Set
$$
e_i=\deg P_i,\qquad u_i=e_i w_v .
$$
For a positive integer t clearing the $k_i$ and the orders of the
roots of unity, the group polynomial divides $1-q^{-t k_i}Y^t$ in
the variable $Y=X^v$.

**Lemma 2.** We have $\log b/F\to\beta\sum_i u_i$.

**Proof.** Absorb Laurent units and constants into Q, so
$P=\prod_i P_i(X^v)$ with the direction v for each i. Evaluation at
$X_j=q^{U_j}$ gives exactly the difference of the rotated state and
$x_B$ by
[[theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/poles|the evaluation (12) of L15512]].
Subtraction of the fixed rational $x_B$ changes the logarithm of the
reduced denominator by $O(1)$. At two and three this difference is
integral.

The integers $B_0^{e_i U_v}P_i(q^{U_v})$ have logarithmic absolute
values $e_i U_v\log B_0+O(1)$. At any fixed finite set of primes the
total logarithmic contribution is $o(F)$ by the first-polynomial
estimate in
[[theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/poles|the proof of L15512 at a single factor]]
applied to each irreducible factor. Outside a fixed finite set
containing two, three and all coefficient denominators, the
evaluated numerator is integral locally. Cancellation of each
irreducible denominator factor against it has logarithmic size
$o(F)$, as in the imbalance argument of
[[theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/returns|the progression argument in L15512]].
To be explicit, change lattice basis to put v first and clear
Laurent monomials in Q. The factor $f(X_1)$ and the cleared Q are
coprime, also over the algebraic closure by conjugacy, and
$f(0)\ne0$. A constant numerator after clearing is immediate.
Otherwise apply
[[../library/levin_2019_gcd_vojta_blowups/outside_s|Levin’s Theorem 3.2 outside the fixed places]].
The basis points are in a fixed finitely generated subgroup, have
logarithmic heights $O(F)$ and eventually avoid any fixed finite
list of proper translates. Indeed every nonzero integral combination
of the basis sequences tends in absolute value to infinity. The
cleared monomials are units at the places under consideration. This
proves the cancellation estimate. Summing the bounds, and using
$\log B_0=a\beta$, gives the claim.

**Lemma 3.** There are at least two groups. If $d/\sqrt n\to\infty$
there are at least three.

**Proof.** The reduced denominator is nonconstant. Write
$R=\operatorname{ord}_b(q)$, the multiplicative order modulo b. For
each group put $V_i=tU_v-tk_i$, a positive integer of order F. By
the simple fractions in
[[theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/returns|the progression argument in L15512]],
using the common t, we have
$$
b\mid K(B_0^L-A_0^L),\qquad L=\operatorname{lcm}_i V_i
$$
for a fixed K. Indeed the evaluated fractions have denominators away
from two and three dividing fixed multiples of
$B_0^{V_i}-A_0^{V_i}$, and addition uses their least common
multiple. Thus $R\le K L$ by reducing modulo $b/\gcd(b,K)$ and
counting lifts of one. By the preceding order bound, for each fixed
integer $s\ge1$, $R\gg\min(n,sF^2)$ with a constant independent of s
after extraction. Since $n/F=d\to\infty$, one group is impossible.
If $n/F^2\to\infty$, then $R/F^2\to\infty$, so two are impossible as
well.

## Counting separated edits

**Lemma 4.** For the origin selected above,
$\sum_i 1/u_i\le 1+\varepsilon$.

**Proof.** By
[[theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/directions|the univariate decomposition in L15512]]
decompose the series by primitive direction v. For a given direction
write $Y=X^v$ and group the monomials in the numerator by coset
modulo $\mathbb Z v$. Partial fractions split each resulting
univariate series by the polynomials $P_i$ for that direction. Thus,
aside from a finite Laurent polynomial, we have finitely many
progressions of classes
$$
B'+jU_v,\qquad j\ge0,
$$
with at most one such progression per coset per direction. Here $B'$
is an integer representative sequence for the initial class. We can
ignore finitely many intersections between different directions
since each pair meets at most once. Index the contributions on each
progression using the representatives $B'+jU_v$, including any
constant offsets in the coefficients.

For each i at least one progression has an infinite contribution
from $P_i$, since otherwise the group could be cancelled from the
reduced denominator. Choose one such progression per group. The
coefficient sequence for that group satisfies the recurrence with
denominator $P_i$, after its numerator has ended. Since
$P_i(0)\ne0$, no $e_i$ consecutive coefficients can then vanish.
Consequently, counting separately the nonzero contributions of
different groups even on one progression, the number through weight
L is at least
$$
L\sum_i \frac1{e_i w_v}-O(1).   \tag{4}
$$

We verify that such multiplicity really costs separate edits. Take
one progression and one residue class of j modulo t. Write
$j=tJ+j_0$. Since $P_i$ divides $1-q^{-tk_i}Y^t$, the combined
coefficient there, for large J, is
$$
\sum_{i\in I} b_i q^{-t k_i J}
$$
with $b_i\in\mathbb Q^\times$ fixed and the $k_i$ distinct. Include
all groups contributing on this residue, whether or not the
progression was the chosen one for them. If I is nonempty the sum is
nonzero for all large J, by dominance of one term. In particular the
class contains actual defects.

Fix an integer H. At any such class with at most H original defects,
the coefficient identity is of the form
$$
\sum_{i\in I} b_i q^{-t k_i J}
=\sum_{\nu=1}^{h'} c_\nu q^{r_\nu}\lambda^{E_\nu},
\qquad h'\le H .   \tag{5}
$$
Here $r_\nu$ is the eventual constant offset of the defect exponent
from $B'+jU_v$. The right hand coefficients $c_\nu$ come from the
fixed tile list. Partition the resulting vanishing relation into
minimal vanishing subsums. Now
[[../library/evertse_schlickewei_schmidt_2002_linear_equations_multiplicative_group/theorem_1_1|the unit equation theorem of Evertse, Schlickewei, and Schmidt]]
gives a fixed finite set for all ratios in a part, uniformly in J
for this H. Two different left terms cannot be in one part when J is
large, since their ratio has nonzero exponential rate. Hence each
left term pairs in its part with at least one right term. For that
right term
$$
r_\nu+t k_i J=O_H(1)
$$
by multiplicative independence of $q,\lambda$ and the finite
coefficient lists. For large J these selected defect exponents are
therefore separated by arbitrarily large fixed constants. As a
single tile changes the exponent by a bounded amount, their letter
positions are more than $2(5l+4)$ apart once J is large enough. By
Lemma 1 each requires a distinct mark.

There are $O_{\varepsilon,B}((1+L)/H)$ classes with more than H
defects through weight L. Omitting these loses at most $O((1+L)/H)$
demands in (4), with the number of groups now fixed. The initial
exceptions for each progression and residue cost $O_H(1)$. For each
fixed H and L, all selected classes are realized together in the
words for sufficiently large sequence indices. Distinct classes are
separated by letter distances tending to infinity. No mark is
charged twice. All charged marks lie ahead of the origin within
$(L+1)F$ letters, by the positive weights and the chosen rescaling.
This interval is shorter than a lap eventually. By Lemma 1 we
conclude
$$
L\sum_i 1/u_i-O_H(1)-O((1+L)/H)
\le (1+\varepsilon)(L+1).
$$
First let L tend to infinity, then H. This proves the lemma.

If there are r groups, Lemmas 2 and 4 give
$\lim\log b/F\ge \beta r^2/(1+\varepsilon)$. Take a subsequence
approaching the lower limit before this argument, and let
$\varepsilon$ decrease to zero. The result follows from Lemma 3.

## Independent transpositions

Let $r=2$ or $r=3$. Choose the first r members of $P,P+2,P+4$ for
odd $P\to\infty$. These numbers $p_i$ are pairwise coprime. Put
$M=\prod_i p_i$. In $B^{rM}$ number the copies of B from zero. For
$0\le i<r$ mark the copies with index $i\bmod rp_i$. In every marked
copy interchange the same adjacent pair of unequal letters of B.
This makes sense for every mixed B. The resulting length is $n=rlM$
and the number of marks is $J=\sum_i M/p_i$.

Every cyclic period of the result is a multiple of l for large P.
Indeed a nonaligned rotation of $B^{rM}$ differs from it at least
once per copy by primitivity of B, and $4J=o(M)$ bounds the total
changes on both sides of a comparison. In copy units a period
preserves the marked set. The counts in residue classes modulo r are
all distinct, so the period must be divisible by r. Each class then
forces divisibility by $rp_i$. This proves primitivity.

We have $d\le2J$. Also $d\gg J$. To see this, all but $o(J)$ marked
copies are at distance at least four copies from any other mark. For
two different schedules and any fixed offset of at most three
copies, the number of pairs at that offset is at most $M/(p_i p_j)$
by the Chinese remainder theorem. The same schedule cannot give such
a pair. Each isolated changed copy with its two unaltered neighbors
requires an edit inside these three copies, since a complete
unchanged neighbor fixes the phase of B. These intervals are
disjoint, and at most one is split by a rotation cut.

In the formula for $x_W$ each swapped copy changes only its own
numerator terms, since all copy weights are preserved. Subtract the
unchanged point, add the single-schedule increments and restore the
unchanged point. Its denominator divides every single-schedule
modulus because B is repeated an integral number of times. Each
single schedule has period $rlp_i$, and hence
$$
\log b\le\sum_i\log |2^{rlp_i}-3^{r k(B)p_i}|
\le \beta rl\sum_i p_i .
$$
This gives
$$
\frac{d\log b}n
\le 2\beta \Big(\sum_i 1/p_i\Big)\Big(\sum_i p_i\Big)
\longrightarrow 2\beta r^2
$$
as an upper bound. Here $d\asymp P^{r-1}$ and $n\asymp P^r$, as
required for the two cases. Replacing the comparison word by a fixed
power changes d by a bounded amount. This proves the two upper
examples.

## The sum of distance and logarithmic denominator

For this last assertion, bounded $(d+\log b)/\sqrt n$ forces
$d=O(\sqrt n)$ and $d\to\infty$ by the bounded-distance estimate of
[[theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/_index|L15512]].
The inequality $d+\log b\ge2\sqrt{d\log b}$ now gives the stated
lower bound.
