---
name: theory/models_computation/tao_power_rate/L15337_band_visits_at_every_depth/evidence
desc: |
  Check the powers in the two blocks of shortcut steps.
  Compute the first two class coefficients, the exceptional
  progressions and the bounds on forty intervals. Use two
  initial digits and up to ten terminal digits in base three.
tags: []
sources: []
created: 2026-12-26T05:13:19Z
updated: 2026-12-26T09:29:59Z
---

# theory/models_computation/tao_power_rate/L15337_band_visits_at_every_depth/evidence

[[theory/models_computation/tao_power_rate/L15337_band_visits_at_every_depth/_index|..]]

[[theory/models_computation/tao_power_rate/L15337_band_visits_at_every_depth/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15337_band_visits_at_every_depth/evidence/main.py
```

The [program](main.py) uses the standard library and `tools`,
integer arithmetic, and exact fractions. It needs no data files.
Allow about three CPU seconds, or less than one with `--quick`.

Both modes compute gap lists through duration 48 at lengths
through five, recording the initial unit digit and the terminal
residue modulo $3^{k+1}$ at length $k$. They compare with
direct inversion through duration eight, integrate the terminal
profiles for depths four to six, and check the exponent bounds
in the two blocks of shortcut steps. The integer comparisons
include the powers modulo 27 and 81, the moment estimate
$\log_2(1+3^{2/5})<811/600$, and the strict estimates for the
cutoffs $X^{47/48}$ and $\lfloor3\lfloor\log_2X\rfloor/5\rfloor$.

In full mode the program goes to ten returns, capping the
terminal modulus at $3^{10}$. It checks the two endpoint
tests at $9/128$, the five exceptional progressions and
their 27 lifts for $I_9$, the two surviving residues on the
left through eight returns, and their elimination by return
thirteen. It then evaluates the bounds on the forty cells
of $[9/128,1)$, using the left edge for a minimum and the
integral on each residue for its mean. At equality it uses
81 lifts per exceptional progression for the lower bounds
on the densities. Quick mode skips these checks.

The [proof](../_proof.md) gives the reduction to these counts,
the convergence of the infinite profiles and the bounds for
arbitrarily late visits. The calculation does not test the
outcome of an infinite orbit.
