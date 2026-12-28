---
name: theory/models_computation/tao_power_rate/L15588_terminal_clock_and_site_on_odd_grids/evidence
desc: |
  Compare reduced odd returns to inverse intervals and
  test the time primitive, scaled numerator grids and
  coupling of compositions at the width cutoff.
tags: []
sources: []
created: 2026-12-27T07:43:02Z
updated: 2026-12-27T07:43:02Z
---

# theory/models_computation/tao_power_rate/L15588_terminal_clock_and_site_on_odd_grids/evidence

[[theory/models_computation/tao_power_rate/L15588_terminal_clock_and_site_on_odd_grids/_index|..]]

[[theory/models_computation/tao_power_rate/L15588_terminal_clock_and_site_on_odd_grids/evidence/main.py|main.py]]: ...

***

Run from the repository root with Python and the shared tools.
The full check takes about two seconds.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15588_terminal_clock_and_site_on_odd_grids/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15588_terminal_clock_and_site_on_odd_grids/evidence/main.py --quick
~~~

The tests use depth at most five and duration at most thirteen
in the inverse word sums. Quick mode uses three and nine.
They check finite identities in the
[[theory/models_computation/tao_power_rate/L15588_terminal_clock_and_site_on_odd_grids/_proof|proof]].
They do not test convergence of the real densities or the
asymptotic error bounds.

## Moving grids

Use $B=1,3,7,9,35,2^{89}-1$ and the distinct classes of
$0,1,\lfloor B/2\rfloor,2^{87}$. With $d=B3^q$, use displayed
numerator intervals $(0,d]$, $(0,B4^q]$ and
$(\lfloor d/3\rfloor,2d+B]$. Run the actual return on reduced
fractions. Verify the terminal congruence at **every** duration.
For durations through the limit, compare all joint counts
against inversion of every possible word, allowing empty
images. The largest actual duration is 89 in both modes.

For the tail in Section 3, use $B=1,3,11,25,511$, the first
three classes just described, delays $-16,0,7$, depths from
zero through the limit and lower bounds $0,1,4$ on the
valuation. Compare all scaled numerators through $5B3^k$
with a direct enumeration by congruence and divisibility.
Require multiplicity one.

## Primitive and stopping

To test the algebra of (5) without an infinite stationary
input, put $F={\bf1}_{(0,1]}$. Compare the time primitive of
$$
        L_{m,h}F-(p_1*L_{m-1,\cdot}(LF))(h)
$$
with the right side of (5) using $LF$ in place of $f$.
This follows by exactly the same first-gap sum, since the
tail is $(LF)(2^u x)$. Compute $3LF(x)$ by counting the
integers $g\ge1$ with $1<2^g x\le4$. Clear the common
denominators and test $1\le m\le h$ within the depth and
time bounds at $y=1/27,1/3,1,3/5,5$. Require both signs.

For each $q$ and $X=3^q,2\cdot3^q,4^q,5^q$, use all
prefix lengths through $q$ and all durations within the
limit. Increment each possible part of every composition,
with its size as weight. Verify uniform incoming weights,
monotonicity of the crossing probability, and equality
between the crossing count and the sum over first cuts
with freely chosen remaining gaps. Include paths returning
to width greater than one after a cut.

| Check | Quick | Full |
| --- | ---: | ---: |
| Sampled grids | 171 | 285 |
| Actual starts | 1828 | 22224 |
| Inverted word images | 7353 | 135603 |
| Empty images | 5813 | 119290 |
| Tail comparisons | 432 | 648 |
| Scaled numerators | 11161 | 102242 |
| Primitive values | 120 | 275 |
| Compositions | 744 | 15828 |
| Clock rows | 212 | 720 |
| Recrossings | 20 | 290 |
