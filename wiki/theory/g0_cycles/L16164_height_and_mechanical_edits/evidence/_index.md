---
name: theory/g0_cycles/L16164_height_and_mechanical_edits/evidence
desc: |
  Check rational returns, edited paths, heights, mechanical
  alignments, logarithm intervals and odd endpoint visibility.
tags: []
sources: []
created: 2026-12-27T10:47:33Z
updated: 2026-12-27T10:55:41Z
---

# theory/g0_cycles/L16164_height_and_mechanical_edits/evidence

[[theory/g0_cycles/L16164_height_and_mechanical_edits/_index|..]]

[[theory/g0_cycles/L16164_height_and_mechanical_edits/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L16164_height_and_mechanical_edits/evidence/main.py
~~~

Allow a few seconds. The program uses the repository checker,
Python integers and exact fractions. The other two programs on phase
order and denominator sums use the arithmetic in `util/ceiling_words.py`.

**Controls.** The driver calls `verify_oracle` from
`scripts/collatz_controls.py`. For each closed gap list it solves
the actual and ordinary return equations separately. It tests every
rotation, twelve successive digits at two and at the odd multiplier,
and every incoming and outgoing length through one lap. It checks
the error on each edge as well as the weighted sum. The ordinary
odd fixed point is the positive integer control.

The cases include $3x-1$, $3x+5$, $3x+7$, the rational starts
$1/17,19/5$, the $5x+1$ laps and 512 odd steps from seven,
three modified circuits from 445 and the one-site fixed trap.
The open paths include 32 steps after reaching readiness at
$0\le k\le8$, odd parts $3,9,15,75$ and starts $5,7,11,13,17,23$.
The signed path takes 128 steps from five. Both paths keep the
endpoint in the residual. The open checks establish no infinite
orbit behavior.

**Words.** Take the least rotation of each binary word with $p$
ones and length $\lceil p\log_2 3\rceil$, for $1\le p\le8$.
There are 204 such necklaces including powers. Check the height
bounds by clearing exponents, the internal flips, and the mechanical
denominators at reduced directions. On primitive words also check
visibility, phase variation and ternary separation. The formal
positive returns of the control words undergo the same height and
visibility tests. For every mechanical rotation use the exact
prefix edit recurrence. Subtract a median from prefix differences
and check the range and support inequalities, without assuming
an exchange sequence realizes that cost.

**Arithmetic.** The program checks the least common multiple bound
through 10000, the endpoint valuations, 34 intervals of the symmetric
profile and the numerical inequalities for both signs. With
$U=2^{6144}$ it encloses both scaled logarithms by flooring each
term of the odd series and bounding the tail. It checks the
determinant-one bracket giving the reduced count floor 4961.
The minimum and ceiling come from L16161. This program does not
repeat that descent.

The 1195 common continued fraction columns reach a denominator
of at least $2^{2048}$. For each dyadic exponent $12\le t<2048$
use the last denominator below $2^{t+1}$. The program increases
the horizon until the ternary size test passes and checks the
capacity inequality by integer powers. It also checks the numerical
bounds for the affine estimate at larger exponents.

With `--quick` the program keeps all controls, uses $p\le4$,
checks least common multiples through 500 and uses 256 bits and
$12\le t<64$. Neither mode proves the integral, coding or
asymptotic arguments. The tests do not exclude every cycle.
