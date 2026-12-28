---
name: theory/models_computation/tao_power_rate/L15387_uniformity_in_prime_lists
desc: |
  In a prescribed class the odd modulus may combine powers on
  a list with a small power of the sample size in arbitrary
  factors. For strict arrivals and each fixed comparison error,
  O(P) intervals in the log of the bit length cover
  all exceptions for that list. Their locations are unknown.
tags: []
sources: []
id: L15387
statement: |
  On positive integers use T(2x)=x, T(2x+1)=3x+2, J_h the
  number of odd departures through h steps, Z_h=(J_h,T^h).
  Use binary log, natural ln, nu=1-(log 3)/2, w(U)=floor(ln log U)
  for U>1. Take q positive odd. In (a),(c) fix the stated data.
  There are delta,C>0 such that for every finite list of r
  integers Q_i>1 prime to six, P=3+r, at most C P
  positive integer values of w are exceptional for that list.
  Write q=3^u q_0 prod_i Q_i^k_i with u,k_i nonnegative
  integers, q_0 positive odd. Prime supports may overlap.
  Exceptions are common to all remaining choices.
  For (a),(b) fix 0<beta<1, eta>0, 0<xi<1-beta, a positive integer
  b, and f(N)>=0 with f(N)=o(N). Compare uniform x in X consecutive
  integers with x uniform in any one class modulo q there.
  Take N=log X, ell>=0 integral, ell+log q<=beta N, and b
  integral affine forms Y_i=s_i x+a_i positive throughout,
  s_i>=1, log s_i<=f(N).
  (a) Fix e>0. If q_0<=X^delta and w(X)>=1 is not exceptional,
  at any integer p>=(ell+log q)/nu+eta N the two joint laws
  have total variation distance at most e for x mod 2^ell,
  all Z_p(Y_i), and first visit dates and odd counts for each
  site of a prescribed set of at most X^xi positive integers
  per form, including date zero and absence.
  (b) Without any support restriction or exceptions, uniformly
  at integer 0<=p<=(ell+log q)/nu-eta N, the distance for
  x mod 2^ell and one T^p(Y_i) is 1-1/q+o(1) as X grows.
  (c) Separately fix 0<alpha,epsilon<1, u_1<u_2 real and K>=0.
  There is c_0>0 independent of the list. Take positive integer
  y prime to three, real X>y, R=X/y, m=2^j q<=R^(1-epsilon),
  j>=0 integral, q_0<=R^delta, any a mod m with
  abs(2J_j(a)-j)<=K sqrt(log R) using a positive representative.
  If w(R)>=1 is not exceptional, at least c_0 R/m integers
  x=a mod m in (alpha X,X] first visit y at H with
  u_1<(H-(log R)/nu)/sqrt(log R)<u_2 and
  T^i x>2^((H-i)/16)y for every integer 0<=i<H.
  [map: positive shortcut T]
status: proved
tier: 0
depends_on: [L13744, L13794, L14125, L14134, L15365]
created: 2026-12-26T10:15:44Z
updated: 2026-12-26T10:15:44Z
---

# theory/models_computation/tao_power_rate/L15387_uniformity_in_prime_lists

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15387_uniformity_in_prime_lists/_proof|_proof]]: Match a single polynomial at the primes of all generators.
The logarithmic losses sum over the generators even when
their prime supports overlap. Apply the scale count to two
sparse observation arguments at fixed accuracy.

[[theory/models_computation/tao_power_rate/L15387_uniformity_in_prime_lists/evidence/_index|evidence/]]: Test three cutoff arguments, two derivative quotients, a local
length, generator changes and overlaps, low bits and arrivals.

***

**One exceptional set of sizes serves every choice of powers
on a given list of primes or composite integers. The bound
depends on the length of the list, even when the entries
have many prime factors in common.**

## Statement

Write $T(2x)=x$, $T(2x+1)=3x+2$ on positive inputs. Let
$J_h(y)$ count odd sites among $y,\ldots,T^{h-1}y$, and put
$Z_h(y)=(J_h(y),T^h y)$. All logs are binary except $\ln$.
Use
$$
 \nu=1-(\log 3)/2,\qquad w(U)=\lfloor\ln\log U\rfloor
 \quad(U>1).
$$

Fix the parameters of (a) or (c) below. There are constants
$\delta,C>0$ depending only on those parameters. For each
finite list $Q_1,\ldots,Q_r$ of integers $>1$ prime to six
put $P=3+r$. There is a set of at most $CP$
exceptional positive integer indices for that list. Use
positive odd moduli of the form
$$
 q=3^u q_0\prod_{h=1}^r Q_h^{k_h},\qquad
 u,k_h\in\mathbb Z_{\ge0},\qquad q_0\le U^\delta.          \tag{1}
