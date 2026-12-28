---
name: theory/g1_tower/L15945_plateau_bands_and_repeated_contexts/_proof
desc: |
  Separate the layers of a carry at two by reducing at
  three. Combine disjoint matching intervals by the gaps
  in their ternary valuations. Recover digits from tiles.
tags: []
sources: []
created: 2026-12-27T07:43:02Z
updated: 2026-12-27T07:43:02Z
---

# theory/g1_tower/L15945_plateau_bands_and_repeated_contexts/_proof

***

For [[theory/g1_tower/L15945_plateau_bands_and_repeated_contexts/_index|L15945]]
use the notation there. Put $C=D-2^d$, $g=D/A\in(4,8)$,
$U_i=2^{B_i}$ and $Y_i=U_iX_i$. An odd step multiplies
the site plus one by $3/2$. Including the halvings gives
$$
 A2^{b_i}X_{i+1}=DX_i+C,\qquad AY_{i+1}=DY_i+CU_i. \tag{1}
$$
Thus $X_{i+1}>2X_i$, $X_{i+1}+2<g(X_i+2)$ and
$$
 g^iX_0\le Y_i<g^i(X_0+2).
$$
Indeed the extra terms after division by $g^i$ sum to
at most $(C/D)\sum_{j\ge0}(2/g)^j<2$. This also applies
from any later head with the counts restarted there.

## 1. Fixed forms

Use the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|rational Subspace Theorem]]
with $|p|_p=1/p$. Suppose nonzero integer vectors of fixed
dimension have maximum norm at most $2^{O(s)}$ as
$s\to\infty$. At infinity, two and three choose fixed
independent rational linear forms, a full set at each place.
If the product of all absolute values is at most
$2^{-\eta s}$ for fixed $\eta>0$, a fixed nontrivial
rational relation holds on a subsequence. Indeed this is
a negative power bound in the maximum norm, so finitely
many proper rational subspaces suffice. In dimension
one the product is bounded below by a positive constant
since $|z||z|_2|z|_3\ge1$ for nonzero integers.

We need a consequence for nonzero integer coordinates
$x_i=2^{e_i}w_i$ with integer $0\le e_i=O(d)$,
$w_i$ integral and
$\prod_i|w_i|\le2^{(\alpha-\eta)d}$. A fixed integral
linear form divisible on this vector by $D$ must vanish
for large $d$. Otherwise replace one coordinate with
nonzero coefficient at three by this form. With coordinate
forms elsewhere the product is at most
$3^{-d}\prod_i|w_i|$. Apply the preceding argument with
$s=d$. On the recurrent subspace eliminate a coordinate
from the form and clear fixed denominators. The new
integral form is still nonzero on the subsequence and
divisible there by $D$. The product bound survives
deleting the coordinate. This contradicts induction
down to dimension one.

## 2. A collision at controlled rows

Assume the column bound of (a) fails along a sequence
$d\to\infty$. Fix an integer $p$ with $p\delta/2>W+2$.
For each $\ell$ write $m$ for the minimum subtracted in
$e_i$. For each group test all rows supported on it with
entries
$$
 2^{e_i-E_G+B_{i-\ell+k}-B_{i-\ell}},
 \qquad -h\le k<\min(p,\ell).
$$
Set the entry to zero for $i-\ell+k<0$. All indices
used are at most $N$, and each Euclidean norm is at most
$2^p N_G$.

Give each column an independent uniform integer digit
$0\le z_i<2^{\lfloor\beta d\rfloor}$. At least half of
all lists give each tested scalar product within
$d2^{\beta d}$ times its row norm of its mean. Indeed
each centered digit is symmetric with absolute value
at most $2^{\beta d}$. For a unit row the exponential
moment at real $\lambda$ is bounded by
$\exp(\lambda^2 2^{2\beta d}/2)$ by independence and
$\cosh u\le\exp(u^2/2)$. Markov's inequality at
$\lambda=\pm d2^{-\beta d}$ gives failure at most
$2\exp(-d^2/2)$ per row, with $O(M)$ rows.

