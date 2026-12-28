---
name: theory/models_computation/tao_power_rate/L15471_prediction_with_sublinear_memory
desc: |
  A predictor using sublinearly many bits of memory puts
  exponentially small mass on any one ternary class of
  words near a prescribed slope. For high slopes this
  improves the bound from the length of the interval of
  possible starts. Sharpness there remains open.
tags: []
sources: []
id: L15471
statement: |
  Use binary logarithms and fix 0<p<1/theta, theta=log 3,
  c=p theta, b=2^(-c). For length n forward binary words W
  let K_j count ones in the first j bits and require
  max_{j<=n}|K_j-pj|<=u_n. Prescribe u_n,v_n>=0 both o(n).
  With k=K_n and ones at 0<=i_1<...<i_k<n put
  R=sum_{l=1}^k 2^(i_l) 3^(k-l) mod 3^k.
  A predictor starts in a fixed state, assigns probability
  q in [1-b,b] to a one from date and state, and updates
  deterministically from date, state, and bit. Allow at most
  2^v_n states at any date. Write Q(W) for its word probability.
  Uniformly over predictors and laws supported on the allowed
  words of any fixed count k, H(W given R)+E log Q(W)+cn<=o(n).
  Thus at each k the Q-mass at any one R among the allowed
  words is <=2^(-cn+o(n)).
  From any y in Z_3 use inverse moves 0:z->2z, 1:z->(2z-1)/3
  staying in Z_3. Count words with the same discrepancy test
  in inverse order, without fixing k. Uniformly in y their
  count is <=2^(n F(p)+o(n)), where F(p) is the minimum of
  -p log q-(1-p)log(1-q)-c over q in [1-b,b]. F(p) also bounds
  the Hausdorff dimension at every y of infinite inverse words
  of limiting frequency p in distance 2^(-j) at common prefix
  length j. For p>b, H_2(p)-c<F(p)=(1-p)log(b/(1-b))<1-c,
  with H_2 binary entropy. [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-26T08:47:35Z
updated: 2026-12-26T09:01:02Z
---

# theory/models_computation/tao_power_rate/L15471_prediction_with_sublinear_memory

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15471_prediction_with_sublinear_memory/_proof|_proof]]: Select a law with common entropy rates on large pieces.
Subtraction of two binary integers transports an entropy
deficit between successive pieces. The available number
of high bits determines the next length.

[[theory/models_computation/tao_power_rate/L15471_prediction_with_sublinear_memory/evidence/_index|evidence/]]: Exact tests of the binary cuts and of subtraction
with a predictor that changes with the date and state.

***

**Even with one fixed trit record, a predictor with
sublinear memory has mean log loss at least $cn$ bits
up to sublinear error.**

## Statement

Use $T(2z)=z$, $T(2z+1)=3z+2$ and binary logarithms. Set
$$
 \theta=\log 3,\qquad 0<p<1/\theta,\qquad c=p\theta,
 \qquad a=1-c,\qquad b=2^{-c}.
$$
Fix $p$ and two nonnegative sequences $u_n,v_n=o(n)$.
On binary words $W$ of length $n$ let $K_j$ count the ones
in the first $j$ positions and impose
$$
                 \max_{0\le j\le n}|K_j-pj|\le u_n.
 \tag{1}
$$
In forward order let $k=K_n$ and write the one positions
as $0\le i_1<\cdots<i_k<n$. Write $[x]_m$ for the least
nonnegative residue modulo $m$. Define
$$
 P(W)=\sum_{\ell=1}^k 2^{i_\ell}3^{k-\ell},\qquad
 R_W=[P(W)]_{3^k}.
$$

At each date a predictor assigns probability $q\in[1-b,b]$
to a one and $1-q$ to a zero. The date and current state
determine $q$. The date, state, and bit determine the next
state. Allow a fixed initial state and at most $2^{v_n}$
states at any date. The rules may depend on $n$. Let $Q(W)$
be the product of the probabilities assigned to the successive
bits in forward order.

Uniformly in the predictor, the count $k$, and any law
supported on words satisfying (1) with this count,
$$
             H(W\mid R_W)+\mathbb E\log Q(W)+cn\le o(n).
 \tag{2}
