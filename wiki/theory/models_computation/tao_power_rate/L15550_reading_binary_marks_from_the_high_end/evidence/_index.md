---
name: theory/models_computation/tao_power_rate/L15550_reading_binary_marks_from_the_high_end/evidence
desc: |
  Enumerate binary prefixes, choose separated scales by
  integer arithmetic, and check the strip and period steps
  independently of any mark.
tags: []
sources: []
created: 2026-12-26T11:50:07Z
updated: 2026-12-26T11:50:07Z
---

# theory/models_computation/tao_power_rate/L15550_reading_binary_marks_from_the_high_end/evidence

[[theory/models_computation/tao_power_rate/L15550_reading_binary_marks_from_the_high_end/_index|..]]

[[theory/models_computation/tao_power_rate/L15550_reading_binary_marks_from_the_high_end/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15550_reading_binary_marks_from_the_high_end/evidence/main.py
```

Both modes take a few seconds or less. The program uses
exact integer arithmetic and the shared checking harness.

For the scale choice in the
[[theory/models_computation/tao_power_rate/L15550_reading_binary_marks_from_the_high_end/_proof|proof]]
use $k=10,15$ and start the search at $n=k+7$. For each
denominator in (1), integer remainders test the two nearest
candidate numerators. The chosen values $(n,3^j)$ are
$(20,4782969)$ and $(22,14348907)$. For every one of the
$33792$ prefixes check containment of the chosen half.
Group by the arithmetic data in §2, omitting the reader
states. Check distinctness, the bin width, divisibility
by three, and the determinant test with the first two
points and each subsequent point. The numbers of groups
are $409,414$, of which $250,227$ are noncollinear.

For $1\le a<b\le80$ form the graph on $0,\ldots,a+b-1$
that joins positions forced equal by the two periods.
The component of zero must consist of all multiples of
$\gcd(a,b)$. The other residue classes translate this
graph on the multiples since $a+b$ is divisible by the gcd.

With `--quick` use only $k=10$ and $b\le20$. The tests
concern finite steps of the proof. They do not simulate a
putative small reader or verify an asymptotic property of
the mark.
