---
name: theory/g0_cycles/L15818_matching_paths_with_a_choice_of_clock/fixed_forms
desc: |
  Pass to fixed forms by extracting a space of
  persistent relations. Use opposite pivot orders
  to keep the required local factors independent.
tags: []
sources: []
created: 2026-12-27T00:43:37Z
updated: 2026-12-27T00:43:37Z
---

# theory/g0_cycles/L15818_matching_paths_with_a_choice_of_clock/fixed_forms

***

We complete the [proof](_proof.md) of (1). Use only the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
with fixed rational forms. The two orders inside a
block of columns will be chosen separately.

## Products of multipliers

Suppose (1) fails by at least $\epsilon n$ on an infinite
sequence. Keep $k\ge1$ and the choices in the real row
construction fixed on a subsequence. Then $\log Q=O(n)$.
At least one of the weights is at least $1/2$, so the
endpoint heights in that direction are $O(n)$. By (4),
or its single path version, all real sizes are at most
$2^{O(n)}$ in either direction. All constants below
may depend on the fixed bounds in the hypotheses.

List the intervening $T$ in both directions as variables.
After passing to a subsequence their real logarithms
divided by $n$ have limits. For every monomial $M$ put
$\lambda(M)=\lim(\log M)/n$. By (5), with $c$ still
allowed to vary, we have
$$
 \log|M|_2=-c\lambda(M)n+o(n),\qquad
 \log|M|_3=-(1-c)\lambda(M)n+o(n).
$$
All monomials are products of powers of two and three.
If $M,N$ have equal rate $\lambda$, both exponents
in $M/N$ are $o(n)$. Thus for any fixed rational
linear combination of monomials of that rate, each
nonzero value has absolute size $2^{\lambda n+o(n)}$.
Divide by one monomial and clear the finitely many
denominators of bit length $o(n)$ to see both bounds.

Pass diagonally so every polynomial over the rationals
in these variables is eventually zero or eventually
nonzero, treating each polynomial separately. This uses
only countably many subsequence choices. Identify sequences
that agree eventually. A vanishing sum separates by rate,
since a nonvanishing group of largest rate must dominate
the rest. Thus the span of monomials is a direct sum of
its spaces of fixed rate. The largest nonvanishing rate
of any nonzero polynomial equals the limit of the log
of its absolute value divided by $n$. These largest
rates add on multiplication.

## A fixed list of columns

For each real row $R_i$ of (6) clear coefficients by a
product $P_i$ of the nonzero denominators $1-T$. Include
both traversals, with their own $P_i$. There is a fixed
integer $b\ge1$ bounding the total degrees of $P_i$ and
of all coefficients of $P_iR_i$. Let $m_J$ be the dimension
over $\mathbb Q$ of the span of monomials of total degree
at most $J$. For any fixed $0<\delta<1$ there exists
a fixed $J\ge b$ with
$$
                       m_{J-b}\ge(1-\delta)m_J .
$$
Indeed $m_J\ge1$ and grows at most polynomially. Failure
at every multiple of $b$ would force exponential growth.

Choose a basis of monomials $M$ of the larger space by
rate and one of monomials $N$ of the smaller space, also
by rate. Use $m=m_J$ columns per mark, with coordinates
$$
                         M Z_i,\qquad Z_i=Q U_i.
$$
The forms at two and three are coordinates. For each
traversal at infinity use the real rows $N P_i Q R_i$.
These are fixed rational forms in the columns. Indeed
each coefficient after multiplication by $N$ expands
in the larger basis with rational coefficients fixed
along the subsequence, and $R_i$ uses only mark $i$
and earlier ones in the traversal.

In block $i$ the coefficient vector represents $NP_i$.
For the $N$ of one rate the components of largest rate
of $NP_i$ are independent. Otherwise a nonzero linear
combination of those $N$ would have product with $P_i$
of smaller rate than the sum of the two rates, which
was excluded above. Distinct input rates give distinct
largest rates. Eliminate within each group of equal
largest rate by fixed row operations. This gives distinct
pivot columns of that rate. In traversal order list
the blocks as traversed and the columns in each block
by increasing rate. Within ties take pivots so the
matrix is lower triangular, filling missing rows with
the corresponding coordinate forms. Equivalently one
can reduce the leading components to a pivot identity
and place the remaining columns of that rate before
the pivots.