Two retained lists agree on the nonnegative integer
$\sum_{i\in S}z_i2^{M-f_i}Y_i$. By (1) the integer has
at most $(K+4)M+O(d)$ bits. The log number of retained
lists is at least
$\lfloor\beta d\rfloor(K+5)M/(\beta d)-1$.
Write $w$ for their difference and $\ell$ for its first
nonzero index. Use the groups at this $\ell$. Denote the
tested products on $w$ by $W_{kG}$. Then
$$
 |W_{kG}|\le 2^{p+1}d2^{\beta d}N_G,\qquad
 \prod_{G:W_{kG}\ne0}|W_{kG}|
 \le 2^{(\alpha-\delta/2)d}. \tag{2}
$$
The last bound uses $q\beta<\delta/2$. For $k\ge0$
all the products $W_{kG}$ are integral.

## 3. The carry at the first disagreement

In sums below take $i\in S$, $i\ge\ell$ and put
$v_i=w_i2^{-f_i-m}$. For $0\le j\le\ell$ define
$$
 c_j=C^{-1}\sum_i v_iY_{i-j}.
$$
Here $c_0=0$. Both $C c_j$ and $\sum_i v_iU_{i-j}$
are integral because $B_{i-j}\ge B_{i-\ell}$.
By (1),
$$
 Dc_j=A c_{j-1}-\sum_i v_iU_{i-j}\quad (1\le j\le\ell).
$$
Thus $c_j$ is integral by induction and $(C,D)=1$.
Unrolling gives
$$
 |c_\ell|\le D^{-1}\sum_i |w_i|2^{e_i}
               \sum_{k=0}^{\ell-1}(2A/D)^k
 \le 2^{(W+2)d}.
$$
We show $c_\ell=0$ without requiring small intermediate
carries.

For $\ell>0$ unroll the last $\min(p,\ell)$ steps.
If $\ell<p$, multiply the resulting identity by
$D^{p-\ell}$ and use $c_0=0$. In both cases
$$
 x_0+\sum_{k,G}x_{kG}\equiv0\pmod{A^p},\qquad
 x_0=D^pc_\ell,\quad
 x_{kG}=A^kD^{p-1-k}2^{E_G}W_{kG}, \tag{3}
$$
where $0\le k<\min(p,\ell)$. Suppose $x_0\ne0$
infinitely often. Drop zero coordinates and fix the
pattern along a subsequence.

No fixed rational relation involving $x_0$ can recur.
Indeed clear denominators and take the largest $k$
present besides $x_0$. Divide by $D^{p-1-k}$ and reduce
modulo $D$. Since $A$ is a unit there, the combination
at this $k$ of $2^{E_G}W_{kG}$ vanishes modulo $D$.
Section 1 and (2) make it zero as an integer. Removing
one layer at a time leaves $x_0$ alone, impossible.

Among the other coordinates discard one by substitution
whenever a fixed rational relation recurs, each time
passing to the subsequence of equality. After finitely
many steps the remaining vector has no recurrent relation.
At two replace its first coordinate by the sum in (3)
after substitution, multiplied by a fixed common denominator.
This is an independent replacement as the first coefficient
is nonzero. Keep all other coordinate forms at two and
use coordinate forms at infinity and three. The product
is bounded by
$$
 \ll |c_\ell|A^{-p}\prod_{k,G:W_{kG}\ne0}|W_{kG}|
 \le 2^{(W+2-p\delta/2)d+O(1)}.
$$
Indeed the powers of two and three in the remaining
coordinates cancel, and dropped nonzero integer factors
in this upper bound are at least one. Each coordinate
is $2^{O(d)}$. Section 1 forces a recurrent relation,
a contradiction.

## 4. Continue through the change of depth

Let $P_t$ be the head of preceding block $t$, $P_0=X_0$.
Then
$$
 2^{a_t}P_{t-1}=D3^{-r_t}(P_t+1)-2^{d-r_t}.
