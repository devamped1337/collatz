---
name: theory/g0_cycles/L16162_periodic_site_exponent
desc: |
  There is a growth exponent below 0.9493 for the number
  of periodic sites through X. The proof compares pairs of
  trajectories across four blocks. It gives convergence of
  the sum of the binary excesses to power 0.9493.
tags: []
sources: []
id: L16162
statement: |
  Use T(2v)=v and T(2v+1)=3v+2 on positive integers.
  Take all cycles C other than {1,2}, once up to rotation.
  Write S for the least period of C, p for its odd count
  and eta_C=S-p log_2 3. Let P contain exactly the sites
  of these cycles, both even and odd. There is a real
  0<gamma<0.9493 such that for all real X>=1,
  #(P intersect [1,X])=O(X^gamma), and for every real
  s>gamma and all real Y>=1,
  sum_(x in P, x>=Y) x^(-s)=O_s(Y^(gamma-s)).
  In particular sum_C eta_C^0.9493 is finite.
  For H(u)=-u log_2 u-(1-u) log_2(1-u) on 0<u<1,
  0.94995552<H(1/log_2 3)<0.94995553. [map: shortcut T]
status: proved
tier: 0
depends_on: [L16161]
created: 2026-12-27T10:46:29Z
updated: 2026-12-27T10:55:41Z
---

# theory/g0_cycles/L16162_periodic_site_exponent

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L16162_periodic_site_exponent/_proof|_proof]]: Separate two integer coordinates by a polynomial index bound.
Count compatible shifts of four parity blocks using a graph of
periodic starts, then sum the resulting octave estimates.

[[theory/g0_cycles/L16162_periodic_site_exponent/evidence/_index|evidence/]]: Check the entropy interval, the cut and shift inequalities and
the exponent used in the large-growth contradiction.

***

**The number of periodic sites through $X$ admits a growth
exponent strictly below $0.9493$.** This lies below the
binary entropy at the odd fraction $1/\log_2 3$.

## Statement

Use $T(2v)=v$ and $T(2v+1)=3v+2$ on positive integers.
Take every cycle $C$ other than $\{1,2\}$ once up to rotation.
Let $S$ be its least period, $p$ its odd count and
$\eta_C=S-p\log_2 3$. Let $\mathcal P$ be the union of
these cycles, including both even and odd sites.

For some real $0<\gamma<0.9493$, all $X,Y\ge1$ and each
real $s>\gamma$,
$$
 \#(\mathcal P\cap[1,X])=O(X^\gamma),\qquad
 \sum_{x\in\mathcal P,\ x\ge Y}x^{-s}=O_s(Y^{\gamma-s}).
$$
In particular $\sum_C\eta_C^{0.9493}<\infty$.
For $H(u)=-u\log_2 u-(1-u)\log_2(1-u)$ on $0<u<1$,
$$
 0.94995552<H(1/\log_2 3)<0.94995553 .
$$

## What it says

On a densely occupied octave, injectivity at each fixed date
keeps almost all of the selected trajectories above a common
lower bound for four successive blocks. Fix the odd count
in each block on a large subset. Record the low bits
at each block start and the affine correction for each of the
first three blocks. If two ordered pairs agree in three of
the four recorded differences, the remaining difference has
only subexponentially many possibilities in the bit length.
Counting pairs sharing the same two blocks now saves an
exponential factor over counting parity words alone.

The tail bound follows by summing octaves. Each cycle's excess
is a sum of positive corrections at its odd sites. At power
$0.9493$ the power of that sum is bounded by the sum of the
individual powers. Distinct cycles use disjoint sites.

## What it does not give

The intermediate bound below $0.9484$ uses the assumption
that the growth exponent is at least $0.9493$. It yields a
contradiction. The proof gives no numerical bound on the sum
of the powers and does not imply finiteness of the cycle set.

## What was on file and what is new

[[theory/g0_cycles/L13628_unconditional_cycle_margin_and_union_upgrade/_index|L13628(2a)]]
already treats the entire periodic set at exponent $0.9273$.
[[theory/spine_potential/L13531_two_parity_windows_half_floor/_index|L13531(a)]]
contains the shift estimate with a constant weight.
[[theory/g2_divergence/L15440_weighted_projections_of_parity_windows/_index|L15440]]
uses pairs with a shared neighbor and the Subspace Theorem.
Its stronger exponent applies here because every iterate
permutes the periodic set.
Here four blocks suffice to go below the entropy exponent
using a two-coordinate separation argument proved directly
by auxiliary polynomials.

## Standing

Proved, tier 0. The card author derived separation, the shift
estimates and the four-block count from the working note *Periodic
Collatz sites below the entropy exponent*, sections 4 and 5. A
GPT-6.3 Astra reader independent of the source writer and the card
author examined the source argument and the accompanying code. The
reading used the finite calculations as inputs. No independent
verification record or formal proof is filed.

**Dependency roles.**
[[theory/g0_cycles/L16161_periodic_excess_clock/_index|L16161]]
supplies the parity residue bijection, the affine formula
on each residue and the identity for the excess as a sum
over odd sites. Its numerical excess bound is unnecessary.

## How to verify

Check the Taylor weights before and after the determinant
factorization. For each omitted block, check divisibility
at the other three and the number of possible completions.
Count an ordered pair once even if it has several common
neighbors. From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L16162_periodic_site_exponent/evidence/main.py
~~~

The [finite checks](evidence/_index.md) test shift counts
at short lengths and certify the numerical inequalities.
They do not verify the limiting separation argument.

## Roadmap

A quantitative separation bound could give a starting scale
for the growth estimate. Even an explicit summable upper
bound would still have to exclude individual cycles to prove
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]].
