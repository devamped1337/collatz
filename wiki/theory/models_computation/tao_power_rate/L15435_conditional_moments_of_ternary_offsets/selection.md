---
name: theory/models_computation/tao_power_rate/L15435_conditional_moments_of_ternary_offsets/selection
desc: |
  A marking argument for rare intervals with nonlocal tests.
  It bounds carry entropy on the unmarked part and the cost
  of describing a disjoint marked family.
tags: []
sources: []
created: 2026-12-26T07:56:12Z
updated: 2026-12-26T07:56:12Z
---

# theory/models_computation/tao_power_rate/L15435_conditional_moments_of_ternary_offsets/selection

***

For the [[theory/models_computation/tao_power_rate/L15435_conditional_moments_of_ternary_offsets/paths|path estimate]] and the
[[theory/models_computation/tao_power_rate/L15435_conditional_moments_of_ternary_offsets/mixed_norms|trit comparison]] of L15435.
This extends `ph_count_marks` in
`paper/parts/p04_backward_tree/prescribed_histories.tex`
when a test can inspect all labels and earlier trits.
Only simultaneous probability bounds on disjoint intervals
are needed.

## 1. Assumptions and conclusion

Use the reversed dates, drift $a(D_i)$, carries, and conditional
entropies $h_i$ of the path estimate. Consider the following
data before the carries are drawn. Give all the labels, including
independent exterior labels, and any observation $X$ used in
defining $h_i$. The reference has independent labels of law
$\Pi$. Denote the divergence of the data law from the reference
by $J$. Let $K\to\infty$ with $B+K_D+J=O(K)$.

At length parameter $m$, let $E_0\subset[0,n)$ be a set of
centers specified by these data. Each center has a fixed test
interval, either $[i,i+m)$ or $[i-m,i+m)$. Require a bound
$e^{-c_0 m}$ per center on the reference probability of
simultaneous membership for any fixed family with disjoint
intervals. Require this also jointly with label events on
mutually disjoint outside intervals, multiplying by their
reference probabilities. A sufficient condition is the same
product bound for the tests given all labels. Purely local
label tests of that rarity work too.

One can mark centers so that

$$
 \lim_{m\to\infty}\limsup
    K^{-1}\mathbb E\sum_{i\in E_0\ \mathrm{unmarked}}h_i=0.        \tag{1}
$$

Any disjoint family of successful test intervals chosen from
the data, each center within $m$ of a mark, has a description
$\mathcal S$ specifying the family with

$$
 H(\mathcal S)\le O(1)+o_m(1)J,\qquad
 \mathbb E b_0\ll(1+J)/m                                      \tag{2}
$$

for $b_0$ members. In particular in the symmetric case choose
a maximal disjoint family at marked centers, with fixed ties.
Expanding the radii to $3m$, clipping to the word, and merging
overlaps or touching intervals covers all marked centers, with
at most $b_0$ components of total length at most $6mb_0$.

## 2. Separation

Fix $c>0$ with $c C_1<\mathbb E_\Pi a$, where
$C_1=t\log_2 3+1$, and choose $0<\xi<\min(c/8,1/16)$.
Take $A_0=c' m$ with $0<c'<c_0$, and

$$
 A_{j+1}=A_j^{5/4},\qquad \rho_j=\lceil2^{A_j^{1/4}}\rceil .
$$

At each $i\in E_j$ test $L=2^l$ for
$A_j^{2/7}\le l\le A_j^{3/10}$. Fail the scale if another
$E_j$ point is at distance in $[\xi L/4,8L]$ or if some
length-$L$ interval to the right inside that range has drift
sum below $cC_1 L$. Keep $i$ in $E_{j+1}$ if the passing
scales have less than half the total weight $\sum_l 1/l$.
Mark $i\in E_j$ whenever $1\le n-i\le20\cdot 2^{A_j^{3/10}}$
at any stage.

Membership at stage $j$ costs probability at most $e^{-A_j}$
per center for any fixed family with disjoint radius-$\rho_j$
intervals, jointly with outside label events as above.
The assertion at zero follows from the assumption. For a
retained site, at least a constant times $A_j^{2/7}$ failed
scales have disjoint annuli $[\xi L/8,10L]$ of distances.
Indeed each weight is at most $A_j^{-2/7}$, the total is
$\gg\ln A_j$, and a fixed spacing in $l$ separates annuli.

Each failure is witnessed inside that annulus by a stage-$j$
center together with its radius or by a label deviation.
Here $1/4<2/7$, and $3/10<5/16$ puts all witnesses inside
the new radius. For fixed witnesses apply induction including
all the disjoint label events. A drift deviation on a fixed
interval costs $O(e^{-c'' L})$ by bounded independent increments.
There are $O(L)$ choices per annulus, leaving a bound
$e^{-A_j/2}$ per failure since $\ln L=O(A_j^{3/10})$.
There are at most $2^{O(A_j^{3/10})}$ choices of scales per
center. The induction follows from $1+2/7>5/4$. No independence
of the center tests themselves was used.

