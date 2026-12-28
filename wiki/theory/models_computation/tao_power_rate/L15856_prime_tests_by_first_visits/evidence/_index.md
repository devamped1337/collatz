---
name: theory/models_computation/tao_power_rate/L15856_prime_tests_by_first_visits/evidence
desc: |
  Test the first-visit score by stopping and restarting
  at a small site. Compare the exact affine step, scale
  window, reciprocal weight, and two special prefixes.
tags: []
sources: []
created: 2026-12-27T02:27:52Z
updated: 2026-12-27T02:27:52Z
---

# theory/models_computation/tao_power_rate/L15856_prime_tests_by_first_visits/evidence

[[theory/models_computation/tao_power_rate/L15856_prime_tests_by_first_visits/_index|..]]

[[theory/models_computation/tao_power_rate/L15856_prime_tests_by_first_visits/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15856_prime_tests_by_first_visits/evidence/main.py
```
or add `--quick`. Both modes use Python integers and
fractions with the shared evidence tools. Allow a few
seconds per run.

For [[theory/models_computation/tao_power_rate/L15856_prime_tests_by_first_visits/_index|L15856]] the lists at $s=8$
both give $\{233\}$. Check the first hit directly and
by continuation from $[1,256]$ at every positive start
through $2^{14}$, only odd starts in quick mode. The
date bound $5(v+1+s)$ suffices since $\gamma>1/5$
and $\theta<2$. Compare the half-open strip with the
single integer date found by bit length. There are
325 negative, 149 tied, and 1786 positive records in
the window, or 112, 56, and 887 on odd starts.

Take every unit class at $1\le d\le7$, $0\le\ell\le2$,
or $d\le4$, $\ell\le1$ in quick mode. Test the progression
at two consecutive inputs and the exact reciprocal weight
before dropping the offset. Check the shift of the height
and excess through ten further steps. Test the opposite
prefix shifts for $1\le s\le32$, through eight in quick
mode. These checks give no prime comparison, limit, or
test of an actual escaping component.
