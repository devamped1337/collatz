---
name: theory/models_computation/tao_power_rate/L16123_words_in_coprime_powers/_proof
desc: |
  Pack digit changes in pairs of rows using the rational
  Subspace Theorem. An entropy argument gives a finite
  family of rational exceptions to a word test. Clearing
  their denominators converts changes into word occurrences.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16123_words_in_coprime_powers/_proof

***

Proof of [[theory/models_computation/tao_power_rate/L16123_words_in_coprime_powers/_index|L16123]].
Write $\theta=\log_A B$, $C=\max(1,\theta)$, and use base-$A$
logarithms. The argument in Sections 1–3 adapts the two-row
packing of L15407 and L15425 to ordinary digit changes. It
needs only the following
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|rational Subspace Theorem on page 741 of Corvaja and Zannier]].
In each fixed dimension at least two choose a basis of rational
linear forms at each of infinity and the primes dividing $AB$.
Nonzero integer vectors on which the product of the local
absolute values of these forms is at most the max norm to a
fixed negative power lie in finitely many proper rational
subspaces. Normalize $|p|_p=p^{-1}$. Section 4 gives the
additional entropy input for prescribed words.

## 1. Long gaps between nonzero entries

Here is a consequence of the Subspace Theorem. For a bounded
number $d$ of integer entries take
$$
 0=t_1\le\cdots\le t_d\le t_{d+1}=l,\qquad
 v_i=A^{t_i}B^{h_i}u_i,\quad |u_i|\le A^{H_i},
$$
with nonnegative integral $t_i,h_i$, integral $u_i$, $H_i\ge0$,
and $h_i=O(l)$. Require $v\ne0$ and $A^l\mid P_d$ for
$P_i=\sum_{j\le i}v_j$. Uniformly for fixed bounds on $d$
and $h_i/l$, as $l\to\infty$,
$$
 \sum_i H_i+\sum_{P_i=0}(t_{i+1}-t_i)\ \ge\ l-o(l).
 \tag{1}
$$

Suppose instead that the left side is at most $(1-\eta)l$
along an unbounded sequence with $\eta>0$ and $d$ fixed.
Choose a rational subspace of least possible dimension $r$
carrying such a sequence. Restrict the coordinate forms and
the appended sum, in that order, to the subspace. Let $E$
be the basis selected greedily from the left and $F$ the one
from the right. The difference between their counts through
$i$ equals the dimension of the intersection of the spans
on the two sides of the cut. Indeed the two spans together
have dimension $r$, the left has dimension the count for $E$,
and the right has dimension $r$ minus the count for $F$.
The intersection contains the partial sum form, which is
nonzero whenever $P_i\ne0$. Weighting the cuts by the successive
gaps gives
$$
 \sum_{i\in F}t_i-\sum_{i\in E}t_i
 \ge l-\sum_{P_i=0}(t_{i+1}-t_i).
$$

Use the $E$ values as integer variables. At infinity and
the primes of $B$ use the $E$ forms, whose combined product
is at most $A^{\sum_{i\in E}(t_i+H_i)}$. At the primes of $A$
use $F$, giving at most $A^{-\sum_{i\in F}t_i}$ including
the appended sum when selected. Thus the product is at most
$A^{-\eta l}$ while the max norm is at most $A^{O(l)}$.
At $r=1$ this contradicts the product formula, since the
change of basis has fixed nonzero rational coefficient.
For $r\ge2$ the Subspace Theorem puts a subsequence in a
smaller fixed rational subspace, again impossible.

## 2. Two rows near a digit change

Index rows by nonnegative exponents $n$ with $y_n=qB^n$.
A base-$A$ integer here means compatible residues modulo
all $A^j$, with the usual digits $d_i$ of its least
nonnegative residues, $i\ge0$. In each row mark all $i$
where
$$
 c_i=d_{i-1}-d_i\ne0,\qquad d_{-1}=0.
$$
Let $S_n$ be the mark set. The series with digits $c_i$
represents $(A-1)y_n$ modulo every $A^j$.

