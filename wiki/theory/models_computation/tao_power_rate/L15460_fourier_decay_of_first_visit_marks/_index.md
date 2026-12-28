---
name: theory/models_computation/tao_power_rate/L15460_fourier_decay_of_first_visit_marks
desc: |
  First-visit and escape marks have uniform Fourier decay
  after smooth coordinate changes. Independent sums have
  densities bounded in L^(21/20). Logarithmic marks give
  every inverse log power. The discrepancy bound applies
  almost everywhere for a prescribed sequence.
tags: []
sources:
  - "Corvaja and Zannier, On the length of the continued fraction for values of quotients of power sums (2005), p. 741, finite-place rational Subspace Theorem."
  - "Evertse and Ferretti, A further improvement of the Quantitative Subspace Theorem (2013), equation (1.1)."
id: L15460
statement: |
  Use T(2u)=u, T(2u+1)=3u+2 on positive integers. Put
  theta=log_2 3, eta=1 minus binary entropy at 15/(16 theta).
  Assume the finite-place rational Subspace Theorem over Q at
  infinity, 2 and 3 for the estimates using L15452.
  A mark is D=x 3^j/(2^l T^l x) with j odd departures in l
  steps from x. Use (i) first visits to any positive target,
  (ii) the limiting mark as l tends to infinity on any union of
  unbounded components, or (iii) the stop at first visit to the
  union of a fixed finite F and the sites minimizing their own
  2^(l/16) T^l at zero. Components group paths meeting at possibly
  unequal dates. Use the weak limiting measures, giving each
  included start x<=X weight 1/X. Marks lie in [d,1] for some
  absolute d>0. On [d/2,2] take real C^2 phases Phi with
  c<=|Phi'|<=C, |Phi''|<=C for fixed c,C>0 and complex amplitudes
  A with supremum plus variation at most one. For |t|>=2 the
  integral of A(D) exp(2 pi i t Phi(D)) is O((ln |t|)^(-1/2))
  uniformly, allowing an invariant weight of modulus at most one
  in (ii) and separate Phi,A per stop site in (iii), with constants
  depending on c,C and in (iii) on F.
  For (i),(ii) push the positive laws forward by Phi. Any two
  such laws have convolution on R with L^p norm uniformly bounded
  for each 1<p<1/(1-2 eta), including 21/20. For every fixed
  sequence of distinct positive integers b_n, almost every s for
  each such law gives interval discrepancy of b_n s mod one
  through N of order at most N^(-1/6) ln(2N)^(3/2+epsilon)
  for every epsilon>0, with point-dependent constants.
  For real t>=2 suppose |g|,|alpha|,|beta|<=1 and g(x)=alpha g(Tx)
  at even x, g(x)=beta g(Tx) at odd x outside E with at most
  C0 t^b Y^(1-epsilon) exceptions through each Y>=1,
  0<epsilon<=1, b<=epsilon/10. For every A>0, X>=t^(51/50),
  intervals I in [X,2X], the modulus of sum_I g(x) x^(it)
  divided by X is O_(A,epsilon,C0)((ln t)^(-A)).
  The integrals of D^(it) under (i)-(iii) are O_A((ln t)^(-A))
  allowing the invariant weight in (ii), weights of modulus at
  most one by stop label and constants depending on F in (iii).
  This also holds uniformly for first visits to finite lists of
  size <=t^(1/10) with weights of modulus at most one by label,
  and for strict visits to z requiring T^i x>2^((l-i)/16) z
  for 0<=i<l. For three targets prime to three and fixed nonzero
  real powers, the product of the powered supports of their
  first-visit laws contains an open interval.
  [map: positive shortcut T]
status: proved
tier: 0
depends_on: [L13897, L14130, L14150, L14158, L14552, L15452]
created: 2026-12-26T08:28:47Z
updated: 2026-12-26T08:28:47Z
---

# theory/models_computation/tao_power_rate/L15460_fourier_decay_of_first_visit_marks

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15460_fourier_decay_of_first_visit_marks/_proof|_proof]]: Use agreement on short windows and residue removal on the
windows with unequal records. Keep the mass of each head in
the Fourier estimate.

[[theory/models_computation/tao_power_rate/L15460_fourier_decay_of_first_visit_marks/evidence/_index|evidence/]]: Recover all equal-count collisions from a single residue
period and compare suffix profiles at two first-visit targets.

[[theory/models_computation/tao_power_rate/L15460_fourier_decay_of_first_visit_marks/logarithms|logarithms]]: Group equal sites and counts. Sum the oscillating pairs in
each progression, then propagate over higher octaves. Apply
the bound to logarithmic laws and their support sums.

