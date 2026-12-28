---
name: theory/g0_cycles/L16066_sharp_spread_of_cyclic_residues
desc: |
  On a nonzero cyclic residue path with a zero step the least
  possible normalized spread is 49/179. Up to 83/300 only a
  six-step path and its reflection occur. The smaller spread
  tests for subcritical carries are equivalent to excluding
  another positive integer cycle.
tags: []
sources: []
id: L16066
statement: |
  Let D>=1 be odd, w a binary word of length N>=1 with K ones,
  and r_j in {0,...,D-1} satisfy 2 r_(j+1) = 3^w_j r_j mod D,
  indices cyclic. For a path not identically zero, both
  s=(max r-min r)/D and the shortest arc length containing
  the r_j/D modulo one are at least 1/5, sharply. If w contains
  a zero, both are at least 49/179. If either is <=83/300 then
  in this zero-letter case 179 divides D and, up to simultaneous
  rotation and repetition, w=011111 and (r_j/D)=(72,36,54,81,32,48)/179
  or its reflection in 1/2. These paths attain both minima.
  With b r_(j+1) = (b+1)r_j mod D instead, integer b>=1 and
  gcd(D,b(b+1))=1, both minima are 1/(2b+1) over nonzero paths
  and admissible D. A shortcut 3x+q integer cycle, q odd, either
  scales by 1/q to an integer 3x+1 cycle or has residue spread
  modulo |q| at least 49|q|/179.
  For K>=1 and Delta=2^N-3^K>0 put c_w=sum_(i:w_i=1)
  2^i 3^(number of ones after i). For the residues of the carries
  of the cyclic rotations modulo Delta, s=0 iff Delta divides c_w,
  and otherwise s>83/300. For each fixed 0<c<=83/300, the assertion
  s>=c for all such words other than rotations of powers of 10
  is equivalent to 1,2 forming the only positive integer shortcut
  cycle. [map: shortcut T and cyclic residue paths]
status: proved
tier: 0
depends_on: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g0_cycles/L16066_sharp_spread_of_cyclic_residues

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L16066_sharp_spread_of_cyclic_residues/_proof|_proof]]: At a zero step two predecessors bound its starting value from below.
Its next three values give a matching upper bound. Applying this at
every zero forces a six-step return. Integer branch centers also give
sharp bounds without a zero.

[[theory/g0_cycles/L16066_sharp_spread_of_cyclic_residues/evidence/_index|evidence/]]: A 300-cell enclosure tests all short intervals for the two
six-step patterns. Exact carry computations include every
subcritical binary word with a one through length 13.

***

**A zero step forces spread at least $49/179$ on every nonzero
cyclic residue path. The only paths up to $83/300$ have six
steps per least period.**

## Statement

Take an odd integer $D\ge1$, a binary word $w$ of length $N\ge1$
with $K$ ones, and integers $0\le r_j<D$ satisfying
$$
 2r_{j+1}\equiv 3^{w_j}r_j\pmod D,\qquad j\in\mathbb Z/N\mathbb Z .
$$
Use the ordinary spread $s=(\max_j r_j-\min_j r_j)/D$ and
the length of the shortest closed arc of $\mathbb R/\mathbb Z$
containing all $r_j/D$.

**Sharp bounds.** If some $r_j\ne0$, both quantities are at least
$1/5$. If in addition some $w_j=0$, both are at least $49/179$.
In this latter case if either is at most $83/300$, then $179\mid D$
and up to rotation and repetition the path is
$$
 w=011111,\qquad (r_j/D)_{0\le j<6}=(72,36,54,81,32,48)/179
$$
or its reflection $r_j\mapsto D-r_j$ with the same letters.
Both attain $49/179$ for both quantities. For the alternate rule
$b r_{j+1}\equiv(b+1)r_j\bmod D$, with $b\ge1$ integral and
$\gcd(D,b(b+1))=1$, the sharp common bound over all admissible
moduli and nonzero paths is $1/(2b+1)$. The case $b=2$ gives
sharpness of $1/5$ without the zero-letter condition.

**Cycles.** Write $T_q(a)=a/2$ at an even integer and
$T_q(a)=(3a+q)/2$ at an odd integer, with $q$ any odd integer.
An integer cycle of $T_q$ either gives an integer cycle of
$T=T_1$ on division by $q$, or the ordinary spread of its
least nonnegative residues modulo $|q|$ is at least $49|q|/179$.

**Subcritical carries.** Let $K\ge1$ and $\Delta=2^N-3^K>0$.
With $\sigma$ the left rotation put
$$
 c_w=\sum_{i:w_i=1}2^i\,3^{\sum_{i<j<N} w_j},\qquad
 r_j=c_{\sigma^j w}\bmod\Delta .
$$
Here $D=\Delta$. We have $s=0$ exactly when $\Delta\mid c_w$.
Otherwise $s>83/300$. For each fixed $0<c\le83/300$, requiring
$s\ge c$ of **every** such word except rotations of $(10)^m$,
$m\ge1$, is equivalent to the assertion that $1,2$ form the only
positive integer cycle of $T$.

## What it says

At these thresholds the carry test only asks whether all the
residues vanish. The lower bound for nonzero paths uses only
the modular step, so it also applies to dilates of the carries
that remain nonzero.

## What it does not give

The six-step example has $3^5>2^6$. It gives no sharpness result
for subcritical carries. The two-fifths test in
[[research/spine_potential/reaching_one_iff_kills_l315/leads/integrality_floor_sufficiency/_index|the integrality-floor approach]]
still requires a larger bound for nonzero carry paths and still
requires excluding zero paths on the nontrivial words. Neither
claim is proved. For example the broader class of residue paths
allows $w=0001$ and residues $6,3,8,4$ modulo $13$, with spread
$5/13<2/5$. These are not the canonical carry residues for $w$.

## What was on file and what is new

The integrality-floor approach gives the rotation identity and
the obstruction at $15/37$ for a universal carry bound. The new
step here classifies short intervals for **all** nonzero paths
with a zero letter. This yields the converse to the small
positive floor test for
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|the open cycle assertion L526]].
The comparison uses the claim ledger and the carry-spread
discussion in the approach. It makes no claim of outside priority.

## Standing

Author-recorded by GPT-6. A working argument gave the integer
centers, and a separate source reader found the six-step extremum
by a finite graph test. The GPT-6 card author derived the
two-predecessor argument, the forced return, the arc and
constant-multiplier bounds, and the carry criterion. The source
reader's model and isolation are unconfirmed. No independent
verification record is filed.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
This focused reading confers no tier.

**Dependency roles.** The proof uses only the congruences stated
here. It proves the rotation identity and both directions of the
cycle criterion. L526 names the question, not an input.

## How to verify

Read the [proof](_proof.md), checking the use of the same
bounds at every zero in Sections 2 and 3. The
[exact checks](evidence/_index.md) test the classification by
a separate interval graph and check the carry and cycle examples.

## Roadmap

The classification is complete. A two-fifths lower bound for
nonzero canonical carries would need to distinguish them from
general residue paths.
