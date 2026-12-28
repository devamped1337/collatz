---
name: theory/models_computation/tao_power_rate/L15435_conditional_moments_of_ternary_offsets/paths
desc: |
  The path argument with two label divergences gives a
  uniform penalty for phase energy. Lift entropy concentrates
  on intervals with positive mean energy.
tags: []
sources: []
created: 2026-12-26T07:55:14Z
updated: 2026-12-26T07:55:14Z
---

# theory/models_computation/tao_power_rate/L15435_conditional_moments_of_ternary_offsets/paths

***

For [[theory/models_computation/tao_power_rate/L15435_conditional_moments_of_ternary_offsets/_index|L15435]]. This uses intermediate results of
[[theory/models_computation/tao_power_rate/L15032_conditional_offset_given_block_counts/_index|L15032]]
and [[theory/models_computation/tao_power_rate/L15043_a_finite_test_for_conditional_offsets/_index|L15043]]
in `paper/parts/p04_backward_tree/prescribed_histories.tex`.
In particular the bound below with a penalty on the right
requires more than their square moment conclusions.

## 1. Labels and lifts

Write $D=(A,T)$ with finite reference law $\Pi_A\Pi_{T\mid A}$,
independent across dates. For each $D$ take $N_D$ equiprobable
words of length $t$ with common count $d_D$. Let $R_D=3^{d_D}/N_D$.
Assume for $\alpha_A,\alpha_T>0$ that

$$
 \mathbb E_A(\mathbb E_{T\mid A}R_D^{\alpha_T})
                    ^{\alpha_A/\alpha_T}<1 .                    \tag{1}
$$

All constants can be taken uniform on compact sets of strictly
positive laws on the fixed alphabet satisfying (1).
The one-level case takes $T$ constant. Jensen gives
$\mathbb E\ln R_D<0$, so some label has a pair of choices and
$a(D)=t-d_D\log_2 3$ has positive mean, since $N_D\le 2^t$.

Use the integers $C(w)$ of the [[theory/models_computation/tao_power_rate/L15435_conditional_moments_of_ternary_offsets/_proof|affine formula]].
They distinguish words at fixed count by taking successive
valuations at two from the last one backwards. Let $e$ be the
minimum ternary valuation of their within-label nonzero
differences. Subtract one reference numerator per label and
divide by $3^e$ to get $C'_D(w)$. At fixed labels the original
infinite offset is a translation of $3^e$ times the new one.
Let $M$ be a positive difference of new numerators prime to three
at a label $D_*$. Set $P=2^t$ and

