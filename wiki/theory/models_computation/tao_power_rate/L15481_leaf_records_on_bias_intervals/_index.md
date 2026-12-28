---
name: theory/models_computation/tao_power_rate/L15481_leaf_records_on_bias_intervals
desc: |
  At every unit root and throughout a bias interval a short
  ordered parity word and leaf residue have a relative
  estimate. Fixing the total reveals a derivative correction.
  The observation length is logarithmic.
tags: []
sources: []
id: L15481
statement: |
  Assume the finite-place rational Subspace Theorem at infinity,
  2, and 3. Use the full or pruned tree, clocks H+aj=K with
  a=0,1, and limiting density F_p of L15480. Let h be binary
  entropy in nats and p2 the positive solution h(p2)=2p2 ln 3.
  Fix a compact interval I inside (0,p2), and C>0. At every
  ternary unit root y read the first l forward shortcut parities
  w at the leaf and its residue u mod 3^b. Write r for the ones
  in w. Let nu_b be uniform on residues, restricted to units
  if pruned and b>0. With weight (3p/(1-p)^(1+a))^j at total j,
  p in I, l+b<=C ln(K+2), the mass of every admissible record
  is p^r (1-p)^(l-r) nu_b(u) times 1+O_A(K^(-A)) for every A>0.
  Now fix x=j/H in I and l+b<=C ln(H+2). Such a layer occurs
  for all large H. Compared to l draws without replacement
  from j ones in H places and an independent residue of law
  nu_b, the probability ratio for the record at that total is
  1-s F'_x(y)/((H-l) F_x(y))+O((s^2+l+1)/H^2) for s=r-lx,
  with a full expansion by (2) of L15480. Total variation is
  abs(F'_x(y)/F_x(y)) E abs(s)/(2(H-l))+O((l+1)/H^2) with
  the reference expectation. All estimates are uniform.
  [map: shortcut and ordinary]
status: proved
tier: 0
depends_on: [L15480]
created: 2026-12-26T08:34:46Z
updated: 2026-12-26T08:34:46Z
---

# theory/models_computation/tao_power_rate/L15481_leaf_records_on_bias_intervals

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15481_leaf_records_on_bias_intervals/_proof|_proof]]: Solve the terminal word for one residue at the preceding
vertex. Sum the shorter paths on a shifted clock or fix
the count and compare two layer expansions.

[[theory/models_computation/tao_power_rate/L15481_leaf_records_on_bias_intervals/evidence/_index|evidence/]]: Enumerate the integer inverse paths for each clock.
Compare complete record tables with the affine residue
formula using either pruning convention.

***

**A short word at the leaf has the independent bit law to every
inverse power. Prescribing the count gives a correction to the
law of draws without replacement.**

## Statement

Assume the finite-place rational Subspace Theorem at infinity,
two, and three through [[theory/models_computation/tao_power_rate/L15480_exact_level_expansions_at_every_root/_index|L15480]].
Use its two clocks $H+aj=K$, $a=0,1$, and its full or pruned
tree at a ternary unit root $y$. A path has $H$ shortcut steps
and $j$ odd moves. Let $I\subset(0,p_2)$ be a compact interval,
where $p_2>0$ solves $h(p_2)=2p_2\ln3$ for binary entropy
in nats. Fix $C>0$.

The record is an ordered word $w$ of the first $\ell$ forward
shortcut parities starting at the leaf, together with its residue
$u$ modulo $3^b$. Write $r$ for the number of ones in $w$.
Let $\nu_b$ be uniform on the residues, restricted to unit
residues if pruning and $b>0$. For $b=0$ use one label.
All estimates are uniform in the specified data for
$\nu_b(u)>0$.

For $p\in I$ write $q=1-p$ and draw a path with weight
$(3p/q^{1+a})^j$. For $\ell+b\le C\ln(K+2)$ and any $A>0$,
$$
 \Pr_y(w,u)=p^r q^{\ell-r}\nu_b(u)(1+O_A(K^{-A})).                    \tag{1}
