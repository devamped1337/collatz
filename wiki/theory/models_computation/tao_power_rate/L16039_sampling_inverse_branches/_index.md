---
name: theory/models_computation/tao_power_rate/L16039_sampling_inverse_branches
desc: |
  For sampling a branch of the odd first-visit tree,
  the exponential decay rate of one-trit entropy loss
  gives the logarithmic precision threshold off equality.
  A subpolynomial number of trits suffices without an
  exponential estimate. The total visiting mass is not
  determined.
tags: []
sources: []
id: L16039
statement: |
  On positive odds put Ux=oddpart(3x+1). Take its inverse
  tree from x_0=1 with the root loop deleted, and write
  x_i for the site after i edges. Give each length-n path
  mass 1/x_n. On every fixed prefix length these measures
  converge in sum norm to the projections of a finite
  measure nu on infinite paths. Write b=||nu||>0, P=nu/b.
  Use R_j,D_j,I of L16038, delta_j=D_j-D_(j-1) and
  beta=liminf_j -ln(delta_j)/j. Then 0<=beta<=I. For any
  deterministic integers d_i>=2 sample by (1) below using
  d_i low trits, giving law Q_d. For the length-i cylinder C_i
  put Z_i=R_(d_i)(x_i)/(x_i Q_d(C_i)). Then E_(Q_d) Z_i
  tends to b. For d_i=max(2,ceil(exp(6 sqrt(ln(i+2))))) or
  max(2,floor(i^t)), 0<t<1 fixed, P is absolutely continuous
  with respect to Q_d and Z_i converges Q_d-almost surely
  and in first mean to d nu/d Q_d. For s_i=max(2,ceil(a ln(i+2))),
  fixed a>0, these conclusions hold with d=s if a beta>1.
  If a beta<1 every law on paths whose next-gap probabilities
  given the past eventually depend only on i and x_i mod
  3^(s_i) is mutually singular to P. In this case Z_i for
  d=s tends almost surely to zero under Q_s. For constant
  d_i=r>=2, ln(Z_i)/i tends to delta_r P-almost surely.
  Moreover for the strict measures A_n^z below and all
  i>=0, d>=1, the sum norm error on the first i gaps
  between A_(i+d)^z and its limit is O_c(exp(-c ln^2(2+d)))
  for 0<c<1/(4 ln 12), uniformly in odd z and i.
  [map: odd returns of shortcut T]
status: proved
tier: 0
depends_on: [L16020, L16038]
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16039_sampling_inverse_branches

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16039_sampling_inverse_branches/_proof|_proof]]: Keep a prefix under strict reciprocal weighting and
compare a later block with independent gaps. The
resulting prediction errors give both singularity and
convergence of the change of measure.

[[theory/models_computation/tao_power_rate/L16039_sampling_inverse_branches/evidence/_index|evidence/]]: Fold the geometric law by its ternary periods, then
test conditional gap probabilities, likelihoods on
integer paths, strict arrivals, and the trit split.

***

**A logarithmic number of low trits can retain the limiting
branch measure exactly when the one-trit entropy increments
decay at a positive exponential rate.**

## Statement

At a positive odd site $y$, the inverse edge of gap $g\ge1$
goes to $x=(2^g y-1)/3$ if integral. Delete the loop at
one. A unit here is prime to three. Infinite paths consist
of units. At depth $n$ include **all** endpoints, even
nonunits, in the finite measure giving mass $1/x_n$ to each
path. Let $C_i$ denote the cylinder of an initial segment
through date $i$.

For independent fair gaps of probabilities $2^{-g}$ let
$H_j$ be their running sum, $Y_j=\sum_{l=1}^j3^{l-1}2^{-H_l}$,
$R_j(v)=3^j\Pr(Y_j=v\bmod3^j)$, $R_0=1$, and
$D_j=\int R_j\ln R_j$ for ternary Haar probability.
Use $0\ln0=0$. The increments $\delta_j=D_j-D_{j-1}$
are positive. The entropy rate parameter
$\beta=\liminf_{j\to\infty}(-\ln\delta_j)/j$ lies in
$[0,I]$, with $I$ of L16038.

For precision $d\ge2$ at a unit $y$, sample a gap with
probabilities
$$
 q_d(g\mid y)=3\cdot2^{-g}\frac{R_{d-1}(x)}{R_d(y)}
          \quad\text{if }x=(2^g y-1)/3\text{ is integral},    \tag{1}
$$
zero otherwise. At the root delete the loop and renormalize.
This gives positive probability to every unit edge. For a
deterministic schedule $d_i\ge2$, use this rule at date $i$
to obtain $Q_d$. Put
$$
                 Z_i=\frac{R_{d_i}(x_i)}{x_i Q_d(C_i)} .
