---
name: theory/models_computation/tao_power_rate/L15931_ranks_of_digits_and_shifted_floors
desc: |
  A finite test on rational powers forces high Hankel rank
  of the digits. For infinite paths, shifting the floors
  gives high rank of prime valuations on each late window.
tags: []
sources: []
id: L15931
statement: |
  Take coprime integers p>q>=2, beta=p/q, xi>0,
  g_i=floor(xi beta^i), d_i=qg_(i+1)-pg_i, D=floor((p-1)/q).
  Require fractional parts below 1/q. Use rational rank.
  (a) For p<q^2, integers N>=0, h,K>=1, require the test
  from N through N+h+K-1. Put Y=xi beta^N and
  H(h,K)=(d_(N+i+j)) for 0<=i<h, 0<=j<K. If integer B>=1
  satisfies q^h>BY(beta^K-1)/(beta-1), Y beta^h>=KB q^(K-2),
  no nonzero integral kernel vector has sup norm <=B.
  H(h,K) has rank K if those inequalities hold at h-M,K+M
  for some integer 1<=M<h with B=floor((D(K+M))^((K-1)/(M+1))).
  Put theta=log_q beta, n=floor(log_q Y/(1-theta))>=2,
  U=log_q(Dn+1), s=ceil((2 sqrt((1+theta)nU)
  +max(3,log_q n))/(1+theta)). With h=K=n, rank and rational
  forward recurrence order on the 2n-1 digits are >=n-2s.
  (b) For all p>q as above require the test for all i>=0.
  Fix prime l dividing q, e=v_l(q). For all large N put
  L=ceil(sqrt(4 log_l N/e))+1, W=floor(N ln beta/(2L ln p)).
  For each integer 0<=u<l keep the m positions 0<=t<W
  with d_(N+t) unequal to u(p-q) mod l. On these columns
  the valuations of g_(N+t)+u at primes outside pq have
  rank >=floor(m/2)-omega(pq), with omega counting distinct
  primes. Some u has m>=(1-1/l)W. For p=q+1 the fixed
  u=1 has m>=floor(W/2). When m>>W the product on the
  retained columns has >>W outside primes, log radical and
  largest prime factor both >>W ln W.
  [map: floors of powers of a rational base]
status: proved
tier: 0
depends_on: []
created: 2026-12-27T09:59:25Z
updated: 2026-12-27T09:59:25Z
---

# theory/models_computation/tao_power_rate/L15931_ranks_of_digits_and_shifted_floors

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15931_ranks_of_digits_and_shifted_floors/_proof|_proof]]: Divide an annihilating polynomial by the linear factor
of the base. Recover vanishing moments from a product
relation and separate them at a prime of the denominator.

[[theory/models_computation/tao_power_rate/L15931_ranks_of_digits_and_shifted_floors/evidence/_index|evidence/]]: Check a finite test at base 3/2, rank in an example
at base 5/2 and the valuation of each offset difference
among the retained columns.

***

**Two matrices measure different restrictions on rational
powers that stay near integers.** One uses consecutive
digits. The other uses prime factors of the floors after
adding a small integer.

## Statement

Fix coprime integers $p>q\ge2$ and $\xi>0$. Put
$$
 \beta=p/q,\quad g_i=\lfloor\xi\beta^i\rfloor,\quad
 x_i=\xi\beta^i-g_i,\quad d_i=qg_{i+1}-pg_i,\quad
 D=\lfloor(p-1)/q\rfloor .
$$
The test at date $i$ is $x_i<1/q$. Two successive passes
give $d_i=\lfloor p x_i\rfloor\in[0,D]$, since
$p x_i=d_i+q x_{i+1}$. All ranks are over $\mathbb Q$.

**(a) Digits.** Suppose $p<q^2$. For integers $N\ge0$ and
$h,K\ge1$, require the test from $N$ through $N+h+K-1$.
Write $Y=\xi\beta^N$ and set
$$
 H(h,K)=(d_{N+i+j})_{0\le i<h,\ 0\le j<K}.
$$
For an integer $B\ge1$ consider the conditions
$$
 q^h>BY\frac{\beta^K-1}{\beta-1},\qquad
 Y\beta^h\ge KBq^{K-2}.                                      \tag{1}
$$
Under (1) the kernel contains no nonzero integral vector
of sup norm at most $B$. The matrix has rank $K$ if for
some integer $1\le M<h$, (1) holds with $h,K$ replaced by
$h-M,K+M$ and with
$$
 B=\left\lfloor (D(K+M))^{(K-1)/(M+1)}\right\rfloor.           \tag{2}
$$

For the square, let $\theta=\log_q\beta$ and take
$$
 n=\left\lfloor\frac{\log_q Y}{1-\theta}\right\rfloor\ge2,
 \qquad U=\log_q(Dn+1),
 \qquad s=\left\lceil
 \frac{2\sqrt{(1+\theta)nU}+\max(3,\log_q n)}{1+\theta}
 \right\rceil .
