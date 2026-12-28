---
name: theory/models_computation/tao_power_rate/L16123_words_in_coprime_powers/evidence
desc: |
  Compare signed digit sums between zeros of a carry, test the
  mismatch bound, and recover word positions and open-cylinder
  endpoints by modular arithmetic in four bases.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16123_words_in_coprime_powers/evidence

[[theory/models_computation/tao_power_rate/L16123_words_in_coprime_powers/_index|..]]

[[theory/models_computation/tao_power_rate/L16123_words_in_coprime_powers/evidence/main.py|main.py]]: ...

***

From the repository root run
```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L16123_words_in_coprime_powers/evidence/main.py
```
or append `--quick`. Both modes use exact integers, the
standard library, and repository evidence helpers and
take a few seconds or less.

For $(A,B,h)$ take $(2,3,9),(3,2,6),(6,5,4),(10,3,3)$
in full mode and $(2,3,6),(3,2,4)$ in quick mode.
Run through every $0\le x<A^h$.

- For positive $x$ compute the signed differences in $2h$
  digits of $x$ and $B^d x$ for $1\le d\le5$ or through
  two in quick mode. Reconstruct the carries, checking
  integrality and size. Between consecutive zeros verify
  the digit sums of equation (2) of the [proof](../_proof.md)
  directly. For a marked interval check its length bound
  and the mark at the right end.
- For each $1\le p<h$ compare changes in the low $h$
  digits after multiplication by $A^p-1$ with the bound
  using mismatches in $x$.
- For $2\le s\le h$ test the compact-set implication at
  $Q=A+1,A(A+1)$. For $0\le i,j\le2$ and $i\le s-2$,
  compare the two-digit cylinder at
  $A^i B^j(x\bmod A^s)/A^s$ modulo one with the actual
  digit pair in $B^j x$. Check boundary membership separately.

These are tests of the finite transport steps. They do not
test the asymptotic counts, the existence of the uniform
cover, or either published theorem.
