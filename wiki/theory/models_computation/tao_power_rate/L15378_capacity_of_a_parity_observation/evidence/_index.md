---
name: theory/models_computation/tao_power_rate/L15378_capacity_of_a_parity_observation/evidence
desc: |
  Check the count thresholds and guide calculations, two noisy
  observation laws and the trit comparison after a raw prefix.
created: 2026-12-26T10:10:56Z
updated: 2026-12-26T10:10:56Z
---

# theory/models_computation/tao_power_rate/L15378_capacity_of_a_parity_observation/evidence

[[theory/models_computation/tao_power_rate/L15378_capacity_of_a_parity_observation/_index|..]]

[[theory/models_computation/tao_power_rate/L15378_capacity_of_a_parity_observation/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15378_capacity_of_a_parity_observation/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15378_capacity_of_a_parity_observation/evidence/main.py --quick
~~~

Both modes run the full check. Allow a few seconds with the
shared tools package. All arithmetic uses integers and fractions.
There are no external input files.

## Information costs

The checker compares the two integer products for the count
threshold at 14 and 15, checks the one-bit cutoffs and tests
a deterministic example at equality. For $0\le j\le8$ take
respectively $11,2,0,7,0,2,2,5,3$ classes of size $3^j$.
The sizes sum to $2^{15}$. Weighting each size by $j$ gives
$15\cdot2^{14}$, so the mean conditional word entropy is
$15(\log_2 3)/2$.

For the guide, the program enumerates all pairs of input and
guide bits from each initial state. It checks the products of
the four growth factors, the information allowance at length
8192 and the spare rate for one bit in 153. It also computes
the trace and determinant of the Gram matrices for the four
shifts allowing transitions between two consecutive counts.

For two independent readings of one bit, each flipped with
probability $1/3$, the joint output masses are $(5,4,4,5)/18$.
The sum of the two information costs is
$2(5/3-\log_2 3)<\gamma$ since $3^9>2^{14}$. Over three dates
the checker enumerates all 64 output strings. For inputs
$000,011,111$ it tests the likelihood sums and the union bound
on the event that at least one likelihood ratio exceeds four.

## Trit transport

For $q=-1,1,5,7$ and $c=0,1,2$, start with the $2^{c+10}$
consecutive integers beginning at $-2^{c+9}-5$. Retain the
first $c$ parities. For each of the two following five-bit
blocks report its count and its first bit flipped independently
with probability $1/3$. These short count reports exceed the
threshold. They test the finite identity used in the
[[theory/models_computation/tao_power_rate/L15378_capacity_of_a_parity_observation/_proof|restart proof]].

The program checks the parity bijection, the affine endpoint
formula and the prediction loss on each complete period.
For each raw prefix of count $k$, it groups the predicted
input trit by the reports and predicted site. It compares
the mean squared character and total variation from an
independent uniform trit against a separate enumeration of
the ten-bit suffix. In the latter computation, for suffix
count $j$ the trit is at position $j+k+1$ of the suffix
offset, given all lower trits and the reports. The program
also checks the cost of restoring the actual site and trit.

The calculations do not construct a guide list of length
sufficient for all 8192-bit words. They do not prove entropy
growth, the stopped couplings, the critical normal bound or
the estimates uniform over channels.
