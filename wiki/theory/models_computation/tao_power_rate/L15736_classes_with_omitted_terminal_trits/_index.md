---
name: theory/models_computation/tao_power_rate/L15736_classes_with_omitted_terminal_trits
desc: |
  Dropping r terminal trits gives a finite random set of
  differences. Its law at fixed count has an expansion to
  every order, effective for r growing slowly. The mean
  log size has an explicit constant after the linear and
  logarithmic terms.
tags: []
sources: []
id: L15736
statement: |
  Force the first bit to one. Use independent bits of
  bias .62498<=p<=p_max<1 thereafter, or condition on
  n=ps ones in s bits. For a prefix w of length t>=1
  with a ones in positions i_1<...<i_a from zero let
  B(w)=sum_(l=1)^a 2^(i_l) 3^(a-l). For integer r>=0 let
  U_(r,t) be the set of even integers j with B(w)-B(w')
  =3^(a-r) j for some w' of the same length and count.
  Under independence after the first bit these sets
  increase to a finite set almost surely. Its law nu_r(p)
  is smooth (one-sided at endpoints) in each norm
  ||lambda||_d=sum_U (1+log_2 |U|)^d |lambda(U)|, d>=0.
  The fixed count law of U_(r,s) has an expansion through
  every fixed order k>=0 in 1/s with coefficients depending
  on p,r, error O(exp(C sqrt(1+r))/s^(k+1)) in that norm.
  Its constant and linear coefficients are nu_r and
  -(1-p)(nu_r'+p nu_r''/2). Write b_r(p)=E_(nu_r) log_2 |U|.
  For 1<=r<=n the entropy in bits of trit n-r+1 from
  the low end of 2^(-s)B(w) mod 3^n given lower trits
  is b_r(p)-b_(r-1)(p)+O(exp(C sqrt(1+r))/s) at fixed count.
  For each fixed r>=1 the difference is strictly below
  h(p)=H_2(p)/p. For independent geometric gaps G_i on
  positive integers of parameter p put S_i=sum_(l<=i) G_l,
  A_i=sum_(l=1)^i 3^(l-1)2^(-S_l) mod 3^i, V=(1-p)/p^2.
  Then b_r=r h(p)-log_2(2 pi e V r)/2
  +sum_(i>=1) H(G_1 | A_i)+O(1/r) for r>=1.
  Bounds are uniform in p and r with constants allowed
  to depend on p_max,d,k. [map: Syracuse offset law]
status: proved
tier: 0
depends_on: [L14106, L14108, L15735]
created: 2026-12-27T07:43:02Z
updated: 2026-12-27T07:43:02Z
---

# theory/models_computation/tao_power_rate/L15736_classes_with_omitted_terminal_trits

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15736_classes_with_omitted_terminal_trits/_proof|_proof]]: Erase early ones to compare words at a reduced precision.
Expand the probability of each prefix after forcing its
first bit. Sum entropy increments to identify the constant.

[[theory/models_computation/tao_power_rate/L15736_classes_with_omitted_terminal_trits/evidence/_index|evidence/]]: Erase the earliest ones, compare growing difference sets,
and check the first correction by expanding the independent
prefix probability.

***

**The class law stabilizes even after omitting terminal
trits.** For each fixed number omitted, this law gives
the limiting entropy of the next trit and its corrections
at finite duration.

## Statement

Fix $.62498\le p\le p_{\max}<1$. Start with a one
followed by independent bits of bias $p$. On a prefix
$w$ of length $t\ge1$ with $a$ ones in positions
$0\le i_1<\cdots<i_a$ put
$$
 B(w)=\sum_{l=1}^a 2^{i_l}3^{a-l}.
