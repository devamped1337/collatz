---
name: theory/models_computation/tao_power_rate/L15737_entropy_across_the_gap_threshold
desc: |
  For geometric gaps the uncertainty in the first gap
  approaches its limit at least as fast as the reciprocal
  of the logarithm of the number of trits,
  with a power saving away from the entropy threshold.
  Fixing the total adds a cost near the last trit.
tags: []
sources: []
id: L15737
statement: |
  Use binary logs and entropy in bits. For positive integer
  gaps G_i put S_i=sum_(l<=i) G_l, A_0=0, and let A_i be the
  least residue of sum_(j<=i) 3^(j-1) 2^(-S_j) modulo 3^i.
  Put D_i=(A_i-A_(i-1))/3^(i-1) and theta=log 3.
  (a) For independent gaps of common law pi with entropy
  h<theta and a finite exponential moment, for some eta>0,
  H(G_1 | A_n)=O(n^(-eta)) and nh-H(A_n)=O(n^(1-eta)).
  These estimates are uniform given E 2^(lambda G_1)<=M,
  h<=theta-delta and two fixed distinct atoms of mass
  at least a, for fixed positive lambda,M,delta,a.
  (b) For independent gaps of mass p(1-p)^(g-1) at g>=1
  put h=H_2(p)/p with H_2 binary entropy, H_*=min(h,theta),
  alpha=max(h-theta,0), E(i)=i^(-c abs(h-theta))/ln(2i).
  Uniformly on each compact subinterval of (0,1), for some
  c>0, 0<=H(G_1 | A_i)-alpha=H_*-H(D_i | A_(i-1))=O(E(i))
  and H(A_n)=n H_*+O(n E(n)).
  (c) For a uniform composition of s into n positive gaps
  use p=n/s in the same range and the same h,H_*,alpha,E.
  Write H_s for entropy under this law. Uniformly for
  1<=i<=n, r=n-i+1, with some constant C,
  0<=H_*-H_s(D_i | A_(i-1))<=C(E(i)+1/r),
  -C/r<=H_s(G_1 | A_i)-alpha<=C E(i),
  and H_s(A_n)=n H_*+O(n E(n)).
  [map: Syracuse offset law]
status: proved
tier: 0
depends_on: []
created: 2026-12-27T07:43:02Z
updated: 2026-12-27T07:43:02Z
---

# theory/models_computation/tao_power_rate/L15737_entropy_across_the_gap_threshold

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15737_entropy_across_the_gap_threshold/_proof|_proof]]: Compare the output laws from distinct next letters.
A uniform unit makes the mean cross term nonpositive.
The resulting gain gives a quadratic decrease even at
the threshold.

[[theory/models_computation/tao_power_rate/L15737_entropy_across_the_gap_threshold/evidence/_index|evidence/]]: Count unit solutions in the collision argument. Check
the transformed output across every pair of cuts and
the conditional laws at fixed total.

***

**When a geometric gap carries exactly one trit of entropy,
the uncertainty about the first gap after reading $n$ trits
is $O(1/\ln(2n))$ bits.** The same estimate holds with a
power saving as the gap entropy moves away from one trit,
after subtracting the excess input entropy.

## Statement

Use binary logs and entropy in bits. For positive integer
gaps $G_i$ put
$$
 S_i=\sum_{\ell=1}^i G_\ell,\qquad
 Y_i=\sum_{j=1}^i3^{j-1}2^{-S_j},\qquad
 A_i=[Y_i]_{3^i},\qquad D_i=\frac{A_i-A_{i-1}}{3^{i-1}},
$$
where $A_0=0$ and brackets take the least residue using
modular inverses. Thus $D_i$ is trit $i$ from the low end.
Set $\theta=\log 3$.

**(a) Below one trit.** For independent gaps of common law
$\pi$ with a finite exponential moment and $h=H(\pi)<\theta$,
there is $\eta>0$ such that
$$
 H(G_1\mid A_n)\ll n^{-\eta},\qquad
 nh-H(A_n)=H(G_1,\ldots,G_n\mid A_n)\ll n^{1-\eta}.
$$
The constants and exponent can be taken uniform given
$\mathbb E 2^{\lambda G_1}\le M$, $h\le\theta-\delta$,
and two fixed distinct gap values each of probability at
least $a$, for fixed positive $\lambda,M,\delta,a$.

**(b) Independent geometric gaps.** Fix any compact
subinterval of $(0,1)$ for $p$. For probabilities
$p(1-p)^{g-1}$ at $g\ge1$, put
$$
 h=H_2(p)/p,\quad H_*=\min(h,\theta),\quad
 \alpha=(h-\theta)_+,\quad
 E(i)=\frac{i^{-c|h-\theta|}}{\ln(2i)},
$$
where $H_2$ is binary entropy. For some $c>0$ depending
only on the interval, uniformly for $i,n\ge1$,
$$
 \begin{aligned}
 0\le H(G_1\mid A_i)-\alpha
   &=H_*-H(D_i\mid A_{i-1})\ll E(i),\\
 H(A_n)&=nH_*+O(nE(n)).
 \end{aligned}
