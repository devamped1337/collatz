---
name: theory/models_computation/tao_power_rate/L16047_refining_a_neighboring_disagreement/evidence
desc: |
  Test the parent reversal path, inverse offset counts,
  endpoint identities and finite grid states.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16047_refining_a_neighboring_disagreement/evidence

[[theory/models_computation/tao_power_rate/L16047_refining_a_neighboring_disagreement/_index|..]]

[[theory/models_computation/tao_power_rate/L16047_refining_a_neighboring_disagreement/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16047_refining_a_neighboring_disagreement/evidence/main.py
```
or add `--quick`. Both modes use exact integers and
the shared checking tools. Allow a few seconds.

For [[theory/models_computation/tao_power_rate/L16047_refining_a_neighboring_disagreement/_index|L16047]]
start at the ordered parent state $(1,1)$ with lower
site $64\le x<128$. Exactly one lower site follows the
prescribed six parities. Check every intermediate gap
and intercept by iterating the two actual sites.

For $k=1,\ldots,4$ (quick through 3) take both
$t=12k+1$ and $t=18k+2$ with $d=2t$. These finite
choices test the identities independently of the
asymptotic constant $C$. Construct all $4^k$ and $6^k$
offsets respectively. Check disjointness, the target
and bounds on the right row by direct iteration.
Test the endpoint formulas for $n=2^k w-1$ at $w=4,7$.
Finally compare the unrestricted grid state recursion
with the actual counts and sites of every half-open
offset at depths zero through 11 (quick 8).

| Mode | Selected per period | Intervals | Grid words |
| --- | ---: | ---: | ---: |
| Quick | 1 | 342 | 511 |
| Full | 1 | 1894 | 4095 |

These tests do not estimate any limiting probability
or verify the moving arithmetic mark law.
