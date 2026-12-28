---
name: theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/_proof
desc: |
  Use a tiling to put both signs under one contracting
  recurrence. The two counting bounds give exact translation
  relations. Comparing their poles at distant cuts forces
  zero transverse slope and excludes one-sided changes.
tags: []
sources: []
created: 2026-12-26T11:42:40Z
updated: 2026-12-26T11:42:40Z
---

# theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/_proof

***

We prove [[theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/_index|L15512]].
We first give the elementary bound. Under a matching upper bound
we then use a formal series to compare two cuts. The proof of the
comparison and the return to the orbit use the three published
inputs stated on the card.

## From a word to a tiling

The stipulated branches compose to
$(3^kx+C(W))/2^n$ by induction. Its unique fixed point $x_W$
has odd denominator. The fixed point equation modulo two gives
the first bit. Applying that branch gives the fixed point for
the next rotation, proving all the parities in turn. At each
step the reduced denominator divides the old one, so it is
constant on a cycle. It is prime to three by the formula if
$k>0$, and the all-zero word gives zero. A repeated word has
the fixed point of its root. Conversely a shorter period of the
point repeats the itinerary. Thus the least periods agree.

Replace $B$ by its primitive root. This keeps $x_B$ and $q$,
and changes $\Delta_B$ by a fixed factor. The distance to the
root is at most the old distance, and one can extend a power
of the root to a power of the original word at cost below the
original length. Hence the distances differ by $O_B(1)$. In a
given one-sided tiling split regular tiles into root copies.
In what follows $B$ denotes the primitive comparison word.

Tile the circle by copies of $B$ and extra single letters,
minimizing the number $D$ of extra letters. Call the copies
regular tiles and the others defects. If $|B|=1$, copies of
that letter are still regular. We have
$$
 d_B\le D\le d_B+2|B|(d_B+1).
$$
For the first inequality rotate to a tile boundary and delete
the defects. For the second use a minimizing alignment. At most
$d_B$ source letters occur in unmatched or changed columns.
In each of at most $d_B+1$ runs of matches, trimming to entire
copies in the target costs fewer than $2|B|$ source letters.
No interval of whole tiles of length at most a lap containing
a defect can spell a power of $B$, since we could retile it.

To prove part 2, restrict instead to a putative infinite
subsequence with the stated tilings. Pass to a fixed side.
Use all the extra tiles as defects. Their number $D$ is
comparable with $d_B$, since deleting them costs $O(D)$ and
their number is $O(d_B)$. The same interval exclusion follows
from additivity of discrepancy and the common strict sign.
Constants in this argument may depend on the fixed tile list.

## Relative coordinates

Put $z=x-x_B$ at any boundary. Then
$$
 |z|\ge\frac{1}{b\,b(B)}
$$
for $n>|B|$, since equality of the states would contradict
least period. Also the denominator of $z$ divides $b\,b(B)$.
Keep the letters within each tile in their forward order.
If $r_B>1$ walk through boundaries in orbit order and express
the state at each boundary by the inverse affine map of the
tile to the next one. For $r_B<1$ walk through the boundaries
in reverse order and use the forward affine maps. In either case
the recurrence is
$$
 z_i=q^{a_i}\lambda^{e_i}z_{i+1}+c_i.                         \tag{2}
$$
Here $q,\lambda$ are a basis of the multiplicative group
$\{2^a3^e:a,e\in\mathbb Z\}$. Indeed the exponent vector of
$q$ is primitive, so complete it to an integral lattice basis.
The triples $(a_i,e_i,c_i)$ belong to a fixed finite subset of
$\mathbb Z^2\times\mathbb Q$. On regular tiles they are $(g,0,0)$.

A zero constant term on composing (2) across an interval would
mean that the corresponding forward word fixes $x_B$.
By the parity check, this would be a return on the primitive
$B$ itinerary, hence a power of $B$. Consequently the constant
term is nonzero on every interval of at most a lap containing
a defect. This applies across the seam and in particular
$c_i\ne0$ on each defect.

Let $M$ be the number of tiles, so $M\asymp n$. Extend the
boundary data periodically to all integers. Define $T_0=E_0=0$
and $T_{i+1}-T_i=a_i$, $E_{i+1}-E_i=e_i$. Then
$$
 q^{T_h}\lambda^{E_h}z_h
 =\sum_{h\le i<k}q^{T_i}\lambda^{E_i}c_i
   +q^{T_k}\lambda^{E_k}z_k\qquad(h<k).                         \tag{3}
$$
The subscripted $T_i$ is an exponent. It can decrease at a
defect. On any interval of $m$ tiles with $u$ defects the
multiplier is at most $q^{gm}\exp(O(u))$. Since $D=o(M)$,
the lap multiplier is eventually below $1/2$.

For bounded $D$ formula (3) over one lap now gives
$|z_i|\ll_{B,D}1$ everywhere. For large $n$, $D=0$ is impossible.
There is a regular run of length at least $(M-D)/D$. At its
start $|z|$ is exponentially small in $M$, so $\log b\gg_{B,D}n$.

