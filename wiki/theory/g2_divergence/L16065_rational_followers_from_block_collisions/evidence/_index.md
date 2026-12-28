---
name: theory/g2_divergence/L16065_rational_followers_from_block_collisions/evidence
desc: |
  Exact short collision census, unreduced generator examples,
  fiber counts, and agreement of entrance and terminal offset
  tests on selected words.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g2_divergence/L16065_rational_followers_from_block_collisions/evidence

[[theory/g2_divergence/L16065_rational_followers_from_block_collisions/_index|..]]

[[theory/g2_divergence/L16065_rational_followers_from_block_collisions/evidence/main.py|main.py]]: ...

***

Run from the repository root with

```sh
uv run --no-sync python wiki/theory/g2_divergence/L16065_rational_followers_from_block_collisions/evidence/main.py
```

Both modes use exact integer and rational arithmetic with the
standard library and the repository helpers. Allow a few seconds.
Add `--quick` for the shorter ranges below.

**All short collisions.** At $k=1,2,3$ enumerate all binary
words of length $2k-1$ and all nonzero difference vectors with
entries from $-8$ through 8. The signed collision counts summed
over words are $32,672,11856$, respectively. The numbers of
words failing $F$ are $2,4,0$. Check each collision pair by
forward division at all times, the determinant against the
least nonnegative integer follower, and the strict offset
bound in (4) of the [proof](../_proof.md). Quick mode stops
at $k=2$.

**The lattice and count.** For each of $11111111010$ and
$0010010101100$ three explicit collisions in `main.py` have
pairs equal to the first three positive multiples of a generator.
Check the size condition and the exact relations. The generators
are $(512,512)$ and $(1732,39168)$. They are minimal because
the multiplier and **all** the numerators together have greatest
common divisor one. A proper division in the lattice would have
to divide them all. On $010$ at $(17,8)$ and $00100$ at $(217,64)$
enumerate the box of Section 3. The maximum numbers of block
residues at one fixed first coordinate are 17 and 217. Both
examples need the allowance for a nontrivial common divisor.

**Two window searches.** For each selected word use every
$1\le q<72k$ and search once by the entrance residue modulo
$8^L$, once by the terminal residue modulo $9^L$. Require
identical sets of pairs after conversion, checking the paths
by division. The program requires $8k\kappa+72k<8^L/2$ on these
inputs. This forces every possible entrance to be the centered
representative, and $\Xi=\lambda^{-L}|Z_L|$ similarly forces
$|Z_L|<9^L/2$.

On $(01)^7 0$ the pairs are $(17t,8t)$ for $29\le t\le33$,
even though the exhibited collision passes the test. On the
Thue–Morse prefix of length $2k-1$ at $k=6,7,8,9,10,16$ the
window is empty. Quick mode takes $6,7,8$. The prefix of the
**repeated** level-three block at $k=6$ instead gives the
single pair $(202,-805936)$.

The checks give no example of failure at $k\ge6$ and do not
test its consequences on such an instance. The lower bound
from counting and both unbounded-length implications rely on
the proof. The selected prefixes do not exhaust any infinite
language.
