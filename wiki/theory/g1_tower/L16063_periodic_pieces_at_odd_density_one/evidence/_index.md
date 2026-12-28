---
name: theory/g1_tower/L16063_periodic_pieces_at_odd_density_one/evidence
desc: |
  Check the weighted recurrence on signed rational paths,
  the cut positions on integer and noninteger grids, and
  digit recovery at unequal spacings.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g1_tower/L16063_periodic_pieces_at_odd_density_one/evidence

[[theory/g1_tower/L16063_periodic_pieces_at_odd_density_one/_index|..]]

[[theory/g1_tower/L16063_periodic_pieces_at_odd_density_one/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/g1_tower/L16063_periodic_pieces_at_odd_density_one/evidence/main.py
```

[The program](main.py) uses exact integers, rational arithmetic,
and the repository tools. Both modes take a few seconds or less.

Use `--quick` for all five-bit words and the default for all
seven-bit words. For every internal cut, take the two pieces
as individual periods. Invert the shortcut branches from each
of $\pm(5\cdot3^n+1)/5$ at word length $n$. The test compares
the departure parities with the word and computes the periodic
references at each rotation. It checks integrality of the
weighted differences with the original denominator,
the recurrence in [Section 1](../_proof.md), and the absence of
errors away from the cut. This covers $2^{n+1}(n-1)$ cases.

Both modes test the sampling intervals at $(m,q)=(5000,31)$
and $(3840,24)$. The full mode adds $(5017,33)$ and $(6144,37)$.
The test allows every integer cut within $M/100$ of any grid
point and checks that cuts in a sampling interval occur within
its first $r$ steps. For each list of positions $(0,2,5,9)$
and $(0,4,7,9)$ it recovers all $4^4$ lists of four digits in
$\{0,1,2,3\}$ from the sum after clearing powers of two.
It checks the integer comparisons for the two growth margins
and the dyadic block lengths in the example through $b=10$
in quick mode or $b=15$ in full.

These tests concern finite identities. They establish neither
the existence of a rational orbit satisfying the infinite
hypotheses nor the asymptotic lower bounds.