$$
With $s_t=A2^{-a_t}$, $u=2^{a-d}$, put $L_0=1$, $K_0=0$,
and set
$$
 \begin{aligned}
 L_t&=s_t3^{-r_t}L_{t-1},&
 U_{-t}&=s_t2^{-r_t}L_{t-1}-uK_{t-1},\\
 K_t&=L_t-U_{-t},&
 Y_{-t}&=L_tP_t+K_t .
 \end{aligned}
$$
Substitution gives (1) for $i=-t$. These coefficients
$L_t,K_t,U_{-t}$ are polynomials in $u$ of degree at
most $t-1$ from a fixed finite list. For $t\ge2$ the
coefficient of $u^{t-1}$ in $U_{-t}$ is
$s_1(2^{-r_1}-3^{-r_1})\ne0$.

Choose a fixed integer $J>0$ clearing all polynomial
denominators. At step $1\le t\le h$ multiply the head
and forcing sums with coefficients $v_i$ at indices
$i-\ell-t$ by $2^hJ$. They are integral. For nonnegative
indices the count drops by at most $h$. At negative
indices $B_{i-\ell}\le h$ gives $h-f_i-m\ge0$.
If the previous head sum vanishes, (1) and $(C,D)=1$
make the scaled forcing sum divisible by $D$.

The ordinary part of that sum consists of
$2^{E_G}(2^h J W_{-t,G})$ with the parentheses integral.
Each negative index contributes terms with exponent
$$
 h-f_i-m+j(a-d),\qquad 0\le j\le t-1-(i-\ell),
$$
and integer coefficient $O(2^{\beta d})$. All exponents
are nonnegative and $O(d)$, since $-f_i-m\le e_i$.
There are at most $h(h+1)/2$ extra terms. By (2) and
the group hypothesis the log product of the absolute
nonzero coefficients is at most
$$
 \big(\alpha-\delta+(q+h(h+1)/2)\beta\big)d+O(\log d).
$$
Section 1 makes the sum zero, and hence the head sum
vanishes too. Starting from $c_\ell=0$ proves this
through step $h$.

Yet at step $h$ the leading term from $i=\ell$ has
magnitude $\gg 2^{-f_\ell-m}|w_\ell|u^{h-1}$.
Here $-f_\ell-m=e_\ell\ge0$. All lower terms from
negative indices together are smaller by a factor
$O(2^{\beta d}/u)$ by monotonicity of $f$. The ordinary
part is $O(d2^{(W+1/2+\beta)d})$ by (2) since
$2^{E_G}N_G\le2^{Wd}\sqrt{M+1}$. Both are negligible
by the choice of $\beta$. This contradiction proves
the column bound.

## 5. Selecting columns

Take $f_i=\lfloor\rho i\rfloor$. At row $\ell$ the
unshifted exponents differ from the discrepancies at
$i-\ell$ by $-\rho\ell$ plus a rounding error below one.
For the first band assertion the total discrepancy range
is at most
$$
 d\sum_j\omega_j + m(Rd+2)+2q
$$
with $q$ the number of bands plus $m$. Indeed consecutive
values differ by at most one. Enlarging each occupied
band and each exceptional image interval by one on both
sides gives connected coverage of the range. Choose
$W>\sum_j\omega_j+mR$ and then $h$ as in (a).

For small fixed $\eta>0$ select columns with residues
below $\eta d$ modulo $\lceil(R+3)d\rceil$. Each shifted
exception meets at most one cluster of selected indices,
so its exponent range is at most $\eta d+1$ and its size
$O(d)$. Assign exceptions first, then group by band,
assigning overlaps once. Since $\log N_G$ costs at most
the exponent range plus half the log size,
$$
 \sum_G\log N_G
 \le d\left(\sum_j(\omega_j+1/2)+m\eta\right)+O(\log d).
$$
Choose $\eta$ to leave fixed positive slack. The selection
retains a fixed fraction of the indices, giving the claim.
For one band and no exceptions one may take
$\omega_1<W<\alpha-1/2$, since $3(\alpha-1)>\alpha$.

For the boundary assertion use residues below $\eta d$
modulo $Q$. Each difference $i-\ell$ lies within $\eta d$
of a boundary in $[0,N]$. The enlarged bands have widths
$(\omega_j+2\eta)d$ by unit increments. Take
$W>W_0+2\eta$ and choose $\eta$ small enough to preserve
the slack. At least $N\min(1,\eta d/Q)$ indices remain.
This gives the second estimate.

