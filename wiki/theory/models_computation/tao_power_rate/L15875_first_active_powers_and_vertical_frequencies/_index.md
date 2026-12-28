---
name: theory/models_computation/tao_power_rate/L15875_first_active_powers_and_vertical_frequencies
desc: |
  The first doubling that gives a positive terminal exponent
  yields a positive cutoff sum. The Dirichlet sums by exponent
  are absolutely summable over exponents off a discrete set of
  frequencies. At fixed odd count the local limit holds with
  every polynomial weight. The visiting density is undetermined.
tags: []
sources: []
id: L15875
statement: |
  Use positive T(2x)=x, T(2x+1)=3x+2. Let P fix odd x and take
  even x to (3x+2^(v_2(x)))/4, H the exponent of two in its final
  fixed point. Write J_i for odd departures before i, D_i=2J_i-i,
  M=sup_(i>=0) D_i, A(x)=x 2^M, V the visitors to one, rho their
  density, tau first visit including date zero, n=J_tau, L=M-D_tau,
  q=x 3^n 2^(-tau) on V. Let mu be the limiting measure of q on
  visitors through X with weights 1/X. Put d=ln(4/3). A is infinite
  off V. On V the first positive H(2^r x), r>=0, occurs at r=M
  with value L and then grows by one per step. For Re s>=1 let
  a_s(x)=3[x=2 mod 3] * (x-1/2)^(-s)-x^(-s),
  z(s)=2^(1-s)/(1+sqrt(1-exp(-d(s-1)))) with principal square root.
  For Y>=1 sum_(A<=Y) a_1(x) is the nonnegative sum (1) and tends
  to d rho. For integers k>=1 put S_k(s)=sum_(H(x)=k) x^(-s),
  S_0=0. Then S_k=z S_(k-1)+U_k with
  U_k=3^(s-1) z^2 sum_(x in V,L=k) a_s(x) z^M in increasing order,
  U continuous in first norm. For real t with td outside 2 pi Z,
  sum_k abs(S_k(1+it)) is O_epsilon((2+abs(t))^epsilon divided
  by the square root of distance from td/(2 pi) to Z) for every
  epsilon>0. At each fixed m in Z let t_m=2 pi m/d, s_m=1+i t_m.
  For fixed complex b with Re b>=0, z(s_m)^(-k) S_k(s_m+b/k^2)
  tends to d exp(-sqrt(d b)) integral q^(-i t_m) dmu(q).
  For integer n>=0 write B_n(k)=sum_(H=k,J_tau=n) 1/x. With
  u=k/sqrt(n) as n tends to infinity, n B_n(k) differs from
  d rho u exp(-u^2/4)/(2 sqrt(pi)) by o((1+u)^(-a)) uniformly
  in k>=1 for every fixed a>0. Thus sqrt(n) sum_k B_n(k) tends
  to d rho/sqrt(pi) and sum_k k B_n(k) to d rho. Both tails for
  k>n^(1/2+epsilon) are smaller than every inverse power of n
  for each fixed epsilon>0. [map: shortcut T and decreasing map P]
status: proved
tier: 0
depends_on: [L13856, L13857, L13863]
created: 2026-12-27T02:36:37Z
updated: 2026-12-27T02:51:50Z
---

# theory/models_computation/tao_power_rate/L15875_first_active_powers_and_vertical_frequencies

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15875_first_active_powers_and_vertical_frequencies/_proof|_proof]]: Mark both the allowance and the first positive terminal
exponent. Cancel a quadratic kernel and sum the trit
errors by their labels. Marking odd departures instead
gives a first passage kernel with a correction at one.

[[theory/models_computation/tao_power_rate/L15875_first_active_powers_and_vertical_frequencies/evidence/_index|evidence/]]: Compare the two positive sums with the signed cutoff.
Check first active powers and exact coefficients on
the tree of first visits to one.

***

**The first input in each doubling sequence that ends at a
positive power of two gives a recurrence for the Dirichlet
sums at all exponents.**

## Statement

On positive integers put $T(2v)=v$, $T(2v+1)=3v+2$. Let
$P$ fix odd $x$ and send even $x$ to $(3x+2^{v_2(x)})/4$.
Write $H(x)$ for the exponent of two in the eventual fixed
point of $P$. Let $J_i$ count odd departures before $i$ under
$T$, $D_i=2J_i-i$, and put
$$
 M(x)=\sup_{i\ge0}D_i(x),\qquad A(x)=x2^{M(x)},\qquad d=\ln(4/3).
$$
Write $V$ for the visitors to one and $\rho$ for their natural
density. On $V$ let $\tau$ be the first visit date including
zero, $n(x)=J_{\tau(x)}(x)$, and
$$
 L(x)=M(x)-D_{\tau(x)}(x),\qquad
 q(x)=x3^{n(x)}2^{-\tau(x)},\qquad
 \mu=\lim_{X\to\infty}\frac1X\sum_{\substack{x\le X\\x\in V}}\delta_{q(x)}
$$
with weak limit of mass $\rho$. Off $V$, $A=\infty$ and
$H(2^r x)=0$ for all integers $r\ge0$. On $V$ the first
positive value occurs at $r=M(x)$, equals $L(x)$, and
increases by one at each further doubling.

For $\Re s\ge1$ put
$$
 a_s(x)=3[x\equiv2\bmod3]\,(x-1/2)^{-s}-x^{-s},\qquad
 z(s)=\frac{2^{1-s}}{1+\sqrt{1-e^{-d(s-1)}}}
