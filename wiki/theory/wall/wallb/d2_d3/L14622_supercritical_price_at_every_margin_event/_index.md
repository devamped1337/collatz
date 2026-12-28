---
name: theory/wall/wallb/d2_d3/L14622_supercritical_price_at_every_margin_event
desc: |
  At every margin event of the steered backstep the price
  3^(j+1) < 2^(j+D_j+2) holds, for heads of either parity.
  This is the hypothesis H2 of L644, so its epoch corridor (K)
  holds with no hypothesis.
tags: []
sources: []
id: L14622
statement: |
  Use the conventions of L644 at the plus sign. Let h be a
  positive integer prime to 3, odd or even, and l>=1. Put
  x_0=h, y_0=4^l h and 3 x_{i+1}=2^(a_i+1) x_i-1 with a_i the
  least a>=0 such that 2^a x_i mod 9 lies in {2,8}, and likewise
  for y_i with gaps a'_i. Put beta_i=bitlen(x_i),
  m_i=x_i-3*2^(beta_i-2), deep iff m_i<=0, S_j=sum_(i<j) a_i,
  A_j=j+S_j, D_j=#{i<j: x_i deep}, b=bitlen(h), d_j=A_j-beta_j+2
  and c_0=0, c_(i+1)=2^(a_i+1) c_i+3^i, zeta_j=c_j/3^j. A margin
  event at epoch j is the first j with deep(x_j)!=deep(y_j).
  At every margin event j>=1, zeta_j+m_j>0, which is delta>0 in
  L644 (L), so 2^(A_j) h > 3^(j+1) 2^(beta_j-2) and
  2^(d_j) h > 3^(j+1). Hence
  3^(j+1) < 2^(j+D_j+2), which is H2 of L644. Clause (K) of L644
  therefore holds with no hypothesis: d_j > (j+1) log2 3 - b,
  2j >= b+d_j-2 and D_j > (j+1) log2 3 - j - 2 at every margin
  event, and an event with d_j<=2 has
  (b+d_j-2)/2 <= j < (b+2)/log2 3 - 1.
  [map: T; q = 3 steered backstep]
status: proved
tier: 0
depends_on: [L644]
created: 2026-12-24T11:04:08Z
updated: 2026-12-24T11:14:56Z
---

# theory/wall/wallb/d2_d3/L14622_supercritical_price_at_every_margin_event

[[theory/wall/wallb/d2_d3/_index|..]]

[[theory/wall/wallb/d2_d3/L14622_supercritical_price_at_every_margin_event/_proof|_proof]]: Restate the bit-length ledger, both carry identities and the
defect identity for heads of either parity. At an event the
sign of zeta_j + m_j is positive on both arms, and the
event-center identity turns it into the price.

[[theory/wall/wallb/d2_d3/L14622_supercritical_price_at_every_margin_event/evidence/_index|evidence/]]: Walks every head below 2^15 prime to three, odd and even,
at the levels one to three, and checks the identities, the
price and the corridor at each first margin event.

***

**Every margin event of the steered backstep pays the supercritical price
$3^{j+1}<2^{j+D_j+2}$, whatever the parity of the head, so the epoch
corridor of L644 needs no hypothesis.**

## Statement

Use the conventions of
[[theory/wall/wallb/d2_d3/L644_drift_carry_identity_and_p1/_index|L644]]
at the plus sign. Let $h\ge1$ be prime to $3$, odd or even, and
$\ell\ge1$. Put $x_0=h$, $y_0=4^\ell h$ and
$$
 3x_{i+1}=2^{a_i+1}x_i-1,
$$
with $a_i$ the least $a\ge0$ such that $2^ax_i\bmod 9\in\{2,8\}$, and
likewise $y_{i+1}$ from $y_i$ with gaps $a'_i$. Put
$\beta_i=\operatorname{bitlen}(x_i)$, $m_i=x_i-3\cdot2^{\beta_i-2}$, with
$x_i$ deep iff $m_i\le0$, and
$$
 S_j=\sum_{i<j}a_i,\quad A_j=j+S_j,\quad
 D_j=\#\{i<j:x_i\text{ deep}\},\quad b=\operatorname{bitlen}(h),\quad
 d_j=A_j-\beta_j+2 .
$$
Let $c_0=0$, $c_{i+1}=2^{a_i+1}c_i+3^i$ and $\zeta_j=c_j/3^j$. A margin
event at epoch $j$ is the first $j$ with
$\operatorname{deep}(x_j)\ne\operatorname{deep}(y_j)$.

At every margin event, $j\ge1$ and $\zeta_j+m_j>0$, which is
$\delta>0$ in L644 (L). Hence
$$
 2^{A_j}h>3^{j+1}2^{\beta_j-2},\qquad 2^{d_j}h>3^{j+1},\qquad
 3^{j+1}<2^{j+D_j+2}.
