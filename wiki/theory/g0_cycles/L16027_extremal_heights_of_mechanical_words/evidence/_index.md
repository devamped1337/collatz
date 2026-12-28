---
name: theory/g0_cycles/L16027_extremal_heights_of_mechanical_words/evidence
desc: |
  Certify both numerical bounds by rational arithmetic.
  Test weighted means and errors at six base pairs, enumerate
  short rational cycles of both signs, and realize mechanical
  traversals through more than ten billion odd steps by repetition.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g0_cycles/L16027_extremal_heights_of_mechanical_words/evidence

[[theory/g0_cycles/L16027_extremal_heights_of_mechanical_words/_index|..]]

[[theory/g0_cycles/L16027_extremal_heights_of_mechanical_words/evidence/main.py|main.py]]: ...

***

Run from the repository root with

    nice -n 19 uv run --no-sync python wiki/theory/g0_cycles/L16027_extremal_heights_of_mechanical_words/evidence/main.py

or append `--quick`. Allow about ten seconds in full mode
and a few seconds in quick mode. Both use the repository evidence
helpers, Python fractions, FLINT integers and rationals, and
256-bit Arb enclosures from `python-flint`. A failed comparison
or an undecided strict inequality fails the run.

**Numerical bounds.** Both modes compute the two logarithm
intervals in Section 6 of the [proof](../_proof.md) with exact
fractions. They check the enclosure for $\lambda$, the upper
bound on $\mu^-$, coprimality, both rows of the table, and the
strict difference of limits in the rational example of Section 5.

**Means and errors.** Take
$$
 (\alpha,\beta)=(2,3),(2,5),(3/2,7/3),(2,1/3),(4,2),(2,1).
$$
For $1\le K\le48$ (quick, $12$) take
$A=\lfloor K\lambda\rfloor+i$ with $-1\le i\le2$, omitting
$D=0$. Exact comparisons of powers locate the floor. These
are $1080$ types (quick, $270$). Compute both sums by Horner's
rule with rational inputs and compare their normalized values
to weighted means evaluated from residues. Each difference
ball must contain zero with radius below $2^{-150}$.
Check the strict bounds in (a) off $K\mid A$ and the equalities
exactly at $K\mid A$.

For $1\le q\le13$ take the floor and ceiling of $q\theta$
as numerators, also including $\pm3$ for $q=2$, retaining
each reduced fraction once. Compute $n_c$ exactly. When
$n_c>2$, check that at least one hypothesis of the last
sentence of (b) fails. The extra numerators include negative
shifts with $n_c>q$. Check the first error bound of (b)
against each signed choice of mean and the second by
bounding $\max_j w_j/W$. There are $37\,012$ signed tests
(quick, $7838$). For $(4,2)$ also check
$N_L=(3K+1)2^{K-3}$ at $A=(K+1)/2$ for all odd $K\le95$
(quick, $23$).

**All short words.** Enumerate each nonzero binary word
with $1\le A\le13$ (quick, $8$). Compute the starting
numerator by affine composition and iterate the appropriate
rule on the common denominator $|2^A-3^K|$, where $K$ counts
the ones. Check positivity, parity, closure, the minimum
against $N_L/|D|$, and the largest odd site against $N_U/|D|$.
Require simultaneous attainment in every type. This covers
$16\,369$ words in $91$ types (quick, $502$ in $36$).

**Long traversals.** Repeat the lower mechanical word at each
type $(k,a)$ in the table. The pair $(K,A)$ equals $(hk,ha)$.
Quick mode takes the first two rows.

| $k$ | $a$ | Copies $h$ | $K$ | Odd rule |
| ---: | ---: | ---: | ---: | --- |
| 971 | 1539 | 1030 | 1000130 | $(3x+1)/2$ |
| 665 | 1054 | 1504 | 1000160 | $(3x-1)/2$ |
| 79335 | 125743 | 126048 | 10000018080 | $(3x+1)/2$ |
| 111202 | 176251 | 89927 | 10000062254 | $(3x-1)/2$ |

Check the repeated offset, size threshold, and sign. Compute
both mechanical numerators at $(k,a)$ in integers. Start
at the floor value and verify every odd gap, each odd
numerator, the two extrema, and closure. The path repeats
because $\lfloor(j+k)a/k\rfloor=\lfloor ja/k\rfloor+a$.
The ceiling has the same translation law and $A/K=a/k$,
so both normalized extrema are unchanged on repetition.
Check the two signed errors against (2) with $n_c=1$,
$2^{|\delta|}<3$, and the full $K$, and check the stated
bound on the minimum.

The examples with large $K$ test traversals of shorter
cycles. They do not exhibit cycles of least odd period
$K$. The [proof](../_proof.md) supplies the estimates for
arbitrary types and the uniform limit.
