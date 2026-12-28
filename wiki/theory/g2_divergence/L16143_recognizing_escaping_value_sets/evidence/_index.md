---
name: theory/g2_divergence/L16143_recognizing_escaping_value_sets/evidence
desc: |
  Compare projected logarithmic steps by rational products.
  Count parity words on whole binary octaves and check the
  two automaton cases by enumerating accepted words.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g2_divergence/L16143_recognizing_escaping_value_sets/evidence

[[theory/g2_divergence/L16143_recognizing_escaping_value_sets/_index|..]]

[[theory/g2_divergence/L16143_recognizing_escaping_value_sets/evidence/main.py|main.py]]: ...

***

Run from the repository root with

```sh
uv run --no-sync python wiki/theory/g2_divergence/L16143_recognizing_escaping_value_sets/evidence/main.py
```

Allow a few seconds. The program uses exact Python integers,
fractions, and the shared checker. Add `--quick` for shorter
orbits and fewer automata.

For [[theory/g2_divergence/L16143_recognizing_escaping_value_sets/_index|the two time indices]]
start at 27 with $c=-1,1,5$ and six choices of multiplier and
base, including $6^2=2^2\cdot9$. Compare the projected rotation
with direct iteration over 48 steps, or 16 in quick mode. On
each binary octave of index one through 11, or seven in quick
mode, enumerate all parity words for multiplier three and check
the image estimate and upper tail.

For three states in bases two and three and four states in base
two, use an initial rejecting state, a rejecting sink reached
on an initial zero, and the same first interior state for all
initial nonzero digits. Enumerate every interior transition and
every nonempty subset of interior states for acceptance. Compare
short extensions and the two counting inequalities with all words
through twice the state count. Quick mode omits four states.

These are finite steps of the proof. The tests establish neither
a limiting visit frequency nor existence of an escaping orbit.
