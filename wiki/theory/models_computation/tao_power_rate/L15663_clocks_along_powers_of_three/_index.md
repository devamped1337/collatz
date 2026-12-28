---
name: theory/models_computation/tao_power_rate/L15663_clocks_along_powers_of_three
desc: |
  A record of a tilted minimum or a first visit along powers of
  three must deviate often from any separated sequence. Rare
  positive jumps carry the growth of adjusted counts. No visit
  is assumed for the minimum law.
tags: []
sources: []
id: L15663
statement: |
  Use T(2x)=x, T(2x+1)=3x+2 on positive integers, J_t the
  odd count before t. Let B=floor(log_2 H) as H tends to
  infinity. For j in any H consecutive positive integers I and
  any positive odd n put x_j=3^j n. Let h_j first minimize
  2^(t/16)T^t x_j over integers t>=0. Alternatively take the
  first visit to a fixed finite set of positive integers. Record
  (T^(h_j)x_j,h_j,k_j), k_j=j+J_(h_j)(x_j), using a single
  miss symbol. Let z_j be any one real function of the finite
  record throughout I, infinite on misses. For fixed c>0 and
  any real sequence with abs(w_i-w_j)>=c abs(i-j), uniformly
  in I,n,function and sequence, for fixed x>=0 the fraction
  with abs(z_j-w_j)>cx sqrt B is at least erfc(2x)-o(1).
  For every W>=0 the number within W is at most
  (1+floor(2W/c))(C_n+o(1))H/sqrt B with C_n of L15661.
  The record changes at most (C_n+o(1))H/sqrt B times.
  For fixed n, I=1,...,H and fixed p>1,
  sum_(1<=j<H) max(k_(j+1)-k_j,0)^p/H >>_p B^((p-1)/2),
  requiring all powers with j>=1 to visit in the visit case. [map: shortcut T]
status: proved
tier: 0
depends_on: [L15661]
created: 2026-12-26T23:11:48Z
updated: 2026-12-26T23:11:48Z
---

# theory/models_computation/tao_power_rate/L15663_clocks_along_powers_of_three

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15663_clocks_along_powers_of_three/_proof|_proof]]: Bound the number of early minima, count fits within each run,
then sum the positive increments over the few changes.

[[theory/models_computation/tao_power_rate/L15663_clocks_along_powers_of_three/evidence/_index|evidence/]]: Compute tilted minima and visits to seven. Check the capacity
of each run and the positive increments of adjusted counts.

***

**Along powers of three the minimum dates and adjusted
counts are constant on long runs. This limits how often a
prediction that separates the exponents can be accurate.**

## Statement

Use positive $T(2x)=x,T(2x+1)=3x+2$, with $J_t$ the number
of odd departures before date $t$. Let $I$ be an interval
of $H$ consecutive positive integers, $B=\lfloor\log_2 H\rfloor$,
$H\to\infty$. For any positive odd $n$ put $x_j=3^j n$.
Let $h_j$ be the first integer $t\ge0$ minimizing
$2^{t/16}T^t x_j$. Alternatively take the first visit,
including date zero, to a **fixed** finite set of positive
integers. Record
$$
      (T^{h_j}x_j,h_j,k_j),\qquad k_j=j+J_{h_j}(x_j),
$$
using one common symbol on misses. Let $z_j$ be any real
function of the finite record, the same function throughout
$I$, with $z_j=+\infty$ on misses.

For fixed $c>0$ let $w_j$ be any real sequence on $I$ with
$|w_i-w_j|\ge c|i-j|$. Uniformly in $n,I$, the function
and the sequence, for each fixed $x\ge0$,
$$
 \frac1H\#\{j\in I:|z_j-w_j|>cx\sqrt B\}
                  \ge\operatorname{erfc}(2x)-o(1).             \tag{1}
$$
With $C_n$ as in L15661 (2), uniformly for $W\ge0$,
$$
 \#\{j\in I:|z_j-w_j|\le W\}
 \le (1+\lfloor2W/c\rfloor)(C_n+o(1))H/\sqrt B.               \tag{2}
$$
The entire record changes at most $(C_n+o(1))H/\sqrt B$
times between adjacent positions in $I$.

For fixed $n$ on $I=\{1,\ldots,H\}$ and any fixed $p>1$,
$$
 \frac1H\sum_{1\le j<H}\bigl((k_{j+1}-k_j)_+\bigr)^p
                      \gg_p B^{(p-1)/2},\quad y_+=\max(y,0).  \tag{3}
$$
In the visit case assume for (3) that every $x_j$, $j\ge1$,
visits the set.

## What it says

Write $\theta=\log_2 3$, $\gamma=1-\theta/2$ and
$u_j=(j\theta+\log_2 n)/\gamma$. Taking $z_j=h_j$ and
$w_j=u_j$ shows that any band of width $o(\sqrt B)$ around
this prediction captures only $o(H)$ dates. Taking $z_j=k_j$
and $w_j=j+u_j/2$ gives the same conclusion for unadjusted
counts around $u_j/2$. Misses are outside both bands.
Whenever all records are finite the unadjusted counts drop
by exactly one on all but $O(H/\sqrt B)$ adjacent pairs.

## What it does not give

The lower bound in (1) uses only agreement on consecutive
runs. It does not identify the limiting error law of an
actual clock. The visit assertions do not estimate the
number of misses or allow the target set to move with $H$.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14131_joint_landing_time_and_label/_index|L14131]]
gives the clock law for starts sampled through a height.
[[theory/models_computation/tao_power_rate/L15493_descent_in_geometric_progressions/_index|L15493]]
treats descent and parity blocks along geometric progressions.
Here runs of equal records force a lower bound for the
spread of clocks at a fixed multiplier.

**The search behind "new".** On 2026-12-26 the ledger,
theory, research, library, paper parts and pending work were
searched for $3^j n$, fixed rays, minimum clocks, exponent
intervals and $\operatorname{erfc}(2x)$. No outside
literature search was made.

## Standing

Proved at tier 0. A working note by an Astra writer supplied
the run argument and jump estimate. An Astra reader independent
of the writer and the card's author checked the source argument
and emphasized the fixed target condition. The Astra author
of this card read the full argument and derived the proof
with an explicit count per run. The input is used at tier 0
without rederiving its proof. No independent verification
record is filed.

**Dependency roles.** [[theory/models_computation/tao_power_rate/L15661_agreement_along_powers_of_three/_index|L15661 (1), (2)]]
gives the probability of a whole window agreeing and the
number of runs.

## How to verify

In the [proof](_proof.md), compare the tilted size at $B$
with every date before $M$. Keep the original run partition
when deleting early minima. The [[theory/models_computation/tao_power_rate/L15663_clocks_along_powers_of_three/evidence/_index|finite checks]]
test both types of records, exact window counts and positive
increments.

## Roadmap

The bounds hold for arbitrary functions of the stated records.
Attainment of the band bound by a function of the record
does not follow from assigning separate values to runs.
