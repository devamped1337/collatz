---
name: theory/models_computation/tao_power_rate/L16057_shrinking_arcs_of_the_escape_test/evidence
desc: |
  Force repeated residues with a binary lift. Test the
  propagation of the full congruence and parity period,
  and compare two counts with a smoothed difference.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16057_shrinking_arcs_of_the_escape_test/evidence

[[theory/models_computation/tao_power_rate/L16057_shrinking_arcs_of_the_escape_test/_index|..]]

[[theory/models_computation/tao_power_rate/L16057_shrinking_arcs_of_the_escape_test/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16057_shrinking_arcs_of_the_escape_test/evidence/main.py
```

Both modes take about a second using Python integers and
the repository tools. For $2\le L\le8$ (through 5 with
`--quick`), let $k=3L+5$. For each seed $1\le v\le2^L$
and dates $0\le i<j<L$ with at least one intervening
odd departure, solve for the least $m\ge0$ making the
sites at $i,j$ from $v+2^L m$ agree modulo $3^k$, when
possible. The sites are affine in $m$, with the common
power of three in the slope difference factored off before
inversion.

For each lift check all repeated pairs in the unit part
through its last index with a later copy. Test full
residues up to that index and departure bits strictly
before it, as in [[theory/models_computation/tao_power_rate/L16057_shrinking_arcs_of_the_escape_test/_proof|Section 1]].
There are 6342 lifts, 1905 with such a repeated pair,
or 268 and 93 in quick mode. Through length 5 (4 in
quick mode) also test the two-window cancellation of
Section 2 at widths $1,2,3$ for every tested coordinate
present, including windows crossing the ends.

These are checks of finite steps. They do not test the
existence of an escaping start, the asymptotic bounds,
or the limiting constants.
