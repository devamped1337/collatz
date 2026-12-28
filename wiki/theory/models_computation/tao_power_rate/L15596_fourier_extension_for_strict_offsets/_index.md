---
name: theory/models_computation/tao_power_rate/L15596_fourier_extension_for_strict_offsets
desc: |
  Strict arrival offsets admit square-integrable weights
  at every Fourier exponent above two. A linear projection
  of independent first-visit marks has a density exactly
  when every column can be deleted without losing rank.
tags: []
sources: []
id: L15596
statement: |
  Use T(2v)=v and T(2v+1)=3v+2 on positive integers.
  Fix 0<s<=1/16. For each positive integer z let B_z be the weak
  limit as l tends to infinity of the sum of mass 3^h/2^l
  at u=z-x 3^h/2^l over T^l x=z with h odd departures and
  T^(l-i)x>2^(si)z for 1<=i<=l. This limit exists.
  For 2<p<infinity and g in L^2(B_z), the supremum over
  complex a on [0,1/(3(2^s-1))] with sup norm plus total
  variation at most one of |integral a(u)g(u)exp(2 pi i t u)
  dB_z(u)| has L^p(dt) norm O_(s,p)(||g||_2), uniformly in z.
  The same bound holds in l^p on sets of spacing at least one.
  The integral norm estimate fails at two if 3 does not divide z.
  For a positive integer y prime to three let mu_y be the weak
  limit of mass 1/X at x 3^h/(2^l y) for each x<=X first
  visiting y at l with h odd departures. Let nu be any nonzero finite positive measure
  absolutely continuous with respect to a product of k measures
  chosen from the B_z and mu_y. For any real r by k matrix A
  of rank r>=1, A_*nu is absolutely continuous iff deleting
  any one column preserves rank. In that case the product
  itself projects to an L^(1+epsilon) density for some epsilon>0,
  and to an L^2 density for strict offsets alone.
  [map: positive shortcut T]
status: proved
tier: 0
depends_on: [L13897, L14158]
created: 2026-12-27T07:43:02Z
updated: 2026-12-27T07:43:02Z
---

# theory/models_computation/tao_power_rate/L15596_fourier_extension_for_strict_offsets

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15596_fourier_extension_for_strict_offsets/_proof|_proof]]: Test frequency differences against the strict rows.
A matrix estimate over dyadic resonances gives a
summable cost when passing to shorter rows.

[[theory/models_computation/tao_power_rate/L15596_fourier_extension_for_strict_offsets/evidence/_index|evidence/]]: Compare visits computed forwards and by exact splitting.
Check parity characters at every primitive denominator
and count bases in two projection examples.

***

**The Fourier bound holds for every square-integrable
weight at every exponent above two. A linear projection
of independent marks has a density precisely when no
input can be recovered by a linear functional of the output.**

## Statement

On positive integers use $T(2v)=v$, $T(2v+1)=3v+2$.
Write $J_l(x)$ for the number of odd departures in $l$
steps, $e(v)=\exp(2\pi i v)$ and $\delta_u$ for a unit
mass at $u$. Fix $0<s\le1/16$ and let $M_s=1/(3(2^s-1))$.
At each positive integer $z$ take the weak limit
$$
 B_z=B_{z,s}=\lim_{l\to\infty}
  \sum_{\substack{T^l x=z\\T^{l-i}x>2^{si}z\ (1\le i\le l)}}
    \lambda_x\delta_{z-\lambda_x x},\qquad
    \lambda_x=3^{J_l(x)}2^{-l}.
$$
It exists, is supported on $[0,M_s]$ and is nonzero
exactly for $3\nmid z$.

**Extension.** Fix $2<p<\infty$. For any $g\in L^2(B_z)$ set
$$
 G_g(t)=\sup_{\|a\|_\infty+\operatorname{Var}(a)\le1}
         \left|\int a(u)g(u)e(tu)\,dB_z(u)\right|.
$$
The complex multiplier $a$ on $[0,M_s]$ may vary with
$t$. The weight $g$ stays fixed. Uniformly over $z$ and
sets $\Lambda\subset\mathbb R$ of mutual spacing at least one,
$$
 \|G_g\|_{L^p(\mathbb R,dt)}+
 \|G_g\|_{\ell^p(\Lambda)}\ll_{s,p}\|g\|_{L^2(B_z)}.           \tag{1}
$$
For $3\nmid z$ the continuous estimate fails at $p=2$
even with $a=g=1$.

