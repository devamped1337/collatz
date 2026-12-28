---
name: theory/models_computation/tao_power_rate/L15569_prime_directions_through_first_descent
desc: |
  On most initial descents the odd sites are multiplicatively
  independent modulo small primes and all powers. More generally
  a growing family of affine expressions has one independent
  direction per distinct formal root, with a quantitative bound
  on cancellation in all products.
tags: []
sources: []
id: L15569
statement: |
  Use T(2x)=x, T(2x+1)=3x+2 on positive integers.
  Write x_i=T^i x and F_i(Z) for its rational affine
  prefix branch on the actual parity word. Use binary logs.
  Fix 0<epsilon<1. For 4<=R<=sqrt(X) let
   A(u)=floor(2^(-16) sqrt(epsilon log u log log u)), H=2^A(R).
  For sufficiently large R, outside
   O(X exp(-c sqrt(log R log log R)))
  starts 1<=x<=X, with c>0 depending on epsilon, first entry below R
  occurs by 16 log X and the following holds through that
  date inclusive. Use all positive values a x_i+b with
  integral 1<=a<=H, |b|<=H. Put two in the same class if
  a F_i+b are proportional in Q[Z].
  Each value has a prime p>H^256 dividing it exactly once
  and dividing no value of a different class at that or
  any later date. If R>=X^(1/4), the exclusion also covers
  all earlier dates. Taking one representative per class
  in date order, there are distinct such primes for which
  the matrix of valuations has diagonal ones and zeros
  above the diagonal. In particular the classes are freely
  independent modulo positive rationals supported on primes
  <=H. Modulo that subgroup and d-th powers for any d>=2,
  a product with arbitrary integral exponents is trivial
  iff the sum of exponents in each class is 0 mod d. With
  the small primes alone use equality of these sums to zero.
  All odd sites are in different classes for a=1,b=0.
  The marks x_i+(x_i mod 2) have one class per maximal
  constant parity block.
  For one representative M_j per class and any integer e_j
  put Z=product M_j^e_j. With ||k||_d the distance to dZ
  for integer d>=2, or |k| for d=infinity, and
  L=sum_j ||e_j||_d log M_j, one has
   (1-epsilon)L<=sum_(p>H prime) ||v_p(Z)||_d log p<=L.
  Each of the following three lists separately has the same
  independence modulo small primes and powers, over all
  dates through entry. Take (x_i+1)/x_i, or x_i(x_i+1),
  or all 2x_i+b for all odd b of magnitude at most H.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L15327]
created: 2026-12-26T19:01:37Z
updated: 2026-12-26T19:03:16Z
---

# theory/models_computation/tao_power_rate/L15569_prime_directions_through_first_descent

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15569_prime_directions_through_first_descent/_proof|_proof]]: Transfer estimates at strict records to whole paths.
Count large primes shared with a later site by combining
the affine intercept with a bound on each possible input
interval. Order the resulting prime directions by date.

[[theory/models_computation/tao_power_rate/L15569_prime_directions_through_first_descent/evidence/_index|evidence/]]: Check the signed affine determinants, valuation matrices,
product bounds and three examples with small prime cutoffs.

***

**On most initial descents, all the odd sites are
multiplicatively independent, even modulo small primes
and arbitrary powers. This holds for a growing family
of affine expressions after identifying proportional
branches.**

## Statement

Use the positive shortcut $T(2x)=x$, $T(2x+1)=3x+2$.
Write $x_i=T^i x$ and let $F_i(Z)$ be its rational
affine prefix branch, obtained by fixing the actual
parity word before date $i$ and replacing $x$ by $Z$.
Use binary logs, fix $0<\epsilon<1$ and put
$$
 A(u)=\left\lfloor 2^{-16}\sqrt{\epsilon\log u\log\log u}\right\rfloor,
 \qquad H=2^{A(R)},\qquad \tau=\inf\{i\ge0:x_i<R\}.
$$

Let $R\le\sqrt X$ be sufficiently large. Outside
$$
               O\big(X\exp(-c\sqrt{\log R\log\log R})\big)
$$
starts $1\le x\le X$, with $c>0$ depending only on $\epsilon$, we have
$\tau\le16\log X$ and the following simultaneous statements.
Use all the values
$$
     ax_i+b,\qquad 0\le i\le\tau,\quad
     1\le a\le H,\quad |b|\le H,\qquad a,b\in\mathbb Z.
$$
These values are positive. Two belong to the same class
if their formal functions $aF_i+b$ are proportional over
$\mathbb Q$.

* Each value has a prime divisor $p>H^{256}$ of valuation
  one, absent from every different class at that date and
  at all later dates in the range. If $R\ge X^{1/4}$ it
  can be chosen absent from those classes at earlier dates
  as well.
