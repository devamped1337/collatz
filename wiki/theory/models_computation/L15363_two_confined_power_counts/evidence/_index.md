---
name: theory/models_computation/L15363_two_confined_power_counts/evidence
desc: |
  Check five folded norm inequalities, the two exponents and
  finite coding examples by integer and rational arithmetic.
created: 2026-12-26T09:42:14Z
updated: 2026-12-26T09:42:14Z
---

# theory/models_computation/L15363_two_confined_power_counts/evidence

[[theory/models_computation/L15363_two_confined_power_counts/_index|..]]

[[theory/models_computation/L15363_two_confined_power_counts/evidence/main.py|main.py]]: ...

***

From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/L15363_two_confined_power_counts/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/L15363_two_confined_power_counts/evidence/main.py --quick
~~~

Both modes run the complete check in a few seconds. They use the
shared tools package, rational arithmetic and gmpy2 integer powers
and roots. There are no external input files.

## The five inequalities

The checker constructs all 193 weights for each power in the
[[theory/models_computation/L15363_two_confined_power_counts/_proof|proof]].
It uses $b_j=4^{-j}\binom{2j}{j}$ for the sine moments and
subtracts $b_{320}$ inside the integral bound. It rounds the
constant and the tail separately in units of $1/Q$, $Q=10^{15}$.

For each order $k=A/B$ in lowest terms, seven iterations from
the constant vector $Q$ choose a positive integer vector $V$.
For $M=b^3$, let $S_l$ be the lift sums with integer weights
$Q c(j)$ and child index
$(17-b)(w+lM-j)/b\bmod M$ for $j\equiv w\bmod b$. Use the update
$$
 \begin{aligned}
 W(w)&=\left\lfloor
  \left(\sum_{l=0}^{b-1}\lfloor S_l^k\rfloor\right)^{1/k}
 \right\rfloor,\\
 V_{\rm next}(w)&=1+\lfloor QW(w)/W(0)\rfloor .
 \end{aligned}
$$

The certificate uses only the final vector. At each row put
$H=QL_i V(w)$. The checker finds integers $r_l$ by rounding
$Q(S_l/H)^k$ strictly upwards. It requires
$$
 r_l^B H^A>Q^B S_l^A\quad(0\le l<b),\qquad
 \sum_l r_l<Q .
$$
These comparisons give $\sum_l(S_l/H)^k<1$ directly. The
minimum values of $Q-\sum_l r_l$ over the 729 rows for $b=9$
and the four sets of 512 rows for $b=8$, in table order, are
83846, 746476, 616670, 528178 and 920935.

## Exponents and finite horizons

The logarithm bounds use 64 binary places and directed rounding
on each integer numerator and denominator. The checker verifies
the exponents $0.483463$ and $0.277801$ with buffers $10^{-8}$
and $10^{-6}$ respectively, the reciprocal dimension calculation,
the binary taper identities and both deadline ratios.
It takes the Mahler rates $267490555/10^8$ and $2.572222258$
as inputs. The
[[theory/models_computation/L14499_coupled_mahler_count/evidence/_index|L14499 left certificate]]
and
[[theory/models_computation/L15362_terminal_collisions_for_mahler_words/evidence/_index|L15362 terminal bounds]]
have separate replays.

For Mahler's test the checker compares backward words with
forward images of half-open intervals through date 12 for
$2^{12}$ consecutive floors starting at 17. For the binary test
it compares predicted residues with actual shortcut words at
four triples, including the odd endpoint, for $8^4$ consecutive
values of $(x+7c)/2$ starting at 32 for each $c=-1,1,3,7$.
It also checks 1024 distinct starts in one interval of length
$8^{12}$ at $c=9^{10}$ through 16 triples.

The examples test coding at finite horizons. The separation
lemma, the passage from the folded norms to uniform interval
bounds and the conclusions about infinite words require the proof.
