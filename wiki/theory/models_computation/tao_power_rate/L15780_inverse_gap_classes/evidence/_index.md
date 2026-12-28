---
name: theory/models_computation/tao_power_rate/L15780_inverse_gap_classes/evidence
desc: |
  Compare local posterior weights with full ternary
  classes and count completions of both halves under
  exact and bounded duration.
tags: []
sources: []
created: 2026-12-27T03:23:47Z
updated: 2026-12-27T03:23:47Z
---

# theory/models_computation/tao_power_rate/L15780_inverse_gap_classes/evidence

[[theory/models_computation/tao_power_rate/L15780_inverse_gap_classes/_index|..]]

[[theory/models_computation/tao_power_rate/L15780_inverse_gap_classes/evidence/main.py|main.py]]: ...

***

Run at the repository root with Python and the shared
tools. Allow a few seconds for the full run.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15780_inverse_gap_classes/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15780_inverse_gap_classes/evidence/main.py --quick
~~~

The tests use integers and exact fractions. For every
$3\le s\le13$ (quick mode through 11) and
$\lceil5s/8\rceil\le n<s$, enumerate the sets of $n$
one positions among $s$ letters. Run once with a one
required at position zero and once without that condition.
Both runs must encounter collisions and repeated halves.

For each word form the full record directly from the
positions. Divide the gaps from the right end of the
word into blocks of three with the last possibly shorter.
Use the affine numerator recursion within each block
to check the prescribed local trits. At block length
$l$, sum the geometric law for the first gap by grouping
it modulo $2\cdot3^{l-1}$. This sums the whole infinite
series since $2^{-g}(1+3Y_{l-1})$ modulo $3^l$ is
periodic in $g$ at that period for each remaining block.
Check normalization and use the resulting table to
compute the conditional block probabilities. Sum their
products at each record and check (3) of the
[[theory/models_computation/tao_power_rate/L15780_inverse_gap_classes/_proof|proof]].

Split at $\lfloor n/2\rfloor$ and count completions
of every distinct observed tuple in either half.
Compare both marginal ratios with (5). Counts below
sum over layers and count each half separately.

| Quantity | Quick | Full |
| --- | ---: | ---: |
| Exact duration words | 714 | 2,068 |
| Exact duration records | 709 | 2,050 |
| Bounded duration words | 1,018 | 2,903 |
| Bounded duration records | 729 | 2,078 |
| Marginal ratios per model | 511 | 1,168 |

These checks test the local arithmetic and the two
finite comparisons. They do not prove the entropy
gain, moment estimates or limiting rates.