## 6. Matching intervals

Take a fixed number of length-$L$ windows starting at
$s_j$ with $\log X_{s_j}\le H$. Restart the counts at
each window, $B_j(t)=B_{s_j+t}-B_{s_j}$. For a nonzero
integer vector $c$ with $\log\|c\|_1=O(L)$ put
$$
 Z_t=\sum_j c_j2^{B_j(t)}X_{s_j+t},\qquad
 F_t=\sum_j c_j2^{B_j(t)}.
$$
If starts are separated by at least $\log\|c\|_1+3$
then $Z_t\ne0$ throughout. By (1) after division by
$g^t$ the largest start with nonzero coefficient
dominates all earlier terms, since $X_i+2\le3X_i$
and successive heads more than double.

Under this spacing assumption, suppose $F_t=0$ on at most
$m$ disjoint integer intervals in $[0,L)$ of combined
length $G$, with $m$ fixed. Then
$$
 H\ge aG-o(dL)\qquad(d\to\infty). \tag{4}
$$
Otherwise take $aG-H\ge\eta dL$ along a sequence with
fixed $\eta>0$. Discard intervals shorter than
$\eta L/(4m)$, losing at most $\eta dL/2$ in $aG$.
Use $G$ now for the retained length. At least one
interval remains. Let $u$ be the first retained index
and $v$ one past the last.
Combine adjacent intervals. For the gaps $[p,q)$ between
them, (1) gives
$$
 \begin{aligned}
 A^{v-u}Z_v&=T_0+\sum_{[p,q)}T_{pq},\\
 T_0&=D^{v-u}Z_u,\qquad T_{pq}=A^{p-u}D^{v-q}E_{pq},\\
 E_{pq}&=C\sum_{t=p}^{q-1}A^{t-p}D^{q-1-t}F_t.
 \end{aligned}
$$
Here $\log|Z_u|\le H+O(L)$, and for nonzero $E_{pq}$
we have $\log|E_{pq}|\le(q-p)\log D+O(L)$ since
$|F_t|\le2^L\|c\|_1$.

Keep the nonzero coordinates $T$, fixing their count
on a subsequence. Use coordinate forms except at two,
where the first form is their sum. As in (3) the product
is bounded by
$$
 A^{-(v-u)}|Z_u|\prod_{E_{pq}\ne0}|E_{pq}|
 \le 2^{H-aG+O(L)},
$$
using $\log D-a<3$. The coordinates are $2^{O(dL)}$,
so Section 1 with $s=dL$ forces a fixed rational
relation. But
$$
 \nu_3(T_0)\ge d(v-u),\qquad
 d(v-q)\le\nu_3(T_{pq})\le d(v-p)+O(L).
$$
Successive ranges are separated by at least
$d\eta L/(4m)-O(L)$. Thus in any such relation the
last participating term has uniquely least valuation
for large $d$, impossible. This proves (4).

## 7. Hamming balls

Take $k$ integral by rounding down. Choose a fixed
integer $J>\max(2,8(k+1)/\epsilon,k)$. For $L<J$,
identical words would make the two starting heads equal
modulo $A^L$ by iterating (1) and inverting $D$.
Their difference is nonzero and smaller in absolute
value than $A^L$, so there are at most $2^J$ starts.

For $L\ge J$ divide the center into $J$ bins of lengths
differing by at most one. Group windows by the subset
of bins containing errors, of size at most $k$. Within
one group remove these bins. At most $2kL/J$ letters
are lost. The remaining at most $k+1$ intervals have
common words. At their left endpoints $t$ impose the
equations $F_t=0$ on $r=k+2$ windows. Each equation
persists throughout its interval. Dividing each row by
its least power of two gives entries at most $2^{2k}$
since all counts differ from the center count by at most
$k$. A minimally dependent set of columns gives a nonzero
integer solution with $\|c\|_1\le r!2^{2k(r-1)}$.
Indeed take signed maximal minors on independent rows
of this column set and extend by zeros.

