---
name: theory/models_computation/tao_power_rate/L15407_affine_distance_from_rational_digits/digit_packing
desc: |
  At fixed dimension, earliest and latest bases account for
  every nonzero prefix. Comparing two digit rows then bounds
  the sum of inverse support sizes in an exponent cube.
tags: []
sources: []
created: 2026-12-26T08:18:26Z
updated: 2026-12-26T08:18:26Z
---

# theory/models_computation/tao_power_rate/L15407_affine_distance_from_rational_digits/digit_packing

***

This page proves the qualitative local estimate for
[[theory/models_computation/tao_power_rate/L15407_affine_distance_from_rational_digits/_index|L15407]] from the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]].
It gives no rate uniform in growing dimension. Logarithms here
are binary.

## A bounded list of multiples

Fix a bound on the number $d$ of entries, a finite set of odd
primes $\mathcal P$, and constants $C,\eta>0$. Put
$$
 0=j_1\le\cdots\le j_d\le j_{d+1}=l,\quad
 t_i=2j_i,\qquad N=2l
$$
with integral positions. Take integers $m_i\ge1$ supported on
$\mathcal P$, $m_i\le 2^{CN}$, and real $H_i\ge0$. For all
sufficiently large $N$ there is **no** nonzero integer vector $v$
with
$$
 4^{j_i}m_i\mid v_i,\quad |v_i|\le4^{j_i}m_i2^{H_i},
 \quad 4^l\mid\sum_i v_i,\qquad
 \sum_i H_i+
 \sum_{\substack{i\le d\\v_1+\cdots+v_i=0}}(t_{i+1}-t_i)
 \le (1-\eta)N .
 \tag{1}
$$

Suppose otherwise, fix $d$, and choose a rational subspace $U$
of least dimension $r$ containing such vectors for unbounded
$N$. Restrict the coordinate forms and the appended total sum
to $U$. Let $E$ be the basis selected greedily from left to
right, $F$ the basis from right to left. The first uses only
coordinates. For each cut after $i\le d$,
$$
 \#(E\cap[1,i])-\#(F\cap[1,i])
 =\dim\langle X_1,\ldots,X_i\rangle+
   \dim\langle X_{i+1},\ldots,X_d,\textstyle\sum X_j\rangle-r .
$$
This is the dimension of the intersection. It is at least one
when the evaluated prefix is nonzero, since its form belongs to
both spans. Summing against the increments of $t$ gives
$$
 \sum_{i\in F}t_i-\sum_{i\in E}t_i
 \ge N-\sum_{v_1+\cdots+v_i=0}(t_{i+1}-t_i).
$$

Use the $E$ values as the $r$ integer variables. At infinity
and the primes of $\mathcal P$ use $E$, and at two use $F$,
expressed in these variables by fixed rational forms. For each
$i\in E$ the product at infinity and the odd primes is at most
$2^{t_i+H_i}$, since divisibility supplies $m_i^{-1}$ at those
primes. At two each $i\in F$ contributes at most $2^{-t_i}$,
including the appended sum. Thus the whole product is at most
$2^{-\eta N}$. The coordinate norm is at most $2^{(C+2)N}$.
At $r=1$ the product formula for a nonzero integer gives a fixed
positive lower bound, allowing the fixed change of form at two.
At $r\ge2$ the rational Subspace Theorem with exponent
$\eta/(C+2)$ places all the vectors in finitely many proper
rational subspaces of $U$. One of these carries solutions at
unbounded $N$, contrary to minimality. This proves (1).

## Comparing two rows

Use the centered residues and digits $u_i,c_i$ of L15407.
For two nonzero shifts $q,q'$ of positive ratio $A/A'=q'/q$
in lowest terms, suppose $A,A'$ are supported on a fixed finite
set of odd primes. Then
$$
 z_i=A'u_i(q')-A u_i(q)\in\mathbb Z,\qquad z_0=0,\qquad
 4z_{i+1}=3z_i+A'c_i(q')-A c_i(q).
