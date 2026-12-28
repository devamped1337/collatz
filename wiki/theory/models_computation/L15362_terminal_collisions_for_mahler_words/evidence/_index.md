---
name: theory/models_computation/L15362_terminal_collisions_for_mahler_words/evidence
desc: |
  Rebuild the depth-63 Mahler graphs, certify the terminal collision
  bounds by integer matrix powers, and compare short exact and modular counts.
created: 2026-12-26T09:32:49Z
updated: 2026-12-26T09:32:49Z
---

# theory/models_computation/L15362_terminal_collisions_for_mahler_words/evidence

[[theory/models_computation/L15362_terminal_collisions_for_mahler_words/_index|..]]

[[theory/models_computation/L15362_terminal_collisions_for_mahler_words/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/L15362_terminal_collisions_for_mahler_words/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/L15362_terminal_collisions_for_mahler_words/evidence/main.py --quick
```

Allow a few seconds per mode. Both modes check the full graph
certificate using Python integers and the shared tools package.
The full run passes 51 checks and the quick run passes 43.

Starting with the remainder 1, the program generates 63 digits of
the endpoint expansion. For each prefix it finds every suffix that
is also a prefix. Extending any match by a forbidden digit rejects
the word. Otherwise the longest new match of length below 63 gives
the next state. The check compares all rows with the advance and
reset rule. The last 1 occurs at position 54, counting from 1.
For the outer graph, the sum of
$r^{-i}$ over first return lengths $i$ is above 1 at $r=3/2$ and
below 1 at $r=3/2+10^{-11}$, by clearing denominators.

At position 54 the inner graph permits only the reset. For both
graphs the program pairs ordered transitions by digit sum, joins
two pairs at equal sums, and sorts the resulting states within
and between pairs. Every repeated edge contributes separately.
Starting from four empty prefixes gives 6,034 reachable rows in
the inner matrix and 8,505 in the outer matrix. In each case the
program forms $v=A^{179}\mathbf 1$ and checks every entry is
positive. It verifies the strict inequalities

$$
\begin{aligned}
10^{14} A_- v_- &> 257222225720195 v_-, \\
10^{14} A_+ v_+ &< 257222225722566 v_+ .
\end{aligned}
$$

For lengths 1 through 10 (through 8 in quick mode), the program
also builds the strict words backward. It compares exact pair-sum
collisions with the two graphs and modular collisions with one
period of starting floors under the ceiling map. It checks both
modular lower bounds at these lengths. The
[[theory/models_computation/L15362_terminal_collisions_for_mahler_words/_proof|proof]]
justifies the matrix comparisons for the infinite tree and the
passage from exact to modular rates. Those arguments and the
general convolution law lie outside the finite tests.