## 3. Unmarked entropy

Condition on the data, so the centers are known. Write $\sigma_i$
for minus the log probability of the selected carry given the
data and previous carries. Its conditional mean is $h_i$.
For fixed $s>0$ truncate to $s\le\sigma_i\le U=m^{1/4}$.

At one passing scale partition the line into cells of length
$\lfloor\xi L\rfloor$. For each cell containing an unmarked
passing site take this cell and the next as an interval $J_0$,
clipped at the initial boundary. The following interval $I$
of length $L$ is inside the word by the marking rule. Its
drift sum is at least $cC_1L$ and $|J_0|\le cL$.
Given the path before $J_0$, the carries on $I$ determine
the carries on $J_0$. Indeed possible end projections of $J_0$
are separated by at least $3^{-t|J_0|}$, while $I$ confines
the projection to width at most $2^{-cC_1L}$ by the carry
equation. With endpoints fixed each intermediate difference
on the circle is killed by powers of both two and three.

As in the short word argument of `ph_count_marks`, the expected
truncated surprise on $J_0$ is bounded by
$O_s(U+\ln(2+L))$ times the expected number of active carries
on $I$. For a nonempty list of such carries one can encode
positions and values with $O_t(\ln(2+L))$ bits per entry.
If an all-zero list is possible, follow its unique $J_0$
word up to the first mismatch. The expected matched surprise
is at most $\sum_v(u_v-u_{v-1})e^{-u_v}\le1$, with $u_v$
the cumulative surprise along this word. If a matched letter
can count toward the truncation, the chance of activity on
$I$ is at least $1-e^{-s}$. The first mismatch costs at most
$U$ after truncation and forces activity. Given that prefix,
the code for $I$ bounds the remaining conditional entropy.

All points in $I$ are at distance between $\xi L/2$ and $3L$
from $E_j$ for large $m$ by the passing test. Thus the $I$
have bounded overlap over cells and scales of a stage.
Divide by $l$ and sum, using $U\le l$. Each unmarked site
leaving $E_j$ receives weight $\gg\ln A_j$ and all unmarked
sites eventually leave by the terminal marking rule.
Since $\sum_j 1/\ln A_j=5/\ln A_0$, the total expected
truncated cost on the unmarked part is $O_s(B/\ln m)$.

Discard small inputs $L_i\ge X_0$ by Section 2 of the path
estimate. At fixed $X_0$ the remaining dates have expected
number $O_{X_0}(1+B)$. These tests are known before each
carry. The omitted expected surprise per such date is at most
$s+3^t U e^{-U}$ by the finite alphabet of lifts. Take the
sequence limit, then $m\to\infty$, $s\downarrow0$, and
$X_0\to\infty$. This proves (1).

## 4. Description cost

For each chosen interval fix one witnessing mark and its
first stage $h$. For each $j$ take a maximal subset of those
marks with $h\ge j$ at mutual distances greater than $2\rho_j$,
of size $n_j$. A selected site with $h=j$ is a root at the
indicated distance from the terminal boundary. Otherwise
attach it to a selected site at stage $j+1$ at distance at
most $2\rho_{j+1}$. Attach each interval as a leaf to a
stage-zero site at distance at most $2\rho_0+m$.

For a fixed description the reference probability is at most
$e^{-V}$ where $V=\max(A_0 b_0,\max_j A_j n_j)$, by the
disjoint interval bound at the leaves and the separate stage
estimates. Use a prefix code with traversal and end symbols,
root stages and distances to the terminal boundary, and signed
displacements from parents. Integers of magnitude $u$ cost
$O(1+\ln(1+u))$ bits including the length. Since
$3/10,5/16<1/3$, the code length in nats is

$$
 O(1)+O\left(A_0^{1/3}b_0+\sum_j A_j^{1/3}n_j\right)
                       \le O(1)+o_m(1)V .
$$

The second estimate uses $\sum_j A_j^{-2/3}=o_m(1)$.
This bounds entropy by the expected length, whereas data
processing gives $\mathbb E V-H(\mathcal S)\le J$. Absorb
the small term to obtain (2). At fixed $n,m$ the first
marking stages are bounded by the terminal rule.

The code can also specify trit coordinates when each date
contributes between zero and $t$ trits read from the terminal
boundary, possibly capped at a fixed depth. Give each coordinate
relative to its parent's, with displacement at most $t$ times
the date displacement. Include the expanded endpoints relative
to the leaf at cost $O_t(\ln(2+m))$ per leaf. This obeys the
same length bound and only restricts the event of a description.