$$
 \phi_D(y)=N_D^{-1}\sum_w \exp(-2\pi i C'_D(w)y).
$$

Take a list of $n$ labels, indexed $0,\ldots,n-1$ **in reverse
order**. On the circle a path satisfies

$$
 y_0=0,\qquad 3^{d_{D_i}} y_{i+1}=P y_i .
$$

Write $x_i$ for $My_i$ in $[-1/2,1/2)$ and
$e_i=3^{d_{D_i}}x_{i+1}-P x_i$. Given $y_i,D_i$, the integer
carry $e_i$ distinguishes the lifts since $3\nmid M$. Its alphabet
is bounded. For any joint law of labels and path use natural logs.
Write $S$ for the entropy of the carries given all labels,
$K_A$ for divergence of the $A$ string from its reference law,
and $K_T$ for mean conditional divergence of the $T$ string
given that entire $A$ string. Put $K_D=K_A+K_T$ and

$$
 B=\mathbb E\sum_{i<n}|x_{i+1}|^2,\qquad
 C=\mathbb E\sum_{i<n}-\ln|\phi_{D_i}(y_{i+1})|^2.
$$

We prove for some $C_0<\infty,\eta>0$ that

$$
 S-C-K_A/\alpha_A-K_T/\alpha_T
                     \le C_0-\eta(B+K_D).                       \tag{2}
$$

We also need a localization that does not assume large path
weight. Suppose $K\to\infty$, $B+K_D=O(K)$. Given all labels,
any further observation $X$, and previous carries, let $h_i$
be the conditional entropy of the next lift as a function of
these data. Then $\mathbb E\sum h_i\le S=O(K)$ and, on a
common subsequence, for

$$
 \mathcal A_{m,\kappa}
   =\left\{i\ge m:\sum_{j=i-m}^{i-1}|x_{j+1}|^2\ge\kappa m\right\},
$$

we have

$$
 \lim_{\kappa\downarrow0}\limsup_{m\to\infty}\limsup
   K^{-1}\mathbb E\sum_{i\notin\mathcal A_{m,\kappa}}h_i=0 .
                                                                    \tag{3}
$$

The inner upper limit is along that subsequence.

## 2. The inputs from the path proof

In the sequential order predict $D_i$ from previous labels and
carries, then $e_i$ given also $D_i$. Let $K',S'$ be the sums of
the expected label divergences and carry entropies in this order.
By the chain rule $S-K_D=S'-K'$ and $S\le S'$. Write $s_i'$
for the sequential carry entropy and $b$ for the expected number
of active dates $e_i\ne0$. Then $b\ll_t B$ since a nonzero carry
has at least one adjacent magnitude at least $1/(P+3^t)$.

Here are the parts of the manuscript used with these labels.
The substitution of arbitrary sets at a specified count is
`ph_chosen_sets`.

* By `ph_zero_carries`, with
  $L_i=\max(1,\min(n-i,\lfloor\log_P(1/(4|x_i|))\rfloor))$
  and $L_i=n-i$ at zero,
  $\mathbb E\sum_{L_i\ge X_0}s'_i\le o_{X_0}(1)(1+b+K')$,
  for arbitrary path laws. The proof uses the rational Subspace
  Theorem at infinity, two, and three on the separated nonzero
  carry sums in `ph_many_carries`. The dimension is fixed before
  the depth increases. The finite-place forms are the coordinates,
  and the real forms replace the first coordinate by the sum.
* By `ph_causal_counts`, if $B\to\infty$, $K'=O(B)$, and
  $K_D=o(B)$, sequential carry surprise truncated at any fixed
  height, summed in expectation on $\mathcal A_{m,\kappa}$ with
  the preceding $m$ labels all different from $D_*$, is $o(B)$
  in the successive limits of the sequence and dyadic $m$.
  Here the forbidden run has reference probability
  $(1-\Pi(D_*))^m$.
* The contradiction from `ph_infinite_properties` through
  `ph_paired_pressure` excludes an invariant measure of
  projected paths with active dates recurrent of frequency zero
  in both directions, mass one on $e_0\ne0$, finite integrated
  divergence for predicting the label from previous labels and
  projections through the current input, and positive integrated
  carry entropy given all labels and projections through that
  input. This part of the proof uses only the carry equation,
  bounded counts, the reference law with positive drift, and the
  stated measure properties. In particular it requires no lower
  bound on the fraction of phase energy retained in taking a
  limit.

The first two estimates are uniform on the compact sets above.
In the first proof use a common positive lower bound for mean
drift in the regularity test and the separated-sum argument.
The deviation and run estimates then use bounded increments
with this same bound. In the second proof also use the common
upper bound below one on $1-\Pi(D_*)$. The final contradiction
uses just one limiting reference law.

Outside $L_i\ge X_0$ there are at most $X_0$ terminal dates
and otherwise $|x_i|\ge1/(4P^{X_0})$. Thus

$$
 S'\le C_{X_0}(1+B)+o_{X_0}(1)(1+B+K').
$$

Since $K'\le S'+K_D$, absorption proves
$S'+K'\ll1+B+K_D$. On small inputs the same entropy estimate
holds with $h_i$ by concavity, since the test is known from
the sequential past.

