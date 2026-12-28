---
name: theory/g2_divergence/div/L14623_rare_gains_from_small_upward_variation
desc: |
  On a fixed positive escape, the dates with a large gain within
  one log height are at most a fixed count plus a multiple of the
  upward clipping loss. Sublinear upward variation therefore gives
  rare gains and the mean-drift condition, so L14341, L14070 and
  L14346 apply in the regime of L14074.
tags: []
sources:
  - "P. Corvaja and U. Zannier, On the length of the continued fraction for values of quotients of power sums, J. Theor. Nombres Bordeaux 17 (2005), no. 3, 737-748, Subspace Theorem, p. 741"
id: L14623
statement: |
  Use binary logs and T(2u)=u, T(2u+1)=3u+2. Fix a positive
  integer x_0 with x_i=T^i x_0 tending to infinity. Put
  m_i=floor(log x_i), theta=log 3 and J_i for the number of odd
  departures before i. Starting at w_0=0, add each departure
  parity minus 1/theta and clip to [0,1]. Let P_N and L_N total
  the upper and lower losses in the first N steps.
  (1) For each epsilon>0 there is i_0 depending only on x_0 and
  epsilon such that for every N>=1 at most i_0+(6 theta/epsilon)P_N
  dates 0<=i<N have x_(i+t)>=2^(epsilon m_i) x_i for some
  0<=t<=min(m_i,N-i).
  (2) For all integers h,N>=1,
  sum_(0<=i<N) abs(theta(J_(i+h)-J_i)-h)
  <= theta(N+h(2P_N+1)+2h^2)+h(log x_0+(1+ln N)/(3 ln 2)).
  (3) Hence along any horizons with P_N=o(N), or any condition
  that L14074 shows equivalent to it, gains are rare in the sense
  of L14034(1) and L14341, and the mean-drift condition of L14346
  holds. Assuming the finite-place rational Subspace Theorem, the
  conclusions of L14341 and L14346 hold on those horizons, and
  those of L14070 hold for finitely many escapes that each have
  P_N=o(N) there.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L14070, L14074, L14341, L14346]
created: 2026-12-24T11:10:12Z
updated: 2026-12-24T11:14:56Z
---

# theory/g2_divergence/div/L14623_rare_gains_from_small_upward_variation

[[theory/g2_divergence/div/_index|..]]

[[theory/g2_divergence/div/L14623_rare_gains_from_small_upward_variation/_proof|_proof]]: A large gain over one log height loses a fixed fraction of its
length at the clipping ceiling. Select disjoint gain intervals by
length and triple them. Windows of fixed length move the walk by
at most one apart from their losses.

***

**On a fixed escape, sublinear upward variation forces rare large gains
and small mean drift, so the escape results that assume either hold in
the regime of L14074.**

## Statement

Use binary logarithms and $T(2u)=u$, $T(2u+1)=3u+2$. Fix a positive
integer $x_0$ with $x_i=T^ix_0\to\infty$. Put $m_i=\lfloor\log x_i\rfloor$,
$\theta=\log3$ and $J_i$ for the number of odd departures before time
$i$. Let $p_i$ be the parity of $x_i$. Starting at $w_0=0$, put
$$
 w_{i+1}=\min\bigl(1,\max(0,\,w_i+p_i-1/\theta)\bigr),
$$
and let $P_N$ and $L_N$ total the upper and lower losses of this
clipping in the first $N$ steps.

1. **Gains.** For each $\epsilon>0$ there is $i_0$, depending only on
   $x_0$ and $\epsilon$, such that for every $N\ge1$
   $$
    \#\{0\le i<N:\ \exists\,0\le t\le\min(m_i,N-i),\
          x_{i+t}\ge2^{\epsilon m_i}x_i\}
    \le i_0+\frac{6\theta}{\epsilon}P_N .
   $$
2. **Mean drift.** For all integers $h,N\ge1$,
   $$
    \sum_{0\le i<N}\bigl|\theta(J_{i+h}-J_i)-h\bigr|
     \le\theta\bigl(N+h(2P_N+1)+2h^2\bigr)
         +h\Bigl(\log x_0+\frac{1+\ln N}{3\ln2}\Bigr).
   $$
