---
name: theory/models_computation/tao_power_rate/L16043_escape_with_convergent_truncations/evidence
desc: |
  Certify the finite descent bound and the supply of
  repair partners. Replay polynomial escape prefixes and
  check ordinary continuations at finite truncations.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16043_escape_with_convergent_truncations/evidence

[[theory/models_computation/tao_power_rate/L16043_escape_with_convergent_truncations/_index|..]]

[[theory/models_computation/tao_power_rate/L16043_escape_with_convergent_truncations/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16043_escape_with_convergent_truncations/evidence/main.py
```
or add `--quick`. Both modes use exact integer arithmetic,
take a few seconds or less, and check all the finite inputs
in Section 1 of the [proof](../_proof.md).

The descent check starts on $3\bmod4$, since all other
positive starts above one drop in at most two steps.
At stride $2^h$ store the least representative, its site
after $h$ steps, and the slope numerator $3^k$. Discard
an entire class on a strict drop. Otherwise the upper
child adds $3^k$ to the current site before one more
step. At a singleton allow 1000 further steps and fail
if no strict drop occurs. The check counts the represented
starts through $2^{22}-1$. Separately it tests all length
18 parity words via the $2^{18}$ starting residues, checks
the finite slope and intercept inequalities, and obtains
7495 admissible words against 16384 available partners
per interval of length $3\cdot2^{18}$.

For $p=6$ the program starts the unrounded recurrence at
$2^{40}$. Its update is $z\mapsto3(z+97)/2^{a_i}$.
Integer bit lengths give the floors defining $s_i$. Test
32 pairs in quick mode and 256 in full mode. Check
displacements, residues, both gaps, disjointness, every
intermediate shortcut, and the terminal date. Search for
safe stops by direct ordinary iteration for at most 2000
steps, rejecting a path that meets an earlier listed unit.
The program checks a successful seed and replays the
truncated maps at every positive stop found, 32 and 256
respectively. These are finite ray swaps alone.

The examples do not select the infinite parameter, decide
the repair set, check the analytic inputs, or prove the
density, mass, or asymptotic assertions.
