---
name: theory/models_computation/tao_power_rate/L15390_optimal_meetings_of_translates/evidence
desc: |
  Count adjacent pairs through dates 47 and 126, compare meeting
  times for triples, and test the parity estimates and sampling
  law for blocks.
created: 2026-12-26T11:03:00Z
updated: 2026-12-26T11:03:00Z
---

# theory/models_computation/tao_power_rate/L15390_optimal_meetings_of_translates/evidence

[[theory/models_computation/tao_power_rate/L15390_optimal_meetings_of_translates/_index|..]]

[[theory/models_computation/tao_power_rate/L15390_optimal_meetings_of_translates/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15390_optimal_meetings_of_translates/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15390_optimal_meetings_of_translates/evidence/main.py --quick
~~~

Allow twenty seconds for a full run and ten seconds for a quick
run. Both use the repository tools, Python integers and exact
fractions, and Clang with C11, 128-bit integers, and the undefined
behavior sanitizer. Each invocation compiles `util/replay.c` in a
fresh temporary directory. The largest census allocates at most
288 MiB for its tables.

## Adjacent starts

For starts $x,x+1$ the full run counts residues modulo $2^t$
for which both shortcut sites and odd counts agree at date $t$.
The last row counts only mergers that stayed within the
restrictions below.

| Date | Merged residues |
|---:|---:|
| 46 | 32495066257855 |
| 47 | 65211163757147 |
| 126 | 43102153277468366528971476013092262898 |

Subtracting twice the date 46 count from the date 47 count must
give 221031241437 first mergers.

The [[theory/models_computation/tao_power_rate/L15390_optimal_meetings_of_translates/pair_estimates|pair estimates]]
justify pooling prefixes by the gap $g$ in their odd counts and
the carry $B$ in $Y=3^gZ+B$, where $Z$ has the smaller count or
the counts agree. Each prefix has one extension of each parity at
$Z$. The C code evaluates both children using the signed fixed points
$Z=0,-1$. It exchanges the sites if their counts reverse and replaces
$B$ by $|B|$ in the key only at a tie.
It removes successes and doubles their mass at each later date.

For an exact deadline the program drops a path only if the gap
exceeds the remaining time. For the restricted census it instead
drops a path when $g>9$ or $|B|>16\cdot3^g$. It doubles the discarded
mass at each later date. The restricted check requires exactly
36254168473998108800903336145993359186 discarded residues at 126.
It verifies that the retained successes alone occupy more than
$25333/50000$ of the period. A discarded path may merge later, so
this calculation gives a lower bound for unrestricted success.

Every row accounts for all $2^t$ prefixes. Thus the nonnegative
partial counts fit in unsigned 128 bits through date 126. At an
exact deadline $m\le47$ a retained gap is at most $\min(t,m-t)$.
Even before pruning the next gap is at most 24. The restricted run
needs at most 10. Signed 128-bit arithmetic suffices for a child
formed from a signed 64-bit carry and these powers of three. The
program checks the carry before narrowing. Unsigned hash wraparound
only selects a bucket. The lookup compares both key fields, and
exhausting a table or a sanitizer failure stops the run.

Quick mode stops both censuses at 16 and omits the three rows
above. Direct iteration over one complete binary period compares
the merged count, discarded count, and number of live keys at each
date through 12 in quick mode or 16 in full mode. At shared dates
the unrestricted count must lie between the restricted count and
that count plus the discarded mass.

## Finite checks for the pair estimates

The direct paths for adjacent starts also check the mean number
of moves from each level against the gain in mean distance from
that level. The total mean number of moves must equal the second
moment of the signed gap.

At dates 4, 8, and 10 the checker keeps pairs with both
individual offsets at most two. Over a period it counts each signed
carry at fixed unequal counts. It tests the centering, residue, and
multiplicity bounds for shifts $-37,1,12,37,2^{110}+1$. It also fixes
anchors $1,47,2^{80}+7$ and varies the shift in $[0,2^r)$ for
$r=4,8$. With the translated offset at most two it tests the
two-factor count for each observed weight and next three letters
before normalizing.

## Counted and separate clocks

For each anchor from 1 through $2^{16}$, compare the affine maps at
shortcut date 16 for the first $k$ consecutive starts. The numerator
of each endpoint is $3^j x$ plus the parity word offset, with $x$
the individual start. Lifting the anchor by $2^{16}$ adds $3^j$ to
that endpoint. Agreement of the maps requires equal counts $j$ and
equal numerators. For $k=3,4,5,8$ the numbers of successful anchors
are respectively 9422, 3131, 1468, and 27.

At date 12 the program iterates the shortcut map directly. Among all
56 triples of offsets from 0 through 7, the triple $(1,4,7)$ attains
all three minima on the anchors from 1 through 4096.

| Required agreement | Minimum count |
|---|---:|
| Same site and odd count at date 12 | 26 |
| Same site at date 12 | 27 |
| Common site with separate dates from 0 through 12 | 66 |

After adding $2^{50}$ to each anchor, the checker compares the first
and third tests for every anchor and triple. Both now agree with
the original counted test. The different behavior on the lower
interval illustrates the need to control unequal clocks.

## Sampling by block counts

Take all anchors from 1 through 256, all offsets from 0 through 15,
and four blocks of two shortcut letters. Adding $2^t$ to the
anchor preserves the first $t$ letters and flips the next one at
every offset for each $0\le t<8$.

For each fixed anchor, draw a letter using the offsets that match
the completed block counts and the current partial block. The
checker enumerates all outcomes. It finds words absent from the
original list, yet recovers the exact joint law of the four counts.

Let $A_t$ be the next sign, positive for odd, and $\mu_t$ its mean
under this rule. Multiply each transition probability by
$1+\lambda(A_t-\mu_t)$ for $\lambda=1/4$ and $-1/4$ separately.
The checker verifies total mass one at every anchor. Over uniform
anchors and tilted paths it checks that every $\mu_t$ has mean zero,
all 28 distinct pairs have zero mixed moment, and the sum of second
moments is positive.

The adjacent counts require the full replay. The other examples
test finite steps in the
[[theory/models_computation/tao_power_rate/L15390_optimal_meetings_of_translates/_proof|proof of the meeting laws]].
The moderate deviations, the extremal limits, the relative
estimates for late deadlines, and the interval transfer require
the mathematical arguments.
