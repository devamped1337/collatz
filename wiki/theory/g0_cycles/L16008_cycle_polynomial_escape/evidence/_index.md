---
name: theory/g0_cycles/L16008_cycle_polynomial_escape/evidence
desc: |
  Check the power gap, cancellation in marked words, edited and
  rational paths, two-place potentials and free digit schedules.
tags: []
sources: []
created: 2026-12-27T06:32:11Z
updated: 2026-12-27T06:32:11Z
---

# theory/g0_cycles/L16008_cycle_polynomial_escape/evidence

[[theory/g0_cycles/L16008_cycle_polynomial_escape/_index|..]]

[[theory/g0_cycles/L16008_cycle_polynomial_escape/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/g0_cycles/L16008_cycle_polynomial_escape/evidence/main.py
```

The [program](main.py) uses the shared tools and standard library with
exact integer and rational arithmetic. All inputs are in the program.
Allow seconds for the full run. Append `--quick` for reduced coverage.

Both modes check the 10,000 initial least common multiples and all
20,000 cells of the power gap integral. On each cell the numerator
uses the larger absolute endpoint value of each affine factor and the
denominator uses the left endpoint. The [proof](../_proof.md) explains
why these integer inequalities suffice.

Both modes check the cubic, the sixth root, reversal at 17 and a
vanishing sixth component of a primitive word. They also check all
30 markings of twelve laps, three edited returns from 445, a one-site
trap, 512 odd departures from seven under the multiplier five and six
128-step paths with signed or congruent edits. Long open samples use
full-length action identities but only the first four gaps for the
determinant tests.

The other ranges are as follows.

| Test | Full | Quick |
|---|---:|---:|
| Binary words starting with one | Lengths 1 through 10 | Lengths 1 through 5 |
| Paths of 32 ready steps | 216 | 72 |
| Six gaps followed by ones, all three deletion phases | 2,187 | 192 |
| Vertices for the two-place potentials on four gaps | 1,296 | 256 |

The full word count is 1,023. Exactly five give positive integral
returns, all repetitions of the return at one. The computation divides
out cyclotomic factors and tests divisibility of residual resultants.
The ready paths use exponents zero through eight in full mode and zero
through two in quick mode. The last two rows use gaps from one through
three in full mode and one through two in quick mode. For each deletion
schedule the program tries all four assignments to the first two free
digits and sets later free digits to zero.

The examples test finite identities. No run tests a nontrivial positive
integer cycle or establishes escape. L526 and L529 remain open.
