---
name: theory/g2_divergence/L16037_entropy_at_the_height_bound
desc: |
  For N distinct successive sites at most 2^m, an empirical
  parity limit has entropy rate at least s = lim (log_2 N)/m.
  Under the rational Subspace Theorem, equality at positive s
  forces a mixture of fair bits and a zero entropy law.
tags: []
sources:
  - "J.-H. Evertse and R. G. Ferretti, A further improvement of the Quantitative Subspace Theorem (2013), equation (1.1)"
id: L16037
statement: |
  Let T(2z)=z and T(2z+1)=3z+2 on positive integers. For
  integers m tending to infinity take N pairwise distinct
  successive sites, each at most 2^m, with (log_2 N)/m
  tending to s>0. Suppose the overlapping frequencies of
  all fixed binary words in their parities converge to the
  block probabilities of a stationary law mu. Its Shannon
  entropy rate h in bits satisfies h>=s. Assume the rational
  Subspace Theorem at infinity, 2 and 3 for the equality
  case. If h=s then s<=2(1-log_3 2) and mu is the mixture
  of weight s on the independent fair binary process and
  weight 1-s on a stationary binary process of entropy rate
  zero. In particular h>s for ergodic mu. [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g2_divergence/L16037_entropy_at_the_height_bound

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L16037_entropy_at_the_height_bound/_proof|_proof]]: Equality makes long pieces nearly additive in entropy.
Replace some block numerators by uniform integers and
compare the entropy of a continuation before and after
the substitutions. A rank estimate separates the residues.

[[theory/g2_divergence/L16037_entropy_at_the_height_bound/evidence/_index|evidence/]]: Exact decoding of endpoint observations, divisibility and
collisions for short replacement lists, and entropy equality
for uniform sets mixed with a translate.

***

**At positive growth exponent, equality in the parity entropy
bound requires an independent fair component of precisely
that weight.**

## Statement

Use $T(2z)=z$, $T(2z+1)=3z+2$ on positive integers. Write
$\log=\log_2$, $\theta=\log 3$, and $p=1/\theta$. Along
any sequence of integers $m\to\infty$ take lists of $N$
successive, pairwise distinct sites $1\le x_i\le2^m$,
$0\le i<N$, with $(\log N)/m\to s>0$. Starts may vary.
Suppose for every fixed binary word of length $r$ that its
frequency among the $N-r+1$ overlapping windows of
$(x_i\bmod2)_{0\le i<N}$ converges. Write $\mu$ for the
stationary limit law and $h$ for its Shannon entropy rate in
bits. Then $h\ge s$.

For the equality case assume the finite-place rational
Subspace Theorem at $\infty,2,3$. If $h=s$ then
$$
 s\le 2(1-p),\qquad
 \mu=s\,\operatorname{Bernoulli}(1/2)+(1-s)\nu,\qquad h(\nu)=0,
$$
where the first law is the independent fair process and
$\nu$ is stationary. In particular $h>s$ for an ergodic
limit law.

## What it says

A parity word of length $m$ identifies its starting site
within the allowed range. Equality would make the entropy
of its short pieces add up to the full entropy with only
sublinear loss. The proof uses the arithmetic of the
continuation to show that whenever the past leaves any
uncertainty in the next two letters, the next bit must be
fair. This gives an invariant event of probability $s$.

The statement applies to prefixes of a single escape or
least laps of cycles whenever they meet the hypotheses.
If their maxima are $N^{a+o(1)}$ for fixed $a>0$, use
$m$ equal to the ceiling of the log of the maximum, so
$s=1/a$.

## What it does not give

This gives no uniform size for the strict gap, no existence
of a sequence with equality, and no contradiction when
$h>s$. There is no assertion about an escape whose heights
grow faster than every power of its observed length.

## What was on file and what is new

[[theory/g2_divergence/L15090_superlogarithmic_prediction_errors/_index|L15090]]
bounds errors of predictors, including for faster growth.
[[theory/g2_divergence/L14393_dense_visits_with_capped_corrections/_index|L14393]]
bounds the number of distinct sites at bounded height.
[[theory/models_computation/tao_power_rate/L13841_entropy_of_future_parities/_index|L13841]]
treats a continuation with input close in relative entropy
to a product law. The arithmetic and entropy comparisons
below adapt the methods of L13840, L13839, and L14335.
Here the source is an empirical limit on one path per
list, with no independence, Markov, or ergodicity condition.
These comparisons concern the named results only.

## Standing

The GPT-6 card author read the working argument for the
equality case and derived the [proof](_proof.md) using
two-letter conditional laws and a direct estimate for
the time spent near the height bound. The finite tests
are author checks.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.** The
[[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|finite-place Subspace Theorem (1.1)]]
in Evertse and Ferretti supplies the finite union of proper
subspaces in Section 4, over the rationals in each fixed
dimension at least two and at $\infty,2,3$. The library
checked the statement against the journal pages. Its proof
is assumed. No claim on file is required as an input.

## How to verify

Check that the comparison of conditional laws in Section 1
is averaged over positions, that the forms in Section 4
are fixed, and that Section 5 uses independence only after
conditioning or comparing the two digit laws. The
[finite checks](evidence/_index.md) cover the arithmetic
observations, ties, and equality in a finite entropy test.
They do not test an asymptotic equality case.

## Roadmap

The equality restriction is proved under the stated
hypothesis. It leaves the possibility of a nonergodic
empirical law with the indicated decomposition.
