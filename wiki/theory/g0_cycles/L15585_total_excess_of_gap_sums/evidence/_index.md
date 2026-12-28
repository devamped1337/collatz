---
name: theory/g0_cycles/L15585_total_excess_of_gap_sums/evidence
desc: |
  Check the logarithm certificate, the pair formula,
  each choice of translation lengths, and a completed
  determinant in the actual image lattice.
created: 2026-12-27T09:20:15Z
updated: 2026-12-27T09:20:15Z
---

# theory/g0_cycles/L15585_total_excess_of_gap_sums/evidence

[[theory/g0_cycles/L15585_total_excess_of_gap_sums/_index|..]]

[[theory/g0_cycles/L15585_total_excess_of_gap_sums/evidence/main.py|main.py]]: ...

***

Run from the repository root with Python and the repository tools.
The full run takes less than a second locally.

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L15585_total_excess_of_gap_sums/evidence/main.py
uv run --no-sync python wiki/theory/g0_cycles/L15585_total_excess_of_gap_sums/evidence/main.py --quick
~~~

Both modes make 17 checks. Only the first group is needed for
the [[theory/g0_cycles/L15585_total_excess_of_gap_sums/_proof|proof]].

## The logarithm certificate

Check the least common multiple bound through 600 and the two
powers needed for its induction. Use integer endpoint bounds
on all 20,000 mesh cells in Appendix A, without sampling the
interior. Check the two lower bounds and the coefficient and
decay margins by rational arithmetic. All these checks run
in both modes.

## Lag sums and translation choices

Use every cyclic list of $p$ gaps in $\{1,2,3\}$ with
$p<S<2p$ for $2\le p\le8$. Include repetitions because
the pair count and the width comparison also hold for them.
Compare the count from both lag orientations with the count
from unordered pairs. Where the trimming leaves a nonempty
interval, compare the number of core dates and the partner
lower bound for each exterior date. Use $2p$ times the
distances to avoid rounding. This tests 4,051 lists and
10,568 exterior dates. Quick mode stops at length six,
giving 429 lists and 724 exterior dates.

For $\tau=1/4$, $K_0=100$, $K=4$, $B'=2$, take the reduced
direction $(37,58)$ at slope $58/37$ and $(3,5)$ with
error $0$ or $\pm1/200$. Check the determinant, phase
budget, and time cost when a second direction is used,
and the phase and time cost in the interval case.

## A short side without a monic equation

Use the truncated quotient from Section 3 with generators
$X^2-1$ and $(X-1)(2Z^m-1)$ at lengths $3,2m$ for
$m=1,2,3$. This tests the algebra of the determinant
independently of the nontorsion and growth conditions
in Section 5.

At $X=1$ all $4m$ powers of $Z$ remain free. At $X=-1$
the equation $Z^m=1/2$ leaves $m$ powers. The fitting
shifts give precisely these relations by reducing first
in $X$, then in the second component. For
$j=km+r$ with $0\le r<m$ the image of $X^iZ^j$ in these
two spaces is
$$
             (e_j,(-1)^i 2^{-k} e_r).
$$
For integral lattice coordinates keep the first vector
$u$ and replace entry $r$ of the second vector $v$ by
$(8v_r-u_{3m+r})/2$. This makes all actual columns
integral. The columns with $i=0$ and the last $m$ with
$i=1$ have determinant of modulus one, checked directly.

For $0\le j<2m$ form the pencil columns for $i=0$,
then also for $i=1$ and $j<m$, using
$X^i Z^j(Z^{2m}-t)$. Complete with the first $2m$ free
monomials $Z^j$. Subtracting the corresponding $i=0$
columns from the $i=1$ columns gives a diagonal block
with entries $2(4t-1)$. The remaining determinant has
modulus one by the free component. Check the full
determinant against $|2(4t-1)|^m$ for integers
$-2m\le t\le2m$. At $t=1/4$ all the $i=1$ pencil columns
must coincide with the corresponding $i=0$ columns.
The loss of $m$ ranks matches the multiplicity of the
common power of the $m$ roots of $2Z^m-1$.

These examples test the denominator and repeated powers.
They do not certify the asymptotic entropy and degree bounds.
