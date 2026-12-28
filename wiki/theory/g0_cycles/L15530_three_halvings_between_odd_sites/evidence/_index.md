---
name: theory/g0_cycles/L15530_three_halvings_between_odd_sites/evidence
desc: |
  Rational checks of both growth rates and the entropy
  inequalities for each frequency endpoint. Direct counts
  of short words test the signed residue transfer.
tags: []
sources: []
created: 2026-12-26T11:34:20Z
updated: 2026-12-26T11:34:20Z
---

# theory/g0_cycles/L15530_three_halvings_between_odd_sites/evidence

[[theory/g0_cycles/L15530_three_halvings_between_odd_sites/_index|..]]

[[theory/g0_cycles/L15530_three_halvings_between_odd_sites/evidence/main.py|main.py]]: ...

***

Run from the repository root with

```sh
uv run --no-sync python wiki/theory/g0_cycles/L15530_three_halvings_between_odd_sites/evidence/main.py
```

The full calculation takes about twelve seconds. Add
`--quick` for the two endpoints at spread four and only
the five-transition comparison, taking about a second.

The [program](main.py) computes the cell lengths, both
weighted rates in the [transfer](../transfer.md), and
tests (10) and (11) of the [proof](../_proof.md).
It uses integers and rational enclosures throughout.
The maximum ratios and their upper logarithms are rounded
up on a grid of step $2^{-36}$. The adjusted rates $c,L$
are rounded up on a grid of step $10^{-7}$. Bisection
selects a candidate $u$ for (10), which is rounded up and
increased by $10^{-7}$. The tests check the chosen values
directly. The direction of bisection is immaterial to
the certificate.

All 30 distinct endpoint tests pass. At four the triples
$10^7(c,L,u)$ are $(7129701,17352771,7417935)$ for the lower
bound and $(7098083,17429504,7443803)$ for the upper.
The lower bound at $4.05$ follows from $4.1$, the upper
bounds at $4.73,4.74$ from $4.75$, and the upper bound
at $4.76$ from $4.768$.

For an additional check, enumerate mark paths directly on
every phase cell for the indicated length. Compute each
integer carry from the full word, divide by the accumulated
power of two modulo the power of three, and group by last
mark. Convolve the distributions in pairs and count
quadruples by translated inner products. The single-word
counts must agree exactly and the four-word values must
lie below or at the computed bounds for **every** stored
request. The five-transition check uses $\lambda=.24793$,
weights $8,1/4$, and cutoffs $2,12$ with 1816 comparisons.
The seven-transition check uses $\lambda=.2539894$,
weights $2^{20},1/4$, and cutoff $20$ with 3032 comparisons.

No sequence of cycles in the statement is known to test.
The calculation checks finite inequalities in the proof.
It does not verify the height hypothesis, separation,
multiplicity estimate, or passage to the limits.
