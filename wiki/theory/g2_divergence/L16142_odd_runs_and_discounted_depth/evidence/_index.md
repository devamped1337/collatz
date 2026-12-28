---
name: theory/g2_divergence/L16142_odd_runs_and_discounted_depth/evidence
desc: |
  Check the odd runs, both choices of correction at every
  tested bit, the two parity words and the resulting exact
  discounted maxima. Use integer powers to bound the tail.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g2_divergence/L16142_odd_runs_and_discounted_depth/evidence

[[theory/g2_divergence/L16142_odd_runs_and_discounted_depth/_index|..]]

[[theory/g2_divergence/L16142_odd_runs_and_discounted_depth/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L16142_odd_runs_and_discounted_depth/evidence/main.py
~~~

Both modes take a few seconds or less. The full run tests
$1\le k\le40$ and $r=2/3,3/5,1,5/2$. Add `--quick` for
$1\le k\le10$ and $r=2/3,3/5$.

For each $k$ check the whole trajectory through the first
even site from $2^k-1$. For both signs, also including $k=0$,
follow the successor rule in Section 2 of the
[proof](../_proof.md) for forty steps from $3\cdot 2^{k+1}-1$.
Check growth, the residues, and the changes of the witness
$v_2(x+1)$, requiring both corrected and ordinary steps.

Lift the starting residue for each word of Section 3 one
parity at a time, then replay the trajectory directly. For
$r=p/q$ the first word uses the least $M$ such that
$2^{pM}\ge 3^{qk}2^{2q}$. Compare both endpoint maxima on
the initial $k$ steps with their predicted difference.
Also test the maximum at $2^k$.

For an exact maximum let $b$ be the current greatest value
of $q\,v_2(T^i x+1)-pi$ through time $j$. Stop once
$$
 2^{b+pj}\ge(T^j x+1)^q.
$$
Indeed $3^q<2^{p+q}$, so the right side grows by a factor
strictly less than $2^p$ per step. This bounds every future
term by $b$ and ensures termination. The tests do not
establish any universal obstruction or limit.
