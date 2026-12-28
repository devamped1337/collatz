---
name: theory/g2_divergence/div/L14637_lifetime_window_counts_of_both_exit_types/_proof
desc: |
  An exit determines its window and is one visit of the orbit to
  the block, so windows are at most as numerous as visits. The
  counts of visits in L980 and L14636 then give every bound.
tags: []
sources: []
created: 2026-12-24T09:53:53Z
updated: 2026-12-26T05:00:01Z
---

# theory/g2_divergence/div/L14637_lifetime_window_counts_of_both_exit_types/_proof

***

Use the notation of
[[theory/g2_divergence/div/L14637_lifetime_window_counts_of_both_exit_types/_index|L14637]].
[[theory/g2_divergence/div/L341_spray_window_census/_index|L341]] supplies
the definition of a down-window, and
[[theory/g2_divergence/L980_divergent_occupation_exponent/_index|L980]] and
[[theory/g2_divergence/L14636_level_counts_below_the_entropy_rate/_index|L14636]]
supply the bounds on $V_j$.

## 1. Windows and visits

Write $x_t=T^t(x_0)$. For odd $x_t$ with $v=v_2(3x_t+1)$ the Syracuse
step leads to $x_{t+v}$, and $x_{t+1},\ldots,x_{t+v-1}$ are even. So
the odd points of the orbit, in order, are its Syracuse sequence, and each
odd point has one time $t$. The values are distinct, so different odd
points of the orbit have different times.

Let $x_t$ be an exit of level $j$. The time $t$ fixes the rest of the
orbit, hence the window and its gap. The step from $x_t$ lands in one
place, so the exit has one type. Therefore the map from windows at level
$j$, of both types, to the times of their exits is injective. Each of
these times has $x_t\in B_j$. By L14636 (c),
$$
                       Q_j\le V_j.                            \tag{1}
$$

A down-window of L341 is a maximal excursion below $B_j$: an odd
$x\in B_j$ whose Syracuse step lands below $2^j$, followed to its first
return to $B_j$. This is the window of a down-exit. The return exists on
this orbit. Distinct values force $x_t\to\infty$, and an odd $u<2^j$ has
next odd point at most $(3u+1)/2$. Since $u\le2^j-1$, this is at most
$(3\cdot2^j-2)/2<2^{j+1}$, so the first odd point at or above $2^j$ lies
in $B_j$. The window of an up-exit may have no return, and (1) does not
use one.

## 2. The bounds

Clause (b) of L980 at height $2^{j+1}$ bounds $V_j$ by $C^*2^{h(j+1)}$. By
display (2) of the
[[theory/g2_divergence/L14636_level_counts_below_the_entropy_rate/_proof|proof
of L14636]] this is less than $17.43\cdot2^{hj}$ and less than
$2^{0.94996j+4.13}$ for every $j\ge0$. With (1) this is (a). L14636 (a)
gives the three bounds of (b) in the same way.

A subfamily of the windows at level $j$ has at most $Q_j$ members, which
gives the first sentence of (c). For $0<\varepsilon\le1$ and $j\ge1$ the
inequality $j^{3+\varepsilon}\le j^4$ holds, so
$2^j/j^4\le2^j/j^{3+\varepsilon}$. The second sentence follows from the
bound at $j\ge862$.

## 3. The counts of L537 and L538

The corridor down-windows of L537 at level $j$ are some of the
down-windows of L341 at level $j$, whatever the corridor convention. By
(c) their lifetime number is at most $2^{0.94996j+4.13}$, and at most
$2^j/j^4$ for $j\ge862$. These are the two bounds in the display of L537,
with the constant $4.13$ for the $O(\log j)$ term, and its range
$j\ge2311$ is contained in $j\ge862$. The display also puts the first
bound below the second. That holds from $j=863$ on. The function
$$
                 g(y)=0.05004\,y-4\log_2y-4.13
$$
is convex on $[1,\infty)$, it is negative at $1$, and $g(863)>0$ by the
[[theory/g2_divergence/div/L14637_lifetime_window_counts_of_both_exit_types/evidence/_index|evidence program]].
If $g(j)<0$ for some $j>863$, then $g$ would be negative on $[1,j]$ by
convexity, and so at $863$.

L538 (i) counts the windows at level $j$ of either exit type with gap
above $r(j)+1$. For every function $r$ they form a subfamily, and both
types together do too. By (c) their number is at most $2^j/j^3$ for
$j\ge642$, which contains the range $994\le j\le100000$. L538 (ii) asks
for $2^j/j^4$ from $j=1279$ and names no class of windows. By (b) all
windows of both types satisfy it from $j=862$. This is (d).

## 4. Counting the points in the windows

At one level, the sets of odd dates after each exit through its first
return are disjoint. Indeed, the next exit cannot precede that return.
If the return is itself an exit, its date belongs only to the earlier
window. A window with no return is the last one. Thus each date counted
by $\sum_W g_H(W)$ occurs at most once and satisfies $x_t\le H$.
L980 (b) bounds their number by $C^*H^h$.

By Section 1 every down-window returns. Its $g(W)$ points lie below
$2^{j+1}$, and every segment counted by $c(W)$ uses at least one of
those points. Take $H=2^{j+1}$. The comparisons for $C^*2^{h(j+1)}$
in the [[theory/g2_divergence/L14636_level_counts_below_the_entropy_rate/_proof|proof of L14636]],
displays (4) and (5), and the constant estimate in Section 2 above
give (e), including the three thresholds of (b). ∎

## 5. Remark: windows and runs

A run at level $j$ is a maximal set of consecutive odd points in $B_j$.
Since $x_t\to\infty$, every run is finite, and its last point is an exit.
Conversely every exit is the last point of exactly one run. So $Q_j$ is
also the number $R_j$ of runs at level $j$, which is the count that L651
bounds. The remark carries (a) and (b) over to $R_j$ and is not used
above.
