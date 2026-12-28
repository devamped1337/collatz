---
name: theory/g1_tower/L15355_ordered_blocks_with_gaps/evidence
desc: |
  Replay the two return polynomials, the box bound at order 72,
  and integer and rational certificates for all nonroots at order 40.
created: 2026-12-26T05:10:50Z
updated: 2026-12-26T05:10:50Z
---

# theory/g1_tower/L15355_ordered_blocks_with_gaps/evidence

[[theory/g1_tower/L15355_ordered_blocks_with_gaps/_index|..]]

[[theory/g1_tower/L15355_ordered_blocks_with_gaps/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/g1_tower/L15355_ordered_blocks_with_gaps/evidence/main.py
uv run --no-sync python wiki/theory/g1_tower/L15355_ordered_blocks_with_gaps/evidence/main.py --quick
```

Both modes replay the same finite tests with integers, rational
arithmetic, and python-flint. Allow a few seconds to tens of seconds
under load. No search or cached success record is needed.

The [checker](main.py) generates the initial step from 31 and ten
returns from 47, checking the allowed gaps and comparing all
coefficients through degree 171 with the two explicit polynomials.
It tests the cumulative power condition at the first failure. It
forms the contact rows from the first four powers, verifies that
both profile minima are complete, and uses exact powers to certify
the box side and the strict cost comparison at order 72.

For order 40 the [contact coefficients](assets/contact.txt) are
the 156 coefficients of $Q_1$ through $Q_4$, in that order and
increasing degree, with 39 entries per polynomial. This is one
witness from an integer lattice reduction of the contact equations.
The checker reconstructs $Q_0$, tests all terms below degree 78,
and evaluates the original polynomial with the negative sign.

The [38 multipliers](assets/multipliers.txt) correspond in order to
contact rows of degrees 40 through 77. They come from reducing the
evaluation row modulo $2^{92}$ by pivots of least dyadic valuation
and tracking the row combinations. Only their resulting congruence
in all 156 coordinates is needed. An exact rational solve gives the
second bound on the same evaluation row in the
[proof of the price interval](../_proof.md).

The finite checks prove neither the exact minimum at 40 nor the
first order from which cheap nonzero images always exist. The
natural boundary, eventual count, and unbounded orders with nonroots
use the mathematical argument.
