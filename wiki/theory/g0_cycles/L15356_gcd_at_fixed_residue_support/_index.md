---
name: theory/g0_cycles/L15356_gcd_at_fixed_residue_support
desc: |
  For coprime totals and a bounded number of nonzero coefficients
  after folding the gap word and multiplying by z - 1, the reduced
  denominator retains asymptotically all of the log conductor.
  The bound gives no effective last exception.
tags: []
sources:
  - Aaron Levin, Greatest common divisors and Vojta's conjecture for blowups of algebraic tori, Invent. Math. 215 (2019), Theorem 3.2
id: L15356
statement: |
  Take p>1 positive integer gaps g_i indexed from 0, A_i=sum_(j<i) g_j,
  S=A_p, p<S<2p, gcd(S,p)=1, d=2^S-3^p>0. Put
  C=sum_(i=0..p-1) 3^(p-1-i) 2^A_i, q=d/gcd(d,C), E=max_(i<p)(iS-pA_i).
  In Z[z]/(z^p-2) put F=sum_(i<p) z^(E-iS+pA_i), P=(z-1)F.
  Count nonzero coefficients of P in its representative of degree <p.
  For pv+Sw=1 put lambda=2^v 3^w mod d. Using Levin (2019) Theorem 3.2,
  for each fixed T>=1, uniformly over these words with count <=T as
  p tends to infinity, log gcd(d,P(lambda))=log gcd(d,C)=o(p)
  and log q/log d tends to 1. In particular gcd(d,C)^2<d<q^2
  eventually. The threshold is ineffective.
  [map: odd returns of 3x+1, 2^g_i x_(i+1)=3x_i+1]
status: proved
tier: 0
depends_on: [L328]
created: 2026-12-26T04:28:01Z
updated: 2026-12-26T05:25:02Z
---

# theory/g0_cycles/L15356_gcd_at_fixed_residue_support

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L15356_gcd_at_fixed_residue_support/_proof|_proof]]: A long gap between nonzero coefficients excludes full divisibility.
On each translate this makes the restricted pair coprime, so Levin's
outside-place estimate bounds the selected gcd.

[[theory/g0_cycles/L15356_gcd_at_fixed_residue_support/evidence/_index|evidence/]]: Compare iteration, evaluation modulo the conductor and rational
unit lifts. Check the five-term examples with many odd runs.

***

**Bounded support in residue order makes the selected gcd
subexponential in the number of odd returns.**

## Statement

Take $p>1$ positive integer gaps $g_0,\ldots,g_{p-1}$ and
$A_i=\sum_{j<i}g_j$. Assume $S=A_p$, $p<S<2p$,
$\gcd(S,p)=1$ and $d=2^S-3^p>0$. Closing the recurrence
$2^{g_i}x_{i+1}=3x_i+1$ gives
$$
 x_0=C/d,\qquad C=\sum_{i=0}^{p-1}3^{p-1-i}2^{A_i}.
$$
Let $q=d/\gcd(d,C)$ be its reduced denominator. Put
$E=\max_{0\le i<p}(iS-pA_i)$ and write
$$
 E-iS+pA_i=pc_i+r_i,\qquad 0\le r_i<p.
$$
In $\mathbb Z[z]/(z^p-2)$ set
$$
 F=\sum_{i=0}^{p-1}2^{c_i}z^{r_i},\qquad P=(z-1)F.
$$
Let $t$ count the nonzero coefficients of the representative
of $P$ of degree below $p$. For $pv+Sw=1$ put
$\lambda=2^v3^w\bmod d$.

For every fixed $T\ge1$ and every $\delta>0$, Levin's
Theorem 3.2 gives, for all sufficiently large $p$ depending
only on $T,\delta$ and every such lap with $t\le T$,
$$
 \log\gcd(d,P(\lambda))=\log\gcd(d,C)<\delta p.
$$
Thus $\log q/\log d\to1$ uniformly on this family. In particular
$\gcd(d,C)^2<d<q^2$ eventually.

## What it says