$$
Here $q_0$ is any positive odd integer. Prime factors,
including those of $q_0$, may be shared. At every size with
$w(U)\ge1$ outside the exceptional set the conclusion holds
simultaneously for every such factorization satisfying the
stated size conditions and all the other varying data.

### Comparing an interval and a class

For (a) and (b) fix $0<\beta<1$, $\eta>0$, $0<\xi<1-\beta$,
a positive integer $b$, and $f(N)\ge0$ with $f(N)=o(N)$.
Sample $x$ uniformly from $X$ consecutive integers, or
uniformly from any one class modulo $q$ in that interval.
Put $U=X$, $N=\log X$ and take $\ell\ge0$ integral with
$\ell+\log q\le\beta N$. Use any $b$ integral affine forms
$$
 Y_i(x)=s_i x+a_i>0
$$
throughout the interval, with $s_i\ge1$ and $\log s_i\le f(N)$.
Distance means total variation, the supremum over events.

**(a) Above the threshold.** Also fix $e>0$. Under (1) and
the exception convention, for every integer
$$
                p\ge(\ell+\log q)/\nu+\eta N
$$
the two joint laws differ by at most $e$ for all of the
following observations together.

* Retain $x\bmod 2^\ell$ and each $Z_p(Y_i)$.
* For each $i$ prescribe any set of at most $X^\xi$ positive
  sites. For each such site keep its first visit date $h\ge0$
  from $Y_i$ and $J_h(Y_i)$, with a symbol for no visit.

**(b) Below the threshold.** Allow *every* positive odd $q$
satisfying $\ell+\log q\le\beta N$. Uniformly at integer
$$
              0\le p\le(\ell+\log q)/\nu-\eta N
$$
the distance for $x\bmod 2^\ell$ and any one $T^p(Y_i)$ is
$1-1/q+o(1)$ as $X\to\infty$, with no exceptional indices.

### Strict first visits

**(c)** Fix $0<\alpha,\epsilon<1$, real $u_1<u_2$ and
$K\ge0$. Take a positive integer $y$ prime to three and
real $X>y$. Use $U=R=X/y$, (1) and the exception convention.
Take any class $a\bmod m$ with
$$
 m=2^j q\le R^{1-\epsilon},\quad j\in\mathbb Z_{\ge0},
 \qquad |2J_j(a)-j|\le K\sqrt{\log R}.
$$
The count uses any positive representative. There is a
$c_0>0$ depending only on the fixed parameters such that at
least $c_0R/m$ integers $x\equiv a\bmod m$ in $(\alpha X,X]$
first visit $y$ at a date $H$ with
$$
 \begin{gathered}
 u_1<\frac{H-(\log R)/\nu}{\sqrt{\log R}}<u_2,\\
 T^i x>2^{(H-i)/16}y\qquad(0\le i<H).
 \end{gathered}
$$

## What it says

For each fixed list (c) eventually works at every size.
The unrestricted factor can be a fixed positive power of $R$,
even when the full modulus approaches the allowed bound.
For (a) the power depends on the desired error. The distance
tends to zero at every growing size if
$$
 \lim_{B\to\infty}\limsup_{X\to\infty}
 \sup_{q\ {\rm allowed}}
 \frac{\sum_{p>B}v_p(q)\log p}{\log X}=0                 \tag{2}
$$
with $p$ ranging over primes. Indeed first fix $e$, then
take the list of primes from five through a sufficiently
large $B$. All exceptions for this list eventually pass.

For example, enumerate the primes above three as $p_i$,
$i\ge1$, and take $0<c<\beta$. For
$$
 q=\prod_{i\ge1}p_i^{\lfloor c2^{-i}N/\log p_i\rfloor}
$$
the tail after $k$ has log at most $c2^{-k}N$. Yet every
fixed finite set of primes misses a prime carrying a
positive limiting fraction of $N$.

A list can also vary from one range $L\le w(U)<2L$ to
another. If $P=o(L)$, at most $o(L)$ indices in
that range need be discarded. For (c) the same $\delta$
works throughout. For (a) with $q_0\le X^{o(1)}$ uniformly,
the errors can tend to zero off $o(L)$ indices. Indeed for
each $k$ take a threshold beyond which (1) holds for
$e=1/k$ and the bad count is at most $L/k$. Use increasing
thresholds and that tolerance up to the next threshold.
One may also cover a range by several lists and sum their
individual costs.

## What it does not give

The count gives no location for the last exceptional index.
The arithmetic bound used in the proof fails if a single
composite generator can change freely at each scale. That
obstruction concerns the arithmetic estimate. By itself it
does not disprove an orbit comparison.

