---
name: theory/models_computation/tao_power_rate/L15817_rational_patterns_in_positive_sets/_proof
desc: |
  Use rare substitutions of words with equal counts.
  Keep all tracks in one compact set, then select
  directions to protect polynomial tests on all streams.
tags: []
sources: []
created: 2026-12-27T00:30:55Z
updated: 2026-12-27T00:30:55Z
---

# theory/models_computation/tao_power_rate/L15817_rational_patterns_in_positive_sets/_proof

***

For the [claim](_index.md) we use many rare changes
to one random bit sequence. First we obtain a compact
family in the given set, then select coordinates to
control every finite tuple of its points.

## 1. Words with prescribed differences

For a word $w$ of length $m$ with $j$ ones its action
on the remaining code is
$$
        g_w(z)=2^{-m}(3^j z+C_w),\qquad
        C_w=\sum_{k:w_k=1}3^{w_1+\cdots+w_{k-1}}2^{m-k}.
$$
It is the composition of $z\mapsto(3^e z+e)/2$
for the letters $e$ of $w$, first letter outermost.
Thus the shortcut $T$ on an integer with the reversed
word as its forward parities satisfies $T^m x=g_w(x)$.

For any finite list of distinct integers $b$ containing
zero we can choose distinct words $w_b$ of equal length
$m$ and with the same number $j\ge1$ of ones, satisfying
$$
                    C_{w_b}-C_{w_0}=3^j b.                       \tag{3}
$$
For each nonzero $b$ use [[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]] with $d=0$, $I=-b$.
Take $x$ uniform over the same $2^m$ consecutive integers
for all tests, large enough that every $x-b$ is positive.
The chance that any of these translates fails to agree
with $x$ at time $m$ in site and count tends to zero by
the finite union bound. Choose a successful $x$ for
large $m$. The reversed forward parities from $x-b$
give the words by equality of $g_{w_b}(x-b)$.
Equation (3) forces distinct words, hence $j\ge1$ if
the list has more than one element. For zero alone
take the one-letter word $1$.

For example $00110,10001,10100$ give constants
$10,19,28$ with $j=2$, realizing $b=0,1,2$.

## 2. A change of law with bounded second moment

By regularity take a compact $A_0\subset A$ of positive
mass. Take a baseline sequence of independent bits of
bias $p$. Its code is $W$. Use auxiliary alphabets
$$
        C_h'=\{a/b:a,b\in\mathbb Z,\ |a|\le h,\ 1\le b\le h\},
               \qquad h\ge1.
$$
For each $h$ take an integer $L_h>0$ clearing these
denominators, and use (3) for the integers $L_h C_h'$.
Call a block using this list a block of type $h$.
Write $m_h,j_h$ for its length and count and
$q_h=p^{j_h}(1-p)^{m_h-j_h}$ for the probability of
each specified word in it.

At stage $n\ge1$ copy a spacer of deterministic length,
using the actual random baseline bits. Then for each
$h=1,\ldots,n$ in order use
$$
        N_{nh}=\left\lceil\frac{1}{q_h\rho_n}\right\rceil
           \quad\text{blocks of type }h,\qquad
        \rho_n=2^{-n-1}.
$$
All these groups use disjoint consecutive bits. Toss
independent coins of success probability $\rho_n$
on the blocks at stage $n$, independently of the bits.
A block is eligible when its baseline word is $w_0$
and active when also its coin succeeds.

Each label $c\in\prod_h C_h'$ gives one sequence of bits
called its track. On an active block of type $h$ use
the word $w_{L_h c_h}$ on this track. Elsewhere copy
the baseline. All tracks use the same bits and coins
for these decisions. In particular the zero track is
the baseline.

For a fixed label and block the density against the
original block law is one except possibly on two words.
When the designated word differs from $w_0$, the two
densities at $w_0$ and the designated word are
$1-\rho_n,1+\rho_n$. Hence the second moment is at most
$1+2q_h\rho_n^2$. Since
$$
        \sum_{n\ge1}\sum_{h\le n}N_{nh}q_h\rho_n^2
                 \le\sum_{n\ge1}2n\rho_n=2,
