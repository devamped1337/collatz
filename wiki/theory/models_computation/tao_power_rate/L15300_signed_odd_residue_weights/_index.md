---
name: theory/models_computation/tao_power_rate/L15300_signed_odd_residue_weights
desc: |
  In any invariant set of odd starts missing one, the excess of
  residue 2 over residue 0 modulo three is between 1.6% and 4.3%
  of the total weight at power 8/7. At date zero more than 1.6%
  lies on directed disagreements. No miss is excluded.
tags: []
sources: []
id: L15300
statement: |
  On positive odd x take Sx=(3x+1)/2^g(x), g(x)=v_2(3x+1),
  s=8/7, sigma(x)=(x mod 3)-1, H_n=sum_(0<=i<n) g(S^i x),
  C_n=2^H_n S^n x/3^n and w_n=C_n^(-s). For nonempty A
  write R_n(A) for the w_n mean of sigma on A, W(A) for
  the sum of w_0 on A, D_A for the x in A equal to 5 mod 6
  with x-2 outside A, and B(A) for the sum of w_0(x) over
  all x on which A membership changes under S. Then
  W(D_A)/W(A) >= R_0(A) >= .01601063 -
  16(B(A)/W(A)+s/(3 min A)). For nonempty F excluding 1
  with x in F iff Sx in F, min F>10^6 and .016 < R_n(F)
  < .043 at every n>=0, hence W(D_F)/W(F)>.016. If F
  is as above and t is the first minimum date of
  2^(i/8) T^i x for the shortcut T, the x in D_F with
  t<1008 carry more than .015 W(F), and those with
  t<1344 more than .015985 W(F). If F
  contains a start with distinct iterates, R_n(F) tends
  to a value in [.01601063,.042993]. For any X_n tending
  to infinity, the sum over x<=X_n of sigma(x) w_0(x)
  restricted to S^n x>1 and the sum over x<=X_n of
  sigma(x) w_n(x) have nonnegative limits, positive exactly
  for existence of a start missing one and of a start with
  distinct iterates, respectively.
  Cutting the second sum at C_n<=X_n instead gives the same
  limit. [map: positive odd returns S]
status: proved
tier: 0
depends_on: []
created: 2026-12-25T05:54:07Z
updated: 2026-12-25T05:54:15Z
---

# theory/models_computation/tao_power_rate/L15300_signed_odd_residue_weights

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15300_signed_odd_residue_weights/_proof|_proof]]: Sum two potential inequalities over odd parents. The error
for a general set is controlled by the weight of edges
crossing its boundary. Count distinct inputs by octave to
pass to the limit on escape.

[[theory/models_computation/tao_power_rate/L15300_signed_odd_residue_weights/evidence/_index|evidence/]]: Construct two ten-trit potentials, verify both inequalities
directly at every lift by integer bounds on the parent sums,
and check descent of each odd start through one million.

***

**More than 1.6% of the total $x^{-8/7}$ weight of odd
starts missing one must lie at $6k+5$ whose neighbor
$6k+3$ reaches one, if there are any misses.**

## Statement

Work on positive odd integers. Set $s=8/7$ and
$$
 g(x)=v_2(3x+1),\qquad Sx=(3x+1)/2^{g(x)},\qquad
 \sigma(x)=(x\bmod 3)-1.
$$
Use the least nonnegative residue. At odd return date $n\ge0$ put
$$
 H_n(x)=\sum_{i=0}^{n-1}g(S^ix),\qquad
 C_n(x)=2^{H_n(x)}S^nx/3^n,\qquad w_n(x)=C_n(x)^{-s}.
$$
Write $Z_n(A)=\sum_{x\in A} w_n(x)$, $W(A)=Z_0(A)$,
and for $A$ nonempty put
$$
 R_n(A)=\frac{\sum_{x\in A}\sigma(x)w_n(x)}{Z_n(A)}.
$$
Thus $R_n$ measures the excess weight of residue 2 over
residue 0, divided by the weight of all three residues.
Use
$$
 D_A=\{x\in A:x\equiv5\pmod6,\ x-2\notin A\},\qquad
 B(A)=\sum_x x^{-s}|1_A(x)-1_A(Sx)|.
