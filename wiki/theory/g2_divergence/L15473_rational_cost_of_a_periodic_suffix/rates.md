---
name: theory/g2_divergence/L15473_rational_cost_of_a_periodic_suffix/rates
desc: |
  The least lower height ratio is a limit of finite suffix tests.
  Complements of sparse indicators distinguish two denominator
  restrictions. Unrestricted rational denominators defeat the test.
tags: []
sources: []
created: 2026-12-26T08:27:02Z
updated: 2026-12-26T08:27:02Z
---

# theory/g2_divergence/L15473_rational_cost_of_a_periodic_suffix/rates

***

We derive the optimal lower height ratio from
[[theory/g2_divergence/L15473_rational_cost_of_a_periodic_suffix/_index|the cut test in L15473]].
Write $J_l$ for the count of ones before $l$ and
$B(l)=\max_{i\le l}(i+\theta(J_l-J_i))$, $\theta=\log_2 3$.

## Two height ratios

Fix the sequence of words with (C) and the set $\mathcal P$ as on
the card. For $\varepsilon>0$, minimize over cuts $0\le l<n$
whose suffix has a period $1\le p\le\min(n-l,\varepsilon n)$.
Always include the value one among the choices. Use two costs.

- For $\log(q_*)=o(n)$ use $B(l)/n$.
- For $\log q=o(n)$ require $J_l\le\varepsilon n$ as well
  and use $l/n$.

In either case, writing $a_n(\varepsilon)$ for that minimum,
$$
    \min_{(X_n)}\liminf_{n\to\infty}\frac{h(X_n)}n
          =\lim_{\varepsilon\downarrow0}
                         \liminf_{n\to\infty}a_n(\varepsilon).
                                                               \tag{8}
$$
The minimum on the left is over sequences of realizations with
the specified denominator restriction. The right limit exists
by monotonicity.

Every word has an integer representative in $[0,2^n)$.
Indeed invert the word from zero and take its residue modulo
$2^n$. Congruence modulo $2^m$ for $m>0$ forces the same
first parity and congruence modulo $2^{m-1}$ after one step.
Thus the left infimum is at most one. Any lower limit below one
gives a subsequence attaining that limit, and [the proof](_proof.md)
gives admissible cuts for each fixed tolerance with costs tending
to that lower limit. This bounds the right side from above.
Conversely, when the right side is below one, take successively
smaller tolerances and select a subsequence of increasing lengths
on which the minima tend to the right side. Eventually each
chosen minimum comes from a cut. Use the periodic construction
at these indices and integer representatives elsewhere. This
proves equality and attainment, also when the right side is one.

## Recovering the true entry from the word

For each $1\le d\le n$ compute
$$
   l_d=\max\big(\{0\}\cup
    \{i+1:0\le i<n-d,\ w_i\ne w_{i+d}\}\big).
$$
This is the earliest cut admitting suffix period $d$. Both
$J_l$ and $B(l)$ are nondecreasing in $l$. Indeed
$B(l+1)=\max(l+1,B(l)+\theta w_l)$. Thus for each period
in the two tests above only this earliest cut needs to be tried.

There is also an exact recovery rule. Suppose a rational
realization has actual cycle entry $l$ and least period $p$.
For every $1\le d\le n-l-p$,
$$
             l_d\ge l,\qquad l_d=l\ \Longleftrightarrow\ p\mid d.
                                                               \tag{9}
$$
In fact, if $l_d\le l$ then the departures from $l$ agree
with their shifts by $d$ for at least $p$ letters. Both
infinite tails are $p$-periodic, so they agree forever.
The two states are equal by divisibility of their cross
difference by arbitrarily large powers of two. Hence $p\mid d$.
The same infinite agreement would then extend to $l_d$
using the observed matching bits between $l_d$ and $l$.
If $l_d<l$ this forces a repeated state before the actual
entry. Conversely $p\mid d$ gives matching from $l$.

For witnesses in (ii) on the card, fix $0<\eta<1-b$.
Among $1\le d\le(1-b-\eta)n$, minimize $l_d$, breaking ties
by the smallest $d$. Eventually the result is exactly $(l,p)$.
Indeed $l\le bn+o(n)$ and $p=o(n)$, so the range includes $p$
and lies inside (9). Formulas (3) and (4) of the proof now
recover the rational itself. This is a conclusion for witness
sequences. A finite string alone does not certify the
asymptotic hypotheses or give a threshold for recovery.

## The support condition matters

Take $w=(1^a0^a)^2$ with $n=4a$. Condition (C) holds by
splitting each of the four runs into a large fixed number of
almost equal pieces. The periodic continuation of the first
copy has rational value
$$
                      \frac{3^a-2^a}{4^a-3^a}
$$
by (4) of the proof. Its height is at most
$\log_2(4^a-2^a)<2a$. Yet any suffix with period $p=o(a)$
starts at or after position $3a$ for large $a$. Otherwise the
one at $3a-1$ forces a one in the last zero run. Every such
cut has $B(l)\ge 2a+\theta a$ by taking $i=2a$.
Equality holds at $l=3a$, since the expression in the maximum
decreases on ones and increases on zeros. Thus with the support
restriction the first ratio in (8) is $(2+\theta)/4$, strictly
above one half. The test fails for unrestricted denominators.

