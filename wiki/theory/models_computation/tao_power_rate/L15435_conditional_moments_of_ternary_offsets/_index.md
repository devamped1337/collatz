---
name: theory/models_computation/tao_power_rate/L15435_conditional_moments_of_ternary_offsets
desc: |
  For an offset conditioned on independent word labels, a
  single weighted sum tests every finite real density norm and
  each positive moment of the norm. Word counts and probabilities
  may vary within a label. The equality case depends on the
  size of the support.
tags: []
sources: []
id: L15435
statement: |
  Assume the rational Subspace Theorem at infinity, 2, and 3.
  Given iid finite labels D, pick independently from distinct
  binary words w of one common length t at each D with
  conditional probabilities p_(D,w)>0 and counts d_w, some
  positive. For one positions s_j from 1 put Y=sum 3^(j-1)2^(-s_j)
  in Z_3. Let M_r be the conditional Haar density norm given
  all labels, infinite if absent, and Delta_D^r=sum_w
  3^((r-1)d_w)p_(D,w)^r. For real 1<r<infinity and gamma>0,
  E M_r^gamma is finite iff E Delta_D^gamma<1, and M_r is finite
  almost surely iff E ln Delta_D<0, otherwise infinite almost
  surely. Exception when every p_(D,w)=3^(-d_w). Then almost surely
  the support has constant Haar size s, with singular law for s=0
  and normalized Haar on the support otherwise. For H_n with Haar
  remainder after n words, (E ||H_n||_r^gamma)^(1/n) tends to
  max(1,E Delta_D^gamma). At E Delta_D^gamma=1 the unrooted
  moment grows at least linearly for nonconstant Delta, and
  at least as n^(gamma/r) for constant Delta outside the
  exception. Under the strict moment test, H_n and
  the n-trit projections converge to the density with gamma moments
  of the norm error O_A((1+n)^(-A)) for all A>0 uniformly on compact
  subsets with fixed supports. For fixed label law a smooth version
  in word probabilities exists almost surely in L^r and at almost
  every root, with the same bound taking any fixed derivative of
  either error and pointwise absolute supremum over such compact
  sets before the norm. [map: Syracuse offset]
status: proved
tier: 0
depends_on: [L14301, L15032, L15043]
created: 2026-12-26T07:52:38Z
updated: 2026-12-26T08:29:50Z
---

# theory/models_computation/tao_power_rate/L15435_conditional_moments_of_ternary_offsets

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15435_conditional_moments_of_ternary_offsets/_proof|_proof]]: Refine long groups by their word multiplicities, use a
nested norm before forgetting those types, and identify the
only possible equality law by branch disjointness.

[[theory/models_computation/tao_power_rate/L15435_conditional_moments_of_ternary_offsets/approximation|approximation]]: A new Fourier character forces more than logarithmic
path cost. Forgetting the refined labels gives rapid
approximation, also after differentiation.

[[theory/models_computation/tao_power_rate/L15435_conditional_moments_of_ternary_offsets/evidence/_index|evidence/]]: Test the lift recurrence against complete word enumeration
in a cyclotomic ring, including incomplete trit segments.

[[theory/models_computation/tao_power_rate/L15435_conditional_moments_of_ternary_offsets/mixed_norms|mixed_norms]]: A change of law on trits and a reverse Fourier path give a
mixed norm estimate at every finite real order.

[[theory/models_computation/tao_power_rate/L15435_conditional_moments_of_ternary_offsets/paths|paths]]: The path argument with two label divergences gives a
uniform penalty for phase energy. Lift entropy concentrates
on intervals with positive mean energy.

[[theory/models_computation/tao_power_rate/L15435_conditional_moments_of_ternary_offsets/selection|selection]]: A marking argument for rare intervals with nonlocal tests.
It bounds carry entropy on the unmarked part and the cost
of describing a disjoint marked family.

***

**The same strict test works on both sides of exponent two.**

