---
name: theory/models_computation/tao_power_rate/L16048_final_gaps_of_neighbors
desc: |
  At the same date and odd count, final gap averages
  strictly above 7/4 force neighbors to meet. Equality
  allows endpoints two apart and many large positive
  sums of length differences at lag two.
tags: []
sources: []
id: L16048
statement: |
  Use positive T(2u)=u, T(2u+1)=3u+2. Write h_i(y) for
  the date of the (i+1)st odd site on the orbit from y,
  starting at date zero, and u_i(y)=T^(h_i(y)) y.
  Suppose n>=1 and h_n(x)=h_n(x+1)=h. Put H_j(y)=h-h_(n-j)(y)
  for 1<=j<=n. If the endpoints u_n differ, the row y
  with larger endpoint has 4H_j(y)<=7j for some j.
  For each n>=28 and h=2n-2 there are two fixed parity
  words and one residue rho mod 3^n such that every
  sufficiently large odd z in this residue occurs as
  u_n(x)=z, u_n(x+1)=z-2 with those words, common date h,
  min_j(4H_j(x)-7j)=0 and min_j(4H_j(x+1)-7j)=13.
  Use binary logs, B=log X, r=floor(B/8), N=floor(2B/(2-log 3)),
  R(y)=3y+2^v_2(y), L_i(y)=floor(log R^i(y)), b_i=2+L_i-L_(i+1)
  and V_i=b_i(x)-b_i(x+1). For each epsilon>0 there is
  c_epsilon>0 such that for all large X and each integer
  28<=n<=log_3(B)/2 at least X^(12/25-epsilon) integers
  X<=x<2X realize these words, endpoints and minima, with
  x reaching 1 and sum_(i=r..N-3) V_i V_(i+2)>=c_epsilon N.
  [map: shortcut T and odd-return lift R]
status: proved
tier: 0
depends_on: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16048_final_gaps_of_neighbors

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16048_final_gaps_of_neighbors/_proof|_proof]]: Bound the inverse sum on the larger row. Lift a pair
of rational words and choose two further inverse steps
to put many terminating paths in each octave.

[[theory/models_computation/tao_power_rate/L16048_final_gaps_of_neighbors/evidence/_index|evidence/]]: Replay all 1458 parent lifts for the branch inequality.
Check the rational pair, its integer lifts, and the signed
sums on explicit examples.

***

**If neighboring starts reach odd sites at the same date
with the same odd count, a strict lower bound of $7/4$ on
all final gap averages forces equality of the sites.**

## Statement

Take $T(2u)=u$, $T(2u+1)=3u+2$ on positive integers.
Starting at date zero, let $h_i(y)$ be the date of the
$(i+1)$st odd site and $u_i(y)=T^{h_i(y)}y$ that site.
Count visits with multiplicity. Suppose
$$
 n\ge1,\qquad h_n(x)=h_n(x+1)=h,\qquad
 H_j(y)=h-h_{n-j}(y)\quad(1\le j\le n).
$$
Thus $H_j$ measures the duration of the last $j$ odd
returns through date $h$.

**Strict bound.** If $u_n(x)\ne u_n(x+1)$, then on the
row $y$ with the larger endpoint,
$$
                   \min_{1\le j\le n}(4H_j(y)-7j)\le0.        \tag{1}
$$

**Equality.** For every $n\ge28$ take $h=2n-2$. There
exist two fixed words of departure parities of length $h$
and a residue $\rho_n\bmod 3^n$ such that every sufficiently
large odd $z\equiv\rho_n\bmod 3^n$ occurs for these words
with the indicated common date and
$$
 \begin{aligned}
 u_n(x)&=z, &u_n(x+1)&=z-2,\\
 \min_j(4H_j(x)-7j)&=0, &\min_j(4H_j(x+1)-7j)&=13 .
 \end{aligned}                                                \tag{2}
$$

**Many large sums.** Use binary logarithms and let
$$
 \begin{aligned}
 B&=\log X,\quad c=2-\log 3,\quad
 r=\lfloor B/8\rfloor,\quad N=\lfloor2B/c\rfloor,\\
 R(y)&=3y+2^{v_2(y)},\quad L_i(y)=\lfloor\log R^i(y)\rfloor,\\
 b_i(y)&=2+L_i(y)-L_{i+1}(y),\qquad V_i=b_i(x)-b_i(x+1).
 \end{aligned}
$$
Here $v_2$ is the exponent of two. For each $\epsilon>0$
there is $c_\epsilon>0$ such that for all sufficiently large
$X$ and each integer $28\le n\le \tfrac12\log_3 B$, at least
$X^{12/25-\epsilon}$ integers $x\in[X,2X)$ realize the
two words and (2), reach one from $x$, and satisfy
$$
                 \sum_{i=r}^{N-3}V_iV_{i+2}\ge c_\epsilon N.   \tag{3}
$$
The set of starts may depend on $n$.

## What it says

Strict inequalities on both rows force equality, hence
$R^i(x)=R^i(x+1)$ and $V_i=0$ for all $i\ge n$.
The examples in (2) rule out every smaller constant
even with strict inequalities. In (3) the first row
reaches one while the second still has a long interval
of large odd sites.

## What it does not give

The common date is essential to the comparison in the
proof. There is no assertion of a least depth in (2),
of failure to reach one from $x+1$, or of the size of
the mean signed sum over all neighbors.

## What was on file and what is new

[[../library/burda_2026_collatz_error_spectrum/lemma_4|Burda's Lemma 4]]
uses synchronization of neighbors to shorten a witness
to a fixed target.
[[theory/models_computation/tao_power_rate/L15487_differences_of_neighboring_binary_lengths/_index|L15487]]
studies phase limits of length increments. The criterion
here uses the last gaps of the actual paths. The equality
construction fixes both odd sites up to a common translation
and gives a lower count with a large signed sum.

**Scope of comparison.** The comparison covered the local
ledger, selected meeting and binary length claims, research
pages on mergers and lag two, and library cards on adjacent
starts. It makes no claim of outside priority.

## Standing

Author-recorded, tier 0. A working argument supplied the
gap test, the example, the weighted inverse branches, and
the construction for large sums. The card author (GPT-6)
derived all three parts, including uniformity in the indicated
depth range, and recomputed the finite certificate. No
independent verification record is filed.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.** The [proof](_proof.md) uses no other
claim as a premise. Section 3 uses a finite inequality on
the units modulo $729$. The comparisons above are context.

## How to verify

Check the unused tail of the geometric series in (1), the
parity at date $h$ in both lifts, and the three lifts of
each parent in the inverse tree. In the change of octave
check both endpoints after the second choice of gaps.
The [[theory/models_computation/tao_power_rate/L16048_final_gaps_of_neighbors/evidence/_index|integer checks]]
recompute the certificate and test the boundary examples.

## Roadmap

The strict criterion and the lower count concern one
common date. A mean estimate would also need control of
pairs with different dates and of other gap patterns.
