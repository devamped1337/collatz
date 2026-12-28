---
name: theory/models_computation/tao_power_rate/L16095_supercritical_syracuse_characters
desc: |
  Above the drift threshold the largest primitive transform
  has order n^(-1/2), even with absolute values at individual
  durations. A fixed-dimensional Subspace Theorem also gives
  the untwisted lower bound and classifies near maximizers.
tags: []
sources:
  - "P. Corvaja and U. Zannier, On the length of the continued fraction for values of quotients of power sums (2005), p. 741, Subspace Theorem"
id: L16095
statement: |
  Let log_3 2<p<1, let g_i be independent with Pr(g_i=m)=
  p(1-p)^(m-1) for integers m>=1, s_i their partial sums,
  s_0=0, U_n=sum_(i=1)^n 3^(i-1)2^(-s_i) mod 3^n,
  e(x)=exp(2 pi i x), A_h(l)=E[e(hU_n/3^n) 1_(s_n=l)].
  For a summable sequence a indexed by Z use tests
  P_0(a)=abs(sum_j a_j), P_1(a)=max_(tau real)
  abs(sum_j a_j e(tau j)), P_2(a)=sum_j abs(a_j).
  Put M_i(n)=max_(3 not dividing h) P_i(A_h).
  For i=1,2, M_i(n) is comparable to n^(-1/2) locally
  uniformly in p. Assume for the rest the rational Subspace
  Theorem at infinity, 2, and 3. The same holds for i=0.
  Read Y=sum_(i>=1) 3^(-i)2^(s_(i-1)) both in the reals and
  in Z_2 as Y_2, using the same gaps. For dyadic v=t/2^k,
  k>=0, put F(v)=E e(v(Y-(Y_2 mod 2^k))).
  For every fixed p and i=0,1,2, sqrt(n) M_i(n) tends to
  p/sqrt(2 pi (1-p)) times the maximum over positive t
  coprime to 6 of P_i((F(t2^j))_(j in Z)). These sequences
  are summable and the maximizing set E_i is finite and
  nonempty. For primitive h_n, P_i(A_(h_n))/M_i(n) tends to
  one iff eventually h_n=+/- t_n 2^(m_n) mod 3^n with
  t_n in E_i and integers m_n=n/p+o(sqrt(n)).
  [map: geometric Syracuse offset]
status: proved
tier: 0
depends_on: [L16094]
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16095_supercritical_syracuse_characters

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16095_supercritical_syracuse_characters/_proof|_proof]]: Separate durations by comparing ordinary size and binary
valuation. Reverse from a prescribed frequency to bound
the tails, then identify the entire limiting sequence
along any large coefficient.

[[theory/models_computation/tao_power_rate/L16095_supercritical_syracuse_characters/evidence/_index|evidence/]]: Check the character at both denominators on every composition
of a given duration and telescope reverse carries on every
subinterval of a finite count word.

***

**At a fixed bias above the drift threshold, near maximizers of
the primitive transform come from finitely many odd multipliers.**

## Statement

Fix $\log_3 2<p<1$. Let $g_i$ be independent positive integers of
mass $p(1-p)^{m-1}$ at $m\ge1$. Write $s_i=\sum_{u=1}^i g_u$,
$s_0=0$, and $e(x)=\exp(2\pi i x)$. For $n\ge1$ put
$$
 U_n=\sum_{i=1}^n3^{i-1}2^{-s_i}\pmod{3^n},\qquad
 A_h(\ell)=\mathbb E\left(e(hU_n/3^n)1_{\{s_n=\ell\}}\right)
 \quad(\ell\in\mathbb Z).
$$
The inverse powers are modular. Call integer $h$ primitive when
$3\nmid h$. For $a\in\ell^1(\mathbb Z)$ use the tests
$$
 P_0(a)=\left|\sum_j a_j\right|,\quad
 P_1(a)=\max_{\tau\in\mathbb R}\left|\sum_j a_j e(\tau j)\right|,
 \quad P_2(a)=\sum_j|a_j|,\quad
 M_i(n)=\max_{3\nmid h}P_i(A_h).
