---
name: theory/models_computation/tao_power_rate/L16149_blocks_of_contraction_times
desc: |
  For starts inserted at successive dates in a block,
  simultaneous meetings give a finite limiting list with
  independent labels. A second moment bound and two tail
  estimates allow many blocks to be compared.
tags: []
sources:
  - "J.-H. Evertse and R. G. Ferretti, A further improvement of the Quantitative Subspace Theorem (2013), (1.1)"
id: L16149
statement: |
  Use T(2x)=x, T(2x+1)=3x+2. Put theta=log_2 3,
  gamma=1-theta/2, kappa=2 gamma^(3/2)/theta,
  sigma=sqrt(B)/kappa, M=sqrt(B)/(2 sqrt(gamma)).
  Let B tend to infinity, V uniform on the integer octave
  with real log height B_0=B+O(1). Fix K,A positive.
  At every integer date 0<=r<=K sqrt(B), start all sites
  floor(3^(c_r+i) 2^(-r) V)+j with initial counts c_r+i,
  where c_r>=0 are deterministic integers r/theta+O(1),
  i,j integral, 0<=i<=A log_2 B and abs(j)<=B^A.
  Add one to the count on each odd departure. Join paths
  agreeing in site and count at some common date. Use h for
  the first minimizer of 2^(t/16) T^t x from a birth site x,
  Lambda=T^h x and t_F for first hit of fixed finite F,
  missing on avoidance. W is the first site in F or in
  D={x:Lambda(x)=x}. For u,R>=1 the probabilities that
  some abs(h-B/gamma)>u sqrt(B), or some Lambda>=R,
  are O(u^(-2)+B^(-4)), O(R^(-eta)+B^(-4)) respectively,
  eta from landing_label_tail. Class counts and counts of
  distinct records (W and the triples of absolute date,
  site and count at h,t_F) have bounded second moments.
  Assume the rational Subspace Theorem at infinity, 2, 3.
  With probability tending to one classes are given by
  absolute h dates alone, with a common record within each
  and distinct absolute hit dates among hitting classes.
  For a class, at each present date s with count a take
  (s-B/gamma)/sigma and (gamma a-B/2)/M. The ordered classes
  with these clocks and W converge to time-one positions
  of coalescing standard Brownian motions from a countable
  dense subset of [0,kappa K] including endpoints, each
  with both clocks equal to that position at present dates
  and an independent natural W label. This holds jointly
  on fixed nondegenerate subintervals in r/sqrt(B) with
  incidences, and for fixed lists of deterministic dates
  with limiting scaled positions. The conclusion survives
  arbitrary nonempty selections at each date. The limiting
  mean class count is 1+kappa K/sqrt(pi). [map: shortcut T]
status: proved
tier: 0
depends_on: [L13897, L14129, L14552, L16146]
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16149_blocks_of_contraction_times

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16149_blocks_of_contraction_times/_proof|_proof]]: Align all births on common low bits. Bound the second
moment of the number of states after a fixed fraction
of the available bits. Use finite grids for the list
and remove one ternary progression for the tails.

[[theory/models_computation/tao_power_rate/L16149_blocks_of_contraction_times/evidence/_index|evidence/]]: Compare states from every birth with their lifts at
the common observation date. Check the exact shifted
dates and counts for a finite target.

***

**Paths started at different dates in a block admit a
joint limit for their exact agreements, labels and clocks.**

## Statement

Use $T(2x)=x$, $T(2x+1)=3x+2$ on positive integers. Put
$$
 \theta=\log_2 3,\quad \gamma=1-\theta/2,\quad
 \beta=\gamma/\theta,\quad \kappa=2\sqrt\gamma\,\beta,\quad
 \sigma_B=\sqrt B/\kappa,\quad M_B=\sqrt B/(2\sqrt\gamma).
$$
Fix $K,A>0$. For $B\to\infty$ let $V$ be uniform on the
integers in $[2^{B_0},2^{B_0+1})$, $B_0=B+O(1)$ real.
For each integer $0\le r\le m=\lfloor K\sqrt B\rfloor$
specify a deterministic integer $c_r\ge0$ with
$c_r=r/\theta+O(1)$ uniformly. At date $r$ start all
paths with site and count
$$
 \left(\left\lfloor3^{c_r+i}2^{-r}V\right\rfloor+j,\ c_r+i\right),
 \quad 0\le i\le A\log_2 B,\quad |j|\le B^A,                  \tag{1}
$$
where $i,j$ are integers. Use $T$ after that date,
incrementing the count at each odd departure. Two paths
belong to one permanent class if they agree in site
and count at some common date at or after both starts.

From any birth site $x$ let $h=h(x)$ be the earliest
minimizer of $2^{t/16}T^t x$ over integers $t\ge0$,
$\Lambda(x)=T^h x$, $D=\{x:\Lambda(x)=x\}$. Fix a finite
set $F$ of positive integers, possibly empty. Let $W$
be the first site in $D\cup F$, and $t_F$ the first hit
time of $F$ or a missing symbol. Include time zero.
The **record** consists of $W$ and the triples of
absolute date, site and count at the two relative dates
$h,t_F$, using a missing triple on avoidance. In particular
the absolute minimizing date is $r+h$.

