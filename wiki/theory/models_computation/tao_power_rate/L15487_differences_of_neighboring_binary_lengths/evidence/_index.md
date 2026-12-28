---
name: theory/models_computation/tao_power_rate/L15487_differences_of_neighboring_binary_lengths/evidence
desc: |
  Check the plateau and product bound on four octaves.
  Integrate over the angle exactly for 165 measures of
  three possible marks and compare the three-phase identity.
tags: []
sources: []
created: 2026-12-26T08:44:06Z
updated: 2026-12-26T08:44:06Z
---

# theory/models_computation/tao_power_rate/L15487_differences_of_neighboring_binary_lengths/evidence

[[theory/models_computation/tao_power_rate/L15487_differences_of_neighboring_binary_lengths/_index|..]]

[[theory/models_computation/tao_power_rate/L15487_differences_of_neighboring_binary_lengths/evidence/main.py|main.py]]: ...

***

Use the repository environment, the standard library and
the repository checker. Run from the root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15487_differences_of_neighboring_binary_lengths/evidence/main.py
```
or add `--quick`. Both modes took less than one second.

For $X=15,128,1024,4096$ take every $X\le y\le2X$ to
include the final neighbor. This gives 5,267 rows.
The quick run uses the first two octaves and 145 rows.
Use integer comparison of $4^j$ with $X3^j$ to find
$j=\lfloor B/c\rfloor$. For each index from zero to $j$
compare the plateau of the lifted lengths with the site
two odd steps later on a separate odd trajectory.
At $j$ check the product bound and the length threshold
on every row without a plateau whose preceding odd inputs
are distinct. These are finite checks of the
[[theory/models_computation/tao_power_rate/L15487_differences_of_neighboring_binary_lengths/tests|length tests]].

For the [[theory/models_computation/tao_power_rate/L15487_differences_of_neighboring_binary_lengths/increments|increment calculation]]
take $2^r\in\{1,13/12,7/6\}$.
Try all 165 nonnegative triples of masses in multiples
of $1/8$ totaling at most one. The quick run takes the
20 triples in multiples of $1/3$. These are test measures,
with no claim that any of them represents escaping starts.
For each of $2^s=1,8/7,4/3$ use uniform $u=2^t$ on
$[1,2)$. The rational breakpoints where the floors of
$\log(2^{s+r}u)$ and $\log(3\cdot2^{s+r}u)$ change give
the exact mean increment. Sum directly over pairs and
compare with the signed measure formula, the three-phase
identity and the lower bound on the first phase difference.
Use uncentered increments since the common centering cancels.
Check also the angle factor $2(e-\kappa)$ in the test at
one count.

These checks do not repeat the full product certification,
establish any asymptotic, or determine the component masses.
