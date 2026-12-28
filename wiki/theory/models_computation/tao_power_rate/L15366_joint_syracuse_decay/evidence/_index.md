---
name: theory/models_computation/tao_power_rate/L15366_joint_syracuse_decay/evidence
desc: |
  Enclose every primitive peak and every first norm through level 16.
  Check the first five levels again by folding geometric probabilities.
created: 2026-12-26T09:46:27Z
updated: 2026-12-26T09:46:27Z
---

# theory/models_computation/tao_power_rate/L15366_joint_syracuse_decay/evidence

[[theory/models_computation/tao_power_rate/L15366_joint_syracuse_decay/_index|..]]

[[theory/models_computation/tao_power_rate/L15366_joint_syracuse_decay/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15366_joint_syracuse_decay/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15366_joint_syracuse_decay/evidence/main.py --quick
```

Use the repository Python environment and Clang with signed 128-bit
integers and the undefined behavior sanitizer. The driver builds
`util/levels.c` in a temporary directory with overflow traps and
nonrecovering sanitizer checks. It regenerates all inputs and runs
one thread. Allow a few seconds per run. A full optimized replay
took 2.22 seconds with all 26 checks passing. The final row gave
1117486636, 1048576 and 144094931 in table order. The quick
run stops the recurrences at level eight and makes 18 checks.
The largest simultaneous arrays use
$16(3^{14}+3^{13})$ bytes, under 98 MiB.

The full run checks the 16 rows in the
[[theory/models_computation/tao_power_rate/L15366_joint_syracuse_decay/_proof|proof]]
against the entries in `ROWS`. Each row gives the floors of
$10^{10}D_k$ and $10^{10}M_k$ and the smaller representative of
the unique maximizing pair. No input file of roots or coefficients
is needed. The proof gives the error estimates for the recurrences.

## Frequencies

At level $k$ set $q=3^k$. Work first at scale $2^{224}$.
The cosine at level one is $-1/2$. At each later level invert
$4x^3-3x$ on $[1/2,1]$ using integer bisection at both previous
endpoints. This is the increasing branch containing
$\cos(2\pi/q)$. Round the upper bound up by one grid unit and
enclose the positive sine by integer square roots. All further
complex products use rectangles, rounding the interval products
outwards. For each $j=0,1,2$ the program builds every power
$0\le d<512$ of $e_k(512^j)$.
For a power of exponent at least two it splits the exponent as
evenly as possible. Squaring power 256 gives the next generator.

Now use scale $Q=2^{60}$. Each coordinate interval is checked
to have width below $1/Q$. Flooring its lower endpoint at this
scale costs less than two scaled units in that coordinate, hence
less than three in complex modulus. Three base-512 digits cover
all frequencies since $3^{16}<512^3$.

Apply (12) of the proof.
Start at $a=2^{-100}\bmod q$ with value zero. Double 100
times, then take the values at $a=2^i$ for $0\le i<q/3$.
The code checks arrival at $1$, no early return to either
$1$ or $-1$, and arrival at $-1$ at the end. Thus these are
all primitive pairs exactly once. For the lower level reduce
the exponent modulo its period, conjugating in the second
half. The initial coefficient at level zero is one.

The C helper returns the two largest squared moduli, with
ties counted and a zero second value for the single pair
at level one. Python bounds each scaled modulus by the
integer square root and its successor, allowing $20000k$
on either side. It requires strict separation and matching
floors at the ends of the winning interval.

## Density differences

Write $n=q/3$ and let $h$ be the preceding density difference.
At level one the values are $-1,0,1$. At each later level
use the first chart $b$ satisfying
$$
 4b(z)=6h(z)+b(4z+1),\qquad z\bmod n .
$$
The values at $(1+3z)/2$ and $(1+3z)/4$ modulo $q$ are
$b(z)$ and $b(z)/2$. The other values vanish. Store only
$b$. At the next level the input residue $x$ determines
the chart by reduction modulo three. The inverse argument
is $(2x-1)/3$ or $(4x-1)/3$ reduced modulo $n$.

Work at scale $S=2^{64}$. Starting at zero, walk backwards
100 steps by inverting $4z+1$, then one full period. Check
the first return to the starting residue of that period.
Start with zero scaled error at level one and replace the
error $E$ by $2E+4$ at each step up in level, as in the
proof. The helper sums the absolute values on both charts.
Python allows the current error at each of the $q$ sites,
divides by $qS$, and checks that both ends give the
claimed floor.

The digit computation is within signed 128-bit range even
summing $3^{16}$ terms of size below $2^{81}$. In the
frequency pass the helper checks coordinates before narrowing
products. Multiplicands have coordinates below $2Q$ in
absolute value, which bounds every unscaled sum of two
products by $8Q^2$. Scaling for floor tests uses Python
integers.

## Separate finite checks

Through level five fold each gap into its period $P=2q/3$
with integer weights $2^{P-g}$ and denominator $2^P-1$.
Push the previous law by $(1+3x)2^{-g}$, check its parent
projection, and evaluate the first norm exactly. The
autocorrelation of the resulting masses gives the weights
of the cosines in each squared modulus. Using the same
root enclosures, this checks the peak, the strict comparison,
and Parseval without either recurrence.

The word tests cover 700 cells with two totals. Use two to
five gaps, every nonempty split of lengths $r,t$, prefix
totals $r$ through $r+6$, suffix totals $t$ through $t+4$,
and zero or one extra trit. The program checks numerator
injectivity, the packing inequality, and the parent difference
before and after convolution. It checks the crossing formula
and later differences for three pair totals from two through
six, at levels 8, 11 and 14 with five initial frequencies.
It tests the dyadic order through 64 bits, rational margins,
polynomial lifts and differences at the first 20 arguments
through level 16 with step parameter at most six, and the
resonance examples on short words.

Only the recurrences and their enclosures are needed to
certify the table. These finite calculations do not establish
the asymptotic estimates or a pattern of maximizing
frequencies at higher levels.
