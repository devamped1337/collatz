---
name: theory/models_computation/tao_power_rate/L15401_short_intervals_from_sites/evidence
desc: |
  Check inverse candidates for a site and two entrances
  in finite intervals. Compare the actual signed mass after
  shifting with the error allowed by each observation.
tags: []
sources: []
created: 2026-12-26T08:23:12Z
updated: 2026-12-26T08:23:12Z
---

# theory/models_computation/tao_power_rate/L15401_short_intervals_from_sites/evidence

[[theory/models_computation/tao_power_rate/L15401_short_intervals_from_sites/_index|..]]

[[theory/models_computation/tao_power_rate/L15401_short_intervals_from_sites/evidence/main.py|main.py]]: ...

***

Run from the repository root with

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15401_short_intervals_from_sites/evidence/main.py
```

The full test takes about a second. Add `--quick` to use only
$X=256$. The tests use exact arithmetic and trial division.

## Inverse candidates

Use every integer $x\in(X,2X]$ and the canonical map. In the
[[theory/models_computation/tao_power_rate/L15401_short_intervals_from_sites/_proof|proof]] take
$b=1/4$, $n=\lfloor(\log_\ell X)/(4\gamma)\rfloor$,
$K=X^{3/4}$ and $L=K$. For these finite tests admit all counts
and dates through $n+\ell$ for entrances. Use error allowance
$E=X^{1/2}$ and single-site enlargement $W=X^{5/8}$. For
the pair test keep individual estimates in $[X-E,2X+E]$
before matching them at tolerance $2E$.

The date column counts starts whose true inverse at $n$ has
error at most $E$. The next column counts those among them
with several candidates. Check that the true candidate is kept
and that ambiguity is confined to the endpoint strips. The pair
column counts starts for which both entrances occur by the cap
and both true inverse errors are at most $E$. In those cases
check retention of the true pair and test the bound in (3)
with factor $2+r_0+r_1$ for every other match, where $r_i$
is the ratio of candidate to true inverse multipliers. The last column counts
all such other matches, with multiplicity.

| $X$ | $\ell$ | $m$ | $n$ | Date | Ambiguous | Pair | Other matches |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 256 | 2 | 3 | 9 | 236 | 0 | 102 | 435 |
| 256 | 3 | 2 | 2 | 256 | 49 | 207 | 203 |
| 6561 | 2 | 3 | 15 | 5911 | 0 | 1708 | 2463 |
| 6561 | 3 | 2 | 3 | 6561 | 466 | 5175 | 840 |

## Shifted laws

Let $P_X$ count primes in the interval and put
$w_x=X1_{\{x\ {\rm prime}\}}-P_X$ there, zero elsewhere.
For each observation $H$ take the first available inverse
estimate, using $X$ when none exists. Round to the nearest
integer and clip to $(X,2X]$ to get $\widehat x$. Check
$$
 \sum_z\left|\sum_{h=0}^{L-1}w_{z-h}\right|
 \le L\sum_y\left|\sum_{H(x)=y}w_x\right|
     +2\sum_x |w_x|\min(L,|\widehat x-x|).
$$
Also compare every interior moving sum on the left with a
direct prime count. The finite test uses the capped entrance
symbol even when the true orbit might enter later. It gives
no estimate for the exceptional probability as $X$ grows.
