---
name: theory/g0_cycles/L15573_denominators_at_a_lag_with_few_exceptions
desc: |
  If all but boundedly many cyclic sums of h gaps agree,
  the rational return retains asymptotically all of the log
  conductor at coprime totals. The lag may vary, with no
  displacement bound and either sign. The cutoff is ineffective.
tags: []
sources:
  - Aaron Levin, Greatest common divisors and Vojta's conjecture for blowups of algebraic tori, Invent. Math. 215 (2019), Theorem 3.2
id: L15573
statement: |
  Take k>1 positive integer gaps e_i read cyclically with
  sum l coprime to k. Put A_0=0, A_(i+1)=A_i+e_i,
  d=abs(2^l-3^k), C=sum_(0<=i<k) 2^A_i 3^(k-1-i),
  q=d/gcd(d,C). For integers 0<h<k and 0<b<l count
  J=#{0<=i<k : A_(i+h)-A_i != b}. Put Q=q/gcd(q,2^b-3^h).
  Using Levin (2019), Theorem 3.2, for each fixed T>=1
  uniformly for J<=T as k tends to infinity,
  log gcd(d,(2^b-3^h)C)=o(l), log Q/log d and log q/log d
  both tend to 1. Either sign of 2^l-3^k is allowed.
  In particular log q/log d tends to 1 if the following
  list is partitioned into boundedly many consecutive pieces
  of bounded positive periods. Put E=max_(0<=i<k)(il-kA_i)
  and write E-il+kA_i=r_i+kc(r_i), 0<=r_i<k.
  Use the list c(0),...,c(k-1) in this order.
  [map: odd returns of 3x+1 on rationals of odd denominator]
status: proved
tier: 0
depends_on: [L328]
created: 2026-12-27T09:20:15Z
updated: 2026-12-27T09:20:15Z
---

# theory/g0_cycles/L15573_denominators_at_a_lag_with_few_exceptions

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L15573_denominators_at_a_lag_with_few_exceptions/_proof|_proof]]: Cut in the middle of a long interval without exceptions.
On a translated torus the ternary exponents then prohibit
distinct powers of the conductor character in any one class.
Divisibility would give equality of the two sums before reduction.

[[theory/g0_cycles/L15573_denominators_at_a_lag_with_few_exceptions/evidence/_index|evidence/]]: Check both signs of the lag identity, the distance to the
exceptions after rotation and the examples separating the
lag and support hypotheses. Include primitive noncoprime lists.

***

**At coprime totals, agreement of the gap sums at one lag
outside a bounded set forces asymptotically the full log
denominator. The lag can move with the lap.**

## Statement

Take a cyclic list of $k>1$ positive integer gaps $e_i$ with
sum $\ell$ coprime to $k$. Put $A_0=0$, $A_{i+1}=A_i+e_i$,
extending by $A_{i+k}=A_i+\ell$. Close the equations
$2^{e_i}x_{i+1}=3x_i+1$ with $x_k=x_0$. Write
$$
 D=2^\ell-3^k,\qquad d=|D|,\qquad
 C=\sum_{i=0}^{k-1}2^{A_i}3^{k-1-i},\qquad q=d/\gcd(d,C).
$$
Thus $x_0=C/D$ and the reduced denominator is $q$ at every cut.
For integers $0<h<k$ and $0<b<\ell$ put
$$
 J=\#\{0\le i<k:A_{i+h}-A_i\ne b\},\qquad
 Q=q/\gcd(q,2^b-3^h).
$$

Using Levin (2019), Theorem 3.2, for every fixed $T\ge1$ and
$\delta>0$, for all sufficiently large $k$ depending only on
$T,\delta$, every such list and pair $h,b$ with $J\le T$ satisfy
$$
 \log_2\gcd(d,(2^b-3^h)C)<\delta\ell .
$$
Consequently $\log Q/\log d$ and $\log q/\log d$ tend to one
uniformly for fixed $T$, for either sign of $D$.

