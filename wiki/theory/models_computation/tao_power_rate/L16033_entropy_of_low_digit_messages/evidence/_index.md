---
name: theory/models_computation/tao_power_rate/L16033_entropy_of_low_digit_messages/evidence
desc: |
  Test recovery from the site residue and the end of
  the word, injectivity of the ordered intercept, and
  the prediction identity for visiting five.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16033_entropy_of_low_digit_messages/evidence

[[theory/models_computation/tao_power_rate/L16033_entropy_of_low_digit_messages/_index|..]]

[[theory/models_computation/tao_power_rate/L16033_entropy_of_low_digit_messages/evidence/main.py|main.py]]: ...

***

From the repository root run
~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16033_entropy_of_low_digit_messages/evidence/main.py
~~~
Allow a few seconds. The checks for
[[theory/models_computation/tao_power_rate/L16033_entropy_of_low_digit_messages/_index|L16033]]
use Python integers, rational arithmetic, and the shared
checker. Include low words of lengths one through seven,
or through four with `--quick`.

At every cut of every low word, require the site there
to be uniquely determined by its residue, prefix count,
remaining bits, and final site. Include cases with more
than one site per reduced state. For each second record
and first count, check that distinct first sites have
distinct ordered intercepts.

For every five-bit high word, compute the mark of ever
visiting five, zero at zero. Stop at five or at a site
at most one, failing if unresolved within the loop.
Compare squared error at the conditional mean with
half the average squared difference on each message
class. Test a constant message, the count, the full
record, and the count with the upper bits. When the
high word exceeds five, also compare with the mark
at the lifted site and check zero conditional error
for the full record.

These tests concern finite identities. They give no
estimate of the limiting metric, the asymptotic errors,
or optimal state entropies.
