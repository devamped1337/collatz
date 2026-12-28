---
name: theory/models_computation/tao_power_rate/L15922_guarded_disagreements_and_outgoing_weight/evidence
desc: |
  Check the visitor margin, two runs of rises, guarded
  meetings and every alternative word of each required
  slope through a finite length.
tags: []
sources: []
created: 2026-12-27T09:59:25Z
updated: 2026-12-27T09:59:25Z
---

# theory/models_computation/tao_power_rate/L15922_guarded_disagreements_and_outgoing_weight/evidence

[[theory/models_computation/tao_power_rate/L15922_guarded_disagreements_and_outgoing_weight/_index|..]]

[[theory/models_computation/tao_power_rate/L15922_guarded_disagreements_and_outgoing_weight/evidence/main.py|main.py]]: ...

***

Run from the repository root with Python and the shared tools.
The full run takes a few seconds.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15922_guarded_disagreements_and_outgoing_weight/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15922_guarded_disagreements_and_outgoing_weight/evidence/main.py --quick
~~~

These are finite checks of the
[[theory/models_computation/tao_power_rate/L15922_guarded_disagreements_and_outgoing_weight/_proof|proof]].
They do not repeat the descent and ten-trit certificates
of [[theory/models_computation/tao_power_rate/L15300_signed_odd_residue_weights/evidence/_index|L15300]]
or prove any asymptotic estimate.

## Visitor margin and rises

Compare the lower bound with $.0159$ by fractions using
$m=10^6$ and the upper estimate $2^{-18}$ for $(m/y)^s$.
For $3\le k\le12$ (quick through seven), search the full
interval $[2^{k-1},2^k)$ for the unique exponent solving
the congruence. Execute both runs of odd returns, checking
each gap and the final site by integer arithmetic.

## Guarded words

For $0\le k\le64$ (quick through ten) solve the starting
congruences, test three successive representatives, enforce
every letter restriction and compare the first positive
meeting date with $k+4$. Check the valuation and the partial
sum of class densities.

For $0\le k\le8$ (quick through four), enumerate all words
of the required length and odd count for the prefix and
suffix of Section 4. Test the affine numerator and reject
only marks ruled out by a known trit. This admits at least
all legal competitors. Require the original word to be
the unique match. The full run covers 67,578 candidates,
the quick run 1,786. A separate control checks that
$POOEE$ and $OEPEO$ have equal numerators while the latter
fails the trit test.