**Periodic pieces.** Put $E=\max_{0\le i<k}(i\ell-kA_i)$ and write
$$
 E-i\ell+kA_i=r_i+kc(r_i),\qquad 0\le r_i<k .
$$
In the list $c(0),\ldots,c(k-1)$ a piece has period $u>0$
if entries in it at distance $u$ agree. If a bounded number
of consecutive pieces of bounded periods partition the list,
then $\log q/\log d\to1$. The periods may differ.

## What it says

The comparator $b$ can be any sum of $h$ gaps. The proof cuts
the lap far from the exceptional dates. This makes the ternary
exponents of all surviving terms stay far from both ends of
the period. It rules out a common polynomial factor even when
the binary exponents have large changes.

For example take $k=2n^2-1$ with $n\ge2$. Use gaps one except
for $1+n$ at $0,2n,\ldots,2(n-1)n$. Then $\ell=k+n^2$
is coprime to $k$. Every $2n$ consecutive gaps include one
raised gap except for a single window containing two. Thus
$J=1$ at $h=2n$, $b=3n$. The range of $A_i-i\ell/k$
grows at least as fast as $n-O(1)$ by the first gap.

**Linear displacements near the critical slope.** Let $s$
run through sufficiently large odd primes, $k=2s$, $h=s+1$.
For either rounding $a$ of $(\log_2 3-3/2)s$, set
$$
 e_i=1+(i\bmod 2)+a[i\in\{0,s\}],\qquad
 \ell=3s+2a,\qquad b=3h/2+a .
$$
Then $0<a<s$, so $\ell$ is odd and prime to $k$. The two
roundings give opposite signs of $D$ and $\ell/k\to\log_2 3$.
Every window of length $h$ has base sum $3h/2$ and sees
one raised gap except at starts $0,s$, which see both.
Hence $b=\lfloor h\ell/k\rfloor$ and $J=2$. Both $h$ and
$k-h$ tend to infinity. The first discrepancy is
$1+a-\ell/k$, of order $k$. In fact at even dates
$2\le i<s$ the discrepancies $A_i-i\ell/k=a-ia/s$
are spread over an interval of length comparable to $k$
with steps of size $2a/s<1$. Thus even the integer parts
of these discrepancies take order $k$ distinct values.

## What it does not give

There is no effective last exception, no uniform estimate for
growing $T$ and no exclusion of arbitrary integer cycles.

**Coprimality matters even on primitive lists.** Take $n>1$
with $n\equiv1\bmod6$ tending to infinity. Use $(h,b)=(2,3)$
or $(3,5)$ and $m=(bn+1)/h$. Put $k=4n$, $\ell=4m$ and
$$
 A_i=\lfloor im/n\rfloor+[2n\le i<4n]\qquad(0\le i\le4n).
$$
The unmodified gap ending each block of $n$ dates is two.
The changes give a unique gap three and leave every gap
positive, so the list is primitive. Since $hm=bn+1$, the
unmodified list has one exceptional sum per block. Crossing
either end of the raised interval affects at most $h$ starts,
so $J\le4+2h$.

Write $X=2^m$, $Y=3^n$. The four blocks give
$$
 C=\left(\sum_{i=0}^{n-1}2^{\lfloor im/n\rfloor}3^{n-1-i}\right)
    (Y+X)(Y^2+2X^2),\qquad d=|X^4-Y^4|.
$$
Thus $X+Y$ divides $\gcd(d,C)$ and $q\le d^{3/4}$.
The first choice gives $D<0$ for large $n$, the second $D>0$.

## What was on file and what is new

[[theory/g0_cycles/L15013_sums_of_consecutive_gaps/_index|L15013(ii) bounds the log denominator for the rounded-down mean]]
by $k\log_2(3)/J$ less a displacement range and logarithmic
terms for $k<\ell<2k$. Its identity (i) identifies the same $Q$
there. Here the full log estimate at bounded $J$ allows arbitrary
$b$, arbitrary mean gap and no range condition. The proof uses a
signed sum of at most $2J$ terms directly.

