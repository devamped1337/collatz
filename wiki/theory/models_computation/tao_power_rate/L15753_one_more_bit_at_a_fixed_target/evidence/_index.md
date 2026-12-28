---
name: theory/models_computation/tao_power_rate/L15753_one_more_bit_at_a_fixed_target/evidence
desc: |
  Certify descent through 65536. Check two-octave
  subtraction, the lifted tree, transport, and the cost
  of finer target classes using exact rational arithmetic.
tags: []
sources: []
created: 2026-12-27T09:59:25Z
updated: 2026-12-27T09:59:25Z
---

# theory/models_computation/tao_power_rate/L15753_one_more_bit_at_a_fixed_target/evidence

[[theory/models_computation/tao_power_rate/L15753_one_more_bit_at_a_fixed_target/_index|..]]

[[theory/models_computation/tao_power_rate/L15753_one_more_bit_at_a_fixed_target/evidence/main.py|main.py]]: ...

***

Run from the repository root with Python and the shared
tools. The full run uses a few seconds of CPU time.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15753_one_more_bit_at_a_fixed_target/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15753_one_more_bit_at_a_fixed_target/evidence/main.py --quick
~~~

## Descent and first visits

For every $2\le x\le65536$, take shortcut steps until
the first value below $x$. Require all 65535 strict drops
within 135 steps and the maximum first drop date equal
to 135. By induction all these starts reach one. This
integer check supplies the exclusion used in
[[theory/models_computation/tao_power_rate/L15753_one_more_bit_at_a_fixed_target/_proof|§5 of the proof]].

In both modes count first visits to $5$ and $85$ through
$1024$, through $256$, and directly on $(256,1024]$.
Use the observed visit fractions at the two upper cutoffs
to convert the conditional mass on each date into the
fraction of all starts at that cutoff. Check that combining
the resulting probabilities with coefficients $4/3,-1/3$
gives the direct fraction. Both targets have visitors and
nonvisitors through each cutoff. This tests the finite
normalization underlying (4), not the limiting amplitude.

## Finite transfer

Use depths $r=8$ in quick mode and $r=10$ in full mode.
For $z=1,2,4,5,7,13,17,19,23,31$ propagate the indicator
of every shell $1\le i<r$. Check its exact support until
the differing bit disappears, the upper bound from
each odd representative, and the change in the defect
after adding the sum of its first $i$ iterates. All
weights use rational arithmetic.

For the same targets and every $3\le\ell\le r$ with
$2^{\ell-1}>z+1$, use $X=2^{r-3}$ to test the finite
identities of §3. The identities allow these smaller
rings independently of the asymptotic choice $r=5K$.
Generate the avoiding continuation until its suffix
repeats and check the boundary between repeated blocks.
Recover the root from its parity bits. At every ring
row check the joint transport of all unit sources with
$h\le r-\ell$ against their allowance.

For later first hits, identify common original vertices,
check their lifts and weights, and sum the lowered rows
as a coefficient vector. Only the root may remain.
Exclude the edge out of the root also when it is periodic.
For each test, subtract the number of distinct lifted
residues from the number of tree vertices. The sum appears
in the Repeated lifts row. Edges into late visitors counts
the edges whose endpoint is itself a sampled late visitor.

| Count | Quick | Full |
| --- | ---: | ---: |
| Shells | 70 | 90 |
| Early visitors | 71 | 120 |
| Late visitors | 561 | 3599 |
| Repeated lifts | 174 | 201 |
| Edges into late visitors | 475 | 3110 |

No run evaluates the large optimization problems or
tests a hypothetical extra cycle or escape. The limiting
signs and the timing correction use the paper argument.