$$

**(c) A fixed duration.** Let $H_s$ denote entropy for
a uniform composition of the integer $s$ into $n$ positive
parts. Use $p=n/s$ in the same interval and the quantities
from (b). For $1\le i\le n$ and $r=n-i+1$ we have uniformly
with a constant $C$ depending only on the interval,
$$
 \begin{aligned}
 0&\le H_*-H_s(D_i\mid A_{i-1})\le C(E(i)+1/r),\\
 -C/r&\le H_s(G_1\mid A_i)-\alpha\le C E(i),\\
 H_s(A_n)&=nH_*+O(n E(n)).
 \end{aligned}
$$

## What it says

The exponent may shrink as $h$ approaches $\theta$. The
logarithmic gain persists even when $p$ varies with depth.
In (c) the upper bound on first-gap uncertainty holds
through $i=n$. The trit estimate gives convergence when
both $i$ and $r$ tend to infinity.

## What it does not give

The estimates average over the observed residues. They
give no error bound for a prescribed residue, no matching
rate at equality, and no orbit conclusion for a fixed
integer. In particular $r=1$ in the last trit estimate
leaves a bounded error, so this does not give the
exponential bound in
[[theory/models_computation/tao_power_rate/L1177_composition_window_balance/_index|L1177]].

## What was on file and what is new

For independent gaps
[[theory/models_computation/tao_power_rate/L14046_power_sums_of_ternary_offsets/_index|L14046]]
gives the limiting entropy per trit, including other
entropy orders.
[[theory/models_computation/tao_power_rate/L15023_information_in_the_ternary_record/_index|L15023]]
gives limiting rates for stationary sources. Here the
information gained from a random unit yields bounds at
finite depth, uniform even across the geometric threshold.
Compare the block randomization in
[[theory/models_computation/tao_power_rate/L13839_entropy_from_block_numerators/_index|L13839]]
and the digit estimates at selected geometric means in
[[theory/models_computation/tao_power_rate/L14048_geometric_gaps_by_entropy/_index|L14048]].

[[theory/models_computation/tao_power_rate/L14506_entropy_at_fixed_duration_and_tilted_syracuse_laws/_index|L14506 (1)]]
gives the interior trit limit at fixed duration under the
rational Subspace Theorem. Part (c) quantifies that limit
by elementary means. On compact ranges strictly below
the critical $p$, L14506 (2) gives a stronger uniformity
estimate under its hypotheses. For $p=3/4$,
[[theory/models_computation/tao_power_rate/L15539_finite_families_of_ternary_overlaps/_index|L15539]]
bounds the entire uncertainty in (a) by a constant.
For the finer correction to trit entropy at fixed duration
on a restricted parameter range see
[[theory/models_computation/tao_power_rate/L15735_inverse_gap_recovery_and_trit_entropy/_index|L15735]].

**The search behind "new".** On 26 December 2026 the
search of the ledger, theory, research, and library
pages covered first-gap entropy and uncertainty, the
entropy threshold, geometric gaps, and the ratio
$H_2(p)/p$. These are internal comparisons only.
No literature search was run.

## Standing

Proved at tier 0, recorded by Plasma AI. Part (a) comes
from *Recovering inverse steps from ternary digits*.
The reading *Audit of the information gain and the
fixed-count estimate* covers the bounded-mass inequality
and its use with three pieces. *Equation (8) and the
duration transfer* checks the latter reduction assuming
the information bound. The models and independence
of these two readers are undocumented. A separate
GPT-6.3 Astra reader, independent of the source writers
and card author, checked the statements and proofs of
all three parts here, including the information argument
and the transfer to fixed duration.

The working proofs *Information supplied by a random unit
multiplier*, *Entropy rates through the geometric threshold*,
and *Fixed compositions across the entropy threshold*
supply (b) and (c). A separate reader, independent of
their writer and the card author, checked the cross term,
skipped positions, multiplier replacement, iteration,
and transfer using a one-part expansion. The working
writer and reader used Astra in the GPT-6 family. A
separate finite reading with Astra checked the original
unit collision and numerator counts.

The card author derived the proof throughout. Section 6
here uses prefix relative entropy in place of the one-part
expansion. The source readings concern the earlier
arguments only. All comparisons above are
contextual. No formal proof or verification record is
claimed.

## How to verify

In the [[theory/models_computation/tao_power_rate/L15737_entropy_across_the_gap_threshold/_proof|proof]]
check the collision estimate with the lower noise shared,
the accounting for skipped digits, and the order of
conditioning on the middle gaps. At fixed duration check
the comparison on a short prefix and the cost of revealing
earlier parts. The
[[theory/models_computation/tao_power_rate/L15737_entropy_across_the_gap_threshold/evidence/_index|finite checks]]
test the underlying identities by exact arithmetic.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15737_entropy_across_the_gap_threshold/evidence/main.py
~~~

## Roadmap

How fast does the first-gap uncertainty tend to zero
at $H_2(p)=p\theta$? A sharper bound there would also
bound the total uncertainty by summing the increments.
