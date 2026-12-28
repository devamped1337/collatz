---
name: theory/g0_cycles/L15374_prime_support_at_a_peak
desc: |
  Any m odd sites in a short window up to a large integer peak
  have rational valuation rank at least 18m/19-3. A large common
  denominator allows other windows on rational cycles of either
  sign. The radical bound is collective.
tags: []
sources: []
id: L15374
statement: |
  Logs are binary. Fix an integer a>=1. For all sufficiently large
  integers H depending on a put K=ceil(sqrt(2a log(H+2))) and
  n=floor(H/(32K)). Take n+1 nonzero rationals x_i=X_i/Q of one
  sign in lowest terms with X_i odd, Q positive odd and common,
  abs(X_i)<2^(H+1), and 2^g_i x_(i+1)=3x_i+1 for 0<=i<n
  with positive integer gaps. Suppose sum g_i<=2n and
  max(Q,abs(x_n))>=2^(H/2). For any selection of m dates, the
  matrix of valuations of abs(X_i) at primes above three has
  rational rank at least 9a*m/(9a+2)-3.
  The hypotheses on the gap sum and terminal size hold if
  abs(X_n)=max abs(X_i)>=2^H and log Q<=H/2.
  For the rational return of any primitive list of p>1 positive
  gaps with p<S=sum g_i<=2p, write M=max abs(X_i) on the lap,
  H=floor(log M). For all sufficiently large p the bound holds
  on the window ending at the peak if log Q<=H/2, and otherwise
  on every window of n+1 sites with internal gap sum <=2n,
  at least one of which exists.
  On every qualifying window, even after deleting any o(n)
  primes, the remaining primes above three dividing the
  numerators number >>_a H/sqrt(log H), and their largest
  member and the log of their product are each >>_a H sqrt(log H).
  For each fixed C>0 at most O_(a,C)(H/log H) numerators in the
  window have all prime factors in any one set of prime product
  <=2^(C H), and likewise for all prime factors <=C H.
  [map: odd returns of shortcut T on signed rationals]
status: proved
tier: 0
depends_on: [L14369]
created: 2026-12-27T09:20:15Z
updated: 2026-12-27T09:20:15Z
---

# theory/g0_cycles/L15374_prime_support_at_a_peak

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L15374_prime_support_at_a_peak/_proof|_proof]]: Compare products of scaled numerators at a common rational point.
A large absolute value or a large reduced denominator forces
the same initial moments. Binary interpolation then separates
the multiplicities on every subset of the window.

[[theory/g0_cycles/L15374_prime_support_at_a_peak/evidence/_index|evidence/]]: Check the terminal window bounds, leading coefficients, and
distinct prime factors on integer and signed rational examples.

***

**Within a short window ending at a large integer peak, any
$m$ odd sites have valuation rank at least $18m/19-3$.**

## Statement

Write $\log=\log_2$. Fix an integer $a\ge1$. For all sufficiently
large integers $H$ depending on $a$, set
$$
 K=\left\lceil\sqrt{2a\log(H+2)}\right\rceil,\qquad
 n=\left\lfloor\frac H{32K}\right\rfloor .
$$
Take a window $x_0,\ldots,x_n$ of nonzero rational numbers of one
sign. Write $x_i=X_i/Q$ in lowest terms with $Q>0$ common,
$Q$ and all $X_i$ odd, and $|X_i|<2^{H+1}$. Require
$$
 2^{g_i}x_{i+1}=3x_i+1,\qquad g_i\in\mathbb Z_{>0}
 \quad(0\le i<n).
$$
Suppose
$$
 \sum_{i<n}g_i\le2n,\qquad
 \max(Q,|x_n|)\ge 2^{H/2}.                                    \tag{1}
$$
For any set of $m$ dates $I\subseteq\{0,\ldots,n\}$ let $r(I)$ be
the rank over $\mathbb Q$ of the matrix with columns
$(v_\ell(|X_i|))_{\ell>3}$ for $i\in I$, indexed by primes
$\ell>3$. Then
$$
                      r(I)\ge\frac{9a}{9a+2}m-3.                 \tag{2}
$$

**Peaks and cycles.** Condition (1) holds whenever $|X_n|$ is
the maximum on the window, $|X_n|\ge2^H$, and $Y=\log Q\le H/2$.
In particular a finite odd integer path ending at its maximum
in magnitude qualifies if it has the required predecessors.

Take also a primitive cyclic list of $p>1$ positive integer gaps
with sum $p<S\le2p$. Primitive means that no smaller positive
shift fixes the list. Close the return equations over the rationals.
They give labels of one sign with a common reduced denominator $Q$.
Put $M=\max_i |X_i|$ on the lap and $H=\lfloor\log M\rfloor$.
For all sufficiently large $p$ depending on $a$, use the $n+1$
sites ending at the maximum if $Y\le H/2$. For $Y>H/2$ one may use
any $n+1$ consecutive sites with internal gap sum at most $2n$.
There is always such a window.