**(a) Limit of the list.** Assume the rational Subspace
Theorem at $\infty,2,3$. With probability tending to one,
equality of absolute minimizing dates gives the permanent
partition, members of each class have a common record
and hitting classes have distinct absolute hit dates.
List classes by absolute minimizing date, breaking any
ties arbitrarily. Use $W$ and at each present date $s$
with count $a$ record the clocks
$$
              \frac{s-B/\gamma}{\sigma_B},\qquad
              \frac{\gamma a-B/2}{M_B}.                       \tag{2}
$$
Use any member per class and missing clocks for a miss.

In distribution the list tends to the following one.
Run coalescing standard Brownian motions from a countable
dense subset of $[0,\kappa K]$ including endpoints. They
are independent up to contact and identical thereafter.
Use one entry per distinct position at time one, in order.
Independently of the paths, give each entry an independent
$W$ of the limiting law for uniform positive integers
through $X\to\infty$. This determines $\Lambda$, the
first site in $F$ or meeting component on a miss, and
$t_F-h$ on a hit. At each present date both clocks
equal the Brownian endpoint. Use the ordinary topology
for clocks and discrete topology for list length, labels
and missing symbols.

For any finite set of fixed subintervals of positive
length in $[0,K]$, retain also which entries come from
dates with $r/\sqrt B$ in each subinterval. In the limit
use the Brownian images from the corresponding intervals
multiplied by $\kappa$. For any fixed finite list of
deterministic dates with $r/\sqrt B\to s$, retain their
class incidences as well, using starts $\kappa s$ in the
limit. Include all named endpoints and positions in the
countable family. These conclusions hold jointly.
With probability tending to one the full lists and
incidences are unchanged by **any** selection retaining
at least one path per date, even after seeing $V$.

**(b) Bounds.** Without the extra hypothesis, the numbers
of permanent classes and of distinct records have bounded
second moments. Uniformly in $u,R\ge1$,
$$
 \begin{aligned}
 \Pr\!\left(\max|h-B/\gamma|>u\sqrt B\right)
           &\ll u^{-2}+B^{-4},\\
 \Pr\!\left(\max\Lambda\ge R\right)
           &\ll R^{-\eta}+B^{-4},                              \tag{3}
 \end{aligned}
$$
where the maxima use all of (1) and $\eta$ is the positive
exponent of `landing_label_tail`. Thus under the hypothesis
of (a) the two means tend to $1+\kappa K/\sqrt\pi$.
Constants may depend on the fixed parameters and the
bounds on $B_0-B$ and $c_r-r/\theta$.

## What it says

A whole block of possible first contraction dates can
be represented in a common experiment. Even when the
number of sites offered at each date is a large fixed
power of $B$, the limiting list is finite.

## What it does not give

The convergence concerns fixed $K$. It gives no
independence of different blocks. The invariance under
selection concerns the specified lists and incidences.
The proof of agreement at a specified date does not
cover simultaneous agreement within each birth date
over the entire block.

## What was on file and what is new

L16146 treats a fixed number of moving affine starts.
[[theory/models_computation/tao_power_rate/L14552_synchronized_classes_in_growing_windows/_index|L14552]]
bounds survival on ordinary windows. Here the
different starting dates and the growing list require
a common observation time, a simultaneous comparison
on subintervals and a bound on exceptional records.
This comparison is within the corpus.

## Standing

A GPT-6 card author derived this result from the working
arguments on growing windows and earliest hits. A fixed
observation time and a second moment estimate control
the exceptional lists. This is an author record.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14552_synchronized_classes_in_growing_windows/_proof|L14552, proof (6)–(7)]]
supplies the restart estimates.
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897 (1)]]
removes a ternary class and
[[theory/models_computation/tao_power_rate/L14129_orbit_restart_below_a_moving_height/_index|L14129]]
gives a coupling to a walk. The [proof](_proof.md)
specifies the paper inputs on grid coverage, counts,
minimum sites and tails.
[[theory/models_computation/tao_power_rate/L16146_moving_counts_and_times/_index|L16146]]
supplies the fixed-list transfer in (a), assuming the
[[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|Subspace Theorem in Evertse and Ferretti (1.1)]]
over the rationals for fixed forms in each fixed
dimension at least two at $\infty,2,3$.
The library checked the statement. Its proof is assumed.

## How to verify

In the [proof](_proof.md) check the unread variable after
each birth, simultaneous coverage on a fixed mesh, the
count clock shift and the second moment before removing
a ternary restriction. The [checks](evidence/_index.md)
test agreement under lifts and changes of time origin.

## Roadmap

The list limit and uniform bounds are proved at the
stated inputs. The estimates concern a single block.