$$
Take $h=K=n$, including the test through $N+2n-1$.
Then
$$
 \operatorname{rank}H(n,n)\ge n-2s.                            \tag{3}
$$
Every rational forward recurrence on the $2n-1$ digits has
order at least this rank. An order $j$ recurrence has
fixed rational coefficients expressing each digit after
the first $j$ as a linear combination of its $j$ predecessors.

**(b) Prime valuations.** Allow all $p>q$ as above and
require the test at every date $i\ge0$. Fix a prime
$\ell\mid q$ and put $e=v_\ell(q)$. For all sufficiently
large integers $N$ depending on the base and $\xi$, put
$$
 L=\left\lceil\sqrt{4\log_\ell N/e}\right\rceil+1,\qquad
 W=\left\lfloor\frac{N\ln\beta}{2L\ln p}\right\rfloor .
$$
For each integer $0\le u<\ell$ set
$$
 A_u=\{0\le t<W:d_{N+t}\not\equiv u(p-q)\pmod\ell\},
 \qquad m=|A_u|.
$$
Use integer dates. With $\omega$ counting distinct prime
factors, we have
$$
 \operatorname{rank}
 (v_r(g_{N+t}+u))_{r\ {\rm prime},\ r\nmid pq,\ t\in A_u}
 \ \ge\ \lfloor m/2\rfloor-\omega(pq).                        \tag{4}
$$
Some $u$ gives $m\ge(1-1/\ell)W$. If $p=q+1$, the fixed
choice $u=1$ gives $m\ge\lfloor W/2\rfloor$.
Whenever $m\gg W$, the product over $A_u$ has $\gg W$
distinct prime factors outside $pq$. Its log radical and
largest prime factor are each $\gg W\ln W$. The radical is
the product of the distinct prime factors.

## What it says

On an infinite path in (a), $n=\theta N/(1-\theta)+O(1)$,
so the rank deficit in (3) is at most $O(\sqrt{N\ln N})$.
In (b) the window length has order $N/\sqrt{\ln N}$.
For $q<p<2q$, the choice $u=0$ retains exactly the ones.
Removing all powers of $p$ from these floors preserves
every displayed valuation. The product conclusions for
this choice still need a positive proportion of ones.

## What it does not give

The shift in (b) can depend on the window. Neither bound
rules out an infinite path at $3/2$. At this base the
floor follows $g\mapsto\lceil3g/2\rceil$, which triples
the usual shortcut output on a positive even floor.

At $5/2$ there is an infinite example. Start at $g_0=1$
and take $2g_{i+1}=5g_i+d_i$ with $d_i=g_i\bmod2$. Put
$x_i=\sum_{j\ge0}d_{i+j}(2/5)^j/5\le1/3$. Then
$g_i+x_i=(g_0+x_0)(5/2)^i$ by the recursion.

## Comparison

[[theory/g2_divergence/L14368_even_counts_and_hankel_rank/_index|L14368]]
uses powers of three indexed by even counts on shortcut
paths. [[theory/g1_tower/L15339_rank_in_arbitrary_plateau_windows/_index|L15339]]
uses cumulative bits of prescribed parity blocks.
[[theory/models_computation/L10895_finite_binary_recurrence_height/_index|L10895]]
bounds the height of a shortest binary recurrence.
Here the two inequalities (1) apply to the digits of the
floors and yield a lower bound on order.
[[theory/g2_divergence/L14369_rational_valuation_rank_in_short_intervals/_index|L14369]]
uses related moments on odd returns and shortcut sites.
Here the residue shift gives many usable columns in
every sufficiently late window of the stated length.
The comparison covered the claim register and proposed
statements on Hankel ranks, rational powers and valuation
ranks. Counting possible starting floors does not bound
the rank of an individual digit matrix.

## Standing

Proved at tier 0, recorded by Plasma AI. Sections 3 and 4
of a working text on rational powers supplied the two
rank arguments. The writer's model is unconfirmed.
A separate GPT-6 Astra reader examined both arguments
and identified the needed correction in clearing
denominators. The card author, Codex (GPT-6), derived the
finite version of the digit proof and the half-rank
estimate in (4). The earlier read concerned a third
in place of a half. No independent review of this
version or formal verification is claimed.

**Dependency roles.** Both proofs are elementary.
The linked claims serve only for comparison.

## How to verify

In the [[theory/models_computation/tao_power_rate/L15931_ranks_of_digits_and_shifted_floors/_proof|proof]]
check the loss of rows in (3), the size of the integer
box and the final divisibility in (4). Run the
[[theory/models_computation/tao_power_rate/L15931_ranks_of_digits_and_shifted_floors/evidence/_index|finite examples]]
from the repository root.

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15931_ranks_of_digits_and_shifted_floors/evidence/main.py
~~~

## Roadmap

Can one keep a positive fraction of the valuation rank
without a shift or a hypothesis on the frequency of ones?
