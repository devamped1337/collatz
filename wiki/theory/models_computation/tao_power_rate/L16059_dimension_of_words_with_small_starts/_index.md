---
name: theory/models_computation/tao_power_rate/L16059_dimension_of_words_with_small_starts
desc: |
  A small linear deficit in the binary length of the least
  start lowers the Hausdorff dimension by that same amount
  at the critical parity slope, assuming the rational Subspace
  Theorem. The witnessing starts grow without bound.
tags: []
sources:
  - "P. Corvaja and U. Zannier, On the length of the continued fraction for values of quotients of power sums, finite-place rational Subspace Theorem on p. 741"
id: L16059
statement: |
  Use T(2u)=u, T(2u+1)=3u+2 on positive integers and binary
  logs. For infinite binary words let J_n count ones through
  n letters and let a_n be the least positive start with those
  n departure parities. Put p=log_3 2 and h=H_2(p) for binary
  entropy in bits. Distance is 2^(-r) at common prefix length r.
  For 0<beta<1-p let E require liminf (log a_n)/n<=1-beta
  and either (i) J_n>pn for every n>=1 or (ii) liminf J_n/n>=p.
  For each choice (1-beta)H_2(p/(1-beta))<=dim_H E<=(1-beta)h.
  Assuming the rational Subspace Theorem at infinity, two,
  and three, there is a beta_0 in (0,1-p) such that for
  0<beta<beta_0 both dimensions equal h-beta.
  In that exact range the dimension h-beta holds even imposing
  (i), Bernoulli p limiting frequencies of every finite word,
  and the following tests at infinitely many n. With
  m=n-floor(beta n), require 2^(m-1)<a_n<=2^m and all sites
  from a_n through date n distinct. On every interval of at
  least n^(2/3) of these n departures, all machines below
  make at least 1-p-o(1) fraction errors, uniformly along
  those n. For m=n-floor(n^(1/8)) the set satisfying (i),
  the frequencies, and these tests has dimension h without
  the theorem. Each machine predicts departure parity from
  its state, current site modulo a positive odd d, and the
  first K_2,K_3 significant digits of that site in bases
  two and three respectively, padding on the right with
  zeros. It updates from these inputs and the true bit.
  State count, d, 2^K_2, 3^K_3 are each <=n^(1/64). Widths
  are positive integers. Tables are deterministic and fixed
  on the interval, with arbitrary initial state and no clock.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L14504]
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16059_dimension_of_words_with_small_starts

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16059_dimension_of_words_with_small_starts/_proof|_proof]]: Bias the free letters and weight their forced continuations.
Reserve a long interval for averaging until the prefix is
long enough to pay for the entire suffix. Test prediction
on short blocks using partitions for the leading digits.

[[theory/models_computation/tao_power_rate/L16059_dimension_of_words_with_small_starts/evidence/_index|evidence/]]: Solve the start congruence for every word at a fixed
split. Compare with forward iteration and reconstruct
leading digits using one crossing in each base.

***

**Critical parity words can have unusually small least starts
infinitely often and still resist prediction on every long
interval of those samples.**

## Statement

On positive integers use $T(2u)=u$, $T(2u+1)=3u+2$. Write
$\log=\log_2$, $p=\log_3 2$, and $h=H_2(p)$, where
$H_2(v)=-v\log v-(1-v)\log(1-v)$. Give infinite binary words
distance $2^{-r}$ for a longest common prefix of length $r$.
Write $J_n$ for the number of ones in the first $n$ letters
and $a_n$ for the least positive integer with these departure
parities at dates $0,\ldots,n-1$.

For $0<\beta<1-p$ impose
$$
                \liminf_{n\to\infty}\frac{\log a_n}{n}
                           \le 1-\beta .
$$
Let $E_\beta$ be the set satisfying this condition and the
ballot test $J_t>pt$ for every $t\ge1$. For $G_\beta$ replace
the ballot test by $\liminf_t J_t/t\ge p$. Then
$$
 (1-\beta)H_2\left(\frac p{1-\beta}\right)
 \le \dim_H E_\beta\le \dim_H G_\beta\le (1-\beta)h.          \tag{1}
