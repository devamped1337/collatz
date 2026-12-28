---
name: theory/models_computation/tao_power_rate/L15876_second_order_ballot_means
desc: |
  On every date at or after nominal descent, the difference
  between positive and negative ballot scores has a common
  second-order limit. Its finiteness is equivalent to finite
  mean delay from the tilted minimum, with misses counted as
  infinite. No such bound is assumed or obtained.
tags: []
sources: []
id: L15876
statement: |
  On integers use T(2x)=x, T(2x+1)=3x+2. Write J_i for odd
  departures before i, D_i=2J_i-i, M_i=max_(0<=j<=i) D_j,
  K_i=(1-D_i)[M_i=0]. For positive x let R be the first visit
  time to one, zero allowed, infinity on a miss. Let d=-D_R
  on visits and minus infinity on misses, ell the first date
  minimizing 2^(i/128) T^i x, Z=T^ell x and pi_* its limiting
  law on initial intervals. Put A_i=log_2(T^i x)-D_i. Use
  E_X for 1/X times summation over integers 1<=x<=X. Then
  D_*=lim E_X(-D_ell) exists finite, and lim E_X d equals
  dbar=D_*+E_(pi_*) d=lim_(m to infinity) lim_(X to infinity)
  E_X A_(ell+m), allowing minus infinity. Write gamma=1-(log_2 3)/2,
  N=floor((log_2 X)/gamma), L_p=E_X(K_p(x)-K_p(-x)).
  For every integer p>=N>0 each negative score vanishes.
  As X tends to infinity, uniformly for integers p>=N,
  sqrt(N)(L_p-1) tends to sqrt(2/pi)(dbar-1/2), and
  sqrt(N)(E_X H-1) tends to sqrt(2/pi)(dbar-1), with H the
  exponent of two in the final fixed point of the map fixing
  odd x and sending even x to (3x+2^(v_2(x)))/4. Both limits
  are finite iff E_(pi_*) R is finite. Write W(t)=E_(pi_*) min(t,R),
  P(t)=Pr_(pi_*)(R>t). For absolute a,C>0 and all large X,
  a W(sqrt(N))-C <= sqrt(N)(1-L_p) <= C W(sqrt(N))+C.
  For any choice p>=N, L_p>=1-O(N^(-delta)) for all large X
  with fixed 0<delta<1/2 iff P(t)=O(t^(-2 delta)), implying
  R(x)=O(x^(1/(2 delta))). At delta=1/2 the criterion is finite
  E_(pi_*) R, implying R(x)=o(x). Some positive power bound
  holds iff R(x)=O(x^C) for some C. For 0<beta<1, any X_n with
  N=n and integers p_n>=n, sum_(n>=1) n^(beta/2-1)
  max(0,1-L_(p_n)(X_n)) is finite iff E_(pi_*) R^beta is finite.
  [map: shortcut T and decreasing map]
status: proved
tier: 0
depends_on: [L13778, L13814, L13856]
created: 2026-12-27T02:36:37Z
updated: 2026-12-27T02:36:37Z
---

# theory/models_computation/tao_power_rate/L15876_second_order_ballot_means

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15876_second_order_ballot_means/_proof|_proof]]: Count the tilted minima after one odd step. Use a
renewal sum for the prefix and an alternating sum for
the phase. At a stopped fair walk, compare the remaining
loss with the truncated delay from the minimum.

[[theory/models_computation/tao_power_rate/L15876_second_order_ballot_means/evidence/_index|evidence/]]: Check the negative gap throughout initial intervals,
the first tilted minimum after one odd departure, and
the late pair of scores against the decreasing map.

***

**After nominal descent the signed ballot mean has the same
second-order correction at every date. The correction for a
decreasing map differs by half a unit times the survival
constant.**

## Statement

Use $T(2x)=x$, $T(2x+1)=3x+2$ on integers. Write $J_i$ for
odd departures before $i$ and set
$$
 D_i=2J_i-i,\qquad M_i=\max_{0\le j\le i}D_j,\qquad
 K_i=(1-D_i)[M_i=0].
$$
Use binary logs except $\ln$. For positive $x$, let $R(x)$
be the first date at one, including zero, infinite on a miss.
Put $d(x)=-D_{R(x)}(x)$ on hits and $-\infty$ on misses.
Let $\ell(x)$ be the first minimizing date of $2^{i/128}T^i x$
over $i\ge0$, $Z(x)=T^{\ell(x)}x$, and $\pi_*$ the limiting
law of $Z$ on initial intervals. Write
$$
 E_X f=X^{-1}\sum_{1\le x\le X}f(x),\qquad
 A_i(x)=\log T^i x-D_i(x).
