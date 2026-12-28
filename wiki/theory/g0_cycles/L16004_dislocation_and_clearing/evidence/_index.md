---
name: theory/g0_cycles/L16004_dislocation_and_clearing/evidence
desc: |
  Check the three cyclic words, the small clearing and distance
  censuses, the descent range and the arithmetic bounds.
tags: []
sources: []
created: 2026-12-27T06:32:22Z
updated: 2026-12-27T06:32:22Z
---

# theory/g0_cycles/L16004_dislocation_and_clearing/evidence

[[theory/g0_cycles/L16004_dislocation_and_clearing/_index|..]]

[[theory/g0_cycles/L16004_dislocation_and_clearing/evidence/main.py|main.py]]: ...

***

Run the [program](main.py) from the repository root.

```sh
uv run --no-sync python wiki/theory/g0_cycles/L16004_dislocation_and_clearing/evidence/main.py
```

Allow about ten seconds for a full run. The only dependencies are the
shared tools and the Python standard library. The program builds all
inputs from the parameters in the [proof](../_proof.md). It uses integers,
fractions and dyadic bounds rounded outwards.

Both modes check the native and edited maps, rational returns, the three
loops at 445, a redirected fixed point and finite open paths. They test
the logarithm bound through 10,000 least common multiples and 20,000
integration cells, the short jump inequalities and the real margins
for multiplicities two through eighteen. At 27 steps with 17 odd
departures the two necklaces at clearing five have least odd labels
187 and 347. Both cyclic distances between them are six.

For ceiling necklaces the program checks each distinct clearing in
$\{1,5,12,q\}$ at every split breakpoint and between consecutive
breakpoints, under both interval rules. With `--quick` it stops at
three odd departures, covering 16 cases of which nine clear exactly.
The full run goes through seven, giving 414 cases of which 109 clear
exactly. Only the full run checks the following certificates.

- At 24,727 steps the program checks 15,600 factor-five comparisons
  and the four missed cuts of the principal word. At 74,181 steps it
  checks two missed cuts. In both words it verifies the integer
  recurrence and encloses the real error on each arc.
- At 296,724 steps it uses the repeated word with one exchange.
  The two charge terms give the inverse congruence. The geometric
  sum bounds in the proof certify the intervening arcs without a
  separate scan of all cuts.
- Through 46,803 odd departures the maximum bound on an integer
  minimum is 285,825,386. After the first 17 steps the descent check
  retains 6,006 residue classes and tests 13,097,137 lifts. At most
  32 further blocks of 12 steps suffice.

The proof supplies the lower bounds over arbitrary words, the
implications of the charge tests and the asymptotic arguments.
The edited and rational examples give no instance of a nontrivial
positive integer cycle. L526 and L529 remain open.
