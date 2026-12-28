---
name: theory/spine_potential/L14646_half_floor_count_by_high_residues/evidence
desc: |
  The table of the clock, with 10,000 cells, and its check with
  outward rounding: the saving in every cell, the contraction, at
  most 28 heads and fewer than 15.6101 H odd terms. The number nu
  is enclosed, and two finite steps are tested on small starts.
  The bound of the claim is asymptotic and is not tested.
tags: []
sources: []
created: 2026-12-24T09:52:30Z
updated: 2026-12-26T05:00:01Z
---

# theory/spine_potential/L14646_half_floor_count_by_high_residues/evidence

[[theory/spine_potential/L14646_half_floor_count_by_high_residues/_index|..]]

[[theory/spine_potential/L14646_half_floor_count_by_high_residues/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/spine_potential/L14646_half_floor_count_by_high_residues/evidence/main.py
~~~

The run takes a few seconds. With `--quick` the tests on small starts
use smaller ranges. The program uses Python integers and rationals
and the repository checker. It reads `assets/clock.txt` and no other
data.

**The arithmetic.** Each real constant is held between two integers in
units of $10^{-50}$, and every operation rounds outward. Logarithms
come from the series of the inverse hyperbolic tangent, with an
explicit bound for the tail. The clock is computed in exact rationals.
No floating-point number enters a check.

**What is checked.**

1. $\log_2 3<1.584962500722$.
2. The table has 10,000 cells, with $47/142\le b_c\le2/5$ and
   $1/2\le p_c<\log_3 2$.
3. The saving (2.1) of the
   [[theory/spine_potential/L14646_half_floor_count_by_high_residues/_proof|proof page]]
   holds in every cell with $\sigma=93/2500$ and a margin above
   $10^{-7}$.
4. The contraction (2.2), and the passage of every cell that is not
   last to a lower cell.
5. A descent has at most 28 heads, and the largest clock lies between
   $15.6100$ and $15.6101$, below 16.
6. $0.07508868<\nu<0.07508869$, and the saving per bit is below
   $0.07508869$ in every cell.
7. The starts up to $2^m$ have distinct words of $q\ge m$ letters for
   every $q\le14$. The weight of a word does not decrease in its
   number of ones, at three rational biases.
8. The product in (2.4) is below 2 for every odd start
   $2^7\le x<2^{14}$ and every prefix of $1\le q\le20$ steps with
   $x,T(x),\ldots,T^{q-1}(x)$ all at least 16.
9. $N(1)=1$ and $N(H)=0$ for $2\le H\le16$.

**The retained file.** Each line of `assets/clock.txt` holds a cell,
the numerator of $p_c$ over 100000 and the numerator of $b_c$ over
10000. A floating-point search over densities and ratios found the
table. The search is not part of the proof: the program checks every
condition that the proof uses.

**What the run cannot show.** The bound of the claim holds for large
$H$, with a threshold that is not effective. Item 9 agrees with it
and gives no evidence for the exponent. The estimate of L14538 is an
input and is not tested.
