---
name: theory/g1_tower/L14705_return_price_with_quadratic_measure
desc: |
  The return price of L3803 with quadratic approximation
  constants for S <= 2^8192 and exponent 25/6 for all S. The
  least clock then obeys theta kappa < 2 log2 N - log2 h + 13.88,
  in place of 14.3 log2 N.
tags: []
sources: []
id: L14705
statement: |
  Use the notation of L3803: a = log2 3, theta = 49/1000, h >= 2,
  and an r-edge cycle m_0 = m_r = b of positive integers m_i and
  C_i prime to six and integers D_i, K_i >= h with
  2^K_i m_(i+1) = 3^D_i m_i + C_i and C_i^1000 <= 2^(951 K_i).
  Put N = sum K_i, S = sum D_i, kappa = min K_i,
  Lambda = 1 - 3^S/2^N and H_r = sum_(k=1)^r 1/k, and assume S >= 1.
  (1) If S <= 2^8192, then Lambda > ln 2/(16460 S), some edge
  satisfies theta K_i + log2 m_(i+1) < log2 r + log2 S + 14.54, and
  theta kappa < 2 log2 N - log2 h + 13.88. If the r terminal banks
  are distinct, also theta kappa < log2 S + log2 H_r + 14.54.
  (2) For every S, Lambda > 2^(-54) S^(-25/6), some edge satisfies
  theta K_i + log2 m_(i+1) < log2 r + (25/6) log2 S + 54, and
  theta kappa < (31/6) log2 N - log2 h + 51.24. If the r terminal
  banks are distinct, also
  theta kappa < (25/6) log2 S + log2 H_r + 54.
  The constants round up log2(16460/ln 2) = 14.5354...,
  log2(16460/ln 3) = 13.8709... and 54 - (25/6) log2 a = 51.2315....
  The proof uses L3803, Corollary 6.2 of the proof of L13505 and
  L13505 (b), and through them the published results that L13505
  uses.
  [map: shortcut T normalized path]
status: proved
tier: 0
depends_on: [L3803, L13505]
created: 2026-12-24T10:50:53Z
updated: 2026-12-24T10:50:53Z
---

# theory/g1_tower/L14705_return_price_with_quadratic_measure

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L14705_return_price_with_quadratic_measure/_proof|_proof]]: Bound x = N - S log2 3 from below by Corollary 6.2 of L13505
or by L13505 (b), and insert it in the telescoping bound and
the two consequences of L3803.

[[theory/g1_tower/L14705_return_price_with_quadratic_measure/evidence/_index|evidence/]]: Exact checks of the constants 14.54, 13.88 and 51.24, of the
failure of 13.87, of the comparison with L3803 from N = 3, and
of both lower bounds for 1 - 3^S/2^N at small S and on the three
returns retained by L3803.

***

**On a positive floor return the least clock grows at most like
$2\log_2N$, not $14.3\log_2N$, while the total exponent stays below
$2^{8192}$.**

## Statement

Use the notation of
[[theory/g1_tower/L3803_uniform_floor_return_price/_index|L3803]]:
$a=\log_23$, $\theta=49/1000$, $h\ge2$, and an $r$-edge cycle
$m_0=m_r=b$ of positive integers $m_i$ and $C_i$ prime to six and
integers $D_i$ and $K_i\ge h$ with
$$
 2^{K_i}m_{i+1}=3^{D_i}m_i+C_i,\qquad C_i^{1000}\le2^{951K_i}.
$$
Put $N=\sum K_i$, $S=\sum D_i$, $\kappa=\min K_i$,
$\Lambda=1-3^S/2^N$ and $H_r=\sum_{k=1}^r1/k$, and assume $S\ge1$.

* **(1)** If $S\le2^{8192}$, then $\Lambda>\ln2/(16460S)$, some edge
  satisfies
  $\theta K_i+\log_2m_{i+1}<\log_2r+\log_2S+14.54$, and
  $$
   \theta\kappa<2\log_2N-\log_2h+13.88 .
  $$
  If the $r$ terminal banks are distinct, also
  $\theta\kappa<\log_2S+\log_2H_r+14.54$.
* **(2)** For every $S$, $\Lambda>2^{-54}S^{-25/6}$, some edge
  satisfies
  $\theta K_i+\log_2m_{i+1}<\log_2r+\frac{25}6\log_2S+54$, and
  $$
   \theta\kappa<\tfrac{31}6\log_2N-\log_2h+51.24 .
  $$
  If the $r$ terminal banks are distinct, also
  $\theta\kappa<\frac{25}6\log_2S+\log_2H_r+54$.

