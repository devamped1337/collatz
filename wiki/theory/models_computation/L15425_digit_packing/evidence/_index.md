---
name: theory/models_computation/L15425_digit_packing/evidence
desc: |
  Check weighted sums on signed lists, trimmed windows for
  pairs of rational shifts, and the relation between changes
  and centered digits in four bases. All checks are finite.
tags: []
sources: []
created: 2026-12-26T08:27:02Z
updated: 2026-12-26T08:27:02Z
---

# theory/models_computation/L15425_digit_packing/evidence

[[theory/models_computation/L15425_digit_packing/_index|..]]

[[theory/models_computation/L15425_digit_packing/evidence/main.py|main.py]]: ...

***

From the repository root run
```sh
uv run --no-sync python wiki/theory/models_computation/L15425_digit_packing/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/L15425_digit_packing/evidence/main.py --quick
```
Allow a few seconds for the full run and about a second for
`--quick`. The program uses the repository tools and integer
arithmetic. These checks cover steps of the
[[theory/models_computation/L15425_digit_packing/_proof|proof]].
Neither run tests (H), the asymptotic estimates, or a bound
on exceptional scales.

**One list.** Take $L=6$ in full mode and $L=4$ in quick mode.
Among all signed lists from $-3$ through $3$ starting with a
nonzero digit, respectively 17062 and 624 have $|T_L|\le3^L$.
For each, check $|T_i|\le4\cdot3^i$ on every prefix. For gap
cutoffs zero through two compare the grouped sum in reverse
order with the forward recurrence, testing the quotient bounds,
nonzero residues modulo four, and all proper partial sums.

**Two rows.** In base $4/3$ take $n$ and $An/3^h$ with
$1\le|n|\le12$ (through three in quick mode), also
$n=3^{200}-1$, and $h=1,11,21$, $A=1$ or $5^h$. For every
mark in the union before position 80, trim the window in
Section 2 with $P=16$. The 3068 windows (1004 in quick mode)
include all four patterns of vanishing at the two endpoints.
The tests check integrality, the length bounds before passing
to large heights, the final mark at a zero end, and agreement
of the grouped sums with the integer row difference at every
group start and the end. The tie at $2/3$ checks the negative
representative of two modulo four.

**Changes.** For $b=2,3,4,6$ take every $1\le y<b^L$ with
$b\nmid y$. Test both $y$ and $y(1+b^L+b^{2L})$, using
$M=2L+2$ low digits so that padding and truncation both occur.
Check the mark at zero, the distance bound beside each mark
through $M-2$, the exclusion of three equal digits at a large
distance, and the estimate $6+4D_b^{[M]}$ in Section 7.
