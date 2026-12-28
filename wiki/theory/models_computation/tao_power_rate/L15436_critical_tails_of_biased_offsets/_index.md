---
name: theory/models_computation/tao_power_rate/L15436_critical_tails_of_biased_offsets
desc: |
  For a biased ternary offset the rescaled critical tail is
  comparable to an increasing branch integral. In the range of
  expanding tilted words the integral is finite. The tail has a
  limit or a lattice profile, and the clipped moment has a
  constant or periodic correction.
tags: []
sources: []
id: L15436
statement: |
  Assume the rational Subspace Theorem at infinity, 2, and 3.
  Take independent bits of bias 1/3<p<p_*, where binary entropy
  in nats at p_* equals p_* ln 3 and p_*>0. Put q=1-p and take
  r>1 with q^r+theta=1, theta=3^(r-1)p^r. Let f be the Haar
  density on Z_3 of sum 3^(j-1)2^(-s_j) for successive one
  positions from 1. Write A=q f(2y), B=f-A, C=int(f^r-A^r-B^r),
  nu=q^r ln q+theta ln(3p), F(z)=exp(rz) Pr(f>exp z) under Haar.
  For T>=1, F(ln T) is comparable to the integral of
  min(T,A,B) min(T,max(A,B))^(r-1). If C is infinite then F tends
  to infinity. Otherwise F tends to C/(r nu) for irrational
  ln q/ln(3p), and on every progression of lattice span l to a
  positive bounded periodic profile of that mean in the rational
  case, also in L^1 over a span. Then M(z)=int min(f,exp z)^r
  is asymptotic to Cz/nu. If theta>log_3 2 then C is finite,
  M(z)-Cz/nu tends to a constant in the irrational case or has
  a continuous periodic correction with exponentially small
  error in the lattice case, where span L^1 convergence of F
  is exponentially fast. In this range min(A,B)^(r+xi) and
  AB(1+f)^(r-2+xi) are integrable for some xi>0, uniformly
  also for every prefix-free collection of nonempty bit words
  with Haar remainder and original bit weights split by first
  bit. [map: Syracuse offset]
status: proved
tier: 0
depends_on: [L14028, L14301, L15435]
created: 2026-12-26T08:00:40Z
updated: 2026-12-26T08:29:50Z
---

# theory/models_computation/tao_power_rate/L15436_critical_tails_of_biased_offsets

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15436_critical_tails_of_biased_offsets/_proof|_proof]]: Cut at a drift maximum. A real bound controls multiplicity,
and the tilted binary meeting estimate separates two large
first branches.

[[theory/models_computation/tao_power_rate/L15436_critical_tails_of_biased_offsets/evidence/_index|evidence/]]: Enumerate the cut and the two ladder parsings. Test the
integer displacement on every small compatible pair.

[[theory/models_computation/tao_power_rate/L15436_critical_tails_of_biased_offsets/negative_walk|negative_walk]]: An extra moment after conditioning on a negative walk.
The Fourier estimate uses complete Bernoulli blocks. The
trit comparison uses a separate conditional law of ladder words.

[[theory/models_computation/tao_power_rate/L15436_critical_tails_of_biased_offsets/renewal|renewal]]: The increasing tangent integral tests weak integrability.
A two-step renewal argument gives the exact tail and
clipped-moment limits.

***

**The overlap of the first two branches controls the entire
critical tail.**

## Statement

Use Haar probability $du$ on $\mathbb Z_3$ and natural logs.
Let $p_*$ be the positive zero of
$-p\ln p-(1-p)\ln(1-p)-p\ln3$. Fix $1/3<p<p_*$, $q=1-p$.
Let $r>1$ solve $B_r=q^r+3^{r-1}p^r=1$ and put
$\theta=3^{r-1}p^r$. Let $V$ take the values $\ln q,\ln(3p)$
with probabilities $1-\theta,\theta$ and put $\nu=\mathbb E V$.
The root exists uniquely and $\nu>0$ by strict convexity in
the exponent, $B_1=1$, $B'_1<0$, and $3p>1$.

Write $f$ for the density of $\sum_{j\ge1}3^{j-1}2^{-s_j}$
with $s_j$ the successive one positions in independent bits
of bias $p$, numbered from one. Set

$$
 A(y)=q f(2y),\qquad
 B(y)=3p\,\mathbf1_{y\equiv2\bmod3}f((2y-1)/3).
$$

Conditioning on the first bit gives $f=A+B$. Define

$$
 \Phi(v,w)=(v+w)^r-v^r-w^r,\quad
 C=\int\Phi(A,B)\,du,\quad F(z)=e^{rz}\Pr(f>e^z).
$$

Always form the difference **before integration**.
Then $0<C\le\infty$ and, for $T\ge1$,

$$
 T^r\Pr(f>T)\asymp_p
 \int \min(T,A,B)\min(T,\max(A,B))^{r-1}\,du.                    \tag{1}
$$

In particular if $C=\infty$ then $F(z)\to\infty$ as
$z\to\infty$. When $C<\infty$ we have the following limits.

* If $\ln q/\ln(3p)$ is irrational then $F(z)\to C/(r\nu)$.
* Otherwise let $l>0$ be the span, so the two steps generate
  $l\mathbb Z$. For each $t$, $F(t+Nl)$ tends as the integer
  $N\to\infty$ to a positive bounded periodic profile with
  mean $C/(r\nu)$. Convergence also holds in $L^1([0,l])$.

