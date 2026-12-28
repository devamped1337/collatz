---
name: theory/g0_cycles/L16165_phase_order_of_cycle_words
desc: |
  Neighboring phases constrain the height and Hamming distances
  of rational lap words. On upper convergents with coprime counts
  and polynomial denominator the distance grows at least as the
  10/93 power of the period. The tests allow large distances.
tags: []
sources: []
id: L16165
statement: |
  For positive rationals with odd denominator T halves those
  with even reduced numerator and sends the rest to (3x+1)/2.
  Take a least lap of length S with p odd steps and reduced
  denominator q. Put m=gcd(S,p), a=S/m, n=p/m, s=S/p,
  X=p 2^S/(3(2^S-3^p)), y=max(0,ceil(log_2(qX))).
  Let W be the range of s j_i-i with j_i counting ones before
  date i in the parity word. Write d_r for its Hamming distance
  from its cyclic shift by r, t for the least positive integer
  with n t congruent to 1 or -1 mod a, B for the sum of the
  Euclidean quotients of a/n, and U=min(d_t,d_(a-t)).
  (a) For F=s(B U/m+m d_a/8) one has W<=F and
  S<=U(y+ceil(F)). For m=1, d_t=d_(a-t) counts twice the
  cyclic runs of ones in order of n i mod a.
  (b) As S tends to infinity on 0<S-p log_2 3<1 with q bounded
  by a fixed polynomial in S, if m=1 then d_t=Omega(S^(10/113)).
  This improves to Omega(S^(10/93)) if a/n is a principal or
  intermediate convergent of log_2 3. If m>1 then
  d_t+d_(a-t)=Omega(min(sqrt(a),m sqrt(a/B))).
  [map: rational shortcut T]
status: proved
tier: 0
depends_on: [L16164]
created: 2026-12-27T10:46:23Z
updated: 2026-12-27T10:55:41Z
---

# theory/g0_cycles/L16165_phase_order_of_cycle_words

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L16165_phase_order_of_cycle_words/_proof|_proof]]: Order the dates by the reduced rotation phase. Sum by parts across the
fibers and charge the remaining variation to shifts between copies.
Apply logarithm separation to the Euclidean quotient sum.

[[theory/g0_cycles/L16165_phase_order_of_cycle_words/evidence/_index|evidence/]]: Check phase discrepancies on cyclic intervals, reference
blocks at both endpoint conventions and the finite bounds.

***

**When the period and odd count are coprime, the number of
runs in phase order controls the height range of the lap.**

## Statement

For positive rationals of odd denominator take $T(x)=x/2$ on
even reduced numerators and $T(x)=(3x+1)/2$ on odd ones.
In a least lap let $S$ be the period, $p$ the number of ones
in the binary parity word $w$, and $q$ the reduced denominator.
Put
$$
 m=\gcd(S,p),\quad a=S/m,\quad n=p/m,\quad s=S/p,\qquad
 X=\frac{p2^S}{3(2^S-3^p)},\quad
 y=\max(0,\lceil\log_2(qX)\rceil).
$$
Let $W$ be the range of $sj_i-i$ over a lap, where $j_i$ counts
ones before date $i$. Let $B$ be the sum of the Euclidean
quotients of $a/n$, including the last. With cyclic indices set
$$
 t=\min\{r\in\mathbb Z_{>0}:nr\equiv\pm1\pmod a\},\qquad
 d_r=\#\{0\le i<S:w_i\ne w_{i+r}\},\qquad
 U=\min(d_t,d_{a-t}).
$$

**(a) Finite bounds.** For every such lap,
$$
 F=s\left(\frac{BU}{m}+\frac{m d_a}{8}\right),\qquad
 W\le F,\qquad S\le U(y+\lceil F\rceil).
$$
For $m=1$, $d_a=0$ and $d_t=d_{a-t}$ is twice the number
of cyclic runs of ones when reading the dates in order of
$ni\bmod a$.

**(b) Growth.** Suppose $S\to\infty$, $0<S-p\log_2 3<1$,
and $q$ is bounded by a fixed polynomial in $S$. For $m=1$,
$$
 d_t=\Omega(S^{10/113}).
$$
The exponent improves to $10/93$ on principal and intermediate
convergents $a/n$ of $\log_2 3$. Intermediate convergents use a
smaller positive last digit of the continued fraction and stop.
For $m>1$ the bound on all such directions is
$$
 d_t+d_{a-t}=\Omega\left(\min\{\sqrt a,m\sqrt{a/B}\}\right).
$$

## What it says

Each phase $ni\bmod a$ contains $m$ dates. The two shifts map
these dates to neighboring phases. Shift $a$ visits all dates of
the same phase, so each phase containing both letters contributes
at least two mismatches to $d_a$. The proof uses these counts
to control the excess number of ones on a time interval.

## What it does not give

When $m>1$ the growth bound concerns the sum of distances.
The finite tables use necessary bounds, including an upward
rounding of the square root in the exchange test and safe upper
bounds for $y$ in the large examples. They do not assert
attainability or the existence of an integer cycle.

## What was on file and what is new

[[theory/g0_cycles/L13575_repeat_discrepancy_denominator_floor/_index|L13575]]
bounds the denominator using long repeats.
[[theory/g0_cycles/L14703_denominator_floor_quadratic_height/_index|L14703(3)]]
treats order-preserving moves of specified ones by one place.
The present test compares a word with two rotations of itself
even if no such perturbation description is available. It
retains the differences between dates of the same phase when
the direction has multiplicity greater than one.

## Standing

Proved, tier 0. The argument comes from working notes on phase
order and continued fractions. A GPT-6.3 Astra reader independent
of the source writer and card author checked the source proof,
including the two discrepancy terms and the interpretation of
the finite tables. The [proof](_proof.md) derives the block
decomposition, the phase variation bounds, and the exponents.
The reader did not independently reproduce the full tables or
audit this rewrite. No formal proof or independent verification
record is filed.

**Dependency roles.**
[[theory/g0_cycles/L16164_height_and_mechanical_edits/_index|L16164(b) supplies distinct factors and the finite edit tests]]
used for (a) and the tables. Part (d) there bounds the logarithmic
gap on both sides for the continued fractions in (b).

## How to verify

Check the centering of the partial sums in phase order, the
number of mixed phases, and the change of exponent at arbitrary
ceiling directions. From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L16165_phase_order_of_cycle_words/evidence/main.py
~~~

The [finite checks](evidence/_index.md) cover phase variation,
convergent blocks, and the thresholds in both tables. They do
not enumerate all cycles of the listed lengths.

## Roadmap

The two-shift estimate is complete. A contradiction for
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526, exclusion of additional cycles]]
would require a competing restriction on the phase variation
or another obstruction.
