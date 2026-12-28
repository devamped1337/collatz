---
name: theory/g0_cycles/L15374_prime_support_at_a_peak/evidence
desc: |
  Check the terminal window bounds, leading coefficients, and
  distinct prime factors on integer and signed rational examples.
created: 2026-12-27T09:20:15Z
updated: 2026-12-27T09:20:15Z
---

# theory/g0_cycles/L15374_prime_support_at_a_peak/evidence

[[theory/g0_cycles/L15374_prime_support_at_a_peak/_index|..]]

[[theory/g0_cycles/L15374_prime_support_at_a_peak/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L15374_prime_support_at_a_peak/evidence/main.py
uv run --no-sync python wiki/theory/g0_cycles/L15374_prime_support_at_a_peak/evidence/main.py --quick
~~~

Allow a few seconds per mode. The program uses Python integers
and the shared tools package.

The program reads the nodes of the
[[theory/g0_cycles/L15374_prime_support_at_a_peak/_proof|proof]]
in reverse order from the terminal site. It checks the scaled
label equations, the binary valuation of every node difference,
and the polynomial that isolates a selected node from its
neighbors. For all three-gap words on $\{1,2,3\}$ it uses degree
at most two in the isolation test. It expands every pair of monic
cubics with different root multisets drawn from the four nodes.
The first differing coefficient must be the negative of the
first differing power sum divided by its order. Extra pairs of
degrees 5 and 65 on $0,4,10,19$ give first differences at orders
two and three.

For the size and rank checks take $a=4$, so $L=3K$ and
$B=(H+2)^{36}$. Full mode uses $s=4096$, quick mode $s=3072$.
The program takes the last $n+1$ sites of each of four lists.

- Follow $2^{s+1}-1$ for $s$ odd returns up to its peak.
- Close three rational laps of length $s$. Begin with gaps
  $(1,1)$, $(1,3)$, or $(2,2)$ and fill the remaining places
  with 2, 2, or 1, respectively. The first two laps have
  positive labels and the last has negative labels. The gap
  totals include equality at $2s$.

The full windows contain 19, 24, 24, and 19 sites in this order.
The program checks the gap and size hypotheses, the moment and
record bounds, and the node tests. For each absolute numerator it
removes by repeated gcd every prime dividing any other numerator
in the window. In these examples each remainder has a prime above
three. These primes give a diagonal minor of full column rank.

This tests the stated windows at one parameter value. The prime
estimates for growing heights and the general multiplicity
argument are on paper. No extra positive integer cycle is tested.