$$
Then $D_*=\lim_{X\to\infty}E_X(-D_\ell)$ exists and is
finite. With $-\infty$ allowed,
$$
 \lim_{X\to\infty}E_X d
   =\bar d=D_*+\mathbb E_{\pi_*}d
   =\lim_{m\to\infty}\lim_{X\to\infty}E_X A_{\ell+m}.           \tag{1}
$$
The outer limit decreases.

Write $\theta=\log 3$, $\gamma=1-\theta/2$,
$N=\lfloor(\log X)/\gamma\rfloor$, and put
$$
 L_p(X)=E_X\big(K_p(x)-K_p(-x)\big).
$$
For integers $p\ge N>0$, $K_p(-x)=0$ throughout this sum.
Let $H(x)$ be the exponent of two at the eventual fixed
point of the map fixing odd $x$ and sending even $x$ to
$(3x+2^{v_2(x)})/4$. As $X\to\infty$, uniformly for integer
$p\ge N$ with no upper restriction,
$$
 \begin{aligned}
 \sqrt N(L_p(X)-1)&\to\sqrt{2/\pi}\,(\bar d-1/2),\\
 \sqrt N(E_X H-1)&\to\sqrt{2/\pi}\,(\bar d-1).
 \end{aligned}                                                \tag{2}
$$
Both limits are finite exactly when $\mathbb E_{\pi_*}R<\infty$.

Set $W(t)=\mathbb E_{\pi_*}\min(t,R)$,
$P(t)=\Pr_{\pi_*}(R>t)$. For absolute $a,C>0$, all large
$X$, and all $p\ge N$,
$$
 aW(\sqrt N)-C\le\sqrt N(1-L_p(X))\le C W(\sqrt N)+C.          \tag{3}
$$
For any choice of such dates and fixed $0<\delta<1/2$,
$L_p(X)\ge1-O(N^{-\delta})$ for all large $X$ if and only
if $P(t)=O(t^{-2\delta})$. This implies
$R(x)=O(x^{1/(2\delta)})$. At $\delta=1/2$ the criterion
is $\mathbb E_{\pi_*}R<\infty$, implying $R(x)=o(x)$.
Some positive power saving holds exactly when $R(x)=O(x^C)$
for some $C>0$. For $0<\beta<1$, any $X_n$ with $N=n$,
and integers $p_n\ge n$,
$$
 \sum_{n\ge1} n^{\beta/2-1}(1-L_{p_n}(X_n))_+<\infty
 \quad\Longleftrightarrow\quad
 \mathbb E_{\pi_*}R^\beta<\infty.                              \tag{4}
$$

## What it says

A lower bound $1-O(N^{-1/2})$ along even one unbounded
sequence would give finite mean delay. A lower bound
$1-o(1)$ on such a sequence would already force every
positive start to visit one.

## What it does not give

Neither lower bound is proved. Truncating (1) at any
fixed $m$ bounds the correction from above. Even if all
positive inputs visit one, integrability would still need
to be established.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13856_the_mean_terminal_valuation/_index|L13856]] gives the leading mean of $H$.
[[theory/models_computation/tao_power_rate/L14206_higher_differences_of_the_signed_row/_index|L14206]] signs reciprocals by the last
pair of departures on the balanced row.
[[theory/models_computation/tao_power_rate/L15479_parity_sums_and_remaining_delay/_index|L15479]] compares a reciprocal sum of
parity signs with truncated delay. Here the summation is
ordinary counting on an initial interval with a running
barrier. It keeps misses in both (2) and (3).

**The search behind "new".** On 2026-12-27 the ledger,
theory, research, and library were searched for signed
ballot, signed score, ballot mean, terminal valuation,
and moments of the tilted minimum. The comparison concerns
this corpus. No outside literature search was made.

## Standing

Proved, tier 0. The statement and argument come from a
working text on signed ballot means. The card author (GPT-6)
read it in full and derived the two limits and the truncated
comparison here. The proof uses strict arrivals to count
each head and an alternating renewal sum for the phase.
No independent verification record is filed.
A separate GPT-6 reader checked the argument in the working
text at the stated hypotheses. This reading confers no tier.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (a)]] supplies the tilted law
and its mass on fertile heads.
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814 (1)]] counts strict arrivals
uniformly at zero binary and ternary precision.
[[theory/models_computation/tao_power_rate/L13856_the_mean_terminal_valuation/_index|L13856 (1)]] compares input classes
while retaining the excess, its maximum, and the site.
Its proof (11) supplies the allowance identity for $H$.
The author used these tier 0 inputs as given.

## How to verify

In the [proof](_proof.md) check the deletion of the head
itself, the mean of the prefix before truncating the
remaining loss, and the phase calculation on the entire
residual interval. The
[[theory/models_computation/tao_power_rate/L15876_second_order_ballot_means/evidence/_index|finite checks]] test the negative
gap, the head selection, and the split of the actual score.

## Roadmap

The limits and tests are proved. Resolving either lower
bound would require control of the tail of $R$ under $\pi_*$.
