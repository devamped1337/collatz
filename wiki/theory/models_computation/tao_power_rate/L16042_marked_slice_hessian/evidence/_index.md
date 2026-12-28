---
name: theory/models_computation/tao_power_rate/L16042_marked_slice_hessian/evidence
desc: |
  Enumerate uniform subsets and evaluate positive directions
  and pair correlations for mixtures of fair trial lengths.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16042_marked_slice_hessian/evidence

[[theory/models_computation/tao_power_rate/L16042_marked_slice_hessian/_index|..]]

[[theory/models_computation/tao_power_rate/L16042_marked_slice_hessian/evidence/main.py|main.py]]: ...

***

Run from the repository root with

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16042_marked_slice_hessian/evidence/main.py
```

or add `--quick`. Allow a few seconds. The calculations use
integers and exact fractions with the standard library and
the repository harness.

Enumerate every $m$-subset for $2\le m\le5$ (quick mode
through 3) and $2m\le L\le2m+4$. Check the conditional mean
of the interval count, the Hessian form for the vector
$d_i=(i\bmod 5)-2$, and Jensen's inequality with the diagonal
restored, as in the
[[theory/models_computation/tao_power_rate/L16042_marked_slice_hessian/_proof|proof]].

For $(s,b)=(64,2),(144,3),(256,4)$ (quick mode only the first)
put $m=s^2$ and mix the uniform subsets for $2m\le L\le2m+s$
with masses proportional to $2^{-L}\binom Lm$. Compute these
by successive ratios. Take $b$ consecutive blocks starting
at position $2m$ with half-length $\lfloor s/(2b)\rfloor$.
On the block vectors of §2 the conditional Hessian form has
diagonal entries
$$
 \frac{m(m-1)}{L(L-1)}
 \left(\left(\sum_{i\le L}d_i\right)^2-\sum_{i\le L}d_i^2\right).
$$
Mixed entries vanish because at most one block has nonzero
partial sum and the supports are disjoint. Test positivity of
each mixed-law diagonal entry and positive inclusion covariance
of positions $2m+s/2$ and $2m+s/2+1$.

These mixtures isolate the varying trial length. They do not
include the varying strict-arrival weights, the other starts,
or the full Hessian of either integer map. The asymptotic
claim rests on the proof.
