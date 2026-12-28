---
name: theory/g0_cycles/L15356_gcd_at_fixed_residue_support/evidence
desc: |
  Compare iteration, evaluation modulo the conductor and rational
  unit lifts. Check the five-term examples with many odd runs.
tags: []
sources: []
created: 2026-12-26T04:28:01Z
updated: 2026-12-26T05:25:02Z
---

# theory/g0_cycles/L15356_gcd_at_fixed_residue_support/evidence

[[theory/g0_cycles/L15356_gcd_at_fixed_residue_support/_index|..]]

[[theory/g0_cycles/L15356_gcd_at_fixed_residue_support/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/g0_cycles/L15356_gcd_at_fixed_residue_support/evidence/main.py
uv run --no-sync python wiki/theory/g0_cycles/L15356_gcd_at_fixed_residue_support/evidence/main.py --quick
```

Allow about ten seconds for full mode and three for quick mode.
The program uses standard Python integers, exact fractions and
the repository's `tools` package. No external data are needed.

Full mode takes $2\le p\le8$, $p<S<2p$, $\gcd(S,p)=1$
and $2^S>3^p$. Quick mode stops at $p=5$. The range starts
at $p=3$ in the program because $p=2$ has no such $S$.
Choosing the $p-1$ internal cuts enumerates every ordered
positive gap list. For each list the program compares the gcd
from direct affine iteration with the gcd from the folded
polynomial and the numerator of the lifted rational sum. It
also checks both power congruences and agreement of the two
evaluations modulo the entire conductor.

Both modes construct the five-term example at
$p=11,17,29,53,97$ and check the gap range, the number of
odd runs, all coefficients and the same gcd identities.
The checks exercise the finite identities. The exclusion for
large periods and the argument on exceptional translates are
proved on the [[theory/g0_cycles/L15356_gcd_at_fixed_residue_support/_proof|proof page]].
