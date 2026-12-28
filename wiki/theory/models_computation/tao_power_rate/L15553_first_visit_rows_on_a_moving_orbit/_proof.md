---
name: theory/models_computation/tao_power_rate/L15553_first_visit_rows_on_a_moving_orbit/_proof
desc: |
  Compare each moving row to its fixed-target limit by
  truncating the cut sites. Exhaust the component in density
  and pass to all branch labels by convergence of total mass.
  A geometric estimate controls early cumulative dates.
tags: []
sources: []
created: 2026-12-26T11:51:21Z
updated: 2026-12-26T11:51:21Z
---

# theory/models_computation/tao_power_rate/L15553_first_visit_rows_on_a_moving_orbit/_proof

***

For [[theory/models_computation/tao_power_rate/L15553_first_visit_rows_on_a_moving_orbit/_index|L15553]]
we first identify the limits at one site, then allow
the site to move. All visit dates below are first dates.

## 1. A fixed target

For each $y$ put
$$
 R_H(y)=\sum_{t_y(x)=H}\frac{(1,D_H(x))}x,\qquad
 N(y)=\lim_{X\to\infty}\frac1X
       \sum_{\substack{x\le X\\x\in P(y)}}(1,D_{t_y(x)}(x)).
$$
Both coordinates of $R_H(y)$ are uniformly bounded by
[[theory/models_computation/tao_power_rate/L15552_compensated_first_visit_rows/_proof|L15552, proof (7) and (8)]],
since $0<D_H\le1$. We have
$$
              \lim_{H\to\infty} R_H(y)=\kappa N(y).             \tag{5}
$$
If $3\mid y$ the only visitors are $2^H y$, so $N(y)$
exists and is zero, as is the row limit.

For $3\nmid y$ existence of $N(y)$ follows from
[[theory/models_computation/tao_power_rate/L14158_first_visit_at_an_exact_time/_index|L14158]].
Use its [[theory/models_computation/tao_power_rate/L14158_first_visit_at_an_exact_time/_proof|strict parts]]
and the cut of L15552. At a noncycle cut $z$ put
$a=t_y(z)$ and $l=H-a$. A strict arrival to $z$ with
$h$ odd departures and offset $U=z-3^h2^{-l}x$ contributes
when $l\ge0$. The correction multiplies under concatenation,
so $D_H(x)=(1-U/z)D_a(z)$. Thus the contribution of this
part to $R_H(y)$ is
$$
     \left(M_l(z),\ \frac{D_a(z)}z\sum_{\text{strict}}3^h2^{-l}\right).
                                                                    \tag{6}
$$
Both entries vanish for negative $l$. The limiting vector
is
$$
     \left(\int\frac{dB_z(U)}{z-U},\
                          \frac{D_a(z)}z B_z(\mathbb R)\right),
                                                                    \tag{7}
$$
by the strict offset limits used in L15552. These are
`strict_bands_measure` in
`paper/parts/p04_backward_tree/first_arrivals_uniform.tex`.
By `strict_size_law` there, the limiting empirical measure
of strict offsets at $z$ is $dB_z(U)/(\kappa(z-U))$,
with $O(X/z)$ starts through $X$. Integrating the pair
$(1,(1-U/z)D_a(z))$ recovers (7) divided by $\kappa$.
This is exactly the part at $z$ in L14158. Cycle starts
affect only bounded dates and have zero density.
The tail for $z>R$ in both (6) and (7) is $O(R^{-\eta})$
uniformly in $y,H$ by L15552. This proves (5).

## 2. Density along an escaping orbit

Suppose $m$ escapes. All sites $y_i$ are distinct and
every $x\in E$ escapes. The sets $P(y_i)$ increase to
$E$. To pass to densities use
[[theory/models_computation/tao_power_rate/L14130_first_hits_and_masses_of_tilted_minima/_index|L14130]].
The site $\Lambda(x)$ at the earliest minimum of
$2^{j/16}T^jx$ over $j\ge0$ has a limiting distribution
$\varpi$ in total variation on starts through $X$. Also
$d(E)=\varpi(E)$ by invariance. Every finite $F\subset E$
lies in $P(y_i)$ for all sufficiently large $i$, and
$\Lambda(x)\in F$ then implies $x\in P(y_i)$. Taking
finite sets of arbitrarily large $\varpi$-mass in $E$
gives
$$
                      d(P(y_i))\longrightarrow d(E).            \tag{8}
$$
Some $y_i$ is prime to three, so $d(E)>0$ by L14158.

The elementary conclusion of
[[theory/g2_divergence/L14150_occupation_of_distinct_orbit_segments/_index|L14150]]
gives $\sum_{n\ge0}1/T^n x<200$ for every $x\in E$.
Therefore the product of $(1+1/(3T^n x))^{-1}$ over
odd departures converges to $D_\infty(x)\ge e^{-200/3}$.
At $y_i$ this is a tail product along $m$, so
$D_\infty(y_i)\to1$. In particular
$$
 D_\infty(x)=D_{t_{y_i}(x)}(x)D_\infty(y_i)
                                  \qquad(x\in P(y_i)).           \tag{9}
