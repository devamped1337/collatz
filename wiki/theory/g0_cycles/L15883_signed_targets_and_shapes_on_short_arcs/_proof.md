---
name: theory/g0_cycles/L15883_signed_targets_and_shapes_on_short_arcs/_proof
desc: |
  Transfer the label relation to the exact progression,
  shift all four indices, and count by a triangular
  frequency weight and the four interval moments.
tags: []
sources: []
created: 2026-12-27T02:34:37Z
updated: 2026-12-27T02:34:37Z
---

# theory/g0_cycles/L15883_signed_targets_and_shapes_on_short_arcs/_proof

***

For [[theory/g0_cycles/L15883_signed_targets_and_shapes_on_short_arcs/_index|L15883]] write $e(t)=\exp(2\pi i t)$
and use $x_j=2^{j/K}$ on the entire range $0\le j<K$.
For the chosen row use
$$
 S_I(t)=K^{-1}\sum_{j\in I} e(tx_j),\qquad
 \int_{-K^d}^{K^d}|S_I(t)|^4dt\ll P^3 K^{o(1)}.              \tag{1}
$$
In the [[theory/g0_cycles/L15668_fourth_moment_for_the_exponential_rank_profile/_index|first row]] use the full
interval for each factor. In the other rows the
[[theory/g0_cycles/L15881_longer_radius_for_the_exponential_rank_profile/_index|two moment estimates of L15881]]
or [[theory/g0_cycles/L15882_short_rank_intervals_from_an_auxiliary_mean/_index|the estimate of L15882]]
apply on any integer interval $I\subset[0,K)$
of length $O(KP)$, under the hypotheses of that row.

## 1. The four indices

For (a) put $U=T/Z$. If there is a solution then
$$
  U=\sum_{i=1}^3 \epsilon_i x_{j_i}+O(K/m)
     =\sum_{i=1}^3\epsilon_i+o(1),
$$
since $N=o(K)$. Three signs sum to an odd integer
between $-3$ and $3$, so $1/2\le|U|\le4$ for large $K$.
Each integer $0\le h<KP/2$ gives
$$
   \left|\sum_{i=1}^3\epsilon_i x_{j_i+h}-U x_h\right|\ll K/m
$$
by multiplying the first comparison by $x_h\le2$.
All indices stay in $[0,K)$ and each lies in a fixed
interval of length $O(KP)$. The fourth coordinate
$h$ determines the shift and hence recovers the
original ordered triple. This uses no label outside
its original rank.

For (b), the prescribed ranges of $a,b$ restrict
$x_a,x_b$ to intervals of length $O(P)$ since the
derivative of $2^{x/K}$ is $O(1/K)$ on $[0,K]$.
Hence $x_c$ varies over a range $O(P+K/m)=O(P)$.
The derivative is at least $(\ln 2)/K$, so $c$ lies
in an interval of length $O(KP)$. Multiplying by
$x_h$ as before gives
$$
              |x_h-x_{a+h}-x_{b+h}+x_{c+h}|\ll K/m .
$$
Use the order $(a+h,b+h,c+h,h)$ to keep the shift
as the fourth coordinate. Again each original shape
gives $\gg KP$ distinct images and no two shapes
share an image.

## 2. Counting the translated quadruples

Let $I_i$ be the four intervals just obtained, enlarged
to $[0,K)$ for the first row. Each translated image
belongs to their product and satisfies
$$
  |z|\le C'K/m,\qquad z=\sum_{i=1}^4 u_i x_{l_i},
$$
with fixed $C'$, $|u_i|=1$ for $i\le3$, and
$1/2\le|u_4|\le4$. For
$B=c_1\min(K^d,m/K)$ choose $c_1>0$ sufficiently
small that $4B\le K^d$ and $|Bz|\le1/2$ on this strip.
Convolution of two interval indicators gives
$$
 \frac1B\int_{-B}^B (1-|t|/B)e(tz)\,dt
       =\left(\frac{\sin(\pi Bz)}{\pi Bz}\right)^2
$$
with value one at zero. This is nonnegative everywhere
and at least $4/\pi^2$ throughout the strip. Thus,
summing over the full product, the image count is
$$
 \ll \frac{K^4}{B}\int_{-B}^B
                      \prod_{i=1}^4 |S_{I_i}(u_it)|\,dt
 \ll \frac{K^4}{B}P^3 K^{o(1)}
$$
by Hölder and (1). The substitutions in (1) cost at
most two, including for a negative target. Divide by
the $\gg KP$ images per solution. Since
$B=K^{\min(d,\beta-1)+o(1)}$ this gives both bounds.
