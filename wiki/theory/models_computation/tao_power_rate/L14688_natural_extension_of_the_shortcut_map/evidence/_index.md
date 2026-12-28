---
name: theory/models_computation/tao_power_rate/L14688_natural_extension_of_the_shortcut_map/evidence
desc: |
  Exact checks of the finite identities of the skew product, of
  freeness on short words, and of the shortest two pasts with one
  value.
tags: []
sources: []
created: 2026-12-24T10:41:11Z
updated: 2026-12-26T02:29:55Z
---

# theory/models_computation/tao_power_rate/L14688_natural_extension_of_the_shortcut_map/evidence

[[theory/models_computation/tao_power_rate/L14688_natural_extension_of_the_shortcut_map/_index|..]]

[[theory/models_computation/tao_power_rate/L14688_natural_extension_of_the_shortcut_map/evidence/main.py|main.py]]: ...

***

Run from the repository root. The run takes a few seconds.

~~~sh
nice -n 19 uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14688_natural_extension_of_the_shortcut_map/evidence/main.py
~~~

The [program](main.py) uses integers and fractions only. It checks
the following on finite ranges.

* All 16382 nonempty words of length at most 13 give distinct affine
  maps. The parities of $g_w^{-1}(0)$ spell each word backwards, and
  $g_w(0)$ is the sum over its ones.
* Six steps of $\widehat T$ from each integer $-40\le x\le40$ and
  each past of length at most 6 prepend the parities of the orbit.
  Given the parity used at that step, the inverse formula recovers
  both input coordinates.
* One step maps residues modulo $2^{m+1}$ with pasts of length $l$
  bijectively to residues modulo $2^m$ with pasts of length $l+1$,
  for $m\le7$ and $l\le6$.
* The branches do not commute, and the signs of the three mean
  logarithms are as stated.
* The pasts $10001$ and $00111$ have the value $19/32$, the example
  that the card quotes. No other two words of length at most 5 that
  end in a one share a value.

With `--quick` the words are shorter. Almost sure recovery of the
past, the invariant events and the entropy are limit statements. The
program does not test them.
