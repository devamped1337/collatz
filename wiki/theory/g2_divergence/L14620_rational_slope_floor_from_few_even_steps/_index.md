---
name: theory/g2_divergence/L14620_rational_slope_floor_from_few_even_steps
desc: |
  For N >= 2^1000 a Dirichlet grid supplies the alignment of
  L13718 if at most (log2 N)/17 of the N steps are even. Then the
  height of a positive odd-denominator rational exceeds
  2^(0.21921 N), and integers have more than (log2 N)/17 even
  steps once N >= 4.562 log2 n. Rests on L13718 (a), tier 0.
tags: []
sources: []
id: L14620
statement: |
  Let T(x)=(3x+1)/2 at odd numerators and x/2 at even numerators
  on positive rationals x=a/q in lowest terms with q odd, and
  H=max(a,q). Let E_N(x) count the even numerators among
  x,T(x),...,T^(N-1)(x). Let N>=2^1000 be an integer with
  E_N(a/q)<=(log2 N)/17. Then log2 H>0.21921 N, and if moreover
  v_3(q)>=floor(3N/25), then log2 H>0.3025 N. For every integer
  n>=1 and every integer N>=2^1000 with N>=4.562 log2 n,
  E_N(n)>(log2 N)/17. [map: shortcut T]
status: proved
tier: 0
depends_on: [L13718]
created: 2026-12-24T10:54:30Z
updated: 2026-12-27T07:50:44Z
---

# theory/g2_divergence/L14620_rational_slope_floor_from_few_even_steps

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14620_rational_slope_floor_from_few_even_steps/_proof|_proof]]: Pigeonhole the multiples of the even positions in a cube of
boxes of side 2^(-16). The resulting grid meets the size
condition of L13718 when E<=(log2 N)/17. Apply its clauses
(a) and (c); for integers H=n.

[[theory/g2_divergence/L14620_rational_slope_floor_from_few_even_steps/evidence/_index|evidence/]]: Exact checks of the size margin, the corollary constant, the
Dirichlet grid on small cases and the entrance identity for
odd denominators.

***

**Few even steps already give the grid that L13718 assumes, so its
slope floors hold for every orbit with at most $(\log_2N)/17$ even
steps in $N$.**

## Statement

Let $T(x)=(3x+1)/2$ at odd numerators and $x/2$ at even numerators, on
positive rationals $x=a/q$ in lowest terms with $q$ odd, and put
$H=\max(a,q)$. Let $E_N(x)$ be the number of even numerators among
$x,T(x),\ldots,T^{N-1}(x)$.

1. Let $N\ge2^{1000}$ be an integer with $E_N(a/q)\le(\log_2N)/17$.
   Then $\log_2H>0.21921\,N$.
2. If moreover $v_3(q)\ge\lfloor3N/25\rfloor$, then $\log_2H>0.3025\,N$.
3. For every integer $n\ge1$ and every integer $N\ge2^{1000}$ with
   $N\ge4.562\log_2n$, $E_N(n)>(\log_2N)/17$.

[map: shortcut T]

## What it says

[[theory/g2_divergence/L13718_dual_use_rational_slope_and_degree_sixteen_projective_floors/_index|L13718]]
assumes that the even positions lie close to a grid of step $h=N/m$
with $h$ large against $E+\log_2N$. The simultaneous Dirichlet step in
the proof of
[[theory/g2_divergence/L13534_squared_log_even_step_floor/_index|L13534]]
finds such a grid for any set of positions once there are few of them.
It does not use the start. With boxes of side $2^{-16}$ it works up to
$(\log_2N)/17$ positions.

## What it does not give

Clause (b) of L13718, the floor $0.30005\,N$ outside a set of classes,
does not transfer as a clean statement: its exceptional set depends on
$h$, and here $h$ comes from the pigeonhole. Nothing here bounds orbits
with more than $(\log_2N)/17$ even steps in $N$, and
[[theory/g2_divergence/L13616_squared_log_multioctave_grid_pade_obstructions/_index|L13616(b)]]
shows that a simultaneous grid cannot handle more than $O(\log_2N)$
free positions. Clause 3 is a floor of order $\log N$. It decides no
cycle and no divergence.

## What was on file and what is new

