---
name: theory/g0_cycles/L15424_parity_distance_and_block_edits/dictionary
desc: |
  Compare a high segment with a short list of repeated words.
  Propagate each cut to every copy of its word. Only the
  original word starts determine the number of monomials in
  the separation test.
tags: []
sources: []
created: 2026-12-26T08:27:02Z
updated: 2026-12-26T08:27:02Z
---

# theory/g0_cycles/L15424_parity_distance_and_block_edits/dictionary

***

This is the high departure case for
[[theory/g0_cycles/L15424_parity_distance_and_block_edits/_index|L15424(c)]].
Assume (H) of
[[theory/models_computation/L15422_moving_subspace_scales/_index|L15422]].
Use binary logs except for $\ln$, the rational height $h$
of the card, $\theta=\log 3$, and
$m(a,b)=2^a3^b$ for integer exponent pairs. Distances and
sizes of pairs are in the sup norm.

## 1. Separation of monomials

Fix a sufficiently large integer $S$ and $0<\sigma\le1$.
Outside $O(S^{16}(1+\log(1/\sigma)))$ dyadic scales of
positive integers $N$, the following holds simultaneously.
Take one to $S$ pairs $p_i=(a_i,b_i)$ of size at most $SN$
with mutual distances at least $\sigma N$, and nonzero
rational $c_i$ with $h(c_i)\le\sigma S^{-40}N$ individually.
Then
$$
         \left|\sum_i c_i m(p_i)\right|
                  >2^{-N/S}\max_i m(p_i).                  \tag{1}
$$

First exclude exact relations with individual coefficient
heights up to $\sigma S^{-20}N$. Take a minimal vanishing
subsum, of diameter $D$ between $\sigma N$ and $2SN$.
Multiply through by the product of coefficient denominators.
The integer coefficients have log absolute value at most
$S^{-19}D$. Subtract the two coordinate minima from all
exponent pairs. Choose the prime $B=2$ or $3$ whose exponent
range attains $D$. Order by that exponent and delete all
terms with exponent $D$. The remaining list begins at
exponent zero and sums to a multiple of $B^D$. Every
nonempty prefix is nonzero by minimality. A singleton is
impossible since its coefficient would be divisible by
$B^D$.

Apply [[theory/models_computation/L15422_moving_subspace_scales/_index|L15422(b)]]
to the list with length parameter $D\log B$, auxiliary prime
the other of two and three, size constant 2, and $\eta=1/2$.
Indeed the auxiliary powers are at most $3^D$, the prefix
penalty vanishes, and the coefficient allowances sum to
at most $S^{-18}D$. This costs $O(S^7\ln(2S))$ scales of
$D$, hence $O(S^7\ln(2S)(1+\log(2S/\sigma)))$ of $N$.

For the real bound discard $N<\sigma^{-1}S^{100}$ at a
cost of $O(\log(2S/\sigma))$ scales. Suppose (1) fails.
A singleton has $|c_i|\ge2^{-\sigma S^{-40}N}$, so there
are at least two terms. Clear denominators. Both the
multiplier and the absolute integer coefficients $c'_i$
are at most $2^{\sigma S^{-39}N}$. In the vector of
$c'_i m(p_i)$ replace a largest-monomial coordinate by the
whole sum using a determinant-one matrix $V$.

Use [[theory/models_computation/L15422_moving_subspace_scales/_index|L15422(c)]]
with parameter $10S$ and $\kappa=\sigma S^{-30}\le(10S)^{-20}$.
The transformed vector belongs to $\mathbb Z[1/6]^d$ and
is nonzero. At both finite places use $V^{-1}$, of joint
log height zero with its inverse and one. At two and three
use scores $-a_i/N,-\theta b_i/N$. At infinity use
$(\log m(p_i))/N+S^{-5}$, subtracting $1/S$ at the
replaced coordinate. These upper bounds include the cost
of clearing denominators and the assumed small sum.
Each score has magnitude at most $10S$ and the total is
at most $-1/S+S^{-4}$. Outside
$O(S^{14}\ln(2S)+\log(1/\sigma))$ scales the transformed
vector lies in a proper rational subspace with primitive
maximal minors bounded by $2^{\kappa N}$.

