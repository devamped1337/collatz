---
name: theory/g0_cycles/L15620_rational_limits_at_bounded_edit_distance/_proof
desc: |
  Reduce the one-lap polynomial over a lattice of exponents, then
  charge each surviving residue class to a distinct edit.
tags: []
sources: []
created: 2026-12-26T19:33:26Z
updated: 2026-12-26T23:01:27Z
---

# theory/g0_cycles/L15620_rational_limits_at_bounded_edit_distance/_proof

***

We prove
[[theory/g0_cycles/L15620_rational_limits_at_bounded_edit_distance/_index|L15620]].
Use the elementary tiling arguments of
[[theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/_index|L15512]]
and
[[theory/g0_cycles/L15600_cost_of_sparse_edits_to_a_mixed_word/_index|L15600]]
and the common divisor estimate specified below. First prescribe the
odd fraction. The final section removes that assumption.

Fix a mixed binary comparison word B with primitive root U of length
l. Put $h=k(U)/l$ where $k(U)$ counts ones, and write
$\beta=\max(\log2,h\log3)$. Use natural logarithms. Consider all
cycles of least period n and odd fraction h of the shortcut map on
rationals with odd denominator, $x\mapsto x/2$ for even numerator
and $x\mapsto(3x+1)/2$ for odd numerator. Let b be the reduced
denominator and d the smallest number of individual insertions,
deletions and substitutions taking some rotation of the parity word
to a power of B. Define
$$
Z=\frac{d\log b}{\beta n}.
$$
Let $N_n(\tau,\eta)$ count these cycles up to rotation with
$|Z-\tau|\le\eta$. There is no restriction on d.

## Rational limits at bounded distance

Write $h=c/a$ in lowest terms, and let
$q=A_0/B_0=\min(2^a/3^c,3^c/2^a)$ in lowest terms. Then
$\log B_0=a\beta$. Write $N=n/a$, an integer.

**Lemma 1.** Fix $d=d_0$. Every subsequential limit of Z at growing
least periods is positive and rational. At fixed $\tau\ge1$ and
$\eta\to0$ the cycles of this distance contributing to
$N_n(\tau,\eta)$ number at most
$O_{B,d_0,\tau} (n^{\lfloor\tau\rfloor-1})$ for all sufficiently
large n.

**Proof.** Tile the circular word with copies of U and a minimum
number of single letters. There are $O_{B,d_0}(1)$ singles. Indeed
each of the at most $d_0+1$ matched stretches in an optimal
alignment to a power of B leaves at most $2l$ letters outside full
copies of U. Moreover each single in the minimizing tiling is within
bounded distance of an edit mark in that alignment, as in
[[theory/g0_cycles/L15600_cost_of_sparse_edits_to_a_mixed_word/_proof|the marked origin in L15600]].
Here gaps count as possible marks. A long unmarked segment agrees
with the periodic U. It has a complete U tile in any interior
stretch of length $4l$, or else it can be retiled to reduce the
singles. Any two such tiles have the same phase by primitivity.
Between them the tiling must therefore be regular. The argument uses
only that the alignment target is a power of U.

Consider the orbit states x at tile boundaries. With $x_U$ the fixed
point of the word U, compose the affine maps about $x_U$ in the
contracting orientation of
[[theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/_proof|the tiling argument of L15512]].
Use forward maps in reverse tile order if $3^c<2^a$ and inverse maps
in forward order otherwise. Each regular tile then has multiplier
$q^{l/a}$ and zero constant. A single has a fixed multiplier and
constant according to its letter. Since the full lap has multiplier
$q^N$, expansion gives
$$
x-x_U=\frac{\sum_i c_i q^{m_i}}{1-q^N}.   \tag{1}
$$
Here i ranges over singles in order, $m_i$ counts the preceding
regular tiles times $l/a$, and the $c_i$ include the bounded
products of preceding single-letter multipliers. Thus
$0\le m_i\le N$, and the $c_i$ are drawn from a fixed finite set.
All these states are bounded in absolute value and each cycle
supplies $\gg_B n$ distinct states for large n.

Take any sequence of these states with growing n. Pass to a
subsequence fixing the number and types of singles. Also arrange, by
diagonal extraction, that each integral linear combination of the
exponent sequences $N,m_i$ is eventually constant or tends to
infinity in absolute value. The subgroup they generate modulo
eventually constant sequences is finitely generated and torsion
free, hence free abelian. Choose a basis with first direction the
primitive vector along N, so
$$
N=tV_1+c_0,\qquad t\ge1,
$$
where $c_0$ is a fixed integer and $V_i$ are representative integer
sequences for the basis. All $V_i=O(n)$ and $V_1\asymp n$. Represent
$q^{V_i}$ by variables $X_i$, writing $Y=X_1$ and absorbing fixed
powers of q into coefficients. Equation (1) is the evaluation of a
Laurent polynomial divided by $1-q^{c_0}Y^t$. Cancel common factors
over $\mathbb Q$ and let $P(Y)\in\mathbb Z[Y]$ be the primitive
reduced denominator, of degree e.

## The logarithmic denominator

