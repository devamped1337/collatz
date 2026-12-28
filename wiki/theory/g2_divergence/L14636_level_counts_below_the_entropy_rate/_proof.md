---
name: theory/g2_divergence/L14636_level_counts_below_the_entropy_rate/_proof
desc: |
  Apply L980 (b) at the upper end of the block. The comparison with
  2^j/j^p is the sign of a convex function of j that is negative at
  j=1, so one level where it holds gives every later level.
tags: []
sources: []
created: 2026-12-24T09:53:53Z
updated: 2026-12-24T09:53:53Z
---

# theory/g2_divergence/L14636_level_counts_below_the_entropy_rate/_proof

***

Use the notation of
[[theory/g2_divergence/L14636_level_counts_below_the_entropy_rate/_index|L14636]].
The only input is clause (b) of
[[theory/g2_divergence/L980_divergent_occupation_exponent/_index|L980]].
Put $K=C^*2^h$. The numerical facts used are
$$
 0.9499555<h<0.9499556,\qquad 17.4293<K<17.4294,\qquad
 4.1234<\log_2K<4.1235                                       \tag{1}
$$
and the signs in (4) and (5). The
[[theory/g2_divergence/L14636_level_counts_below_the_entropy_rate/evidence/_index|evidence program]]
certifies each of them with rational enclosures of the logarithms.

## 1. The count at one level

For each $V$ only finitely many positive integers are at most $V$, and
the orbit takes each of them at most once. So $x_t\le V$ for finitely
many $t$ only, which means $x_t\to\infty$. This is the hypothesis of
L980. With $A(V)=\#\{t\ge0:x_t\le V\}$, clause (b) of L980 gives
$A(V)\le C^*V^h$ for every real $V>0$. Every $t$ with $x_t\in B_j$ has
$x_t<2^{j+1}$, so
$$
 V_j\le A(2^{j+1})\le C^*2^{h(j+1)}=K\,2^{hj}.                 \tag{2}
$$
By (1), $K<17.43$. Also $h<0.94996$ and $\log_2K<4.13$, so
$K2^{hj}<2^{0.94996j+4.13}$ for $j\ge0$.

## 2. From one level to every later level

Fix a real $p>0$ and for real $y\ge1$ put
$$
 f_p(y)=(1-h)y-p\log_2y-\log_2K.                              \tag{3}
$$
For an integer $j\ge1$, $f_p(j)\ge0$ is the same as
$K2^{hj}\le2^j/j^p$. The function $f_p$ is convex on $[1,\infty)$,
since $-\log_2$ is convex. It is negative at $1$, where
$f_p(1)=1-h-\log_2K<0$ by (1), and it tends to infinity because
$h<1$. So an integer $j_0\ge1$ with $f_p(j_0)\ge0$ exists, and
$j_0>1$.

Let $f_p(j_0)\ge0$ and $j>j_0$. If $f_p(j)<0$, then $f_p$ is negative
at both ends of $[1,j]$. By convexity it is negative on the whole
interval, and so at $j_0$, a contradiction. Hence $f_p(j)\ge0$ for every
$j\ge j_0$, and (2) gives $V_j\le2^j/j^p$ there. This is the first
sentence of (b). It also shows that the integers $j\ge1$ with
$f_p(j)\ge0$ are exactly those from the least one on.

## 3. The levels

The signs at four levels are
$$
 f_3(641)<0<f_3(642),\qquad f_4(861)<0<f_4(862).              \tag{4}
$$
For example $(1-h)\cdot862=43.1383...$ and
$4\log_2862=39.0061...$, whose difference exceeds $\log_2K$ by
$0.0087...$. By Section 2 the least $j_0$ is $642$ for $p=3$ and
$862$ for $p=4$. This completes (b) and gives the first two bounds in
(a).

For the third, $K2^{hj}\le2^{0.9502j}$ is the same as
$(0.9502-h)j\ge\log_2K$. The left side increases in $j$, and
$$
 16866\,(0.9502-h)<\log_2K<16867\,(0.9502-h).                 \tag{5}
$$
So the comparison holds for every $j\ge16867$, and not at $j=16866$.

## 4. Attached families

Let distinct members of $F$ have distinct times $t$ with
$x_t\in B_j$. This attachment is an injective map from $F$ to the set
counted by $V_j$, which is finite by (2). So $F$ has at most $V_j$
members, which is (c). ∎