$$
For each integer $r\ge0$ take the set
$$
 U_{r,t}=\{j\in2\mathbb Z\mid B(w)-B(w')=3^{a-r}j
   \text{ for some word }w'\text{ of length }t
   \text{ and count }a\}.
$$
Interpret negative exponents as reciprocals. The even restriction ensures that $w'$ also
starts with one. Define the fixed count law $\nu_{r,s,n}$
of $U_{r,s}$ by conditioning on $n=ps$ ones in $s$ bits
when integral.

**(a) Distribution.** The sets increase to a finite set
almost surely, of law $\nu_r(p)$ under independence after
the initial one. On signed measures on nonempty finite
sets use
$$
       \|\lambda\|_d=\sum_U(1+\log_2|U|)^d|\lambda(U)|,\qquad d\ge0.
$$
In each such norm $\nu_r$ is smooth with one-sided
derivatives at the endpoints. Uniformly for fixed $d$
and integer $k\ge0$,
$$
 \nu_{r,s,n}=\sum_{j=0}^k s^{-j}\lambda_{r,j}(p)
       +O_{d,k}\left(s^{-k-1}\exp(C_{d,k}\sqrt{1+r})\right),
$$
where
$$
 \lambda_{r,0}=\nu_r,\qquad
 \lambda_{r,1}=-(1-p)(\nu_r'+p\nu_r''/2).
$$
The proof gives every coefficient by an absolutely
convergent sum over prefixes. In particular the
remainder is $s^{-k-1+o(1)}$ or smaller for
$r=o(\ln^2 s)$.

**(b) The next trit.** Set $b_r(p)=\mathbb E_{\nu_r}\log_2|U|$
and $h(p)=H_2(p)/p$ for binary entropy in bits.
In the fixed count experiment let $D_i$ be trit $i$
counted from one at the low end of $2^{-s}B(w)\bmod 3^n$.
For $1\le r\le n$,
$$
 H_s(D_{n-r+1}\mid D_1,\ldots,D_{n-r})
    = b_r(p)-b_{r-1}(p)+O(s^{-1}\exp(C\sqrt{1+r})).
$$
For each fixed $r\ge1$ the difference on the right is
strictly less than $h(p)$ throughout the bias interval.

**(c) Mean log size.** Take independent positive gaps
of masses $p(1-p)^{g-1}$ at $g\ge1$ and put
$$
 S_i=\sum_{l=1}^i G_l,\qquad
 A_i=\left[\sum_{l=1}^i3^{l-1}2^{-S_l}\right]_{3^i}.
$$
Use least residues and modular inversion of two. Write
$H_p$ for entropy in bits under these gaps. Put
$$
 B(p)=\sum_{i\ge1}H_p(G_1\mid A_i),\qquad V=(1-p)/p^2.
$$
The series converges uniformly and for $r\ge1$,
$$
       b_r(p)=r h(p)-\tfrac12\log_2(2\pi e V r)+B(p)+O(1/r).
$$
All bounds are uniform in $p,r$ with constants allowed
to depend on $p_{\max}$.

## What it says

For $r\le n$, $|U_{r,s}|$ counts the words at fixed
duration and count with the observed $n-r$ low trits.
Sampling a word weights its class by size. Part (a)
allows the unbounded test $\log_2|U|$ with this weighting.
Taking differences in $r$ determines the entropy gained
from one more trit.

## What it does not give

For $r$ comparable to $s$ the error bound in (a) need
not decay. Part (c) estimates the limiting mean after
first sending the word length to infinity with $r$ fixed.
The logarithmic weights give no corresponding error for
the mean class size itself.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14106_finite_classes_at_the_critical_count/_proof|L14106, Section 7]]
expands the full integral class law to first order at
fixed count without forcing the initial bit. Here a
first derivative accompanies the second derivative.
Erasing the first ones controls the cost of increasing
the number of omissions.
[[theory/models_computation/tao_power_rate/L15051_parities_and_ternary_digits_at_fixed_count/_index|L15051]]
estimates log sizes on the scale of the whole word at
precisions at least the count under the rational Subspace
Theorem. It does not give the constant in (c).

## Standing

Proved at tier 0, recorded by Plasma AI. The source
notes *The distribution of classes after omitting
terminal trits* and *The constant in the mean log class
size* give the argument. An Astra reader (GPT-6 family)
separate from the writers and the card author examined
both notes, including the cost of erasure, the weighted
norm, the signed entropy difference, and the order of
limits. A separate Astra computation tested the finite
erasure and class identities. These readings concern
the source material. The card author derived the proof
here, using the change bounds and the entropy estimates
below without rederiving them. No formal proof or
verification record is claimed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14106_finite_classes_at_the_critical_count/_index|L14106]]
and
[[theory/models_computation/tao_power_rate/L14108_finite_classes_below_the_critical_count/_index|L14108]]
bound the probability of a new integral partner in the
two overlapping bias ranges.
[[theory/models_computation/tao_power_rate/L15735_inverse_gap_recovery_and_trit_entropy/_index|L15735]]
supplies the strict loss, summable first-gap uncertainty,
and the two estimates for the next gap. All inputs
are used at tier 0.

## How to verify

In the [[theory/models_computation/tao_power_rate/L15736_classes_with_omitted_terminal_trits/_proof|proof]]
check which ones disappear, why only one word needs
a bound on their positions, and how the forced bit
changes the derivative. Verify the sign of (4) before
using Stirling's formula.
The [[theory/models_computation/tao_power_rate/L15736_classes_with_omitted_terminal_trits/evidence/_index|finite checks]]
test the erasures, growth of the sets, prefix masses,
and first correction.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15736_classes_with_omitted_terminal_trits/evidence/main.py
~~~

## Roadmap

Can a polynomial in $r$ replace the exponential of
$\sqrt{1+r}$ in the remainder?
