---
name: theory/g0_cycles/L16169_cancellation_on_ceiling_words
desc: |
  Moving selected odd dates one step gives primitive words on
  the period ceiling. An exact formula allows the reduced
  denominator to lose almost all its bits. These positive
  rational returns have denominator greater than one.
tags: []
sources: []
id: L16169
statement: |
  Use T(x)=x/2 for even x, (3x+1)/2 for odd x, parity by numerator
  on rationals with odd denominator. Put lg=log_2 and theta=lg 3.
  Take k>=2 pairwise coprime integers 2<=a_0<...<a_(k-1),
  d=product a_i, and coprime positive integers P,U with k<P/2,
  U<2P and 0<U-P theta<1/d. Put p=dP, S=dU. For 0<=h<d,
  0<=j<P take odd dates A_(hP+j)=hU+floor(Uj/P), adding one
  if i=P-1-(Uj mod P)<k and a_i divides h. For 0<=l<p set
  E_l=P A_l-Ul, B=sum_l Z^(E_l-min E), N=sum_l 2^A_l 3^(p-1-l).
  (a) The word is primitive, S=ceil(p theta), and removing all
  cyclotomic factors from B leaves R=d+(Z-1)sum_(i<k)(d/a_i) Z^i
  of degree k. The width max E-min E is P-1+k. The number of
  d-th roots z with sum_(l:E_l=E) z^floor(l/P) nonzero for some E
  is Lambda=1+sum_(i<k)(a_i-1).
  (b) Put X=2^U,Y=3^P,M=X-Y,D=X^d-Y^d,
  V=product_(i<k) ((X^a_i-Y^a_i)/M), Z_*=D/(M V), and
  g=gcd(M,R(2^u 3^v)) for integers uP+vU=1, using modular
  inverses. Then Z_* is integral, gcd(D,N)=Z_* g, and N/D gives
  a positive rational return of least period S with reduced
  denominator Q=M V/g>1 and ratio of greatest to least odd
  label below 2^(5/2). As P grows, lg Q=theta P Lambda+O(sqrt(P) lg p)
  and lg D=theta p+O(1+lg P).
  (c) There are such families with p tending to infinity,
  (max E-min E)/P tending to one and lg D=(theta+o(1))p, with
  k=p^o(1), lg Q=p^(1/2+o(1)), and separately with k=2,
  lg Q=p^(3/4+o(1)). [map: rational shortcut T]
status: proved
tier: 0
depends_on: [L16167]
created: 2026-12-27T10:48:11Z
updated: 2026-12-27T10:55:41Z
---

# theory/g0_cycles/L16169_cancellation_on_ceiling_words

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L16169_cancellation_on_ceiling_words/_proof|_proof]]: Separate identical polynomial cancellation from numerical
divisibility. Move coprime sets of dates in balanced blocks
to compute the exact reduced denominator.

[[theory/g0_cycles/L16169_cancellation_on_ceiling_words/evidence/_index|evidence/]]: Check order-six cancellation, reversal, and primitive
ceiling words with composite block counts. Compare the
exact numerator and denominator with the factor formulas
and follow the reduced rational labels.

***

**A primitive word on the ceiling can lose almost all the
denominator bits even with residual degree two and a bounded
ratio of odd labels.**

## Statement

Let $T$ halve even $x$ and take odd $x$ to $(3x+1)/2$.
On a rational with odd denominator use the parity of its
reduced numerator. Put $\theta=\log_2 3$.

Choose $k\ge2$ pairwise coprime integers
$2\le a_0<\cdots<a_{k-1}$ and put $d=\prod_{i<k}a_i$.
Choose coprime positive integers $P,U$ satisfying
$$
 k<P/2,\quad U<2P,\quad 0<U-P\theta<1/d.
$$
Put $p=dP$ and $S=dU$. For $0\le h<d$ and $0\le j<P$
start with odd dates $A_{hP+j}=hU+\lfloor Uj/P\rfloor$.
If $i=P-1-(Uj\bmod P)<k$ and $a_i\mid h$, add one to
that date. All other dates in $[0,S)$ are even.
For $0\le l<p$ put
$$
 E_l=P A_l-Ul,\quad B(Z)=\sum_l Z^{E_l-\min E},\quad
 N=\sum_l2^{A_l}3^{p-1-l}.