$$
the finite product densities have second norm at
most $C=e^2$, independently of the label and spacer
lengths. They converge in second norm. Indeed the
squared norm of a difference at two ordered block ends
is the difference of the squared norms, by independence
and mean one of the remaining factors. The limit gives
all cylinder masses and hence is the full track density.

## 3. Keeping all finite choices in the set

Choose positive $\epsilon_n$ with
$$
         \sum_{n\ge1}2C\sqrt{\epsilon_n}
              \prod_{h\le n}|C_h'|<\mu_p(A_0).
$$
In the bit space approximate the preimage of $A_0$
by a union of cylinders with symmetric difference of
baseline probability below $\epsilon_n$. This is
possible since finite cylinder unions generate the
Borel sets, taking any measurable extension of the
code on strings with only finitely many ones. Make
the spacer at stage $n$ long enough that the cylinders
use only positions through its end.

Every label supported in $1,\ldots,n$ and its parent
obtained by replacing coordinate $n$ by zero give the
same bits through this spacer. Earlier stages use no
blocks of type $n$. By the density bound and the
Cauchy-Schwarz inequality, the probability that the
two tracks disagree about membership in $A_0$ is at
most $2C\sqrt{\epsilon_n}$. Sum this bound over the
indicated finite lists and all stages. With positive
probability the baseline lies in $A_0$ and no such
disagreement occurs. Following parents gives
membership in $A_0$ for every finitely supported label.

## 4. The independent directions

Number the blocks by $\ell$ in chronological order.
Let $M_\ell,J_\ell$ be the length and count of ones
of the baseline through the block, including spacers.
Let $I_\ell$ indicate activation and define
$$
        E_h=L_h\sum_{\ell:\,\mathrm{type}\ h}
                    I_\ell 3^{J_\ell}2^{-M_\ell}.               \tag{4}
$$
Almost surely the counts tend to infinity. The
counts of all tracks agree with the baseline at
block ends. Consequently (3), applied up to a block
end and then passed to the limit, gives the code
$W+\sum_h c_h E_h$ for each finitely supported label.
Indeed the change in the block constant is multiplied
by three to the number of previous ones and divided
by two to the total length through the block.

The baseline code has no atoms. The gaps between ones,
including the first gap from zero, have independent
probabilities $p(1-p)^{g-1}$ at $g\ge1$. The first trit
is determined by gap parity with largest atom $1/(2-p)$.
Given the preceding gaps the next required trit of
a specified residue again costs a factor at most
$1/(2-p)$, since the remaining code is scaled by a
power of three times a unit. A residue at depth $r$
therefore has mass at most $(2-p)^{-r}$.

For each type the independent activation probabilities
sum to infinity since $N_{nh}q_h\rho_n\ge1$ whenever
$n\ge h$. Infinitely many activations occur almost
surely for every type. Conditional on almost every
baseline the sum of coin probabilities on eligible
blocks is therefore infinite for each type, since a
finite sum implies only finitely many successes
almost surely. Each specified infinite outcome of
these coins has probability zero, by the product of
the larger probabilities $1-\rho_n$.

For fixed $h$ the valuations $v_3(L_h)+J_\ell$ strictly
increase on eligible blocks of this type since
$j_h\ge1$. The first differing eligible coin therefore
distinguishes any two possible sums in (4). Given
almost every baseline, the $E_h$ have no atoms and
are independent since they use disjoint coins.

Almost surely $W$ is transcendental over $K$ by
countability. For every nonzero polynomial over $K$
in $W$ and finitely many $E_h$, specialization at
such a $W$ leaves a nonzero polynomial in the other
variables. Conditional independence and absence of
atoms exclude its zeros, by induction on the number
of variables. There are only countably many tests.
Thus $W,E_1,E_2,\ldots$ are algebraically independent
over $K$ almost surely.

Fix an outcome with these properties and all the
memberships from Section 3. The minimum of
$v_3(c_h E_h)$ for $c_h\in C_h'$ tends to infinity,
using infinite valuation for zero. Indeed all
$c_hL_h$ are integers, and type $h$ first appears
at stage $h$. The baseline count before that stage
tends to infinity. This proves uniform convergence.
Every infinite label hence gives a point in $A_0$
by compactness and truncation.

## 5. Polynomial relations for all streams at once