[[theory/g0_cycles/L15356_gcd_at_fixed_residue_support/_index|L15356 bounds cancellation at fixed support in residue order]]
for $k<\ell<2k$ and $D>0$. Its support count is exactly $J$
for $h\ell\equiv1\bmod k$, $b=\lfloor h\ell/k\rfloor$.
Indeed, shifting by $h$ decreases the residue by one, with a
carry at zero. The depth at zero is zero, so the carry always
gives an exception. The other exceptions are exactly the
changes between adjacent entries.

For $k<\ell<2k$ compare
[[theory/g0_cycles/L15391_cycle_denominators_from_short_sums/_index|L15391(b) on the rank of a rational matrix]].
It covers the conclusion for $q$ on boundedly many periodic
pieces in that range with coprime totals and permits certain
growing periods. Here the lag hypothesis does not require a
partition and gives the additional estimate for $Q$.

To separate the tests, take primes $k\ge13$ and $\ell$ either
rounding of $k\log_2 3$. Take $m$ the largest odd integer
$\le k/4$ and put $r_i=(-i\ell\bmod k)$ in $[0,k)$. Set
$$
 A_i=\lceil i\ell/k\rceil+[r_i\in\{1,3,\ldots,m\}].
$$
The unmodified outgoing gap at every raised entry is two since
$r_i<\ell-k$, so the gaps stay positive and are at most three.
Here $E=0$. There are $m+1$ changes of depth in residue order.
Yet for $h\ell\equiv2\bmod k$, $b=\lfloor h\ell/k\rfloor$,
only $r_i=0,m+2$ give exceptions. The carry at one cancels
the drop in depth. Both $h$ and $k-h$ tend to infinity since
a bounded subsequence of either would force a rational limiting
slope. Also at least $(\ell-k)/2$ gaps exceed one, outside the
fixed number of cyclic maximal odd runs treated by
[[theory/g0_cycles/L14023_denominators_at_fixed_circuit_count/_index|L14023 for either sign]].

**The search behind "new".** The comparison on 2026-12-26 covered
the ledger and cycle claims for consecutive gap sums, residue
support, fixed circuits, sparse edits and denominator estimates
using Levin's theorem. It also covered the outside-place result
in the library. This comparison is limited to the named results.
No external literature search was made.

## Standing

Proved, tier 0, recorded by Plasma AI. The card author derived
the lag sum, the argument excluding a common factor by the
location of the cut, the periodic pieces consequence and the
examples. The argument on a translated torus adapts the method
of L15356. No independent verification record is filed.

**Dependency roles.**
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 gives two-sided separation of the two powers]]
in Section 5 for the denominator ratios.
[[../library/levin_2019_gcd_vojta_blowups/outside_s|Levin (2019), Theorem 3.2]]
bounds common valuations in Section 4 for the restricted
coprime pair over $\mathbb Q$ outside $\{\infty,2,3\}$.
The library records the printed statement and conventions
as checked and the published proof as unverified. Other
claim links give comparisons or the source of a method.

## How to verify

In the [[theory/g0_cycles/L15573_denominators_at_a_lag_with_few_exceptions/_proof|proof]],
check the exact sum before reducing modulo $d$, the rotation
in Section 2 and the exponent classes in Section 4. The
[[theory/g0_cycles/L15573_denominators_at_a_lag_with_few_exceptions/evidence/_index|finite checks]]
cover both signs and the scope examples. From the repository
root run

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L15573_denominators_at_a_lag_with_few_exceptions/evidence/main.py
~~~

## Roadmap

For [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|exclusion of extra positive integer cycles]],
the result requires the least exception count over all $h,b$
to diverge on any growing sequence of such cycles with coprime
totals. It gives no way to force a bounded count on these cycles.
