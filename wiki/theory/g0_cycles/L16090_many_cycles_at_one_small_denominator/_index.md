---
name: theory/g0_cycles/L16090_many_cycles_at_one_small_denominator
desc: |
  At any fixed limiting odd density strictly between zero and one,
  many primitive cycles share one exact denominator. Its bit
  length grows as the square root of the period up to logarithms.
  A strip around their slope excludes shorter returns at that
  denominator. The same exponents give the primitive gcd moment rates.
tags: []
sources:
  - "C. M. Hong, Collatz Cycles Cancel at Random, Zenodo 25438736, Section 2, Separation of periods, Deleting a suffix, and The growth rate at a prescribed density (methods and comparison)"
  - "S. Sharma, A denominator-weighted thermodynamic formalism for the Collatz map, arXiv:2612.19161v1, Theorem 5.3 (comparison)"
id: L16090
statement: |
  On rationals of odd denominator let T halve x for even reduced
  numerator and take (3x+1)/2 for odd. For a departure word w
  of length n and weight k, 0<k<n, put p=k/n, D=2^n-3^k,
  N=sum over ones at positions i from zero of 2^i times 3 to
  the number of later ones, G=gcd(N,|D|), q=|D|/G. Use binary
  logs, xi=log_3 2, h binary entropy, lambda(p)=max(1,p log 3),
  H(p)=h(p)/lambda(p). Count cycles once up to rotation.
  (a) Fix 0<a<1. There are n tending to infinity, k=floor(an),
  an-k tending to zero, and prescribed b dividing |D| with
  log b comparable to sqrt(n log log n) (log n)^2, such that
  the count of cycles of least period n with k odds and exact
  reduced denominator b is b^(H(a)+o(1)). The same estimate holds
  allowing q dividing b. The cycles are positive for a<=xi
  and negative for a>xi. At a=xi there is also a negative
  sequence with k=ceil(an) and k-an tending to zero.
  On each sequence, for integers v>0 and 0<=u<=v, if b divides
  2^v-3^u and |u-pv|<=log(b)/10 then (v,u) is a positive
  integer multiple of (n,k).
  (b) Under the uniform law on all words in the row (n,k) or
  on the primitive ones (not proper powers), counting distinct
  rotations separately, for every positive d dividing |D|,
  Pr(d divides G) << n^(5/2) d^(-H(p)), with n^(3/2) in
  place of n^(5/2) if p<=1/2. Constants are absolute. For
  0<a<=1/2 and any odd positive integer B, the number of
  positive cycles over all periods with q dividing B and odd
  density at most a is at most 2^(1+3h(a)) B^h(a).
  (c) In the primitive law, for fixed 0<a<1 and s>0,
  limsup of (log E G^s)/n as n tends to infinity and p tends
  to a is max(0,s lambda(a)-h(a)). This rate is a limit along
  each sequence in (a), including either sign at xi.
  [map: rational shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g0_cycles/L16090_many_cycles_at_one_small_denominator

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L16090_many_cycles_at_one_small_denominator/_proof|_proof]]: Select a short prefix by reflecting its Bernoulli cost below
half density and by a centered count above half. Superpose
coprime periods, sieve one free block, and exclude shorter
returns by reducing exponents near the largest block period.

[[theory/g0_cycles/L16090_many_cycles_at_one_small_denominator/evidence/_index|evidence/]]: Test both signs, shared primes, exact denominators, and the
strip through one lap. Enumerate short mixed words to compare
the chosen prefixes and the marked primitive second moment.

***

**At every interior odd density the entropy exponent is attained
on a single exact denominator with sublinear bit length.**

## Statement

On rationals of odd denominator let $T(x)=x/2$ for even reduced
numerator and $T(x)=(3x+1)/2$ for odd. A departure word $w$
lists the successive parities, indexed from zero. Write $n$ for
its length, $0<k<n$ for its weight, and $p=k/n$. Put
$$
 D=2^n-3^k,\qquad N(w)=\sum_{i:w_i=1}2^i3^{\sum_{j>i}w_j},
 \qquad G=\gcd(N(w),|D|),\qquad q=|D|/G .
$$
The returning site $N(w)/D$ has reduced denominator $q$. Count
cycles up to rotation. A primitive word is one that is not a proper
power. With binary logs put
$$
 \xi=\log_3 2,\qquad h(p)=-p\log p-(1-p)\log(1-p),\qquad
 \lambda(p)=\max(1,p\log 3),\qquad H(p)=h(p)/\lambda(p).
$$

**(a) One prescribed denominator.** Fix $0<a<1$. There are
sequences with
$$
 n\to\infty,\qquad k=\lfloor an\rfloor,\qquad an-k\to0,\qquad
 b\mid |D|,\qquad \log b\asymp\sqrt{n\log\log n}\,(\log n)^2 .
$$
Among cycles of least period $n$ with $k$ odd departures, the
number with $q=b$ is $b^{H(a)+o(1)}$. The count with $q\mid b$
also has this form. The cycles are positive for $a\le\xi$ and
negative for $a>\xi$. At $a=\xi$ the same conclusions hold on
the negative side with $k=\lceil an\rceil$ and $k-an\to0$.

On each of these sequences, for integers $v>0$ and $0\le u\le v$,
$$
 b\mid 2^v-3^u,\qquad |u-pv|\le(\log b)/10
 \quad\Longrightarrow\quad (v,u)\in\mathbb Z_{>0}(n,k).
 \tag{1}
