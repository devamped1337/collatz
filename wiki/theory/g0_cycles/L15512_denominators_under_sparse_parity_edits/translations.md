---
name: theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/translations
desc: |
  A common denominator makes a gap in a finite linear
  combination of translated defect sums propagate in both
  directions. A dimension count then yields a rational series
  on a lattice of finite rank.
tags: []
sources: []
created: 2026-12-26T11:42:40Z
updated: 2026-12-26T11:42:40Z
---

# theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/translations

***

This step of [[theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/_index|L15512]]
uses the [[theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/_proof|boundary estimates (2) to (6)]]
with $\log b\le CN$. All choices of finitely many labels or
translated cuts are fixed before taking $N$ large.

## Retaining the integer differences

Index the defects in order by $j\in\mathbb Z$, with label zero
at the first to the right of the origin. Let $i_j$ be their
tile indices and $m_j=T_{i_j}$. Then
$$
 i_j=O_j(N),\qquad m_j=g i_j+O_j(1),\qquad E_{i_j}=O_j(1).
$$
By diagonal extraction fix the type and $E_{i_j}$ of each
label eventually, hence also $u_j=c_{i_j}\lambda^{E_{i_j}}$.
For every integral combination $v$ of the $m_j$, $N$, and
the constant $1$, require that $v/N$ converges, and that $v$
is eventually constant or tends to $+\infty$ or $-\infty$.
This is possible for countably many combinations by boundedness
after division and integrality before division.

Take the additive group of these sequences modulo eventually
constant sequences. Write $[v]$ for a class, with weight
$w([v])=\lim v/N$. The group is torsion-free. Order the classes
by eventual comparison of the representatives. In particular
distinct classes of the same weight still separate by an
unbounded difference of exponents. Use symbols $X^v$ with
multiplication by addition of exponents and
$$
 X^{v+a}=q^a X^v                                                   \tag{7}
$$
for every fixed integer $a$, ignoring finitely many indices.
One can choose a representative per class and collect by (7).
The rule is consistent because the changes of representative
add. On any finitely generated subgroup choose a free basis and
representatives of its elements by sums of those basis lifts.
The finite sums there are ordinary Laurent polynomials.

Form the two-sided formal sum
$$
                 \mu=\sum_{j\in\mathbb Z} u_j X^{m_j}.
$$
Before collection it has $O(1+L)$ terms of weights in $[-L,L]$
for $L\ge0$. Indeed for any finite set of such labels their
indices eventually lie within $(1+L)N$ of zero, so (4) bounds
the size of every such set. The support misses weight zero by
the defect-free interval in (4). It extends to unbounded weights
in each direction because there are infinitely many labels on
each side.

Every class present before collection survives. For fixed labels,
bounded exponent difference is equivalent to bounded tile
distance. All intervening labels must therefore be in the class,
which is finite. If its collected coefficient vanished, (7)
would give exact cancellation of the defect terms in (3) from
its first to its last defect for all sufficiently large $N$.
Removing the nonzero initial multiplier would give a zero constant
term on a bounded interval containing a defect. This contradicts
the tiling property.

## A gap propagates

Fix an integer $J>4+C/\log(1/q)$. For any finite rational
Laurent sum $P$ we claim
$$
      (P\mu)|_{[0,J]}=0\quad\Longrightarrow\quad P\mu=0,        \tag{8}
$$
where restriction uses weights. We multiply a two-sided sum
only by a finite one.

Write $P=\sum_v p_v X^v$. For an integer cut $h=O(N)$ set
$$
 j_v(h)=\left\lfloor\frac{h-v}{g}\right\rfloor,\qquad
 Z(h)=\sum_v p_v q^{T_{j_v(h)}+v-h}
              \lambda^{E_{j_v(h)}}z_{j_v(h)}.
$$
By (6) the exponents here are bounded. So $Z(h)$ is bounded
and its denominator divides a fixed multiple of $b$, with
constants depending on the presentation and the bound for
$|h|/N$. In particular the denominator at two and three is
bounded independently of $N$.

Take cuts $h<k$ whose ratios to $N$ tend to limits outside
the uncollected weights of $P\mu$. By (3),
$$
 Z(h)=\sum_v p_v
   \sum_{j:\ j_v(h)\le i_j<j_v(k)}
                u_j q^{m_j+v-h}+q^{k-h}Z(k).                    \tag{9}
$$
For each $v$ these tile cuts involve only a bounded list of
labels by (4). They select exactly the terms with limiting
weights strictly between the cut limits, for all large $N$.
Indeed $m_j=g i_j+O_j(1)$ there, and every fixed label between
the limiting weights eventually belongs to this tile range.
Thus collection in the finite sum is exact. The selection uses
tile indices even when the exponents decrease at some defects.

Under the hypothesis of (8), put the two limits in $(0,1)$
and $(J-1,J)$ avoiding the indicated weights. The finite sum
vanishes. Then $Z(h)=0$ eventually, since its size is
$O(q^{(J-2)N})$ and a nonzero value is at least a constant
times $e^{-CN}$ in magnitude.

If any nonzero class lay above this first cut, take the first
one in eventual order and place a new far cut strictly beyond
its weight, again avoiding all uncollected weights. In (9) its
coefficient is fixed and nonzero, and its term dominates every
other surviving term and the terminal remainder in real absolute
value. Indeed all the other exponent differences tend to
$+\infty$, even for ties in weight. This contradicts $Z(h)=0$.
If a class survives below the cut, take the last such one and
a new cut strictly below its weight. Now use $h$ as the right
cut in (9). The remainder is zero. At any prime dividing the
denominator of $q$ the term of largest surviving exponent has
uniquely least valuation, tending to $-\infty$ since that
exponent exceeds the new cut by a positive multiple of $N$.
This contradicts bounded denominators at that prime. This
proves (8).

## Finding a relation

Quotient the group of classes by the cyclic group generated
by $[N]$. For a finite nonempty set $F$ of quotient elements,
lift each one to weight in $[0,1)$ and use also its translates
by $1,\ldots,k-1$ copies of $[N]$, where $k=4(J+2)$. They
provide $k|F|$ distinct candidate monomials of $P$.
Only the terms of $\mu$ at weights in $[-k,J]$ can contribute
to the equations on $[0,J]$. Denote their finite image in the
quotient by $A$. There are at most $(J+1)|F+A|$ equations
since each quotient element has at most $J+1$ lifts in that
interval. In the finitely generated subgroup generated by $A$,
take a large box in the free part times the full torsion part
for $F$. This gives $|F+A|\le2|F|$, since each coordinate is
enlarged only by a fixed amount. There are more unknowns than
equations, so a nonzero rational solution gives $P\mu=0$ by (8).

Let $\mu_+$ denote the positive-weight part. Then
$$
                         P\mu_+=Q                                \tag{10}
$$
is a finite Laurent sum. Indeed the negative part cannot
contribute above the greatest weight of $P$, and $\mu_+$ has
only finitely many terms below each bound. Series with this
last property have no zero divisors. The lowest weight pieces
of two nonzero series are finite and multiply to a nonzero
piece in a Laurent polynomial ring. Thus $Q\ne0$. Also the
support of $\mu_+$ lies in the subgroup generated by the
supports of $P,Q$, since its part in any other coset would
have zero product with $P$.

Choose lifts $U_1,\ldots,U_l$ of a free basis of this subgroup.
Each is $O(N)$ and every nontrivial fixed integral combination
diverges in absolute value. We can now work in $l$ ordinary
Laurent variables and reduce (10) to lowest terms, using the
same no-zero-divisor property. The next step
[[theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/directions|splits the rational series by direction]].
