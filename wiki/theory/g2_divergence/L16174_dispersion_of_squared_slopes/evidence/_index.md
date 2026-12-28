---
name: theory/g2_divergence/L16174_dispersion_of_squared_slopes/evidence
desc: |
  Check elimination ranks, determinant factors, weighted
  composition moments and shifted periodic coordinates in
  finite examples.
tags: []
sources: []
created: 2026-12-27T10:46:58Z
updated: 2026-12-27T10:55:41Z
---

# theory/g2_divergence/L16174_dispersion_of_squared_slopes/evidence

[[theory/g2_divergence/L16174_dispersion_of_squared_slopes/_index|..]]

[[theory/g2_divergence/L16174_dispersion_of_squared_slopes/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L16174_dispersion_of_squared_slopes/evidence/main.py
~~~

Allow a few seconds. The program uses Python integers and fractions,
the repository checker and the shortcut in `scripts/collatz_controls.py`.

**Elimination.** Form the perturbation matrices with the degree lists
$(2),(3),(1,2),(2,2),(1,1,1)$ outside the distinguished variable.
For $n$ one greater than the length of the list, use the products
of $(x_l-i)^{d_l}$ for $1\le i\le n$, multiplied by monomials of
individual degrees below $(n-1)d_l$. Check full row rank by rational
elimination. For $1\le a,b\le7$ check the diagonal product $z^{ab}$
of the two-variable monomial example at $z=2,3$.

**Determinants.** Enumerate all weak compositions of $d$ into
$n l$ parts for
$$
 (n,l,d)=(2,1,12),(3,2,12),(4,2,6),(4,3,5).
$$
Quick mode uses the first two triples. For zero-based row $i$ use
weight $i-2$. Compare the mean and variance of the weighted sum
divided by $d$ with the composition formulas. For
$r=\max(1,\lfloor d/(2nl^2)\rfloor)$ count the monomials having
every lower diagonal exponent at least $r$ by subtracting $r$ from
these exponents. Test the cancellation in a two-column determinant
when one column is a multiple of the other modulo $2^j$ for
$1\le j\le8$.

**Parameters and paths.** Check the pruning, concentration, index
and scale-count inequalities with integer bit lengths for $2\le h\le128$
(through 16 with `--quick`). Use the period lists
$(10,1,0),(011,10,1),(1,110,00,1)$ with two, three or five copies of
each period independently. Lift each of the 135 resulting words to
an integer start by fixing its successive low bits and adding
$2^{2t}$ for word length $t$. Check the departure parities, the two
endpoint expressions for each shifted coordinate and the differences
at adjacent pieces.

These tests exercise individual identities. They do not prove the
elimination order, the separated-scale exclusion or the tail bound.
The test sizes do not reach the stated onset of dispersion.
