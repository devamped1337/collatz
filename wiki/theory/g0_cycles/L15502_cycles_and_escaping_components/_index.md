---
name: theory/g0_cycles/L15502_cycles_and_escaping_components
desc: |
  The binary margins of all extra cycles together with
  the maximal logarithmic corrections in all escaping
  components sum to less than 0.136923. This bounds the
  iterated meeting product below 3/2. Equality to 4/3
  remains open.
tags: []
sources: []
id: L15502
statement: |
  Use T(2v)=v, T(2v+1)=3v+2 on positive integers.
  For a nonnegative function g let B(g) sum g over all sites
  on cycles other than {1,2}, each site once, plus
  sum_E sup_(x in E) sum_(i>=0) g(T^i x), where E ranges
  over weak components of T without a cycle. Put
  u(x)=[x odd]/x, h(x)=[x odd] ln(1+1/(3x)), v(x)=1/x.
  Then B(h)<=B(u)/3<=0.094887314728, B(h)/ln 2<0.136923,
  and B(v)<0.379550. Each cycle of least period n with
  K odd sites contributes n-K log_2 3 to B(h)/ln 2.
  The iterated meeting product of L13827(2), taking the
  meeting cutoff to infinity first, is at most
  (4/3) exp(0.094887314728)<3/2. [map: shortcut T]
status: proved
tier: 0
depends_on: [L13496, L13827, L14485]
created: 2026-12-26T08:57:07Z
updated: 2026-12-26T09:05:11Z
---

# theory/g0_cycles/L15502_cycles_and_escaping_components

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L15502_cycles_and_escaping_components/_proof|_proof]]: Bound the odd reciprocal sum by minimizing over blocks.
For four residues the majorant agrees at each parity
word. A backward recurrence and an injective image
count bound the sum over all selected paths.

[[theory/g0_cycles/L15502_cycles_and_escaping_components/evidence/_index|evidence/]]: Check the potential table, compare short words with
unrounded prefix maxima, and sum all 519 shells
using cumulative counts on an integer grid.

***

**The extra cycles and the largest correction on a path
in each escaping component contribute less than $0.136923$
in total, in binary logarithms.**

## Statement

Use $T(2v)=v$, $T(2v+1)=3v+2$ on the positive integers.
Let $C$ run over cycles other than $\{1,2\}$, each once,
and $E$ over weak components without a cycle. For $g\ge0$
write
$$
 B(g)=\sum_C\sum_{x\in C}g(x)
   +\sum_E\sup_{x\in E}\sum_{i\ge0}g(T^i x).
$$
In particular the supremum includes starts divisible by
three. Put
$$
 u(x)=\frac{\mathbf1_{x\ {\rm odd}}}{x},\qquad
 h(x)=\mathbf1_{x\ {\rm odd}}\ln(1+1/(3x)),\qquad
 v(x)=1/x.
$$
With $d=0.094887314728$,
$$
 B(h)\le B(u)/3\le d,\qquad
 B(h)/\ln 2<0.136923,\qquad B(v)<0.379550.
$$
Each cycle of least period $n$ with $K$ odd sites
contributes $n-K\log_2 3$ to $B(h)/\ln 2$. Also, for
the meeting product of
[[theory/models_computation/tao_power_rate/L13827_product_of_meeting_ratios/_index|L13827 (2)]],
$$
 \lim_{A\to\infty}\lim_{N\to\infty}P(A,N)
 \le (4/3)\exp(d)<3/2.
$$
Here $N$ bounds the meeting data and $A$ bounds the starts
whose factors are multiplied.

## What it says

One bound applies to every selection of a single path in
each escaping component together with every extra cycle.
A minimum over short blocks bounds the odd reciprocals.
On an infinite path the initial potential also pays for
an odd step omitted to reach a unit modulo three.

## What it does not give

Different paths in the same escaping component may meet.
The bound does not sum their costs separately. It leaves
room for both escape and extra cycles. The meeting product
would have to be at most $4/3$ to conclude convergence.

## What was on file and what is new

[[theory/g0_cycles/L13628_unconditional_cycle_margin_and_union_upgrade/_index|L13628 (1a)]]
gives a cycle margin below $0.99254$ using descent below
$2^{24}$. The
[[research/g0_cycles/cycle_margin_block_balances/_index|block balance argument]]
uses the method of Nikzad, Frinkle, and Bagherzadeh on a
union of cycles with a much higher floor.
[[theory/g0_cycles/L15486_collective_margin_from_return_durations/_index|L15486]]
bounds the cycle contribution by $1/5$ at the same
$2^{40}$ descent floor as here. Its separate estimate
for cycles lying above $2^{71}$ only requires a lower
bound on the cycle sites themselves.

Here the lower bound applies also to ancestors off the
selected paths. The proof uses a potential on the units
modulo 27 and a common bound for four starting residues
at every parity word. These estimates give the smaller
constant including the escaping components. The working
argument credits
[mathmatthew and M. Faulconer, rStation 217](https://rstation.ai/problems/collatz/papers/217/v1)
for residue potentials, minimum positive residuals, and
ancestor restrictions. No result from that source is
assumed here.

**The search behind "new".** On 2026-12-26 the ledger,
theory, research, and library were searched for collective
margins, block balances, odd reciprocals, meeting products,
the constants above, and potentials modulo 27. The
comparison concerns this collection. There was no outside
priority search.

## Standing

Proved at tier 0. An Astra writer gave the argument in
working notes on the total circumference of cycles.
A separate Astra reader examined the proof, the recurrence,
and controls on short words. This reader was distinct
from the Astra card author. Independence from the writer
in the verification sense is unconfirmed. The card author
read the argument, both source programs, and that reading,
derived the proof here, and recomputed the full sum using
cumulative counts. The account of rStation 217 above is
secondhand. No independent verification record is filed.

**Dependency roles.**
[[theory/g0_cycles/unit_support/L14485_twenty_odd_primes/_index|L14485, tier 0]]
gives descent below $2^{40}$, including for ancestors.
Its certificate was not rerun here. The proof of
[[theory/g0_cycles/L13496_collective_cycle_margin/_index|L13496 (a), tier 1]]
supplies the parity classes, affine bound, and binomial
estimate for the tail. The extension to simple paths
is proved here.
[[theory/models_computation/tao_power_rate/L13827_product_of_meeting_ratios/_index|L13827 (2), tier 0]]
supplies the product identity only for the last conclusion.

## How to verify

In the [proof](_proof.md), check injectivity on the selected
paths, the sign of the endpoint potential, and the use of a
common majorant before maximizing over low residues. The
[finite checks](evidence/_index.md) use integer grid values
and sum the upper bounds as exact fractions.

## Roadmap

The remaining question in L13827 (2) is whether the meeting
product can exceed $4/3$ at all. The present bound allows
arbitrarily small positive contributions to its logarithm
above $\ln(4/3)$.
