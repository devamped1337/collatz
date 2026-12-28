---
name: theory/g0_cycles/L15910_odd_marks_and_residue_peaks
desc: |
  The largest mean residue count divided by the odd count is
  7/13 on the distinct-state envelope and 6/13 after removing
  repetitions and single runs. A peak below the odd count
  suffices to exclude cycles. The peak test passes through 17
  odd steps and remains open in general.
tags: []
sources: []
id: L15910
statement: |
  For integers k>=2, S with 3^k<2^S<=product_(0<=i<k)
  (3+1/(3i+5-(i mod 2))), put D=2^S-3^k, A=binom(S-1,k-1).
  Of the A ordered compositions a of S into k positive parts
  retain the P primitive words with at least two parts >1.
  Set N=sum_(j=0)^(k-1) 3^(k-1-j) 2^(sum_(i<j) a_i).
  Write Z_M for the retained histogram of N modulo integer M>=1.
  (a) With rho=3^12/19800000 and C=12/rho^2, for all integers
  1<=h<=u<=2h, |u ln 2-h ln 3|>1/(17 (Ch)^(25/2)).
  (b) A/(kD)<=7/13 and P/(kD)<=6/13 with equality in either
  exactly at (5,8). Else A/(kD)<6/13. Put alpha=log_2 3,
  delta=S-k alpha, gamma=alpha log_2 alpha-(alpha-1)log_2(alpha-1),
  b=log_2(alpha/(alpha-1)). Both log_2 A and log_2 P equal
  gamma k+b delta-(log_2 k)/2+O(1) as k grows.
  log_2(D/A)>=(alpha-gamma)k-12 log_2 k-O(1), with +4/9
  replacing -12 for delta>1. For unrestricted integers
  in one class modulo integer Q>=1 the number of residues modulo D
  is D/gcd(D,Q)>3^k/(17 Q (Ck)^(25/2)).
  (c) Z_D(0)/k counts positive integer cycles of least odd
  period k and total gap S up to rotation. Thus max Z_D<k
  on every such pair suffices to exclude every nontrivial
  positive integer cycle. In increasing k the only pairs
  through k=17 are (5,8),(8,13),(10,16),(13,21),(15,24),
  (17,27), with peaks 4,3,5,4,5,13 and empty zero bins.
  (d) For real r>=1, sum Z_M^r>=P. Writing F_M for the
  unnormalized discrete Fourier transform of Z_M, the sum
  of |F_M|^2 over nonzero frequencies divided by M is at
  least P(1-P/M). Outside this envelope, at odd k>=3 and
  S=k+2 the same filter gives peak one modulo |D|.
  [map: positive odd return of shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-27T09:20:15Z
updated: 2026-12-27T09:20:15Z
---

# theory/g0_cycles/L15910_odd_marks_and_residue_peaks

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L15910_odd_marks_and_residue_peaks/_proof|_proof]]: A signed Laurent integral separates the logarithms. Estimate the
full count by a binomial coefficient and test divisibility by
rotating the cut through odd sites.

[[theory/g0_cycles/L15910_odd_marks_and_residue_peaks/evidence/_index|evidence/]]: Exact arithmetic for the integral bound, envelope sweep,
six odd-mark histograms, and divisor comparisons.

***

**The average number of marks per residue is always below
the threshold for an integer cycle. The maximum is a
separate question.**

## Statement

Use positive integer gaps $a_i$ between successive odd
sites of the shortcut map, with indices $0\le i<k$.
Count ordered compositions of $S=\sum_i a_i$, so the
initial odd site is marked. Put
$$
 D=2^S-3^k,\qquad N(a)=\sum_{j=0}^{k-1}3^{k-1-j}2^{\sum_{i<j}a_i}.
$$
The envelope consists of integer pairs with $k\ge2$ and
$$
 3^k<2^S\le\prod_{i=0}^{k-1}\left(3+\frac{1}{3i+5-(i\bmod2)}\right).
$$
Among $A=\binom{S-1}{k-1}$ compositions retain those with
no nonidentity cyclic symmetry and at least two gaps
greater than one. Write $P$ for their number and $Z_M(j)$
for their counts by $N(a)\equiv j\bmod M$, for any integer
$M\ge1$.

**(a) Elementary separation.** With $\rho=3^{12}/19800000$
and $C=12/\rho^2$, all integers $1\le h\le u\le2h$ satisfy
$$
 |u\ln2-h\ln3|>\frac1{17(Ch)^{25/2}}.
$$

**(b) Mean counts.** Over the envelope, both maxima
$$
 \max\frac A{kD}=\frac7{13},\qquad
 \max\frac P{kD}=\frac6{13}
$$
occur only at $(5,8)$. Elsewhere even $A/(kD)<6/13$.
For any integer $Q\ge1$, unrestricted integers in one class
modulo $Q$ reach exactly $D/\gcd(D,Q)>3^k/(17Q(Ck)^{25/2})$
residues modulo $D$.

