---
name: theory/models_computation/tao_power_rate/L15861_individual_jumps_at_binary_thresholds
desc: |
  One escaping start forces a large positive jump in
  the binary loss within bounded time of each late odd
  departure. Without escape all jumps vanish uniformly.
  Two finite grids recover the largest jumps with
  exponentially small error. This leaves cycles open.
tags: []
sources: []
id: L15861
statement: |
  Use positive T(2u)=u, T(2u+1)=3u+2, binary logs,
  theta=log 3, J_n the odd count in n steps,
  Z_n(x)=2^n 3^(-J_n(x)) T^n x, Q=lim Z_n allowing
  infinity. Sum 1/b over x>=1 and b=2^(k+s), k integral,
  with Z_n(x)<=b<Z_(n+1)(x) to get L_n(s). It is finite
  and right continuous with left limits. Write I_n(s)=
  L_n(s)-L_n(s-), H_n=sup_s I_n(s). At phase log y-j theta
  modulo one, y positive odd, 0<=j<=n+1 integral with 3
  not dividing y if j>0, I_n=B_(n,j)(y)-B_(n+1,j)(y),
  where B_(t,j)(y) sums 1/Z_t on starts of count j
  with odd part of T^t x equal to y. Elsewhere I_n=0.
  If no positive orbit escapes to infinity, sup_s abs(I_n(s))
  tends to zero. For each escaping x, Q(x)<infinity and
  some integer D>=1 works for all large r with T^r x odd.
  For some r<=n<r+D, I_n(log Z_r(x))>=1/(2D Q(x)).
  Then liminf_(M to infinity) sum_(0<=n<M) H_n/M
  >=1/(2 theta D Q(x)). At m=3^(n+1) or 2^(2n) let
  s_a=log(1+a/m) and restrict L_n to x<2^(n-2) to get F.
  The maximum of F(s_a)-F(s_(a-1)) for integral 1<=a<=m
  equals H_n+O(n (sqrt(3)/2)^n) as n grows. The same
  error holds for the maximum absolute grid difference
  versus sup_s abs(I_n(s)). [map: shortcut T]
status: proved
tier: 0
depends_on: [L13897, L14150]
created: 2026-12-27T02:29:53Z
updated: 2026-12-27T02:29:53Z
---

# theory/models_computation/tao_power_rate/L15861_individual_jumps_at_binary_thresholds

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15861_individual_jumps_at_binary_thresholds/_proof|_proof]]: Count both endpoints at one reduced phase. Split the
inverse branches and truncate after grouping by an
observed site and count. For a fixed source, repeated
visits on a cycle have a uniform binomial bound.

[[theory/models_computation/tao_power_rate/L15861_individual_jumps_at_binary_thresholds/evidence/_index|evidence/]]: Count exact jumps from both inverse branches, then
compare individual cell differences with the endpoint
weights of the finite forward sum on two grids.

***

**One escaping orbit forces individual positive jumps of the
binary loss on a set of dates of positive lower density.**

## Statement

Use $T(2u)=u$, $T(2u+1)=3u+2$ on positive integers. Use
binary logs, $\theta=\log 3$, and $J_n(x)$ the number of
odd departures before date $n$. Set
$$
 Z_n(x)=2^n3^{-J_n(x)}T^nx,\qquad Q(x)=\lim_n Z_n(x)\le\infty.
$$
At phase $s\bmod1$ put
$$
 \begin{aligned}
 W_n(x;s)&=\sum_{k\in\mathbb Z}2^{-k-s}
                    [Z_n(x)\le 2^{k+s}<Z_{n+1}(x)],\\
 L_n(s)&=\sum_{x\ge1}W_n(x;s),\\
 \mathcal J_n(s)&=L_n(s)-L_n(s-),\qquad H_n=\sup_s\mathcal J_n(s).
 \end{aligned}
$$
At each date $L_n$ is finite and right continuous with left
limits. Write $Y_t(x)$ for the odd part of $T^tx$ and
$$
 B_{t,j}(y)=\sum_{\substack{x\ge1:\ J_t(x)=j\\Y_t(x)=y}}
                    \frac1{Z_t(x)} .