One nonzero maximal minor and its single replacements
give a nonzero annihilating row of integers of magnitude
at most $2^{\kappa N}$ by cofactor expansion. Multiplying
by $V$ keeps it nonzero and costs at most a factor $S$.
After multiplying entries by the $c'_i$ and dropping
zeros we have an exact relation of coefficient heights
at most
$$
         \log S+\kappa N+\sigma S^{-39}N<\sigma S^{-20}N .
$$
The first exclusion applies also to this sublist.
Adding the scale counts proves (1).

## 2. The high departure test

Fix integers $A\ge100$, $J\ge1$. Use absolute numerators
$y>0$ on a segment of fixed sign $\epsilon\in\{1,-1\}$
over a common odd denominator $b>0$. Thus the branches are
$y/2$ and $(3y+\epsilon b)/2$. Require that the whole
segment keep that sign. Use $H_b(y)=\log\max(b,y)$.
Take a segment with $L$ departures and starting numerator
$x$. Suppose that for positive integers $N,M$,
$$
       N\le L\le AN,\qquad H_b(x)\le2L/5,\qquad
       H_b(y)\ge N/A\quad\text{at every departure}.
$$
Align it within $J$ block errors of size at most $M$ to a
concatenation of at most $A$ nonempty words whose distinct
members have total length at most $L/8$.

There exists $S=C_0^{A+1}$ with $C_0$ a sufficiently large
absolute integer such that, putting $R=S(J+2)$, all such
configurations with
$$
            N\ge(M+\log(2b))\exp(100S^2R^{15})              \tag{2}
$$
occupy at most $S^{O(1)}(J+2)^{15}$ dyadic scales of $N$.
If all the constituent pairs (length, number of ones) are
integer combinations of $k$ common integer vectors with
coefficients of magnitude at most $A^t$, we can instead use
$S=(A+2)^{C_{k,t}}$ for fixed $k\ge1,t\ge0$, with a
sufficiently large integer exponent.

### Repeated words

For each distinct word mark its internal positions at
the two ends of every error in any occurrence of that word.
Include cuts for insertions. Make those cuts in every copy
of the word. Each resulting part on the comparison side
is matched completely or removed completely. Keep the
parts used at least once in a match, indexing by original
type and position. Add each nonempty actual replacement
as its own part. Call these parts generators. There are
at most $A+3J$ generators of total length
$$
                         D_0\le L/8+JM,
$$
since at most $2J$ internal cuts were added over the types.
There are at most $A(A+2J)+J$ actual occurrences.

Write a prefix pair as (length, minus the number of ones).
In the unedited comparison take the pairs $p_i$ at the
starts of the original words and at the final boundary.
For each matched generator $j$ let $f_j$ be its internal
prefix pair within its word. For a replacement use the
internal prefix at the start of the replaced comparison
substring. At a boundary use the following word with
internal pair zero, or the final boundary. Then every
actual occurrence $l$ has prefix pair
$$
            q_l=p_{i(l)}+f_{j(l)}+e_l,\qquad
            \|e_l\|_\infty\le JM .                          \tag{3}
$$
Indeed each earlier complete error changes either count
by at most $M$.

A generator of length $d_j$, weight $v_j$, and unsigned
carry $B_j$ as in [Section 1 of the proof](_proof.md)
has $c_j=\epsilon b B_j/3^{v_j}$. If $a$ is the actual
total weight then telescoping gives
$$
 F=x+\sum_l m(q_l)c_{j(l)}
     =2^L3^{-a}y_L,\qquad \nu_2(F)\ge L .                  \tag{4}
$$
The ratio $F/x$ is the product of $1+\epsilon b/(3y)$
over the odd departures. By (2), $b<2^{N/A}$ so every
departure has $y\ge2^{N/A}$. Since all increments have
one weak sign,
$$
 \sum_l |m(q_l)c_{j(l)}|
       \le x(\exp(Lb2^{-N/A})-1)\le x2^{-N/(2A)} .          \tag{5}