For a column of rate $\lambda$ in block $i$ the assigned
bounds on the log sizes at two, three and infinity are,
respectively, up to $o(n)$,
$$
 \begin{aligned}
  &-h_x(b_i)-c\lambda n,\\
  &\theta r_x(a_i)-(1-c)\lambda n,\\
  &-f(a)+\log Q+\lambda n+F_i^* .
 \end{aligned}                                                  \tag{9}
$$
Here $a$ is $a_i$ forward and $b_i$ backward. The real
bound follows from (6) and the largest rate of $NP_i$.
The row operations only combined estimates of the same
rate within one mark. Use $F_i^*=F_i$ at every such
pivot and $F_i^*=C_0n$ for the added coordinate rows.
A fixed $C_0$ works independently of $J$ by the original
real size bounds on the states, since the term for the
monomial has already been included. Error terms $o(n)$
can depend on $J$, now fixed.

Over the full columns the rates cancel in each system.
In the forward and reverse systems together, weighting
the sums by $1-c,c$, the bound is at most
$$
             m(-\epsilon n+k\delta C_0 n)+o(n).
$$
Indeed before filling any rows the estimates with $F_i$
at every position would give the claimed deficit by the
calculation after (6). At most $\delta m$ rows per block
were filled. Choose $\delta$ so $k\delta C_0<\epsilon/4$,
and take $J$ as above.

## Deleting relations

Choose a rational subspace of least dimension containing
the column vector for infinitely many indices.
Keep this subsequence. There is no nonzero relation
supported on just one mark. Such a relation could be
divided by the nonzero $Z_i$ to give a rational linear
combination of the basis monomials vanishing infinitely
often, impossible by the diagonal choice.

Use chronological block order for all pivot lists.
Within each block use the order from the forward real
system for the right pivots of the relation space. For
its left pivots use the opposite of the within-block
order from reverse traversal. Thus in these respective
orders the forward real change of basis is lower
triangular and the reverse one is upper triangular.

Delete the left pivots at two and the right pivots at
three. At infinity delete the right pivots forward and
the left pivots in reverse. These are the correct
pivot sets also in the real bases. Expressing a relation
in the forward basis preserves its last nonzero position
by triangularity. The reverse basis preserves the first
one. The remaining forms are bases on the subspace.

Pair the deleted left and right indices in chronological
order. If their blocks are $i,j$ then $i<j$. Indeed the
relations supported through block $j$ project injectively
to the strictly preceding blocks, since a relation in
one block alone is impossible. Their dimension is the
number of right pivots through $j$. The projection of
the entire relation space to the preceding blocks has
dimension the number of left pivots strictly before $j$.
This proves the order assertion regardless of the two
internal orders.

For this pair the weighted sum of deleted bounds in
(9) is at least
$$
 \begin{aligned}
 &-h_x(b_i)+\theta r_x(a_j)-c f(b_i)-(1-c) f(a_j)\\
 &= (1-c)(h_x(a_j)-h_x(b_i))
      +c\theta(r_x(a_j)-r_x(b_i))\ge0
 \end{aligned}
$$
up to $o(n)$. The left rate cancels between two and the
reverse real row. The right rate cancels between three
and the forward real row. All omitted charges are
nonnegative. Thus the negative linear bound persists
on the surviving bases. This calculation subtracts
assigned bounds only, so a zero row value causes no
problem.

## The fixed-dimensional conclusion

One of the two actual systems on the surviving bases
has product at most $2^{-m\epsilon n/2}$ on an infinite
subsequence. Take the coordinates retained at two
as rational parameters. Clear their common denominator,
a product of powers of two and three with exponents
$O_J(n)$. This preserves the three-place product by
the product formula. The resulting integer vector is
nonzero and has maximum norm at most $2^{C_J n}$ for
some constant $C_J\ge1$. In dimension one the product
is bounded below by a positive constant from the fixed
form coefficients and integrality. In larger dimension
apply the stated theorem with exponent
$m\epsilon/(4C_J)$. One proper rational subspace then
contains infinitely many of the vectors, contrary to
minimality. This proves (1).
