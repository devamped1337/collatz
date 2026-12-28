---
name: theory/g2_divergence/L16179_poles_from_reflected_cycles
desc: |
  A sliding block of 665 sites separates ten simple poles of a
  scalar from squared row norms for the odd plus map. The supremal
  radius giving ten poles equals one exactly when the odd minus
  map has only the three listed cycles.
tags: []
sources: []
id: L16179
statement: |
  On positive odds write g_s(x)=v_2(3x+s), S_s(x)=(3x+s)/2^g_s(x)
  for s=+1,-1. A segment of distinct odd departures for either sign
  has reciprocal sum <=502, with product of 3x/(3x+s) >=exp(-168)
  for plus and <=exp(252) for minus. All positive starts below
  M=2^30 reach 1 for plus and one of 1,5,17 for minus, using initial
  halvings for even starts. Define D e_x=3*2^(-g_+(x)) e_{S_+(x)}.
  For n>=0, positive odd m, take any positive odd y=-m mod 3^n.
  The sum over positive odd x of |(D^n)_{yx}|^2 is independent of y.
  Weight these sums by m^(-16) u^n and sum over m,n to form A(u).
  A converges for |u|<1/9 and continues meromorphically to |u|<1.
  For a primitive minus cycle B let l be its length, G its gap sum,
  b=3^l/2^G>1, r=b^(-2/l). Only simple poles at u with b^2 u^l=1
  are possible. Every positive candidate occurs. For first minus hits
  of m at t>=0 from positive odd x set H_m(u)=sum_x (3^t/2^gap_sum)^2 u^t,
  omitting misses. At any candidate the normalized residue -Res(A)/u
  is the sum over matching B of (1/l) sum_{m in B} m^(-16) H_m(u).
  It is nonzero iff for some integer L>=1 the absolute value after
  restricting x,t<=L exceeds 2^756(1/L+2|u|^(L+1)) times the sum over
  matching B of (1/l) sum_{m in B} m^(-14). The termwise circle trace
  using exterior cycle expansions has absolutely summable coefficients.
  Its negative frequencies have nonpositive coefficients with exponential
  decay iff there are finitely many primitive minus cycles.
  There are exactly ten simple poles in |u|<=r_* where
  r_*=(1-722/(1000(3M-1)))^2. They come from the cycles through
  1,5,17. Let R be the supremum of radii <=1 giving ten poles in the
  open disk. For integer K>=M take r(K) the least radius of another
  cycle with minimum and length both <=K, default 1. Then
  max(r_*,min(r(K),1-504/K))<=R<=r(K). R=1 iff the three cycles
  exhaust the positive odd minus cycles. Infinitely many primitive
  minus cycles force poles accumulating at +1.
  [map: odd returns for offsets +1 and -1]
status: proved
tier: 0
depends_on: []
created: 2026-12-27T10:46:30Z
updated: 2026-12-27T10:55:41Z
---

# theory/g2_divergence/L16179_poles_from_reflected_cycles

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L16179_poles_from_reflected_cycles/_proof|_proof]]: Reflect inverse words into the minus map. Bound simple paths by
counting parity words, then group first hits by cycle and test the
residues on each lap. Sliding height comparisons bound all further
pole radii.

[[theory/g2_divergence/L16179_poles_from_reflected_cycles/evidence/_index|evidence/]]: Check the two descent floors, the three reflected circuits,
their first-hit certificates and the 665 possible anchors.

***

**A sliding block of 665 sites bounds the distance to any further
pole. Finite searches bracket the exact threshold from both sides.**

## Statement

For $s=\pm1$ and positive odd $x$ put
$$
 g_s(x)=v_2(3x+s),\qquad S_s(x)=(3x+s)2^{-g_s(x)}.
$$
On a segment of distinct odd departures for either map,
$\sum_x1/x\le502$. The product of $3x/(3x+s)$ over those departures
is at least $e^{-168}$ for plus and at most $e^{252}$ for minus.
Every positive start below $M=2^{30}$, after removing any initial
factors of two, reaches $1$ for plus and one of $1,5,17$ for minus.

**(a) Scalar continuation.** On counting $\ell^2$ of positive odds
set $D e_x=3\,2^{-g_+(x)}e_{S_+(x)}$. For each $n\ge0$ and positive
odd $m$, take any positive odd $y\equiv-m\pmod{3^n}$. The inner row
sum in
$$
 \mathcal A(u)=\sum_{n\ge0}u^n\sum_{m>0\ {\rm odd}}m^{-16}
 \sum_{x>0\ {\rm odd}} |(D^n)_{yx}|^2
$$
is independent of the representative. The series converges for
$|u|<1/9$ and continues meromorphically to $|u|<1$.