$$
The mean of $(1,D_\infty)$ on $P(y_i)$, always divided
by $X$ before taking the limit, is $N(y_i)$ with its
second coordinate multiplied by $D_\infty(y_i)$. Taking
successive differences gives $M_j$ for each label.
The omitted starts after label $i$ have density
$d(E)-d(P(y_i))$. Since each coordinate is bounded by
one, (8) gives existence of the mean on $E$ and
$$
             M=\sum_{j\ge0}M_j=\lim_{i\to\infty}N(y_i).
$$
The product lower bound makes both coordinates positive.

## 3. The sum over all branches

Fix a cut candidate $z$. If $z\notin E$ it never occurs.
Otherwise it visits all sufficiently late $y_i$ at dates
$a=i+g_z$ for a fixed integer $g_z$. An earlier visit on
extension would force a repeated target. For these $i$
the cut test $2^{u/16}T^uz\ge z$ for $0\le u\le a$
only adds inequalities, so membership in the cut
stabilizes.

When $H-i\to+\infty$, the strict length
$l=H-i-g_z$ at any persistent cut tends to infinity.
Thus (6) differs from (7) by $o(1)$ there, even with
the varying $D_a(z)$ since it is bounded by one.
The uniform tail after (7) gives
$$
 R(i,H)-\kappa N(y_i)\longrightarrow(0,0),\qquad
 R(i,H)\longrightarrow\kappa M .
$$
When $H-i\to-\infty$ each retained part is eventually
absent. The same tail gives limit zero. Neither argument
compares the speeds at which $i$ and $|H-i|$ diverge.

## 4. Keeping the first site of entry

For fixed $H-i=h$ and $H\ge0$, the row of starts at $y_i$
is exactly the disjoint union of $C_{j,h}$ for $0\le j\le i$.
Indeed the first visit to $y_j$ must occur at $j+h$ to
reach $y_i$ at $i+h$. A visit to any later site follows
at the required distance since the orbit has no repeats.
The union increases with $i$, and the reciprocal sums
are bounded by Section 1. Hence the limiting sum over
all $j$ is finite. Identity (9) gives the product limit
on these same starts. The omitted tail tends to zero in
both coordinates, proving the fixed $h$ assertion in (2).

For $h=H-i\to+\infty$ put $n=h+j$. For $i\ge j$ define
$$
 B_j=\left(R_n(y_j)^{(1)},\
              D_\infty(y_j)R_n(y_j)^{(2)}\right),\qquad B_{-1}=0,
$$
where the superscripts indicate coordinates. For $j-1$
the corresponding date is $n-1$. By (9),
$$
 \left(R_j(i,H)^{(1)},D_\infty(y_i)R_j(i,H)^{(2)}\right)
                          =B_j-B_{j-1}.                         \tag{10}
$$
The subtraction removes exactly the starts passing through
the preceding site. For fixed $j$, (5) gives limit
$\kappa M_j$ on the right. The left multiplier tends to
one. This proves coordinatewise convergence.

All entries are nonnegative and their sums tend to
$\kappa M$ by Section 3. For each coordinate, the tail
after any fixed label tends to the sum of the limiting
tail, by subtracting the finite initial part. Taking that
label large gives $\ell^1$ convergence. For $h\to-\infty$
the total mass already tends to zero.

By [[theory/models_computation/tao_power_rate/L15552_compensated_first_visit_rows/_index|L15552 (1)]],
replacing $R_j$ by $W_j$ costs $o(1)$ in this norm for
$\epsilon h$ bounded above. Indeed the sum of absolute
errors after grouping cannot exceed the sum on individual
starts. This proves all of (2).

## 5. Summing over dates

In either coordinate for $H<r_i$, the mass of $W(i,H)$
is at most
$$
            e^{-b(r_i-H)}R(i,H)^{(1)},\qquad
               b=-\ln\lambda\sim\kappa\epsilon .
$$
On escape the reciprocal factor tends uniformly to zero
as $r_i-H\to\infty$, since this forces $i\to\infty$.
The geometric sum is $O(1/\epsilon)$. Thus after scaling
by $\epsilon$ the tail can be made arbitrarily small and
the finitely many dates near $r_i$ give $o(1)$. With an
eventual cycle $r_i$ is bounded and the entire early sum
after scaling is $o(1)$. These estimates include any
subsum and prove (3) and (4) for $t<0$.

For $t\ge0$ there are $\lfloor t/\epsilon\rfloor+1$
remaining dates $0\le H-r_i\le t/\epsilon$. Replacing
$W$ by $R$ costs $o(1)$ after scaling, also over labels
on escape. For the latter use the positive limit in
(2), discarding boundedly many dates near zero relative
date at cost $o(1)$. More precisely, given any tolerance,
the norm error is below it as soon as both $i$ and
$H-i$ exceed a common threshold. This proves (3) and
its first coordinate summed over labels.

On an eventual cycle $P(y_i)=E$ for all large $i$. Only
finitely many such sites occur, so (5) in the first
coordinate gives limit $\kappa d(E)$ uniformly among them
as $H\to\infty$. The same summation proves (4).
