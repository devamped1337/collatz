---
name: theory/models_computation/tao_power_rate/L15565_ternary_relations_on_one_word/_proof
desc: |
  Fix the old part of the word and expose one block at a time.
  At fixed count a ternary residue selects at most one word.
  Interpolation and a choice of gap size handle several sites.
tags: []
sources: []
created: 2026-12-26T19:01:37Z
updated: 2026-12-26T19:01:37Z
---

# theory/models_computation/tao_power_rate/L15565_ternary_relations_on_one_word/_proof

***

Prove the [claim](_index.md) by revealing a fresh block
before each group of dates. The proof uses the parity
bijection and elementary polynomial interpolation, both
spelled out below. Write $v_3(0)=+\infty$.

## Branches and residues

A length-$l$ word with $j$ ones sends its input $z$ to
$$
                    (3^j z+C)/2^l,\qquad 0\le C\le3^l-2^l.       \tag{1}
$$
Appending a letter $e$ replaces $C$ by $3^eC+e2^l$.
This proves the bound by induction, with equality on
the all-one word. Each word specifies exactly one initial
residue modulo $2^l$. In fact adding $2^i$ to an input
preserves its first $i$ parities and flips the next one,
because the numerator slope of every branch is odd.

For a fixed input residue at three, the weight of any one
output class modulo $3^L$ after $L$ independent departures
is at most
$$
                \pi_L=\sum_{j=0}^L p^j(1-p)^{L-j}.               \tag{2}
$$
For fixed $j$, the class determines $C$ modulo $3^L$,
hence exactly. Then $3^jz+C\equiv0\bmod 2^L$ determines
the binary class of the input, so at most one word of
each count can work. The input residue at three is held
fixed while its binary class may vary. These requirements
are compatible by coprimality.

A prefix with at least $r$ ones fixes the site at its end
modulo $3^r$ by (1), since $2$ is invertible there. The
same is true at every later date once its preceding
letters are specified. All these assertions apply
simultaneously to every integral lift of the full word.

## Interpolation one group at a time

If a polynomial of degree at most $d$ with coefficients
integral at three has some coefficient of valuation
below $R-d(L-1)$, then the residues modulo $3^L$ of
its integer roots modulo $3^R$ number at most $d$.
Otherwise interpolate at $d+1$ such roots in distinct
classes. Each Lagrange denominator has valuation at most
$d(L-1)$, forcing every coefficient to have valuation
at least $R-d(L-1)$. This proof also covers $d=0$.

Condition on all the letters from each group's first
date up to but excluding its last date. Keep a distinct
indeterminate for the first site of each group. Make the
substitutions of the statement and multiply by $2^{DG}$.
The result $Q$ has degree at most $D$ and integer
coefficients. Its sum of absolute coefficients satisfies
$$
                     \|Q\|\le\|P\|(2\cdot3^G)^D .                \tag{3}
$$
Indeed raise the denominator of each affine substitution
to $2^G$ in (1). Both the numerator norm and the scalar
$2^G$ for an unused factor are at most $2\cdot3^G$.
Apply the triangle inequality and submultiplicativity
of the norm. Clearing this denominator preserves the
congruence in both directions.

Each first site has $L$ unused letters immediately
before it, disjoint from the fixed letters and from
the earlier first sites' determining prefixes. Conditional
on the history up to the start of those $L$ letters
and on the fixed letters, (2) therefore bounds every
point mass of the site's residue modulo $3^L$.
Independence between first sites is unnecessary.

For $Q\ne0$ order its monomials lexicographically,
using the latest group variable first. Its leading
coefficient has valuation
$$
                        v<r-D(L-1)                               \tag{4}
$$
by (3) and the hypothesis. Under (4) we prove the
bound $D\pi_L$ by induction on the number of variables.
For a constant, (4) precludes vanishing modulo $3^r$.
Otherwise let $d$ be the degree in the latest variable.
The coefficient of that power is a polynomial of degree
at most $D-d$ with the same leading coefficient. Apply
induction to it at precision $r-d(L-1)$, losing at most
$(D-d)\pi_L$. This uses (4) with exactly the same
threshold.

For $d=0$ this suffices. For $d>0$ fix the history to
the start of the last unused block. All earlier first
sites are known modulo $3^r$. Off the preceding exception,
substitute any such representatives into $Q$. Its leading
coefficient in the final variable has valuation below
$r-d(L-1)$. Interpolation and (2) now cost at most
$d\pi_L$ more. All residues throughout may be read to
the original precision $r\ge L$, even when the induction
tests a weaker congruence. Averaging proves the finite
bound. When $Q=0$ the grouped identity already holds
and gives exact equality on every lift.

## Simultaneous tests

Put $a=\lfloor\delta n/2\rfloor$ and $r=\lfloor p\delta n/4\rfloor$.
The event of fewer than $r$ ones before $a$ costs $O(\exp(-c_0 n))$
for some $c_0>0$. Here and below we use the elementary
Bernoulli tail bound $\Pr(|J-pk|\ge t)\le2\exp(-2t^2/k)$
for $k>0$ trials. Indeed the log moment generating function
of a centered bit vanishes with its first derivative at
zero, and its second derivative is a Bernoulli variance,
at most $1/4$. Multiply the exponential bounds and optimize
the exponential Markov inequality in each direction.

For at most $m$ dates use $L=\lfloor r/(4mD)\rfloor$.
One has $G+L\le mL$, and the earliest date has the
required block for large $n$. Put $B=\binom{m+D}D$.
For any one size there are at most $(n+1)^m$ choices
of dates and $(1+2\lfloor 2^{cn}\rfloor)^B$ polynomials,
each of norm at most $B2^{cn}$. For small enough $c>0$
the norm hypothesis holds. Since
$\pi_L\le(L+1)\max(p,1-p)^L$, a further reduction of $c$
makes the union bound exponentially small. All constants
can be taken uniformly on a compact interval of biases
in $(0,1)$.

The grouped identity implies the full branch identity by
substituting the actual first-site maps in the independent
indeterminates. The latter gives exact equality on every
lift. For rational coefficients clear their denominators,
which only strengthens a given congruence. If each numerator
and positive denominator has magnitude at most $2^{c'n}$,
the new height is at most $2^{Bc'n}$ by multiplying each
numerator by the other denominators. Take $Bc'\le c$.
This completes all assertions.
