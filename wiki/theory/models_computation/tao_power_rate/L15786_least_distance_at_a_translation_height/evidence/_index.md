---
name: theory/models_computation/tao_power_rate/L15786_least_distance_at_a_translation_height/evidence
desc: |
  Check the common prefix and the signed gap after a
  rational shift. Test the nearest integer recurrence
  on both sides of the activity threshold.
tags: []
sources: []
created: 2026-12-27T03:28:03Z
updated: 2026-12-27T03:28:03Z
---

# theory/models_computation/tao_power_rate/L15786_least_distance_at_a_translation_height/evidence

[[theory/models_computation/tao_power_rate/L15786_least_distance_at_a_translation_height/_index|..]]

[[theory/models_computation/tao_power_rate/L15786_least_distance_at_a_translation_height/evidence/main.py|main.py]]: ...

***

Run from the repository root with Python and the shared
tools. The full run takes about two seconds.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15786_least_distance_at_a_translation_height/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15786_least_distance_at_a_translation_height/evidence/main.py --quick
~~~

These checks use exact integers for two steps of the
[[theory/models_computation/tao_power_rate/L15786_least_distance_at_a_translation_height/_proof|proof]].
They give no asymptotic estimate or check of the Subspace
Theorem.

## Rational translations

Use $r=2^d c/3^b$ for $1\le d\le7$, $0\le b\le5$,
$c\in\{\pm1,\pm3,\pm5\}$. Quick mode stops at $d=4$
and $b=3$. For every initial residue modulo $2^{d+4}$,
iterate with denominator $3^b$ and compare the word
to the integer lift. Check equality of both prefixes
and the exact residual displacement $c3^{P-b}$ given
the prefix count $P$. Compare the joint counts of $P$
and the signed gap four letters later to a separate
enumeration on 16 fresh residues with the binomial
multiplicity at $P$. Both signs of $P-b$ occur.

## Approximation intervals

Take $1\le K\le1024$ (64 in quick mode), $-3\le v\le3$
and $\max(1,-v)\le s\le16$. For $a=K,K+1/2$ round
$a3^{s+v}/4^s$ to the nearest integer $m_s$. Whenever
two consecutive errors are strictly below $1/16$ in
absolute value, require $4m_{s+1}=3m_s$. Count exact
thresholds separately. The tests include zero and
nonzero records.

| Check | Quick | Full |
| --- | ---: | ---: |
| Starts with shift | 11,520 | 146,304 |
| Prefix count classes | 336 | 1,260 |
| Consecutive pairs | 1,413 | 6,766 |
| Nonzero pairs | 220 | 5,377 |
| Exact thresholds | 67 | 1,068 |