$$

**(a) With a duration twist.** One has
$M_1(n)\asymp M_2(n)\asymp n^{-1/2}$ locally uniformly in $p$.

**(b) Without a twist and the limiting constants.** Assume the
finite-place rational Subspace Theorem at $\infty,2,3$.
Then $M_0(n)\asymp n^{-1/2}$ locally uniformly in $p$.
Use the same gaps for the real and $2$-adic evaluations $Y,Y_2$ of
$$
 \sum_{i\ge1}3^{-i}2^{s_{i-1}}.
$$
For a dyadic rational $v=t/2^k$, $k\ge0$, write
$$
 F(v)=\mathbb E e\left(v\left(Y-(Y_2\bmod 2^k)\right)\right),
 \qquad f_v=(F(v2^j))_{j\in\mathbb Z}.
$$
The residue is an ordinary integer, and the character is independent
of the representation of $v$. For $v\ne0$, $f_v\in\ell^1$.
At every fixed $p$, for each $i=0,1,2$,
$$
 \lim_{n\to\infty}\sqrt n\,M_i(n)
  =\frac p{\sqrt{2\pi(1-p)}}\max_{\substack{t\ge1\\(t,6)=1}}P_i(f_t).
                                                                    \tag{1}
$$
Write $E_i(p)$ for the set attaining this last maximum. It is
finite and nonempty. For primitive frequencies $h_n$,
$P_i(A_{h_n})/M_i(n)\to1$ if and only if eventually
$$
 h_n\equiv\pm t_n2^{m_n}\pmod{3^n},\qquad
 t_n\in E_i(p),\qquad m_n=n/p+o(\sqrt n),                         \tag{2}
$$
with integral exponents. The twist in $P_1$ is optimized separately
for each frequency.

## What it says

The largest untwisted mean has the same order as the upper bound
obtained by taking absolute values before summing over durations.
The real and dyadic evaluations together identify which ordinary
integers can supply the odd factor of a near maximizer.

## What it does not give

The sets $E_i(p)$ are characterized implicitly. The estimates
need a bias strictly above $\log_3 2$ and concern a random
offset. They do not bound the stopping time of an integer start.

## What was on file and what is new

A ledger search for Syracuse offsets, primitive maxima, duration
twists, and conditional moments found the exponential rate ceiling
at fair bias in L1167 and the fair joint decay estimate in L15366.
L15435, L15476, and L15480 concern density or row estimates.
Here two separated durations force different carry behavior above
the threshold. This gives an absolute sum bound and, with a
further arithmetic estimate, the limiting optimization problem.
No priority outside the corpus is claimed.

## Standing

A GPT-6 card author read the working argument for the supercritical
law and derived the proof here, including the exceptional-subspace
argument and both directions of (2). This is an author record.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.** Section 1, equation (3), of the proof of
[[theory/models_computation/tao_power_rate/L16094_critical_syracuse_characters/_index|L16094]]
supplies the carry estimate for arbitrary integer frequency and bias
in a compact subinterval of $(0,1)$. The critical induction there
is unnecessary. Part (b) assumes the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|rational Subspace Theorem as stated by Corvaja and Zannier]]
at $\infty,2,3$ for fixed forms in each fixed dimension at least two.
It excludes sparse groups of carries in Section 4. The library
checked the printed statement and imports the theorem. Its proof
is not verified here.

## How to verify

In the [proof](_proof.md) compare the ordinary and binary sizes of
the last nonzero group. Check how the sum form changes place with
the sign of the shift. Then verify that the limiting profile is
summable and that the strict loss from a residual character rules
it out at a maximum. Run both modes of the
[finite checks](evidence/_index.md).

## Roadmap

The size of the maximizing sets and the transition as the bias
approaches the drift threshold remain undetermined here.
