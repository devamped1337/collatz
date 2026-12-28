---
name: theory/models_computation/tao_power_rate/L15495_directed_visits_as_ternary_overlap
desc: |
  A translate of one ternary gap law and a dilated translate
  of the same law have positive common mass exactly at a
  directed odd visit with the prescribed duration. The mass
  is the weight of the reversed gap word. No visit is forced.
tags: []
sources: []
id: L15495
statement: |
  For independent gaps g_i of mass 3/4^r at each integer r>=1
  put G_i=g_1+...+g_i and let nu be the law on Z_3 of
  Z=sum_(i>=1) 3^(i-1) 2^(-G_i). For a finite word v of
  positive gaps write F_v for the composition of the maps
  z -> (3z+1)/2^r in word order, first gap outermost,
  empty word the identity. For a in Z[1/6], d,k in Z and
  phi(z)=a+3^k 2^d z, nu and phi_*nu on Q_3 are not mutually
  singular iff F_v=phi o F_w for some finite words v,w.
  For odd integers x,y, k>=0 and d in Z let mu be the law
  of Z-x and rho that of 3^k 2^d (Z-y). Put g(y)=v_2(3y+1),
  S(y)=(3y+1)/2^g(y), H_k(y)=sum_(0<=i<k) g(S^i y).
  The part of mu absolutely continuous with respect to rho
  is c rho and the largest common submeasure has mass c,
  where c=3^k 4^(-H_k(y)) if S^k y=x and d=-H_k(y),
  and c=0 otherwise. [map: signed odd return S]
status: proved
tier: 0
depends_on: []
created: 2026-12-26T08:46:59Z
updated: 2026-12-26T20:36:38Z
---

# theory/models_computation/tao_power_rate/L15495_directed_visits_as_ternary_overlap

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15495_directed_visits_as_ternary_overlap/_proof|_proof]]: The complete ternary value recovers each independent gap.
A synchronized pair of shortcut inputs separates the original
law from certain nonidentity affine images. Removing prefixes
then gives the affine criterion and the exact directed mass.

[[theory/models_computation/tao_power_rate/L15495_directed_visits_as_ternary_overlap/evidence/_index|evidence/]]: Test prefix recovery with the integer quotient retained,
construct synchronized words for signed shifts, and check
reversed words and exact masses at three pairs of centers.

***

**The common mass records a visit from one specified odd
integer to another, including the number of halvings.**

## Statement

Let $g_1,g_2,\ldots$ be independent with
$\Pr(g_i=r)=3\cdot 4^{-r}$ for $r=1,2,\ldots$. Put
$$
 G_i=\sum_{j=1}^i g_j,\qquad
 Z=\sum_{i\ge1}3^{i-1}2^{-G_i}\in\mathbb Z_3,\qquad
 \nu=\mathcal L(Z).
$$
Each summand has ternary valuation $i-1$. For a word
$v=(r_1,\ldots,r_n)$ of positive integers write
$$
 F_r(z)=\frac{3z+1}{2^r},\qquad
 F_v=F_{r_1}\circ\cdots\circ F_{r_n}.
$$
The empty word gives the identity.

**Affine maps.** For $a\in\mathbb Z[1/6]$ and integers $d,k$
let $\phi(z)=a+3^k2^d z$. On $\mathbb Q_3$,
$$
 \nu\not\perp\phi_*\nu
 \quad\Longleftrightarrow\quad
 F_v=\phi\circ F_w\quad\text{for some finite words }v,w.
 \tag{1}
$$
Here $\perp$ denotes mutual singularity of measures.

**Odd centers.** For odd integers $x,y$ of either sign use
$$
 g(y)=v_2(3y+1),\qquad S(y)=\frac{3y+1}{2^{g(y)}},\qquad
 H_k(y)=\sum_{0\le i<k}g(S^i y).
$$
Fix integers $k\ge0$ and $d$. Set
$\mu=\mathcal L(Z-x)$ and $\rho=\mathcal L(3^k2^d(Z-y))$.
Then $\mu=c\rho+\sigma$ with $\sigma$ a nonnegative measure
singular to $\rho$, where
$$
 c=\begin{cases}
  3^k4^{-H_k(y)} & S^k y=x,\ d=-H_k(y),\\
  0 & \text{otherwise}.
 \end{cases}
 \tag{2}