$$
Here $1+\log L+\log b\le N/(2A)$ by (2) and $L\le AN$.
Omit zero generators in (4), keeping the original prefix
counts. At least one remains since otherwise $2^L\mid x$,
contrary to $0<x\le2^{2L/5}$.

## 3. The grid uses only original word starts

Let $\mathcal B_i$ denote the set of sums of at most $i$ original
pairs $p_j$, with repetition allowed. With $T=8(A+1)$,
$$
                  |\mathcal B_T|\le\binom{T+A+1}{A+1}
                         <2^{5(A+1)}<2^T.
$$
In the version with $k$ vectors negate their second
coordinates. Each prefix is a combination with coefficients
bounded by $A^{t+1}$, so $|\mathcal B_T|\le(1+2T A^{t+1})^k<2^T$
for $T=\lceil C(1+\log A)\rceil$ and $C$ large depending
only on $k,t$. In either case the pairs in $\mathcal B_T$ have
size at most $T(L+JM)$ regardless of the sizes of the
generating vectors.

Choose $S$ of the stated form large enough to exceed
$$
            100\big((T+2)A+A^2+(A+3)|\mathcal B_T|\big)             \tag{6}
$$
uniformly, using the preceding bounds. Thus $R=S(J+2)$
dominates the number of occurrences and the dimension below,
while $S$ alone suffices for all uses of (1).

Put $\zeta=\exp(-2R^{15})$. Among $\sigma=\zeta^{2i}$,
$0\le i\le S^2$, there is one such that no distance within
$\mathcal B_T$ belongs to $[\zeta\sigma N,\sigma N)$. These intervals
are disjoint and there are fewer than $S^2$ pair distances.
Distances below $\zeta\sigma N$ now give an equivalence
relation by the triangle inequality and $2\zeta<1$.
Choose representatives on $\mathcal B_i$ keeping earlier choices
as $i$ grows. There is initially one representative and
finally fewer than $2^T$, so at adjacent stages the inner
and outer representative sets $I,O$ satisfy $|O|\le2|I|$.

For every $g\in I$ and occurrence $l$, take $w=w(g,l)\in O$
representing $g+p_{i(l)}$. By (2) and (3),
$$
 m(g)m(q_l)=\alpha_{gl}m(w+f_{j(l)}),\qquad
 \alpha_{gl}=2^u3^v,\quad |u|,|v|\le 2\zeta\sigma N .
$$
Indeed $\sigma\ge\exp(-4 S^2R^{15})$ and $JM\le\zeta\sigma N$.
Distinct points of $I$ are separated by at least $\sigma N$.

Discard the exceptional scales for (1) at parameter $S$
and for L15422(c) at parameter $R$ with
$\kappa=\sigma R^{-70}$. Do so for all $S^2+1$ candidates
before choosing any data. Since $\log(1/\sigma)=O(S^2R^{15})$,
the total cost is at most
$$
 \begin{aligned}
 O\big((S^2+1)\big(&S^{16}(1+S^2 R^{15})
       +R^{14}\ln(2R)+S^2 R^{15}\big)\big)
      \le S^{O(1)}(J+2)^{15}.
 \end{aligned}
$$
The degree in $J+2$ uses that the number of candidates
and the dimension in (1) are controlled independently of $J$.

## 4. A change of basis at two

At the following point of $\mathbb Z[1/6]^d$ use the
indicated coordinates, one for each $g\in I$ and one for
each pair of $w\in O$ and a retained generator $j$,
$$
                 X_g=m(g)x,\qquad Z_{wj}=m(w+f_j)c_j.
$$
There are at least two coordinates and at most
$(1+A+3J)|\mathcal B_T|\le R$. Use the identity at infinity and
three. At two keep $Z$ and replace $X_g$ by
$$
            Y_g=X_g+\sum_l\alpha_{gl}Z_{w(g,l),j(l)}
                    =m(g)F .