## 3. The limiting measures

For (3), extend the paths by zero on the left and legal lifts
on the right and use independent reference labels beyond the
word. We can include additional binary marks determined by
the extended labels and the word boundaries. In that case
take the exterior labels independent of the path and $X$.
On the compact space of two-sided labels, marks, and circle
lifts with the indicated relation, write $\theta_i$ for the
path seen from date $i$. Off the closed set of identically
zero projection take a vague limit $\Lambda$ of
$K^{-1}\mathbb E\sum_{i<n}\delta_{\theta_i}$. On the whole
compact space take a weak limit $\rho$ of the same measures
weighted by $h_i$. Take one subsequence including convergence
of the reference laws. A compact set off the deleted set is
covered by finitely many conditions $|x_j|>c>0$, each bounded
in mass by energy and $2|j|$ possible end terms before scaling.
Telescoping gives invariance of $\Lambda$, and
$\int |x_0|^2\,d\Lambda<\infty$. The small-input estimate puts
$\rho$ on $x_0\ne0$.

Let $\mathcal F$ consist of all labels and marks and the lifts
through $y_0$, and $h$ be the entropy of $y_1$ given this
information under $\Lambda$. Let $k_0$ be the divergence of
$D_0$ against the limiting reference given **only** the past
labels and the lifts through $y_0$. Then

$$
 \rho|_{\mathcal F}\le
   (\mathbf1_{\{x_0\ne0\}}h\Lambda)|_{\mathcal F},\qquad
 \int_{x_0\ne0} k_0\,d\Lambda<\infty.                            \tag{4}
$$

To see the marginal assertion with the past lifts retained,
use the finite partitions of `ph_limit_costs`. Restrict by a
continuous input cutoff away from zero, a finite measure known
to the conditioning. Label next branches continuously on short
arcs of the current lift at each count. Given the current lift
this indexing and the carries describe the same alternatives.
Coarsening the conditioning from all labels, $X$, and previous
lifts to a finite window and finite partitions increases mean
entropy, as does mixing dates. This also holds on each atom of
the coarser information with the cutoff as weight. Fixed end
strips have bounded cost before normalization. Take partitions
with null boundaries for the limiting measures, pass to the
limit, then refine and extend the windows by martingale
convergence on each finite restriction. Increase the cutoffs.
For divergence use convexity with past windows alone. Replacing
$\Pi$ by the limiting law changes each conditional divergence by
at most the maximum absolute log ratio, which tends to zero
on sets of bounded normalized mass. This proves (4).

Use the return decomposition between `ph_cost_components` and
`ph_seen_energy`. For clarity, active dates have finite measure.
Disjoint translates of a first or last active date show that
almost surely there are finitely many or infinitely many in both
directions. At finitely many nonzero carries the total energy and
the sum of prediction costs on nonzero inputs are finite by the
same disjointness. After a last active date the projection must
eventually vanish. Otherwise the prediction costs have zero
average, hence the increments have positive average by Pinsker
and the bounded martingale difference law, contradicting bounded
phases under zero carries. Such a continuation is unique given
the present lift and future labels, by coprimality at the common
final projected zero. On paths with no active date the projection
never vanishes. Bounded forward growth forces a strictly positive
lower bound on mean prediction cost by the same argument. This
part has finite measure by Fatou and invariance, so it has
positive backward mean energy. The past therefore distinguishes
it from paths with finitely many active dates of positive total
number. Neither case contributes conditional entropy.

