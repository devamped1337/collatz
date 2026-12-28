---
name: theory/models_computation/tao_power_rate/L15652_ballot_counts_at_a_fixed_endpoint
desc: |
  Count positive starts at one deficit of odd departures
  with the running barrier and the terminal site retained.
  Each periodic site carries a nonconstant phase and the
  sum of absolute errors tends to zero. A reverse height
  condition determines which sites contribute near zero.
tags: []
sources: []
id: L15652
statement: |
  Use positive T(2v)=v, T(2v+1)=3v+2, binary log, theta=log 3,
  gamma=1-theta/2, D_i twice the odd count through i steps
  minus i and M_p=max_(0<=i<=p) D_i. For a cycle C of least
  period P with m odd departures put Delta=2m-P, delta=Delta/P,
  lambda=P-theta m, b=lambda/(gamma P), d_C its basin density.
  At w in C let R_C(w)=max_(-P<i<=0) D_i on its two-sided
  path with site w and D_0=0 at date zero. Let mu_w be the
  L14158 first-visit product law. H_w(z)=gamma ln(2)/(1-2^(-lambda))
  times the integral of 2^(-{z-log(wq)}_lambda) against mu_w(dq),
  using remainder in [0,lambda). It is positive continuous of
  period lambda and mean gamma d_C/lambda, nonconstant on every
  open interval. For integers N tending to infinity, p>=N, h>=0,
  h=p mod 2, put log X=gamma N+O(1), a=(p-N)/sqrt N, u=h/sqrt N,
  xi=log X-gamma p-theta h/2, v_C=(u+a delta)/b. Uniformly for
  a+u in a compact positive interval and bounded log offset, N/X
  times the count of 1<=x<=X with M_p=0, D_p=-h, T^p x=w equals
  2 sqrt(2/pi) v_C exp(-v_C^2/2) H_w(xi) [h>=R_C(w)] plus o(1)
  in l1 over all w, nonperiodic sites eventually absent. When
  a,u converge with limiting u positive and xi converges modulo
  each lambda, the measures placing N/X at x/X for these starts
  converge weakly at each w and in aggregate to atomless singular
  measures. At periodic w their limiting distribution function
  at 0<r<=1 is the limit of the main term with H_w(xi) replaced
  by r H_w(xi+log r). For even p and a in a compact positive
  interval, the count through X with D_p=0 and D_i<0 for 0<i<p,
  times N/X, is sqrt(2/pi) times the sum over cycles other than
  {1,2} of (a delta/b) exp(-(a delta/b)^2/2) times the sum of
  H_w(log X-gamma p+1-theta) over the Delta odd sites of C with
  R_C(w)=0, plus o(1). [map: shortcut T]
status: proved
tier: 0
depends_on: [L13778, L13856, L13889, L14158]
created: 2026-12-26T23:13:35Z
updated: 2026-12-26T23:13:35Z
---

# theory/models_computation/tao_power_rate/L15652_ballot_counts_at_a_fixed_endpoint

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15652_ballot_counts_at_a_fixed_endpoint/_proof|_proof]]: Replace one ternary class while keeping the walk maximum,
reverse the last steps before a spatial cutoff and sum over
laps at the terminal site. The limiting first-visit product
gives the phase. Short cycles and long transients are
separated before taking the limit.

[[theory/models_computation/tao_power_rate/L15652_ballot_counts_at_a_fixed_endpoint/evidence/_index|evidence/]]: Compare forward and reversed strip counts. Check the
first-visit product on the cycle of one and the number
of odd records on abstract cyclic words.

***

**At an exact ballot height the starting position has a
singular limiting distribution along convergent phases,
even after summing over terminal sites.**

## Statement

Use $T(2v)=v$, $T(2v+1)=3v+2$ on positive integers.
Write $\log=\log_2$, $\theta=\log 3$, $\gamma=1-\theta/2$.
Let $J_i(x)$ count odd departures in the first $i$ steps,
$D_i=2J_i-i$ and $M_p=\max_{0\le i\le p}D_i$.

For a positive cycle $C$ with least period $P$ and $m$
odd departures let $d_C$ be its natural basin density. Put
$$
 \Delta_C=2m-P,\qquad \delta_C=\Delta_C/P,\qquad
 \lambda_C=P-\theta m,\qquad b_C=\lambda_C/(\gamma P).
$$
A cycle other than $\{1,2\}$ is called extra. At $w\in C$
use the two-sided periodic path $(w_i)$ with $w_0=w$.
Take $D_0=0$ and $D_{i+1}-D_i=2[w_i\text{ odd}]-1$
on this path for all integer $i$. Put
$R_C(w)=\max_{-P<i\le0}D_i$.

For each visitor $y$ to $w$ let $r$ be its first date there,
including zero, and put $q_w(y)=y3^{J_r(y)}/(2^r w)$.
The weak limit of mass $1/Y$ at $q_w(y)$ for each such
$y\le Y$ is $\mu_w$ of mass $d_C$ by [[theory/models_computation/tao_power_rate/L14158_first_visit_at_an_exact_time/_index|L14158]].
Use $\{s\}_\lambda=s-\lambda\lfloor s/\lambda\rfloor$.
The function
$$
 H_w(z)=\frac{\gamma\ln2}{1-2^{-\lambda_C}}
          \int 2^{-\{z-\log(wq)\}_{\lambda_C}}\,d\mu_w(q)      \tag{1}
