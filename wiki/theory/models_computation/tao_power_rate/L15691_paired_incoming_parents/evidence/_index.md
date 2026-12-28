---
name: theory/models_computation/tao_power_rate/L15691_paired_incoming_parents/evidence
desc: |
  Check first visits, both sides of the cut, first contacts,
  ordered reciprocal products and the strict inequalities
  in the image estimate using integer arithmetic.
tags: []
sources: []
created: 2026-12-27T07:43:02Z
updated: 2026-12-27T07:43:02Z
---

# theory/models_computation/tao_power_rate/L15691_paired_incoming_parents/evidence

[[theory/models_computation/tao_power_rate/L15691_paired_incoming_parents/_index|..]]

[[theory/models_computation/tao_power_rate/L15691_paired_incoming_parents/evidence/main.py|main.py]]: ...

***

Run from the repository root with Python and the shared tools.
The full run takes a few seconds.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15691_paired_incoming_parents/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15691_paired_incoming_parents/evidence/main.py --quick
~~~

These are finite checks of the
[[theory/models_computation/tao_power_rate/L15691_paired_incoming_parents/_proof|proof]].
They do not verify the imported estimates, the asymptotic
conclusions or an upper bound on the limiting product sum.

## Records and first contacts

Check the entropy and image inequalities in §1 by clearing
exponents, and the margin $1-\xi-a>0.034$. Use starts through
192, or 48 in quick mode. Stop each orbit at the first repeat,
failing if 256 distinct sites do not suffice. For every first
visit compute the first maximum, check every earlier and later
comparison and recompute the residual date from its site.
A positive change over $h$ steps with $j$ odds means
$2^{4095h}>3^{4096j}$. The full run has 5472 first visits,
2996 with cuts strictly between the start and finish.

For every ordered pair of starts enumerate the distinct
parent pairs among their visited sites. Including the ordinary
cycle in this check gives a maximum of three. For example,
paths from 10 and 3 meet at 5 and then share the entry edge
at 4, allowing both orders of the pair 4 and 1 at the child 2.
Then impose the child cutoff above two and the two weak
barriers through the respective parents. Check that every
departure strictly before first contact satisfies the barrier
and check (4) and its confinement bound at the earlier of
contact and the octave length. Of 308 qualifying pairs in the
full run, 104 break the barrier on contact.

## Independent samples

Take all $1\le b,c\le5$, or through three in quick mode.
Enumerate starts in $(2^b,3\cdot2^b]$ and $(2^c,3\cdot2^c]$.
Use integer weights $M/x$ for $M$ the least common multiple
through the largest sampled integer. The normalizing sum
on each interval is common to both computations.

Count each ordered pair of first visits with distinct
parents and a common child above two, retaining both dates.
For these finite paths all repeated sites are at most two.
Compare the resulting table with products of the individual
first-visit rows at $6j+4$ and $2j+1$, $j\ge1$, in both orders.
There are 6514 positive cells, including 1482 with one parent
divisible by three.
