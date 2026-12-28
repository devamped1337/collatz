---
name: theory/models_computation/tao_power_rate/L15369_prescribed_sparse_moduli
desc: |
  Prescribe the modulus 2^D b-1 and vary only the intercept
  in a short list. For almost all these classes the visit law
  approaches the ordinary law even jointly with the exact
  count and endpoint of the reflected prefix.
tags: []
sources:
  - "P. Corvaja and U. Zannier, On the length of the continued fraction for values of quotients of power sums (2005), p. 741, finite-place rational Subspace Theorem"
  - "J.-H. Evertse and R. G. Ferretti, A further improvement of the Quantitative Subspace Theorem (2013), (1.1)"
id: L15369
statement: |
  Assume the finite-place rational Subspace Theorem. On positive
  integers use T(2x)=S(2x)=x, T(2x+1)=3x+2, S(2x+1)=3x+1.
  For fixed finite F of positive integers, G_F records the first
  T-visit site in F including date zero, or the meeting component
  on a miss, with meetings at arbitrary dates. Let mu_F be its
  limiting law for uniform positive integers through Y as Y grows.
  With binary logs and gamma=1-(log 3)/2, take integers n tending
  to infinity, B>=1, B<=b<2B prescribed, V=2^n, R=BV, L=log R,
  integer D>=1 with D=O(L) and (gamma D-n)/sqrt(n) tending
  to positive infinity. Put q=2^D b-1, X=2qV. Draw c uniformly
  among integers 0<=c<R/8. At fixed c sample all V integers
  x=qv+2^D c in [X/2,X) uniformly. Put Z=(j_v,S^D v) where
  j_v counts odd inputs in the first D steps of S from v.
  The total variation distance between the sample law of
  (Z,G_F(x)) and the sample marginal of Z times mu_F tends
  to zero in mean square over c. So does the sample fraction
  visiting [1,2^r] by (log X+s)/gamma for 0<=r<=L/4, s>=0
  and (gamma D-n-s-16 gamma r)/sqrt(L) tending to positive
  infinity. Both conclusions also hold with c=a mod M, M odd,
  log M=o(L), and optionally with gcd(c,q)=1 as well if
  gcd(a,gcd(M,q))=1. The coprimality leaves asymptotically
  R/(8M) times the product of (1-1/p) over primes dividing q
  but not M, counting distinct residues of x mod q.
  [map: positive shortcut T]
status: proved
tier: 0
depends_on: [L13744, L14125, L14130, L14165, L15360]
created: 2026-12-26T09:39:16Z
updated: 2026-12-26T09:39:16Z
---

# theory/models_computation/tao_power_rate/L15369_prescribed_sparse_moduli

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15369_prescribed_sparse_moduli/_proof|_proof]]: Cut the reflected path at the first maximum of its tilted
multiplier. Lift the reverse word to a strict positive arrival.
Compare two distant indices in each group of equal counts.

[[theory/models_computation/tao_power_rate/L15369_prescribed_sparse_moduli/evidence/_index|evidence/]]: Compare signed cuts with complete strict inverse rows and check
conditional pair weights at prescribed multipliers.

***

**For each prescribed multiplier, almost all intercepts in
the construction give the ordinary visit law. The sample can
retain the exact odd count and reflected site at date $D$.**

## Statement

Assume the finite-place rational Subspace Theorem. For positive
integers use the shortcut $T$ and its reflection $S$ given by
$$
 T(2x)=S(2x)=x,\qquad
 T(2x+1)=3x+2,\quad S(2x+1)=3x+1 .
$$
Let $J_i^-(v)$ count odd departures in the first $i$ steps
of $S$ from $v$. Write $\theta=\log 3$, $\gamma=1-\theta/2$
with binary logarithms.

**Label and limit.** Fix a finite set $F$ of positive integers,
possibly empty. Let $G_F(x)$ record the first site in $F$
visited under $T$, including date zero. On a miss it records
the component as a separate kind of label. Two paths are in
one component if they meet at possibly different dates.

Let $\varpi_F$ be the ordinary first-site law with a single
miss symbol, and $\varpi$ the law of the site at the earliest
minimum of $2^{i/16}T^i x$. Both are limits for uniform positive
starts through $Y$ as $Y\to\infty$. The ordinary completed law is
$$
 \begin{aligned}
 \mu_F(a)&=\varpi_F(a) &&(a\in F),\\
 \mu_F(C)&=\varpi(C)-\sum_{a\in F\cap C}\varpi_F(a)
 &&(C\text{ a component}).
 \end{aligned}
$$
Indeed every component is invariant, and a first hit fixes
the component. These facts and the laws of
[[theory/models_computation/tao_power_rate/L14130_first_hits_and_masses_of_tilted_minima/_index|L14130]]
give the formula and convergence in total variation. The label
also determines every eventual visit indicator in $F$.

**Prescription.** As integers $n\to\infty$ choose positive
integers $B,b,D$ with $B\le b<2B$. Put
$$
 \begin{aligned}
 V&=2^n,\quad R=BV,\quad L=\log R,\\
 q&=2^D b-1,\quad X=2qV .
 \end{aligned}
$$
Require $D=O(L)$ and $(\gamma D-n)/\sqrt n\to+\infty$.
Draw only $c$, uniformly among integers $0\le c<R/8$.
At fixed $c$ take the uniform sample of all $V$ integers
$$
 x=qv+2^D c,\qquad X/2\le x<X .
$$
Use this representation of $v$ before reducing the intercept.
Write $\mathcal L_c$ for sample law and set
$$
 j_v=J_D^-(v),\qquad y_v=S^D v,\qquad Z=(j_v,y_v).
$$

