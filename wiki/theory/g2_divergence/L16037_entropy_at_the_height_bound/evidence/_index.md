---
name: theory/g2_divergence/L16037_entropy_at_the_height_bound/evidence
desc: |
  Exact decoding of endpoint observations, divisibility and
  collisions for short replacement lists, and entropy equality
  for uniform sets mixed with a translate.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g2_divergence/L16037_entropy_at_the_height_bound/evidence

[[theory/g2_divergence/L16037_entropy_at_the_height_bound/_index|..]]

[[theory/g2_divergence/L16037_entropy_at_the_height_bound/evidence/main.py|main.py]]: ...

***

Run from the repository root with
~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L16037_entropy_at_the_height_bound/evidence/main.py
~~~
or add `--quick`. Both modes take a few seconds or less and
use integers, the standard library, and the repository
evidence helpers.

**Continuation.** For $m=12$ (quick 7) and every
$1\le x\le2^m$, form the numerator, odd count, and site
after $m$ steps. Check the affine identity and the bound
on the quotient of that site by $3^J$. For $b=1,4,m-1$,
decode the observation in Section 3 of the [proof](../_proof.md)
from the continuation numerator, its odd count, the initial
odd count $J$, and the quotient. Compare with direct reduction.

**Replacement.** Use the prefix $11$ followed by $K=4$
blocks (quick 3) of length three. Independently prescribe
one or two odd letters per block, activate any two blocks,
and try every pair of integers from 0 through 7. There are
$2^K\binom K2\cdot64$ lists. Compute the numerator forwards.
For differences from the all-zero replacement clear binary
denominators backwards to test every inactive-block
divisibility and the final divisibility of Section 4.
Check that each full inner residue has multiplicity at
most the product of $\lceil8/3^{k_i}\rceil$ over active
blocks.

At seven observed bits, 83 of 96 patterns of counts and
active blocks (quick 21 of 24) give a collision between
distinct inner residues. With all four counts one and the
last two blocks active, the digits $(0,0)$ and $(2,7)$
in backwards block order give 648 and 136. This checks an
actual tie and shows why the eventual separation cannot
be imposed on arbitrary short lists.

**Entropy.** For every nonempty subset of the residues
modulo eight (quick four) mix its uniform law equally with
each nontrivial translate in turn. For subset size $n$ and
combined multiplicities $c_i$ the entropy is at least
$\log_2 n$ exactly when $\prod_{c_i>0}c_i^{c_i}\le2^{2n}$.
Check that inequality, equality exactly for an invariant
set, and in that case the lower bound on set size by the
order of the shift.

These tests address finite identities and examples. They
do not establish the Subspace Theorem, its asymptotic
application, the conditional approximations, or the
classification of limit laws.