$$

If $F$ is nonempty, $1\notin F$, and $x\in F$ iff $Sx\in F$,
then $\min F>10^6$ and
$$
 .016<R_n(F)<.043\quad(n\ge0),\qquad
 \frac{W(D_F)}{W(F)}>.016.                                      \tag{1}
$$
If $F$ contains an escaping start, meaning all its iterates
are distinct, $R_n(F)$ tends to a value in $[.01601063,.042993]$.
For every nonempty $A$, with no invariance assumption,
$$
 \frac{W(D_A)}{W(A)}\ge R_0(A)\ge
 .01601063-16\left(\frac{B(A)}{W(A)}+\frac{s}{3\min A}\right).
                                                                    \tag{2}
$$

For any cutoffs $X_n\to\infty$ consider
$$
 U_n=\sum_{\substack{x\le X_n\\ S^nx>1}}\sigma(x)x^{-s},\qquad
 V_n=\sum_{x\le X_n}\sigma(x)w_n(x).                             \tag{3}
$$
Both limits exist and are nonnegative. The first is positive
exactly when some start never reaches one. The second is
positive exactly when some start escapes. Replacing $x\le X_n$
in $V_n$ by $C_n(x)\le X_n$ preserves its limit.

Let $T$ be the shortcut $T(2u)=u$, $T(2u+1)=3u+2$.
For each $x$ take the first date $t$ minimizing
$2^{i/8}T^i x$ over $i\ge0$. The part of $D_F$ with
$t<1008$ carries more than $.015 W(F)$, and the part
with $t<1344$ carries more than $.015985 W(F)$.
The respective numbers of odd departures before $t$
are at most 555 and 741. The dates concern the arm in
$F$ only. They give no deadline for its neighbor.

## What it says

The first sum keeps the entire weight of every permanent
miss, including starts entering an additional cycle.
The second loses the weight of every eventually periodic
orbit. The signed comparison also applies to a single
component, where two paths belong to the same component if
they meet at possibly different dates.

## What it does not give

The upper bound $.043$ applies only to the signed mean.
A pair contributing negatively to that mean can contribute
zero to the disagreement weight. The pairing in (2) uses
the ordering of the initial weights at date zero. For
a general $F$ the neighbor outside it might itself miss one.
No inequality here excludes either type of miss.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14561_the_last_two_groups_of_affine_starts/_index|L14561 gives asymptotic disagreement probabilities]]
under the finite-place rational Subspace Theorem. Extend
membership in $F$ by taking odd parts. One shortcut sends
$6k+3,6k+5$ to $9k+5,9k+8$, so the two-map test applies.
An asymptotic count alone leaves the initial terms of the
summable weight uncontrolled.
[[theory/models_computation/tao_power_rate/L13797_positive_sampling_of_ternary_densities/_index|L13797 detects escape by a density deficit]]
using ternary sampling. Here the sign is on the original
integer, and the comparison uses an explicit fraction
of the weight of the set at each date.

**The search behind "new".** A search on 2026-12-25 covered
the ledger, theory, research, and library pages for
`weighted disagreement`, `trit imbalance`, `signed residue`,
`6k+3` paired with `6k+5`, `Z_2-Z_0`, and `x^{-8/7}`.
It did not identify this fraction there. No literature
search was made.

## Standing

Proved at tier 0. The [proof](_proof.md) derives the
bounds from two finite inequalities on residues and a
descent check. The working notes supply a separate
potential for each sign in the comparison. The proof
keeps the membership error in (2) and gives an elementary
count for escape.

**Dependency roles.** The derivation uses no other claim.
The
[[theory/models_computation/tao_power_rate/L15300_signed_odd_residue_weights/evidence/_index|finite checks]]
verify the residuals by summing inverse gaps directly and
verify descent through one million.

## How to verify

Check both signs of (4) in the proof. In (5) the indicator
after changing variables is evaluated at $Sx$. In (2)
count both directions of change of membership. For (3)
check the limit for each fixed start before summing.

## Roadmap

An upper bound of $.016 W(F)$ for $W(D_F)$ with $F$ all
misses would force $F$ empty. The signed upper bound in
(1) leaves that comparison unresolved.
