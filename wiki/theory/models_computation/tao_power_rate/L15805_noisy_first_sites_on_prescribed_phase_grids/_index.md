---
name: theory/models_computation/tao_power_rate/L15805_noisy_first_sites_on_prescribed_phase_grids
desc: |
  Choose odd moduli for prescribed grids of phases.
  A delayed, noisy report of the first site separates
  ordinary starts from any mixture of residue classes
  near a single grid, with a quantitative overlap bound.
tags: []
sources: []
id: L15805
statement: |
  Use T(2x)=x,T(2x+1)=3x+2 on positive integers and
  binary log. As integers N grow prescribe a_N>=0,
  a_N=o(N). Put M=ceil(N^(11/20)+100(1+a_N)), U=N/M,
  L_*=M U^(3/4). Prescribe P>=1 phases phi_j modulo
  one, P=o(ln U), and positive integers
  B_j<=2^(M U^(1/4)/1000), all allowed to vary with N.
  Using only these data, choose sets Q_N of at least
  2^(N-O(L_*)) odd integers in [2^N,2^(N+1)) for all
  sufficiently large N. For each fixed 0<=a<b and delta>0
  the following bounds hold as N grows, uniformly over
  Q in Q_N, integers Y>=Q^delta, real X>0 satisfying
  abs(log(X/(QY)))<=a_N and all allowed choices below.
  Compare uniform integers in (aX,bX] with a mixture
  of uniform residue class samples there modulo Q.
  Class c qualifies for j if c/Q is within circular
  distance 2^(-L_*) of some phi_j+i/B_j for integer i.
  Let y be the first site in [1,Y], allowing date zero.
  Given a common known integer delay 0<=v<=a_N report
  T^v y with arbitrary real error of magnitude <=2^(a_N),
  possibly depending on the path and differing between laws.
  Keep absence distinct.
  For each j one test of this report works for all
  mixtures on classes qualifying for j. It rejects
  absence and depends only on the prescribed data, N,
  Q, j, Y, and v. Both ordinary acceptance and mixture
  rejection are O_(a,b,delta)(E), E=exp(-k ln U/P) for
  an absolute k>0. At zero delay it accepts O(Y E)
  integers in [1,Y]. The overlap 1-d_TV is thus
  O_(a,b,delta)(E) per grid. For mixtures on the union of
  grids it is O_(a,b,delta)(min(1,P E)). This last bound
  need not vanish for all P=o(ln U). It is
  O_(a,b,delta)(sqrt(E)) if P=o(ln U/ln ln U).
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L15803, L13744, L13804, L13814]
created: 2026-12-27T00:28:47Z
updated: 2026-12-27T00:35:41Z
---

# theory/models_computation/tao_power_rate/L15805_noisy_first_sites_on_prescribed_phase_grids

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15805_noisy_first_sites_on_prescribed_phase_grids/_proof|_proof]]: Choose nested intervals for the moduli and read words
from the reported height. Bound a weighted count at a
specified final number of odd steps, then transfer the
test to every class on one grid.

[[theory/models_computation/tao_power_rate/L15805_noisy_first_sites_on_prescribed_phase_grids/evidence/_index|evidence/]]: Check the count transitions, column moments, delay
bands and recovery of a word from a noisy report.

***

**At selected odd moduli a delayed, noisy report of the
first site distinguishes ordinary starts from mixtures
of residue classes near a prescribed grid of phases.**

## Statement

Use $T(2x)=x$, $T(2x+1)=3x+2$ on positive integers.
Write $\log$ for the binary logarithm and $\|z\|$ for
distance to the nearest integer. As integers $N$ grow,
prescribe $a_N\ge0$ with $a_N=o(N)$. Put
$$
 M=\lceil N^{11/20}+100(1+a_N)\rceil,\quad U=N/M,\quad
 L_*=M U^{3/4}.
$$
Thus $U\to\infty$. Prescribe $P\ge1$ real phases
$\phi_1,\ldots,\phi_P$ modulo one, $P=o(\ln U)$,
and positive integers $B_j\le 2^{M U^{1/4}/1000}$.
All these data may vary with $N$.

Using only these prescribed data, one can choose sets
$\mathcal Q_N$ of at least $2^{N-O(L_*)}$ odd integers
in $[2^N,2^{N+1})$ for all sufficiently large $N$.
For each fixed $0\le a<b$ and $\delta>0$ the estimates
below hold as $N\to\infty$, uniformly over
$Q\in\mathcal Q_N$ and all the indicated choices.
For $1\le j\le P$ use the classes
$$
 \mathcal C_j=\left\{c\bmod Q:
       \min_{0\le i<B_j,\ i\in\mathbb Z}
       \|c/Q-\phi_j-i/B_j\|\le 2^{-L_*}\right\}.
$$
Use any integer $Y\ge Q^\delta$ and real $X>0$ with
$$
                  |\log(X/(QY))|\le a_N.
