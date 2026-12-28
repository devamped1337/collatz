---
name: theory/models_computation/tao_power_rate/L15977_competitors_for_permanent_odd_winners
desc: |
  An explicit competitor defeats a proposed permanent
  winner on one parameter in 56. Every finite gap word
  can still end three winning paths. A parity search
  lists the finite winners in sublinear work at depths
  between the stated threshold and a polynomial in bits.
tags: []
sources: []
id: L15977
statement: |
  On positive integers let T halve evens and take (3x+1)/2
  on odds, Sx=(3x+1)/2^g(x) on odds with g(x)=v_2(3x+1).
  At odd depth i minimize x/2^H_i(x) over units x with
  S^i x=y, H_i the sum of gaps, units prime to six.
  Allow previous visits. For u>=1 let q=12u+1 and p its
  least unit parent. C_d (d>=2) requires p,q,Sq to win at
  depths d,d-1,d-2 at S^(d-1)q>1 and g(q) in {2,3,4}.
  E_d requires also distinct q through S^d q.
  (a) Set P=(2|3)*4, A=(2|1P)*(4|3 1*2), W=(4|3P)A.
  If 3 does not divide u and q starts with l gaps in W,
  u strictly beats p at depth l+2 at the same terminal.
  The union of these prefix conditions over all lengths l,
  with 3 not dividing u, has natural density 1/56 among u.
  (b) For every finite positive gap word w of length k,
  E=1+sum_(g in w)(g-1), m=1+2E+k, N>=m+6E+7, arbitrarily
  large q in E_(N+2) have gaps from Sq starting with
  1^(N-m) 2 1^(2E) w and g(p)=g(q)=2.
  (c) For integer X>=1 of m bits, rho=1/log_2 3 and
  d>=floor(rho m floor(log_2 m)), list all units through X
  winning at depth d, also C_(d+1), E_(d+1) for d>=1, in
  2^(m H_2(rho)) poly(m+d) bit operations and polynomial
  working space, H_2 binary entropy. For polynomial depths
  in this range the work is O(X^0.949956).
  (d) For U=C or E put h_m=sum 1/q over U_(m^2+1) on
  [2^m,2^(m+1)), T_d=sum_(m=d to 4d-1) h_m+100(49/50)^(4d).
  For d>=1 the reciprocal sum on U_(d^2+1) below 2^d plus
  T_d decreases to the reciprocal sum on the intersection.
  Under L15440(a) with the finite-place rational Subspace
  Theorem and the three integer inequalities of L14098,
  at d>=m^2 each list in (c) has O(X^s) terms for some
  s<0.905947 and T_d=o(2^(-0.094053d)), ineffectively.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L15335, L15440]
created: 2026-12-27T07:43:02Z
updated: 2026-12-27T07:43:02Z
---

# theory/models_computation/tao_power_rate/L15977_competitors_for_permanent_odd_winners

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15977_competitors_for_permanent_odd_winners/_proof|_proof]]: Match an explicit rival by tracking a dyadic affine relation.
Force arbitrary tails by inverting at a negative rational.
Recover winning prefixes from short parity windows.

[[theory/models_computation/tao_power_rate/L15977_competitors_for_permanent_odd_winners/evidence/_index|evidence/]]: Test rival transitions, construct prescribed suffixes,
and compare all three lists with direct enumeration.
Bound the entropy exponent by rational arithmetic.

***

**A gap pattern can exclude a winner at the start even
though every finite pattern occurs at the end of three
winning paths.**

## Statement

Use $T(2x)=x$, $T(2x+1)=3x+2$ on positive integers. On
odd $x$ put $g(x)=v_2(3x+1)$, $Sx=(3x+1)/2^{g(x)}$ and
$H_i(x)=\sum_{j=0}^{i-1}g(S^j x)$. A unit is prime to six.
For a unit $y$ the winner $z_i(y)$ minimizes $x/2^{H_i(x)}$
among units reaching $y$ in exactly $i$ odd returns.
Earlier visits are allowed. A permanent winner wins at
every depth at its own terminal.

For $u\ge1$ integral take $q=12u+1$ and its least unit
parent $p$, equal to $64u+5$ if $u\equiv2\pmod3$ and
$16u+1$ otherwise. For $d\ge2$ use the tests of
[[theory/models_computation/tao_power_rate/L15335_three_consecutive_cost_winners/_index|L15335]].
Membership $q\in C_d$ requires $g(q)\in\{2,3,4\}$ and,
at $y=S^{d-1}q>1$,
$$
 (z_d(y),z_{d-1}(y),z_{d-2}(y))=(p,q,Sq).
$$
For $E_d$ require also distinct $q,Sq,\ldots,S^d q$.

**(a) Excluding prefixes.** Use a bar for alternatives
and a star for zero or more repetitions. Form the words

~~~
P = (2|3)* 4
A = (2|1 P)* (4|3 1* 2)
W = (4|3 P) A
~~~

If $3\nmid u$ and the gaps from $q$ begin with a word
of length $l$ in $W$, then $S^{l+2}u=S^{l+2}p$ and
$u$ strictly beats $p$ at that depth. The set of positive $u$
satisfying these hypotheses for some $l$ has natural
density $1/56$.