L13534(b) gives $E_N(n)>(\log_2N)/100$ when $N\ge5(1+b(n))$, with $b$ the
bit length. Clause 3 has the weaker hypothesis $N\ge4.562\log_2n$, since
$5(1+b(n))>4.562\log_2n$, and the larger floor $(\log_2N)/17$.
L13534(c) gives
$E_N(n)\ge(\max(\log_2N-2,0)^2-(\log_2U)^2)/400$ with
$U=\max(2^{1000},100(2+b(n)))$, which exceeds $(\log_2N)/17$ once
$N\ge2^{14}U$. So clause 3 is stronger only for $N$ below that.
[[theory/g2_divergence/L13555_squared_log_floor_two_sided_walks_and_rationals/_index|L13555(a)]]
and
[[theory/g2_divergence/L13582_rational_long_gap_floors_and_rf_c0_witness/_index|L13582]]
treat rationals under a bound such as $\log_2q\le0.0033\,N$.
L13555(d) has no condition on the denominator: for $p/s$ with $s$ odd
it gives $E_t(p/s)\ge((\log_2t-2)^2-(\log_2U)^2)/400$ with
$U=\max(2^{1000},100(2+\log_2(p+s)))$. With at most $(\log_2N)/17$ even
steps this already forces a height floor linear in $N$, with a constant
of order $10^{-6}$. Clauses 1 and 2 raise the constant to $0.21921$ and
$0.3025$.
[[theory/g2_divergence/L13717_opposite_sign_cone_rf_equivalence_and_optimal_rational_prefix_floor/_index|L13717(b)]]
gives $\log_2(Pq)>(1-\epsilon)N$ for a fixed number of even steps, by a
published theorem and with a threshold depending on that number. Here
the number may grow like $\log_2N$, with no import.
[[theory/models_computation/tao_power_rate/L15018_two_thresholds_for_even_departures/_index|L15018]]
treats floors $E_N(n)\ge cN-K\ln(2n)$ with one $K$ for all positive
integers $n$ and $N\ge0$. For $c>0$ such a floor exceeds clause 3 once
$N$ is a large multiple of $\ln(2n)$. L15018 characterizes the floors at
and above $c=1-\log_32$ and proves none with $c>0$. Clause 3 assumes
none, and clauses 1 and 2 also cover rationals.
[[theory/g2_divergence/L15090_superlogarithmic_prediction_errors/_index|L15090]] bounds the errors of a predictor with finitely many states on the
parities of an orbit, under the finite-place rational Subspace Theorem.
The predictor that always answers odd has one state, and its errors are
the even steps. So L15090 gives
$E_N(n)/\ln(N/(1+\log_2(n+1)))\to\infty$ as $N\to\infty$ with
$\log_2n=o(N)$, for starts whose first $N$ inputs are pairwise distinct.
The floor of L13534(c) gives the same limit for every start, with
explicit constants and without that theorem. Clause 3 needs neither
distinct inputs nor that theorem, and it holds from $N\ge4.562\log_2n$
on.

**The search behind "new".** The search on 2026-12-24 covered the
ledger, the research and theory pages, the library's cards and the
paper, for 0.21921, 4.562, $(\log_2N)/17$ and grid alignment with
Dirichlet. The constant 0.21921 appears only on L13718 and in
summaries of it, 4.562 only in unrelated computations, and no page
derives the grid from a bound on even steps. The comparison with the
ledger covers the claims through L15093 (2026-12-25). No search of the
literature outside the repository was made.

## Standing

Author-recorded at tier 0. No independent verification record is filed.
Every session named here is a session of Claude Opus (versions 5.5 and
5.6). The join comes from a working text written by one session. A
second reader, a separate session in a fresh context charged to refute
that text, checked it and recomputed the size margin. No third reader is
recorded. The card's author, a separate session that took no part in the
working text or its check, derived the proof for the card. A further
session in a fresh context rederived each step of the proof and ran the
evidence before the card was filed. That reading is not a review under
the verification rules and confers no tier. Every reader is a language
model in its own context, and none is a human reader. The author and the
readers are of one model family, in separate contexts.

**Dependency roles.**
[[theory/g2_divergence/L13718_dual_use_rational_slope_and_degree_sixteen_projective_floors/_index|L13718]]
(tier 0) supplies the floors of clauses 1 and 2 through its clauses (a)
and (c), once its grid hypothesis holds. Clause (a) rests on the
quadratic dual-use step of its proof, which a reviewer should check
first. The Dirichlet step comes from the proof of
[[theory/g2_divergence/L13534_squared_log_even_step_floor/_index|L13534]],
section 3, and is proved again on the [proof page](_proof.md), so that
no statement of L13534 is used. No published theorem is assumed.

## How to verify

Read the [proof](_proof.md), then run from the repository root
`uv run --no-sync python wiki/theory/g2_divergence/L14620_rational_slope_floor_from_few_even_steps/evidence/main.py`.
The [[theory/g2_divergence/L14620_rational_slope_floor_from_few_even_steps/evidence/_index|evidence page]]
states what is tested.

## Roadmap

The stated result has no open obligation beyond those of L13718.
[[theory/g2_divergence/L16071_even_steps_in_clusters/_index|L16071]]
uses a common grid for up to $(\log_2 N)/8$ even steps and
gives $\log_2 H>N/7$ for $N\ge 2^{100}$. Obtaining the
$0.21921N$ bound throughout that larger count range remains open.
