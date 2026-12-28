---
name: theory/g0_cycles/L16168_parity_words_from_excursions
desc: |
  The climb from a cycle minimum and the final descent force
  distinct parity words. A second bound relates the common
  divisor of the period and odd count to Fourier phases and
  words near the minimum. It assumes a simple integer lap.
tags: []
sources: []
id: L16168
statement: |
  Use T(x)=x/2 for even x, (3x+1)/2 for odd x, lg=log_2 and
  theta=lg 3. Take a positive integer cycle other than 1,2 in
  its least period S with p odd departures, least and greatest
  odd sites m_0,m_1, eta=S-p theta, d=gcd(p,S), P=p/d, U=S/d.
  Let K(t),K_1(t) count distinct cyclic parity words of integer
  length t>=1 starting at all sites and odd sites respectively.
  (a) If lg m_0<t<=lg m_1, then K_1(t)>=F(t) and
  K(t)>=F(t)+t-1-lg m_0, where F(t)=(t-lg m_0-eta)/(theta-1).
  If t>lg m_1 then K_1(t)=p. Along any such cycles as p grows
  with lg p=o(t), t=o(p), K_1(t)>=(1/(theta-1)-o(1))t and
  K(t)>=(theta/(theta-1)-o(1))t.
  (b) Number odd dates 0=A_0<...<A_(p-1)<S. Set E_j=P A_j-Uj.
  For each occupied E use I_E={floor(j/P):E_j=E}. Let Lambda
  count d-th roots z with sum_(h in I_E) z^h nonzero for some E.
  Write n_0=floor(lg(m_0/9)), N_0=9*2^15. Among K_1(n) words let
  G(n) count those with j ones satisfying 2^n<(45/12)(3+1/N_0)^j.
  Then d<=Lambda card(I_(max E))<=38 Lambda sum_(k>=0) 2^(-k)G(n_0+k).
  (c) Remove all cyclotomic factors from sum_j Z^(E_j-min E) and
  let r be the remaining degree. For r<P/(4(1+2 ceil(16 lg p))),
  t=floor(P^gamma) lies in the interval of (a) eventually for every
  fixed 0<gamma<1/2. If all remaining irreducible factor degrees
  over the rationals are at most p^o(1), the same holds for every
  fixed 0<gamma<1. In this last case, if G(n)<=C(1+n)^b for all n>=1
  with fixed b,C>0 and Lambda<=p^(delta+o(1)) for fixed 0<=delta<1,
  then d<=p^(delta+o(1)) and lg(m_1/m_0)>=p^(1-delta-o(1)).
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L16161, L16167]
created: 2026-12-27T10:47:17Z
updated: 2026-12-27T10:55:41Z
---

# theory/g0_cycles/L16168_parity_words_from_excursions

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L16168_parity_words_from_excursions/_proof|_proof]]: Count distinct parity words on two disjoint arcs. Compare
the missing Fourier phases with the words near the minimum
by partitioning the dates of the lap.

[[theory/g0_cycles/L16168_parity_words_from_excursions/evidence/_index|evidence/]]: Test excursions up to a first drop, count the missing
phase orders on marked parity words, and check a separate
finite comparison of the excess with one.

***

**Two disjoint portions of one lap force distinct parity
words at every integer scale between the logarithms of
the extreme odd labels.**

## Statement

Let $T$ halve even $x$ and take odd $x$ to $(3x+1)/2$. Use
$\theta=\log_2 3$. Take a positive integer cycle
other than $1,2$ in its least period $S$, with $p$ odd
departures and least and greatest odd labels $m_0,m_1$.
Set $\eta=S-p\theta$, $d=\gcd(p,S)$, $P=p/d$, and $U=S/d$.

**(a) Words on the excursion.** For integers $t\ge1$, count
distinct length-$t$ words of departure parities on the periodic
extension. Write $K(t)$ for all starts and $K_1(t)$ for odd
starts. At each $\log_2 m_0<t\le\log_2 m_1$,
$$
 F(t)=\frac{t-\log_2 m_0-\eta}{\theta-1},\qquad
 K_1(t)\ge F(t),\quad K(t)\ge F(t)+t-1-\log_2 m_0.
$$
If $t>\log_2 m_1$, then $K_1(t)=p$. Along any sequence with
$p\to\infty$, $\log_2 p=o(t)$, and $t=o(p)$,
$$
 K_1(t)\ge\left(\frac1{\theta-1}-o(1)\right)t,\qquad
 K(t)\ge\left(\frac{\theta}{\theta-1}-o(1)\right)t.
