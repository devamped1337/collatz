---
name: theory/models_computation/tao_power_rate/L15370_random_arrival_profiles/evidence
desc: |
  Check the clipped progression, agreement in both site and
  adjusted count, the deadline shift, the Fourier identities
  on odd classes and the elementary variance constants.
created: 2026-12-26T09:40:41Z
updated: 2026-12-26T09:40:41Z
---

# theory/models_computation/tao_power_rate/L15370_random_arrival_profiles/evidence

[[theory/models_computation/tao_power_rate/L15370_random_arrival_profiles/_index|..]]

[[theory/models_computation/tao_power_rate/L15370_random_arrival_profiles/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15370_random_arrival_profiles/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15370_random_arrival_profiles/evidence/main.py --quick
```

Both modes run the same checks. Allow a few seconds per run.
They use the shared tools package and python-flint with integer,
rational and polynomial arithmetic. No data files are needed.

**Two blocks.** At $n=5$ and $K=5,6$ enumerate every intercept
and all $V$ indices in the sample. For $c=c_0+2^K t$, the range
of $v+t$ moves up by one from $[V,2V)$ exactly when $c_0=0$
and $t>0$. The checker compares direct orbits to the two-block
formula for site and count. On agreement with the row at
$j=D/2$ with offset one it measures the first visit to one
from the original start and the predicted site separately.
A visit search that exceeds 5000 steps fails the check. It
compares the centered times in the basis $1,\log_2 3$ and
requires results on both sides of the central deadline.

For lower exponents 38 through 41 and gaps 0 through 2,
compare the affine rows with offset pairs $(1,2),(2,1),(1,1)$.
Project the lower input to $[2^K,2^{K+1})$ and reconstruct
the higher input by their affine relation. The joint agreement
test must survive this change of representatives. The examples
include agreement in just one coordinate in each direction.
The checker also projects five untranslated rows to one common
word and counts the full binomial laws. For the translated
central row let $J$ be the adjusted count. Its measured moments
must give
$$
 n+4\gamma\operatorname{Var}(J)+n+\theta\mathbb E J=S.
$$

**Fourier sums.** For the
[[theory/models_computation/tao_power_rate/L15370_random_arrival_profiles/clock_bins|clock bin argument]]
the checker reconstructs the image progression of every word
stopping through eight steps at $V=1024$, $H=1,2$. It checks
the scale interval, distinct scales for distinct count and
length pairs, and the binomial bound on the weights.

At $V=64$ use the test $H_1(v)\le30$ centered by its empirical
mean, with the denominator cleared. Use the central deadline
on the representative row for $K=5,c_0=3$ as the other array.
For $M=1,3,5,7$ check every pair of classes and every frequency
at period $8\lceil V/M\rceil$. Reduction modulo the cyclotomic
polynomial checks the transform of the correlation and Parseval
exactly. Summing the padded correlations must recover the direct
sum for every allowed shift.

**Constants and limits.** A rational enclosure of $\log_2 3$
checks the length condition and the bounds on $a_0$, the
coupling loss and the covariance margin in the
[[theory/models_computation/tao_power_rate/L15370_random_arrival_profiles/shared_bits|elementary variance argument]].
These are arithmetic checks on the estimates used there.
The limiting laws, uniform cancellation, coprimality sieve and
positive limiting variance rely on the paper arguments. No
finite computation tests the Brownian limit or determines a
visit density.