Put $\alpha=\log_2 3$, $\delta=S-k\alpha$,
$\gamma=\alpha\log_2\alpha-(\alpha-1)\log_2(\alpha-1)$,
and $b=\log_2(\alpha/(\alpha-1))$.
As $k$ grows in the envelope, for $W=A,P$,
$$
 \log_2 W=\gamma k+b\delta-\tfrac12\log_2 k+O(1),
 \qquad
 \log_2(D/A)\ge(\alpha-\gamma)k-12\log_2 k-O(1).
$$
Here $\alpha-\gamma>793/10000$. The coefficient $-12$
can be replaced by $4/9$ if $\delta>1$.

**(c) Zero and peak.** The number of positive integer
cycles up to rotation with least odd period $k$ and total
gap $S$ is $Z_D(0)/k$. Hence it suffices to prove
$\max_j Z_D(j)<k$ on every pair in the envelope.
Equivalently one may require this peak inequality for
some divisor of $D$ per pair, allowing $D$ itself.
The complete table through $k=17$ has $Z_D(0)=0$ throughout.

| $k$ | $S$ | $P$ | Peak | First peak residue | $\sum_j Z_D(j)^2$ |
|---:|---:|---:|---:|---:|---:|
| 5 | 8 | 30 | 4 | 3 | 84 |
| 8 | 13 | 784 | 3 | 287 | 1076 |
| 10 | 16 | 4960 | 5 | 1455 | 8730 |
| 13 | 21 | 125957 | 4 | 12851 | 152467 |
| 15 | 24 | 817140 | 5 | 25486 | 1068518 |
| 17 | 27 | 5311718 | 13 | 2031026 | 10586754 |

**(d) Direct moment tests.** For every real $r\ge1$,
$\sum_j Z_M(j)^r\ge P$. The test $\sum_j Z_M(j)^r<k^r$
therefore needs $r>\log_k P$ for $P>0$.
For $F_M(t)=\sum_j Z_M(j)e^{2\pi i jt/M}$,
$$
 M^{-1}\sum_{t=1}^{M-1}|F_M(t)|^2\ge P(1-P/M).
$$
If all these magnitudes are at most $B>0$, their sum
divided by $M$ is at least $P(1-P/M)/B$.
Outside the envelope at every odd $k\ge3$, $S=k+2$,
the same filter has $\max Z_{|D|}=1$.

## What it says

The zero count is a multiple of $k$. Thus one can
try to exclude a cycle without singling out zero.
The uncentered moment test needs order growing at
least as fast as $k/\log k$. At full modulus a uniform
bound of order $\sqrt P$ on nonconstant Fourier
magnitudes would still force their normalized sum
to be at least a constant times $\sqrt P$.

## What it does not give

We prove neither the uniform peak inequality nor its
necessity. For example, at $(8,13)$ reducing modulo
$233$ gives peak eight at residue 217 with the zero
class empty. This example concerns a proper divisor
of $1631$ only. The unrestricted congruence count
does not measure information retained on a structured
set of words. Signed cancellation and factorial
moments remain possible approaches.

## What was on file and what is new

[[theory/g0_cycles/L1107_rotation_magnitude_certificate/_index|L1107]]
and [[theory/g0_cycles/L1146_rotation_collision_geometry/_index|L1146]]
use all binary cuts for rotation and collision tests.
Here only odd cuts count. The two envelope maxima and
the finite peak table distinguish mean from peak for
this choice. [[theory/g0_cycles/L1132_blockwise_fourier_collision_obstruction/_index|L1132]]
tests a single run count with all binary cuts.
[[theory/g0_cycles/L1050_small_block_divisor_certificate/_index|L1050]]
already excludes one and two runs on its logarithm inputs.
[[theory/g0_cycles/L14700_two_sided_log_bound/_index|L14700(a)]]
gives stronger two-sided separation on its prime and
continued fraction inputs. Part (a) supplies an elementary
alternative for this counting argument.

## Standing

Recorded by Plasma AI at tier 0. The working paper
*Global Adelic Cycle Obstructions Beyond Baker*, attributed
to Gemini Neon, supplied the logarithm integral, full
ratio, peak test, and census. A GPT-6.3 Astra reader
examined an earlier version. A GPT-6 reader checked
the source arguments including the revised injectivity
proof. Both readers were independent of the source writer
and card author. The GPT-6 card author separately
read the source, rederived the proofs here, tightened the
off-maximum comparison to obtain the filtered maximum,
and wrote the finite checks. The source readings do
not verify this card.

**Dependency roles.** The proof derives all estimates
directly. The cited claims give comparisons only.

## How to verify

Read the [proof](_proof.md), especially the sign of
the constant coefficient and the distinction between
cuts and necklaces. Run the
[[theory/g0_cycles/L15910_odd_marks_and_residue_peaks/evidence/_index|exact checks]]
from the repository root.

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L15910_odd_marks_and_residue_peaks/evidence/main.py
~~~

## Roadmap

A bound below $k$ on every retained zero class would
settle [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|the positive cycle question]].
Can one exploit the relative phases of the nonconstant
frequencies to prove that bound?