Compare rows $n$ and $n+d$, $d>0$, with primes denoting
the second row. For $D=\theta d$ put $H=\lceil4D\rceil$.
The integers
$$
 z_i=A^{-i}\sum_{k<i}A^k(c'_k-B^d c_k)
$$
satisfy $z_0=0$, $|z_i|\le1+B^d$, and
$A z_{i+1}=z_i+c'_i-B^d c_i$.

Fix an integer $P\ge16$. Around any mark $j$ of either row
take the union of marks in
$[\max(0,j-H),j+H)$. Group consecutive marks while their
gap is at most $D/P$. For sufficiently large $D$ depending
only on $A,B,P$, the sum of group spans exceeds $D/10$.

To prove this, move the left endpoint to the last zero
of $z$ from there through $j$, if present, and the right
endpoint to the first zero after $j$ up to and including
$j+H$, if present. Denote the result by $[s,s+l)$. It
contains $j$ and has no interior zero. Regroup within it.
The sum $W$ of spans cannot increase. We have
$$
 A^l z_{s+l}=z_s+\sum_{k<l}A^k(c'_{s+k}-B^d c_{s+k}).
 \tag{2}
$$
If either endpoint has nonzero $z$, then $l\ge H$ since
$z_0=0$. Otherwise the primed digit sum equals $B^d$ times
the unprimed one. Each sum containing a mark is nonzero by
reduction modulo $A$ after removing its first power of $A$.
Thus the primed sum has magnitude at least $B^d$ and less
than $A^l$. In all cases $D\le l\le2H$.

Use (1) on the right of (2). Start with $z_s$ at time zero,
even if it vanishes. For each group at local indices $[u,v]$
enter its two digit sums separately at time $u$, keeping
the factor $-B^d$ on the unprimed one. The quotients after
removing the powers of $A$ and $B$ have magnitude at most
$A^{v-u+1}$. There are $O(P)$ entries since groups are
separated by more than $D/P$. At least one entry is nonzero.
Before any group at $u>0$ the prefix is $A^u z_{s+u}\ne0$.
If the total vanishes the last position must be marked, or
the preceding $z$ would also vanish. Hence the loss from a
zero prefix is at most $W+1$ at the last gap and zero on
all other positive gaps. The left side of (1) is at most
$$
 D\,\mathbf1_{\{z_s\ne0\}}+3W+O(P).
$$
The first term is at most $l/4$. If $W\le D/10$, this
contradicts (1) for large $D$ with $P$ fixed.

## 3. Counting rows with few changes

Consider any subset of exponents in a half-open interval
of length $M\ge2$. If a bounded closed interval $I$ meets
every $S_n$, extend it at both ends by $10CM$ to get $I^+$.
We claim uniformly that
$$
 \sum_n \frac{1}{\#(S_n\cap I^+)}\le M^{o(1)}.
 \tag{3}
$$
For fixed $P\ge16$ split each exponent interval into $P$
equal children repeatedly until the length is at most one.
At level $k$ the length is $s_k=M/P^k$. Start with $I_0=I$,
enlarging by $5Cs_k$ each way to get $I_{k+1}$. All these
intervals lie in $I^+$. Let $N_n(k)$ be the maximum size
of a $20Cs_k$-separated subset of $S_n\cap I_k$. It starts
positive and never decreases.

In one parent of length $s=s_k$ put
$g_n=N_n(k+1)/N_n(k)$. Provided $\theta s/P$ exceeds the
threshold of Section 2, two indices distance $d$ apart in
that parent satisfy
$$
 \max(g_n,g_{n+d})\gg_{A,B} Pd/s.
 \tag{4}
$$
For $d<s/P$ use $g_n\ge1$. Otherwise center the windows of
Section 2 on a maximum old packing in the row with larger
$N_n(k)$ of the two. They extend by at most $5Cs$ each way,
lie in $I_{k+1}$, and are separated by at least $10Cs$.
In one window take a maximal $r$-separated subset of the
union of marks, $r=20Cs/P$. Intervals of radius $2r$ about
its points cover the group spans, since the internal gaps
are at most $D/P\le r$. Thus at least $D/(40r)$ points
are selected. Assign each point to one row containing it.
Sum over the windows. The sum of the two new packing numbers
is at least the old maximum times $D/(40r)$, proving (4).

Give every occupied child the minimum $g_n$ of its indices.
For $u\ge1$ those with minimum at most $u$ number $O_{A,B}(u)$,
because (4) confines witnesses to an interval of length
$O_{A,B}(us/P)$. Summing by powers of two up to $P$ and
using at most $P$ children beyond gives a sum of reciprocal
minima at most $C_1\log(2P)$ with $C_1$ independent of $P$.
At the bounded number of bottom levels where the threshold
fails use $P$ instead. Give the root mass one and each child
its parent's mass divided by its minimum. Each final cell
contains at most one exponent and has mass at least
$N_n(0)/N_n(k_{\rm final})\ge1/\#(S_n\cap I^+)$.
The total is bounded by
$O_{A,B,P}(1)(C_1\log(2P))^{\lceil\log M/\log P\rceil}$.
Taking $M$ large and then $P$ arbitrarily large proves (3).

We apply this twice. Write $D_m(y)$ for the number of adjacent
changes among the lowest $m$ digits, padded with zeros.

**Low digits.** For $q$ nonzero modulo $A$ every row has a
mark at zero. Partition $0\le n<m$ into a bounded number of
parts of length at most $M=m/(20C)$, enclosing each in an
interval of length $M$. Use $I=\{0\}$. We get
$$
 \sum_{0\le n<m}(1+D_m(qB^n))^{-1}\le m^{o(1)}.
 \tag{5}
$$
In particular at most $m^{1-\epsilon+o(1)}$ rows have
$D_m\le K m^{1-\epsilon}$ for any fixed $K>0$.

For $1\le p\le m^{1-\epsilon}$ let $P_{m,p}$ count unequal
digit pairs at distance $p$ within the truncation.
The residue $(A^p-1)y$ modulo $A^m$ is a sum of at most
$p+P_{m,p}(y)$ signed digits times powers of $A$, by subtraction
before carrying. Adding any one such term modulo $A^m$ changes
the adjacent change count by at most four. Besides its own
position there may be a string of maximal digits turning into
zeros or conversely and one terminal digit. Only pairs touching
the starting and terminal positions can change equality, even
if the carry goes out the top. Apply (5) to $(A^p-1)q$, still
nonzero modulo $A$, since
$$
 D_m((A^p-1)y)\le4(p+P_{m,p}(y)).
$$
This proves the asserted exceptional count for each $p$.

**Interior digits.** Fix a positive integer multiplier $q$ and
a constant $\lambda>0$. Use $m\le n<2m$ and a block of indices
$[v,v+R)$ with $R=\lfloor\lambda m/4\rfloor$, $v\ge0$ a
multiple of $R$, and $v+R\le\theta n$. Every eligible row
has a mark in $I=[v+R/3,v+2R/3]$ for large $m$. Indeed if
there is none on the integer positions $[s,s+t)$ of $I$,
then $t\gg m$ and
$$
 X=(A-1)qB^n,\quad U=\sum_{i<s}A^i c_i,\quad Y=X-U
$$
satisfy $A^{s+t}\mid Y$, $|U|<A^s$ and $X\ge A^{s+t}$.
Use $X,X-Y$ at infinity and the coordinates at every prime
of $AB$. Their product is at most
$(A-1)q A^{-t}$, since $B^n\mid X$. The height is $A^{O(m)}$.
The same Subspace Theorem in dimension two forces a fixed
ratio $Y/X$ on a subsequence, necessarily one. This contradicts
the bounded power of $A$ dividing $X$. Now take parts of
length $M=R/(60C)$ and apply (3). The enlarged interval
lies strictly inside the block, so for each fixed $K$ at
most $m^{1-\epsilon+o(1)}$ eligible rows have at most
$K m^{1-\epsilon}$ internal changes there.

## 4. A finite exceptional set on the circle

Let $T,S$ be multiplication modulo one by $A,B$, respectively.
Here we assume Rudolph's circle entropy statement for this
coprime pair. A Borel probability invariant under both maps
and ergodic for their generated semigroup is Lebesgue or
has zero entropy for both. See the
[[../library/rudolph_1990_x2_x3_invariant_measures/theorem_4_9|circle formulation and its distinction from the lifted theorem]]
for the pair two and three. We use the general circle premise
from the abstract and introduction, printed page 395.

For any nonempty open arc $I$, put
$C_I=\{x:T^i x\notin I\ \text{for all }i\ge0\}$.
It is closed, forward $T$-invariant, and null for Lebesgue
measure by ergodicity of multiplication by $A$. Fix
$0<\alpha\le1$. For all sufficiently large $J$, every
$F\subset\{0,\ldots,J-1\}$ with $\#F\ge\alpha J$ has
$$
 X_F=\{x:S^j x\in C_I\text{ for all }j\in F\}
 \quad\text{finite}.
 \tag{6}
$$

Otherwise take $J\to\infty$ with such infinite sets. Choose
$u,v\in X_F$ with $0<d=(u-v\bmod1)<B^{-J}$ by compactness,
exchanging them if necessary. Use the diagonal actions on pairs.
For $0\le j<J$ set
$$
 k_j=-1-\lfloor\log_A(B^j d)\rfloor,\qquad
 z_j=T^{k_j}S^j(u,v).
$$
These are nonnegative iterates, and $z_j\in C_I^2$ for $j\in F$.
The circle difference of $z_j$ equals
$A^{\{\log_A d+j\theta\}-1}$. Since $\theta$ is irrational,
the phases equidistribute uniformly in the offset by summing
each nonconstant Fourier mode as a geometric progression and
approximating intervals. Thus a weak limit $\eta$ of empirical
pair measures has difference law with density
$1/(x\ln A)$ on $[1/A,1)$. Closedness gives
$\eta(C_I^2)\ge\alpha$.

Take a weak limit $\mu$ as $K\to\infty$ of the averages
of $T^i_*\eta$ for $0\le i<K$. Then $\mu$ is $T$-invariant,
retains at least this mass on $C_I^2$, and has Lebesgue
difference law. Indeed the Fourier coefficients at nonzero
frequencies tend to zero under multiplication by $A^i$ for
the displayed density. Also $S z_j=T^{k_j-k_{j+1}}z_{j+1}$
with $0\le k_j-k_{j+1}\le\lceil\theta\rceil$. Applying $S$
to the double average over $i,j$ changes its integral of any
continuous function of sup norm one by at most
$2\lceil\theta\rceil/K+2/J$. Pass first to $\eta$ at fixed
$K$ and then to $\mu$. Hence $\mu$ is $S$-invariant as well.

The set of jointly invariant probabilities with Lebesgue
difference law is a compact face of the invariant probabilities,
since Lebesgue measure is ergodic for $T$. Maximize mass
on $C_I^2$ there. This upper semicontinuous affine functional
gives another nonempty compact face. Within that face maximize,
successively, integrals of a countable dense family of continuous
real functions. The nested compact faces have a unique common
point $\nu$, which is extreme and hence jointly ergodic.
Indeed an invariant event of intermediate probability would
split it into two invariant probabilities.

Each marginal is jointly ergodic and gives $C_I$ positive
mass. Neither is Lebesgue. The entropy premise gives zero
entropy for $T$ on each marginal. Thus the first $h$ digits
of either coordinate have Shannon entropy $o(h)$ by using
the partition into $A$ equal half-open arcs. The two strings
determine the first $h$ digits of the difference up to one
borrow, so their difference has entropy at most $o(h)+\ln2$.
Its Lebesgue law gives $h\ln A$, a contradiction. This proves
(6).

## 5. From digit changes to prescribed words

Fix a word of length $l$ and take $I$ to be the interior of
its cylinder of length $A^{-l}$. Fix $\alpha$ and any
sufficiently large $J$ as in (6). The $X_F$ are forward
$T$-invariant, so all their points are rational by finiteness.
Let $Q\ge1$ clear the denominators of their finite union.
The compact set
$$
 E=\{x:\{Qx\}\in[A^{-2},1-A^{-2}]\}
$$
misses that union. A finite open subcover for each $F$ gives
an integer $R_0$ such that every $x\in E$ has
$T^i S^j x\in I$ for some $j\in F$, $0\le i\le R_0$, for
every allowed $F$.

Put $y=qB^n$ and $x_s=(y\bmod A^s)/A^s$. A change between
digits $s-1,s-2$ of $Qy$ puts $x_s$ in $E$. In fact the
first two digits of $\{Q x_s\}$ then differ, excluding the
two extreme cylinders. Consider a block of consecutive digit
positions, starting at $v$, and use changes entirely inside
the block with $s\ge v+R_0+l$. This discards at most a fixed
number of changes. A hit of $I$ by $T^i S^j x_s$ gives
the prescribed word in $qB^{n+j}$ at positions
$s-i-1,\ldots,s-i-l$ by reduction modulo $A^{s-i}$.

If at least $\alpha J$ rows among $n,\ldots,n+J-1$ have fewer
than $m^{1-\epsilon}$ copies, let their offsets be $F$.
Each retained change gives a hit for some pair $(i,j)$ with
$j\in F$. At fixed $(i,j)$ distinct $s$ give distinct positions.
Consequently $Qy$ has at most
$J(R_0+1)m^{1-\epsilon}+O(1)$ changes on that block.

For the lowest $m$ positions write $Q=A^e Q_0$ with $A\nmid Q_0$.
Since $q$ is a unit, $Q_0q$ is nonzero modulo $A$. Multiplication
by $A^e$ loses at most $e$ changes at the high end. By (5)
there are at most $m^{1-\epsilon+o(1)}$ such starting exponents
among $0\le n<m$. For a finite list of words divide $\alpha$
by its size and take a common sufficiently large $J$, then
use a union bound. A shift of the run is absorbed in $q$ since
$B$ is a unit. Summing the failures over all $J$-term windows
and dividing by $J$ gives at most
$\alpha m+m^{1-\epsilon+o(1)}+O(J)$ failing rows, counting
the ends separately. Taking $\alpha$ arbitrarily small proves
the uniform $o(m)$ assertion.

For ordinary powers in $m\le n<2m$ take a block as at the
end of Section 3. Use its change estimate at the fixed
integer multiplier $Qq$. The eligible indices form an
interval, so the same averaging costs at most $O(J)$ boundary
indices per block. The ordinary length is $\theta n+O_q(1)$.
Every interval of at least $\lambda m$ digits contains a full
eligible block even after dropping the bounded number of
positions above $\lfloor\theta n\rfloor-1$. Only boundedly
many blocks occur. The union bound over these blocks and
the fixed words proves the simultaneous interior assertion.
