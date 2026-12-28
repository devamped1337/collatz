---
name: theory/g0_cycles/L16084_exponent_word_entropy_at_subpolynomial_spread/_proof
desc: |
  Select separated occurrences of a set of words, then
  project differences of integer carries. A matching in
  the reduced ranks and a degree count for two lists give
  the word bound at two lengths bracketing the target.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g0_cycles/L16084_exponent_word_entropy_at_subpolynomial_spread/_proof

***

We prove [L16084](_index.md) using the fixed-dimensional
separation in the proof of L13712 under the stated
Subspace Theorem, and the difference estimate L15528.
Write $\theta=\log_2 3$, $B=\log_2 K$, $t=\log_3 m$,
$g=\gcd(A,K)$, $P=K/g$. All unmarked logarithms are binary.

## 1. Many separated occurrences

Let $x_i$ be the odd sites in order and $e_i=e(x_i)$,
with indices read modulo $K$. Distinctness gives
$K\le X=mK^{o(1)}$, so $P\to\infty$ by the height
hypothesis. Work on any subsequence where
$$
 \log_K m\to\beta,\qquad \log_K g\to\alpha.
$$
We have $1\le\beta\le3(1-\alpha)$ and $t\asymp B$.
Such further subsequences always exist. All bounds
claimed in (b) will be independent of the limit $\alpha$.

In any $s=O(B)$ consecutive gaps the sum is
$\theta s+o(B)$ uniformly. Indeed telescoping
$2^{e_i}x_{i+1}=3x_i+1$ gives errors bounded by
$\log(X/m)+O(s/m)$. Hence at most $2^{\theta s+o(B)}$
different words occur there, by counting all compositions
of integers up to that bound on the sum. Over a lap
$A/K=\theta+O(1/m)$.

Fix $k$ and $\rho>0$. With $\ell=\lceil t/(k+1)\rceil$,
suppose on a further subsequence a set of at most
$K^{d_k-\epsilon}$ words captures probability at least
$\rho$, for some fixed $0<\epsilon<d_k$. Enlarge the
words to length $l=\lceil(1+\eta)t/(k+1)\rceil$ by
admitting every continuation on the cycle. The count of
suffixes is at most $2^{\theta(l-\ell)+o(B)}$.
Choose $\eta>0$ small enough to keep at most $K^c$
extended words, where $c=d_k-\epsilon/2$.

Take a fixed integer $N$ with $N\rho>4k$. Use $N$
pieces of length $l$, separated and flanked by $N+1$
guards of length $h=\lceil\gamma B\rceil$ for a
small fixed $\gamma>0$. Write $n=Nl+(N+1)h$ for
the total length. Under a uniform choice of the first
date, the expected number of pieces in the extended
set is at least $N\rho$. Since the count is bounded by
$N$, a fixed positive fraction of the starts has at
least $2k$ such pieces. Keep the same choice of $2k$
positions on a positive fraction by pigeonholing.
The other pieces are unrestricted.

On each sample starting at date $a$, put
$$
 E_s=\sum_{i=0}^{s-1}e_{a+i},\quad F_s=\lfloor s\theta\rfloor,
 \quad H_s=2^{q+E_s-F_s},\quad Z_s=H_s x_{a+s}
 \qquad(0\le s\le n).
$$
Choose a common nonnegative integer $q=o(B)$ making
all marks $H_s$ integral, by the uniform gap bound.
Then $H_s\le K^{o(1)}$, $Z_s\le mK^{o(1)}$, and
$$
 2^{F_{s+1}-F_s}Z_{s+1}=3Z_s+H_s.                             \tag{1}
$$
The terminal labels $Z_n$ are distinct by their odd
parts. Fix the marks on every guard by taking a largest
class. The initial mark and exponent word determine all
marks on a guard or piece. Thus each guard costs at most
$\theta\gamma B+o(B)$ bits and each of the $2k$ selected
pieces admits at most $K^{c+o(1)}$ mark words.
The number $M$ of retained samples satisfies
$$
 \log M\ge(1-(N+1)\theta\gamma-o(1))B .                        \tag{2}
$$

## 2. Multiplicity of a terminal difference

Write $\tau=\min(1,(4-\beta)/2)$. When $\beta\le2$,
any nonzero terminal difference has at most $K$ ordered
representations by distinctness, which suffices.
For $\beta>2$ we allow a further loss $K^{o(1)}$ in
(2). We will count only pairs at different ranks.

Number the terminal dates from one fixed odd site $x_*$,
using $0\le i<K$. For a terminal at date $i$,
$$
 \log Z_n=\log x_*+iA/K+z_i+O(K/m),\qquad z_i\in\mathbb Z .
