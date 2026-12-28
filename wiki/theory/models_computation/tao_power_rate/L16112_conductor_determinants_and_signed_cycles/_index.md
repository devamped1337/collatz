---
name: theory/models_computation/tao_power_rate/L16112_conductor_determinants_and_signed_cycles
desc: |
  The product of normalized character determinants has one
  explicit factor per nonzero integer cycle. Paired estimates
  continue it up to the critical surface. Removing the trivial
  poles on one positive slice tests uniqueness of the positive cycle.
tags: []
sources: []
id: L16112
statement: |
  On the integers take T(2x)=x, T(2x+1)=3x+2. For every e>=1
  coprime to 6 take the complex space V_e with basis d_r indexed
  by r of exact order e in Q/Z, halving in the subgroup of odd
  order. Put P d_r=d_(r/2), Q d_r=exp(2 pi i (r/2)) d_(3r/2),
  L=P+uQ, z,u complex. For a length n>=1 binary word w with
  k ones at 0<=j_1<...<j_k<n, put S=sum_i 3^(k-i)2^(j_i),
  D=2^n-3^k and c_e(S)=sum_(ord r=e) exp(2 pi i r S).
  Then tr(L^n on V_e) is the sum of u^k c_e(S) over words with e dividing D.
  Summing tr(L^n-P^n) over e gives the sum over nonzero integer
  fixed points of T^n of u^k |D| for their departure words.
  For each nonzero integer cycle C counted once, let l be its
  least period, k its odd count and s its sign. Then
  Z=product_e det(I-zP)/det(I-zL) on the blocks equals
  product_C ((1-3^k u^k z^l)/(1-2^l u^k z^l))^s, as a formal
  series in z over Z[u] and absolutely for
  |z| max(2+2|u|,1+3|u|)<1. Write h=log_3 2.
  The paired cycle product continues Z meromorphically to
  |z| |u|^h<1/2, with no common zero and pole component.
  The 2^l surface of a positive (negative) cycle lies inside
  exactly at 0<|u|<1 (|u|>1), the 3^k surface exactly at
  0<|u|<1/3 (|u|>1/3). The following are equivalent.
  (i) The only positive cycle is {1,2}. (ii) On that domain
  with |u|<1/3, Z is (1-3uz^2)/(1-4uz^2) times a nowhere-zero
  holomorphic function. (iii) For some, equivalently every,
  real 0<u<1/3, the Taylor series at zero of (1-4uz^2) Z(z,u)
  has radius at least u^(-h)/2. [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16112_conductor_determinants_and_signed_cycles

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16112_conductor_determinants_and_signed_cycles/_proof|_proof]]: Character orthogonality detects integer fixed points.
Summing their logarithmic cycle errors controls the paired
product. A nonreal pole on the first additional positive
circle survives any cancellation with the trivial factor.

[[theory/models_computation/tao_power_rate/L16112_conductor_determinants_and_signed_cycles/evidence/_index|evidence/]]: Check phase multisets in powers of finite blocks.
Sum Ramanujan terms at every divisor and compare
periodic sites with the signed cycle product.

***

**A product of finite determinants separates the signs of
integer cycles. Below $|u|=1/3$ only positive cycles can
contribute to its divisor in the critical domain.**

## Statement

Use $T(2x)=x$, $T(2x+1)=3x+2$ on the integers. Let $V_e$ have
basis $d_r$ indexed by the elements of exact order $e$ in
$\mathbb Q/\mathbb Z$, where $e\ge1$ is coprime to six.
Write $\chi(r)=\exp(2\pi i r)$ and halve in the subgroup of
odd order. On each complex block put
$$
 P d_r=d_{r/2},\qquad Q d_r=\chi(r/2)d_{3r/2},\qquad L=P+uQ.
$$
Take $u,z\in\mathbb C$. For a binary word $w$ of length $n\ge1$
with ones at $0\le j_1<\cdots<j_k<n$ put
$$
 D=2^n-3^k,\quad S=\sum_{i=1}^k 3^{k-i}2^{j_i},\quad
 c_e(S)=\sum_{\operatorname{ord}(r)=e}\chi(rS).
$$