The constants round up $\log_2(16460/\ln2)=14.5354\ldots$,
$\log_2(16460/\ln3)=13.8709\ldots$ and
$54-\frac{25}6\log_2a=51.2315\ldots$. The proof uses L3803,
Corollary 6.2 of the
[[theory/g0_cycles/L13505_cycle_spread_five_halves/_proof|proof of L13505]]
and [[theory/g0_cycles/L13505_cycle_spread_five_halves/_index|L13505]]
(b), and through them the published results that L13505 uses.

## What it says

The proof of L3803 needs a lower bound for $x=N-aS$, which is
positive on a return. L3803 takes it from L328 with exponent
$13.3$. Corollary 6.2 of L13505 gives $x>1/(8230S)$ for
$S\le2^{8192}$, and L13505 (b) gives
$x\ln2>2^{-53}S^{-25/6}$ for every $S$. Since $x>0$, only the
positive side is needed, which L13505 (b) states.

For $N\ge3$ clause (1) is sharper than the bound
$14.3\log_2N-\log_2h+c_*$ of L3803, where $1.18<c_*<1.19$. Above
$2^{8192}$ clause (2) is far sharper than L3803.

## What it does not give

The bounds still depend on $N$ or $S$; they do not bound $\kappa$
uniformly over all lengths, so the open obligations of L3803 remain
open. The constant that the proof gives is
$\log_2(16460/\ln3)=13.87098\ldots$, so its two-decimal rounding up
is $13.88$, not $13.87$.

## What was on file and what is new

[[theory/g1_tower/L3803_uniform_floor_return_price/_index|L3803]]
proves the telescoping bound, the edge bound and both consequences
with the L328 constants. New here are the forms with the quadratic
and the $25/6$ constants.

**The search behind "new".** A search on 2026-12-24 with `git grep`
of the ledger, the theory and research pages, the library's cards
and the paper's parts for the return price, the constants $13.87$,
$13.88$, $14.54$ and $51.24$, the expression $1-3^S/2^N$, paths of
the normalized shortcut map with tolls $C_i^{1000}\le2^{951K_i}$ and
later uses of L3803 found L3803,
[[theory/g1_tower/pointwise_slack/L15004_commuting_tails_without_subspace_premise/_index|L15004]],
which concerns commuting tails of such paths and not their return
price, and the research pages on word returns, and no restatement
with other approximation constants. No search of the literature
outside the repository was made.

## Standing

Proved, tier 0. The result is author-recorded and no independent
verification record is filed. The substitution and its argument come
from a working text by Claude Opus (versions 5.5 and 5.6). A second
reader, a separate fresh-context session of Claude Opus (versions
5.5 and 5.6) charged to refute that text, found it to hold. The
card's author, a separate session of Claude Opus (versions 5.5 and
5.6) that took no part in the working text or its check, derived the
proof on this card, computed the constants in exact arithmetic and
found that $\log_2(16460/\ln3)$ exceeds $13.87$, so the floor is
stated with $13.88$. The parts of L3803 named below, Corollary 6.2
of the proof of L13505 and L13505 (b) are used as stated. Before the
card was filed, a further separate fresh-context session of Claude
Opus (versions 5.5 and 5.6) rederived each step of the proof and ran
the evidence; that reading is not a review under the verification
rules and confers no tier. Every reader is a language model in its
own context and none is a human reader; the author and the readers
are one model family in separate contexts.

**Dependency roles.** The tier 0
[[theory/g1_tower/L3803_uniform_floor_return_price/_index|L3803]]
supplies the telescoping bound $\Lambda\le\sum_i2^{-\theta K_i}/m_{i+1}$,
the inequality $1-2^{-x}\ge x\ln2/2$ for $0<x\le1$, and the harmonic
bound for distinct banks; none of these uses L328. Corollary 6.2 of
the proof of the tier 0
[[theory/g0_cycles/L13505_cycle_spread_five_halves/_index|L13505]]
gives (1); it rests on Khinchin's Theorems 13 and 19. L13505 (b)
gives (2) and rests on the same theorems and on the published
bounds on primes that L13505 uses.

## How to verify

In the [proof](_proof.md) check the two cases $x\le1$ and $x>1$, the
bounds $r\le N/h$ and $S<N/a$, and the rounding of each constant.
Then run the
[[theory/g1_tower/L14705_return_price_with_quadratic_measure/evidence/_index|evidence program]],
which checks the constants in exact arithmetic and tests the bounds
for $\Lambda$ at small $S$ and on the three returns retained by
L3803.

## Roadmap

The cofinal selection and per-bank minimum-clock obligations named
by L3803 are unchanged. By (1), any bound
$\log_2N\le\beta\kappa+O(1)$ with $\beta<\theta/2$ on returns with
$S\le2^{8192}$ would bound $\kappa$ on them.