$$
The ordinary sample is uniform on the integers in
$(aX,bX]$. The other sample draws a class from an
arbitrary probability distribution, then draws uniformly
among those integers in the chosen class modulo $Q$.
Each class has starts for large $N$ since
$X/Q\ge Q^\delta 2^{-a_N}\to\infty$.

Observe the first site $y$ of entry into $[1,Y]$,
allowing date zero. For a known common integer delay
$0\le v\le a_N$, the report is $T^v y+e$ with arbitrary
real error $|e|\le 2^{a_N}$. The error may depend on
the path and differ between laws. Report a separate
absence symbol for no entry.

There is an absolute $\kappa>0$ such that, writing
$E=\exp(-\kappa\ln U/P)$, for each $j$ one test of
the report satisfies
$$
 \Pr_{\rm ordinary}(\text{accept})+
 \sup_{\text{mixtures on }\mathcal C_j}
       \Pr_{\rm mixture}(\text{reject})
                  \ll_{a,b,\delta} E .                         \tag{1}
$$
It rejects absence and depends only on the prescribed
data, $N,Q,j,Y$, and $v$. The bounds are uniform over
the allowed sizes, indices, delays, and errors. At
$v=0$ the test accepts $O(Y E)$ integers in $[1,Y]$.

The overlap $1-d_{\rm TV}$ of the two report laws
therefore satisfies the same bound. Taking the union
of the tests gives $O_{a,b,\delta}(\min(1,P E))$ for
mixtures on $\bigcup_j\mathcal C_j$. This bound need
not vanish throughout $P=o(\ln U)$. It is
$O_{a,b,\delta}(\sqrt E)$ if $P=o(\ln U/\ln\ln U)$.
There is no factor for the size of any one grid. For
bounded $P$ the overlap even for the union decays at
least as a power of $U$.

## What it says

Each grid point covers $Q^{1-o(1)}$ consecutive classes
on the circle. For example take $a_N=\log N$, one
phase zero, and $B_1=1$. The same moduli work for
$X=Q^{1/\beta}$, $Y=\lfloor X^{1-\beta}\rfloor$ at
every fixed $0<\beta<1$. The log ratio tends to zero
and one can take $\delta=(1-\beta)/(2\beta)$. The
overlap is bounded by a negative power of $\log Q$,
even allowing $\lfloor\log N\rfloor$ steps of delay
and error of magnitude $N$. Every class with least
absolute representative of size $2^{o(N)}$ is included.

## What it does not give

The modulus is chosen after the margin and the phases.
Its prime support is unrestricted. The delay is known.
No claim is made for arbitrary mixtures of all classes.
At $X=QY$ in $(0,X]$ the equal mixture of all $Q$
class laws with exact reports is exactly the ordinary
law. The result gives no conclusion for a specified orbit.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L15803_first_sites_on_selected_odd_progressions/_index|L15803]] proves separation with vanishing overlap for small
representatives when $X/(QY)$ is bounded above and away
from zero. Its common set of first sites already separates
mixtures of those classes. Here an exponential moment at
the required odd count gives a rate. One test works for
every center on a prescribed grid with a moving ratio,
delay and error after entry.

The comparison covered the first-site and progression
claims in the register and the proofs on affine merger
and strict arrivals. Under the finite-place rational
Subspace Theorem, [[theory/models_computation/tao_power_rate/L14125_joint_progression_comparison_for_translated_inputs/_index|L14125]] compares samples with fixed
prime support below the critical target exponent.
[[theory/models_computation/tao_power_rate/L15387_uniformity_in_prime_lists/_index|L15387]] treats strict margins with controlled arithmetic
exceptions. Neither comparison yields (1) or is needed
in its proof.

## Standing

Proved at tier 0. No independent verification is filed.

The authors used GPT-6.3 Astra in joint work on the statement
and proof. A separate reader using the same model examined the
simultaneous phase construction, count weights, delay bands and
mixture estimates independently of the writers and the card
author. The card author derived the argument in full, including
the revisions. No step rests solely on a reading report.

**Dependency roles.** Section 1 of the proof of [[theory/models_computation/tao_power_rate/L15803_first_sites_on_selected_odd_progressions/_index|L15803]]
supplies a uniform positive variance, and Section 3
gives the rotation count. Parts (1) and (2) of [[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814]]
bound ordinary strict arrivals. Section 2 of the proof
of [[theory/models_computation/tao_power_rate/L13804_simultaneous_first_visits/_index|L13804]] bounds the expected number of affine
expressions still distinct. [[theory/models_computation/tao_power_rate/L13744_one_edge_component_mass_and_pair_fusion_equivalence/_index|L13744]](b1) controls
the count error from an integral shift.

## How to verify

Read the [proof](_proof.md). Check the choice between
two lengths for a prescribed phase, the two rounding
bounds, and the column sum at the last count. From
the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15805_noisy_first_sites_on_prescribed_phase_grids/evidence/main.py
```

The [evidence page](evidence/_index.md) describes the
exact finite checks. These include actual first sites,
all errors in a synthetic delay example, and a class
outside the grid for which the word changes. The
asymptotic probability bounds use the proof.

## Roadmap

No mathematical obligation remains for this statement.