## Statement

Use Haar probability $du$ on $\mathbb Z_3$. Take independent labels
$D_i$ of one finite law. At each label $D$ take a finite set of
distinct binary words of a common length $t\ge1$, the same length
for all labels. Given the labels, pick the words independently with
probabilities $p_{D,w}$. Use only the supports of both laws. Write
$d_w$ for the number of ones in $w$ and assume a positive count
occurs with positive probability. In the concatenation let $s_j$
be the successive one positions, starting the numbering at one.
Given the entire sequence $\mathbf D$ let $\mu_{\mathbf D}$ be the
law of

$$
 Y=\sum_{j\ge1}3^{j-1}2^{-s_j}.
$$

For real $1<r<\infty$ let $M_r$ be the $L^r(du)$ norm of its
density, infinite if there is no such density. Put

$$
 \Delta_D=\left(\sum_w 3^{(r-1)d_w}p_{D,w}^r\right)^{1/r}.
$$

Unless $p_{D,w}=3^{-d_w}$ for every allowed pair, for each
$\gamma>0$ we have

$$
 \mathbb E M_r^\gamma<\infty
       \iff\mathbb E\Delta_D^\gamma<1,\qquad
 M_r<\infty\ \text{almost surely}
       \iff\mathbb E\ln\Delta_D<0.
$$

Failure of the second test gives $M_r=\infty$ almost surely.
In the exception the random support has constant Haar measure
$s$ almost surely. When $s=0$ the law is singular. Otherwise the
law is normalized Haar on that support and $M_r=s^{1/r-1}$.

Write $H_n$ for the conditional density obtained by replacing
the offset after $n$ words by independent Haar, and $P_n$ for
averaging on cylinders of depth $n$. For every parameter choice,

$$
 \lim_n(\mathbb E\|H_n\|_r^\gamma)^{1/n}
            =\max(1,\mathbb E\Delta_D^\gamma).
$$

At $\mathbb E\Delta_D^\gamma=1$ the following lower bounds
hold for large $n$.

* For nonconstant $\Delta_D$, $\mathbb E\|H_n\|_r^\gamma\gg n$.
* For constant $\Delta_D$ outside the exception, almost surely
  $\liminf_n \|H_n\|_r^r/n\ge c>0$. In particular
  $\mathbb E\|H_n\|_r^\gamma\gg n^{\gamma/r}$.
* In the exception the norms are bounded for $s>0$, and tend
  to infinity almost surely for $s=0$.

Under the strict moment test, writing $f$ for the conditional
density, for every $A>0$,

$$
 \mathbb E\left(\|H_n-f\|_r^\gamma+
                      \|P_n f-f\|_r^\gamma\right)\ll_A (1+n)^{-A}.
$$

This holds uniformly on compact subsets of the strict region
with fixed supports. At fixed label law there is a version smooth
in the word probabilities, both into $L^r$ and at almost every
root, almost surely in the labels. In either error one may take
any fixed derivative in affine coordinates on the probability
simplices and then the pointwise absolute supremum on such a
compact set before the norm.

## What it says

For one label consisting of the two single bits with one probability
$p\in(0,1)$ the criterion is precisely

$$
             (1-p)^r+3^{r-1}p^r<1.
$$

For uniform words with count $d_D$ fixed at each label the almost
sure test is independent of $r$. A negative mean logarithm of
$3^{d_D}/N_D$, for $N_D$ choices, gives all finite norms at once
by countable intersection. In particular this applies to fair bits
conditioned on successive exact block counts at every fixed length
$t\ge15$ by [[theory/models_computation/tao_power_rate/L15032_conditional_offset_given_block_counts/_index|the count threshold in L15032]].

## What it does not give