$$
The last inequality is the hypothesis H2 of L644. Clause (K) of L644
therefore holds with no hypothesis. At every margin event
$$
 d_j>(j+1)\log_23-b,\qquad 2j\ge b+d_j-2,\qquad
 D_j>(j+1)\log_23-j-2,
$$
and an event with $d_j\le2$, the in-window events at $\ell=1$, has
$$
 \frac{b+d_j-2}{2}\le j<\frac{b+2}{\log_23}-1 .
$$
[map: T; q = 3 steered backstep]

## What it says

The price is the event-center identity read with a sign. That identity
is $2^{A_j}h=3^{j+1}2^{\beta_j-2}+3^j(m_j+\zeta_j)$. On the arm $m_j>0$
the last term is positive because $\zeta_j>0$. On the arm $m_j<0$ the
event forces $m_j>-\eta_j$, and the defect identity of L644 gives
$\eta_j<\zeta_j$. Then $h<2^b$ and the bit-length ledger
$d_j=j+D_j-b+2$ turn $2^{d_j}h>3^{j+1}$ into H2. The proof restates
the ledger, the carry identities and the defect identity for heads of
either parity.

The corridor confines an in-window event at $\ell=1$ to epochs
$(b+d_j-2)/2\le j<(b+2)/\log_23-1$, with deep density
$D_j/j>(\log_23-1)-(2-\log_23)/j$ over the prefix. The lower end is
$b/2$ only at $d_j=2$, since $d_j$ has no proved lower bound.

## What it does not give

It does not exclude in-window events. The corridor is a necessary
condition, and the open classes of the margin-events door are not
reduced. The price is proved at margin events only. The evidence finds
it false at about a fifth of the agreed epochs before the first event. Only
the first event is treated, and nothing is said after it, where the
defect identity can fail (L644, the scope extension of (I)). The twin
sign is not treated.

## What was on file and what is new

L644 states (K) conditionally on H2. It calls H2 an inherited candidate
proof recorded on the location form of the
[[research/wall/wallb/d2_d3/shallow_chain_kill_l247/doors/margin_events/_index|margin-events door]].
The door states that the carry identity and the event threshold force
the price, and gives no proof of it. L644(L) states $\delta>0$ at every
margin event, which is $2^{d_j}h>3^{j+1}$. With $h<2^b$ and the ledger
$d_j+b=j+D_j+2$ of L644, the price follows in one line. L644 does not
draw it and records H2 as not proved. The proof of L644(L) uses the
event criterion T3 of
[[theory/wall/wallb/d2_d3/L645_drift_threshold/_index|L645]], which
L645 states for odd heads.

New here are the remark that H2 follows from L644(L), so that (K) holds
without its hypothesis, and a proof of the sign $\zeta_j+m_j>0$ that
covers even heads.

**The search behind "new".** The search on 2026-12-24 covered the
ledger, the research and theory pages, the library's cards and the
paper, for supercritical price, location form, epoch corridor and H2
with margin event. It found only L644, L645, their chapter index and
the margin-events door, none of which draws the price from L644(L). No
search of the literature outside the repository was made.

## Standing

Author-recorded at tier 0. No independent verification record is filed.
Every session named here is a session of Claude Opus (versions 5.5 and
5.6). The join comes from a working text written by one session. A
second reader, a separate session in a fresh context charged to refute
that text, checked it. No third reader is recorded. The card's author, a
separate session that took no part in the working text or its check,
derived the proof for the card. A further session in a fresh context
rederived each step of the proof and ran the evidence before the card
was filed. That reading is not a review under the verification rules and
confers no tier. Every reader is a language model in its own context,
and none is a human reader. The author and the readers are of one model
family, in separate contexts. The evidence checks the identities and the
inequalities at every first event of every head below $2^{15}$ prime to
$3$, at the levels $1$ to $3$.

**Dependency roles.**
[[theory/wall/wallb/d2_d3/L644_drift_carry_identity_and_p1/_index|L644]]
(tier 0) supplies the conventions and the derivation of (K) from H2. The
proof restates the parts of its clause (I) and of L645 T2 and T3 that it
uses and proves them for both parities, so neither tier 0 row enters
beyond L644's conventions and its passage from H2 to (K).

## How to verify

Read the [proof](_proof.md). Check the bit-length drop at a deep and at
a shallow state, the companion ledger at $y_0=4^\ell h$, and the sign of
$\zeta_j+m_j$ on each arm. Then run the
[[theory/wall/wallb/d2_d3/L14622_supercritical_price_at_every_margin_event/evidence/_index|evidence]].

## Roadmap

The brick of the margin-events door is unchanged: in-window events at
$\ell=1$ on the classes $m\le-5$ and $m>0$ remain to be excluded. The
corridor bounds where such an event can sit.
