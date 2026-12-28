---
name: theory/models_computation/tao_power_rate/L16094_critical_syracuse_characters
desc: |
  At prescribed duration near the critical slope, primitive
  characters of the Syracuse offset have power decay, even
  after revealing gap pair totals. The binary characters of
  its canonical residue also decay below a linear cutoff.
tags: []
sources: []
id: L16094
statement: |
  Let g_1,...,g_n be a uniform positive composition of l>=n>=1,
  s_i its partial sums, U the least nonnegative residue of
  sum_i 3^(i-1) 2^(-s_i) mod 3^n. Put e(x)=exp(2 pi i x),
  lambda=log_2 3, alpha=1/lambda,
  D=min(n,n^2/(1+abs(l-lambda n))^2).
  For an absolute c>0 put R(x)=(1+x)^(-c).
  For each fixed kappa>0 and 0<sigma<lambda, uniformly for
  kappa n<=r<=n and 3 not dividing h, or 1<=a<=(lambda-sigma)n
  and 1<=k<2^a, the means of e(hU/3^r) and e(kU/2^a)
  respectively are O(R(D)), with constants depending on
  kappa,sigma. At r=n the same bound holds for the average
  modulus of the conditional mean given consecutive disjoint
  gap pair sums and any final singleton, or given the counts
  in the floor(D/8) pairs of bits before the final one and
  the entire earlier prefix (ones at the s_i). Fix h first.
  For independent geometric(alpha) gaps of mass
  alpha (1-alpha)^(g-1), multiply the conditional bound's
  left side at r=n by Pr(s_n=l), using floor(n/8) bit pairs
  in the second test. Uniformly in h prime to three, the
  maximum over l is O(n^(-1/2) R(n)) and the sum over l is
  O(R(n)). [map: geometric Syracuse offset]
status: proved
tier: 0
depends_on: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16094_critical_syracuse_characters

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16094_critical_syracuse_characters/_proof|_proof]]: Pair swaps bound the transform by the number of carries.
Reversing a path near a small residue exchanges two walks.
Estimates from the two ends give a square in the recurrence
for the expected carry weight.

[[theory/models_computation/tao_power_rate/L16094_critical_syracuse_characters/evidence/_index|evidence/]]: Toggle occupied positions and recompute the exact phase.
Test both reverse paths on exhaustive short count tails,
including a binary tie and a ternary valuation of one.

***

**A prescribed number of halvings still allows power decay at
the bias where the mean logarithmic drift vanishes.**

## Statement

Let $n\ge1$ and $\ell\ge n$ be integers. Draw a uniform composition
of $\ell$ into $n$ positive integers $g_i$. Write
$$
 s_i=\sum_{u=1}^i g_u,\qquad
 U=\left(\sum_{i=1}^n3^{i-1}2^{-s_i}\bmod 3^n\right),
 \qquad e(x)=\exp(2\pi i x).
$$
Invert two modulo $3^n$ and take the representative $0\le U<3^n$.
Set
$$
 \lambda=\log_2 3,\qquad \alpha=1/\lambda,\qquad
 D=\min\{n,n^2/(1+|\ell-\lambda n|)^2\}.
$$
There exists an absolute $c>0$ such that, writing $R(d)=(1+d)^{-c}$,
for fixed $\kappa>0$ and $0<\sigma<\lambda$,
$$
 \begin{aligned}
 |\mathbb E e(hU/3^r)|&\ll_\kappa R(D)
      &&(\kappa n\le r\le n,\ 3\nmid h),\\
 |\mathbb E e(kU/2^a)|&\ll_\sigma R(D)
      &&(1\le a\le(\lambda-\sigma)n,\ 1\le k<2^a).
 \end{aligned}                                                   \tag{1}
$$
The indices and frequencies are integers. At $r=n$ set
$$
 M(h,\ell)=\mathbb E\left|\mathbb E(e(hU/3^n)\mid\mathcal G)\right|
$$
for either of the following observations $\mathcal G$.

- Read $g_1+g_2,g_3+g_4,\ldots$ and the last gap if $n$ is odd.
- Form a bit string of length $\ell$ with ones exactly at the $s_i$.
  Read the counts in $N$ consecutive disjoint pairs immediately
  before the last bit and every bit preceding these pairs.

For $N=\lfloor D/8\rfloor$ one has $M(h,\ell)\ll R(D)$ uniformly
for $3\nmid h$, with $h$ chosen before the observation.

Let $P_\alpha(\ell)$ be the probability of $s_n=\ell$ for
independent gaps of mass $\alpha(1-\alpha)^{g-1}$ on $g\ge1$.
For either observation, now using $N=\lfloor n/8\rfloor$,
uniformly for $3\nmid h$,
$$
 \sup_{\ell\ge n}P_\alpha(\ell)M(h,\ell)\ll n^{-1/2} R(n),
 \qquad
 \sum_{\ell\ge n}P_\alpha(\ell)M(h,\ell)\ll R(n).                 \tag{2}
$$

## What it says

For $\ell=\lambda n+O(\sqrt n)$ both bounds in (1) are powers of
$n^{-1}$. For example, at each allowed $a$, the variation distance
of $U\bmod 2^a$ from uniform is $O_\sigma(2^{a/2}R(D))$ by Parseval
and Cauchy–Schwarz. The power comes from comparing two walks at a
small phase reached by a nonzero carry. Reading the last part
backwards interchanges binary and ternary denominators.

## What it does not give

The conditional bound averages over the observations. It does not
control every possible value of the observation or prove any descent
claim for a specified integer orbit.

## What was on file and what is new

The ledger search covered primitive Fourier decay, geometric gaps,
prescribed totals, and the Syracuse offset. L15366 uses fair bits.
L15435 treats density moments, and L15476 and L15480 give estimates
in a lower bias range. Here the total can be fixed at the critical
slope, and the estimate allows both observations above. This
comparison concerns the corpus only.

## Standing

A GPT-6 card author read the working argument for critical characters
and derived the proof here, including the two directions of reversal
and the completion to binary characters. This is an author record.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.** No other claim is required. The probability
estimates use independent bounded increments, binomial masses,
and elementary stopping arguments.

## How to verify

In the [proof](_proof.md) check which end of a pair determines
a carry, which parameter stays fixed during reversal, and which
increments remain free to realize a total. Then check the estimate
summed over all possible dates before applying the induction.
Run both modes of the [exact tests](evidence/_index.md).

## Roadmap

The exponent is unspecified. A matching lower bound at zero drift
remains open here.
