---
name: theory/g0_cycles/L16080_octave_visits_and_the_full_ascent/evidence
desc: |
  Test complete-window counts on short cyclic strings
  and the two ascent charges on actual positive odd paths.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g0_cycles/L16080_octave_visits_and_the_full_ascent/evidence

[[theory/g0_cycles/L16080_octave_visits_and_the_full_ascent/_index|..]]

[[theory/g0_cycles/L16080_octave_visits_and_the_full_ascent/evidence/main.py|main.py]]: ...

***

From the repository root run either command in its Python environment.

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L16080_octave_visits_and_the_full_ascent/evidence/main.py
uv run --no-sync python wiki/theory/g0_cycles/L16080_octave_visits_and_the_full_ascent/evidence/main.py --quick
~~~

Allow a few seconds. Both modes use integers. For Sections 1 and 2
of the [proof](../_proof.md), enumerate cyclic strings of length
eight, six in quick mode, on levels zero through three with upward
steps of at most one. Level three represents an ordinary site,
zero separates components, and levels zero and one pay for the
next return. Directly count tests of one to three sites inside
every window omitting one site. Check the return cost, the
incidence identity, and the loss at ordinary run ends.

For Sections 3 and 4 take the positive odd starts from three
through $8191$, or $511$ in quick mode. Stop before dropping
back to or below the start, using at most sixteen odd steps.
Cut at the first maximum and take lower endpoints equal to
each site or the next integer above half the site. Replay the
charged intervals by shortcuts. Check the exponent totals,
outside sites, and the product including corrections. Some
tests charge both sides of the octave.

The cyclic strings model the counting argument only. There is
no known nontrivial positive cycle on which to test the limits.
Neither mode checks the Subspace Theorem, the three imported
estimates, or their asymptotic applications.
