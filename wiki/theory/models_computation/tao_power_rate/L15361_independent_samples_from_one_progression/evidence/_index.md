---
name: theory/models_computation/tao_power_rate/L15361_independent_samples_from_one_progression/evidence
desc: |
  Test nested parity words, first arrivals, count thresholds
  and the mass split on finite product laws.
created: 2026-12-26T09:31:04Z
updated: 2026-12-26T09:31:04Z
---

# theory/models_computation/tao_power_rate/L15361_independent_samples_from_one_progression/evidence

[[theory/models_computation/tao_power_rate/L15361_independent_samples_from_one_progression/_index|..]]

[[theory/models_computation/tao_power_rate/L15361_independent_samples_from_one_progression/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15361_independent_samples_from_one_progression/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15361_independent_samples_from_one_progression/evidence/main.py --quick
```

Both modes run all cases. Allow five seconds. The checker uses integers, rational
bounds and the shared tools package. Clock
identities use the coefficients of $1$ and $\log_2 3$.

**Actual orbits.** Take $n=4$, $m=2$ and the smaller coefficient
schedule. At each level take $(b,c)=(4,0),(5,1),(4,7)$ in all
combinations. Check the 16 starts of each resulting octave,
including both possible leftmost indices. Compare each lifted
word with the earlier orbit, and recover both counts and both
tests from the final word. At each lift measure the first hit
of one directly and from the predicted endpoint. Exhausting
20,000 steps in either search fails the check. Compare the
centered times and check the correction product and alternating
tail when the earlier orbit hits one within its copied prefix.

**Count thresholds.** At $L=n=32,64,255,256$ take
$2^{L-1}\le x\le 8\cdot 2^L$ and $D=16L$. For a hypothetical
miss, keep every count satisfying the necessary product bound
with odd numerator multiplier $28/9$. For a hit by $9L$,
maximize the permitted count at each hit date and append the
alternating tail. Check that the threshold $D/8$ separates
the two ranges and that the shift on a miss exceeds $n$.
At the two larger lengths also test the escape threshold
against the least count allowed by the distinct-site product
bound. These checks use inequalities from
[[theory/models_computation/tao_power_rate/L15361_independent_samples_from_one_progression/_proof|the proof of the count tests]].
They require no example of a miss.

**Final clock bands.** At $n=2^{16}$ and levels $0$ through
$4$ on both schedules, use directed bounds for $\log_2 3$
at 64 binary places. Test that the range $9L-2\le J_D\le D$
puts the shift inside the correct band even with error
$n^{5/8}$, and check separation from the next band. For the
split, test both extremes under the illustrative assumptions
$W_D-L\le 3+\log_2(D+1)$ on escape and
$W_D-L\ge 7L/64-8$ on a cycle. The error allowance and the
cycle drift here are examples. No such uniform finite bounds
on actual histories are asserted.

**Finite labels.** Use four labels for visiting one and a
second target, visiting one alone, entering another cycle,
and escaping. Give them respective integer masses
$(1,0,0,0)$, $(0,0,1,2)$ or $(3,2,4,1)$, normalized by their
sum. For $m=1,2,5$ enumerate the product histories through
the last draw. Compare the joint counts of the two detections
with the multinomial law, including the zero-mass cases.
Separate the visitors on the last draw by whether every earlier
draw visits one. This checks the factors $\rho^{m+1}$ at one
and $\rho^m d_a$ at the second target, and the delayed mass
at one. For each final visiting label the checker groups
delayed histories by the position and type of their last
earlier miss. It compares each band mass with the product
formula, leaving all labels before that miss unrestricted.

The product model assumes independent draws. It cannot test
that the progression produces them in the limit. The checks
also do not establish a Gaussian limit, the comparison at
growing moduli, or the existence or absence of any escape
or extra cycle.
