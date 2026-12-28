---
name: theory/g0_cycles/L15377_local_marks_in_cycles/evidence
desc: |
  Test the lag recurrence and run counts on signed rational cycles,
  the choice of prime under elimination, and both explicit cutoffs.
created: 2026-12-27T09:20:15Z
updated: 2026-12-27T09:20:15Z
---

# theory/g0_cycles/L15377_local_marks_in_cycles/evidence

[[theory/g0_cycles/L15377_local_marks_in_cycles/_index|..]]

[[theory/g0_cycles/L15377_local_marks_in_cycles/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/g0_cycles/L15377_local_marks_in_cycles/evidence/main.py
uv run --no-sync python wiki/theory/g0_cycles/L15377_local_marks_in_cycles/evidence/main.py --quick
```

Both modes run every example in a few seconds or less. They
use the shared tools package, integer and rational arithmetic,
and python-flint for exact ranks. No input files are needed.

These checks concern the
[[theory/g0_cycles/L15377_local_marks_in_cycles/_proof|local mark argument]].
No nontrivial positive integer cycle is known. The examples do
not reach the long-window thresholds or establish the rates.
The classical argument uses the rational Subspace Theorem.
The two explicit rates assume respectively the
[[theory/spine_potential/alpoge_2026_diophantine_statements/L13653_effective_subspace/_index|provisional theorem L13653]]
and the
[[theory/g0_cycles/L15376_witt_relation_bound/_index|Witt hypotheses of L15376]].
The checker verifies none of these inputs.

## Rational cycles

Take every primitive word of positive gaps of length $2\le p\le7$
and total $p<S<2p$, once up to rotation. The checker composes the
affine maps to solve for the initial value, then iterates
$2^{g_i}X_{i+1}=3X_i+Q$ with its reduced denominator $Q$.
There are 288 positive and 69 negative rotation classes.

For every nonzero lag modulo $p$ the program compares direct
gap sums with the depth and residue formula. It tests the label
recurrence, nonvanishing, the size bound and both divisibilities
on every maximal unmarked stretch and its suffixes. It counts
linear runs at every lap origin. At coprime totals the inverse
lag must have exactly that many marks. Otherwise lag
$p/\gcd(S,p)$ must have at most twice that many. The spacing
bound is tested with $\log_2 Q$ rounded down.

## Elimination of an initial segment

Use $Q=1$, alternating labels $2,3$, clocks $1,2$ and forcing
terms $0,-1$. Over $2L$ steps for $L=8,12,16$ the transported
endpoint is $2^{3L+1}/3^{2L}$. Each nonzero forcing term gives
two units with the same date. For every proper initial segment
of the list of the starting label and these units, express all
deleted entries in the first surviving coordinate. Clear a
common denominator and test the endpoint equality.

When that coordinate has date below $L/4$, replacing it by
the endpoint at two must leave a nonsingular frame and save
at least $L/2$ binary orders. At later dates the checker sums
the prefix rank excesses. It compares their sum with the date
saving and the gain in ternary orders on selecting the starting
label at three. This tests particular exact substitutions. It
does not show that small relations exist.

## Constants

The program checks the two local savings allowing a loss
of $L/64$, using $e<11/4$. For $16\le k\le64$ it
compares the exponent in the rational specialization of L13653
at precision $1/128$ with $k^{80k}$. It checks the remaining
height margins against $k^{100k}$ and the Witt threshold,
including the cost of the successive substitutions. It also
tests the numerical comparisons at the two changes of range,
$P=2^{256}$ and $\log_2 P=2^{32}$, and the constants for
smaller periods. The proof supplies monotonicity and the
general bounds.
