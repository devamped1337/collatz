---
name: theory/models_computation/tao_power_rate/L15360_timed_arrivals_at_sparse_moduli/evidence
desc: |
  Check line lattices and Fourier energies, enumerate signed lifts
  in full octaves, and bound the arithmetic margins at both scales.
created: 2026-12-26T09:00:30Z
updated: 2026-12-26T09:00:30Z
---

# theory/models_computation/tao_power_rate/L15360_timed_arrivals_at_sparse_moduli/evidence

[[theory/models_computation/tao_power_rate/L15360_timed_arrivals_at_sparse_moduli/_index|..]]

[[theory/models_computation/tao_power_rate/L15360_timed_arrivals_at_sparse_moduli/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15360_timed_arrivals_at_sparse_moduli/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15360_timed_arrivals_at_sparse_moduli/evidence/main.py --quick
```

Both modes run all cases. Allow a few seconds. The checker uses
integers, rational numbers and the shared tools package. The
logarithm of three uses directed bounds at 64 binary places.

**Lines.** For $(B,V)=(3,5),(5,8),(9,4)$, take all pairs
$v<w$ of indices. Enumerate the parameter box and independently
recover its image by the congruence and the two strip bounds.
This includes a nonintegral upper endpoint for $c$. Check the
multiplicities of reduced frequencies and the circular spacing
within each dyadic block. For one integer row per box, compute
the sum of Fourier energies in two ways. Fold by residue classes,
then compare with the sum over differences using only primitive
roots at each order. The latter sum uses divisor subtraction, so
no numerical roots of unity enter.

**Lifts.** Take every intercept $0\le c<bV/8$ and every member
of its class in the octave for the following $(n,D,b)$.

$$
 (4,7,16),\quad (6,20,8),\quad (4,23,1),\quad
 (4,64,5),\quad (5,80,7).
$$

These small examples test indexing and lifting. They need not
follow the asymptotic parameter schedules. The checker compares
the positive orbit with the reflected word from $v$, verifies
the negative count bound and the endpoint, and tests the image
stride for intercept steps $1,2,6,12$ in the common inner half.
For the two composite Mersenne numbers with exponents 11 and 23
it checks the orders at their factors, the count of excluded
intercepts against the union bound, and residue injection.

**Scales.** At $C=2^{27},2^{200}$ and $n=32,128$, test the
endpoints of the exponent range for the prescribed modulus,
the elementary comparison constant and the time margin. For
$D=4096,65536$ and $\delta=1/32,1/8,3/16$, check the floor in
$n$, the positive margin in (7) of the
[[theory/models_computation/tao_power_rate/L15360_timed_arrivals_at_sparse_moduli/_proof|arrival proof]],
and upper and lower bounds on the modulus exponent around
$1/(1+\gamma-\delta)$. This calculation uses bit lengths
without generating the corresponding samples.

No finite check tests convergence, uniformity over arrays,
the Subspace Theorem comparison, or any limiting visitor mass.
Those steps depend on the arguments and inputs in the proof.