$$
This is a determinant-one shear. Its inverse changes the
extra signs. For $r=\lceil2\zeta\sigma N\rceil$ all
coefficients have a common denominator dividing $6^r$ and
absolute values at most $R6^r$. Thus the joint log height
with the inverse and one is at most $\log R+2r\log 6$,
below $\kappa N\exp(-R^{15})$ by (2).

Before dividing by $N$, use at each place the log absolute
value there of the monomial $m(g)$ or $m(w+f_j)$. Adjust
these numbers as follows.

* For an $X$ row add $\log x$ at infinity and subtract $L$
  at two, where the evaluation is $m(g)F$ by (4).
* For a $Z$ row add $\log b+\theta(d_j-v_j)$ at infinity
  and $\theta v_j$ at three. This uses
  $|c_j|\le b3^{d_j-v_j}$, $|c_j|_2\le1$, and
  $|c_j|_3\le3^{v_j}$.

After division all scores have magnitude less than $R$ by
(6), since each exponent has magnitude at most
$(T+1)(L+JM)$. The monomial contributions sum to zero.
Thus the full sum times $N$ is at most
$$
 \begin{aligned}
 |I|(\log x-L)+|O|\big(\theta D_0+(A+3J)\log b\big)
                           \le -|I|L/6 .
 \end{aligned}
$$
Indeed the quotient by $|I|L$ is at most
$-3/5+\theta/4+2(\theta JM+(A+3J)\log b)/L<-1/6$
by (2). Apply L15422(c). We have a nonzero solution and
a total below $-1/R$, so we obtain a proper rational
subspace $E$ containing the solution, with log primitive
minor height at most $\kappa N$.

In any coordinate basis of $E^*$ the coefficients expressing
another coordinate have individual height at most $\kappa N$.
They are ratios of primitive minors. The $X$ rows restrict
independently. Otherwise extend a maximal independent
selection of them to a coordinate basis, and expand one
remaining $X$ in that selection. Evaluating and dividing
by $x$ gives a nontrivial vanishing relation on the inner
monomials, contradicting (1).

Extend all $X$ rows greedily by $Z$ rows in order of
increasing absolute evaluated value. Each rejected $Z$ row
uses only selected $Z$ rows of at most its own magnitude,
in addition to the $X$ rows. By (5) every individual term
$\alpha_{gl}Z_{w(g,l),j(l)}$ has size at most
$2^{-N/(2A)}|X_g|$. In its expansion the same $\alpha_{gl}$
multiplies every replacement. Hence the selected $Z$ part
of $Y_g-X_g$ has evaluated magnitude at most
$R^2 2^{\kappa N-N/(2A)}|X_g|$. Subtracting it from the
full difference leaves an $X$ combination of magnitude
at most
$$
        (1+R^2 2^{\kappa N})2^{-N/(2A)}|X_g|
                      \le2^{-N/(3A)}|X_g| .
$$
Each coefficient in this combination is a sum of at most
$R$ products of an $\alpha_{gl}$ and a minor ratio.
Clearing the product of their denominators gives height
at most
$$
        \log R+R(\kappa N+r\log 6)
                     \le\sigma R^{-40}N\le\sigma S^{-40}N .
$$
These inequalities use (2), (6), and $\kappa=\sigma R^{-70}$.

If any coefficients survive, divide by $x$ and apply (1)
to just those inner monomials. Each has size less than
$2^{N/S-N/(3A)}m(g)<m(g)$. Thus modulo the selected $Z$
rows, $Y_g$ equals $X_g$ plus earlier rows in increasing
order of $m(g)$. This triangular change preserves a basis.

Use this last basis at two and the original selected basis
at infinity and three. The only omitted rows are the same
$Z$ rows at each place. Their total scores are nonnegative.
The selected total is therefore at most $-1/6$, contradicting
the lower bound $-1/R^2$ in L15422(c). This proves the
high departure test used in the [comparison](comparison.md).
