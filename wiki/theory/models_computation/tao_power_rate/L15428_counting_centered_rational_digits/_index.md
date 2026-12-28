---
name: theory/models_computation/tao_power_rate/L15428_counting_centered_rational_digits
desc: |
  Count rational shifts with bounded denominator exponent and
  a prescribed number of nonzero centered digits. The count
  is eventually polynomial, with an effective starting bound.
  In base four thirds the first relative correction is explicit
  when the support size is small compared with the exponent.
tags: []
sources: []
id: L15428
statement: |
  Fix coprime integers A>D>=2, beta=A/D. For q in Z[1/D]
  let u_i=A^(-i) times the representative of D^i q mod A^i
  in [-A^i/2,A^i/2), reducing denominators by inversion.
  Put c_i=A u_(i+1)-D u_i for i>=0. These are integers,
  eventually zero, and q=sum_i c_i beta^i/D.
  For integer B,K>=0 let N(B,K) count q with D^B q integral
  and exactly K nonzero c_i, and N_le(B,K) count at most K.
  Put R=max(log_D A, log_beta A). For each K, N(B,K) agrees
  with an effectively computable polynomial in B of degree K
  and leading coefficient (A-1)^K/K! for B>=C R^K, with C
  effective depending only on A,D. For 1<=K=o(B) both counts
  are (A-1)^K binom(B,K) (1+O(K/B)). For all B and all large
  K, ln N_le=K ln(1+B/K)+O(K) and is of order
  K(1+ln(1+B/K)), uniformly in B. For A=4,D=3,
  N(B,1)=3B and N(B,2)=9 binom(B,2)+min(B,2) for all B.
  For 1<=K=o(B) in that base,
  N(B,K)/(3^K binom(B,K))=1+2K(K-1)/(9B(B-K+1))+O((K/B)^3).
  At that base, for odd-denominator rational x, put
  r_i=4^i u_i and use shortcut T(2v)=v, T(2v+1)=3v+2.
  Starts x+q and x+3^(-i)r_i agree in their first 2i parities.
  If i of them are odd the displacement after 2i steps equals
  X_i=(3/4)^i q-u_i, and c_i=3X_i-4X_(i+1).
  [map: rational digits and shortcut T]
status: proved
tier: 0
depends_on: [L15427]
created: 2026-12-26T08:01:51Z
updated: 2026-12-26T08:20:03Z
---

# theory/models_computation/tao_power_rate/L15428_counting_centered_rational_digits

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15428_counting_centered_rational_digits/_proof|_proof]]: Prefixes and integer tails parametrize shifts. Backward
divisibility bounds the tail lengths and the grids of the
step functions. Enumerating zero runs gives the polynomial.
Two short tail counts give the four-thirds correction.

[[theory/models_computation/tao_power_rate/L15428_counting_centered_rational_digits/evidence/_index|evidence/]]: Compare backward integer tails and forward modular reduction
for centered digits. Check exact counts and balanced shortcut
displacements.

***

**For a fixed number of nonzero digits, the exact number of shifts
is eventually a polynomial in the denominator exponent. At base
$4/3$ the leading term has no relative correction of order $K/B$.**

## Statement

Fix coprime integers $A>D\ge2$, $\beta=A/D$, $\lambda=D/A$.
For $q\in\mathbb Z[1/D]$ and $i\ge0$ put
$$
 u_i=A^{-i}[D^i q]_{A^i}^{\pm},\qquad
 c_i=A u_{i+1}-D u_i,\qquad S(q)=\{i\ge0:c_i\ne0\}.
$$
Use the representative in $[-A^i/2,A^i/2)$, reducing denominators
by inversion modulo $A^i$. Then $u_0=0$, the $c_i$ are integers,
$S(q)$ is finite and $q=D^{-1}\sum_i c_i\beta^i$.

For integers $B,K\ge0$ put
$$
 N(B,K)=\#\{q:D^B q\in\mathbb Z,\ |S(q)|=K\},\qquad
 N_{\le}(B,K)=\sum_{k=0}^K N(B,k).
$$
All implied constants may depend on $A,D$.