**Projections.** For $3\nmid y$, $y$ a positive integer,
write $t_y(x)$ for the first visit time to $y$, infinite
on a miss. Include the first-visit measure
$$
 \mu_y=\lim_{X\to\infty}\frac1X
   \sum_{\substack{x\le X\\t=t_y(x)<\infty}}
               \delta_{x3^{J_t(x)}/(2^t y)} .
$$
Take a product $\sigma$ of $k$ factors chosen from the
$B_z$ and $\mu_y$, allowing repetitions. Let $\nu$ be
any nonzero finite positive measure absolutely continuous
with respect to $\sigma$,
including any restriction of positive mass. For a real
$r\times k$ matrix $A$ of rank $r\ge1$,
$$
 A_*\nu\text{ is absolutely continuous on }\mathbb R^r
 \quad\Longleftrightarrow\quad
 \operatorname{rank} A_{\widehat i}=r\quad(1\le i\le k),        \tag{2}
$$
where $A_{\widehat i}$ deletes column $i$. If the test fails
the image is singular. When it passes, $A_*\sigma$ has an
$L^{1+\epsilon}$ density for some $\epsilon>0$ and an $L^2$
density if all factors are strict offsets. In particular
all $k-1$ differences from one common reference mark have
a joint density for $k\ge2$.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L15460_fourier_decay_of_first_visit_marks/_index|L15460]]
gives pointwise decay for smooth phases and a uniform
two-factor density estimate including $21/20$ under its
stated inputs. Here the phase is linear. The estimate (1)
controls arbitrary square-integrable weights, including
a further choice of multiplier at each frequency. The
projection test treats any number of columns and rows.
It uses only the summability of the cut weights with a
small power to spare for the $L^{1+\epsilon}$ conclusion.

## What it does not give

The constants in the first-visit density bound may depend
on the targets and matrix. We assert no $L^2$ bound for the
full first-visit projection, no independence of observations
on a common orbit and no estimate for nonlinear projections.

## Standing

Proved at tier 0, recorded by Plasma AI. The source texts
*Fourier integrability at every exponent above two* and
*Fourier restriction at every exponent above two after a
change of coordinate* supplied the resonant frequency
calculation, the argument on frequency differences and
the column criterion. The author of the second text also
checked the linear norm order and truncation after seeing
parts of the other readings. The projection argument builds
on *Rank bounds for projections of first-visit laws*.

The source authors and two other readers used GPT-6.3
Astra. Both readers examined the earlier vector proof
separately from its author. One contributed the countwise
argument used in the scalar version. The other also gave a
direct proof of the linear column criterion. Both examined
the weighted argument independently of its author, one
checking the residue weights, the norm estimates and the
projection step and the other checking the separated
frequencies and recursion. These are readings with shared
texts. The card author is distinct from the source authors
and readers. A further independent reader using GPT-6.3
Astra examined the card's frequency alternatives, recursion,
maximal bound and projection argument.

The card author derived the linear proof below, including
the binary frequency alternative, the matrix bounds and
the shorter-row recursion. The maximal estimate here uses
partitions by the mass of $|g|^2$. The projection proof
averages over all bases and uses the fixed-target count
from the paper. The named inputs below were read at their
stated scope without rederiving their proofs. No formal
verification or priority claim is made.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897 (1)]]
removes odd residue conditions with the endpoint and
count retained.
[[theory/models_computation/tao_power_rate/L14158_first_visit_at_an_exact_time/_index|L14158]]
gives the null closure of first-visit marks. The paper
`paper/parts/p04_backward_tree/first_arrivals_uniform.tex`
supplies positivity at $s=1/16$ (`strict_bands_measure`),
the decomposition of $\mu_y$ (`first_visit_series`),
the lower bound on the mark (`first_arrivals_uniform_size`)
and the count of cuts (`first_visit_minima`). The comparison
with L15460 is contextual.

## How to verify

In the [[theory/models_computation/tao_power_rate/L15596_fourier_extension_for_strict_offsets/_proof|proof]],
check the conditioning in §2, the removal of $3^q$ in §4,
the zero character in §5 and the order of summation in §6.
The [[theory/models_computation/tao_power_rate/L15596_fourier_extension_for_strict_offsets/evidence/_index|finite checks]]
test the strict splits, the parity characters and column deletion.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15596_fourier_extension_for_strict_offsets/evidence/main.py
~~~

## Roadmap

For which matrices in (2) is the density square-integrable
for every choice of first-visit targets?
