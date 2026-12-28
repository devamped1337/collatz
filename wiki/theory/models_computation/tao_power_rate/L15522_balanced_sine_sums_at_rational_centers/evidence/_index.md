---
name: theory/models_computation/tao_power_rate/L15522_balanced_sine_sums_at_rational_centers/evidence
desc: |
  Enumerate the centered signed numerators by two methods.
  Check prefix lifting, the six phases at one seventh, and
  both word multiplicities on dyadic grids.
tags: []
sources: []
created: 2026-12-26T11:32:34Z
updated: 2026-12-26T11:32:34Z
---

# theory/models_computation/tao_power_rate/L15522_balanced_sine_sums_at_rational_centers/evidence

[[theory/models_computation/tao_power_rate/L15522_balanced_sine_sums_at_rational_centers/_index|..]]

[[theory/models_computation/tao_power_rate/L15522_balanced_sine_sums_at_rational_centers/evidence/main.py|main.py]]: ...

***

Run from the repository root with the repository environment.
~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15522_balanced_sine_sums_at_rational_centers/evidence/main.py
~~~
Add `--quick` for the reduced ranges. Both runs take a few
seconds or less. All computations use exact integers.

## Centered representatives

The full run uses $q=1,5,7,25$, $1\le k\le4$, $i+h<k$,
and every numerator allowed in
[[theory/models_computation/tao_power_rate/L15522_balanced_sine_sums_at_rational_centers/_index|the statement]].
The quick run uses $q=1,7$ and $1\le k\le3$. The full run
checks $2356$ choices of $(q,k,i,h,a)$ and $126542$ word
representatives. The quick run checks $161$ choices and
$2604$ representatives.

One enumeration computes the initial residue of every
balanced word from the affine formula, then chooses the
centered lift. The other iterates every integer in the
half-open interval of length $3^h q\,2^{2k}$ and applies the
initial and terminal conditions of the
[[theory/models_computation/tao_power_rate/L15522_balanced_sine_sums_at_rational_centers/_proof|proof of (5)]]
before the change of cutoff. The program checks equality
of the two sets, their sizes, the exclusion of zero, and
the number of passing sites of each terminal test over
one period.

For $1\le h\le3$ the program also generates all prefixes
ending in the $h$-th one at step $t\le9$ ($t\le6$ in quick
mode), over the same offsets. This gives $516$ choices of
offset and prefix, or $82$ in quick mode. For each it lifts
$y=-3,-1,0,1,3$ and compares the prescribed prefix and
three further steps with direct iteration, including the
terminal site at each cut.

## Cycles and labels

Both runs check the possible minima and the balanced lap
at offset seven, a negative start entering that lap, and
the numbers of passing sites in the six phases at $1/7$.

At every depth $1\le i\le13$ ($i\le8$ in quick mode)
enumerate all words and both labels. Compare each count
with the inverse count tests and check the bound on the
sum of differences by the number of mismatches between
consecutive starts. At depth three the values of $2M_3$
in residue order are $2,3,2,1,2,1,2,3$.

The program does not evaluate the sine kernel, prove
the error estimates, determine the basin densities, or
test the limiting distributions.