$$

**(a) Period and factors.** The word is primitive and
$S=\lceil p\theta\rceil$. Its width $W=\max E-\min E$
is $P-1+k$. Removing every cyclotomic factor from $B$
with multiplicity leaves
$$
 R(Z)=d+(Z-1)\sum_{i<k}(d/a_i) Z^i,\qquad \deg R=k.
$$
The number of $d$-th roots $z$ such that
$\sum_{l:E_l=E}z^{\lfloor l/P\rfloor}\ne0$ for some $E$
is $\Lambda=1+\sum_{i<k}(a_i-1)$.

**(b) Exact denominator.** Set
$$
 X=2^U,\quad Y=3^P,\quad M=X-Y,\quad D=X^d-Y^d,\quad
 V=\prod_{i<k}\frac{X^{a_i}-Y^{a_i}}M,\quad Z_*=\frac D{MV}.
$$
For integers $uP+vU=1$ take $g=\gcd(M,R(2^u3^v))$ using
inverses modulo $M$, with $g=1$ if $M=1$. Then $Z_*$ is
integral and $\gcd(D,N)=Z_*g$. Starting at $N/D$ realizes
the word on a positive rational orbit of least period $S$.
Its reduced denominator is $Q=MV/g>1$, and its largest odd
label divided by its smallest is below $2^{5/2}$. As $P$
tends to infinity,
$$
 \log_2 Q=\theta P\Lambda+O(\sqrt P\log_2 p),\qquad
 \log_2 D=\theta p+O(1+\log_2 P).
$$

**(c) Families.** There are choices with $p\to\infty$,
$W/P\to1$, and $\log_2 D=(\theta+o(1))p$ in both regimes
$$
 \begin{aligned}
 k&=p^{o(1)},& \log_2 Q&=p^{1/2+o(1)},\\
 k&=2,& \log_2 Q&=p^{3/4+o(1)}.
 \end{aligned}
$$

## What it says

The move schedule enforces different periods at different
ranks. The resulting word has the full period, but only the
phases belonging to those individual periods survive. The
mixed factors cancel from the numerator even when some
integer factors share primes. The proof cancels $Z_*$ before
taking the remaining greatest common divisor.

## What it does not give

These examples do not realize a second positive integer cycle.
An identically vanishing coefficient polynomial at a phase
suffices for the corresponding divisibility. Numerical
divisibility alone does not establish such vanishing.
The range estimate in (b) applies to the specified construction.

## What was on file and what is new

The register includes
[[theory/g0_cycles/L12352_primitive_sparse_binary_sources/_index|L12352 on primitive words from two fixed blocks]]
and
[[theory/g0_cycles/L12355_primitive_binary_zero_norm/_index|L12355 on vanishing norms for such words]].
The present construction varies $U/P$ to stay on the ceiling
while $d$ grows. It gives an exact denominator and a prescribed
residual degree.

## Standing

Proved, tier 0. The statement and proof come from working
notes on phase cancellation and moved odd dates. A separate
GPT-6.3 Astra reader examined the source independently of its
writer and the card author. The card author derived the rank
construction, factorization, exact cancellation including
shared primes, and both families at the cited bounds.
The numerical examples were read for illustration only.
No independent verification record or formal proof is filed.

**Dependency roles.**
[[theory/g0_cycles/L16167_radial_gap_polynomial/_index|L16167 supplies the evaluation and resultant estimates]]
for (b). Its proof also gives the rational return and arc
identities and the power separation used for $\log_2 M$.
The integer-cycle restrictions in that claim are not assumed
for these words.

## How to verify

Check that moving a date never closes the next gap. In the
[proof](_proof.md), reduce $N/Z_*$ modulo each geometric
sum in $V$, then compare the exact formula to direct reduction
of $N/D$. From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L16169_cancellation_on_ceiling_words/evidence/main.py
~~~

The [finite checks](evidence/_index.md) include examples with
shared primes. The infinite families require the approximation
and growth arguments.

## Roadmap

A denominator estimate for general primitive words on the
ceiling must account for the loss at growing $d$. A bound
for the component $M$ alone cannot recover all the bits of $D$.