$$
is positive and continuous of period $\lambda_C$ and mean
$\gamma d_C/\lambda_C$. It is nonconstant on every open
interval.

Let $N\to\infty$ through integers, with real $X$ satisfying
$\log X=\gamma N+O(1)$. For integers $p\ge N$ and $h\ge0$,
$h\equiv p\bmod 2$, put
$$
 \begin{aligned}
 a&=(p-N)/\sqrt N,\qquad u=h/\sqrt N,\qquad
 \xi=\log X-\gamma p-\theta h/2,\qquad v_C=(u+a\delta_C)/b_C,\\
 A_w&=\{1\le x\le X:M_p(x)=0,\ D_p(x)=-h,\ T^p x=w\}.
 \end{aligned}
$$
Uniformly for bounded log offset and $a+u$ in any compact
subinterval of $(0,\infty)$,
$$
 \frac N X\#A_w=2\sqrt{2/\pi}\,v_C e^{-v_C^2/2}
       H_w(\xi)[h\ge R_C(w)]+o(1)\qquad(w\in C).               \tag{2}
$$
The sum of absolute errors over all periodic sites tends to
zero. Every nonperiodic site is absent for all large $N$.

Suppose $a,u$ converge with limiting $u>0$, and $\xi$
converges modulo each cycle's $\lambda_C$. Then the measures
placing $N/X$ at $x/X$ for $x\in A_w$ converge weakly to
atomless singular measures, both at each site and after
summing over all sites. At $w\in C$ their limiting distribution
function for $0<r\le1$ is the limit of the main term of
(2) with $H_w(\xi)$ replaced by $rH_w(\xi+\log r)$.

For even $p$ and $a$ in a compact positive interval, set
$z_C=a\delta_C/b_C$. The strict return count satisfies
$$
 \begin{aligned}
 &\frac N X\#\{1\le x\le X:D_p(x)=0,\ D_i(x)<0\ (0<i<p)\}\\
 &\quad=\sqrt{2/\pi}\sum_{C\ {\rm extra}}z_C e^{-z_C^2/2}
      \sum_{\substack{w\in C\ {\rm odd}\\ R_C(w)=0}}
                      H_w(\log X-\gamma p+1-\theta)+o(1).     \tag{3}
 \end{aligned}
$$
Each inner sum has exactly $\Delta_C$ terms.

## What it says

The height indicator can matter even for a fixed small $h$
when $a$ is positive. At a positive limiting $u$ it eventually
disappears at each fixed site. The phase step between
consecutive admissible heights is $-\theta$, irrational
modulo $\lambda_C$. A growing window of length $o(\sqrt N)$
can therefore sample different phases at the same limiting $u$.

## What it does not give

The range excludes $a+u\to0$. In particular (3) gives no
single-date asymptotic for a strict return at $p=N$.
The formula leaves extra cycles and escape undecided.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13858_positive_ballot_sums/_index|L13858]] gives reciprocal sums at a ballot height.
[[theory/g2_divergence/L14060_oscillation_of_balanced_counts/_index|L14060]] and [[theory/models_computation/tao_power_rate/L14158_first_visit_at_an_exact_time/_index|L14158]] give periodic profiles for balanced
counts and first visits. [[theory/models_computation/tao_power_rate/L14364_local_odd_counts_with_a_fair_suffix/_index|L14364]] treats an unrestricted
odd count and [[theory/models_computation/tao_power_rate/L14362_strict_returns_and_orbit_growth/_index|L14362]] treats strict excursions with a
reciprocal weight on the log scale. Here the ordinary count
keeps the terminal site, height and running barrier at once,
including the reverse height restriction in (2).

**The search behind "new".** On 2026-12-26 the comparison
used the ledger, related theory and research in the power
rate area, research frontiers and library cards. Terms
included ballot height, killed walk, local odd counts,
strict returns, balanced counts and $D_i<0$. No outside
search was made.

## Standing

Proved, tier 0. Working arguments supplied the stopped
comparison and the interior endpoint law. The GPT-6 card
author read the arguments in full, derived the boundary
case and rederived the local law here using the product
at the first visit to the terminal site. A separate GPT-6
research reader, independent of the source writers and the
card author, read the stopped comparison, the endpoint
and boundary arguments and this proof. No independent
verification record is filed.

**Dependency roles.** All inputs are tier 0.
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]] bounds the mass outside finitely many tilted minima.
[[theory/models_computation/tao_power_rate/L13856_the_mean_terminal_valuation/_index|L13856]] supplies the ternary class comparison with the
maximum retained. [[theory/g0_cycles/L13889_distinct_odd_product/_index|L13889]] bounds the product on a segment
with distinct odd departures. [[theory/models_computation/tao_power_rate/L14158_first_visit_at_an_exact_time/_index|L14158]] gives the atomless
first-visit law, its positive mass and its closed null
product range. The author checked these inputs at the
stated scopes without deriving their proofs.

## How to verify

In the [proof](_proof.md) check the strict inequality before
the first crossing, the span two in reflection, the cost
per residual start on long cycles and the discontinuities
of the product integral. The
[[theory/models_computation/tao_power_rate/L15652_ballot_counts_at_a_fixed_endpoint/evidence/_index|finite checks]]
compare crossing counts in both directions and test product
and record identities.

## Roadmap

The local limit and strict count are proved in the indicated
range. The existence of an extra cycle is undecided by them.