$$
In particular $c\rho$ is both the absolutely continuous part
of $\mu$ relative to $\rho$ and their largest common submeasure.
For $k<0$ invert the dilation and exchange the centers to
calculate the common mass.

## What it says

For $y=3$ the two gaps $1,4$ lead through $5$ to $1$.
The laws of $Z-1$ and $(9/32)(Z-3)$ have common mass
$9/1024$. At the same two centers and $k=2$, changing $d$
from $-5$ to any other integer gives mutually singular laws.
There is no restriction that $y$ be prime to three.

At $k=0$ only $x=y$, $d=0$ gives overlap. At $x=y$ a positive
overlap for some $k\ge1$ and some $d$ is equivalent to
periodicity of that odd integer. For instance $-5,-7,-5$
gives common mass $9/64$ at $k=2$, $d=-3$.

## What it does not give

Take $x=1$ and $y$ a fixed positive odd integer. A miss at
$y$ would give singularity for every pair $(k,d)$ with
$k\ge0$. The criterion does not exclude this possibility.
It gives no uniform rate at which finite residue tests can
distinguish singular measures. The common mass concerns the
two distributions. It is not the probability that two
independent samples are equal.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L15540_affine_images_of_a_ternary_gap_law/_index|L15540]]
proves the prefix criterion (1) for every invertible affine
map over the ternary field. For the restricted slopes and
translations in (1), the direct argument below also gives
the exact common mass (2) at signed odd centers.
[[theory/models_computation/tao_power_rate/L15541_first_arrivals_in_one_ternary_measure/_index|L15541]]
combines the different dates of first arrival at one for
positive odd inputs in a single finite measure.

[[theory/models_computation/tao_power_rate/L15023_information_in_the_ternary_record/_index|L15023]]
gives the asymptotic information retained by a ternary record
for stationary sources. For this independent gap law the
entropy per gap is $8/3-\log_2 3<\log_2 3$. The conditional
rate given $Z$ is therefore zero. The direct proof here
recovers each gap almost surely and uses this fact to compare
two different transforms of $Z$.

[[theory/models_computation/tao_power_rate/L14429_first_arrivals_with_independent_ternary_gaps/_index|L14429]]
uses these independent gaps for one of two samples in a
congruence test. Its other sample uses a conditional inverse
law. Here both laws use the independent gaps, and the exact
common part can be specified.
[[theory/models_computation/tao_power_rate/L14174_reading_a_first_visit_backwards/_index|L14174]]
treats dilates of a real first-visit correction measure.
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
bounds the probability of failing to synchronize a pair of
shortcut trajectories. For (1) a finite construction of a
single synchronized pair at each admissible shift suffices.

**The search behind "new".** On 2026-12-26 the ledger,
theory, research, and library Markdown were searched for
mutual singularity, common submeasure, directed visits,
affine overlaps, prefix laws, ternary addresses and records,
gap recovery, and forms of $3/4^g$ and $3\cdot4^{-g}$.
The search found no formula there for the common part in (2).
No separate literature search was made.

## Standing

Tier 0. An Astra writer supplied the working argument on
directed visits and ternary overlap. A separate Astra reader,
independent of the writer and of the card author, examined
all four steps, including the inverse affine map at negative
binary exponent and cancellation at signed rational inputs.
The Astra card author read the whole argument and derived
the recovery, synchronization, affine criterion, and exact
mass formula. The second reading carries no verification tier.

**Dependency roles.** The proof uses no other claim. The
information and synchronization comparisons above explain
the two steps proved directly here.

## How to verify

In the [[theory/models_computation/tao_power_rate/L15495_directed_visits_as_ternary_overlap/_proof|proof]]
check the entropy bound with the total duration retained,
the freedom to choose low bits after each block of steps,
and the parity of the translation when the relative map
is inverted. The
[[theory/models_computation/tao_power_rate/L15495_directed_visits_as_ternary_overlap/evidence/_index|finite checks]]
compare the resulting prefix maps by their exact coefficients
and also check the order of the gaps in signed examples.

## Roadmap

The criterion is proved for the stated affine maps. For a
fixed candidate miss $y$, ruling out simultaneous singularity
against the center $1$ would force a visit.