3. **Consequences.** Along any horizons $N\to\infty$ with $P_N=o(N)$,
   or with any condition that
   [[theory/g2_divergence/L14074_upward_variation_from_individual_states/_index|L14074]]
   shows equivalent to it, gains are rare in the sense of L14034(1) and
   [[theory/g2_divergence/div/L14341_divisibility_on_short_incoming_paths/_index|L14341]],
   and
   $$
    \lim_{h\to\infty}\limsup_N\sum_{0\le i<N}
       \frac{|\theta(J_{i+h}-J_i)-h|}{hN}=0,
   $$
   the condition of
   [[theory/g2_divergence/div/L14346_binary_substrings_on_mean_drift_horizons/_index|L14346]].
   Assuming the
   [[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]],
   the conclusions of L14341 and L14346 hold on these horizons, and
   those of
   [[theory/g2_divergence/div/L14070_affine_tests_of_nearby_states/_index|L14070]]
   hold for finitely many fixed escapes that each have $P_N=o(N)$ on
   them.

[map: shortcut T]

## What it says

The clipped walk is the log height divided by $\theta$, with the part
above a moving ceiling removed. A gain of $\epsilon m_i$ in log height
over at most $m_i$ steps must therefore lose about $\epsilon m_i/\theta$
at the ceiling. A covering of the gain intervals by disjoint ones that
lose at least a fixed fraction of their length bounds the gain dates by
a multiple of $P_N$. The bound in 2 uses only that each window of $h$
steps moves the walk by at most one apart from its losses, and that
$L_N$ exceeds $P_N$ by at most a logarithm on an escape.

## What it does not give

It does not show that any escape has $P_N=o(N)$; L14074 leaves
sublinear upward variation open. It gives no converse: rare gains are
not shown to imply $P_N=o(N)$. The index $i_0$ is not effective in
$x_0$. The consequences in 3 are the statements of L14341, L14070 and
L14346 and carry their Subspace hypothesis.

## What was on file and what is new

L14341, L14070 through L14034(1), and L14346 assume rare gains or the
mean-drift condition along the horizons. L14074 proves the equivalence
of $P_N=o(N)$ with conditions on intervals and residue classes, and it
does not derive rare gains.
[[theory/g2_divergence/L14540_polynomial_divisibility_in_escape_windows/_index|L14540]]
treats $P_N=o(N)$ and rare gains as two separate hypotheses. Its
proof, §5, bounds the lower loss and the largest log height by $P_N$
and covers bad centers by blocks, and for rare gains it uses the blocks
of L14034. It does not derive rare gains from $P_N=o(N)$.

New here is the covering bound 1, the window bound 2 and with them the
passage from the regime of L14074 to the hypotheses of L14341, L14070
and L14346.

**The search behind "new".** The search on 2026-12-24 covered the
ledger, the research and theory pages, the library's cards and the
paper, for rare gains, mean drift and upward variation with gain. It
found L14034, L14070, L14342, L14343, L14346, L14405, L14436, L14540 and
L14061, which assume or describe these conditions and do not derive
rare gains from $P_N=o(N)$. No search of the literature outside the
repository was made.

## Standing

Author-recorded at tier 0. No independent verification record is filed.
Every session named here is a session of Claude Opus (versions 5.5 and
5.6). The join comes from a working text written by one session. A
second reader, a separate session in a fresh context charged to refute
that text, checked it. No third reader is recorded. The card's author, a
separate session that took no part in the working text or its check,
derived the proofs of 1 and 2 for the card. A further session in a fresh
context rederived each step of the proof before the card was filed. That
reading is not a review under the verification rules and confers no
tier. Every reader is a language model in its own context, and none is a
human reader. The author and the readers are of one model family, in
separate contexts. No evidence program is filed: the statements are
inequalities about an escape, and no escape is known.

**Dependency roles.**
[[theory/g2_divergence/div/L14341_divisibility_on_short_incoming_paths/_index|L14341]],
[[theory/g2_divergence/div/L14070_affine_tests_of_nearby_states/_index|L14070]]
and
[[theory/g2_divergence/div/L14346_binary_substrings_on_mean_drift_horizons/_index|L14346]]
(tier 0) supply the conclusions in 3 under their hypotheses, which 1
and 2 supply.
[[theory/g2_divergence/L14074_upward_variation_from_individual_states/_index|L14074]]
(tier 0) supplies the equivalent forms of $P_N=o(N)$. Parts 1 and 2
use no other claim. The
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
enters only through the three consumers. The library records its
statement and imports the theorem without verifying its proof.

## How to verify

Read the [proof](_proof.md). Check the sign of the lower loss in the
log-height identity, the choice of $i_0$, the factor three in the
covering, and the overhang of the windows past $N$ in 2.

## Roadmap

Whether an escape must have $P_N=o(N)$ on some horizons is the open
question of L14074, and this claim does not address it. A converse from
rare gains to small upward variation would make the two hypotheses of
L14540 one.
