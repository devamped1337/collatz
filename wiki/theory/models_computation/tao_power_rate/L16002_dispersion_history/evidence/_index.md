---
name: theory/models_computation/tao_power_rate/L16002_dispersion_history/evidence
desc: |
  Bound the largest squared-slope row mass through depth 105
  by first arrivals and check the finite identities and edited paths.
tags: []
sources: []
created: 2026-12-27T06:31:55Z
updated: 2026-12-27T06:31:55Z
---

# theory/models_computation/tao_power_rate/L16002_dispersion_history/evidence

[[theory/models_computation/tao_power_rate/L16002_dispersion_history/_index|..]]

[[theory/models_computation/tao_power_rate/L16002_dispersion_history/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16002_dispersion_history/evidence/main.py
```

The [program](main.py) uses the shared tools and standard-library
integers and fractions, with no input files. Allow about half a
minute for the full run. Its cache alone occupies 128 MiB with
four-byte unsigned integers. Pass `--quick` for a run of a few
seconds with a smaller first-arrival calculation.

Both modes sum the arrivals from all odd starts through 8191
at each depth from 1 to 46. They check that the leading site
beats the runner-up by more than the omitted mass bound
$1/16382$. At depth 85 the sum restricted to odd starts through
32767 has its unique maximum at 53.

The full run computes the first hit of 1 from every odd start
through $2^{26}-1$. It records the total gap and a visit to 53,
checking field sizes before packing the results. The maximum
first-hit time is 357. At depths 41 through 105 it checks the
lower bound at 1 against the rival bounds plus the omitted
mass. The smallest difference before the tail allowance occurs
at 83 and exceeds $1/108000000$. Quick mode checks separation
only through depth 46 with starts through 8191. The
[proof](../_proof.md) explains why the finite comparisons
determine the maxima of the unrestricted rows.

Both modes also check the following finite cases.

- The integer and rational cycles, three edited returns from
  445, the single-site trap and 512 odd steps of $5x+1$ from
  7 test the edge and clock conditions. A finite prefix cannot
  establish escape.
- The signed and positive edits run for 64 steps after readiness.
  Five slower examples run for 192 steps each.
- The first five residue rows test projection, the action identity,
  seven tail cutoffs, three caps and first lifts through excess six.
  The rate bounds cover $1\le m\le64$ and $0\le e\le2m$.
- The algebra checks cover five rank examples, 49 pairs of jet
  orders, 32 scale parameters and 135 concatenations of periodic
  blocks.

These examples do not test the asymptotic dispersion bound at
its stated onset or any persistent peak on an escaping native
path. L526 and L529 remain open.
