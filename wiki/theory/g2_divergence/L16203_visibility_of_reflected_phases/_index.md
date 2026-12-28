---
name: theory/g2_divergence/L16203_visibility_of_reflected_phases
desc: |
  A reflected descent check below three times 2^33 enlarges the
  disk with exactly ten poles. Rank bounds how many phases can
  disappear. For a unique cycle with coprime length and twice
  its duration, a missing phase forces a radical in a real field.
tags: []
sources: []
id: L16203
statement: |
  On positive odds write g_s(x)=v_2(3x+s), S_s(x)=(3x+s)/2^g_s(x)
  for s=+1,-1. A segment of distinct odd departures for either sign
  has reciprocal sum <=502, with product of 3x/(3x+s) >=exp(-168)
  for plus and <=exp(252) for minus. All positive starts below
  M=3*2^33 reach one of 1,5,17 for minus, using initial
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
  Fix any candidate radius. Take all cycles B there, L the lcm of
  their lengths, xi=exp(2 pi i/L), lambda=G/l, alpha=2^(2 lambda).
  Choose a marker m per B. For 0<=j<l define C(B,j) by summing
  4^(v G-G_t(x)) over positive odd x with first minus hit of m
  at t=j+v l, v>=0, G_t(x) the total gap through t steps.
  Let q be the rational rank of all these masses and D' the degree
  of alpha over Q(xi). For d the reduced denominator of 2 lambda,
  D'=d or, only for even d, d/2. On the grid u=alpha*xi^k/9 each
  orbit of k -> k+L/D' mod L containing a pole has at least ceil(D'/q)
  poles and no q consecutive missing positions along any generator.
  For a unique B with gcd(2G,l)=1 the orbit is the entire grid.
  The polynomial sum_{0<=i<l} (S_-^i m)^(-16)4^(-G_i(m))z^i
  cannot vanish at z=alpha*xi^k. A missing phase of order s forces
  2^(1/p) in Q(C(B,j)/C(B,0) for all j) for some prime p dividing s.
  If only the positive pole survives, C(B,j)/C(B,0)=alpha^(-j)
  and q=l in this unique coprime case.
  [map: odd returns for offsets +1 and -1]
status: proved
tier: 0
depends_on: []
created: 2026-12-27T11:50:24Z
updated: 2026-12-27T11:55:10Z
---

# theory/g2_divergence/L16203_visibility_of_reflected_phases

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L16203_visibility_of_reflected_phases/_proof|_proof]]: Reflect inverse words into the minus map. First-hit series isolate the
poles, and a sliding height estimate separates further laps. On each
radius, use the rational rank of the entrance masses and the real
radicals in their ratio field to test phase loss.

[[theory/g2_divergence/L16203_visibility_of_reflected_phases/evidence/_index|evidence/]]: Check the minus floor, pole masses, cyclic supports and edited paths.

***

**Ten poles are visible through a certified radius. Farther out,
even when cycles share a radius, rational rank limits consecutive
missing phases on each orbit containing a pole.**

## Statement

For $s=\pm1$ and positive odd $x$ put
$$
 g_s(x)=v_2(3x+s),\qquad S_s(x)=(3x+s)2^{-g_s(x)}.
$$
On a segment of distinct odd departures for either map,
$\sum_x1/x\le502$. The product of $3x/(3x+s)$ over those departures
is at least $e^{-168}$ for plus and at most $e^{252}$ for minus.
Every positive start below $M=3\cdot2^{33}$, after removing initial
factors of two, reaches one of $1,5,17$ for minus.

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

**(d) Shared radii.** Fix any candidate radius. All cycles there
have the same $\lambda=G_B/\ell_B$. Put $\alpha=2^{2\lambda}$,
$L=\operatorname{lcm}_B\ell_B$ and $\xi=\exp(2\pi i/L)$.
For each cycle choose $m\in B$. Use the full convergent masses
$$
 C_{B,j}=\sum_{v\ge0}
 \sum_{\substack{x>0\ {\rm odd}\\ t_m(x)=j+v\ell_B}}
 4^{vG_B-G_{j+v\ell_B}(x)},\qquad 0\le j<\ell_B.
$$
Let $q$ be the dimension of their joint rational span and let
$D'$ be the degree of $\alpha$ over $\mathbb Q(\xi)$. For $d$
the reduced denominator of $2\lambda$, either $D'=d$ or $d$ is
even and $D'=d/2$. On the grid $u=\alpha\xi^k/9$ each orbit of
$k\mapsto k+L/D'\pmod L$ containing a pole has at least
$\lceil D'/q\rceil$ poles. In any ordering along a generator
of this shift group there is no run of $q$ missing positions
on such an orbit.

**(e) One cycle.** Suppose exactly one $B$ has this radius and
$\gcd(2G_B,\ell_B)=1$. The shift orbit is the whole grid and the
terminal polynomial
$$
 \sum_{i=0}^{\ell_B-1}(S_-^i m)^{-16}4^{-G_i(m)}z^i
$$
is nonzero at every $z=\alpha\xi^k$. If the phase $\xi^k$ of
order $s$ is missing, then for some prime $p\mid s$,
$$
 2^{1/p}\in\mathbb Q(C_{B,j}/C_{B,0}:0\le j<\ell_B).
$$
If only the positive pole survives, $C_{B,j}/C_{B,0}=\alpha^{-j}$
for all $j$ and $q=\ell_B$.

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
is defined term by term even when poles accumulate. Rank tests on
finite truncations do not determine the rank in (d).

## What was on file and what is new

[[theory/g0_cycles/L14702_three_x_minus_one_cycle_floor/_index|L14702(b)]]
already supplies a minus cycle floor. The working notes on
reflected rows give the scalar decomposition, first-hit test,
circle trace and radius brackets with a $2^{30}$ floor. Here the
reflected sieve raises the floor to $3\cdot2^{33}$ and enlarges
the closed disk. Parts (d) and (e) constrain zeros of the residue
by the arithmetic of the full entrance sums.

## Standing

Proved, tier 0. The [proof](_proof.md) develops the reflected-row
argument from the notes on overlapping inverse counts and the
descent clock. It derives the disk and both arithmetic tests.
A GPT-6.3 Astra reader independent of the source and card writers
examined the source argument and verifier logic, taking the sieve
counts, cyclic inversions and sliding comparisons as inputs.
No formal verification is claimed.

**Dependency roles.** None. The floor is checked here independently
of the comparison with L14702.

## How to verify

Check the first-hit convention at time zero, the gain bound on
distinct departures, and the discarded terms in the phase test.
From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L16203_visibility_of_reflected_phases/evidence/main.py
~~~

The [finite checks](evidence/_index.md) cover minus descent below $3\cdot2^{33}$,
the cyclic sums, their inverse bounds and the 665-site estimate.
They do not exhaust cycles above the floor.

## Roadmap

To conclude $R=1$ one still needs to exclude every further positive
minus cycle. The scalar equivalence leaves open both that question
and the exclusion of escape for the plus map in
[[theory/spine_potential/L529_no_divergent_orbit/_index|L529]].
