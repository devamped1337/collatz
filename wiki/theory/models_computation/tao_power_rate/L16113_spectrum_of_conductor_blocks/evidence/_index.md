---
name: theory/models_computation/tao_power_rate/L16113_spectrum_of_conductor_blocks/evidence
desc: |
  Expand finite determinants with phases as residues.
  Check both edge polynomials, support, commutator,
  transient phase bounds, and rectangle boundary norms.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16113_spectrum_of_conductor_blocks/evidence

[[theory/models_computation/tao_power_rate/L16113_spectrum_of_conductor_blocks/_index|..]]

[[theory/models_computation/tao_power_rate/L16113_spectrum_of_conductor_blocks/evidence/main.py|main.py]]: ...

***

Run from the repository root with

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16113_spectrum_of_conductor_blocks/evidence/main.py
```

or append `--quick`. Allow a few seconds. All calculations
use integers and the shared checker.

For [[theory/models_computation/tao_power_rate/L16113_spectrum_of_conductor_blocks/_index|L16113]]
take every $1<e\le13$ coprime to six, or through $7$
in quick mode. Expand the signed permutation sum,
tracking used rows, phase numerators modulo $e$, and
both polynomial degrees. Check equality of the signed
counts within each orbit of the units. Evaluate the
sum of roots of a given order by divisor subtraction.
Check the support congruence, the specialization at
$u=0$, the determinant of $L_e$, and the nontrivial
commutator phase on each index.

At every $1\le n\le10$ use $e=8\cdot3^n+1$. Follow
each branch word from $2^n/e$, bounding the unreduced
accumulated phase and checking the final multiplicities.
For each rectangle of side $1\le N\le16$ with the
conductor in [[theory/models_computation/tao_power_rate/L16113_spectrum_of_conductor_blocks/_proof|the proof]],
check injectivity of the enlarged rectangle, the phase
bound, and both squared residuals without phases for
all four choices $x,y\in\{1,-1\}$. Quick mode takes
$n\le5$ and $N\le4$.

The program tests the finite identities behind the
estimates. It neither estimates eigenvalues numerically
nor proves the spectrum of an infinite sum.