## An indicator and its complement

Take the infinite word with ones exactly at positions
$1,2,4,8,\ldots$, starting at position zero. It is the coding
of the substitution
$$
              a\mapsto ab,\qquad b\mapsto bc,\qquad c\mapsto cc
$$
started at $a$, with one only at $b$. Indeed $a$ stays at zero,
and each old $b$ contributes one $b$ at twice its position,
in addition to the new one at position one. Both this word
and its complement have (C) by
[[theory/g2_divergence/L15472_height_after_a_compressed_prefix/partitions|the exponential growth argument]].

For $2^j<n\le2^{j+1}$, any suffix with period $p=o(n)$ must
start after $2^j-p$ for large $n$. Otherwise the bit at $2^j$
would also occur at $2^j-p$, which lies strictly between
$2^{j-1}$ and $2^j$. Thus $l\ge n/2-o(n)$. For the indicator
the prefix has only $O(\log n)$ ones, so both ratios in (8)
are $1/2$. The matching upper bound takes $n=2^{j+1}$ and
$l=2^j+1$, leaving a constant suffix.

For the complement, $J_l\ge l-O(\log n)$, so the second ratio
is one. The first ratio is $\theta/2$ because
$\theta J_l\le B(l)\le\theta l$, with the same cuts attaining
the upper bound.

## Positive lower density for a coded morphism

For a word $w=\psi(\sigma^\infty(a))$ as in L15472(c), suppose
$w$ is not eventually periodic and the lower density of ones
is positive. The second ratio in (8) is one. Indeed a smaller
ratio would give prefixes of lengths $n$ with $J_l=o(n)$,
so $l=o(n)$ by positive lower density, followed by a suffix
of period $p=o(n)$. We show that this would imply eventual
periodicity.

Put $u=\sigma^\infty(a)$ and $M_j=|\psi(\sigma^j(a))|$.
From the proof of L15472(c), $M_{j+r}\ge(3/2)M_j$ eventually
for fixed $r$, and each accessible letter occurs in a fixed
prefix $\sigma^b(a)$. In particular $M_{j+1}=O(M_j)$. Indeed the vectors
$(|\psi(\sigma^j(i))|)_i$ are successive images under one
fixed linear transformation. The first linear dependence
expresses a vector in terms of its predecessors and persists
under all forward shifts. For the coordinate $a$, monotonicity
of $M_j$ thus bounds each new term by a constant times the last.

For large $j$ some recurrent letter $i$ of $u$ has image
$D_i=\psi(\sigma^j(i))$ of length at least $c M_j$, with fixed
$c>0$. Choose $R$ so that $\sigma^R(a)$ contains every occurrence
of each letter appearing only finitely often. The extension
from this prefix to $\sigma^{R+r}(a)$ consists of recurrent
letters. Their images give
$M_{j+R+r}-M_{j+R}\ge M_j/2$ in total, proving the assertion.

For each recurrent $i$ consider the words from one occurrence
of $i$ in $u$ at positive position up to but excluding the next.
There is a finite sublist which tests a common fixed point for
all these returns. To see this, assign to each letter $k$ a
formal map $X\mapsto g_k+z_kX$. Compose in word order, first
map outermost. For each return $U$ the fixed-point equation
$g_U+(z_U-1)X=0$ is polynomial in the same finite list of
variables. Finitely many such polynomials generate their ideal
over $\mathbb Q$. Indeed, order monomials first by degree then
lexicographically. The leading monomials of elements of the
ideal have finitely many divisibility-minimal elements. An
infinite list of distinct minimal ones would have an infinite
coordinatewise nondecreasing subsequence of exponent vectors,
by taking a nondecreasing subsequence in each coordinate in
turn. Choose an ideal element for each minimal monomial.
Canceling successive leading terms proves these elements
generate the ideal. Only finitely many original equations are
needed to express them, proving the finite test.

Choose a fixed symbolic prefix of $u$ containing a test
occurrence and its next $i$ for each selected return of each
recurrent letter. Take $j$ large enough that $M_j\ge l$ and
$c M_j\ge p$, with $M_j=O(1+l+p)$ by the bounded ratio.
The image of the symbolic test prefix has length $O(M_j)$,
since each letter image has length at most $M_{j+b}$.
Thus it lies inside the length-$n$ prefix if $l+p=o(n)$
and $n$ is large.

Choose the recurrent $i$ with $|D_i|\ge c M_j$. All its test
occurrences and their successors start at or beyond $M_j$
because the first symbolic letter is $a$. They lie in the
periodic suffix. Their equal first $p$ bits determine the
same infinite periodic continuation $X$. Represent binary
words by their ordinary generating series, with bits as
coefficients starting at degree zero. Substitute the polynomial
of $D_k$ for $g_k$ and $Z^{|D_k|}$ for $z_k$. The affine maps
now prepend the words $D_k$. Every tested return fixes $X$,
so all returns do. Every such image has positive length since
it contains $D_i$. Concatenating the actual returns therefore
gives an infinite tail equal to $X$, contradicting the hypothesis.
