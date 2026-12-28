---
name: theory/g0_cycles/L16166_two_ends_of_ceiling_rays
desc: |
  On the positive rational ceiling a count at fixed reduced
  denominator gains a logarithmic factor from constraints
  near both ends of a parity word. This gives summable
  denominator weights across directions for every positive
  excess cutoff. It allows an integer cycle.
tags: []
sources: []
id: L16166
statement: |
  Use T(x)=x/2 for even reduced numerator and (3x+1)/2 otherwise
  on positive rationals of odd denominator. Count cycles C once
  up to rotation at their least periods S, with odd count p,
  reduced denominator q_C, eta=S-p log_2 3, delta=2^eta-1.
  Put lg=log_2 and h=H_2(1/lg 3) with binary entropy in bits.
  (a) For every integer q>=1 and real 0<u<=1 the number with
  q_C=q and u/2<delta<=u is at most
  2^37 (q/u)^h/(1+lg(q/u))^(3/2).
  (b) For 0<epsilon<1 count all cycles with epsilon<=eta<1.
  At q_C=q their number is at most
  2^43 (q/epsilon)^h/(1+lg(q/epsilon))^(3/2).
  With A=1+lg(1/epsilon), over this entire population
  sum_C q_C^(-2)<=2^48 epsilon^(-h)/A^(3/2) and
  sum_C q_C^(-1-h)<=2^45 epsilon^(-h)/sqrt(A).
  In particular for coprime positive a,n with e=a-n lg 3>0,
  restricting to (S,p)=m(a,n) for integers m>=M>=1 with me<1
  permits epsilon=M e whenever M e<1.
  [map: rational shortcut T]
status: proved
tier: 0
depends_on: [L16164]
created: 2026-12-27T10:47:18Z
updated: 2026-12-27T10:55:41Z
---

# theory/g0_cycles/L16166_two_ends_of_ceiling_rays

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L16166_two_ends_of_ceiling_rays/_proof|_proof]]: Charge both ends of a variable horizon on each lap. A centered walk
estimate on disjoint end blocks and a local bound in the middle
control distinct words. Sum first over excess shells, then over
reduced denominators.

[[theory/g0_cycles/L16166_two_ends_of_ceiling_rays/evidence/_index|evidence/]]: Check the two-ended charge, word injection and moving barriers
on rational laps, and the constants for both denominator sums.

***

**A single denominator estimate counts positive rational cycles
in all directions above a prescribed positive ceiling excess.**

## Statement

On positive rationals with odd denominator let $T(x)=x/2$ for
even reduced numerator and $T(x)=(3x+1)/2$ otherwise. Count each
cycle $C$ once up to rotation. Use its least period $S$, odd
departure count $p$, and common reduced denominator $q_C$.
Write
$$
 \lg=\log_2,\quad \eta=S-p\lg 3,\quad \delta=2^\eta-1,\quad
 \kappa=1/\lg 3,\quad
 h=-\kappa\lg\kappa-(1-\kappa)\lg(1-\kappa).
$$

**(a) One interval in $\delta$.** For any integer $q\ge1$ and
real $0<u\le1$,
$$
 \#\{C:q_C=q,\ u/2<\delta\le u\}
 \le 2^{37}\frac{(q/u)^h}{(1+\lg(q/u))^{3/2}}.
$$

**(b) All directions.** Fix $0<\epsilon<1$ and consider the
family $\mathcal C$ of all cycles with $\epsilon\le\eta<1$.
For each integer $q\ge1$,
$$
 \#\{C\in\mathcal C:q_C=q\}\le
 2^{43}\frac{(q/\epsilon)^h}{(1+\lg(q/\epsilon))^{3/2}}.
$$
With $A=1+\lg(1/\epsilon)$ one has
$$
 \sum_{C\in\mathcal C}q_C^{-2}
 \le 2^{48}\frac{\epsilon^{-h}}{A^{3/2}},\qquad
 \sum_{C\in\mathcal C}q_C^{-1-h}
 \le 2^{45}\frac{\epsilon^{-h}}{\sqrt A}.
$$

In particular take coprime positive integers $a,n$ and
$e=a-n\lg3>0$. Restrict to $(S,p)=m(a,n)$ with integers
$m\ge M\ge1$ and $me<1$. One may take $\epsilon=Me$ in (b)
whenever $Me<1$.

## What it says

Write each site as $v/q$ in lowest terms. At selected odd dates,
a parity word of length $\lfloor\lg v\rfloor$ must satisfy
bounds near both ends. On this grid the word fixes the numerator
within its octave, even across different periods. The two ends
and the middle give three inverse square-root factors. At
weight $q^{-1-h}$ the resulting logarithmic factor makes the
sum over denominators converge.

## What it does not give

The bounds grow as $\epsilon$ decreases. They do not exclude
even a single cycle at $q=1$. Repeating one period does not
give another cycle in the count.

## What was on file and what is new

[[theory/g0_cycles/L15441_cycle_counts_by_logarithmic_gap/_index|L15441]]
counts both signs and gives a smaller gap exponent at fixed
denominator with its projection input. Its elementary estimate
includes a linear term in $q$.
[[theory/g0_cycles/L15889_denominator_series_for_positive_cycles/_index|L15889]]
gives the logarithmic power $3/2$ for odd fractions in its
specified ranges away from $\kappa$. Here the odd fraction
may approach $\kappa$. The excess cutoff and both endpoint
conditions give the stated dependence on $q$ and $\epsilon$
simultaneously.

## Standing

Proved, tier 0. The statement and argument come from working
notes on reduced denominators along ceiling rays. A GPT-6.3
Astra reader independent of the source writer and card author
checked the source deductions, including debits at both ends,
the walk estimates, and the constants in the sums. The
[proof](_proof.md) derives the count and the two series bounds.
The reading did not audit this rewrite or independently replay
the full source program. No formal proof or independent
verification record is filed.

**Dependency roles.**
[[theory/g0_cycles/L16164_height_and_mechanical_edits/_index|L16164 supplies the rational lap identities and label separation]]
through its proof. They bound the minimum numerator, give the
correction over a lap, and identify a start from its parity
word at fixed denominator and octave. The integer descent
estimate is unnecessary.

## How to verify

Check the two injections of odd dates, the correction when a
word spans several laps, and the reversal of the terminal block.
From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L16166_two_ends_of_ceiling_rays/evidence/main.py
~~~

The [finite checks](evidence/_index.md) test the walk and
summation constants and the two endpoint deductions on small
necklaces. The argument over all periods uses the uniform
bound on finite families.

## Roadmap

The counts are complete. For
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526, exclusion of additional cycles]],
one still needs to rule out individual integer returns with
arbitrarily small excess.
