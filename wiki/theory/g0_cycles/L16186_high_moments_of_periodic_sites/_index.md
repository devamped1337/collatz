---
name: theory/g0_cycles/L16186_high_moments_of_periodic_sites
desc: |
  Order-eleven moments of differences between parity words
  give a growth exponent below 0.9090 for periodic sites.
  A direct separation proof handles the joint observations.
  The limitations on local pair counts apply only to the
  specified estimates.
tags: []
sources: []
id: L16186
statement: |
  Use T(2v)=v and T(2v+1)=3v+2 on positive integers.
  Let P be the union of all cycles C except {1,2}, including
  even sites. Count each C once up to rotation. Write
  eta_C=S-p log_2 3 for least period S with p odd sites.
  (a) Some 0<gamma<0.9090 gives, for all X,Y>=1 and s>gamma,
  #(P intersect [1,X])=O(X^gamma),
  sum_(x in P,x>=Y) x^(-s)=O_s(Y^(gamma-s)).
  Thus sum_C eta_C^0.9090 is finite.
  (b) Put k=1/log_2 3 and J_l(x)=number of odd departures
  in l steps, with T(0)=0. On residues modulo 2^l having
  J_l=j, append any deterministic integer to each residue.
  Let D count ordered pairs by difference, cyclic in the
  residue and exact in the integer. Uniformly in l>=1 and
  0<=j<=l, ||D||_11=O(3.797930^l 1.67^(-2j)).
  (c) At j=floor(k l) with no appended coordinate or one
  with 2^o(l) values, liminf_l log_2(||D||_q)/(l(1+1/q))
  >=h/(2-h)>0.904, h=-k log_2 k-(1-k)log_2(1-k).
  For fixed z>1 let C_l(w)=sum_x z^(J_l(x)+J_l(x+w))
  over all residues mod 2^l. If ||C_l||_q<=2^o(l) V^l
  for fixed V>0, then (log_2 V-2k log_2 z)/(1+1/q)>0.90805.
  Use counting norms with fixed 1<=q<=infinity and
  1/infinity=0 in (c). [map: shortcut T]
status: proved
tier: 0
depends_on: [L16185]
created: 2026-12-27T11:50:00Z
updated: 2026-12-27T11:55:10Z
---

# theory/g0_cycles/L16186_high_moments_of_periodic_sites

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L16186_high_moments_of_periodic_sites/_proof|_proof]]: Shift moments, joint separation, the counting exponent and limits of the pair method.

[[theory/g0_cycles/L16186_high_moments_of_periodic_sites/evidence/_index|evidence/]]: Check every order-eleven inequality in the nine-bit table
and the numerical bounds for both method obstructions.

***

**An order-eleven count of differences gives a growth
exponent below $0.9090$ for the union of all extra cycles.**
The proof tracks nine bits of an affine offset and proves
the required separation theorem in the appendix.

## Statement

Use $T(2v)=v$ and $T(2v+1)=3v+2$ on positive integers.
Let $\mathcal P$ be the union of all cycles $C$ except
$\{1,2\}$, including even sites. Count each $C$ once up
to rotation. For its least period $S$ with $p$ odd sites
put $\eta_C=S-p\log_2 3$.

**(a) Periodic sites.** For some real $0<\gamma<0.9090$,
all real $X,Y\ge1$ and every real $s>\gamma$,
$$
 \#(\mathcal P\cap[1,X])=O(X^\gamma),\qquad
 \sum_{x\in\mathcal P,\ x\ge Y}x^{-s}=O_s(Y^{\gamma-s}).
$$
In particular $\sum_C\eta_C^{0.9090}<\infty$.

**(b) Local count.** For integers $l\ge1$ and $0\le j\le l$,
retain every residue $x$ modulo $2^l$ having $J_l(x)=j$
odd departures in $l$ steps. Use least representatives
and $T(0)=0$. Append any fixed integer function of $x$
to the residue. Let $D$ count ordered pairs by difference,
cyclic in the residue and exact in the appended coordinate.
Uniformly in these choices,
$$
 \|D\|_{11}\ll 3.797930^l\,1.67^{-2j}.
$$

**(c) Limits on two local estimates.** Use counting norms
with fixed $1\le q\le\infty$, taking $1/\infty=0$.
Set $\kappa=1/\log_2 3$ and
$h=-\kappa\log_2\kappa-(1-\kappa)\log_2(1-\kappa)$.
If $j=\lfloor\kappa l\rfloor$ and the appended coordinate
is absent or takes only $2^{o(l)}$ values, then
$$
 \liminf_{l\to\infty}\frac{\log_2\|D\|_q}{l(1+1/q)}
 \ge\frac{h}{2-h}>0.904 .
$$
For fixed $z>1$ let $C_l(w)=\sum_x z^{J_l(x)+J_l(x+w)}$
on the full residue group modulo $2^l$. For any fixed
$V>0$,
$$
 \|C_l\|_q\le 2^{o(l)}V^l
 \quad\Longrightarrow\quad
 \frac{\log_2 V-2\kappa\log_2 z}{1+1/q}>0.90805 .
$$

## What it says

Every fixed iterate permutes the periodic sites. This
allows simultaneous observations of large sites at many
dates. After fixing counts, partition the observations
between two sides of a graph. Two vertices with a common
neighbor have differences constrained on the opposite side.
Projecting to selected windows leaves few completions.
Hölder's inequality then turns the local moment in (b)
into a count of trajectories.

## What it does not give

The power sum in (a) has no numerical upper bound here.
Part (c) uses zero shift and the total number of pairs.
Its limits concern full local counts summed freely after
projection. Neither number bounds the actual growth
exponent from below. A thinner alphabet or further
constraints between shifts could change the calculation.

## What was on file and what is new

[[theory/g2_divergence/L15440_weighted_projections_of_parity_windows/_index|L15440]]
already gives an exponent below $0.905947$ on its inputs.
Take offset one and use injectivity of every iterate on
$\mathcal P$. Summing over octaves gives the tails, and
subadditivity of the power $0.9090$ gives the cycle sum.
Here a single order and a proof of multidimensional
separation give an independent route to (a).
[[theory/g2_divergence/L15732_projection_costs_for_parity_cubes/_index|L15732]]
already gives $0.90806610$ at depth one in its graph model
in proof section 5. Part (c) gives direct local inequalities
with the specified restrictions on appended coordinates
and exponential weights.

## Standing

Proved, tier 0. The [proof](_proof.md) develops the moments,
projection argument and local limitations of the working
note *Periodic Collatz sites from two directions*, sections
2 to 5 and the separation appendix. A GPT-6.3 Astra reader
independent of the source and card writers examined these
source arguments and the code logic at the stated finite
inputs. The reader did not replay the calculation or check
the rewrite.

**Dependency roles.**
[[theory/g0_cycles/L16185_incoming_cost_of_periodic_sites/_index|L16185]]
supplies the permutation property, the odd excess identity,
the parity bijection and the logarithm enclosure. Its
numerical descent and cycle sum bounds are unnecessary.

## How to verify

Check that the separation argument takes the dimension
fixed before passing to larger numbers of windows. Count
pairs without multiplying by the number of witnesses to
a common neighbor. From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L16186_high_moments_of_periodic_sites/evidence/main.py
~~~

The [finite checks](evidence/_index.md) certify the vector
inequalities, the gain comparison and the two local
obstructions. The vector search itself requires no
convergence guarantee.

## Roadmap

An explicit onset for the separation estimate could give
a numerical bound for the power sum. Convergence of the
sum still allows individual cycles, leaving
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]]
open.
