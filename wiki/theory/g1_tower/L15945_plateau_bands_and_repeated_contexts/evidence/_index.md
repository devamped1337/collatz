---
name: theory/g1_tower/L15945_plateau_bands_and_repeated_contexts/evidence
desc: |
  Check the carry truncations, reverse extension and
  tile residues on full sets of small binary words.
tags: []
sources: []
created: 2026-12-27T07:43:02Z
updated: 2026-12-27T07:43:02Z
---

# theory/g1_tower/L15945_plateau_bands_and_repeated_contexts/evidence

[[theory/g1_tower/L15945_plateau_bands_and_repeated_contexts/_index|..]]

[[theory/g1_tower/L15945_plateau_bands_and_repeated_contexts/evidence/main.py|main.py]]: ...

***

Run from the repository root with Python and the shared
tools. The full run takes a few seconds.

~~~sh
uv run --no-sync python wiki/theory/g1_tower/L15945_plateau_bands_and_repeated_contexts/evidence/main.py
uv run --no-sync python wiki/theory/g1_tower/L15945_plateau_bands_and_repeated_contexts/evidence/main.py --quick
~~~

The [[theory/g1_tower/L15945_plateau_bands_and_repeated_contexts/_proof|proof]]
uses finite identities and asymptotic estimates. These
checks cover the identities only.

For depths six through eight, take every seven-bit word
(four bits in quick mode). Solve for the starting head
modulo the power of two given by the full duration.
Check the literal parity steps and every block endpoint.
Force a head equality on consecutive columns by taking
their scaled heads as coefficients in opposite order
with one sign reversed. Check integrality of the carry
and (3) for every truncation through the word length.
These coefficients need not be small.

Check all four-step preceding depth offsets in
$\{-1,1\}^4$ with duration $a-r_t+(t\bmod2)$.
Here the earlier heads are rational, testing the
extension identity alone. For all positive start shifts
compare the two-window difference with its expansion
over maximal gaps in cumulative count equality. For
each cut read all available full tiles of each length
one through three on either side. Check the two
residues from their tile corrections against the actual
head.

The full ranges give 384 words, 16,128 carry tests,
6,144 preceding paths, 1,848 nonempty gaps and 13,824
residues. The checks use integer and rational arithmetic.