$$

**(b) Uniform upper bounds.** For the uniform distribution on all
words of length $n$ and weight $k$, or on just the primitive ones,
counting distinct rotations separately, every positive $d\mid |D|$
satisfies
$$
 \Pr(d\mid G)\ll
 \begin{cases}
 n^{3/2}d^{-H(p)}& p\le1/2,\\
 n^{5/2}d^{-H(p)}& p>1/2 .
 \end{cases}
$$
The constants are absolute. For $0<a\le1/2$ and any positive odd
integer $B$, over **all** periods the number of positive cycles
of odd density at most $a$ and $q\mid B$ is at most
$2^{1+3h(a)}B^{h(a)}$.

**(c) Primitive moments.** For fixed $0<a<1$ and $s>0$,
$$
 \limsup_{\substack{n\to\infty\\ k/n\to a}}
 \frac{\log\mathbb E_{\rm prim}G^s}{n}
 =\max(0,s\lambda(a)-h(a)).
$$
The right side is a limit along each sequence in (a), including
either sign at $\xi$.

## What it says

The denominator is fixed before choosing the words. It excludes
every shorter return with that denominator in the strip (1),
even when $n,k$ have a large common divisor. Meanwhile
$\log G=\lambda(a)n+o(n)$ on the exact examples. At $s>H(a)$
the gcd moments therefore grow exponentially along this sequence
even after proper powers have been removed.

## What it does not give

The examples require selected lengths and growing denominators.
They give no integer cycle criterion and no lower estimate at an
arbitrary prescribed length or denominator. The strip test uses
$b$ itself. It need not hold for its proper divisors. The sequences
in (a) need not be uniform as $a$ approaches either endpoint.

## What was on file and what is new

The [[research/models_computation/tao_power_rate/exact_cycle_denominators|two-period sieve]]
counts further cancellation with fixed auxiliary periods. The
[[research/models_computation/tao_power_rate/critical_cycle_counts|critical-weight construction]]
already attains the exponent at $\xi$ on either side, with smaller
logarithmic factors and additional control of the ratio of site
magnitudes. Part (a) combines exact multiplicity with the strip
test for every interior density. The
[[theory/g0_cycles/L15419_primitive_pressure_and_critical_selection/_index|slot exchanges of L15419]]
control factors of one negative denominator. The
[[theory/g0_cycles/L15513_balanced_edits_and_small_denominators/_index|balanced edits in L15513]]
control distance to a periodic word. Here many independent choices
remain at fixed denominator.

[[theory/g0_cycles/L15889_denominator_series_for_positive_cycles/_index|L15889]]
and [[theory/g0_cycles/L15503_total_period_at_high_odd_density/_index|L15503]]
give logarithmic savings for counts over all periods with fixed
cutoffs. Their lower examples use a common multiple of denominators
of exponential size in the displayed length. The bound in (b)
below half density gives up such savings to keep a constant
independent of the cutoff, including at half.

[Hong's census](https://doi.org/10.5281/zenodo.25438736)
in “Separation of periods” treats positive rows with a divisor
above $2^{(1/2+\tau)n}$ for fixed $\tau>0$, over a bounded
multiple of the period. Here $\log b=o(n)$ and (1) restricts
the slope instead. In “The growth rate at a prescribed density”
Hong gives the moment upper rate for primitive words with
$1/2\le p<\xi$.
[[theory/g0_cycles/L14456_critical_products_and_cancellation/_index|L14456(2)]]
gives equality in that range. For $p>\xi$,
[[theory/g0_cycles/L15418_cancellation_after_every_prefix_test/_index|L15418, equation (2)]]
records the corresponding divisibility estimate and relates it to
[Sharma's Theorem 5.3](https://arxiv.org/abs/2612.19161v1).
Here the low-density estimate uses a different cut and closes the
moment calculation across the whole range.

**Scope of comparison.** The comparisons cover the named corpus
pages and passages of the two cited papers. They make no claim
of outside priority.

## Standing

Author-recorded at tier 0. The card author (GPT-6) read the working
arguments for the construction, both signs, and the low-density
bounds and derived all three parts, including the prime sieve and
the uniform estimate through half density. Two other readers
examined the positive construction separately from its writer and
the card author. Their reports disclose prior work on related
questions and do not name the models. Those readings cover the
working argument only. No independent verification record is filed.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
This focused reading confers no tier.

**Dependency roles.** No other claim is assumed. The proof derives
the estimates from the pair and short-block methods in Hong's
Section 2, the deletion count, and the period construction.
The height estimate parallels
[[theory/g0_cycles/L15888_total_period_below_half_odd_density/_proof|Section 1 of L15888]]
with the past slope bounded by one half. The author consulted
Hong's source text and the text of Sharma's Theorem 5.3 for
attribution and comparison. Neither paper is a premise.

## How to verify

In the [[theory/g0_cycles/L16090_many_cycles_at_one_small_denominator/_proof|proof]],
check the last zero of the reflected sum and the first qualifying
split separately. Test the sieve at primes shared by the basic
difference and an auxiliary factor. Check (1) before counting
least periods. The
[[theory/g0_cycles/L16090_many_cycles_at_one_small_denominator/evidence/_index|finite checks]]
give the commands, joint denominator tests, and sample ranges.

## Roadmap

An estimate for prescribed lengths would have to address the
dependence of the construction on a product of coprime periods.
The moment upper bound alone gives no such examples.
