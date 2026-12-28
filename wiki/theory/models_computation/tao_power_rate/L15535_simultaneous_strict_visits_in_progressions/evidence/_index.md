---
name: theory/models_computation/tao_power_rate/L15535_simultaneous_strict_visits_in_progressions/evidence
desc: |
  Recover binary lifts in odd image classes. Compare strict
  visits on the common suffix with direct tests on ten starts,
  for even and odd targets.
tags: []
sources: []
created: 2026-12-26T11:39:53Z
updated: 2026-12-26T11:55:17Z
---

# theory/models_computation/tao_power_rate/L15535_simultaneous_strict_visits_in_progressions/evidence

[[theory/models_computation/tao_power_rate/L15535_simultaneous_strict_visits_in_progressions/_index|..]]

[[theory/models_computation/tao_power_rate/L15535_simultaneous_strict_visits_in_progressions/evidence/main.py|main.py]]: ...

***

Run from the repository root with

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15535_simultaneous_strict_visits_in_progressions/evidence/main.py
~~~

Add `--quick` to shorten the lift ranges. Both runs use
the repository tools, take a few seconds or less, and use
only integer arithmetic.

The [[theory/models_computation/tao_power_rate/L15535_simultaneous_strict_visits_in_progressions/_proof|proof]]
passes from a binary prefix to an image class and then back
to the individual starts. Use the merger at $1996$ with
$u=1$, $t=17$, and $N=21$. Take all sixteen continuations
$r=1996+2^{17}i$, $0\le i<16$. For each one the centers are
$$
 x=r+2^{21}(2^{16}+s),\qquad 0<s\le m .
$$
Full mode uses $m=24$ and odd moduli $1,5,9,15$. Quick mode
uses $m=4$ and moduli $1,9$. At every modulus the program
compares the images by direct iteration with the progressions
of step $3^k q$ in the image interval, where $k=J_N(r)$.
It checks both endpoint conventions and the integer inverse.
The counts $k=8,9,10,11,12$ occur $1,4,6,4,1$ times.

For each center the program tests the early height bound
for all ten tracks and the equalities of sites and adjusted
counts. It finds strict visits on the suffix by new minima
of $2^i(T^i v)^{16}$ starting at $v=T^N x$. It compares
these visits, including dates and adjusted counts, with
direct tests at first hits on the original ten paths.
Through date 192 the numbers of centers giving strict visits
to $1,2,5,7,11$ respectively are $297,243,219,46,100$ in
full mode and $52,41,40,3,21$ in quick mode.

The examples test finite steps of the proof. They do not
reach its asymptotic regime or test the uniform comparison
of residue classes.
