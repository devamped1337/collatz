---
name: theory/models_computation/tao_power_rate/L15799_split_paths_from_integer_and_inverse_samples/evidence
desc: |
  Compare rational terminal sites with integer counts
  for every parity word at the chosen length. Test all
  insertions on two integer lifts.
tags: []
sources: []
created: 2026-12-27T03:30:54Z
updated: 2026-12-27T03:30:54Z
---

# theory/models_computation/tao_power_rate/L15799_split_paths_from_integer_and_inverse_samples/evidence

[[theory/models_computation/tao_power_rate/L15799_split_paths_from_integer_and_inverse_samples/_index|..]]

[[theory/models_computation/tao_power_rate/L15799_split_paths_from_integer_and_inverse_samples/evidence/main.py|main.py]]: ...

***

Run from the repository root with Python and the shared
tools. Full mode takes a few seconds.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15799_split_paths_from_integer_and_inverse_samples/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15799_split_paths_from_integer_and_inverse_samples/evidence/main.py --quick
~~~

Use $z=1,\ldots,6$ and all words of length $N=8$,
or $N=6$ in quick mode. Invert the prescribed root
with exact fractions. Check its arrival at $z$, the
starting denominator, and the parity word on an
integer representative modulo $2^N$.

For both parents and every probe of
[[theory/models_computation/tao_power_rate/L15799_split_paths_from_integer_and_inverse_samples/_index|L15799(b)]],
compare integrality by direct rational iteration with
strict positivity of the terminal rank computed on the
integer representative. Check that shifting the
representative by $2^N$ preserves every count and
increases the final site by three to the adjusted count.
Compare counted agreement on the two lifts directly.

The retained sample uses $u>0,D_N>0$ and all components.
Check that it includes probes integral at insertion,
rank zero and strict interior ranks. Count changes
when omitting the subtraction of the lower count and
when omitting the inserted power from the probe count.

| Measurement | Quick | Full |
| --- | ---: | ---: |
| Word and target pairs | 384 | 1,536 |
| Parent and probe comparisons | 6,750 | 35,286 |
| Retained pairs | 117 | 414 |
| Retained neighbor tests | 1,404 | 6,624 |
| Retained power tests | 864 | 4,753 |
| Changes without lower count | 441 | 2,278 |
| Changes without inserted power | 704 | 3,513 |

This checks finite identities in
[[theory/models_computation/tao_power_rate/L15799_split_paths_from_integer_and_inverse_samples/_proof|Sections 1, 2 and 4 of the proof]].
It gives no asymptotic error bound or path convergence.
