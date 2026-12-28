---
name: theory/g0_cycles/L16193_phase_edits_and_rational_counts
desc: |
  Positive rational ceiling cycles with polynomially bounded
  denominator require many edits from every mechanical word.
  Counting across denominators gives summable weights even
  at twice the binary entropy of the limiting odd frequency.
tags: []
sources: []
id: L16193
statement: |
  On positive rationals of odd denominator use 2Tx=3^w x+w with
  w the parity of the reduced numerator. Count least laps once up
  to rotation. Write q for the common reduced denominator, S for
  length, p for the number of ones, S=ma, p=mn, gcd(a,n)=1,
  lambda=log2(3), eta=S-p lambda. Require 0<eta<1.
  (a) For S tending to infinity with q<=S^B for fixed B>=0,
  compare the bit word with successive differences of floor(ip/S+u)
  or ceil(ip/S+u) for any real u. Let d be unit insertion, deletion
  and substitution distance and K_e the minimum number of cyclic
  adjacent swaps, allowing phase and rotations to be optimized.
  liminf d/sqrt(S)>=2/sqrt(lambda) and
  liminf K_e/S^(2/3)>=(3sqrt(3)/(2lambda))^(2/3).
  (b) Under the same growth assumptions with m=1, let d_t count
  differences from the cyclic shift by t with nt=1 mod a. Set
  c=4.47. Then d_t >> a^(1/(2(c+1))) sqrt(log2 a), and on
  upper principal or intermediate convergents a/n of lambda,
  d_t >> a^(1/(2c)) (log2 a)^((1-1/c)/2).
  (c) Without a growth or coprimality condition on S,p beyond the
  ceiling, fix 0<epsilon<1. Put k=1/lambda,
  h=-k log2 k-(1-k)log2(1-k), A=1+log2(1/epsilon).
  Over all laps with epsilon<=eta<1 and no restriction on q,
  sum q^(-2)<=2^40 epsilon^(-h) A^(-3/2),
  sum q^(-1-h)<=2^41 epsilon^(-h) A^(-3/2) and
  sum q^(-2h)<=2^37 epsilon^(-h) A^(-1/2).
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L16191]
created: 2026-12-27T11:51:49Z
updated: 2026-12-27T11:55:10Z
---

# theory/g0_cycles/L16193_phase_edits_and_rational_counts

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L16193_phase_edits_and_rational_counts/_proof|_proof]]: Height bounds constrain edit and exchange costs and phase variation.
Two endpoint estimates control the count across rational grids.

[[theory/g0_cycles/L16193_phase_edits_and_rational_counts/evidence/_index|evidence/]]: Test every reference phase on small words, scan eight pairs
of costs and compare prefixes across denominator classes.

***

**A polynomial bound on the reduced denominator forces many
edits from every mechanical word. For a fixed positive lower
bound on excess, one can also sum inverse powers of the
denominator over all rational ceiling cycles.**

## Statement

Use $2Tx=3^w x+w$ on positive rationals with odd denominator,
where $w$ is the parity of the reduced numerator. Count each
least lap once up to rotation. Write $q$ for the common reduced
denominator, $S$ for the length and $p$ for the number of ones.
Set
$$
 S=ma,\qquad p=mn,\qquad \gcd(a,n)=1,\qquad
 \lambda=\log_2 3,\qquad \eta=S-p\lambda.
$$
Require $0<\eta<1$ throughout.

**(a) Edits.** Let $S\to\infty$ with $q\le S^B$ for a fixed
$B\ge0$. Compare the parity word with the successive differences
of $\lfloor ip/S+u\rfloor$ or $\lceil ip/S+u\rceil$ for any real
$u$. Let $d$ be edit distance with unit cost per insertion,
deletion or substitution. Let $K_e$ be the minimum number of
cyclic adjacent swaps. Even allowing rotations and the phase to
minimize each cost separately,
$$
 \liminf\frac d{\sqrt S}\ge\frac2{\sqrt\lambda},\qquad
 \liminf\frac{K_e}{S^{2/3}}\ge
 \left(\frac{3\sqrt3}{2\lambda}\right)^{2/3}.
$$

**(b) Phase order.** Keep the growth assumptions in (a) and
require $m=1$. Take $nt\equiv1\pmod a$ and count
$d_t=\#\{0\le i<a:w_i\ne w_{i+t}\}$ with cyclic indices.
For $c=4.47$,
$$
 d_t\gg a^{1/(2(c+1))}\sqrt{\log_2 a}.
$$
If $a/n$ runs through upper principal or intermediate continued
fraction convergents to $\lambda$, then
$$
 d_t\gg a^{1/(2c)}(\log_2 a)^{(1-1/c)/2}.
$$

**(c) All denominators.** Drop both the bound on $q$ and the
restriction $m=1$. Fix $0<\epsilon<1$, and put
$$
 \kappa=1/\lambda,\qquad
 h=-\kappa\log_2\kappa-(1-\kappa)\log_2(1-\kappa),\qquad
 A=1+\log_2(1/\epsilon).
$$
Over all laps with $\epsilon\le\eta<1$,
$$
 \begin{aligned}
 \sum q^{-2}&\le2^{40}\epsilon^{-h}A^{-3/2},\\
 \sum q^{-1-h}&\le2^{41}\epsilon^{-h}A^{-3/2},\\
 \sum q^{-2h}&\le2^{37}\epsilon^{-h}A^{-1/2}.
 \end{aligned}
$$

## What it says

Low starting heights need shorter windows to distinguish sites.
Grouping matched runs by height and charging for the distance
to a minimum controls the two edit costs. For (c), comparing
cross products lets a single window distinguish fractions on
different reduced grids.

## What it does not give

A least lap can have $m>1$. The shift bounds in (b) do not cover
this case. Part (c) allows the excess cutoff to approach zero
only at the stated cost. It does not exclude further integer laps.

## What was on file and what is new

[[theory/g0_cycles/L15389_periodic_pieces_of_cycle_depths/_index|L15389]]
considers periodic pieces in odd residue order. Here the costs
compare the full shortcut word with a mechanical word of the same
totals. Phase order in (b) uses the inverse of the reduced odd
count. The logarithm exponent $4.47$ is sufficient here, while
[[theory/g0_cycles/L15739_denominators_at_small_total_excess/_index|L15739]]
gives a stronger effective $4.09$. The joint count in (c) keeps
the logarithmic saving when the weight exponent reaches $2h$.

## Standing

Proved, tier 0. The [proof](_proof.md) derives the alignment,
phase and joint counting bounds from the working notes on
mechanical words and rational laps. A GPT-6.3 Astra reader
independent of the source and card writers checked the source
arguments, including the walk estimates and finite algorithms,
taking numerical outputs and control data as inputs. No formal
verification is filed.

**Dependency roles.**
[[theory/g0_cycles/L16191_spread_from_eight_sums/_index|L16191]]
supplies the return formula, prefix congruence, height bound,
continued fraction facts and logarithm estimate.

## How to verify

Check both endpoints of matched windows in (12), the start at
minimum height in (14) and the strict cross product bound in
the proof of (15). From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L16193_phase_edits_and_rational_counts/evidence/main.py
~~~

The [finite checks](evidence/_index.md) cover reference phases,
pooled prefixes, cost examples and walk constants. Finite cost
thresholds are necessary conditions and do not produce laps.

## Roadmap

For a fixed reduced direction $a/n$ and multiplicities $m\ge M$
use $\epsilon=M(a-n\lambda)$ in (c) when it lies in $(0,1)$.
To exclude a specific cycle one still needs an incompatible
restriction on its word or denominator.