**Polynomial.** Put $R=\max(\log_D A,\log_\beta A)$. For each $K$,
$N(B,K)$ agrees with an effectively computable polynomial of degree
$K$ and leading coefficient $(A-1)^K/K!$ for $B\ge C R^K$, with
$C$ effective depending only on $A,D$.

**Uniform counts.** For $1\le K=o(B)$,
$$
 N(B,K)=(A-1)^K\binom BK(1+O(K/B)),\qquad
 N_{\le}(B,K)=(A-1)^K\binom BK(1+O(K/B)).
$$
For all $B\ge0$ and all sufficiently large $K$,
$$
 \ln N_{\le}(B,K)=K\ln(1+B/K)+O(K),\qquad
 \ln N_{\le}(B,K)\asymp K(1+\ln(1+B/K)).
$$
In particular there are $\exp(\Theta(K))$ integers with at most
$K$ marks over all magnitudes together.

**Four thirds.** When $A=4,D=3$ we have for every $B$
$$
 N(B,1)=3B,\qquad N(B,2)=9\binom B2+\min(B,2).
$$
For $1\le K=o(B)$ the exact count satisfies
$$
 \frac{N(B,K)}{3^K\binom BK}
    =1+\frac{2K(K-1)}{9B(B-K+1)}+O((K/B)^3).
$$

**Shortcut interpretation.** At this base put $r_i=4^i u_i$,
$X_i=(3/4)^i q-u_i$. Use $T(2v)=v$, $T(2v+1)=3v+2$ on rationals
of odd denominator, using parity modulo two. For each such $x$,
the starts $x+q$ and $x+3^{-i}r_i$ agree in their first $2i$
departure parities. If exactly $i$ are odd, then
$$
 T^{2i}(x+q)-T^{2i}(x+3^{-i}r_i)=X_i,\qquad
 c_i=3X_i-4X_{i+1}.
$$
The second identity always holds.

## What it says

The size of a shift is unrestricted. The denominator must divide
$D^B$, even when $D$ is composite. Some marks may come after the first
$B$ digits. Integer tails give all the terms below
the leading binomial contribution. At base $4/3$ the middle odd
count $i$ is the mean under uniform input modulo $4^i$, which is
why this base occurs in the parity calculation.

## What it does not give

The count concerns the centered rule, with a fixed convention at
ties. It does not bound how often a specified shift occurs on one
orbit. The polynomial threshold is an upper bound. The relative
expansion for $4/3$ requires $K=o(B)$ and applies to the exact count.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14694_low_frequency_window_digits_are_carries/_index|L14694]]
identifies carries of $4^i$ modulo $3^i$ in a low-frequency
window. Here one reduces $3^i q$ modulo $4^i$ and counts the
shifts themselves.
[[theory/g2_divergence/L13545_path_cost_negative_base_weight/_index|L13545]]
uses a different, negative-base weight for path cost. The count
here tracks the entire support of a centered rational expansion
including the part after the denominator has cleared.

**The search behind "new".** On 2026-12-26 I checked the ledger,
theory, research and library for centered digits, rational bases,
digit support, digit weight, sparse shifts, $N(B,K)$, the binomial
term and the two orders of $3^i,4^i$ in the carry rule. I found
no matching polynomial count there. This is a local comparison.
No external priority claim is made.

## Standing

Author-recorded, tier 0. The source was an Astra argument on
rational shifts and their centered digits. An Astra reader with
prior exposure to related questions examined the counting argument
independently of the writer and of me, taking the covering estimate
as input. I am the Astra author of this card. I rederived those
arguments, worked out the effective exponential bound on the
polynomial threshold and wrote the displacement identity explicitly.
The source reading did not cover those additions. The external
comparisons on the linked cards are not used here. No independent
verification tier is claimed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L15427_covering_arbitrary_phase_targets/_index|L15427]]
bounds the number of integer tails exponentially in their number of
marks. This is used for uniform estimates as $K$ grows.
Polynomiality and its effective starting bound use only the finite
backward enumeration.

## How to verify

Read the [proof](_proof.md) and run the
[exact checks](evidence/_index.md). The latter construct integer
tails backwards and recover the digits independently by modular
reduction. They include both endpoints of the half-open convention.

## Roadmap

The generating function gives higher coefficients at each fixed
$K$. A useful further question is the count for $K$ comparable to
$B$, where the small-tail expansion need not be accurate.