[[theory/models_computation/tao_power_rate/L15460_fourier_decay_of_first_visit_marks/sums|sums]]: Bound the fourth power integral of a single head transform.
Sum the interpolated estimates for pairs and use separated
samples for the discrepancy bound.

***

**Two independent first-visit marks give an absolutely
continuous sum after smooth changes of coordinate, even
though each first-visit law is singular.**

## Statement

Use $T(2u)=u,\ T(2u+1)=3u+2$ on the positive integers.
Put $\theta=\log_2 3$ and $\eta=1-H_2(15/(16\theta))$,
where $H_2$ is binary entropy. Retain the finite-place
rational Subspace Theorem at $\infty,2,3$ for the estimates
using L15452.

After $l$ steps from $x$ with $j$ odd departures put
$$
                       D=\frac{x3^j}{2^lT^lx}.
$$
Use the following weak limiting laws on the real line, giving
each included start through $X$ mass $1/X$ before $X\to\infty$.

1. Use the first visit to any positive target $y$, including
   date zero. Omit misses.
2. Use the limiting mark on any union of escaping components.
   Escaping means unbounded. Two paths are in one component
   when they meet at possibly unequal dates.
3. Fix a finite set $F$, possibly empty. Use the first visit
   to $\mathcal H\cup F$, with $\mathcal H$ the set of sites
   $z$ minimizing their own $2^{l/16}T^l z$ at $l=0$.

There is an absolute $D_*>0$ with $D\in[D_*,1]$ throughout.
For case 2 the limiting measure may include any invariant
weight of modulus at most one in the Fourier estimates.

**Smooth coordinates.** On $[D_*/2,2]$ take a real $C^2$
phase $\Phi$ with $0<c\le|\Phi'|\le C$, $|\Phi''|\le C$,
and a complex amplitude $A$ with supremum plus variation at
most one. For any of the three measures, uniformly at $|t|\ge2$,
$$
       \left|\int A(D)e^{2\pi i t\Phi(D)}\,d\mu(D)\right|
                              \ll (\ln |t|)^{-1/2}.
$$
In case 3 allow a separate phase and amplitude per stop site,
summing the integrals. The constant may depend on $c,C$ and
in case 3 on $F$.

**Independent sums and sampling.** Take the positive laws
in cases 1 and 2 pushed forward by such coordinates $\Phi$.
The convolution of any two on $\mathbb R$ has a density with
uniform $L^p$ bound depending on $c,C,p$ whenever
$$
                   1<p<1/(1-2\eta).
$$
This includes $p=21/20$. The changes of coordinate can differ,
so reflection gives differences too.

For any prescribed sequence of distinct positive integers $b_n$,
for almost every $s$ under each such law, for every $\epsilon>0$,
$$
 D_N(s)=\sup_I\left|
   \frac1N\#\{n\le N:\{b_ns\}\in I\}-|I|\right|
 \ll_{s,\epsilon} N^{-1/6}(\ln(2N))^{3/2+\epsilon}.
$$
Here $I$ ranges over arcs of the unit circle. The exceptional
set and constants can depend on the sequence. Thus almost
every sampled point is normal in every integer base at least
two, by taking the countable family of power sequences.

**Logarithmic coordinates.** For every $A>0$ and $t\ge2$,
$$
                      \left|\int D^{it}\,d\mu(D)\right|
                                    \ll_A(\ln t)^{-A}.
$$
This holds in cases 1–3, with weights of modulus at most one
per stop label and constants depending on $F$ in case 3.
It also holds uniformly for first visits to any finite list of
at most $t^{1/10}$ targets with weights of modulus at most one
per label, and for strict arrivals at any $z$, requiring
$T^i x>2^{(l-i)/16}z$ for $0\le i<l$ at a visit $T^l x=z$.
For targets $y_1,y_2,y_3$ prime to three, let $K'_{y_i}$ be
the corresponding first-visit supports. For fixed real
$u_1,u_2,u_3\ne0$ the set
$$
             \{v_1^{u_1}v_2^{u_2}v_3^{u_3}:
                            v_i\in K'_{y_i}\}
$$
contains a nonempty open interval.

The log estimate uses the following uniform sum bound.
For $t\ge2$ take $|g|,|\alpha|,|\beta|\le1$ with
$g(x)=\alpha g(Tx)$ on even inputs and $g(x)=\beta g(Tx)$
on odd inputs, except on a set with at most
$C_0 t^bY^{1-\epsilon}$ members through each $Y\ge1$,
$0<\epsilon\le1$, $b\le\epsilon/10$. For $X\ge t^{51/50}$
and all intervals $I\subset[X,2X]$,
$$
 \frac1X\left|\sum_{x\in I}g(x)x^{it}\right|
                          \ll_{A,\epsilon,C_0}(\ln t)^{-A}.
$$

## What it says

The smooth bound allows arbitrary interval restrictions by
rescaling the amplitude bound. The stronger cancellation on
the logarithm comes from a multiplicative relation on the
actual integer orbit. The discrepancy estimate applies in
particular to $b_n=T^n m$ for any fixed escaping $m$.

## What it does not give

Almost-everywhere discrepancy for a prescribed sequence gives
no estimate at that orbit's own correction. The assertion about
three supports uses logarithms. The smooth bound alone does
not provide the needed triple integrability. Uniformity after
conditioning on a visit fails. By the last argument of
[[theory/models_computation/tao_power_rate/L15452_local_mass_of_first_visit_marks/_proof|L15452]], a moving target with positive mass
can have all marks within $2^{-2j}$ of one. At frequency
$2^j$ the conditional Fourier modulus tends to one. Two such
conditional measures have sum in an interval of length
$O(2^{-2j})$, so Hölder precludes a uniform $L^p$ bound for
any $p>1$.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14158_first_visit_at_an_exact_time/_index|L14158]]
gives the singular law and its dimension. The paper's strict
offset interval estimates control masses at a given resolution.
[[theory/models_computation/tao_power_rate/L15106_neighborhoods_of_first_visit_marks/_index|L15106]]
compares length to limiting mass. Here the oscillatory
estimates give pointwise decay and control the convolution
and discrepancy. Keeping the individual head mass in the
Fourier bound gives the stated range of $p$.