$$
Integrality follows by reducing the numerators of the centered
residues modulo $4^i$. Put $D=\log\max(A,A')$. For fixed
integer $P\ge16$ and all sufficiently large $D$ the following
holds. At any mark $j$ of either row take the union of both
supports in
$$
 [\max(0,j-\lceil4D\rceil),j+\lceil4D\rceil).
$$
Split it at successive gaps greater than $D/P$. The sum $W$
of last minus first positions of the groups exceeds $cD$
for an absolute $c>0$ independent of $P$.

Indeed trim on the left at the last zero of $z$ at or before
$j$ in the window if present, and on the right at the first zero
strictly after $j$ up to and including the right endpoint if
present. The resulting interval $[s,s+l)$ has no interior zero.
If either endpoint value is nonzero then $l\ge4D$, using $z_0=0$
for a clipped left endpoint. If both vanish, put
$$
 X=\sum_{i=0}^{l-1}4^i3^{l-1-i}c_{s+i}(q)
$$
and define $X'$ similarly. Then $AX=A'X'$. Each marked row has
a nonzero sum by dividing by the first power of four and reducing
modulo four, since $0<|c_i|\le3$ at marks. So both sums are
nonzero and their maximum magnitude is at least $2^D$ by
coprimality. Each is bounded by $4^{l+1}$, whence $l\ge D/4$
for large $D$. Thus always $l\asymp D$.

Regroup in the trimmed interval, which cannot increase $W$.
Use local positions starting at zero. Start the list for (1)
with $3^l z_s$ of modulus $3^l$ even if zero. Then for each
group $[u,v]$ take the two contributions to $A'X'-AX$, omitting
empty ones. Their moduli are $A'4^u3^{l-1-v}$ and
$A4^u3^{l-1-v}$ and their absolute quotients are at most
$4^{v-u+2}$ by a geometric sum. The total is $4^l z_{s+l}$.
There is a nonzero contribution and the list has $O(P)$ entries.
Use the odd primes allowed in the ratio together with three.
The odd parts of the moduli have logarithm $O(N)$ for $N=2l$.

Before every positive advance to a group at $i>0$ the prefix
is $4^i3^{l-i}z_{s+i}\ne0$. If the full sum vanishes the last
mark is at $l-1$, since otherwise $z_{s+l-1}=0$ as well.
Hence the final lost advance costs at most $2(1+W)$ bits.
Using $|z_s|\le2^D$ gives the left side of the budget in (1)
at most
$$
 D\mathbf1_{z_s\ne0}+4W+O(P)+2(1+W).
$$
The first term is at most $N/4$. If $W\le cD$ with $c$ sufficiently
small, this budget is at most $3N/4$ once $D$ is large for fixed
$P$. This contradicts (1) with $\eta=1/4$.

## Refining an exponent cube

Let $p_1,\dots,p_k$ be distinct odd primes and
$C=\sum_i\log p_i$. Consider shifts
$q_e=q\prod_i p_i^{e_i}$ in $\mathbb Z[1/3]$ for integer indices
in a half-open cube of side $M\ge2$. If an interval $I$ meets
every support $S_e=S(q_e)$, let $I^+$ enlarge it by $10CM$ at
each end. We prove uniformly
$$
 \sum_e \#(S_e\cap I^+)^{-k}\le M^{o(1)} .
 \tag{2}
$$
For two indices at sup distance $d>0$ the reduced ratio
$q_f/q_e$ has $d/C\le D\le Cd$ by unique factorization.

Keep $P\ge16$ fixed. Divide the sides into $P$ equal parts
at each level. Write $s_l=M/P^l$, start with $I_0=I$, and
enlarge $I_l$ by $5Cs_l$ at both ends to obtain $I_{l+1}$.
All lie in $I^+$. Let $N_e(l)$ be the largest number of marks
in $S_e\cap I_l$ with pairwise separation at least $20Cs_l$.
This number is positive and nondecreasing. Stop at the first
side at most one.

For a step from side $s=s_l$ set $g_e=N_e(l+1)/N_e(l)$.
Whenever $s/(CP)$ exceeds the fixed threshold in the two-row
estimate, two indices in one parent satisfy
$$
 \max(g_e,g_f)\gg Pd/s .
 \tag{3}
$$
For $d<s/P$ use $g_e\ge1$. Otherwise center windows on a maximal
old packing of the row with larger packing number. In one window
take a maximal $r$-separated subset of the union of marks with
$r=20Cs/P$. Its $2r$-neighborhood covers every group interval
since internal gaps are at most $D/P\le r$. Thus $\gg D/r$
marks are selected by the lower bound on the width sum.
The windows extend by at most $5Cs$ each way and are separated
by at least $10Cs\ge r$. Assign each selected mark to one row
containing it. The sum of the two new packing numbers is at
least a constant times $(D/r)\max(N_e(l),N_f(l))$. This proves
(3) with constant independent of $P$.

Assign each nonempty child its minimum $g_e$. By (3), indices
with $g_e\le u$ lie in a cube of side $O(us/P)$ for $u\ge1$.
At most $O(u^k)$ children have minimum at most $u$. Summing
in dyadic ranges up to $P$ and bounding the rest by $P^k P^{-k}$
gives a sum of inverse $k$th powers of minima at most
$C_1\log(2P)$, with $C_1$ independent of $P$. For the bounded
number of bottom levels where the threshold fails use $P^k$.
Start with mass one and give each child its parent's mass times
the inverse $k$th power of the child's minimum. Each final cube
contains at most one integer index and its mass dominates the
corresponding summand of (2) by telescoping. Thus the sum is
at most
$$
 O_P(1)(C_1\log(2P))^{\,\lceil\log M/\log P\rceil}.
$$
Take $M$ large for fixed $P$, then let $P$ grow. This proves
(2) with no effective threshold.