The constant coefficient of $P$ is always nonzero. Each other
nonzero coefficient records a change of depth between consecutive
residues. For example, if the depth is one on two intervals of
residues and zero elsewhere, $t\le5$. The theorem allows the
positions and lengths of both intervals to vary with the lap.

A long stretch of zero coefficients read in time order excludes
full divisibility. That exclusion prevents a polynomial common
factor on each exceptional translate in the gcd estimate.

## What it does not give

The proof gives no effective last exception and no estimate
uniform in growing $T$. It requires coprime totals and actual
positive gaps. It does not exclude arbitrary integer cycles.

## What was on file and what is new

[[theory/g0_cycles/L1053_coprime_cycle_norm_interface/_index|L1053 gives the coprime ring interpretation]].
L2971 gives gcd one for balanced words. The exceptional translate
argument in [[theory/g0_cycles/L14023_denominators_at_fixed_circuit_count/_proof|L14023, Sections 1 and 2]]
treats a fixed number of maximal odd runs. The proof of
[[theory/g0_cycles/L13715_pointwise_multicut_and_moving_modulus_cycle_denominator_floors/_proof|L13715(c) for fixed motif runs]]
already uses irreducibility and a denominator bound to rule out
a common factor on a translate. Here the bounded quantity is
$t$, and the differences of actual orbit labels supply the
full-divisibility exclusion for the signed sum.

To separate the hypotheses, take primes $p\ge7$ tending to infinity,
$S=\lceil p\log_2 3\rceil$,
$r_i=(-iS\bmod p)$ and $A_i=\lceil iS/p\rceil+[r_i\in\{1,3\}]$
for $0\le i\le p$. At each raised position $r_i<S-p$, so
the unmodified outgoing gap is two. Thus $1\le g_i\le3$.
Here $E=0$ and $P=1-z+z^2-z^3+z^4$. At least $(S-p)/2$
gaps exceed one, giving at least that many cyclic maximal odd
runs in the shortcut word. Also $|A_i-iS/p|<2$, so every
sequence of intervals of shortcut dates whose lengths tend
to infinity has limiting odd frequency $1/\log_2 3$. This
number is irrational. A bounded number of runs of repeated
motifs from a fixed finite dictionary would give a long interval
of fixed rational frequency along a subsequence.

**The search behind "new".** The comparison on 2026-12-26
covered the ledger, cycle theory and research on residue order,
folded polynomials, boundary counts, circuit counts and motif
runs, and the library's outside-place result. The literature
check concerned the statement of Levin's theorem. The comparison
is with the named results only. No priority claim is made.

## Standing

Proved, tier 0, recorded by Plasma AI. The statement and approach
come from Astra working notes. A report attributed to Fable
examined the irreducibility and divisibility steps and left the
precise import unchecked. Its independence is unverified.
The card author derived the
depth and label bounds, the selected gcd identity, the argument
on each translate and the five-term comparison, and checked the
imported statement against the library. A second Astra reader
checked the translated polynomial argument and its hypotheses.
No independent verification tier or formal proof is claimed.

**Dependency roles.**
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 bounds the separation of the powers]]
for the exclusion of full divisibility and the change from $p$
to $\log d$.
[[../library/levin_2019_gcd_vojta_blowups/outside_s|Levin (2019), Theorem 3.2]]
bounds the common valuations of the restricted coprime pair
over $\mathbb Q$ away from $\{\infty,2,3\}$ in Section 5.
The library records the statement and conventions as checked
and the published proof as unverified.

## How to verify

Read [[theory/g0_cycles/L15356_gcd_at_fixed_residue_support/_proof|the proof]],
especially the nonzero differences in Section 2 and the choice
of base point in Section 5. From the repository root run

```sh
uv run --no-sync python wiki/theory/g0_cycles/L15356_gcd_at_fixed_residue_support/evidence/main.py
```

## Roadmap

For the [[research/g0_cycles/cyclic_lag_minors/selected_contexts/boundary_profiles|ordered boundary profiles]],
controlling support that grows with $p$ would require a uniform
estimate beyond the fixed list argument.
