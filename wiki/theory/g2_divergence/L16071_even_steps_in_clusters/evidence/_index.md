---
name: theory/g2_divergence/L16071_even_steps_in_clusters/evidence
desc: |
  Check the constants and the alignment of pairs of dates.
  Realize sparse sets of even dates by ordinary rational
  orbits and test cancellation and divisibility on four
  grid cells.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g2_divergence/L16071_even_steps_in_clusters/evidence

[[theory/g2_divergence/L16071_even_steps_in_clusters/_index|..]]

[[theory/g2_divergence/L16071_even_steps_in_clusters/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L16071_even_steps_in_clusters/evidence/main.py
~~~

Both modes take a few seconds or less with the repository
tools and use only exact integer and rational arithmetic.
Neither mode follows an orbit through $2^{100}$ departures.
The program tests the steps in the
[[theory/g2_divergence/L16071_even_steps_in_clusters/_proof|proof]]
and its numerical inequalities.

Check the rational bounds on $\log_2 3$, the minimum step
size, the coefficient and dimension estimates, the real
tail, the height slope, and the window constants. For
$N=10007$ use every ordered pair of starts in
$\{719i:0\le i<10\}$. Find the colliding boxes and verify
the simultaneous approximation directly.

For a separate test take $N=1283$, $m=4$, and $D=2$.
Use all subsets of the five grid indices from 0 to 4.
Take the floor of the grid date at each chosen index,
adding zero at index 0, one at an interior index, and
minus one at index 4. Use denominators 1 and 3. Solve
the congruence in (1) for a positive coprime numerator,
then iterate with the denominator fixed and check all
parities and the exact segment identity. Use the actual
maximum absolute offset when clearing denominators.

The weighted product must give both factors in (3).
Cancel the degree-three row by an explicit vector, check
the integrality of all weighted product coefficients,
and verify the sign and divisibility in Section 3.
There are 64 segments. In 16 the cancellation adds
two nonzero terms to zero. These are small examples
of the algebra, outside the theorem's large-size range.

Finally, for $n=2^w-1$ with $1\le w\le20$ check the first
eight even dates against the elementary estimate with
$19/12<\log_2 3$ in place of $\log_2 3$. The first date
must be $w$ and the sum of all dates checked must be 2741.

With `--quick` take $i<4$ for the pairs, omit grid index 4
from the choices of even dates, and use $w\le6$ for the
integer test. This gives 32 segments, eight two-term
cancellations, and a sum of 491.
