---
name: theory/g0_cycles/L15538_forced_cancellation_in_short_extensions
desc: |
  A single admissible path has arbitrarily late prefixes with
  exponentially many nearby rational cycle minima and no full
  denominator. The free length has order log log of the period.
  The path has irrational 2-adic address.
tags: []
sources: []
id: L15538
statement: |
  Use the shortcut map T, admissibility at a real x>0,
  theta=log_2 3, 0<epsilon<x and phase interval I of L15537.
  For every 0<lambda<1/theta, every finite admissible departure
  word, possibly empty, extends to a single infinite path with
  all prefixes admissible at x and irrational 2-adic address.
  At arbitrarily large prefix lengths k there are positive
  integers t with b=log_2((F_k(x)+1)/x), L=ceil(theta t+b),
  N=k+L, omega=L-theta t-b in I, b and L tending to infinity,
  L comparable to ln ln N and t/L tending to lambda.
  At each such row, with a_k ones in the prefix, the number
  of positive rational cycles of least period N and weight
  a_k+t whose minimum realizes that prefix and lies in
  (x-epsilon,x) is comparable to (1+b) binom(L,t)/L.
  None has reduced denominator Delta=2^N-3^(a_k+t). In fact
  for every length L suffix of weight t giving a returning
  start below x, the full carry has gcd greater than one with
  Delta. [map: shortcut T on odd-denominator rationals]
status: proved
tier: 0
depends_on: [L15537]
created: 2026-12-26T11:47:46Z
updated: 2026-12-26T11:47:46Z
---

# theory/g0_cycles/L15538_forced_cancellation_in_short_extensions

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L15538_forced_cancellation_in_short_extensions/_proof|_proof]]: Repeat two contracting words and choose the period to force
all small prime divisors into the return denominator. A short
integer obtained by evaluating at an auxiliary input forces
cancellation for each suffix.

[[theory/g0_cycles/L15538_forced_cancellation_in_short_extensions/evidence/_index|evidence/]]: At a finite repetition count every one of seven completions
cancels. A second family tests the same identity on mixed pairs
where some words retain full denominator.

***

**At free length of order $\ln\ln N$, cancellation can remove
every full denominator on infinitely many rows of one path.**

## Statement

Use the notation of [[theory/g0_cycles/L15537_cycle_minima_in_a_prescribed_prefix/_index|L15537]].
In a binary word $F_k$ applies the first $k$ prescribed
branches $u/2$ or $(3u+1)/2$, and $a_k$ counts its ones.
Admissibility at a real $x>0$ means $F_i(x)\ge x$ at every
prefix. Let $\theta=\log_2 3$, $0<\varepsilon<x$, and let
$I$ be a nonempty open interval with closure in
$$
 \{0<u<1:x(1-2^{-u})<\varepsilon/(3(3x+1))\}.
$$
Fix any $0<\lambda<1/\theta$.

Every finite admissible prefix, possibly empty, extends to
a **single** infinite admissible path whose 2-adic address
is irrational. Along a sequence of its prefix lengths $k$
tending to infinity there are positive integers $t$ such that
$$
 \begin{aligned}
 b&=\log_2((F_k(x)+1)/x),& L&=\lceil\theta t+b\rceil,\\
 N&=k+L,& \omega&=L-\theta t-b\in I,\\
 b&\to\infty,& L&\asymp\ln\ln N,\qquad t/L\to\lambda .
 \end{aligned}
$$
The number of positive rational cycles of least period $N$
and weight $a_k+t$ whose minimum realizes that prefix and
lies in $(x-\varepsilon,x)$ has order
$$
                  \frac{1+b}{L}\binom Lt .
$$
None has reduced denominator $\Delta=2^N-3^{a_k+t}$.
In fact, for every suffix of length $L$ and weight $t$
with returning point $r=C_N/\Delta<x$, where
$F_N(u)=(3^{a_k+t}u+C_N)/2^N$, we have
$\gcd(C_N,\Delta)>1$.

## What it says

The unrestricted count grows exponentially in $L$ since
$b/L\to1-\theta\lambda>0$ and $t/L$ stays away from zero
and one. For example the product formula gives
$\binom Lt\ge(L/t)^t$. The proposed full count at the same
scale would contain the strictly positive factor
$\varphi(\Delta)/\Delta$. Zero contradicts every positive
relative lower bound. For any prescribed lower bound
$0<\rho<1/\theta$ on $t/L$ one can take $\lambda>\rho$.

## What it does not give

The continuation can begin with arbitrarily many actual
steps of an integer that survived that long. Its infinite
address cannot be that integer. The construction does not
decide how short the suffix may be at an integer address or
give a sharp threshold for arbitrary admissible paths.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14497_zero_classes_for_cycle_divisors/_index|L14497]]
forces a common divisor for many negative rational cycles
by superposing periods. [[theory/g0_cycles/L14456_critical_products_and_cancellation/_index|L14456]]
constructs positive words with large cancellation and
controls moments. Here the prefix alone forces cancellation
for **every** suffix of the chosen weight returning below
the threshold. The prime can vary with the suffix.

**The search behind "new".** On 2026-12-26 the ledger,
theory, research, and library were searched for forced
cancellation, full denominators, fixed prefixes, rational
cycle minima, $2^N-3^K$, $\gcd(C_N,\Delta)$, and
$\varphi(\Delta)/\Delta$. There was no outside literature
search or priority claim.

## Standing

Proved at tier 0. An Astra working text gave the two
contracting words, factorial repetition, and obstruction
at $\lambda=1/(2\theta-1)$. A second Astra reader examined
the complete argument independently of its writer and the
card author. The Astra card author read the whole text and
derived the construction, varying the ratio of the two
length parameters and extending the address exclusion to
every fixed odd denominator. No independent verification
record is filed.

**Dependency roles.** [[theory/g0_cycles/L15537_cycle_minima_in_a_prescribed_prefix/_index|L15537 at tier 0]]
defines the comparisons and supplies the unrestricted count
at $\rho=\lambda/2$. The cancellation argument uses only
formal affine composition and integer arithmetic.

## How to verify

Check the choice of lengths before the factorial exponent
in the [[theory/g0_cycles/L15538_forced_cancellation_in_short_extensions/_proof|proof]].
The [[theory/g0_cycles/L15538_forced_cancellation_in_short_extensions/evidence/_index|finite checks]]
test the determinant identity and the distinction between
an ordinary repetition and one imposing the prime divisors.

## Roadmap

The obstruction concerns unrestricted admissible prefixes.
Any shorter-scale estimate at actual integer centers would
have to distinguish their continuing parity sequences.
