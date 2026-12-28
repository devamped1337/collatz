---
name: theory/models_computation/tao_power_rate/L15437_critical_moments_in_two_clocks/leaf_records
desc: |
  Keep the unnormalized joint mass of the last letters
  and source residue. Its derivative errors have a common
  majorant in every strictly subcritical finite norm.
tags: []
sources: []
created: 2026-12-26T08:12:06Z
updated: 2026-12-26T08:12:06Z
---

# theory/models_computation/tao_power_rate/L15437_critical_moments_in_two_clocks/leaf_records

***

For [[theory/models_computation/tao_power_rate/L15437_critical_moments_in_two_clocks/_index|L15437]]. Let $I$ be a compact subinterval
of the region $B_r(p)<1$ in $(0,1)$ at some $r>1$.
Then $I\subset(0,p_*)$. Fix $0<\delta<1$.

## 1. The estimate

Use the full or pruned row. Record the last $\ell$ inverse
bits in forward order as $w$ with $s$ ones, and the source
residue $u\bmod 3^b$, with $\ell+b\le k^{1-\delta}$.
For large $k$ all contributing words have at least $\ell$
bits. Let $R_k(w,u)$ denote their contribution with this
record, including the row normalization. Let $\nu_b$ be
uniform on all residues for the full row and on units for
the pruned row, trivial at $b=0$. Put $L_p(w)=p^s q^{\ell-s}$.
For each fixed derivative order $d\ge0$ and $D>0$ there
are $\eta>0$ and $G\in L^{r+\eta}$ such that

$$
 \sum_{w,u}\left|\partial_p^d
   \left(R_k(w,u)-L_p(w)\nu_b(u)\frac{f_p}{1+ap}\right)\right|
                         \le G(y) k^{-D}.                          \tag{10}
$$

The same $G$ works for all indicated depths, clocks,
normalizations, and $p\in I$ at almost every root $y$.
For $\ell+b\le C_0\ln(k+2)$ with fixed $C_0$ one may divide
each bracket by $L_p(w)\nu_b(u)$ before differentiating
on the admissible records, with a new $G$.

With $\ell=0$ in the full row test the residue against any
$g$ of supremum at most one constant at depth $b$, independent
of $p$. This gives

$$
 \left|\partial_p^d\left(
       Z_k^a(p,g)-\frac{f_p}{1+ap}\int g\,du\right)\right|
                              \le G(y) k^{-D}.                     \tag{11}
$$

A normalized single cylinder at depth $O(\ln(k+2))$ is allowed
by the relative estimate. For fixed bounded $g$ satisfying
the approximation hypothesis of (3), use $b=\lfloor\sqrt k\rfloor$
and $P_b g$ in (11). The first norm contraction then gives
rapid first norm convergence for the original source at
$d=0$. For continuous $g$ uniform approximation and positivity
give convergence at $d=0$ uniformly in $p$ at almost every
root and in $L^{r+\eta}$, using (11) for the constant source.

## 2. Integrated comparison

We use the unnormalized calculation of
[[theory/models_computation/tao_power_rate/L15054_the_digits_and_parities_nearest_the_leaf/_proof|L15054]]
and the two-clock estimate of
[[theory/models_computation/tao_power_rate/L15052_level_counts_for_two_clocks/_proof|L15052]].
These are `ph_leaf_comparison` and `ph_tree_limit` in
`paper/parts/p04_backward_tree/prescribed_histories.tex`.

Use $b=1$ and average over its two units to treat $b=0$
in the pruned case. Write $k'=k-\ell-as$.
Given $m$ preceding bits with $i$ ones let $D^{w,u}_{m+\ell,i+s}$
be the probability density of a uniform legal root with that
record and preceding portion chosen uniformly at fixed count.
Each word with a specified residue prescribes a cylinder of
depth $i+s+b$ by the affine change of variables. With
$b_{m,i}(p)=\binom mi p^i q^{m-i}$ the exact mass is

$$
 R_k(w,u)=L_p(w)\nu_b(u)\sum_{m+ai=k'} b_{m,i}(p)
                                  D^{w,u}_{m+\ell,i+s}.
$$

Replace the density by the full density $D^0_{m,i}$ without
the record. The integrated cost at each count is $O_A(k^{-A})$
for every $A>0$ when $i/m$ belongs to a fixed slightly larger
compact neighborhood of $I$ inside $(0,p_*)$. Indeed $m\ge k/4$
for large $k$, the prescribed window is $O(m^{1-\delta})$,
and $(i+s)/(m+\ell)$ stays in an interior compact interval
there. These are the hypotheses of the comparison in L15054.
For other counts use cost at most two and exponentially small
total binomial weight by summing the tails over $m\ge k/4$.

Each fixed derivative of a word or binomial mass costs at
most a constant times $k^d$ times that mass on $I$. The
replacement leaves the full row at $k'\ge k/2$, equal to
$f_p/(1+ap)$ with rapid accuracy in first norm including
derivatives by L15052. Apply the product rule and sum using
$\sum_{w,u}L_p(w)\nu_b(u)=1$. This gives every power saving
in first norm for the sum in (10), uniformly on $I$.

## 3. Higher norms and one majorant

Choose $\eta>0$ with strict test also at $r+2\eta$ on a
neighborhood of $I$. The absolute derivatives of the record
masses sum to at most $O_{I,d}(k^d)$ times the unmarked row,
bounded uniformly in $L^{r+2\eta}$ by the prefix comparison
in [[theory/models_computation/tao_power_rate/L15437_critical_moments_in_two_clocks/_proof|Section 1]] and [[theory/models_computation/tao_power_rate/L15435_conditional_moments_of_ternary_offsets/_index|L15435]].
The absolute derivatives of the comparison masses sum to
at most $O_{I,d}(k^d)\sum_{h\le d}|\partial_p^h f_p|$
with the same polynomial norm bound by L15435. Interpolating
gives every power saving at $r+\eta$, also at derivative
order $d+1$.

Use the common smooth version from L15435. At each root
bound the supremum of the absolute sum at order $d$ by the
value at the left endpoint plus the integral over $I$ of
the absolute sum at order $d+1$. Minkowski preserves the
rapid norm bound. Sum these suprema with weights $k^D$
over $k$ and the at most $(k+1)^2$ choices of depths, taking
a sufficiently high initial power saving. This gives $G$.
In the logarithmic range the reciprocal reference masses
and their fixed derivatives are polynomially bounded, so
the relative estimate follows by the same summation.