**Concentration.** In total variation, measured by the supremum
over events,
$$
 \mathbb E_c\,
 d_{\rm TV}\big(\mathcal L_c(Z,G_F(x)),
                 \mathcal L_c(Z)\otimes\mu_F\big)^2=o(1).
$$
In addition, let $E_c$ be the sample fraction reaching some site
at most $2^r$ under $T$ by time $(\log X+s)/\gamma$. Then
$\mathbb E_c E_c^2=o(1)$ if $0\le r\le L/4$, $s\ge0$ and
$$
 \frac{\gamma D-n-s-16\gamma r}{\sqrt L}\to+\infty .
$$

Both conclusions hold uniformly for prescribed multipliers
in the given range, with given growth bounds and diverging
lower margins. One may restrict $c$ to any one class
$a\bmod M$ with $M$ odd and $\log M=o(L)$. If
$\gcd(a,\gcd(M,q))=1$ one may also require $\gcd(c,q)=1$.
With both restrictions the number of distinct residues of $x$
is asymptotic to
$$
 \frac{R}{8M}\prod_{p\mid q,\ p\nmid M}(1-1/p)
$$
over primes $p$. For $M=1$ this is $R\varphi(q)/(8q)$.
These classes are reduced in the sense of L15360 when
$3\nmid q$.

## What it says

Take either prescribed family in
[[theory/models_computation/tao_power_rate/L15360_timed_arrivals_at_sparse_moduli/_index|L15360(c),(d)]]
with $q=2^p-1$ and $p$ an odd prime tending to infinity.
The timing hypotheses follow from the margins there, and
only $o(R)$ intercepts fail reduction. Thus for each fixed
finite list one can discard $o(R)$ classes so the early
fraction tends uniformly to zero and the visit probabilities
converge uniformly to their ordinary values. The same holds
within each class of $c$ modulo a fixed integer by its
positive proportion.

For example, take $B=b=1$, $D=p$ and
$$
 n=\lfloor\gamma p-p^{3/4}\rfloor,\qquad r=s=p^{3/4}/16 .
$$
The timing margin before division is at least
$(15/16-\gamma)p^{3/4}$. Each prime factor of $q$ exceeds
$p$ by the order of two, so the product for $M=1$ tends to
one since there are at most $p/\log p$ such factors. Thus the
same conclusion holds along this sequence with
$\log q/\log X\to1/(1+\gamma)$ from above.

## What it does not give

No assertion is made for every single intercept or every
value of $Z$. Its empirical marginal can vary with the sample.
There is no assumption on eventual behavior under $S$ and no
evaluation of the density of visitors to one.

## What was on file and what is new

L15360 gives the averaged law in its prescribed examples.
[[theory/models_computation/tao_power_rate/L14139_marks_in_a_redrawn_residue_class/_index|L14139]]
weights all classes by population. Here the chosen classes have
vanishing proportion among all classes. We estimate the average
of the squared distances within that list and keep $Z$.
For related reverse words see
[[theory/models_computation/tao_power_rate/L15323_maximal_visit_sums_for_every_offset/_index|L15323]]
on record cells at a smaller tilt and
[[theory/models_computation/tao_power_rate/L15327_strict_first_visits_for_every_offset/_index|L15327]]
on lifting words. The cut here uses the ideal multiplier and
a large positive target to control intervals within each group.

**The search behind "new".** The search covered the ledger,
theory, research and library Markdown for Mersenne moduli,
odd progressions, signed counts, macroscopic translates and
strict arrivals. It included the paper's strict rows and
translate results. There was no separate literature search.

## Standing

Proved at tier 0, recorded by Plasma AI. The supplied working
text and an anonymous reader's report treat the prescribed
Mersenne construction and a first moment. Independence of that
report is unestablished. The card author derived the signed
cut, short interval estimate, grouped comparison and marked
law. A separate Astra reader derived the global cut and the
comparison for an odd subpower step and checked the proof.
Another derived the rounding argument in §2 for nearby counts.
These are paper arguments at the inputs' recorded standing.
No formal proof or independent verification record is filed.

**Dependency roles.** L14130 gives the label law. L15360 gives
the lift and the ordinary Gaussian estimate for early entry.
[[theory/models_computation/tao_power_rate/L13744_one_edge_component_mass_and_pair_fusion_equivalence/_index|L13744(b1)]]
controls meetings after a short shift.
[[theory/models_computation/tao_power_rate/L14125_joint_progression_comparison_for_translated_inputs/_index|L14125]]
removes the ternary progression, and
[[theory/models_computation/tao_power_rate/L14165_three_macroscopic_translates/_index|L14165]]
gives the separated pair law by projection. They use the
finite-place rational Subspace Theorem in
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|Corvaja and Zannier, p. 741]]
and [[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|Evertse and Ferretti (1.1)]],
respectively, in fixed dimension with fixed forms over
$\mathbb Q$ at $\infty,2,3$. Only the label conclusion uses
the separated pair law. The library checked the statements and
imports the theorem. Uniform bounds on
strict arrivals, offsets and row convolutions are used from
`paper/parts/p04_backward_tree/first_arrivals_uniform.tex`.

## How to verify

Read the [[theory/models_computation/tao_power_rate/L15369_prescribed_sparse_moduli/_proof|concentration proof]].
Check the sign of the offset in each reverse path, the use of
uniform estimates at moving targets, and the order of the
limits in the interval estimate. Run the
[[theory/models_computation/tao_power_rate/L15369_prescribed_sparse_moduli/evidence/_index|finite checks]]
from the repository root.

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15369_prescribed_sparse_moduli/evidence/main.py
```

## Roadmap

The argument needs room after the central time to retain the
reflected endpoint. It leaves open the visit law on individual
classes and the timed lower bound at $q\le X^{1/(1+\gamma)}$.
