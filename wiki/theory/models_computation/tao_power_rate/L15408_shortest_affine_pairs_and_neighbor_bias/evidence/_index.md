---
name: theory/models_computation/tao_power_rate/L15408_shortest_affine_pairs_and_neighbor_bias/evidence
desc: |
  Check both children of seven states, an eleven-step
  residue class, lifted lengths, and exact eventual partitions
  of odd and prime triples through the octave at 2^20.
tags: []
sources: []
created: 2026-12-26T08:18:26Z
updated: 2026-12-26T08:18:26Z
---

# theory/models_computation/tao_power_rate/L15408_shortest_affine_pairs_and_neighbor_bias/evidence

[[theory/models_computation/tao_power_rate/L15408_shortest_affine_pairs_and_neighbor_bias/_index|..]]

[[theory/models_computation/tao_power_rate/L15408_shortest_affine_pairs_and_neighbor_bias/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15408_shortest_affine_pairs_and_neighbor_bias/evidence/main.py
```

Full mode takes a few seconds. Add `--quick` for a smaller
grid running in less than a second. Both use only integer
arithmetic.

## Restarts and length

Check the seven pairs of children in
[[theory/models_computation/tao_power_rate/L15408_shortest_affine_pairs_and_neighbor_bias/_proof|Section 1 of the proof]] by direct
substitution of the two parities. For $u=948+2048w$ evaluate
the three rows at $w=0,1$. The first eleven parities on each
row depend only on $u\bmod 2048$, so these two values check
the entire affine dependence, including the common endpoint
and the intercept $-4$.

Compare $\mathcal R^n(y)$ computed by iteration with its value
recovered from $T^ny,J_n(y)$ by (6) in the proof. Full mode
uses $1\le y\le2048$, $1\le n\le32$ for $65536$ cases. Quick
mode uses $128$ starts and $12$ depths for $1536$ cases. Also
check the integer inequality for the strict bit threshold.

## Eventual partitions

For each $y$ in increasing order, find a smaller iterate within
$4096$ steps or report failure. This verifies arrival at one
by induction through $2^{21}+1$ in full mode and $513$ in
quick mode. If first arrival is at date $t$ with odd count $j$,
record the phase $t-2j$. Reaching one again adds $(2,1)$ to
the two counts, so two such starts agree eventually exactly
when their phases coincide. Equal phases allow the earlier
arrival to add whole laps until both records agree. Conversely
an agreeing pair can advance together to one. Compare this
test with direct iteration at date $256$ for adjacent starts
beginning at $1$ through $2048$ or $128$ respectively, checking
that both sites are on the cycle.

For unit spacing the table counts eventual disagreement with
the center on each side and the resulting partitions. Each
sample uses $(X,2X]$. Quick mode checks the first two rows.

| $\log_2 X$ | Centers | Count | Right | Left | Split | Center alone | Three distinct |
|---:|---|---:|---:|---:|---:|---:|---:|
| 8 | odd | 128 | 102 | 60 | 106 | 24 | 32 |
| 8 | prime | 43 | 35 | 21 | 38 | 8 | 10 |
| 20 | odd | 524288 | 334680 | 200382 | 368527 | 98234 | 68301 |
| 20 | prime | 73586 | 47004 | 28194 | 51822 | 13785 | 9591 |

The phases around $263$ are $(5,-3,5)$ and those around $283$
are $(7,0,-7)$. Both triples split. Only the first isolates
the center. The counts check that right plus left equals split
plus center alone plus three distinct. They give no asymptotic
error estimate and do not establish the prime comparison or
the vanishing of a length limit.