$$
using principal square roots. For real $Y\ge1$, with $u$
running over positive odd integers,
$$
 \sum_{A(x)\le Y}a_1(x)
 =2\sum_{A(Tu)\le Y<A(u)}\frac1u
  +\sum_{A(u)\le Y}\frac{2^{-\lfloor\log_2(Y/u)\rfloor}}u
 \longrightarrow d\rho.                                      \tag{1}
$$
The second sum is $O((\ln Y)^{-1/2})$ as $Y\to\infty$.

Put $S_0=0$ and for integers $k\ge1$ set
$$
 S_k(s)=\sum_{H(x)=k}x^{-s},\qquad
 U_k(s)=3^{s-1}z(s)^2\sum_{\substack{x\in V\\L(x)=k}}
                               a_s(x)z(s)^{M(x)} .
$$
Take the latter sum in increasing order. On this closed
half-plane $U$ is continuous in first norm and
$$
 S_k(s)=z(s)S_{k-1}(s)+U_k(s).                                \tag{2}
$$
For real $t$ with $td\notin2\pi\mathbb Z$, and every
$\epsilon>0$, with distance to the nearest integer denoted
by $\|\cdot\|$,
$$
 \sum_{k\ge1}|S_k(1+it)|\ll_\epsilon
          \frac{(2+|t|)^\epsilon}{\sqrt{\|td/(2\pi)\|}}.        \tag{3}
$$
For each fixed integer $m$ write $t_m=2\pi m/d$,
$s_m=1+it_m$, and $z_m=z(s_m)$. For fixed complex $b$
with $\Re b\ge0$,
$$
 \lim_{k\to\infty}z_m^{-k}S_k(s_m+b/k^2)
   =d e^{-\sqrt{db}}\int q^{-it_m}\,d\mu(q).                  \tag{4}
$$

Finally, with $k\ge1$ and integer $n\ge0$, let $B_n(k)$
sum $1/x$ on $H(x)=k$, $n(x)=n$. These are first visits
at date $2n+k$. As $n\to\infty$, writing $u=k/\sqrt n$,
for every fixed $a>0$,
$$
 \sup_{k\ge1}(1+u)^a\left|n B_n(k)-
     \frac{d\rho}{2\sqrt\pi}u e^{-u^2/4}\right|\to0.            \tag{5}
$$
In particular
$$
 \sqrt n\sum_{k\ge1}B_n(k)\to d\rho/\sqrt\pi,\qquad
 \sum_{k\ge1}kB_n(k)\to d\rho.                                 \tag{6}
$$
For every fixed $\epsilon>0$ the tails past
$n^{1/2+\epsilon}$ in both expressions are smaller than
every fixed inverse power of $n$.

## What it says

For real $s\downarrow1$, the sum over all $k$ of $S_k(s)$
is asymptotic to $\sqrt d\,\rho/\sqrt{s-1}$. In (4) the
mass $1/x$ at $H(x)=k$ projected to
$(\ln x/k^2,\ln x-k\ln2\bmod d)$ has a product limit of
mass $d\rho$. The first normalized marginal has density
$\sqrt d\,e^{-d/(4v)}/(2\sqrt\pi\,v^{3/2})$ on $v>0$.
The second is the law of $\ln q\bmod d$ under $\mu/\rho$.

## What it does not give

The first norm estimate in (3) sums over exponents after
summing each Dirichlet series. It does not give absolute
summability over all individual inputs. The finite truncations
in (6) approximate the sums and do not establish $\rho=1$.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13857_the_reciprocal_mass_of_one_power/_index|L13857]] gives the real cutoff law and variation
of $S_k(1)$. [[theory/models_computation/tao_power_rate/L13858_positive_ballot_sums/_index|L13858]] allows later visits
on a ballot word. [[theory/models_computation/tao_power_rate/L13863_first_visit_products_at_fixed_odd_count/_index|L13863]] fixes the odd
count without the barrier. Here the complex source in (2)
controls all nonresonant frequencies. The polynomial weights
in (5) allow summing the first moment in (6), which a
quadratically weighted uniform error alone would not justify.

**The search behind "new".** On 2026-12-27 the ledger,
theory, research, and library were searched for first active
power, first-visit product, vertical frequency, ballot height,
and terminal valuation. This comparison is local. No outside
literature search was made.

## Standing

Proved, tier 0. The statement and argument come from a
working text on first active powers. The card author (GPT-6)
read the text in full and derived the cutoff formula, the
frequency estimates, and the weighted limit, including the
correction for the first visit at time zero. No independent
verification record is filed.
A separate GPT-6 reader checked the argument in the working
text at the stated hypotheses. This reading confers no tier.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13856_the_mean_terminal_valuation/_index|L13856 (1)]] compares the input classes
while keeping the excess, maximum, and site.
[[theory/models_computation/tao_power_rate/L13857_the_reciprocal_mass_of_one_power/_index|L13857 (1)–(3)]] gives finiteness at one
exponent and the total signed mass. Its proof (5) gives the
allowance test. [[theory/models_computation/tao_power_rate/L13863_first_visit_products_at_fixed_odd_count/_index|L13863]] gives the natural
product measure, its positive support bound, and bounded
reciprocal mass at each odd count. These tier 0 inputs are
used as given.

## How to verify

In the [proof](_proof.md) check the post-arrival maximum,
the order of grouping at the boundary, and the two different
roles of $1\to2$ at resonance and at fixed odd count.
The [[theory/models_computation/tao_power_rate/L15875_first_active_powers_and_vertical_frequencies/evidence/_index|finite checks]] compare
positive cutoffs and exact coefficient extractions with
direct paths.

## Roadmap

The estimates are proved. For a test of full convergence
one would still need a lower bound forcing the limit of
the second sum in (6) to be at least $d$.
