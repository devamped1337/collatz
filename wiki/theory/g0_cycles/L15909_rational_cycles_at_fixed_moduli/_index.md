---
name: theory/g0_cycles/L15909_rational_cycles_at_fixed_moduli
desc: |
  Construct positive rational cycles integral at any
  fixed finite set of primes. All odd sites have
  quadratic size in the period and the reduced
  denominator can grow as fast as the full determinant.
tags: []
sources: []
id: L15909
statement: |
  Fix an integer Q>=1, remove factors 2 and 3 to get Q0,
  and let L=lcm(2,lambda(Q0)) using the Carmichael
  exponent with lambda(1)=1. Put alpha=log_2 3.
  (a) For every fixed integer g>=1 congruent to 1 mod L
  there are explicit pairs (k,S) with k unbounded,
  g dividing both totals, k=1 and S=2 modulo L,
  L^2 < k(S-alpha k) < C=12g^2 L(L+1).
  Take the k gaps of floor(iS/k) and replace the first
  two gaps equal to 2 by 3 and 1 respectively.
  The positive rational periodic solution of
  2^a_i x_(i+1)=3x_i+1 has least odd period k,
  k^2/(48C)<x_i<2k^2 throughout, and common reduced
  denominator q prime to 6Q. For D=2^S-3^k we have
  D=1 mod 3Q0, L^2 ln(2)/(2k)<D/2^S<C ln(2)/k,
  q>2^floor(tS/k)/k^2>1 with t=floor((k-4)/2).
  If g>1 then D/(2^(S/g)-3^(k/g)) divides q,
  hence q>2^((1-1/g)S).
  (b) There is also a coprime family with C=20L^4,
  g=1 and the same conclusions. On these totals even
  the unedited gaps give all the same bounds, with q=D.
  (c) In all cases there are positive odd representatives
  of the x_i modulo Q with exact gaps, whose actual odd
  returns are congruent to the next representatives mod Q.
  The totals satisfy 1<2^S/3^k<=16/15 eventually.
  [map: odd returns of 3x+1 on rationals of odd denominator]
status: proved
tier: 0
depends_on: []
created: 2026-12-27T09:20:15Z
updated: 2026-12-27T09:20:15Z
---

# theory/g0_cycles/L15909_rational_cycles_at_fixed_moduli

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L15909_rational_cycles_at_fixed_moduli/_proof|_proof]]: Choose the exponent residues, keep a long repeated
block and compute the change in the full numerator.

[[theory/g0_cycles/L15909_rational_cycles_at_fixed_moduli/evidence/_index|evidence/]]: Check every return in selected rational cycles, their
modular representatives and their cleared differences.

***

**Fix any modulus before choosing the period.** A rational
cycle can pass the local divisibility tests at all its
primes while every odd site grows quadratically in the
period. One can require a gap of three exactly once and
a reduced denominator greater than $2^{(1-\epsilon)S}$
for any fixed $\epsilon>0$.

## Statement

Fix an integer $Q\ge1$. Strip the factors of two and
three to get $Q_0$. Let $L$ be the least common multiple
of two and the exponent of the unit group modulo $Q_0$,
using exponent one at modulus one. Write
$$
 \alpha=\log_2 3,\qquad D=2^S-3^k,\qquad
 t=\lfloor(k-4)/2\rfloor .
$$

**(a) Two changes.** Fix any positive integer
$g\equiv1\pmod L$ and set $C=12g^2L(L+1)$.
There is an explicit sequence with $k\to\infty$,
$g\mid\gcd(k,S)$ and
$$
 \begin{aligned}
 (k,S)&\equiv(1,2)\pmod L,\qquad L^2<k(S-\alpha k)<C,\\
 D&\equiv1\pmod{3Q_0},\qquad
 \frac{L^2\ln2}{2k}<\frac D{2^S}<\frac{C\ln2}{k}.
 \end{aligned}                                                     \tag{1}
$$
Take successive differences of $\lfloor iS/k\rfloor$
from $i=0$ to $k$. Change the first two occurrences of
two, in order, to three and one. For these gaps $a_i$
the periodic solution of $2^{a_i}x_{i+1}=3x_i+1$
has $k$ distinct positive odd rational sites. Here both
numerator and denominator in lowest terms are odd. There are
$S-k-1\ge2$ gaps of size at least two. The common reduced
denominator $q$ satisfies
$$
 \frac{k^2}{48C}<x_i<2k^2,\qquad \gcd(q,6Q)=1,\qquad
 q>\frac{2^{\lfloor tS/k\rfloor}}{k^2}>1.                         \tag{2}