$$
Assume the rational Subspace Theorem at infinity, two, and
three. There exists $0<\beta_0<1-p$ such that for every
$0<\beta<\beta_0$,
$$
           \dim_H E_\beta=\dim_H G_\beta=h-\beta .            \tag{2}
$$

**Additional tests.** The value in (2) holds inside $E_\beta$
even on requiring every fixed word to have its Bernoulli $p$
limiting frequency, counting overlapping occurrences, and
the following at infinitely many $n$ with $m=n-\lfloor\beta n\rfloor$.

* $2^{m-1}<a_n\le2^m$, and $T^i a_n$ for $0\le i\le n$
  are pairwise distinct.
* On each interval of at least $n^{2/3}$ departures within
  these $n$ steps, each predictor below makes at least
  $1-p-o(1)$ errors as a fraction of the interval. The error
  term tends to zero along these lengths uniformly over
  intervals and predictors.

At each date a predictor sees its state, the current site
modulo a positive odd integer $d$, and the leading $K_b$
significant digits in each base $b=2,3$, padding to the right
by zeros. The widths are positive integers. It predicts the
parity of that site, then updates from these inputs and the
true parity. The state count, $d$, $2^{K_2}$, and $3^{K_3}$
are each at most $n^{1/64}$. The deterministic output and
update tables and initial state may be chosen separately
for each interval. The tables are constant throughout the
interval and have no time input.

**Sublinear deficit.** Without the Subspace Theorem, the set
of ballot words with those frequencies and both additional
tests at infinitely many $n$ with $m=n-\lfloor n^{1/8}\rfloor$
has dimension $h$.

## What it says

The finite starts on one word agree modulo $2^t$ at every
earlier length $t$. They all stay above their respective
initial values at positive dates through the tested length.
In the prediction test the constant guess one attains the
asymptotic error bound on the constructed words.

## What it does not give

The starts in the construction are unbounded. A single
positive integer realizing the infinite word would force
the least starts to stabilize. The proof supplies no such
integer, no exclusion of exceptional integers, and no
sharp threshold for the linear deficit.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14142_relative_counts_past_the_free_parities/_index|L14142]]
counts starts without descent at a given length.
[[theory/models_computation/tao_power_rate/L15468_entropy_in_every_ternary_class/_index|L15468]]
computes dimensions for inverse words at fixed ternary
addresses. Here the forward words must pass at infinitely
many lengths on the same path. Control of the mass at
intermediate lengths is needed for the dimension.

**The search behind "new".** The ledger, theory, research,
and library were searched for Hausdorff dimension, ballot
words, least positive starts, binary deficits, and the lower
limit of the logarithm of the least start per letter.
The comparison is local. No outside priority is claimed.

## Standing

Author-recorded at tier 0. A working text on compression of
parity streams supplied the bounds and the construction.
The GPT-6 card author read that text in full and derived
the covering, prediction, and cylinder estimates here.
No independent verification record is filed.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.** For (2) and its additional tests,
[[theory/models_computation/tao_power_rate/L14504_geometric_gaps_and_continuations/_index|L14504 (1)]]
at tier 0 supplies the continuation estimate for a free
interval of length at least one quarter of the prefix,
with no count restrictions. Its statement and the use
of the Subspace Theorem in its proof were read. The
continuation theorem is used without rederiving it.
Its inherited input is the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|rational Subspace Theorem as stated by Corvaja and Zannier on p. 741]],
at the three indicated places and in fixed dimensions at
least two. The library records the statement as checked.
No effective onset is used.

## How to verify

In the [[theory/models_computation/tao_power_rate/L16059_dimension_of_words_with_small_starts/_proof|proof]]
check the weight on the forced letters and the loss of the
free interval near the end of a stage. The
[[theory/models_computation/tao_power_rate/L16059_dimension_of_words_with_small_starts/evidence/_index|finite checks]]
compare the continuation rule with direct iteration and
test leading digits through boundary crossings.

## Roadmap

The estimates are complete under the stated inputs.
The argument leaves the dimension outside the range of
(2) between the bounds in (1).