$$
All nonzero jumps are at $s=\log y-j\theta$ modulo one for
a unique positive odd $y$ and integer $0\le j\le n+1$ subject
to $3\nmid y$ when $j>0$. At each such reduced pair,
$$
 \mathcal J_n(\log y-j\theta)=B_{n,j}(y)-B_{n+1,j}(y).           \tag{1}
$$

If no orbit escapes to infinity, then
$\sup_s|\mathcal J_n(s)|\to0$. For each escaping $x$ we
have $Q(x)<\infty$ and there is an integer $D_x\ge1$ such
that for every sufficiently late $r$ with $T^rx$ odd,
$$
 \max_{r\le n<r+D_x}\mathcal J_n(\log Z_r(x))
                  \ge\frac1{2D_x Q(x)}.                         \tag{2}
$$
In that case
$$
 \liminf_{M\to\infty}\frac1M\sum_{0\le n<M}H_n
                 \ge\frac1{2\theta D_x Q(x)}.                   \tag{3}
$$

Use either $m=3^{n+1}$ or $m=2^{2n}$, $s_a=\log(1+a/m)$,
and $F_n(s)=\sum_{1\le x<2^{n-2}}W_n(x;s)$. As $n$ grows,
$$
 \max_{1\le a\le m}\big(F_n(s_a)-F_n(s_{a-1})\big)
                =H_n+O\big(n(\sqrt3/2)^n\big) .                \tag{4}
$$
Here $a$ is integral. The same error applies to the maximum
absolute grid difference versus $\sup_s|\mathcal J_n(s)|$.

## What it says

Even a subsequence of averages in (3) tending to zero
would rule out escape. By (4) one can use only rational
thresholds in this test. The choice of phase in (2) uses
the height at the departure date and stays fixed through
the whole window.

## What it does not give

The waiting window and the first date of applicability are
not effective tests for escape. The criterion allows
additional cycles. The grid estimate concerns differences
of loss values. It gives no identity between a finite
maximum of the values and their supremum.

## What was on file and what is new

[[theory/g2_divergence/L14021_first_crossing_curve/_index|L14021]]
uses crossings of $x/Z_n(x)$ with a cutoff on starts and
weights $1/x$. Its odd-start test detects a miss of one.
Here a jump includes both ends of every crossed interval
on a logarithmic circle. Repeated visits on cycles are
allowed even in the vanishing direction. A lower bound on
a loss value alone would allow many small jumps to accumulate.

**The search behind "new".** On 2026-12-27 the ledger,
related theory and research, and library cards were checked
for jumps in phase, moving thresholds, reciprocal loss,
and crossing curves. This is a local comparison. There was
no external literature search.

## Standing

Proved, tier 0. The argument comes from working notes on
jumps of the binary loss. The card author (GPT-6) derived
the jump formula, the uniform estimate over repeated
visits, the escape criterion, and the two grid bounds.
A separate reader (GPT-6), independent of the writer of
the notes and of the card author, read the working proof
and checked the scope of the reduced pairs and the split
at visits. This was a source reading only.

**Dependency roles.** At tier 0,
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897 (2)]]
bounds the group sums of a single input trit, and the
elementary part of
[[theory/g2_divergence/L14150_occupation_of_distinct_orbit_segments/_index|L14150]]
bounds the reciprocal sum on an escaping orbit. The card
author read these statements and takes them as given.

## How to verify

In the [proof](_proof.md), check the split at each visit to
one, the order of truncation in (2), and the single overlap
factor $D_x$ in (3). The
[[theory/models_computation/tao_power_rate/L15861_individual_jumps_at_binary_thresholds/evidence/_index|exact checks]]
compare jumps from two inverse counts and test the grids
on truncated forward sums.

## Roadmap

The jump criterion is proved. Vanishing of the lower mean
in (3) remains open and would imply
[[theory/spine_potential/L529_no_divergent_orbit/_index|L529]].
