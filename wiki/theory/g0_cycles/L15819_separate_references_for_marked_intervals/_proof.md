---
name: theory/g0_cycles/L15819_separate_references_for_marked_intervals/_proof
desc: |
  Normalize each difference using cumulative exponents.
  Compare both endpoint divisibilities with the real
  costs and bound the rotated periodic references.
tags: []
sources: []
created: 2026-12-27T00:43:37Z
updated: 2026-12-27T00:43:37Z
---

# theory/g0_cycles/L15819_separate_references_for_marked_intervals/_proof

***

## One coordinate per mark

Use the notation of the [statement](_index.md). Take
$D$ to be $Q$ times the indicated common denominator.
Write $X_j=2^{-f(j)}x_j$ and set
$$
 U_i=D2^{-f(a_i)}(x_{a_i}-z_i^-)
      =D2^{-f(b_i)}(x_{b_i}-z_i^+).
$$
Indeed the same affine steps multiply the differences
by $2^{f(b_i)-f(a_i)}$. All coordinates are nonzero.
Since the differences multiplied by $D$ are integers,
$$
      \log|U_i|_2\le-h(b_i),\qquad
      \log|U_i|_3\le\theta r(a_i).
$$
Use the terminal expression at two and the initial one
at three.

For the forward bound use the real rows $U_1$ followed
by $U_i-U_{i-1}$. The upper log bound for row $i$ is
$$
          -f(a_i)+S(G_i^-)+[i=1]H_+ +\log D+o(n).               \tag{2}
$$
In fact $X_{j+1}-X_j=2^{-f(j)} C/3^p$. For $i>1$ the
row divided by $D$ is the sum of these increments across
the preceding gap plus the two scaled reference terms
there, with their signs. All are bounded by $2^{o(n)}$
times the inverse multiplier at the minimum of $f$
on the closed gap. The number of increments is $O(n)$.
For the first row include the initial state.

For the reverse bound use $U_k$ and $U_i-U_{i+1}$ in
decreasing order. The same increments, read backwards,
give the upper bounds
$$
          -f(b_i)+V(G_i^+)+[i=k]H_- +\log D+o(n).               \tag{3}
$$
Allow a value zero in the real rows. In either case
these rows are triangular with unit diagonal. Adding
the bounds at the three places gives the corresponding
right side of (1) minus its left side, up to $o(n)$
since $\log D=\log Q+o(n)$.

## Restriction to a rational subspace

Suppose this sum is negative by a fixed multiple of $n$
along an infinite sequence, with fixed $k\ge1$. Then
$\log D=O(n)$ and the relevant endpoint height is $O(n)$.
The increment formula for $X_j$ and $|f|\ll n$ bound all
real sizes by $2^{O(n)}$, in either direction.

Choose a rational subspace of least dimension containing
the vector for infinitely many indices. In its
space of relations no nonzero vector is supported on
one coordinate, because every $U_i$ is nonzero. Take
the left and right pivots of that relation space in
increasing index order. Each left pivot $i$ is strictly
before the corresponding right pivot $j$. Indeed, the
relations supported through $j$ project injectively to
the indices strictly before $j$. Their dimension is
the number of right pivots through $j$ and this cannot
exceed the number of left pivots strictly before $j$.

At two delete the left pivots, at three the right
pivots. At infinity delete the right pivots in (2)
or the left pivots in (3). The change to the real basis
preserves the specified pivots, since it is lower
triangular in (2) and upper triangular in (3) in
chronological order. The retained forms restrict to
bases. For a paired deletion the sum of assigned
bounds removed, up to $o(n)$, is at least
$$
 \begin{cases}
  -h(b_i)+\theta r(a_j)-f(a_j)=h(a_j)-h(b_i)&\text{in (2)},\\
  -h(b_i)+\theta r(a_j)-f(b_i)=\theta(r(a_j)-r(b_i))&\text{in (3)} .
 \end{cases}
$$
Both quantities are nonnegative. Thus a negative linear
upper bound persists, without dividing by any row value.

Use the retained coordinates at two as parameters.
Their denominators are powers of three with exponents
$O(n)$. Clearing a common power preserves the product
at the three places. The nonzero integer parameter
vector has norm at most $2^{An}$ for fixed $A>0$ and
its product of form values in absolute value at these
places is at most $2^{-\delta n}$ for some $\delta>0$.
In dimension one this is impossible by integrality and
the product formula. In dimension at least two apply the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
with exponent $\delta/(2A)$. A proper rational subspace
contains infinitely many of the vectors, contradicting
minimality. This proves (1).

## Periods as references

Write $2^{h(W)}z'=3^{r(W)}z+C(W)$ for the whole
word. Its unique fixed point is
$$
                  z(W)=C(W)/(2^{h(W)}-3^{r(W)}).
$$
The denominator is nonzero by unique factorization.
The numerator is an integer. Expanding the affine
composition gives at most $|W|$ terms, each bounded
by a constant times $2^{h(W)}3^{r(W)}$. Both numerator
and denominator thus have sublinear bit length, also
at every rotation. Applying a letter carries the fixed
point to the fixed point of the rotated word, by
composition and uniqueness. Thus both endpoints of
each reference have these bounds, including for a
partial final period. The product of the finitely many
reference endpoint denominators still has sublinear
bit length. Hence $Q=q$ works as asserted.

When equal words occur at a positive lag on one path,
the marked word is a prefix of repetitions of the
word between their starts, also in case of overlap.
If the earlier state equals the fixed point then so
does the later one. If the later state equals the fixed
point, injectivity of the intervening affine composition
forces the earlier state to equal it too.
This justifies using either copy with distinct starts.

## Examples at the boundary

Take $k$ fixed and use zero for each reference. On
each mark start the actual path at one and halve it
$n$ times. Between marks reset the state by adding
$1-2^{-n}$ in one step with $d=p=0$. The initial log
cost and all gap costs vanish. Here $Q=2^n$ gives
integral differences and $h(I)=kn=k\log Q$.
For the reverse bound start each mark at $3^{-n}$
and triple the state $n$ times. Use $Q=3^n$ and
reset by adding $3^{-n}-1$. Now the terminal log
cost and reverse gap costs vanish and
$\theta r(I)=k\log Q$.

Instead take $n$ marks each consisting of a single
halving from two to one. Reset by adding one. Then
$Q=1$ and $h(I)=n$, while the forward bound before
its error term is only one. These examples concern
the general affine hypothesis. They also apply to
the two-path bound of [[theory/g0_cycles/L15818_matching_paths_with_a_choice_of_clock/_index|L15818]] at $c=0$ forward and
$c=1$ backward by using a second path that stays
zero, with zero additions in its gaps. The marks
on that path have the same multiplicative steps,
and every gap has clock increment zero.
