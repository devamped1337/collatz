---
name: theory/g0_cycles/L15439_odd_cycle_stays_up_to_four/evidence
desc: |
  Interval bounds for the two-word estimate, small character
  layer counts, exact paths at 27/8 and an enumeration of
  positive departures from zero.
tags: []
sources: []
created: 2026-12-26T08:06:52Z
updated: 2026-12-26T08:37:50Z
---

# theory/g0_cycles/L15439_odd_cycle_stays_up_to_four/evidence

[[theory/g0_cycles/L15439_odd_cycle_stays_up_to_four/_index|..]]

[[theory/g0_cycles/L15439_odd_cycle_stays_up_to_four/evidence/main.py|main.py]]: ...

***

Run [the checks](main.py) for [L15439](../_index.md) from the
repository root.

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L15439_odd_cycle_stays_up_to_four/evidence/main.py
uv run --no-sync python wiki/theory/g0_cycles/L15439_odd_cycle_stays_up_to_four/evidence/main.py --quick
~~~

Both modes take about a second or less.

## Scope

- Use 160-bit Arb intervals on exact decimal inputs in the
  [two-word proof](../_proof.md). Check both kernel bounds,
  the stay and visit exponents, the linear tests at the ends
  of the close-pair range and the wide-band costs.
- Count the neighbors of every character in the binary and
  ternary alphabets through length seven. Quick mode stops
  at length three.
- Follow the six odd paths in the [endpoint example](../endpoint.md)
  from their integer starts through five odd steps. Check the
  band, each normalized recurrence and the six differences
  $0,1,1,2,2,4$.
- Enumerate triples of bit counts on each side for the five
  steps $1,2,1,2,1$ in the normalized recurrence. Require a
  positive departure with no return to zero, nondecreasing
  counts across steps with $f=1$, and a final difference
  divisible by four. Check that the last difference must be
  four with $V_0=2$ and $V_3\ge2$.

The checks provide finite tests of the formulas. They do not
prove the asymptotic estimates or the logarithm hypothesis.
They use neither a nontrivial integer cycle nor a common
trajectory for the six paths.
