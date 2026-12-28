---
name: theory/models_computation/tao_power_rate/L14710_invariant_densities_for_signed_offsets/evidence
desc: |
  Integer checks of the prefix identity, the class translation,
  the action on classes, the label, the orbits of the example
  q=-23 and the cycles named on the card.
tags: []
sources: []
created: 2026-12-25T06:29:04Z
updated: 2026-12-25T06:29:50Z
---

# theory/models_computation/tao_power_rate/L14710_invariant_densities_for_signed_offsets/evidence

[[theory/models_computation/tao_power_rate/L14710_invariant_densities_for_signed_offsets/_index|..]]

[[theory/models_computation/tao_power_rate/L14710_invariant_densities_for_signed_offsets/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14710_invariant_densities_for_signed_offsets/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14710_invariant_densities_for_signed_offsets/evidence/main.py --quick
~~~

Each mode takes about a second in the repository environment. Both
use exact integer and rational arithmetic, a fixed random seed and
no input files. Each run prints 44 checks and exits 0.

For the
[[theory/models_computation/tao_power_rate/L14710_invariant_densities_for_signed_offsets/_proof|proof]]
the program uses the offsets $q=\pm1,\pm5,\pm7,25,-23,-35$ and
$\pm(10^{12}+1)$. It checks:

- the prefix identity of Section 1.2 on 3000 random cases, 300 in
  quick mode, and that every parity word of length $1$, $6$ or $10$
  occurs once on a run of $2^j$ positive or negative integers;
- the affine form of a word and the bound $0\le U\le(3/2)^J-1$ on
  its offset, by exact fractions;
- identity (1) of Section 1.3 with its parities on random cases,
  and the correspondence of classes modulo $Q$ and modulo three for
  $q=5,-7,25,-35$ and several $Q$;
- the action of a step on classes modulo $|q|$ and modulo three,
  the growth bound, the invariance of the multiples of $|q|$, and
  that a multiple of three has only its double as preimage, for
  $|x|\le200$, or $60$ in quick mode;
- for $q=1,-1,5,-23,25$ and $|x|\le600$, or $150$ in quick mode,
  the bound on the label time, that labels are odd fixed points,
  that one step before the label time keeps the label, and that a
  label divisible by three is reached by halvings alone;
- for $q=-23$ the cycles through $-7$ and $-10$, the orbit of $-1$
  into a cycle of length $43$ through $-55$ whose sites have absolute
  value at least $41$, the four odd exits, that negative integers have
  negative images on the tested range, and that the positive starts
  through $2^{16}$, or $2^{12}$ in quick mode, whose orbits reach the
  cycle through $-7$ are exactly the numbers $3\cdot2^j$;
- that $1$, $5$, $19$, $23$, $187$, and $347$ lie on six distinct
  cycles for $q=5$, and that $|q|$, $5|q|$ and $17|q|$ lie on three
  distinct cycles for $q=-5,-7,-23,-35$, each the image of a cycle
  of $T_{-1}$.

The checks on ranges only test identities that the proof establishes
for all integers. The statements about the example and the cycles
are finite and are checked completely. Nothing here tests a limiting
law, a density, the residue estimate or the averaging argument.