**The search behind "new".** On 2026-12-26 the ledger, theory,
research, and library were searched for Fourier laws of marks
and first visits, logarithmic corrections, Rajchman measures,
twisted cancellation, terminal measures, and sampled phases.
The paper's first-visit and window estimates were also compared.
No literature priority is claimed.

## Standing

Proved at tier 0 with the stated inputs, recorded by Plasma AI.
The smooth estimates and applications come from Astra working
notes on terminal corrections and an Astra reader's refinement
keeping the head mass. The logarithmic sum, strict law, and
support argument come from separate Astra notes on renewal.
An independent Astra reader checked these arguments, including
the refinement. This reader was independent of the source
writers and the Astra card author. The card author derived
the profile estimates, the single-head Fourier bounds, the
convolution and discrepancy proof, the sparse exception sum,
and the logarithmic consequences. The named paper estimates
and earlier claims below were read as inputs without deriving
their proofs. No verification record is filed.

**Dependency roles.**
[[theory/g2_divergence/L14150_occupation_of_distinct_orbit_segments/_index|L14150]]
gives the elementary reciprocal bound on distinct paths.
[[theory/models_computation/tao_power_rate/L14130_first_hits_and_masses_of_tilted_minima/_index|L14130]]
and the landing estimates give head masses and tails.
[[theory/models_computation/tao_power_rate/L14158_first_visit_at_an_exact_time/_index|L14158]]
supplies the first-visit law and the strict cut used
in its proof.
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897]]
removes congruences while retaining the site and odd count.
[[theory/models_computation/tao_power_rate/L14552_synchronized_classes_in_growing_windows/_index|L14552]]
gives the window estimate in its proof (7).
[[theory/models_computation/tao_power_rate/L15452_local_mass_of_first_visit_marks/_index|L15452]] supplies the stopped laws, the head
count, and the single-head cell bounds for Fourier energy in
its proof (25).

The pair restart in `paper/parts/p02_two_starts/pair_law.tex`
uses T1(b) and T2 through `tracks_restart`.

We retain the inputs of L15452 for that use, the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|Subspace Theorem in Corvaja and Zannier, p. 741]]
for the joint progression comparison and the
[[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|form in Evertse and Ferretti (1.1)]]
for separation. These are fixed independent systems
of rational forms in fixed dimension at least two at
$\infty,2,3$ with fixed positive saving. The library checked
the printed statements and takes the theorem without proof.
The sparse exception sum uses only the residue input among
these earlier estimates.

## How to verify

Read the [[theory/models_computation/tao_power_rate/L15460_fourier_decay_of_first_visit_marks/_proof|profile argument]], the
[[theory/models_computation/tao_power_rate/L15460_fourier_decay_of_first_visit_marks/sums|two applications]], and the
[[theory/models_computation/tao_power_rate/L15460_fourier_decay_of_first_visit_marks/logarithms|logarithmic cancellation argument]].
In the window bound count suffix labels on representatives
after discarding the requirement of later survival. In the
logarithmic sum keep exceptional starts inside the replacement
sum. Run the [[theory/models_computation/tao_power_rate/L15460_fourier_decay_of_first_visit_marks/evidence/_index|finite checks]].

## Roadmap

The laws concern freely sampled starts. To apply the discrepancy
bound at a prescribed phase of the same orbit one would need
control of that particular phase beyond the measure estimates.