## Two boundaries with controlled defect counts

Take $D\to\infty$ and put $N=\lfloor M/D\rfloor$. We have
$N\asymp N_*$, $N\to\infty$, and $M/N\to\infty$. Use the
periodic extension, counting every occurrence. We can choose
the origin so that
$$
 \#\{i: |i|\le LN,\ c_i\ne0\}\le C_1 L\quad(L\ge1),\qquad
 c_i=0\quad(|i|\le\delta N)                                    \tag{4}
$$
for fixed $C_1,\delta>0$. For each integer $s\ge1$ there is
also an integer $H$ with
$$
 sN^2\le H\le2sN^2,\qquad
 \#\{i: |i-H|\le LN,\ c_i\ne0\}\le C_2 L\quad(L\ge1)             \tag{5}
$$
where $C_2$ is independent of $s$.

Indeed, on the circle of $M$ tile indices consider centered
intervals of integer radius $u<M/3$ containing more than
$100(2u+1)/N$ defects. Take disjoint ones greedily in order
of decreasing radius. Tripling the selected radii covers all
the bad centers, at cost at most $3ND/100$ indices. Larger
intervals satisfy the count directly by covering with laps.
At most $(2\delta N+1)D$ indices are within $\delta N$ of a
defect. This leaves a choice for (4) with small fixed $\delta$.
Reset the exponent origins there.

For centers between $sN^2$ and $2sN^2$ use radii at most
$sN^2$. The intervals lie in $[0,3sN^2]$ where (4) bounds
the total defect count by $3C_1sN$. With threshold
$100C_1(2u+1)/N$, the same selection loses at most $9sN^2/100$
centers. At larger radii (4) applies with at most a factor
three enlargement of the radius. This proves (5) even for
cuts many laps apart.

Let $A$ be either such boundary. For every fixed $L\ge1$ and
$|i-A|\le LN$ we have
$$
 T_i-T_A=g(i-A)+O_L(1),\qquad
 E_i-E_A=O_L(1),\qquad |z_i|\ll_L1.                            \tag{6}
$$
Only defects change the exponent errors. For the real bound,
iterate (3) from $i$ to infinity. The terminal term vanishes
by periodicity and lap contraction. In the shell from $jN$
to $(j+1)N$ tiles after $i$ there are $O(1+L+j)$ defects with
multipliers relative to $i$ at most
$q^{gjN}\exp(O(1+L+j))$. These bounds sum uniformly for
large $N$. None of the constants at the second boundary depends
on $s$.

The regular interval from zero to $\lfloor\delta N\rfloor$
gives $|z_0|\ll q^{g\lfloor\delta N\rfloor}$. This proves
$\log b\gg_B n/(1+d_B)$ in the diverging case, using the
minimizing tiling. The same proof of (4) and (6) for the first
boundary works for every $D\ge1$ with $N\to\infty$, so the
constant here is uniform also when the distances fluctuate.

## The matching upper bound

For the rest of the comparison assume $\log b\le CN$ with $C$
fixed. No run of $\lceil C_3N\rceil$ regular tiles can start
within any fixed $LN$ of zero for all sufficiently large $N$,
provided $g C_3\log(1/q)>C$. In fact (6) at its end and (2)
would violate the lower bound on $|z|$ at its start. Thus each
fixed number of successive defects on either side of zero occurs
within a fixed multiple of $N$. Apply the bound to that many
consecutive intervals of length $\lceil C_3N\rceil$ on each side.

The following steps complete the proof under these hypotheses.

1. [[theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/translations|The translation argument]]
   takes a subsequence retaining the integer differences among
   defect exponents. The positive part of the resulting series
   is rational in finitely many variables. Its support has
   linear growth, even before equal classes are collected.
2. [[theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/directions|The support bound]]
   splits this rational series into finitely many shifts of
   univariate series along positive directions.
3. [[theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/poles|Comparing the two cuts]]
   gives the exact evaluation at the origin. A reduced pole in
   direction $U$ has roots $\lambda^{-\ell}q^\kappa$ up to
   torsion. All the transverse slopes $\ell$ vanish or else
   there is a single triple of direction, $\ell$, and $\kappa$.
4. [[theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/returns|Returning to the orbit]]
   removes multiplicities, excludes a common step, and proves
   all three assertions of the comparison.

For the minority result take any subsequence with a fixed
majority bit and let $B$ be that bit. Each edit removes at most
one minority letter, and deleting them suffices, so $d_B=d$.
The other letters give a one-sided tiling. A bounded subsequence
of $d\log b/n$ for diverging sparse $d$ would contradict part 2.
The bounded case follows from the elementary bound. A bounded
subsequence of $(d+\log b)/\sqrt n$ would force both terms to be
$O(\sqrt n)$. Pass further to bounded $d$ or $d\to\infty$.
The first violates the linear bound and the second the divergent
product ratio. The sign of $2^n-3^k$ is eventually positive for
sparse ones and negative for sparse zeros, as required.