Induce on active dates in the recurrent part. The components
of the induced finite measure are recognized from backward
return frequencies of a countable generating family. Projected
phases never vanish there almost surely, since two zeros force
all intermediate projections zero and recurrence excludes a
unique departure. Finite mean return components normalize to
stationary probabilities with positive backward mean energy.
Infinite mean components are distinguished by infinitely many
past active dates of zero frequency. Restricting to them thus
preserves the prediction estimate. Forgetting marks and projecting
to $x$ can only decrease integrated prediction cost and increase
integrated carry entropy, since the present lift and label
identify lifts with carries. Any positive integrated $h$ there
would give the excluded measure of Section 2 after normalization.
Thus (4) puts $\rho$ on histories of positive backward mean
energy. For fixed $m,\kappa$ the test of mean at most $\kappa$
on the preceding $m$ sites is closed, and the first $m$ sites
cost $O_t(m)/K$. The closed-set bound, then bounded convergence
on histories of mean above $\kappa$, give (3).

## 4. A penalty with two label costs

Choose $\beta_A>\alpha_A,\beta_T>\alpha_T$ and small $\epsilon>0$
so that (1) still holds with these exponents and
$R_D$ replaced by $\exp(-d(D))$, where

$$
 d(D)=-\ln\big(3^{d_D}((1-\epsilon)/N_D+\epsilon)\big).
$$

Use $v_D=(1-\epsilon)|\phi_D|^2+\epsilon$ and let $C'$ be the
cost with $-\ln v_D$ in place of $-\ln|\phi_D|^2$. The ordered
terms of the distinguished pair give
$1-|\phi_{D_*}(y)|^2\ge16\|My\|^2/N_{D_*}^2$, with distance to
the nearest integer. Thus $C\ge C'+\eta_0 B_*$ for some
$\eta_0>0$, where $B_*$ restricts $B$ to labels $D_*$.

If (2) fails there are laws indexed by $j\to\infty$ with

$$
 S-C'-\eta_0 B_*-K_A/\alpha_A-K_T/\alpha_T
                        > j-(B+K_D)/j.
$$

The chain rule and $K_D\le K'$ give
$K'\le\max(1,\alpha_A,\alpha_T)(S'+(B+K_D)/j)$.
Absorption in Section 2 gives $K'+S'\ll1+B$, hence $B\to\infty$.
Take the limits in Section 3 with $K=B$, $X$ absent, and marks
as below. Write $k_A,k_T,\vartheta$ for the subsequential limits
of $K_A/B,K_T/B,B_*/B$. By nonnegative cutoffs,

$$
 \rho(\Omega)\ge
 \int_{x_0\ne0}-\ln v_{D_0}(y_1)\,d\Lambda
             +\eta_0\vartheta+k_A/\alpha_A+k_T/\alpha_T.         \tag{5}
$$

Here $\vartheta+k_A+k_T>0$. Indeed if all vanish, the argument
of `ph_seen_energy` applies. Writing $U_i=\|P x_i\|^2$, the
probability of $D_*$ given the past is bounded below unless
the one-step label divergence is bounded below. At $D_*$,
$U_i\le3^{2t}|x_{i+1}|^2$. Bézout for $P,3^{d_{D_i}}$ gives
$|x_{i+1}|^2\ll_t U_i+U_{i+1}$. Hence $B\ll1+B_*+K'$,
so $\liminf S'/B>0$. Repeat (4) with sequential carry entropies
in place of $h_i$ and only the past and current label in the
marginal. This gives a nonzero entropy measure. On the finite
nonempty activity part each projection is dyadic by eventual
zero, hence the next projection is determined even without
future labels since multiplication by three is invertible on
dyadics. The no-activity part contributes zero as before.
On the recurrent part $\vartheta=0$ excludes $D_*$ at every
date. This part therefore has finite measure by (4), since
its prediction cost is at least $-\ln(1-\Pi(D_*))$, with
zero mass if $\Pi(D_*)=1$. It has positive backward mean
energy. A positive mass of the sequential entropy measure
therefore has $|x_0|>a_0$ and backward mean above $2\kappa$
for some $a_0,\kappa>0$, with every past label different
from $D_*$. The corresponding strict tests on finite pasts
are open. Their masses are bounded by the lower limits of
the finite-path masses. On $|x_i|>a_0$ the total normalized
surprise above height $U$ is $o_U(1)$ by bounded alphabet and
energy. The second input of Section 2 bounds the truncated
part by a quantity tending to zero with dyadic $m$. Fatou
contradicts the positive mass.