No positive lower bound on $\delta$ uniform in $e$ follows
in (a). The two comparisons concern distributions, and (c)
only gives a lower bound on the number reaching a given
target. None requires convergence of every trajectory.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14125_joint_progression_comparison_for_translated_inputs/_index|L14125 compares translated inputs]]
and
[[theory/models_computation/tao_power_rate/L14134_first_visits_in_growing_residue_classes/_index|L14134 gives strict first visits]]
for a prescribed class on fixed odd primes. Both use the
rational Subspace Theorem. The subpower cofactor already
fits the loss per frequency in
`paper/parts/p07_machinery/separation_lemmas.tex`, in the
discussion of starting classes and `separation_lemmas_uniform`.

[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897 gives inverse log powers]]
for a single input with a small product of slope and modulus.
[[theory/models_computation/tao_power_rate/L14139_marks_in_a_redrawn_residue_class/_index|L14139 redraws in a sampled class]].
The small-modulus alternative in
`paper/parts/p01_one_random_start/landing_law_and_densities.tex`
bounds the whole modulus. Here the small power limits only
$q_0$. The list can carry the rest of the allowed log size.

The count uses separate losses for the different generators,
with one common polynomial for all their prime divisors.
Positive association gives enough basis products that meet
all the additional constraints at once. A single local length
bound with a factorial then keeps the cost per selected index
bounded independently of the number of generators.
Compare
[[../library/evertse_ferretti_2013_quantitative_subspace/theorem_3_3|Evertse and Ferretti's Theorem 3.3]]
on intervals for a fixed system and
[[../library/stephan_2026_exponent_half_complexity/theorem_2_1|Stephan's Theorem 2.1]]
on a family of weights with a common majorant. The latter
bound has an exponential factor in the number of places.

**The search behind "new".** On 2026-12-26 the local search
covered the ledger, nearby theory and research, paper sections
on separation, arrival and progression estimates, library
statements on separation and sampling, and supplied working
texts on analytic estimates and prime sampling. The search
covered prime supports, subpower factors, sparse observations
and common exceptional intervals. I found no corresponding
list count or mixed strict supply range in these materials.
No separate literature search was made.

## Standing

Proved at tier 0, recorded by Plasma AI. The underlying
three-place argument comes from a supplied working text.
An anonymous reader reported checks of that argument. The
reader's model and independence are unestablished. The card
author derived the bound uniform in the prime set and both
transfers. One separate Astra reader checked the changes to
the arithmetic argument and both transfers, including the
unrestricted lower comparison in (b). A second Astra reader
checked those changes and proposed grouping primes by
composite generators. The card author extended this grouping
to overlapping supports. The second reader checked the common
filtration and the sum over actual primes. Separate Astra
readers derived the positive association and local length
refinements. Three further readers checked the linear bound,
including the cutoff rounding and the dimension argument.
These checks use the underlying elimination and comparison
arguments. No formal proof or independent verification
record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L15365_simultaneous_sparse_scales/_index|L15365 supplies the arithmetic proof structure]],
including elimination, the quotient inequality and matching
at bounded height.
[[theory/models_computation/tao_power_rate/L13794_progression_forgetting_time/_index|L13794 supplies the sparse observation argument]],
and
[[theory/models_computation/tao_power_rate/L13744_one_edge_component_mass_and_pair_fusion_equivalence/_index|L13744(b1) supplies the pair estimates]].
The proof uses the remaining joint comparison steps in L14125
and the prefix and time selection in L14134 with the paper's
guarded predecessor counts. We replace their uses of the
rational Subspace Theorem. The interval theorems are
comparisons. The delay application below is a consequence.

## How to verify

Read [[theory/models_computation/tao_power_rate/L15387_uniformity_in_prime_lists/_proof|the proof of the scale count and both transfers]].
The [[theory/models_computation/tao_power_rate/L15387_uniformity_in_prime_lists/evidence/_index|finite checks]]
test changing lists, the common cutoff, the factorial bound
on a finite example, frequency losses, retained bits and
strict arrival examples. They do not test
the eventual bounds. From the repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15387_uniformity_in_prime_lists/evidence/main.py
```

## Roadmap

Part (c) extends the supply used in
[[theory/models_computation/tao_power_rate/L15017_delay_and_height_on_a_progression/_index|L15017(i) on delay and height]]
to a fixed positive power in arbitrary additional factors
for each fixed delay parameter. See Section 6 of the proof.
The exponent there may shrink as the delay increases.
For (a) a limitation is the loss on arbitrary primes as the
allowed error tends to zero. The arithmetic bound of
Section 8 has sharp order in the length of the list by the
example in Section 1.4. That example concerns frequency
separation alone.