$$
In particular the sum of $Q(W)$ over these allowed words
with a specified $R_W$ is at most $2^{-cn+o(n)}$, uniformly
in the class.

From any $y\in\mathbb Z_3$ read in inverse order with moves
$0:z\mapsto2z$ and $1:z\mapsto(2z-1)/3$. Require every
state to lie in $\mathbb Z_3$. Put
$$
 F(p)=\min_{1-b\le q\le b}
       \bigl(-p\log q-(1-p)\log(1-q)-c\bigr).
$$
The number of length $n$ inverse words satisfying (1) in
that order, over all counts, is at most $2^{nF(p)+o(n)}$
uniformly in $y$. At every $y$, $F(p)$ also bounds the
Hausdorff dimension of infinite inverse words with
$K_j/j\to p$, for distance $2^{-j}$ at common prefix length
$j$.

Write $H_2$ for binary entropy and let $p_0$ be the unique
positive solution of $p_0 3^{p_0}=1$. For $p>p_0$,
$$
           H_2(p)-c<F(p)=(1-p)\log\frac b{1-b}<1-c.
 \tag{3}
$$

## What it says

For $1-b\le p\le b$ the constant prediction $q=p$ gives
$F(p)=H_2(p)-c$. This includes $1/2\le p\le p_0$.
Above $p_0$, (3) improves strictly on counting the possible
binary starts in a short interval. A predictor may also
use the last $o(n)$ bits, or any deterministic summary
within the state bound. Inequality (2) charges its actual
logarithmic loss on the given law.

## What it does not give

The bound gives no matching dimension at high slopes.
When $1-p>b$ even the constant choice $q=p$ is unavailable.
A prescribed total count alone does not imply (1). The
mass estimate leaves open predictors with a linear number
of bits of memory and gives no descent result for an
individual orbit.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14302_entropy_at_one_target/_index|L14302]]
bounds entropy using one-bit marginals and, for a larger
range, pair information. Here the support obeys (1), and
prediction may use the whole past through the state.
[[theory/models_computation/tao_power_rate/L15041_inverse_words_of_bounded_discrepancy/_index|L15041]]
gives dimension results for bounded discrepancy at each
unit and for limiting frequency at almost every unit.
The upper bound here allows unbounded discrepancy and
exceptional roots.
[[theory/g2_divergence/L15090_superlogarithmic_prediction_errors/_index|L15090]]
counts prediction mistakes on a single path. The quantity
here is probability assigned to a class of paths.

**The search behind "new".** On 2026-12-26 the ledger,
theory, research, and library Markdown pages were searched
for sequential predictors, sublinear memory, subexponentially
many states, ternary classes, cross entropy, inverse words,
bounded discrepancy, binary prefix dimension, $p3^p$, and
the digits $0.54780$. The comparison is with the corpus.
No outside priority search was made.

## Standing

Author-recorded at tier 0. An Astra writer gave the
prediction argument and its applications in a working
text. A second Astra reader, separate from the writer and
the card author, checked the extremal argument, the bit
comparison, the successive lengths, and the exponent.
The card author (Astra) read and derived these arguments,
using a maximal norm to select common rates and a finite
alphabet compactness argument for the comparison. No
independent verification record is filed.

**Dependency roles.** The proof uses finite entropy
identities and the integer action of $T$. It takes no
input from the claims compared above. It uses neither
a lower bound on inverse counts nor a separation theorem.

## How to verify

In the [[theory/models_computation/tao_power_rate/L15471_prediction_with_sublinear_memory/_proof|proof]]
check that the predictor has a fixed entering state on
every piece. Keep the trit weight strictly below one until
the entropy loss has been bounded. Compare the lengths
before dividing the successive deficits. The
[[theory/models_computation/tao_power_rate/L15471_prediction_with_sublinear_memory/evidence/_index|finite checks]]
test subtraction on independent inputs and the formulas
used to append a block.

## Roadmap

[[theory/models_computation/tao_power_rate/L15501_power_sums_under_prefix_restrictions/_index|L15501]]
bounds sums of powers over classes for some slopes above
$p_0$. Those estimates allow exceptional classes.

Above $p_0$ the constant choice $q=b$ loses the binary
relative entropy of $p$ against $b$. Removing that loss
would require more information than the one-bit estimate
gives on deterministic input.
