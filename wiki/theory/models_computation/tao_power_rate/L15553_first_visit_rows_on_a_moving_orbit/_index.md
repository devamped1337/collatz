---
name: theory/models_computation/tao_power_rate/L15553_first_visit_rows_on_a_moving_orbit
desc: |
  First-visit rows along a possible escaping orbit have
  limits in the sum of absolute differences over the sites
  where visitors join that orbit. The limits persist under
  a compensated change of bias. A cumulative formula for the
  gap weights includes eventual cycles.
tags: []
sources: []
id: L15553
statement: |
  Use positive T(2u)=u, T(2u+1)=3u+2, and L15552 with
  fixed m>=1, y_i=T^i m, r_i=t_(y_i)(m), and component E.
  For T^H x=y_i let G=3^J/2^H for J odd departures,
  D_H(x)=Gx/y_i. Sum the pairs (1,D_H(x))/x over first
  visits at H to get R(i,H). For s=1+e, lambda=(1+3^e)/2^s,
  put W(i,H) equal to the sum of lambda^(r_i-H)
  (1,D_H(x)^s)/x^s on that row. Set k=ln(4/3)/2.
  On escape group each pair by j=min{a>=0:x visits y_a},
  giving labels E_j partitioning E. Let D_infty be the
  positive limit of D_H along each orbit in E. Write M_j
  for the limit of the sum of (1,D_infty(x)) on x<=X in
  E_j divided by X. These limits exist, their sum is the
  corresponding mean on E, and both totals are positive.
  As i tends to infinity, R(i,H) tends in l1 over labels
  to k M_j for H-i tending to plus infinity, to zero for
  H-i tending to minus infinity, and for H-i=h fixed to
  the sum of (1,D_infty(x))/x over x in E_j with j+h>=0
  and T^(j+h)x=y_j. The same holds for W as e decreases
  to zero jointly with i tending to infinity if e(H-i)
  is bounded above. In this joint limit for fixed real t,
  e times the sum of W over H>=0 with e(H-r_i)<=t tends
  in l1 over labels to k max(t,0) M_j on escape. For
  arbitrary m the first coordinate summed without labels
  tends in this cumulative formula to k max(t,0) d(E)
  with d natural density. Use the strict arrival estimates
  of L15552. [map: shortcut T]
status: proved
tier: 0
depends_on: [L14130, L14150, L14158, L15552]
created: 2026-12-26T11:51:21Z
updated: 2026-12-26T11:51:21Z
---

# theory/models_computation/tao_power_rate/L15553_first_visit_rows_on_a_moving_orbit

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15553_first_visit_rows_on_a_moving_orbit/_proof|_proof]]: Compare each moving row to its fixed-target limit by
truncating the cut sites. Exhaust the component in density
and pass to all branch labels by convergence of total mass.
A geometric estimate controls early cumulative dates.

[[theory/models_computation/tao_power_rate/L15553_first_visit_rows_on_a_moving_orbit/evidence/_index|evidence/]]: Compare the first site visited and subtraction of
consecutive visitor rows along finite nonperiodic
segments. Check nesting at each fixed relative date.

***

**On escape the contribution of each branch joining the
orbit has a limit, with a vanishing total error over all
branches.**

## Statement

Use $T(2u)=u$, $T(2u+1)=3u+2$ on positive integers. Fix
$m\ge1$. Write $y_i=T^i m$ and $E$ for its component under
meeting at possibly different dates. Let $t_y(x)$ be the
first date at $y$ from $x$, allowing zero and taking infinity
on a miss. Put $P(y)=\{x:t_y(x)<\infty\}$ and $r_i=t_{y_i}(m)$.
With $J_H(x)$ odd departures through $H$ steps put
$$
 D_H(x)=\frac{3^{J_H(x)}x}{2^H T^H x},\qquad
 \kappa=\frac{\ln(4/3)}2,\qquad
 s=1+\epsilon,\qquad \lambda=\frac{1+3^\epsilon}{2^s}
 \quad(0<\epsilon<1).
$$
Use the two pairs of first-visit weights in
[[theory/models_computation/tao_power_rate/L15552_compensated_first_visit_rows/_index|L15552 (1)]]. For $i,H\ge0$ sum
$$
 \begin{aligned}
 R(i,H)&=\sum_{t_{y_i}(x)=H}\frac{(1,D_H(x))}{x},\\
 W(i,H)&=\lambda^{r_i-H}
          \sum_{t_{y_i}(x)=H}\frac{(1,D_H(x)^s)}{x^s}.
 \end{aligned}                                                    \tag{1}
$$

**Limits at a moving site.** Suppose $m$ escapes, so its
iterates tend to infinity and $r_i=i$. Put
$$
 E_0=P(m),\qquad E_j=P(y_j)\setminus P(y_{j-1})\quad(j\ge1).
$$
These sets partition $E$ by the first site of the given
orbit visited by each start. Use subscripts $R_j,W_j$ to
restrict (1) to $E_j$. The limits
$$
 D_\infty(x)=\lim_{H\to\infty}D_H(x)>0\quad(x\in E),
 \qquad M_j=\lim_{X\to\infty}\frac1X
              \sum_{\substack{x\le X\\x\in E_j}}(1,D_\infty(x))