An unbounded group size along a sequence $d\to\infty$
therefore supplies $r$ starts with the required constant
spacing by greedy selection. But $a<2d$ gives
$aG-H>\epsilon dL/2$, contradicting (4). There are
at most $2^J$ groups, proving (b).

On the fixed schedule fewer than $2M$ blocks have
elapsed through the current depth. Thus $H=6M+O_x(1)$
suffices by (1) from the initial seed $x$. Set
$t=\lceil4M/d\rceil$, so $at-H\ge0.05dt$ eventually.
Take $z=\lfloor L/t\rfloor\ge1$ full chunks of length
$t$. Since $t\le5M/d$ eventually, the total error
per copy is at most $10cz$. At least half the chunks
have at most $20c$ errors. Some fixed chunk therefore
works for at least half the starts. Apply (b) to this
chunk, whose starting positions are distinct.

## 8. Past and future

A common past word of length $l$ gives equal heads
modulo $D^l$ by (1), since the powers of two are units.
A common future word of length $r$ gives equal heads
modulo $A^r$. On a cycle in the bipartite graph, including
a pair of parallel edges, alternate signs on the heads.
Pairing at each past vertex and then at each future
vertex makes the signed sum divisible by $D^lA^r$.
But its largest head exceeds the sum of all smaller
heads and the total is below $2X_m$, a contradiction.

For the tile assertion write the law of tile $F$ of
weight $b$ as $A^t2^bX_{j+t}=D^tX_j+C_F$.
For a cut $i$ give the intervening weight $u_i$ a
positive sign for future tiles and negative for past
tiles. At distance $j$ in intervening tiles, expansion
of $X_i$ gives the respective contributions
$$
 \begin{aligned}
 -A^{jt}D^{-(j+1)t}2^{u_i}C_F &\pmod{A^{rt}},\\
 D^{jt}A^{-(j+1)t}2^{u_i-b}C_F &\pmod{D^{lt}}.
 \end{aligned}
$$
Indeed each intermediate tile multiplies the later
head by $A^t2^b/D^t$ in the first expansion and the
earlier head by its reciprocal in the second. End terms
vanish. All denominators used are units.

Give each cut a digit $0\le z_i<2^t$. In each group
record $\sum_{i\in g}z_i2^{u_i-\min_g u}$, with at most
$n_g2^{t+w_g}$ values. Equal records give equal sums
$\sum z_iX_i$ modulo both coprime moduli. Each sum
is below $2^t\max_i X_i$ by geometric summation since
successive selected heads grow by more than $2^t$.
Thus the sums agree as integers. The largest differing
digit would dominate the smaller ones by the same
bound. Counting records proves (c).

## 9. Uniform substitutions

At $N=M$ set $T_*=\lceil(K+4)M/a\rceil$. All heads
are below $2^{(K+3)M}$. Suppose the bits are covered
by a concatenation of at most $q$ types of tiles of
length $d\le t\le T_*$, allowing partial end tiles.
Put $k=\lceil T_*/t\rceil$ and use all runs of $k$
consecutive full tiles with the cut at their start.
Then $n=M/t-O(k+1)\gg M/t$, $\log n\le d$, and
$A^{kt}\ge2^t\max_i X_i$ for large $d$. At distance
$j$ we have $w_g\le jt$ and at most $q$ groups.
Part (c) gives $n\ll q k^2$, so
$q\gg_K d/(T_*/t)$.

If $p\ge d^2$ the conclusion follows directly. Otherwise
use the largest power $t$ of $p$ at most $T_*$.
Then $t>T_*/p>d$ eventually. The corresponding level
of the substitution supplies the tiles just used.
At the next length $u=pt>T_*$ each full tile inside
the plateau is distinct. A repetition would give equal
heads modulo $A^u>2^{(K+3)M}$. Thus $q\ge M/u-2$,
also true if that level is absent since then $u>M$.
Since $q\ge1$, this gives $q\gg M/u\gg_K d(T_*/t)/p$.
Multiplication proves $q\sqrt p\gg_K d$.
