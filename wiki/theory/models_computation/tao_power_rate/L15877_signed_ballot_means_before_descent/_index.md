---
name: theory/models_computation/tao_power_rate/L15877_signed_ballot_means_before_descent
desc: |
  Before nominal descent a moving threshold keeps all
  negative contributions zero. The signed mean differs
  from the full parity period by the same scaled correction
  as at descent. A relative lower bound would suffice
  for convergence, and is not established.
tags: []
sources: []
id: L15877
statement: |
  On integers use T(2x)=x, T(2x+1)=3x+2. Let J_i count odd
  departures before i, D_i=2J_i-i, M_i=max_(0<=j<=i) D_j,
  K_i=(1-D_i)[M_i=0]. On positive x let R be first visit
  time to one, zero allowed, infinity on a miss. Use dbar
  and W of L15876, the limiting initial mean of -D_R with
  minus infinity on misses and the mean of min(t,R) at the
  tilted minimum, respectively. Set theta=log_2 3, gamma=1-theta/2,
  c=theta/(2 gamma), B=log_2 X, N=floor(B/gamma).
  For integers 0<p<=N put A=(N-p)/sqrt(N), b=2(B-gamma p)/theta,
  S=sqrt(N)/(1+A), U=sqrt(N) exp(A^2/(2c^2)), f_b(t)=max(t-1-b,0).
  Write L_p^b=1/X times the sum over 1<=x<=X of
  f_b(K_p(x))-f_b(K_p(-x)), F_p^b=2^(-p) times the sum over
  0<=x<2^p of f_b(K_p(x)). All subtracted terms vanish.
  As X tends to infinity with A=o(ln N),
  U(L_p^b-F_p^b) tends to sqrt(2/pi)(dbar-1/2), allowing
  minus infinity, and F_p^b=erfc(b/sqrt(2p))-sqrt(2/pi)/U+o(1/U).
  For absolute a,C>0 eventually a W(S)-C <= U(F_p^b-L_p^b)
  <= C W(S)+C. In particular U F_p^b is comparable to S.
  A relative lower bound L_p^b>=(1-o(1)) F_p^b along any
  such sequence would imply all positive starts visit one.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13856, L15876]
created: 2026-12-27T02:36:37Z
updated: 2026-12-27T02:36:37Z
---

# theory/models_computation/tao_power_rate/L15877_signed_ballot_means_before_descent

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15877_signed_ballot_means_before_descent/_proof|_proof]]: Retain the lattice correction in the full-period mean.
Iterate the digit estimate to logarithmically many scales.
Count surviving paths that reach the stopping strip early
and use their remaining duration to truncate the loss.

[[theory/models_computation/tao_power_rate/L15877_signed_ballot_means_before_descent/evidence/_index|evidence/]]: Sum the clipped score on full parity periods and compare
with the lattice formula. Test the negative threshold
by exact exponentiation.

***

**A threshold depending on the date removes every negative
contribution even before nominal descent. The discrepancy
from a full period retains the same mean delay test.**

## Statement

On integers let $T(2x)=x$, $T(2x+1)=3x+2$. Write $J_i$
for odd departures before $i$ and set
$$
 D_i=2J_i-i,\qquad M_i=\max_{0\le j\le i}D_j,\qquad
 K_i=(1-D_i)[M_i=0].
$$
On positive starts let $R$ be the first visit date to one
including zero, infinite on a miss. As in L15876 let
$\bar d$ be the limiting mean on initial intervals of
$-D_R$, taking value $-\infty$ on misses. For the limiting
law $\pi_*$ of the site at the first minimum of
$2^{i/128}T^i x$, set $W(t)=\mathbb E_{\pi_*}\min(t,R)$.

Use binary logs except $\ln$. Write $\theta=\log 3$,
$\gamma=1-\theta/2$, $c=\theta/(2\gamma)$,
$B=\log X$, and $N=\lfloor B/\gamma\rfloor$.
For each integer $0<p\le N$ put
$$
 A=\frac{N-p}{\sqrt N},\qquad b=\frac{2(B-\gamma p)}\theta,
 \qquad S=\frac{\sqrt N}{1+A},\qquad
 U=\sqrt N\exp(A^2/(2c^2)).
$$
For $f_b(t)=(t-1-b)_+$ compare
$$
 \begin{aligned}
 L_p^b&=\frac1X\sum_{1\le x\le X}
       \big(f_b(K_p(x))-f_b(K_p(-x))\big),\\
 F_p^b&=2^{-p}\sum_{0\le x<2^p}f_b(K_p(x)).
 \end{aligned}
$$
Every subtracted term is zero. As $X\to\infty$ with
$A=o(\ln N)$, allowing a limit of $-\infty$,
$$
 \begin{aligned}
 U(L_p^b-F_p^b)&\longrightarrow\sqrt{2/\pi}\,(\bar d-1/2),\\
 F_p^b&=\operatorname{erfc}(b/\sqrt{2p})
               -\sqrt{2/\pi}/U+o(1/U).
 \end{aligned}                                                 \tag{1}
$$
For absolute constants $a,C>0$ eventually
$$
 aW(S)-C\le U(F_p^b-L_p^b)\le C W(S)+C.                         \tag{2}
$$
In particular $U F_p^b\asymp S$. Along any such sequence,
$L_p^b\ge(1-o(1)) F_p^b$ would imply that every positive
integer visits one.

## What it says

The full-period reference can be smaller than every inverse
power of $N$. In this range the error scale in (1) is
smaller still. The comparison measures the truncated delay
at scale $\sqrt N/(1+A)$ and counts misses as infinite.

## What it does not give

The argument supplies no relative lower bound approaching
one. It does not evaluate the unshifted mean at these
earlier dates or assume that escaping paths have limiting
speeds.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13858_positive_ballot_sums/_index|L13858]] compares reciprocal ballot sums
and their reflections in a full period. L15876 compares
ordinary signed scores from the descent date onward. Here
the reference is a clipped full-period mean and the date
can precede descent by more than $\sqrt N$ steps.

**The search behind "new".** On 2026-12-27 the ledger,
theory, research, and library were searched for moved
threshold, signed score, signed ballot, ballot mean,
and ballot height. The comparison is limited to this
corpus. No outside literature search was made.

## Standing

Proved, tier 0. The argument comes from working texts on
the signed mean and on earlier ballot dates. The card
author (GPT-6) read the signed argument and the earlier
stopping estimates and derived the comparison here, including
the lattice correction and the growing-shift tail.
No independent verification record is filed.
A separate GPT-6 reader checked the argument in the working
text at the stated hypotheses. This reading confers no tier.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13856_the_mean_terminal_valuation/_index|L13856 (1)]] supplies the input class
comparison. Its proof in Sections 2–3 supplies the digit
recursion needed for the sharper error here.
[[theory/models_computation/tao_power_rate/L15876_second_order_ballot_means/_index|L15876]] gives the extended mean and
delay law. Its proof supplies the finite head estimates,
phase average, and stopped walk estimates used below.
Both inputs are tier 0.

## How to verify

In the [proof](_proof.md) check the first lattice point
strictly above the threshold, the digit error against
$1/U$, and the scaling of the remaining duration for
unbounded $A$. The
[[theory/models_computation/tao_power_rate/L15877_signed_ballot_means_before_descent/evidence/_index|finite checks]] compare the
full-period formula with direct counts and test the
negative cutoff.

## Roadmap

The two comparisons are proved. The relative lower bound
in the statement would exclude every positive miss.
