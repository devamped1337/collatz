---
name: theory/models_computation/tao_power_rate/L15792_positive_first_integers_on_inverse_paths/evidence
desc: |
  Check rational predecessors and the intercept
  updates in both directions. Sum the geometric
  gap law exactly on small ternary grids.
tags: []
sources: []
created: 2026-12-27T03:30:54Z
updated: 2026-12-27T03:30:54Z
---

# theory/models_computation/tao_power_rate/L15792_positive_first_integers_on_inverse_paths/evidence

[[theory/models_computation/tao_power_rate/L15792_positive_first_integers_on_inverse_paths/_index|..]]

[[theory/models_computation/tao_power_rate/L15792_positive_first_integers_on_inverse_paths/evidence/main.py|main.py]]: ...

***

Run from the repository root with Python and the shared
tools. The full sample took about one second.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15792_positive_first_integers_on_inverse_paths/evidence/main.py
~~~

Use the notation of the [[theory/models_computation/tao_power_rate/L15792_positive_first_integers_on_inverse_paths/_proof|proof]].
The option `--quick` reduces both depths.

| Sample | Quick | Full |
| --- | ---: | ---: |
| Word length | 5 | 8 |
| Word, endpoint and map triples | 384 | 3,072 |
| Maximum level | 3 | 5 |
| Ordered transitions | 162 | 1,462 |

Use every word with endpoints $1,1/3,7/9$ and the maps
$3u,u/3+1,u-4,9u+1/9$. Reconstruct the predecessor and
compare with the integer representative of its binary
residue. Check uniqueness of the word, its forward
bits, the endpoint and equality of the affine intercept
at every date.

For (9) test $-3^d\le A\le3^d$ and lower inputs $4/3$
and $7/3$. Check the fair signed increments, forward
and incoming formulas and divisibility condition,
stopping the incoming check at a tie.

For each positive depth $d$ through the maximum compute
$R_d$ from $R_{d-1}$ by grouping the first geometric
gap modulo $2\cdot3^{d-1}$, a period of the powers
of two modulo $3^d$. Check the direct first bit
decomposition at every address and the total mass.
These finite identities do not test asymptotic errors.