No supremum norm criterion follows. For example, at $p=1/3$ all
finite norms exist but a continuous density is impossible. Such
a version would be nonnegative and satisfy the first-bit equation
everywhere. At $-1$ the odd term is already the full value, forcing
$f(-2)=0$. Doubling propagates this zero densely in the units since
two generates their finite quotients. Indeed $4^{3^j}-1$ has
three-adic valuation $j+1$ by induction. The offset is always a unit.
Nor does a Haar estimate control one prescribed positive integer.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L15033_integrable_powers_of_geometric_offsets/_index|L15033]]
gives the Bernoulli test through two and necessity above two.
[[theory/models_computation/tao_power_rate/L15044_offsets_of_independent_binary_words/_index|L15044]]
does the same for an independent word alphabet, with its equality
case. [[theory/models_computation/tao_power_rate/L15043_a_finite_test_for_conditional_offsets/_index|L15043]]
controls moments of the conditional square norm with uniform choices
at fixed counts. It includes a finite test in its exceptional case.
The conditional criterion here treats the full range of finite real
$r$, allows different counts and weights at one label, and gives a
rate for both approximations. The proof uses a second conditional
expectation before forgetting the word types. The power of
the density and the outer moment of its norm can both be
nonintegral. In particular the argument above two does not
depend on counting an integral number of copies.

**The search behind "new".** On 2026-12-26 the ledger, theory,
research, and library Markdown were searched for the above claim
numbers, conditional offsets, geometric and tilted offsets, moments
above two, and the factors $3^{r-1}p^r$, $3^{q-1}p^q$, and
$3^{d_D}/N_D$. The comparison includes
[[../library/freund_2026_ordinary_collatz_trajectories/sharp|the range through two in SHARP]].
No outside literature search was made.

## Standing

Author-recorded, tier 0. Astra working arguments supplied the
two entropy costs, the Fourier sampling rule, the marked intervals,
and the type refinement. A second Astra reader examined the pressure
and interference arguments for the critical application. That
reading covers only the steps used there. The Astra card author read the
arguments in full, rederived the two-level bound, the equality cases,
and the approximation estimates, and worked out the finite checks.
A further Astra reader, separate from the working writer and
the card author, read the conditional argument and checked
the equality lower bounds. The initial readings are not
assumed independent. No independent verification record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14301_weighted_inverse_blocks/_index|L14301]]
bounds weighted block sums at every real order. The proof uses
the small-input, successive prediction, and infinite-return
arguments of [[theory/models_computation/tao_power_rate/L15032_conditional_offset_given_block_counts/_index|L15032]]
with the arbitrary sets and rescaling of
[[theory/models_computation/tao_power_rate/L15043_a_finite_test_for_conditional_offsets/_index|L15043]].
These are inputs from the proofs in
`paper/parts/p04_backward_tree/prescribed_histories.tex`.
These tier 0 proof inputs are used as recorded.
The small-input argument uses the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
at infinity, two, and three, with fixed dimension at each use.
The library has checked the statement and imports the theorem.

## How to verify

Read the [[theory/models_computation/tao_power_rate/L15435_conditional_moments_of_ternary_offsets/_proof|type reduction and necessity]],
the [[theory/models_computation/tao_power_rate/L15435_conditional_moments_of_ternary_offsets/paths|two-cost path estimate]],
the [[theory/models_computation/tao_power_rate/L15435_conditional_moments_of_ternary_offsets/selection|selection of rare intervals]], and
the [[theory/models_computation/tao_power_rate/L15435_conditional_moments_of_ternary_offsets/mixed_norms|finite norm argument]].
Check the [[theory/models_computation/tao_power_rate/L15435_conditional_moments_of_ternary_offsets/approximation|tail and approximation bounds]]
separately. The [[theory/models_computation/tao_power_rate/L15435_conditional_moments_of_ternary_offsets/evidence/_index|finite check]]
tests Fourier inversion, including a partial final block.

## Roadmap

The finite-order tests are complete under the stated input.
They leave the supremum endpoint and the general determination
of $s>0$ separate.
