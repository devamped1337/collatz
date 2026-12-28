---
name: theory/models_computation/tao_power_rate/L15481_leaf_records_on_bias_intervals/_proof
desc: |
  Solve the terminal word for one residue at the preceding
  vertex. Sum the shorter paths on a shifted clock or fix
  the count and compare two layer expansions.
tags: []
sources: []
created: 2026-12-26T08:34:46Z
updated: 2026-12-26T08:34:46Z
---

# theory/models_computation/tao_power_rate/L15481_leaf_records_on_bias_intervals/_proof

***

This proves [L15481](_index.md) from the
[[theory/models_computation/tao_power_rate/L15480_exact_level_expansions_at_every_root/_index|clock and layer formulas of L15480]].

## 1. Pull the record back

Write $H=m+\ell$ and $j=i+r$. The prescribed word is read last
in inverse order, with bits $w_\ell,\ldots,w_1$. For a leaf $e$
the vertex before these steps is
$$
 g_{w_\ell}\circ\cdots\circ g_{w_1}(e)=V+3^r 2^{-\ell}e,\qquad
 g_0(e)=e/2,\qquad g_1(e)=(3e+1)/2.
$$
Hence a word of length $m$ with $i$ ones admits this continuation
and residue precisely if its endpoint belongs to the class
$$
                         v=V+3^r 2^{-\ell}u\bmod3^{b+r}.
$$
Indeed the affine map is a bijection of the specified leaf
cylinder onto this cylinder, and the two constituent maps
take values in the legal domains of their inverse steps.

Let $D^*_{m,i}=D^{b+r,v}_{m,i}$ in the notation of L15480.
When pruning at $b=0$, use instead the average over the two
lifts $u=1,2$ at $b=1$, with the corresponding $v$ and depth
$1+r$. Write $D_{H,j}$ for the original full or pruned test.
The contribution at $(H,j)$ of the record to the normalized
sum $Z_K$ is
$$
                  p^r q^{\ell-r}\nu_b(u)\,
                  b_{m,i}(p)D^*_{m,i}(y).                          \tag{4}
$$
Indeed, if $n$ shorter words have the required residue, the
contribution for the full count is $3^{i+r}p^{i+r}q^{m+\ell-i-r}n$.
The shorter density absorbs $3^{i+r+b}$ and $1/\binom mi$,
leaving precisely the factor $3^{-b}$ for the residue. Pruning
at $b>0$ multiplies it by $3/2$. At $b=0$ sum the two masses
of weight $1/2$ after lifting. An impossible shorter total
contributes zero.

## 2. Sum over all possible totals

The shorter clock is $m+ai=K-\ell-ar$. The new precision
is at most $1+b+\ell$ and the cost shift is at most $2\ell$.
For logarithmic observations each shorter length is at least
$(K-2\ell)/2$, so the precision is logarithmic in the shorter
length as required. Sum (4) over the shorter clock. The result
after division by the reference record mass is
$F_p(y)/(1+ap)+O_A(K^{-A})$ for each fixed $A>0$ by L15480(1).
The same estimate holds for the normalization $Z_K(y)$. The
leading term is uniformly positive at the unit roots on $I$.
Dividing the two estimates gives (1).

## 3. Keep the total

With $x=j/H\in I$ and $\ell=O(\ln H)$, all these records
have positive reference mass for large $H$. In fact
$$
 Q(w,u)=\nu_b(u)\binom mi\Big/\binom Hj,\qquad
 \frac{Q_y(w,u)}{Q(w,u)}=\frac{D^*_{m,i}(y)}{D_{H,j}(y)} .
$$
The second identity follows by dividing (4) by
$b_{H,j} D_{H,j}(y)$ and the displayed reference mass.
The denominator density is bounded away from zero for large $H$
by L15480(2) and positivity on the units. This also proves the
layer exists. The proportion $z=i/m=x-s/m$ lies in a slightly
larger compact interval in $(0,p_2)$ for all sufficiently large
$H$, uniformly in the stated data.

For every fixed $L\ge1$ take
$$
 P_L(H,j)=\sum_{d<2L}M_d(j/H;H,j)F_{j/H}^{(d)}(y)/d!.
$$
Applying L15480(2) above and below, the ratio is
$P_L(m,i)/P_L(H,j)+O(H^{-L})$ since $m\sim H$ and the
denominator stays separated from zero. The two possible
numerators at $b=0$ under pruning have the same expansion.

More explicitly, put $G_z=-z(1-z)F_z''(y)/2$. The numerator
is $F_z(y)+G_z/m+O(H^{-2})$, and the denominator is
$F_x(y)+G_x/H+O(H^{-2})$. Since $G$ has bounded bias derivative,
$$
 G_z/m-G_x/H=O((|s|+\ell)/H^2),\qquad
 F_z(y)-F_x(y)=-s F'_x(y)/m+O(s^2/H^2).
$$
Subtract the denominator from the numerator and divide by the
denominator. Its reciprocal differs from $1/F_x(y)$ by $O(1/H)$.
This proves (2). Finally $\mathbb E_Q s=0$ and
$\mathbb E_Q s^2=\ell x(1-x)(H-\ell)/(H-1)\le\ell$ by sampling
without replacement. Half the mean absolute difference of the
ratio from one thus gives (3), by the reverse triangle inequality.