For $M(z)=\int\min(f,e^z)^r\,du$ this gives $M(z)\sim Cz/\nu$.

If $\theta>\log_3 2$ then $C<\infty$. In this range $M(z)-Cz/\nu$
tends to a constant in the irrational case. In the lattice case
it differs from a continuous $l$-periodic function by $O(e^{-c z})$
as $z\to\infty$ for some $c>0$. Convergence of the tail profile in
the span norm is then exponentially fast. The
[[theory/models_computation/tao_power_rate/L15436_critical_tails_of_biased_offsets/renewal|renewal formulas]] specify the constants and profiles.

More precisely in this range for some $\xi>0$,

$$
 \int\min(A,B)^{r+\xi}\,du+
 \int AB(1+f)^{r-2+\xi}\,du<\infty .                            \tag{2}
$$

Both bounds are uniform also for the first-bit split of the
following finite or countable sums. For any prefix-free collection
of nonempty bit words $w$, let $d(w)$ count ones,
$P(w)=p^{d(w)}q^{|w|-d(w)}$, and $Y(w)$ be the finite offset.
Sum the densities of Haar on $Y(w)+3^{d(w)}\mathbb Z_3$,
normalized on each ball and weighted by $P(w)$. Use that sum
in place of $f$ and the two first-bit subsums for $A,B$.

## What it says

The expanding range includes every $1/3<p\le1/2$ and some
$p>1/2$. Equivalently it is $1/3<p<p_0$, where, with
$z_0=\log_3 2$, $p_0=(3z_0)^{s_0}/3$ and $s_0$ is the
unique root in $(0,1)$ of

$$
               (3z_0)^s/3+(1-z_0)^s=1.
$$

Indeed the left side is strictly convex, above one at zero,
equal to one at one, and has derivative at one equal to
$\ln2+z_0\ln z_0+(1-z_0)\ln(1-z_0)>0$.
Any crossing forces this equation at $s=1/r$.
At $p=1/2$ we have $\theta=3/4>z_0$, whereas $r\to1$
and $\theta\to p_*<z_0$ at the upper endpoint. The latter
inequality follows by evaluating binary entropy at $z_0$.
Continuity gives the range.

## What it does not give

The proof does not decide whether $C$ is finite when
$\theta\le\log_3 2$. It gives neither constancy nor continuity
of the lattice **tail** profile. The continuous correction
concerns the clipped moment. The target here has Haar law.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13779_sharp_ternary_density_tails_and_collision_growth/_index|L13779]]
gives the fair tail constant.
[[theory/models_computation/tao_power_rate/L14028_joint_tails_of_parent_weights/_index|L14028]]
gives a higher joint-tail exponent and a collision expansion at
that bias. Its binary meeting estimate already treats expanding
letter probabilities. [[theory/models_computation/tao_power_rate/L15034_different_first_gaps_in_a_collision/_index|L15034]]
bounds a sum over different first gaps at the fair bias, and
[[theory/models_computation/tao_power_rate/L15047_affine_correlations_of_syracuse_densities/_index|L15047]]
bounds fair affine correlations. Here the weak moment question
at a variable critical order reduces to one positive integral.
A cut chosen between the original and tilted drifts gives
finiteness in the expanding range.

**The search behind "new".** On 2026-12-26 the ledger, theory,
research, and library Markdown were searched for those claims,
L15033, L15035, L15046, L15048, critical tail, critical moment,
geometric and biased offsets, and $3^{r-1}p^r$. This is a
comparison with the corpus. No outside literature search was made.

## Standing

Recorded at tier 0. The Astra working argument supplied the
ladder decomposition, extra moment, record comparison, and renewal
calculation. A second Astra reader checked that argument and
supplied the freezing proof for long blocks, the comparison
in (1), and the progression and periodic correction formulas.
The Astra card author read both texts, derived the estimates here,
and replaced a stopped Fourier path by a fixed list of labels
with a partial observation. A further Astra reader, separate
from the working writer and the card author, checked the
negative walk and the renewal argument. The initial readings
are not assumed independent. No independent verification
record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L15435_conditional_moments_of_ternary_offsets/_index|L15435]] gives all subcritical moments and the
path and interval estimates used for the negative walk.
[[theory/models_computation/tao_power_rate/L14301_weighted_inverse_blocks/_index|L14301]]
gives the bounded-count input for the long-block estimate.
[[theory/models_computation/tao_power_rate/L14028_joint_tails_of_parent_weights/_index|L14028]]
supplies the exact meeting bound at bias $\theta$ from Section 2
of its proof. These inputs are used at tier 0. L15435 uses the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|rational Subspace Theorem]]
at infinity, two, and three for small phase inputs, with fixed
dimension at each use. The library records a checked theorem
statement and imports the theorem.

## How to verify

Read the [[theory/models_computation/tao_power_rate/L15436_critical_tails_of_biased_offsets/_proof|record and meeting comparison]],
the [[theory/models_computation/tao_power_rate/L15436_critical_tails_of_biased_offsets/negative_walk|extra moment proof]], and the
[[theory/models_computation/tao_power_rate/L15436_critical_tails_of_biased_offsets/renewal|tail and clipped moment argument]].
The [[theory/models_computation/tao_power_rate/L15436_critical_tails_of_biased_offsets/evidence/_index|finite enumeration]] tests the
cut, the parsing of ladder words, and the affine meeting.

## Roadmap

The remaining range would require an overlap estimate without
the strict expansion used in the real numerator bound.