**(a)** The trace of $L^n$ on $V_e$ is the sum of $u^k c_e(S)$
over all these words with $e\mid D$. The sum over $e$ of the
traces of $L^n-P^n$ has finite support and equals
$$
 \sum_{x\ne0,\ T^n x=x} u^{k(x)} |2^n-3^{k(x)}|,
$$
where $x$ runs over integers and $k(x)$ counts odd departures
in $n$ steps.

**(b)** Count each nonzero integer cycle $C$ once. Write
$\ell,k,s$ for its least period, odd count in that period,
and sign. Then
$$
 Z(z,u)=\prod_e\frac{\det(I-zP|_{V_e})}{\det(I-zL|_{V_e})}
       =\prod_C\left(\frac{1-3^k u^k z^\ell}
                            {1-2^\ell u^k z^\ell}\right)^s .
$$
This holds formally in $z$ with coefficients in $\mathbb Z[u]$
and with absolute convergence when
$|z|\max(2+2|u|,1+3|u|)<1$.

**(c)** For $h=\log_3 2$ the paired cycle product continues $Z$
meromorphically to
$$
 \mathcal D=\{(z,u): |z|\,|u|^h<1/2\}.
$$
No zero component cancels a pole component. On the indicated
surface the following conditions give membership in $\mathcal D$.

| Surface | Positive cycle | Negative cycle |
| --- | --- | --- |
| $2^\ell u^k z^\ell=1$ | $0<\lvert u\rvert<1$ | $\lvert u\rvert>1$ |
| $3^k u^k z^\ell=1$ | $0<\lvert u\rvert<1/3$ | $\lvert u\rvert>1/3$ |

**(d)** The following are equivalent.

- The only positive cycle is $\{1,2\}$.
- On $\mathcal D$ with $|u|<1/3$, $Z$ is
  $(1-3uz^2)/(1-4uz^2)$ times a nowhere-zero holomorphic function.
- For some real $0<u<1/3$, equivalently for every such $u$, the
  Taylor series in $z$ at zero of $(1-4uz^2)Z(z,u)$ has radius
  at least $u^{-h}/2$.

## What it says

The factor for a cycle is a ratio. The closeness of its
two monomials measures the logarithmic error in the cycle
equation. Summing these errors over cycles gives convergence
even without a separate bound on how well powers of two
and three can approximate one another.

## What it does not give

The finite-block product is used near zero. Its convergence
on the larger domain is not asserted. Meromorphic continuation
does not establish the radius in (d). A zero and a pole can
meet on a fixed slice, so the one-slice criterion requires
its own argument.

## What was on file and what is new

[[theory/g0_cycles/L13571_phase_bound_equivalences/_index|L13571]]
detects integral words by additive characters.
[[theory/g0_cycles/L1146_rotation_collision_geometry/_index|L1146]]
groups characters by order. The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/ideal_relation/conductor_trace_cancellation|conductor trace argument]]
already splits fixed-weight sums. The
[[theory/g2_divergence/zeta/L269_realized_zeta_atomicity/_index|realized zeta function]]
uses accelerated words. Here all conductors enter one
normalized determinant product, with a divisor and a
positive-slice criterion for the signed shortcut system.

**Search scope.** The ledger, research paths, and library
index were compared for conductor traces, Ramanujan sums,
cycle zeta functions, and spectral determinants. This is a
corpus comparison. No outside priority is claimed.

## Standing

Proved, tier 0. The statement and determinant construction
come from working notes on Collatz operators. The card author
(GPT-6) reconstructed the trace, product, and slice arguments
and derived the harmonic estimate for the paired logarithms.
No independent verification record is filed here.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.** No other claim is used. The count of
periodic points and the continuation estimate are proved
directly.

## How to verify

In the [proof](_proof.md) check the order of the two branch
actions, removal of the all-even word, summation of the paired
logarithms, and survival of a pole off the real axis.
The [[theory/models_computation/tao_power_rate/L16112_conductor_determinants_and_signed_cycles/evidence/_index|finite checks]]
compare block traces and the two series coefficient by coefficient.

## Roadmap

The remaining radius question in (d) is equivalent to
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|uniqueness of the positive cycle]].