$$
exist. The sum of the $M_j$ is the corresponding mean
over $E$, positive in both coordinates. For $h\in\mathbb Z$
let $C_{j,h}$ be empty if $j+h<0$ and otherwise put
$$
       C_{j,h}=\{x\in E_j:T^{j+h}x=y_j\}.
$$
As $i\to\infty$ the limits are
$$
 \begin{array}{c|c}
 \text{relative date}&\lim R_j(i,H)\\ \hline
 H-i\to+\infty&\kappa M_j\\
 H-i\to-\infty&(0,0)\\
 H-i=h\ \text{fixed}&
     \displaystyle\sum_{x\in C_{j,h}}\frac{(1,D_\infty(x))}x .
 \end{array}                                                      \tag{2}
$$
All three limits hold in $\ell^1$ over $j$, summing the
absolute errors of both coordinates. In the joint limit
$i\to\infty$, $\epsilon\downarrow0$, they also hold for
$W_j(i,H)$ if $\epsilon(H-i)$ stays bounded above.

**Cumulative limits.** In the same joint limit, for every
fixed real $t$, on escape
$$
 \epsilon\sum_{\substack{H\ge0\\\epsilon(H-i)\le t}}W_j(i,H)
       \longrightarrow \kappa\max(t,0) M_j
                    \qquad\text{in }\ell^1\text{ over }j .        \tag{3}
$$
For **every** $m$, including eventual periodicity, the
first coordinate without grouping satisfies
$$
 \epsilon\sum_{\substack{H\ge0\\\epsilon(H-r_i)\le t}}
      \lambda^{r_i-H}\sum_{t_{y_i}(x)=H} x^{-s}
       \longrightarrow \kappa\max(t,0)\,d(E),                    \tag{4}
$$
where $d$ denotes natural density. No relation between
$\epsilon$ and $i$ is required in (3) or (4).

## What it says

For $H=i$ on escape the term $x=m$ alone contributes
$D_i(m)/m\ge D_\infty(m)/m$ in the second coordinate
of $R$. Thus, even at a small change of bias, the
corresponding row **before** compensation by $\lambda^i$
is at least a positive constant depending on $m$ times
$\lambda^{-i}$, uniformly in $i$ for small $\epsilon$.
In (2) and (3) the other starts can be retained
simultaneously, even when the chosen set of branches
varies with the parameters.

## What it does not give

The formulas give no upper bound excluding this growth on
escape. They neither establish escape nor exclude additional
cycles. In (4) the cutoff is relative to the first date at
the site. On a cycle that date can be much smaller than $i$.

## What was on file and what is new

[[theory/g2_divergence/L14040_marked_endpoint_maxima/_proof|L14040, proof (4)]]
already gives the positive relative date limit summed over
the orbit's branches for continuous marks with the stated
normalization. Taking the difference of the tests $1$ and
$1-u$ covers the product weight.
[[theory/models_computation/tao_power_rate/L14316_product_measure_on_components/_index|L14316]]
gives the limiting product law on each component.
[[theory/g2_divergence/L14006_first_entry_clocks/_index|L14006]]
bounds variation in first-entry rows on sparse target sets.
Here the first site of entry is kept in both coordinates,
including at a fixed difference of dates. The limits
transfer to tilted and cumulative sums with the same
branch labels.

**The search behind "new".** On 2026-12-26 the ledger,
theory, research, and library cards were searched for
reciprocal rows, first-visit rows, moving targets, side
branches, relative dates, $H-r_i$, $t_{y_i}(x)$, $R_H^D$,
and the cut at a tilted minimum. The comparison concerns
the corpus. No outside literature search was made.

## Standing

Proved, tier 0. An Astra working argument supplied the
moving limits, the unmarked branch decomposition, and
the cumulative gap formula. A separate Astra reader
independent of the writer and card author read the
argument and checked its use of the strict size law.
The Astra card author read the whole argument, derived
the limits here, and extended the branch and cumulative
formulas to the product weight on escape. No independent
verification record is filed.

**Dependency roles.** All four inputs are at tier 0.
[[theory/models_computation/tao_power_rate/L15552_compensated_first_visit_rows/_index|L15552]]
supplies the cut estimates and the compensated comparison.
[[theory/models_computation/tao_power_rate/L14158_first_visit_at_an_exact_time/_index|L14158]]
identifies the limiting first-visit measure at each unit.
[[theory/models_computation/tao_power_rate/L14130_first_hits_and_masses_of_tilted_minima/_index|L14130]]
gives the law of the global tilted minimum used for density
exhaustion. Only the elementary bound for the sum of
reciprocals on escape in
[[theory/g2_divergence/L14150_occupation_of_distinct_orbit_segments/_index|L14150]]
is used. The author checked the inputs at these scopes
without deriving the underlying arrival or occupation
estimates.

## How to verify

In the [proof](_proof.md) check the density exhaustion and
the changes of date and product when subtracting a previous
branch. Check the negative dates in (3) before using the
bounded range in (1) of L15552.
The [[theory/models_computation/tao_power_rate/L15553_first_visit_rows_on_a_moving_orbit/evidence/_index|finite check]]
compares both coordinates by first entry and by subtraction
along distinct segments.

## Roadmap

The row and cumulative limits are proved. They leave the
existence of an escaping component undecided.