## 5. Paying for the stationary excess

For each large dyadic $m$ mark starts of intervals $J$ of
length $m$ with $w(J)=-\sum_J d(D_i)>0$ by the
[[theory/models_computation/tao_power_rate/L15435_conditional_moments_of_ternary_offsets/selection|interval argument]].
Use reference labels beyond the word. The starts are
exponentially rare because (1) with the enlarged exponents
implies $\mathbb E\exp(-\min(\beta_A,\beta_T)d(D))<1$ by
Jensen. Their tests use only those $m$ labels. On the
unmarked starts inside the word the expected sum of carry
entropies is $o_m(1)B$ in the successive limits. Keep the
marks at all these lengths in (4). Take a subsequence of
lengths $m_l$ with summable exceptional masses under $\rho$.
Thus $\rho$ is carried by the invariant event $\mathcal A$
that if the forward average $\bar d$ exists and is negative,
some fixed translate of zero is marked for every sufficiently
large $m_l$. Indeed zero itself works almost surely in that
case by Borel–Cantelli.

At each fixed $m$ consider disjoint deficit intervals starting
inside the word and within $m$ of a mark. Choose a family
maximizing total deficit $R_m$, with fixed ties. The description
in [[theory/models_computation/tao_power_rate/L15435_conditional_moments_of_ternary_offsets/selection|the coding estimate]] costs entropy
$O(1)+o_m(1)K_D$. Given the description the union is fixed.
On the union the product reference satisfies the enlarged
nested moment inequality by independence. Applying the
entropy inequality first to $T$ given $A$, then to $A$,
bounds its expected deficit by the two divergences with
coefficients $1/\beta_T,1/\beta_A$. Each divergence is
bounded by the corresponding full-string divergence given
the description. For $T$ first condition on the entire
$A$ string and then project. Averaging, the extra cost is
at most the larger coefficient times the description entropy.
The independent extension costs nothing. Consequently

$$
 \mathbb E R_m\le K_A/\beta_A+K_T/\beta_T
                                  +o_m(1)K_D+O(1).
$$

Multiply the positive part of the negative length-$m$ average
at zero by the indicator of a mark within $m$. The sum over the
$n$ translates is bounded by $R_m$ by grouping starts modulo
$m$, with the $1/m$ from the average. Use compact cutoffs,
divide by $B$, then apply Fatou along $m_l$ as in
`ph_cost_components`. This gives

$$
 \int_{\mathcal A\cap\{\bar d\text{ exists}\}}
             (-\bar d)_+\,d\Lambda\le k_A/\beta_A+k_T/\beta_T.
$$

On each stationary probability component from Section 3,
`ph_stationary_counts` bounds the mean of
$h+\ln v_{D_0}(y_1)$ by $(-\bar d)_+$. Its hypotheses hold
for the rescaled masks. The coefficients of $v_D$ are
nonnegative. Mixing the uniform word law with mass
$\sqrt\epsilon$ on a uniformly chosen atom gives expected
squared mask $v_D$ and sum of squared masses
$(1-\epsilon)/N_D+\epsilon$. A collision after rescaling
implies one before rescaling, so the grouped collision bound
of [[theory/models_computation/tao_power_rate/L14301_weighted_inverse_blocks/_index|L14301]]
applies to the original words. The stationary estimate allows
the additional marks.

By (4) the entropy mass on the left of (5) is at most the
integral of $h$ over $\mathcal A$ on these components. Combining
the last two bounds with (5) forces

$$
 \eta_0\vartheta+
 k_A(1/\alpha_A-1/\beta_A)+k_T(1/\alpha_T-1/\beta_T)\le0,
$$

contrary to Section 4. This proves (2).
