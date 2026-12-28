---
name: theory/wall/wallb/d2_d3/L16075_returns_with_leading_digits/evidence
desc: |
  Exact arithmetic returns to two modulo 3600 at consecutive
  lengths and across scheduled chains. Recompute the hop
  boundaries on the actual orbit.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/wall/wallb/d2_d3/L16075_returns_with_leading_digits/evidence

[[theory/wall/wallb/d2_d3/L16075_returns_with_leading_digits/_index|..]]

[[theory/wall/wallb/d2_d3/L16075_returns_with_leading_digits/evidence/main.py|main.py]]: ...

***

From the repository root run
```sh
uv run --no-sync python wiki/theory/wall/wallb/d2_d3/L16075_returns_with_leading_digits/evidence/main.py
```
or add `--quick`. Both modes take a few seconds or less,
using exact integers. For rate $a/b$, compute the hop
length by subtracting one from the bit length of $x^a$
and taking the integer quotient by $b$.

All examples return to $2\bmod3600$, using prefix $0101$,
24 adjustable pairs, and suffix $1100$ sending every input
to two modulo nine. The program checks the departure bits,
both endpoint residues, and the exact valuations at two,
three, and five of $x,x+1,x-1,x+3,3x+1,x+2$. It compares
the high bits and the bit-length shift at the return,
requires size change by a factor greater than 16 in the
specified direction, and checks every site is at least
$2^{16}$. For scheduled examples the program predicts the
boundaries at the interval center, chooses a nearby start,
and recomputes the hop count and final date by actual
iteration. The center need not work for arbitrary inputs.

The quick run uses $p=5$ and the full run uses $p=1,5,7$.
Each prefix is tested in both directions at $k=256,257$
with $A=k+20$. The scheduled runs use $A=3072$, with
one expanding hop and three contracting hops at $c=1/2$.
The full run adds the same hop counts at $c=2/3$ and
one hop in each direction at $c=1/3$.

The checks illustrate (a) and (b) and the endpoint data
used in (c) and (d). Existence for all large lengths and
the score conclusions rely on the [proof](../_proof.md).
