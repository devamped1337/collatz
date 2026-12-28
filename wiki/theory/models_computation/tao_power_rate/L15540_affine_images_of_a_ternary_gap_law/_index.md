---
name: theory/models_computation/tao_power_rate/L15540_affine_images_of_a_ternary_gap_law
desc: |
  Over the whole ternary field an affine image shares mass
  with the tilted offset law exactly when two finite prefix
  maps match. Only the identity preserves the measure class.
tags: []
sources: []
id: L15540
statement: |
  Let g_i be independent positive integer gaps of mass 3/4^r
  at r>=1, G_i=g_1+...+g_i and nu the law on Q_3 of
  Z=sum_(i>=1) 3^(i-1)2^(-G_i). For a finite word v of gaps
  use F_v, the composition of z -> (3z+1)/2^r in word order,
  first gap outermost, with the empty word giving the identity.
  For every a,b in Q_3 with b nonzero put phi(z)=a+bz.
  Then nu and phi_*nu are not mutually singular iff phi is
  F_v composed with the inverse of F_w for some finite words
  v,w. The two laws are mutually absolutely continuous iff
  phi is the identity. Their total variation distance
  (supremum over Borel sets) has a positive infimum over
  nonidentity phi. [map: tilted Syracuse offset]
status: proved
tier: 0
depends_on: [L15539]
created: 2026-12-26T11:46:42Z
updated: 2026-12-26T11:46:42Z
---

# theory/models_computation/tao_power_rate/L15540_affine_images_of_a_ternary_gap_law

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15540_affine_images_of_a_ternary_gap_law/_proof|_proof]]: Repeated residual maps force rational coefficients. A
prescribed string of ones excludes the wrong sign and
other denominator primes. Synchronizing two shortcut paths
then reduces positive overlap to an exact prefix match.

[[theory/models_computation/tao_power_rate/L15540_affine_images_of_a_ternary_gap_law/evidence/_index|evidence/]]: Replay synchronized paths at integer shifts and compare the
residual maps of two explicit affine images in both directions.

***

**Every affine map sharing mass with the ternary law comes
from two finite gap words.**

## Statement

Take independent gaps with $p_r=3\cdot4^{-r}$ at integers
$r\ge1$. Write
$$
 G_i=\sum_{j=1}^i g_j,\qquad Z=\sum_{i\ge1}3^{i-1}2^{-G_i},
 \qquad \nu=\mathcal L(Z).
$$
Regard $\nu$ as a probability on $\mathbb Q_3$. For a finite
word $v=(r_1,\ldots,r_n)$ of positive gaps put
$$
 F_r(z)=(3z+1)2^{-r},\qquad F_v=F_{r_1}\circ\cdots\circ F_{r_n}.
$$
Use the identity for the empty word. For **all**
$a,b\in\mathbb Q_3$ with $b\ne0$, set $\phi(z)=a+bz$. Then
$$
 \nu\not\perp\phi_*\nu
 \quad\Longleftrightarrow\quad
 \phi=F_v\circ F_w^{-1}\quad\text{for some finite words }v,w.
 \tag{1}
$$
The left side means that the two laws have a nonzero common
submeasure. They are mutually absolutely continuous exactly
for the identity. Moreover
$$
 \inf_{\phi\ne\mathrm{id}}\ \sup_{E\ \mathrm{Borel}}
 \big|\nu(E)-(\phi_*\nu)(E)\big|>0.
 \tag{2}
$$

## What it says

Even when neither coefficient is assumed rational, overlap
forces $a\in\mathbb Z[1/6]$ and $b=3^k2^d$ for integers
$k,d$. The prefix condition still matters. Translation by
$1/4$ maps the law of the prefix $(2,1)$ to that of
$(1,2)$, since the two numerators are 5 and 7 at duration
three. Translation by two gives singularity by Section 3
of the proof.

Any nonatomic distribution on the maps gives probability
zero to positive overlap, since the successful maps form a
countable set.

## What it does not give

A prefix image can be absolutely continuous in one direction
alone. For instance the law under $F_1$ is dominated by
$(4/3)\nu$ but gives no mass to the first trit one. Testing
a mixture of affine images is a different operation from
testing each image separately. No estimate here forces a
visit by an integer orbit.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14174_reading_a_first_visit_backwards/_index|L14174]]
concerns positive dilates of a real first-visit measure.
[[theory/models_computation/tao_power_rate/L15047_affine_correlations_of_syracuse_densities/_index|L15047]]
bounds products of densities for a family of affine changes
of the fair ternary law. The law here has gap probabilities
$3\cdot4^{-r}$ and the parameters range over the whole
ternary field.

The working argument for directed odd visits treats the
affine criterion for translations in $\mathbb Z[1/6]$ and
slopes $3^k2^d$. Sections 1 and 2 of the proof show why
every map with positive overlap must have this form. The
remaining argument is included in full. Its synchronization
step bounds the total duration of the two words, as used
in the [[theory/models_computation/tao_power_rate/L15541_first_arrivals_in_one_ternary_measure/_index|test at finite trit depth]].

**The search behind "new".** On 2026-12-26 the ledger,
theory, research, and library Markdown were searched for
mutual singularity, common submeasures and common mass,
affine rigidity, images and overlaps, prefix products
$F_v F_w^{-1}$, ternary addresses, and forms of $3/4^r$
and $3\cdot4^{-g}$. This search found no classification
over the full field. No outside search was made.

## Standing

Tier 0. An Astra writer supplied the working argument on
affine overlap, including the reduction to restricted
coefficients and the short synchronization. A separate
Astra reader, independent of the writer and the card author,
examined the full affine argument and the underlying
restricted criterion. The Astra card author read the entire
working argument and derived the rationality, the restrictions
on signs and denominators, and the prefix criterion. The
last step for translations uses the unique word of least
duration at its length. No independent verification record is filed.

**Dependency roles.** [[theory/models_computation/tao_power_rate/L15539_finite_families_of_ternary_overlaps/_index|L15539]]
supplies finiteness at a positive threshold and the
prediction argument. Its
[[theory/models_computation/tao_power_rate/L15539_finite_families_of_ternary_overlaps/_proof|Sections 1 and 2]]
give prefix recovery, the carry moment, and the mass
bounds at fixed addresses. No estimate on collisions of
fair gaps is needed.

## How to verify

In the [[theory/models_computation/tao_power_rate/L15540_affine_images_of_a_ternary_gap_law/_proof|proof]]
check what is fixed when residual maps repeat. In Section 2
compare each discarded mass with the probability of the
prescribed block, and take the depth limit before increasing
the block length. Check the inversion of the relative map
when its binary exponent is negative. The
[[theory/models_computation/tao_power_rate/L15540_affine_images_of_a_ternary_gap_law/evidence/_index|finite checks]]
replay the synchronizations and test the parity condition
in both directions.

## Roadmap

The classification and the uniform separation in (2)
are complete on the stated gap law.