Select increasing $h_i$ with $C_{h_i}'\supset B_i$ and
set $D_i=E_{h_i}$, using zero at all other coordinates.
We specify the extra conditions on this selection.

List all nonzero polynomials over $K$ in every finite
positive arity in a single sequence. After choosing
$h_1,\ldots,h_r$, apply each of the first $r$ tests
to every tuple of partial sums of its arity for which
the corresponding rows $(1,b_1,\ldots,b_r)$ are
linearly independent over $\mathbb Q$. These finitely
many evaluations are nonzero. Indeed we can complete
those rows to a rational invertible matrix, so the
partial sums involved are algebraically independent
by Section 4.

Choose a strictly increasing sequence of integers
$k_r\ge r$ as we proceed. At this step take $k_r$
large enough that each evaluation stays nonzero
if each input changes by any element of
$3^{k_r}\mathbb Z_3$, using continuity. Next take
$h_{r+1}$ large enough that
$bD_{r+1}\in3^{k_r}\mathbb Z_3$ for every $b\in B_{r+1}$.
Both requirements are possible by exhaustion of the
rationals and uniform decay. All later increments
belong to this same closed subgroup, so the tests
remain valid at the limit.

Consider any finite family of streams. Select a
rational basis of its rows from the family. These
rows are independent on some finite prefix. Indeed
the spaces of relations on successive truncations
decrease inside a fixed finite-dimensional space
and their intersection is zero. The basis therefore
passes every polynomial test at some finite stage.
Its limit values are algebraically independent. This
argument works simultaneously for all families.

Every other row is a rational combination of the
basis and gives the same combination of values by
(1), including the constant coordinate. Substitution
leaves a polynomial in the basis values, which
vanishes only for the zero polynomial. This proves
the rank and ideal assertions since any polynomial
in the whole family involves only finitely many
variables.

Any two distinct rows are independent, giving
injectivity. The map is continuous by uniform
convergence, hence a homeomorphism onto its image
by compactness. A common bit tail after finite
prefixes would give a rational affine relation by
the word maps of Section 1. Finally a finite-dimensional
span of rows admits an injective projection to some
finite prefix by the same stabilization argument.
Only finitely many choices occur there. Thus every
infinite subset has infinite transcendence degree.

## 6. Countably many vectors

Use the construction again with the following changes.
At stage $n$ choose a positive integer $L_n$ clearing
the denominators of all entries of $v_1,\ldots,v_n$,
with $L_n$ a multiple of $L_{n-1}$ for $n>1$.
For type $h\le n$ use the finite list
$$
                \{0\}\cup\{L_n v_{j,h}:1\le j\le n\}.
$$
Use the word probability $q_{nh}$ of this list in
place of $q_h$, including in the definition of $N_{nh}$.
Track $j$ copies the baseline through the spacer at
stage $j$, then on active blocks at stage $n\ge j$
uses the word of index $L_n v_{j,h}$. All other bits
are copied. The density bound is unchanged. Compare
each track only with the baseline at the spacer
of its introduction, using $\sum_j 2C\sqrt{\epsilon_j}<\mu_p(A_0)$.
The same probability estimate gives simultaneous
membership in $A_0$ for the baseline and these tracks.

For $D_h$ use (4) with the factor $L_n$ inside the
sum on blocks at stage $n$. The valuations at
eligible blocks of type $h$ still increase strictly
since $v_3(L_n)$ is nondecreasing. Every type still
has divergent activation sum. Section 4 therefore
gives algebraic independence of $W,D_1,D_2,\ldots$
over $K$. For track $j$ the expression
$W+\sum_h v_{j,h}D_h$ includes some initial terms
that the actual track omitted. Only finitely many
blocks precede its introduction and all their
contributions are rational. Subtracting these gives
$c_j$ in (2). Translation by rational constants
preserves transcendence degree for each subtuple,
so the rank formula follows by linear algebra.

Finally the corrections cannot in general be dropped.
Cover a countable dense subset of $\mathbb Z_3$ by
open balls of total $\mu_p$ mass below one, using
absence of atoms. The complement is compact, positive
and nowhere dense. A progression $x+nd$, $n\ge0$,
with $d\ne0$ in this complement would also put its
closure $x+d\mathbb Z_3$ there. That ball is open,
a contradiction.
