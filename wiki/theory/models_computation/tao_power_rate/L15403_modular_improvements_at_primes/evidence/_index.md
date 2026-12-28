---
name: theory/models_computation/tao_power_rate/L15403_modular_improvements_at_primes/evidence
desc: |
  Test the walk ceiling for improving labels, compare
  prefix counts with reflection, and verify that one
  coupling attains maximal overlap at every strip width.
tags: []
sources: []
created: 2026-12-26T08:23:12Z
updated: 2026-12-26T08:23:12Z
---

# theory/models_computation/tao_power_rate/L15403_modular_improvements_at_primes/evidence

[[theory/models_computation/tao_power_rate/L15403_modular_improvements_at_primes/_index|..]]

[[theory/models_computation/tao_power_rate/L15403_modular_improvements_at_primes/evidence/main.py|main.py]]: ...

***

Run from the repository root with
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15403_modular_improvements_at_primes/evidence/main.py
```
or add `--quick` for smaller ranges. The full run takes
a few seconds locally and the quick run less than one.
All calculations use integers and exact rational arithmetic.

## Prefix selection

For every shorter odd class modulo $2^k$, $1\le k<u$,
enumerate the refinements modulo $2^u$. For every ceiling
$0\le h\le u-k$ count the paths with
$\max_{k\le i\le u}(D_i-D_k)\le h$. Check against the
reflection count of fair endpoints in $[-h,h+1]$ at
length $u-k$. The full run uses $u=12$, the quick run
$u=7$.

Separately take $B=q+1=2^v$ and enumerate odd labels
$x\ge3$ through $q$. Use the exact formula and deadline
of [[theory/models_computation/tao_power_rate/L14438_modulus_threshold_and_required_transitions/_index|L14438]].
Accumulation may stop as soon as the partial sum reaches
the cap since all terms are positive. At $u=5$ check
every improving $x>2^u$ for every $1\le k<u$. Determine
$j$ by $2^{-j-1}Y<x\le2^{-j}Y$ and check (3) in
[the count proof](../_proof.md) without logarithms as
$\max_{k\le i\le u}C_i\le 2^{j+2}P$. Test primes by
trial division. The quick run uses only the first row.

| $v$ | Improving odd labels | Of these prime | Improving odd labels above $32$ |
|---:|---:|---:|---:|
| 10 | 8 | 7 | 1 |
| 12 | 34 | 16 | 21 |
| 14 | 100 | 43 | 87 |

These are finite tests of the necessary condition at
short word lengths. The asymptotic choice of $u$ would
give no bits at these small moduli.

## Simultaneous matching

For $X=2^l$, use the row $x$ on $(X,2X]$ through
$n_0=l-1$. Include the starting interval of length
$2\lfloor\sqrt X\rfloor$ with the last interval shortened,
the terminal site and count, and both strips at every
integer width $0,\ldots,2n_0$. The union of strips determines
each strip since it includes the two extrema. The terminal
record determines the first visit to one or absence as a
mathematical function since $2^{n_0}<X$.

Assign $X$ units of mass to each prime and as many units
as there are primes to each integer. Use the construction
in [Section 5 of the coupling proof](../peaks.md) to pair
these masses. Check both marginal totals at each point
and at every width check the internal mass of the resulting
coupling against the sum of minima computed directly from
the two original class tables. The quick run uses only
the first row. There is a strict gain from coarsening on
each of these samples.

| $X$ | Matched at zero | Matched at full width | Total |
|---:|---:|---:|---:|
| 2048 | 65280 | 65025 | 522240 |
| 4096 | 216688 | 215296 | 1900544 |
| 8192 | 769976 | 760384 | 7143424 |

The checks concern finite identities and selection rules.
They give no error estimates for the prime or integer
hypotheses or the limiting comparisons.