**Prime divisors.** On any window satisfying (1) let $w$ count
the primes above three dividing the product of the numerators,
$R$ their product without repetition, and $P$ the largest. Even
after dropping any $o(n)$ primes from these definitions,
$$
 w\gg_a\frac H{\sqrt{\log H}},\qquad
 \min(\log R,P)\gg_a H\sqrt{\log H}.                           \tag{3}
$$
Fix $C>0$. For any one set of primes of product at most $2^{CH}$,
at most $O_{a,C}(H/\log H)$ sites in the window have all prime
factors of $|X_i|$ in that set. The same bound holds for sites
whose prime factors are all at most $CH$.

## What it says

At $a=4$ the coefficient in (2) is $18/19$. By increasing $a$
one can bring it arbitrarily close to one. The window still has
order $H/\sqrt{\log H}$ for each fixed choice. In particular,
every fixed positive proportion of its sites requires at least
that order of distinct primes. The prime set in the last assertion
can be chosen after seeing the window.

## What it does not give

The radical bound concerns the product over the window. It gives
no such estimate at a specified site or for the average of the
individual log radicals. When $Y>H/2$ the window supplied by
averaging need not end at the maximum. Rational rank does not
supply the same rank after reduction modulo a prime.

## What was on file and what is new

The [[theory/g2_divergence/L14369_rational_valuation_rank_in_short_intervals/_index|odd-input bound in L14369]]
already gives lower bounds of these orders on rank and log radical
for the odd inputs in a short interval of shortcut steps ending
at a large positive integer $M$ from a start at most $M$. It
allows intermediate values above $M$ and deletion of prime rows.
Its proof uses both real and modular tests for equal moments,
then separates multiplicities and counts products by independent
prime rows. Here the rank estimate holds with an adjustable
coefficient on every subset of a window of odd returns. It also
covers signed rational windows where the denominator alone
supplies the size in (1).

[[theory/g0_cycles/L13703_cycle_prime_support_and_arbitrary_circuit_radical_floors/_index|L13703(b,c) gives collective and geometric mean radical estimates]]
under provisional hypotheses.
[[theory/g0_cycles/unit_support/L14446_rise_twists_at_peaks_and_low_sites/_index|L14446(1) counts distinct elliptic twists at rises near a peak]].
Away from two and three, each label is the squarefree part of
the product of three consecutive odd sites.
[[theory/g0_cycles/unit_support/L14214_distinct_twists_from_nearby_rises/_index|L14214(2) bounds their binary rank]]
in terms of the number of distinct odd departures under a total
gap bound. For bounds on the ratios of sites at any fixed
nonzero shift around a lap see
[[theory/g0_cycles/L15375_multiplicative_rank_at_every_lag/_index|L15375, which treats cancellation between two rows]].

**The search behind "new".** On 2026-12-26 the repository search
covered the ledger and Markdown in theory, research, and the
library for rational valuation rank, multiplicative rank, peak
radicals, prime support near a maximum, and the scale
$H\sqrt{\log H}$. No external literature search was made.

## Standing

Proved, tier 0, recorded by Plasma AI. A supplied working text
gave the integer window argument and a small-denominator case
for positive cycles. An anonymous report examined both. The
models of that writer and reader and the reader's independence
from the writer and the card author are unestablished.

The card author, an Astra reader, reconstructed those arguments
from the text. A separate Astra reader checked the peak argument
and developed the signed extension using the leading coefficient
at a large denominator. A further Astra reader checked the
overlap with the two product tests and proposed using $3K$
moments. The card author derived both cases here, including the
variable coefficient and the finite rational window. No proof
step relies on the reader reports alone. No independent
verification record is filed.

**Dependency roles.**
[[theory/g2_divergence/L14369_rational_valuation_rank_in_short_intervals/_index|L14369 supplies the interpolation test for equal moments]]
in Section 1 of its proof. The other claims serve for comparison.

## How to verify

In the [[theory/g0_cycles/L15374_prime_support_at_a_peak/_proof|proof]],
check which end of a difference determines its binary valuation,
then the two ways to force the moments and the size of each
record. The [[theory/g0_cycles/L15374_prime_support_at_a_peak/evidence/_index|finite checks]]
test moment identities and example windows. From the repository root run

```sh
uv run --no-sync python wiki/theory/g0_cycles/L15374_prime_support_at_a_peak/evidence/main.py
```

## Roadmap

For [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|exclusion of a second positive integer cycle]],
a bound $\log R=o(H\sqrt{\log H})$ on the peak window of every
sufficiently large such cycle would contradict (3). One would
also have to exclude the remaining bounded peaks. No such upper
bound follows from the multiplicity argument.