**(b) Prescribing suffixes.** Let $w$ be any finite word
of positive gaps, including the empty word. Set
$$
 E=1+\sum_{g\in w}(g-1),\quad L=2E,\quad
 m=1+L+|w|,\quad D=m+E-1.
$$
For every integer $N\ge D+5E+8$, put $h=N-m$. There are
arbitrarily large $q\in E_{N+2}$ with $g(p)=g(q)=2$ and
first $N$ gaps from $Sq$ equal to $1^h\,2\,1^L w$.

**(c) Listing winners.** Let $X\ge1$ be an integer of
$m$ bits, $\rho=1/\log_2 3$, and $H_2$ binary entropy in
bits. For integer $d\ge\lfloor\rho m\lfloor\log_2 m\rfloor\rfloor$
one can list all unit sources through $X$ winning at depth
$d$ in
$$
 2^{mH_2(\rho)}\operatorname{poly}(m+d)
$$
bit operations and polynomial working space in $m+d$.
The same bounds list $C_{d+1},E_{d+1}$ through $X$ when
$d\ge1$. For any polynomial upper bound on these depths
in $m$, the work is $O(X^{0.949956})$.

**(d) Reciprocal bounds and output size.** For $U=C,E$
separately and $m,d\ge1$ put $\lambda=49/50$ and
$$
 h_m=\sum_{q\in U_{m^2+1}\cap[2^m,2^{m+1})}\frac1q,\qquad
 T_d=\sum_{m=d}^{4d-1}h_m+100\lambda^{4d}.
$$
The computable rationals
$$
 \sum_{q\in U_{d^2+1},\,q<2^d}\frac1q+T_d
$$
decrease to the reciprocal sum on $\bigcap_{i\ge2}U_i$.
Under the inputs of L15440(a) each list in (c) at
$d\ge m^2$ has $O(X^s)$ terms for some $s<0.905947$,
and $T_d=o(2^{-0.094053d})$. These last estimates have
ineffective constants.

## What it says

For $u=32441$ the triple passes at depth six. At seven
only the parent loses. The rule in (a) detects the loss
from the five gaps $3,2,2,4,4$. Part (b) allows those
same gaps at the end of much longer winning paths.
Part (c) searches for the sources by reconstructing them
from a shorter winning prefix.

## What it does not give

The density in (a) includes overlaps with other exclusions.
The word length gives an upper bound on the first loss.
Part (b) does not give a permanent winner. The estimate
for $T_d$ leaves the cost of false positives below the
cutoff uncontrolled. Neither convergence of every orbit
nor absence of escape follows.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L15335_three_consecutive_cost_winners/_proof|L15335]]
uses two fours and one further return. Part (a) includes
this pattern and allows two loops in the competitor.
[[theory/models_computation/tao_power_rate/L14413_first_improvements_after_unit_gaps/_index|L14413]]
locates first improvements after runs of ones.
[[theory/models_computation/tao_power_rate/L15335_three_consecutive_cost_winners/finite_windows|The finite windows of L15335]]
repeat specific direct steps between successive winners.
Part (b) prescribes arbitrary final gaps on the forward
paths. [[theory/models_computation/tao_power_rate/L14425_sparse_search_for_permanent_odd_sources/_index|L14425]]
searches selected depths using all odd sources. Here the
search lists all winning units at a specified large depth.
Part (d) replaces a geometric tail by computed shells
and a smaller geometric remainder.

## Standing

Proved at tier 0, recorded by Plasma AI. Sections 4 to 6
of *Collatz meeting product and permanent winners* give
the three constructions and tail comparison. The GPT-6
card author reconstructed the proof and finite checks.
Two separate nonauthor readers checked the
source arguments, including the inverse step at negative
values and the stopping budget. The second also read the
draft proof and identified the initial site of the common
suffix as $S^h x$. These readings cover neither the final
package nor the full upstream corpus. No formal proof or
independent verification record is claimed.

**Dependency roles.** L15335 supplies the original tests
and its [[theory/models_computation/tao_power_rate/L15335_three_consecutive_cost_winners/_products|reciprocal shell bound]].
The proof repeats its adjacent-depth inequality.
[[theory/g2_divergence/L15440_weighted_projections_of_parity_windows/_index|L15440(a)]]
supplies only the last two asymptotic estimates in (d),
using its finite-place rational Subspace Theorem and the
three integer inequalities of L14098.

## How to verify

In the [[theory/models_computation/tao_power_rate/L15977_competitors_for_permanent_odd_winners/_proof|proof]]
check the final unconstrained gap, the denominator after
the marker, and the direction of the bit-length drop.
The [[theory/models_computation/tao_power_rate/L15977_competitors_for_permanent_odd_winners/evidence/_index|finite checks]]
compare all three lists to direct enumeration.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15977_competitors_for_permanent_odd_winners/evidence/main.py
~~~

## Roadmap

Can the prefix of a passing middle give an effective
upper bound on its first loss when one occurs?