$$
This follows by telescoping the recurrence from $x_*$
and using the mean gap estimate. The integer
$i(A/g)+Pz_i$ has multiplicity at most $g$ modulo $P$.
These integers lie in an interval of length $O(PB)$
by the label bounds. Keep the most populated subinterval
among $O(B)$ intervals of length $P/10$ and subtract
its least retained integer. The resulting ranks $u$
obey
$$
 Z_n=Z2^{u/P}+O(K^{1+o(1)}),\qquad
 0\le u\le P/10,\qquad Z=K^{\beta+o(1)}.                     \tag{3}
$$
The additive error follows from $Z_n\le mK^{o(1)}$.

Divide all labels by a common $gK^{o(1)}$ chosen to
make each error at most $P$ in magnitude. The new
scale is $P^{\beta'+o(1)}$ with
$$
 \beta'=(\beta-\alpha)/(1-\alpha)\in(2,3].
$$
Fix a nonzero terminal difference and rescale it too.
Draw an oriented edge between distinct ranks if a pair
of their labels realizes this difference. Consecutive
model values differ by $\gg P^{\beta'-1+o(1)}$, much
larger than $P$. Hence each rank has at most one
outgoing and one incoming neighbor, since two possible
neighbors in a given direction would have model values
within $4P$. Greedily retain at least a third of the
edges with disjoint endpoints, deleting at most three
edges per choice.

At each retained edge choose one realizing pair.
This gives one real value per used rank, and we can
fill the unused ranks with the model values. Apply
[[theory/g0_cycles/L15528_signed_differences_of_exponential_labels/_index|L15528]]
with period $P$ and fixed $\delta=3-\beta'$. Its
uniform bound on pairs is
$P^{\max(\delta,1/2+\delta/4)+o(1)}\le P^{(4-\beta')/2+o(1)}$.
It therefore bounds all rank edges up to a factor of
three. Each edge gives at most $g$ ordered sample pairs,
since a first terminal label fixes the second. In base
$K$ the exponent is at most
$$
 \alpha+(1-\alpha)(4-\beta')/2
       =(4-\beta-\alpha)/2\le\tau .
$$
Thus for different ranks the multiplicity is at most
$T=K^{\tau+o(1)}$, uniformly in the nonzero difference.

## 3. Projection of signed carries

For a piece starting at relative date $a$, form
$$
 C_a=\sum_{a\le j<a+l}3^{a+l-1-j}2^{F_j-F_a}H_j .
$$
The record of an ordered pair of samples is the vector
of differences of their integer carries on all $N$
pieces. This record determines the terminal difference
exactly. Indeed the guards agree and (1) yields
$$
 Z_n\equiv \sum_{j=0}^{n-1}3^{n-1-j}2^{F_j-F_n}H_j
       \pmod {3^n}
$$
using modular inverses. The piece contributes
$3^s2^{-G_e}C_a$ where $s=n-a-l$, $e=n-a$,
$G_j=F_n-F_{n-j}$. Also $3^n$ exceeds twice the
maximum label eventually by $n\ge(k+1)l\ge(1+\eta)t$.

**Any $k+1$ entries determine the whole record.**
Subtract two records agreeing on these entries.
Order the remaining $d$ pieces in reverse time with
coordinates $s_i,e_i$ as above. If $d=0$ there is
nothing to prove. Otherwise the differences $w_i$ of
their record entries have bounds $|w_i|\le Y=3^l K^{o(1)}$
for a common $Y\ge1$, by $F_j-F_a=(j-a)\theta+O(1)$.
Dividing the congruence by $3^n$ gives
$$
 \left\|\sum_{i=1}^d
 \frac{(2^{-G_{e_i}}\bmod 3^{n-s_i})w_i}{3^{n-s_i}}\right\|
 \le \frac{D}{3^n}
$$
with $\|\cdot\|$ distance to an integer and
$D=m K^{o(1)}$ bounding the signed sum of four terminal
labels in absolute value.

Use [[theory/g0_cycles/L13712_coupled_ternary_binary_cycle_counts_and_all_alphabet_spread_bounds/_proof|Lemma 2 of the proof of L13712]]
with $X_*=3^n$, $M_*=3^n/D$, consecutive end exponents
$G_{e_i}$, $e_0=0$, and $s_{d+1}=n$. For some fixed
$\lambda>0$ we have
$$
 \begin{aligned}
 3^n 2^{G_{e_d}}&\le X_*^3,\\
 Y^d&\le3^{n-(k+1)l}K^{o(1)}\le M_* X_*^{-\lambda},\\
 Y&\le X_*^{-\lambda}
   \min(3^{s_{i+1}-s_i},2^{G_{e_i}-G_{e_{i-1}}}) .
 \end{aligned}                                                \tag{4}
$$
The product has slack from $3^{(k+1)l}\ge m^{1+\eta}$.
Each local bound uses the guard of length $h$ on
the corresponding side of the piece, including the
end guards, since $G_j-G_i=(j-i)\theta+O(1)$.
These savings are fixed powers of $X_*$ because
$n\asymp B$ with the parameters fixed. The lemma,
using the rational Subspace Theorem at infinity,
two, and three in fixed dimension $d+1\ge2$, forces
all $w_i=0$. Only finitely many projections are needed.

**Equal ranks when $\beta>2$.** Two samples of the
same rank have terminal difference $O(K^{1+o(1)})$
by (3). If they agree in marks on $k$ pieces, compare
their record to zero. The same argument now uses
$D=K^{1+o(1)}$ and $k$ in place of $k+1$ in (4).
Indeed $kl/\log_3 K$ has lower limit at least
$k\beta/(k+1)>1$. Hence their record vanishes and
their terminal labels agree. The samples are identical.

## 4. Two lists of pieces

Split the $2k$ selected positions into two lists of
$k$ each. Make a bipartite graph with the tuples of
mark words on the two lists as vertices and each sample
as an edge. This graph is simple. An identical pair
of endpoints gives zero differences on $2k\ge k+1$
pieces, hence the zero record by Section 3, and equal
terminal labels. Both vertex sets have size at most
$K^{kc+o(1)}$.

Classify edges by the two floored logarithms $a,d$
of their endpoint degrees in the original graph,
left and right respectively. Keep a largest class,
with $M'=M2^{-o(B)}$ edges since there are only
$O(B^2)$ classes. Each original left degree in use
is below $2^{a+1}$, and likewise on the right.
Thus
$$
 a,d\ge\log M-kcB-o(B)\gg B                                  \tag{5}
$$
for small enough fixed $\gamma$, since $kc<1$.
There are at most $M/2^d$ right vertices in use.
By Cauchy–Schwarz the number of ordered distinct
retained edges sharing a right endpoint is at least
$(M')^2 2^d/M-M'\ge M2^{d-o(B)}$.

For such a pair let $v$ be the record restricted to
the left list. The right list has $k$ zero entries,
so any one entry of $v$ determines the full record
and a nonzero terminal difference. When $\beta>2$
the two ranks are distinct by Section 3. Thus the
number $m_v$ of pairs for each $v$ is at most $T$
by Section 2, with the trivial bound there for
$\beta\le2$.

On left piece $i$ let $c_i(z)$ count ordered pairs
of its observed mark words with integer carry difference
$z$. Choosing a pair of left vertices and then a common
right neighbor gives
$m_v\le2^{a+1}\prod_{i=1}^k c_i(v_i)$.
By Hölder and one-entry determination,
$$
 \sum_v\prod_{i=1}^k c_i(v_i)^{1/k}
 \le\prod_i\left(\sum_z c_i(z)\right)^{1/k}
 \le 2^{2cB+o(B)} .
$$
Use the first bound on $m_v$ with power $\nu=1-1/k$
and the second with power $1/k$. Summing and taking
logs gives
$$
 \log M+d\le\nu\log T+a/k+2cB+o(B).
$$
Interchange the two lists and average. By (5),
$$
 (1+\nu)\log M\le\nu\log T+(2+\nu k)cB+o(B).
$$
Divide by $B$, use (2), let $K$ grow, and only then
let $\gamma$ tend to zero. We obtain
$1+\nu(1-\tau)\le(k+1)c$, contradicting $c<d_k$.

This proves the cardinality bound. Words of probability
above $K^{-d_k+\epsilon}$ number at most $K^{d_k-\epsilon}$.
Their total mass tends to zero, since otherwise a fixed
positive mass would survive on a subsequence. Every
other word of positive probability contributes at least
$(d_k-\epsilon)B$ bits of information when observed.
Averaging and sending $\epsilon$ to zero proves (b).

## 5. Interpolation

The word entropies are nondecreasing and concave in
length, with $H_0=0$. Their increments are conditional
entropies, decreasing by stationarity and conditioning.
Changing a length by $o(B)$ costs only $o(B)$ bits by
the composition bound of Section 1.

At $k=2,3$, part (b) gives respectively
$$
 H_{\lceil t/3\rceil}/B\ge (3-\tau)/6-o(1),\qquad
 H_{\lceil t/4\rceil}/B\ge (5-2\tau)/12-o(1).
$$
Put $L=(3/4)\log_3 K$. If $\beta\le9/4$, the first
bound and monotonicity give $H_{\lfloor L\rfloor}/B
\ge1/3-o(1)$. Otherwise $\tau=(4-\beta)/2$ and the
fraction $x=3(3-\beta)/\beta$ lies in $[0,1]$.
The convex combination of $t/4$ and $t/3$ with
weight $x$ on $t/3$ differs from $L$ by $o(B)$.
Concavity gives
$$
 H_{\lfloor L\rfloor}/B\ge(1+\beta+x)/12-o(1)
                         \ge1/3-o(1)
$$
since $x\ge3-\beta$. This holds on every subsequence
with the two limits of Section 1 and therefore in
lower limit on the full sequence. The ratio $H_\ell/\ell$
decreases with $\ell\ge1$ by concavity, so division
at $\lfloor L\rfloor$ proves (a).