$$

Now prescribe $j$ with $x=j/H\in I$. For all sufficiently large
$H$ this layer occurs. Let $Q_y$ be its uniform path law projected
onto the record, with $\ell+b\le C\ln(H+2)$. Let $Q$ instead use
$\ell$ ordered draws without replacement from $j$ ones in $H$
places and an independent residue of law $\nu_b$. Put $s=r-\ell x$.
Then
$$
 \frac{Q_y(w,u)}{Q(w,u)}
  =1-\frac{s}{H-\ell}\frac{F'_x(y)}{F_x(y)}
       +O\left(\frac{s^2+\ell+1}{H^2}\right),                          \tag{2}
$$
where $F'_x$ is the bias derivative of the limiting density.
The [ratio of two layer expansions](_proof.md) gives every fixed
inverse power of accuracy. In particular
$$
 d_{\rm TV}(Q_y,Q)=\frac{|F'_x(y)|}{2F_x(y)}
         \frac{\mathbb E_Q |s|}{H-\ell}
          +O\left(\frac{\ell+1}{H^2}\right).                           \tag{3}
$$

## What it says

For a fixed word the root constraint can reveal even the bias
derivative at a prescribed count. For example, take $\ell=1$
and $b=0$. Then $\mathbb E_Q|s|=2x(1-x)$. Since
$F_x(1)=(1-x)F_x(2)$, at least one of the roots $1,2$ gives
$|F'_x/F_x|\ge1/(2(1-x))$. Thus the first correction in (3)
is needed even on this pair, uniformly for $x\in I$.

## What it does not give

The estimates apply to a logarithmic number of digits and
parities. The paths can visit the root earlier. The parity
order is forward from the leaf, even with the ordinary clock.
The record gives no bound for the later forward orbit of the root.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L15054_the_digits_and_parities_nearest_the_leaf/_index|L15054]]
permits longer windows in total variation at almost every unit.
Under a separate signed history estimate
[[theory/models_computation/tao_power_rate/L15077_short_leaf_records_at_every_unit/_index|L15077]]
gives stronger rates and windows of order $\ln^2 H$ at $1/4$
and for counts in its central window. The
[manuscript](../../../../../paper/parts/p04_backward_tree/prescribed_histories.tex)
uses the same residue substitution in `ph_leaf_record` and
`ph_every_leaf`.
Here (1) and (2) apply at every unit over compact bias intervals,
including both equal-weight cases of (1).

**The search behind “new”.** On 2026-12-26 a search of the claim
ledger, theory, research, and library Markdown for “leaf record”,
“leaf window”, “inverse row”, “fixed count”, “bias one quarter”,
and “uniform estimate for nearby biases” found the comparisons
above. L15083 includes additional observations at a central total
under the signed input. The search found no corresponding relative
estimate at all units on a bias interval. No separate literature
search was made.

## Standing

Tier 0, author-recorded. An Astra working argument combines a
prescribed leaf with the expansion at a prescribed count. A second
Astra reader separate from the writer and the card author checked
the full argument. The Astra card author read and derived the full
argument, including the two clocks and the normalization after
pruning. No independent verification is claimed.

**Dependency roles.** [[theory/models_computation/tao_power_rate/L15480_exact_level_expansions_at_every_root/_index|L15480]]
supplies (1) there for the shifted clock, (2) there for the two
layer counts, and the limiting density with positive minimum on
the units. Its assumption of the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place Subspace Theorem]]
over the rationals at infinity, two, and three enters only by
this route. The library checked the statement and did not
verify its proof.

## How to verify

Read the [residue calculation](_proof.md). The
[finite checks](evidence/_index.md) compare complete word and
residue tables with an independent prefix count. They also
compare ordinary inverse trees with the shortcut clock formulas.

## Roadmap

Extending the relative estimate to longer words requires control
of the translated residue tests at the corresponding precision.
