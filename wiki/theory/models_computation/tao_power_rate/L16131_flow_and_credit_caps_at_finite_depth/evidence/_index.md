---
name: theory/models_computation/tao_power_rate/L16131_flow_and_credit_caps_at_finite_depth/evidence
desc: |
  Compare the recursive feasible endpoints and all cost
  slopes with a direct allocation in order of marginal
  price. Check cuts and balances for moving rate caps.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16131_flow_and_credit_caps_at_finite_depth/evidence

[[theory/models_computation/tao_power_rate/L16131_flow_and_credit_caps_at_finite_depth/_index|..]]

[[theory/models_computation/tao_power_rate/L16131_flow_and_credit_caps_at_finite_depth/evidence/main.py|main.py]]: ...

***

Run from the repository root with

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16131_flow_and_credit_caps_at_finite_depth/evidence/main.py
~~~

Both modes use exact integer and rational arithmetic and the
repository tools. They take a few seconds or less.

Use depths one through four, maximum inverse gaps six and
nine, $a=0,1/2,1$, and credit caps $0,1/3,3$. Quick mode
uses depths through three and maximum gap six. For every
internal unit compare the full list of breakpoints, including
the endpoint, in [Section 7 of the proof](../_proof.md)
with separate allocation of the child rate intervals in
order of their marginal cost. The full test has $72$ root
profiles, the quick test $27$.

For [[theory/models_computation/tao_power_rate/L16131_flow_and_credit_caps_at_finite_depth/_index|the upward construction (3)]]
use bounds $(i+1)/2$ at positive depths and the same small
gap limits. Check that each rate has a supporting cut of
that mass after division by the site, and each credit
equals the net cost on the prefix continuing at positive
credit. Check the flow and budget inequalities.

These are finite truncated trees. The tests do not bound
the losses from truncation, prove the asymptotic growth
orders, or determine the root density.