* Choose one representative per class in date order.
  The corresponding primes are distinct and the matrix
  of valuations, with prime rows and representative
  columns, has diagonal ones and zeros above the diagonal.
* Let $S$ be the group of positive rationals supported on
  primes at most $H$. A product of arbitrary integer powers
  of the values belongs to $S$ exactly when the sum of the
  exponents in each class is zero. For any $d\ge2$ the
  same holds modulo $d$, with $S$ replaced by
  $S(\mathbb Q_{>0})^d$ and zero sums required modulo $d$.
* Distinct odd sites are in different classes for
  $a=1,b=0$. For the marks $x_i+(x_i\bmod2)$ the classes
  are exactly the maximal parity blocks.

For any one representative $M_j$ per class, any integers
$e_j$ and $Z=\prod_j M_j^{e_j}$, put $\|k\|_d$ equal to
the distance from $k$ to $d\mathbb Z$ for $d\ge2$, with
$\|k\|_\infty=|k|$. Simultaneously for all these choices
and $d$,
$$
 \begin{aligned}
 (1-\epsilon)\sum_j\|e_j\|_d\log M_j
      &\le \sum_{p>H}\|v_p(Z)\|_d\log p\\
      &\le \sum_j\|e_j\|_d\log M_j .                            \tag{1}
 \end{aligned}
$$
Here $p$ ranges over primes.

Each of the following lists separately is independent
modulo $S$, and modulo $S$ and $d$-th powers for every
$d\ge2$ in the sense above. Take all dates through entry.

* The ratios $(x_i+1)/x_i$.
* The products $x_i(x_i+1)$.
* The values $2x_i+b$ indexed by all pairs $(i,b)$ with
  odd $b$ and $|b|\le H$.

## What it says

The threshold $R$ can grow arbitrarily slowly with $X$.
For any selection of $m$ odd sites on a good path the
products of $k$ of them, allowing repetitions, have exactly
$\binom{m+k-1}{k}$ distinct values, for every $k\ge1$ at
once. The ordered ratios of different odd sites have
exactly $m(m-1)$ distinct values. Taking powers does not
require a bound on degree.

For the parity-block marks the valuation matrix separates
all the blocks simultaneously, even after ignoring primes
at most $H$. For the marks $x_i+1$ there is one class
at the initial date and one new class after every even
departure. The prime divisors can therefore be used to
remove these latter groups in chronological order at every
cut.

## What it does not give

The argument works through a first descent. It gives no
infinite series of cuts at a fixed start and does not rule
out even one exceptional positive orbit. The constants in
the height and the exceptional count are small. For general
thresholds a prime chosen at a late date can divide an
earlier value.

## What was on file and what is new

A register search for private primes, independence of
block characters, peeling, and polynomial tests gives
[[theory/g1_tower/L3729_private_prime_word_realizers/_index|L3729]], [[theory/g1_tower/L3726_independent_block_character_norms/_index|L3726]], [[theory/g1_tower/L11123_private_head_floor/_index|L11123]], [[theory/g1_tower/L12487_private_prime_peeling/_index|L12487]] and [[theory/g2_divergence/div/L15315_polynomial_tests_at_separated_sites/_index|L15315]].
The first constructs some integer realizations of a fixed
word. The next three give consequences of independent
directions or of a sequence of private prime deletions.
Here all the needed directions occur on the actual
initial descents of almost all positive starts. The
polynomial tests in [[theory/g2_divergence/div/L15315_polynomial_tests_at_separated_sites/_index|L15315]] and [[theory/models_computation/tao_power_rate/L15567_polynomial_identities_through_first_descent/_index|L15567]] have bounded
degree. We use the restriction to products to allow all
degrees and all dates at once. With $d=2$ in (1),
the squarefree kernel of any product of distinct
representatives is at least the product to power
$1-\epsilon$, even after ignoring small primes.

## Standing

Proved at tier 0. No independent verification is filed.

The author and contributing researchers used GPT-6.3 Astra. The
statement and proof arose in their joint work. A separate reader
using the same model examined the prime divisor count, the
ordering of representatives and the cancellation bound
independently of the author and the writers of that argument.
The author derived the proof in full. No step rests solely on a
reading report.

**Dependency roles.** The upper bound for strict visits in
[[theory/models_computation/tao_power_rate/L15327_strict_first_visits_for_every_offset/_index|L15327]](b), equation (6.1) of its proof at offset one,
transfers bad record counts to starting integers. The
shifted-prime theorem in another part of that card is
unused. All other estimates are derived in the
[proof](_proof.md).

## How to verify

Check the relative multiplier bound across several
records, the count of repeated primes without listing
words, and the order of the triangular matrix in the
[proof](_proof.md). From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15569_prime_directions_through_first_descent/evidence/main.py
```

The [evidence page](evidence/_index.md) describes the
finite checks.

## Roadmap

No mathematical obligation remains for this statement.
