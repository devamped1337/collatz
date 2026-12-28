---
name: theory/g1_tower/L15944_sparse_counts_at_a_change_of_depth/evidence
desc: |
  Realize short parity words and check the three preceding
  steps, the shifted sums and the balanced-piece margins.
tags: []
sources: []
created: 2026-12-27T07:43:02Z
updated: 2026-12-27T07:43:02Z
---

# theory/g1_tower/L15944_sparse_counts_at_a_change_of_depth/evidence

[[theory/g1_tower/L15944_sparse_counts_at_a_change_of_depth/_index|..]]

[[theory/g1_tower/L15944_sparse_counts_at_a_change_of_depth/evidence/main.py|main.py]]: ...

***

Run from the repository root using Python and the shared
tools. Allow a few seconds for the full check.

~~~sh
uv run --no-sync python wiki/theory/g1_tower/L15944_sparse_counts_at_a_change_of_depth/evidence/main.py
uv run --no-sync python wiki/theory/g1_tower/L15944_sparse_counts_at_a_change_of_depth/evidence/main.py --quick
~~~

All arithmetic is integral or rational. The
[[theory/g1_tower/L15944_sparse_counts_at_a_change_of_depth/_proof|proof]]
supplies the asymptotic estimates. The program does not
bound the starting depth or verify the concentration or
selection arguments.

## Preceding steps and carries

For each depth from 9 through 11, take all eight preceding
bit triples and all five-bit new words. Quick mode uses
depths 9 and 10 and four new bits. Compute the least
starting residue from the affine numerator of the full
departure word. Check every parity on the resulting
positive trajectory. Use its actual heads to test (1),
the denominator 54 and the expression for $U_{-3}$
in (2) including both lower powers.

On every consecutive triple of new head indices use
$f_i=\lfloor i/2\rfloor$. Make an exact cancellation in
(3) by taking the first digit difference to be the sum of
the other two scaled heads $Y_i$ and the two other
differences to be the negative first scaled head times
their respective powers of two for the weight changes.
These deliberately large differences test the algebra
outside the small digit range of the injectivity proof.
Check the divisibilities up to the first differing index,
the real expression for its carry, the three further
steps of (4) and the denominator $54\cdot2^3$ there.
Require a nonzero intermediate carry in some example at
each depth.

## Balanced counts

For $7\le d\le500$ (quick mode through 40) take all
differences of offsets used in Section 4. At residue $j$
modulo $2d$ the possible number of ones before $j$ in a
balanced piece ranges from $\max(0,j-d)$ to $\min(j,d)$.
Test both endpoints and both parities of the first index
against the discrepancy bound $0.2075d+1$. Check the
stated rational bounds on $\log_2 3$ by integer powers
and the coefficient in (b) by exact multiplication.