We claim
$$
\log b=\beta n e/t+o(n).   \tag{2}
$$
Indeed $B_0^{eV_1}P(q^{V_1})$ is an integer of logarithmic absolute
value $eV_1\log B_0+O(1)$ since $P(0)\ne0$. Its factors at two and
three have bounded valuations by the endpoint coefficients. The
rational $x-x_U$ has denominator prime to six, since cycle
denominators divide the differences of powers for their words. At
all other primes the monomials are units. Clear Laurent monomials
and fixed coefficient denominators in the numerator. The resulting
polynomial is coprime to P even over $\overline{\mathbb Q}$, by
conjugacy. If it is a nonzero constant, cancellation is bounded.
Otherwise, for nonconstant P apply
[[../library/levin_2019_gcd_vojta_blowups/outside_s|Levin’s Theorem 3.2 outside the fixed places]]
to these two polynomials. They do not both vanish at zero. The
arguments are in a fixed finitely generated group and have
logarithmic heights $O(n)$. They eventually avoid every fixed finite
list of exceptional translates, since every nonzero integral
combination of the $V_i$ tends to infinity in absolute value. Thus
logarithmic cancellation at primes outside two and three is $o(n)$.
Fixed coefficient denominators cost $O(1)$, as does adding $x_U$.
This proves (2), also when P is constant. That case is impossible
since the resulting Laurent polynomial would have bounded
denominator outside two and three, contrary to the exponential lower
bound at bounded distance in
[[theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/_index|L15512]].
Consequently $Z\to d_0 e/t$. Here $d_0>0$ since a power of B has
bounded least period.

## How many exponents are free?

Separate the original Laurent numerator by monomials in the
variables other than Y. For each such monomial reduce its
coefficient modulo $1-q^{c_0}Y^t$, using the unique remainder
$R_i(Y)$ of degree less than t. This works for negative powers as Y
is invertible modulo the binomial. Let S be the number of nonzero
remainders. For each,
$$
\frac{R_i(Y)}{1-q^{c_0}Y^t}
$$
has denominator dividing P over $\mathbb Q$. Indeed a factor
cancelled in the full expression divides each coefficient
separately. The series coefficients are the t entries of $R_i$
repeated with common ratio $q^{c_0}$ per block. They obey an order e
recurrence with nonzero constant coefficient after the numerator
ends. No e consecutive late entries can be zero, since that would
force eventual vanishing. Hence there are at least $t/e$ nonzero
entries per block, by taking the density over many blocks.

Each nonzero entry needs an original single. Different entries,
including those for distinct monomials, have original exponents
whose circular distances modulo N go to infinity. Indeed, two
exponents a bounded distance apart modulo N on a subsequence would
have equal classes modulo the subgroup generated by N, hence the
same monomial and residue modulo t. The number of intervening
singles is bounded, so the corresponding letter positions also
separate in circular distance. They must therefore use different
edit marks. This gives
$$
S\,t/e\le d_0.   \tag{3}
$$

At a limiting cost $\tau$ there are thus at most
$\lfloor\tau\rfloor$ free monomial exponents. Indeed (1) now reads
$$
x-x_U\equiv
\sum_{i=1}^S q^{b_i}\frac{R_i(q^{V_1})}{1-q^N}
\pmod{K^{-1}\mathbb Z[1/6]}, \qquad |b_i|\ll n,
$$
for a fixed integer K clearing the coefficients in the discarded
Laurent polynomials. The remaining data $t,c_0,K,R_i$ and an integer
bounding $|b_i|/n$ are fixed on the subsequence. A finite list of
such descriptions suffices uniformly for large n at distance $d_0$
and $|Z-\tau|\le\eta$. Otherwise, enumerating the countable
descriptions, choose a sequence of states at $n\ge r$ with
$|Z-\tau|\le1/r$ escaping the first r descriptions at step r.
Extraction gives one description for a tail of a further
subsequence, a contradiction. Thus some finite list works even for a
fixed sufficiently small tolerance.

For fixed n and description, $V_1=(N-c_0)/t$ is determined. There
are $O(n^S)$ choices for the $b_i$. Each gives only boundedly many
x, since two possibilities differ by an element of
$K^{-1}\mathbb Z[1/6]$ with denominator prime to six, hence in
$K^{-1}\mathbb Z$, and x is bounded. Division by the number of
states per cycle proves the result.

## Allowing any fraction of ones

Drop the condition that the fraction of ones is $h$. The argument of
Lemma 1 still applies. For D single letters, use $N=(n-D)/a$ instead
of $n/a$. The multiplier is now $\gamma q^N$ where $\gamma$ is the
fixed product of the single-letter multipliers after extraction.
Replace $1-q^N$ by $1-\gamma q^N$ in (1) and $1-q^{c_0}Y^t$ by
$1-\gamma q^{c_0}Y^t$ throughout. The repeated coefficient blocks
now have ratio $\gamma q^{c_0}$. The residue count is unchanged, as
$\gamma$ is fixed and nonzero, and $N=n/a+O(1)$. Include D and
$\gamma$ in the finite data. A constant reduced polynomial would
give bounded denominator, excluded at all sufficiently large lengths
by the bounded-distance bound of
[[theory/g0_cycles/L15512_denominators_under_sparse_parity_edits/_index|L15512]].
This proves the same rationality and counting assertions.
