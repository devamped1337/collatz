---
name: theory/models_computation/tao_power_rate/L15501_power_sums_under_prefix_restrictions
desc: |
  At a fixed count, restricting the prefix discrepancy
  changes the power sums of ternary class sizes. The mean
  gives the sharp second moment exponent through 0.59002
  above one half. A largest class may still be exceptional.
tags: []
sources: []
id: L15501
statement: |
  In bits fix theta=log 3, 0<p<1/theta, c=p theta,
  alpha=H_2(p), and 1<q<infinity with q(2p-1)^2<=1-c.
  Fix u_n>=0 with u_n=o(n). Take any set A of forward
  length n binary words with exactly k ones and prefix
  counts K_j satisfying |K_j-pj|<=u_n for all 0<=j<=n.
  For ones at 0<=i_1<...<i_k<n put
  P=sum_{l=1}^k 2^(i_l) 3^(k-l). Let N_v count words
  of A with P=v mod 3^k. Uniformly over k and A,
  sum_v N_v^q<=2^(n(q alpha-(q-1)c)+o(n)).
  For any fixed s>0 the fraction of the 3^k classes with
  N_v>=2^(n(alpha-c+s)) is at most 2^(-qsn+o(n)).
  The log of the sum is n(q alpha-(q-1)c)+o(n) whenever
  log |A|=alpha n+o(n), in particular for the full allowed
  set at k nearest to pn when u_n tends to infinity.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L15471]
created: 2026-12-26T08:56:36Z
updated: 2026-12-26T09:01:02Z
---

# theory/models_computation/tao_power_rate/L15501_power_sums_under_prefix_restrictions

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15501_power_sums_under_prefix_restrictions/_proof|_proof]]: A binary comparison pays for the order of the moment
by increasing the cost of relative entropy. Apply it
to successive blocks and weight the classes by their
contributions to the power sum.

[[theory/models_computation/tao_power_rate/L15501_power_sums_under_prefix_restrictions/evidence/_index|evidence/]]: Exact checks of the sufficient condition, a grid of
independent bit laws, and the entropy of the law that
gives the power sum.

***

**Controlling all prefix counts gives the mean exponent
for moments even where a bound on the largest class falls
short.**

## Statement

Use $T(2z)=z$, $T(2z+1)=3z+2$, binary logarithms, and
binary entropy $H_2$. Fix
$$
 \theta=\log 3,\qquad 0<p<1/\theta,\qquad
 c=p\theta,\qquad \alpha=H_2(p),\qquad 1<q<\infty.
$$
Assume
$$
                       q(2p-1)^2\le1-c.
 \tag{1}
$$
Prescribe $u_n\ge0$ with $u_n=o(n)$. Take any set
$\mathcal A$ of forward binary words of length $n$ with
exactly $k$ ones. In each word require the number $K_j$ of
ones in the first $j$ bits to satisfy $|K_j-pj|\le u_n$
for $0\le j\le n$. For ones at $0\le i_1<\cdots<i_k<n$ put
$$
 P(W)=\sum_{\ell=1}^k 2^{i_\ell}3^{k-\ell},\qquad
 N_v=\#\{W\in\mathcal A:P(W)\equiv v\pmod{3^k}\}.
$$
Uniformly over $k$ and $\mathcal A$,
$$
                \sum_{v\bmod 3^k} N_v^q
                 \le 2^{n(q\alpha-(q-1)c)+o(n)}.
 \tag{2}
$$
For fixed $s>0$ the fraction of these classes with
$N_v\ge 2^{n(\alpha-c+s)}$ is at most $2^{-qsn+o(n)}$.

If $\log|\mathcal A|=\alpha n+o(n)$ then the log of the
sum in (2) is $n(q\alpha-(q-1)c)+o(n)$. This holds for
the full allowed set with $k$ nearest to $pn$ and
$u_n\to\infty$.

## What it says

Condition (1) holds for $q=2$ on $[1/2,0.59002]$ and
for $q=3$ on $[1/2,0.58111]$. It allows some $q>1$ at
every $0<p<1-\theta/4$ since then $(2p-1)^2<1-c$.
At any fixed order, (1) also imposes a lower bound on $p$.

## What it does not give

The size premise is essential for the stated sharpness
argument. In a sparse family the exponent may be smaller.
A bound on a fixed moment still allows exceptional classes.
The estimate neither rules out a specified infinite inverse
path nor decides whether any positive orbit escapes.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14046_power_sums_of_ternary_offsets/_index|L14046]]
gives the exponent with only the final count fixed.
Its offset is $2^{-n}P$ modulo $3^k$, a permutation of
the classes. For $1/2<p\le0.59002$ its second moment
exponent is $2-c$, strictly above $2\alpha-c$ here.
[[theory/models_computation/tao_power_rate/L14051_moments_and_deviations_of_inverse_levels/_index|L14051]]
studies moments of weighted sums over counts.

Where [[theory/models_computation/tao_power_rate/L15471_prediction_with_sublinear_memory/_index|L15471]]
allows constant prediction $p$, its class bound already
gives (2) by multiplying the total count by the maximum
class size to power $q-1$. Here $p=4/7$ works for orders
two and three even though $p3^p>1$.

**The search behind "new".** On 2026-12-26 the ledger,
theory, research, and library Markdown pages were searched
for L14046, power sums of ternary offsets, prefix discrepancy,
restricted moments, profile moments, $q(2p-1)^2$, and the
digits $0.59002$, $0.58111$, and $0.603759$. The comparison
is with the corpus only. No outside priority search was made.

## Standing

Author-recorded at tier 0. An Astra writer gave the moment
estimate and a proof by integer carries in a working text.
A second Astra reader, separate from the writer and the
card author, checked that argument, including the order
condition and the size premise. The card author (Astra)
derived the bit estimate and the moment argument, using
binary representatives for the successive cuts. No
independent verification record is filed.

**Dependency roles.** The tier 0
[[theory/models_computation/tao_power_rate/L15471_prediction_with_sublinear_memory/_proof|proof of L15471]]
gives the conditional comparison by binary subtraction and
the integer identities at the cuts. Here the coefficient
on relative entropy changes. The comparison with L14046
uses its statement only for context.

## How to verify

In the [[theory/models_computation/tao_power_rate/L15501_power_sums_under_prefix_restrictions/_proof|proof]]
check the conjugate exponents and the factor on the
relative entropy. Keep the order fixed through the limit.
The [[theory/models_computation/tao_power_rate/L15501_power_sums_under_prefix_restrictions/evidence/_index|finite checks]]
test the bit inequality, the order condition, and the
choice of law on a small family.

## Roadmap

It remains to find the sharp range of orders above the
slope where $p3^p=1$. The argument uses a sufficient
one-bit inequality.