Use first hits $t=t_m(x)=\min\{j\ge0:S_-^j x=m\}$, omitting misses.
Write $G_t(x)=\sum_{i<t}g_-(S_-^i x)$ and
$$
 H_m(u)=\sum_{x>0\ {\rm odd},\ t_m(x)<\infty}
 (3^t2^{-G_t(x)})^2u^t.
$$
For each primitive minus cycle $B$ of length $\ell_B$ and gap sum
$G_B$ set $b_B=3^{\ell_B}2^{-G_B}>1$ and $r_B=b_B^{-2/\ell_B}$.
The only possible poles are simple and occur among the candidates
$u$ satisfying $b_B^2 u^{\ell_B}=1$ for some $B$. At each candidate
sum over all such matching cycles to obtain
$$
 -\frac{\operatorname{Res}_{u}\mathcal A}{u}
 =\sum_{B\ {\rm matching}}\frac1{\ell_B}
 \sum_{m\in B}m^{-16}H_m(u).
$$
Every positive real candidate is a pole. For any candidate, let
$V_L$ denote the right side restricted to $x,t\le L$. There is a
pole exactly when some integer $L\ge1$ gives
$$
 |V_L|>2^{756}(1/L+2|u|^{L+1})
 \sum_{B\ {\rm matching}}\frac1{\ell_B}\sum_{m\in B}m^{-14}.
$$

**(b) Circle trace.** Sum $m^{-16}H_m$ on nonperiodic terminals.
For $m\in B$ multiply the term by
$-\sum_{k\ge1}b_B^{-2k}u^{-k\ell_B}$ before adding it. On $|u|=1$
this gives an absolutely summable Fourier series. Its coefficients
at strictly negative frequencies are nonpositive. They decay
exponentially exactly when there are finitely many primitive minus
cycles.

**(c) Ten poles.** In the closed disk of radius
$$
 r_*=\left(1-\frac{722}{1000(3M-1)}\right)^2
$$
the poles are exactly the ten distinct candidates from the cycles
through $1,5,17$ with respective $(\ell_B,b_B)$ equal to
$(1,3/2),(2,9/8),(7,2187/2048)$. Let $R$ be the supremum of radii
at most one giving ten poles in the open disk. For any integer
$K\ge M$, let $r(K)$ be the smallest $r_B$ of another cycle with
$\min B\le K$ and $\ell_B\le K$, defaulting to one. Then
$$
 \max\{r_*,\min(r(K),1-504/K)\}\le R\le r(K).
$$
Thus $R$ is computable and equals one exactly when those three
cycles exhaust the positive odd minus cycles. Infinitely many
primitive minus cycles force poles accumulating at $+1$.

## What it says

Negating the row label modulo powers of three pairs the plus
inverse words with minus inverse words. First hits then separate
the transient part of each row from all repeated laps. The finite
witness sums include any cycles sharing a candidate, so the phase
test accounts for possible cancellation.

## What it does not give

The continuation concerns one scalar. It gives no operator inverse
throughout the disk, no stopping test for vanishing residues and
no guarantee of every nonreal phase on an unknown cycle. The trace
is defined term by term even when poles accumulate.

## What was on file and what is new

[[theory/g0_cycles/L14702_three_x_minus_one_cycle_floor/_index|L14702(b)]]
already supplies a minus cycle floor. The earlier working note on
arc energy and reflected rows gives the scalar decomposition and
the ten phases in the open disk of radius $(60002/60003)^2$. The proof here
includes those calculations and derives the larger certified disk,
the two bounds on $R$, the residue witness and the Fourier criterion.

## Standing

Proved, tier 0. The statement and argument come from the working
note *Reflected poles, frequency windows with holes, and the
descent clock*. The card author derived the reflection, residue
and trace formulas and separated other cycles by a sliding height
estimate. A GPT-6.3 Astra reader independent of the source writer
and the card author examined the source argument and the
accompanying code. The reading used the finite calculations as
inputs. No independent verification record or formal proof is
filed.

**Dependency roles.** None. The floor is checked here independently
of the comparison with L14702.

## How to verify

Check the first-hit convention at time zero, the gain bound on
distinct departures, and the discarded terms in the phase test.
From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L16179_poles_from_reflected_cycles/evidence/main.py
~~~

The [finite checks](evidence/_index.md) cover descent below $2^{30}$,
the cyclic sums, their inverse bounds and the 665-site estimate.
They do not exhaust cycles above the floor.

## Roadmap

To conclude $R=1$ one still needs to exclude every further positive
minus cycle. The scalar equivalence leaves open both that question
and the exclusion of escape for the plus map in
[[theory/spine_potential/L529_no_divergent_orbit/_index|L529]].