$$
The limiting finite measure $\nu$, its mass $b$, and the
probability $P=\nu/b$ are as above. For every such schedule
$\mathbb E_{Q_d} Z_i\to b$.

Call a schedule sufficient here if $P\ll Q_d$ and $Z_i$
converges $Q_d$-almost surely and in $L^1(Q_d)$ to
$d\nu/dQ_d$. Each of
$$
 d_i=\max\{2,\lceil \exp(6\sqrt{\ln(i+2)})\rceil\},\qquad
 d_i=\max\{2,\lfloor i^t\rfloor\}\quad(0<t<1)
$$
is sufficient. For $s_i=\max\{2,\lceil a\ln(i+2)\rceil\}$
with fixed $a>0$, this holds also for $d=s$ if $a\beta>1$.

If $a\beta<1$, every path law using at most these $s_i$
trits from some fixed date on is mutually singular to $P$.
This means that the conditional probabilities of the next
gap given the entire past are functions only of $i$ and
$x_i\bmod3^{s_i}$, with arbitrary earlier decisions.
For $Q_s$ the estimator then tends to zero $Q_s$-almost
surely. For the constant rule $d_i=r\ge2$ one has
$\ln Z_i/i\to\delta_r$ almost surely under $P$.

There is also a uniform prefix estimate. From any positive
odd $z$ start at $x_0=z$ and give a length-$n$ inverse
path mass $z/x_n$ if $x_j>z2^{H_j/16}$ at every positive
date $j\le n$, zero otherwise. Here $H_j$ sums the gaps
of this path. Write $A_n^z$ for this strict measure and
$\pi_i$ for projection to the first $i$ gaps. There is
a finite measure $A_\infty^z$ on infinite paths such that
uniformly in odd $z$, $i\ge0$, and $d\ge1$,
$$
  \|\pi_i A_{i+d}^z-\pi_i A_\infty^z\|_1
    \ll_c e^{-c\ln^2(2+d)}\qquad (0<c<1/(4\ln12)).
$$

## What it says

In particular every such table limited eventually to
$(1-\epsilon)\ln i/I$ trits, for fixed $0<\epsilon<1$,
samples a law singular to the limiting branch law.
Convergence of expected values can hold even when the
estimator tends almost surely to zero.

## What it does not give

The argument leaves $a\beta=1$ untreated and does not
determine whether $\beta>0$. A table may change with
the date, but the obstruction does not cover extra state
retained from previous gaps. Even the sufficient rules
recover only $b$. L16020 identifies its equality to
$\tfrac12\ln(4/3)$ with every positive start reaching one.

## What was on file and what is new

L14174 studies an inverse path via first-visitor densities.
L15026 treats stationary laws for a finite set of moves on
ternary units. Here the sampler uses the actual positive
tree and may use all gaps, with a growing precision budget.
The decisive estimate keeps a whole initial segment while
leaving a short interval of gaps free.

**Search scope.** The comparisons use the ledger, work
on first visits, stationary inverse laws, and trit entropy
in models and computation, and library entries on inverse
trees and sampling. No external priority search was made.

## Standing

Proved, tier 0. Working notes on changes of measure on the
odd tree supplied the sampling question and the comparison
by strict arrivals. The card author (GPT-6) derived the
trit bounds, the comparison of path measures, and the two
directions of the precision test, using the stated inputs.
No verification record is filed.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.** At tier 0,
[[theory/models_computation/tao_power_rate/L16020_strict_arrivals_at_tilted_heads/_index|L16020 (1), (3)–(5)]]
gives the mass and starting-class bounds at tilt $1/16$ for
the ordinary map, the summable head weights, and the
interpretation of $b$.
[[theory/models_computation/tao_power_rate/L16038_shifted_ballot_loss/_index|L16038 (2)]]
supplies the lower entropy bound for $\beta\le I$ and
positivity, together with the first-gap identity and
spacing argument of its proof. No exponential upper bound
on the increments is assumed for the unconditional rules.

## How to verify

Check the number of free gaps in Section 2 of the
[proof](_proof.md). In the likelihood calculations distinguish
an unconditioned block law from a law given the prefix.
The
[[theory/models_computation/tao_power_rate/L16039_sampling_inverse_branches/evidence/_index|finite tests]]
compare ternary tables with forward gap laws and follow
the likelihood on actual inverse paths.

## Roadmap

The precision comparison is established away from equality.
A positive exponential rate for the unmarked entropy
increments would give a sufficient logarithmic budget.