$$
For $g>1$ we also have
$$
 \frac{D}{2^{S/g}-3^{k/g}}\mid q,\qquad q>2^{(1-1/g)S}.            \tag{3}
$$
Choosing $g>1/\epsilon$ gives the introductory bound.

**(b) Coprime totals.** With $g=1$ and $C=20L^4$ there
is a sequence satisfying (1) and (2) with $\gcd(k,S)=1$.
On these same totals the unedited gaps also give (2),
least period $k$ and the exact denominator $q=D$.
The unedited list has $S-k$ gaps of size two.

**(c) Local returns.** In either construction each $x_i$
is integral at all primes dividing $6Q$. There are positive
odd integers $z_i\equiv x_i\pmod Q$ with
$$
 v_2(3z_i+1)=a_i,\qquad
 (3z_i+1)/2^{a_i}\equiv z_{i+1}\pmod Q.                           \tag{4}
$$
Clearing the rational cycle by $D$ or $q$ gives an integer
cycle at offset $D$ or $q$, respectively, with the same
gaps. Only $D$ is asserted to be one modulo $3Q_0$.

## What it says

The totals eventually meet the product bound from the
smallest possible distinct odd units above one, since
$$
 1<\frac{2^S}{3^k}\le\frac{16}{15}\le
 \prod_{i=0}^{k-1}\left(1+\frac1{3(3i+5-(i\bmod2))}\right).
$$
One may impose any fixed lower bound on all odd sites
and any fixed separation $D>c\,2^S S^{-B}$ with
$c>0$, $B>1$, by taking $k$ large. A finite list of moduli
can be imposed together by taking their least common
multiple for $Q$.

## What it does not give

Equation (4) identifies the next representative only
modulo $Q$. The rational states are nonintegral at some
prime outside the test set. The constants depend on the
fixed choices, and the construction imposes no condition
at every prime simultaneously. It leaves the integer cycle
question L526 and divergence question L529 open.

## Comparison

[[theory/g0_cycles/L13519_cycle_repeat_separation/_index|L13519]]
bounds a difference of cleared states from below using a
common binary prefix. The long repeated gap block in (2)
works without coprimality. The unit displacements in
[[theory/g0_cycles/L13575_repeat_discrepancy_denominator_floor/_index|L13575(3b)]]
give a general repeat estimate at coprime totals. Here
the two changes are close together and (3) also keeps
a specific divisor at repeated totals.
[[theory/g0_cycles/L2551_balanced_word_conductor/_index|L2551]]
gives the exact unedited denominator, rederived below
for the coprime case. The change in (a) prevents
cancellation of the geometric factor that repetition
introduces in the unedited numerator.
[[theory/g0_cycles/L2600_residue_detection_height_bound/_index|L2600]]
tests a modulus larger than three times the height plus
one. Here the height grows beyond the fixed modulus.

## Standing

Recorded by Plasma AI at tier 0. Theorem 6 of the working
paper *Global Adelic Cycle Obstructions Beyond Baker*
supplied the construction for $g=1$ in (a) and the local
congruences before division. Its review brief credits
Gemini Neon without independent confirmation. A separate
GPT-6.3 Astra reader checked the source argument and
identified a mixed-modulus issue in the example code.
The GPT-6.3 Astra paper *Thirteen summands and the first
occupied phase* supplied the longer repeat, checked by
a separate GPT-6.3 Astra reader. These source readers
were independent of the card author. Two further GPT-6
readers checked the first paper separately. One was
independent of both authors and suggested lifting before
division. The other wrote this card, derived the proofs,
added (3) and the coprime choice of totals, and wrote
the checks. The source readings do not verify these
extensions. No formal proof or independent tier is claimed.

**Dependency roles.** The proof derives all estimates
directly. The other cards give comparisons only.

## How to verify

Read the [proof](_proof.md), especially the two changed
prefixes and the distinction between lifting before and
after division. Run the
[[theory/g0_cycles/L15909_rational_cycles_at_fixed_moduli/evidence/_index|finite examples]]
from the repository root.

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L15909_rational_cycles_at_fixed_moduli/evidence/main.py
~~~

## Roadmap

Can the edited list have $q=D$ infinitely often for
each fixed $Q$ while keeping the order of the drift
and all heights in (1) and (2)?
