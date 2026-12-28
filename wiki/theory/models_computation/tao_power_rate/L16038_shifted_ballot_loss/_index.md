---
name: theory/models_computation/tao_power_rate/L16038_shifted_ballot_loss
desc: |
  Shifting the terminal gap total and testing overlapping
  windows gives a common lower bound for the deficit in
  the three-lift Krasikov–Lagarias inequalities, two
  one-trit increments, and the loss of finite tables.
  The exponential rate need not be optimal.
tags: []
sources: []
id: L16038
statement: |
  Put theta=log_2 3, p=1/theta, a=-log_2(1-p),
  I=ln 3+ln p+(theta-1)ln(1-p). For independent positive
  gaps of law 2^(-g) let H_i be their partial sums,
  Y_j=sum_(i=1)^j 3^(i-1)2^(-H_i), R_j(v)=3^j Pr(Y_j=v
  mod 3^j), D_j=int R_j ln R_j for ternary Haar probability,
  R_0=1. Let gamma_k be the supremum of exponents in the
  three-lift inequalities (1) below. There exists an absolute
  C>0 such that with B_k=exp(-Ik) k^(-a-1/2) (ln k)^(-C),
  each of 1-gamma_k, ||R_k-R_(k-1)||_1 and D_k-D_(k-1)
  is >> B_k for all sufficiently large k. For odd positive
  x use U(x)=oddpart(3x+1). Suppose h>=0 on positive odds
  has the form f(y mod 2^(b+1)3^k Q,log_2 y mod P)+o(1)
  at infinity, with integers b,k>=0, Q>=1 coprime to 6,
  P>0, and f continuous in phase and nonzero on some odd
  class. If sum_(x>1,U(x)=y) (y/x) h(x)>=(1-delta)h(y)
  for all large odd y, 0<=delta<=1, then
  delta>=2^(-k)/(18(b+1)) and (1-delta)^(b+k+1)
  <=1-||R_(k+1)-R_k||_1/2. For all sufficiently large k
  also delta >> k B_k/(b+k), uniformly in b,Q,P,f.
  [map: odd returns of shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16038_shifted_ballot_loss

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16038_shifted_ballot_loss/_proof|_proof]]: Exclude competing prefixes near the floor of a centered
walk, lower its endpoint by about log base two of the
depth, and bound the resulting density by cutting at a
maximum. Test the rare event on overlapping dates.

[[theory/models_computation/tao_power_rate/L16038_shifted_ballot_loss/evidence/_index|evidence/]]: Enumerate shifted lists and their competitors at bounded
totals. Test the three-lift reduction and refreshment of
ternary residues after reading binary digits.

***

**Overlapping trials give the same power of the trit depth in
the loss of the finite program and in the change of the offset
law when one trit is added.**

## Statement

Use the notation above. Lift shallower functions by reduction
of their arguments. All integrals and norms on the ternary
integers use Haar probability, and $0\ln 0=0$. No gap total is
included in the observation defining $R_j$.

For $k\ge2$ let $E_k$ comprise the residues $m\bmod 3^k$ with
$m\equiv2\bmod3$. For $c>0$ on $E_k$ let $\underline c$ on
$E_{k-1}$ be its minimum on the three lifts. Take $\gamma_k$
to be the supremum of the $\beta\ge0$ admitting such a $c$ with
$$
 c(m)\le4^{-\beta}c(4m)+
 \begin{cases}
 (3/4)^\beta\underline c((4m-2)/3),&m\equiv2\bmod9,\\
 0,&m\equiv5\bmod9,\\
 (3/2)^\beta\underline c((2m-1)/3),&m\equiv8\bmod9 .
 \end{cases}                                                   \tag{1}
$$
Then for some absolute $C>0$ and all sufficiently large $k$,
$$
 \min\{1-\gamma_k,\ \|R_k-R_{k-1}\|_1,\ D_k-D_{k-1}\}
 \gg B_k,\qquad B_k=e^{-Ik}k^{-a-1/2}(\ln k)^{-C}.             \tag{2}
$$

For the function $h$ and data in the statement above, the
following two bounds hold even at $k=0$,
$$
 \delta\ge\frac{2^{-k}}{18(b+1)},\qquad
 (1-\delta)^{b+k+1}\le 1-\tfrac12\|R_{k+1}-R_k\|_1 .         \tag{3}
$$
For all sufficiently large $k$, uniformly in the other data,
$$
                   \delta\gg\frac{k}{b+k}B_k .                 \tag{4}
$$
The binary precision $b$ counts digits beyond the parity bit.

## What it says

A rare list of $k$ gaps can put unusually high mass on a
smaller cylinder without making the density at depth $k$
too large. It is cheaper to build much of that excess into
the total of the list than to wait for it in later gaps.
One surviving distribution tests order $k$ possible places
for such a list, even though the lists overlap.

## What it does not give

These are lower bounds on losses. They give no matching
upper rate, and impose no restriction on methods outside
the stated classes of tables.

## What was on file and what is new

The
[[../library/krasikov_lagarias_2003_bounds_difference_inequalities/theorem_2_2|library's account of the Krasikov–Lagarias program]]
specifies the rows (2.9)–(2.11) and the three lifts in (2.15)
of the preprint. Equation (1) uses that minimum explicitly,
with $\lambda=2^\beta$. The indices printed in (2.12)–(2.14)
are inconsistent with it. No theorem about the program's
application to counting is required here.

L13732 (a2) states a lower bound with factor
$k^{-7/2}/\ln k$ in the deficit and $k^{-5/2}/\ln k$ for
the change in density on $E_k$. L15046 gives the conditional
entropy identity. The shift and the overlapping tests give
(2) and apply also with extra binary digits, a coprime
modulus, and a continuous phase.

**Search scope.** The comparisons use the ledger, the
models and computation pages on trit entropy, ballot
bridges, and the program deficit, and the library's
Krasikov–Lagarias entry. No external priority search was made.

## Standing

Proved, tier 0. Working notes on odd inverse tables supplied
the shifted ballot construction and the survival test.
The card author (GPT-6) derived the walk estimates, the
exclusions for competing lists, the overlap bound, and the
transfer to each inequality. No verification record is filed.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.** The proof is self-contained. It uses
neither the numerical estimates nor the operator identities
of L13732. The published program is cited for the choice
of inequalities only.

## How to verify

In the [proof](_proof.md), check the loss from excluding
competing prefixes before the final shift, the split at a
maximum after it, and the order in which the last gaps are
read. The
[[theory/models_computation/tao_power_rate/L16038_shifted_ballot_loss/evidence/_index|finite checks]]
test the shifted totals, residue packing, overlap, and the
three-lift rows.

## Roadmap

The stated bounds are proved. They leave the size of the
gap between lower and upper estimates undetermined.