$$

**(b) Surviving phases.** Number the odd departure dates
$0=A_0<\cdots<A_{p-1}<S$ and put $E_j=P A_j-Uj$.
At each occupied value $E$ put
$I_E=\{\lfloor j/P\rfloor:E_j=E\}$. Let $\Lambda$ count
the $d$-th roots $z$ for which $\sum_{h\in I_E}z^h\ne0$
for some $E$. Set $n_0=\lfloor\log_2(m_0/9)\rfloor$ and
$N_0=9\cdot2^{15}$. Among the words counted by $K_1(n)$
let $G(n)$ count those with $j$ ones satisfying
$2^n<(45/12)(3+1/N_0)^j$. Then
$$
 d\le\Lambda |I_{\max_j E_j}|
 \le38\Lambda\sum_{k\ge0}2^{-k}G(n_0+k).
$$

**(c) Scales forced by degree.** Remove all cyclotomic factors
from $\sum_j Z^{E_j-\min_i E_i}$ and let $r$ be the degree
left over. As $p\to\infty$, if
$r<P/(4(1+2\lceil16\log_2 p\rceil))$, then
$t=\lfloor P^\gamma\rfloor$ lies in the excursion interval
of (a) eventually for each fixed $0<\gamma<1/2$.
If the remaining irreducible factor degrees over the rationals
are all bounded by $p^{o(1)}$, this holds for each fixed
$0<\gamma<1$. Under the latter hypothesis suppose in addition
that $G(n)\le C(1+n)^b$ for all $n\ge1$ with fixed $b,C>0$
and $\Lambda\le p^{\delta+o(1)}$ for fixed $0\le\delta<1$.
Then
$$
 d\le p^{\delta+o(1)},\qquad
 \log_2(m_1/m_0)\ge p^{1-\delta-o(1)}.
$$

## What it says

Each site below $2^t$ has its own length-$t$ word because
these words determine residues modulo $2^t$. The climb to the
first crossing supplies odd starts. After the final crossing,
the halvings back to the minimum supply further starts. The
phase count in (b) restricts how many blocks of $P$ odd
departures can share the same reduced period.

## What it does not give

Part (b) supplies no uniform small upper bound on $\Lambda$
or $G$. Counting distinct labels requires a least period
and the positive integer grid. Neither rational cycles nor
a nonperiodic escape are covered.

## What was on file and what is new

The cycle register includes
[[theory/g0_cycles/L13629_circular_factor_complexity_cycle_ceilings/_index|L13629 on circular complexity and prefix growth]].
Under a rational Subspace Theorem hypothesis,
[[theory/g2_divergence/L14402_factor_counts_and_initial_height/_index|L14402 gives factor bounds on distinct segments]].
Here (a) counts odd starts separately with explicit finite
bounds, and (b) couples a restricted count to the Fourier
support of the block indicators. Neither comparison supplies
a premise.

## Standing

Proved, tier 0. The statement and argument come from working
notes on excursion counts and phases near the minimum.
A separate GPT-6.3 Astra reader examined the source independently
of its writer and the card author. The card author derived
the two arc counts, the case above the odd maximum, the phase
estimate using the shifted date partition, and the consequences
for growing periods. The separate small descent certificate was
read for comparison only. No independent verification record or
formal proof is filed.

**Dependency roles.**
[[theory/g0_cycles/L16161_periodic_excess_clock/_index|L16161 supplies the minimum floor and the ceiling]]
for (a) and (b).
[[theory/g0_cycles/L16167_radial_gap_polynomial/_index|L16167 bounds the minimum, reduced period, and odd range]]
and its arc identity places the maximum deviation sites
below twice the minimum in (b).

## How to verify

In the [proof](_proof.md), check that the two counted portions
are disjoint, then check the six admissible lifts and the
strict condition defining $G$. From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L16168_parity_words_from_excursions/evidence/main.py
~~~

The [finite checks](evidence/_index.md) cover excursions and
phase counts. They do not establish the hypotheses in (c)
for all cycles.

## Roadmap

A bound on the surviving phases together with the near-minimum
word counts would control $d$ in (b). A further obstruction to
the large range in (c) would still be needed to exclude that
class of cycles.
