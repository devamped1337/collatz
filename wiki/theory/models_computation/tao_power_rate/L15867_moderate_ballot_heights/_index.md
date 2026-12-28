---
name: theory/models_computation/tao_power_rate/L15867_moderate_ballot_heights
desc: |
  Count starts at a fixed cycle site under a running parity
  barrier, with relative error from the square root scale
  to almost linear deficits. Two normalized tails recover
  the density reaching one and the total density entering
  cycles. Neither density is evaluated.
tags: []
sources: []
id: L15867
statement: |
  Use positive T(2v)=v, T(2v+1)=3v+2, binary log, theta=log 3,
  gamma=1-theta/2, c=theta/(2 gamma), B=log X, N=floor(B/gamma),
  D_i=2J_i-i for odd count J_i through i steps and M_N the
  maximum D_i for 0<=i<=N. Put R(v)=1-cv, Q(v)=(1-v/gamma)/(2R(v)),
  I(v)=R(v)(1-H_2(Q(v))) on [0,gamma] with binary entropy.
  For a positive cycle C of least period P with m odd sites put
  lambda=P-theta m, b=lambda/(gamma P), d_C its basin density,
  o its least odd site, mu_C the weak limit of mass 1/Y per basin
  start through Y at its product of 3u/(3u+1) on odd departures
  before first visiting o. At w on C put a_w=t_w-theta J_(t_w)(o)
  at the first visit to w from o. H_w(s)=gamma ln(2)/(1-2^(-lambda))
  times the integral of 2^(-{s+a_w-log(oq)}_lambda) against mu_C(dq),
  using remainder in [0,lambda), is positive continuous with
  period lambda and mean gamma d_C/lambda. For sufficiently large
  absolute A put U=N exp(-A sqrt(ln N)). As X tends to infinity,
  for fixed C,w and epsilon>0, uniformly for epsilon sqrt(N)<=h<=U,
  h=N mod 2, the fraction with denominator X of positive x<=X
  with M_N=0, -D_N=h, T^N x=w is asymptotic to
  2 sqrt(2/pi) h/(b N^(3/2)) 2^(-N I(h/(bN))) H_w(B-gamma N-theta h/2).
  For H<=U with H/sqrt(N) tending to positive infinity multiply
  counts through X with M_N=0 by sqrt(pi N/2) 2^(N I(H/N))/X.
  With -D_N>=H the limit is the density reaching one. Requiring
  instead a repeat by N on a cycle C with b>=H/N and -D_N>=bH
  gives the sum of d_C over all cycles or any fixed collection
  retained in the test. With all cycles allowed the respective
  upper limits are at least one iff every start reaches one,
  respectively iff every start reaches a cycle. [map: shortcut T]
status: proved
tier: 0
depends_on: [L13778, L13814, L13856, L13889, L14316]
created: 2026-12-27T02:36:37Z
updated: 2026-12-27T02:36:37Z
---

# theory/models_computation/tao_power_rate/L15867_moderate_ballot_heights

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15867_moderate_ballot_heights/_proof|_proof]]: Tilt inverse gaps up to the earliest minimum, keeping
duration and reversed minimum together. Reflection then
gives a relative local law. A common tilt bounds the
contributions of arbitrarily long cycles to the tails.

[[theory/models_computation/tao_power_rate/L15867_moderate_ballot_heights/evidence/_index|evidence/]]: Compare strict arrivals in both directions at two
gap weights and check reflection at every odd count
on short binary words.

***

**Two counts using only the first $N$ steps recover the
density of starts reaching one and the density of starts
reaching any cycle.**

## Statement

On the positive integers take $T(2v)=v$, $T(2v+1)=3v+2$.
Let $J_i(x)$ count odd departures in the first $i$ steps,
$D_i=2J_i-i$, and $M_N=\max_{0\le i\le N}D_i$. Write
$$
 \begin{aligned}
 &\log=\log_2,\qquad \theta=\log 3,\qquad
 \gamma=1-\theta/2,\qquad c=\theta/(2\gamma),\\
 &B=\log X,\qquad N=\lfloor B/\gamma\rfloor,\qquad
 U_N=N\exp(-A\sqrt{\ln N}).
 \end{aligned}
$$
For $0\le v\le\gamma$ use binary entropy $H_2$ and put
$$
 R(v)=1-cv,\qquad Q(v)=\frac{1-v/\gamma}{2R(v)},\qquad
 I(v)=R(v)(1-H_2(Q(v))).
$$

Take a positive cycle $C$ with least period $P$, $m$ odd
sites, and natural basin density $d_C$. Put
$\lambda_C=P-\theta m$, $b_C=\lambda_C/(\gamma P)$.
Let $o$ be its least odd site. For $x$ in the basin let
$q_C(x)$ be the product of $3u/(3u+1)$ over the odd
departures $u$ before first visiting $o$, including the
empty product one at $o$. Let $\mu_C$ be the weak limit
of mass $1/Y$ at $q_C(x)$ for each such $x\le Y$.

For a site $w$ on $C$ let $t_w$ be the first date at $w$
from $o$ and $a_w=t_w-\theta J_{t_w}(o)$. With remainder
$\{s\}_\lambda=s-\lambda\lfloor s/\lambda\rfloor$, put
$$
 H_w(s)=\frac{\gamma\ln2}{1-2^{-\lambda_C}}
     \int 2^{-\{s+a_w-\log(o q)\}_{\lambda_C}}\,d\mu_C(q).
$$
It is positive and continuous with period $\lambda_C$
and mean $\gamma d_C/\lambda_C$.

Take $A$ sufficiently large and absolute. As $X\to\infty$,
for fixed $C,w$ and $\epsilon>0$, uniformly in integers
$\epsilon\sqrt N\le h\le U_N$ with $h\equiv N\bmod2$,
$$
 \begin{aligned}
 &\frac1X\#\{1\le x\le X:M_N=0,\ -D_N=h,\ T^N x=w\}\\
 &\quad\sim 2\sqrt{2/\pi}\,\frac{h}{b_C N^{3/2}}\,
       2^{-N I(h/(b_C N))}H_w(B-\gamma N-\theta h/2).
 \end{aligned}                                                  \tag{1}
$$
Now take real $H\le U_N$ with $H/\sqrt N\to+\infty$.
For paths with a repeat among $x,Tx,\ldots,T^N x$ let
$b(x)$ be $b_C$ of the cycle thus detected. Define
$$
 \begin{aligned}
 E_1&=\{M_N=0,\ -D_N\ge H\},\\
 E_*&=\{M_N=0,\ \text{repeat by }N,\ b(x)\ge H/N,\
                                         -D_N\ge b(x)H\},\\
 \mathcal R(E)&=\sqrt{\pi N/2}\,2^{N I(H/N)}
                           X^{-1}\#\{1\le x\le X:x\in E\}.
 \end{aligned}
$$
Then
$$
 \mathcal R(E_1)\longrightarrow d_{\{1,2\}},\qquad
 \mathcal R(E_*)\longrightarrow \sum_C d_C.                     \tag{2}
$$
Any fixed collection of cycles may be retained in $E_*$
with the same restriction in its sum. With all cycles
allowed, $\limsup\mathcal R(E_1)\ge1$ is equivalent to
every positive start reaching one, and
$\limsup\mathcal R(E_*)\ge1$ is equivalent to every positive
start eventually cycling.

## What it says

Near zero $I(v)\ln2=v^2/2+O(v^3)$. The full entropy
cost in (1) keeps the relative estimate beyond the
Gaussian range. Rescaling the threshold by $b(x)$ lets
the second test in (2) retain each fixed cycle. The
difference of the limits is the density entering cycles
other than $\{1,2\}$.

## What it does not give

The relative error in (1) need not be uniform in the
cycle. The tail tests do not establish a lower limit of
one for either statistic or rule out escape.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13790_critical_odd_count/_index|L13790]]
treats central thresholds without the running barrier.
[[theory/models_computation/tao_power_rate/L13858_positive_ballot_sums/_index|L13858]]
weights the ballot paths by reciprocal start and
[[theory/models_computation/tao_power_rate/L15469_harmonic_sums_in_one_octave/_index|L15469]]
studies harmonic sums with a tilt in one octave. Here
each start counts once, with a barrier at every date,
a prescribed endpoint in (1), and thresholds diverging
on the square root scale in (2).

**The search behind "new".** On 2026-12-27 the comparison
covered the ledger, theory, research, and library cards
for moderate deviations, ballot counts and tails,
$-D_N$, tilted gaps, and the critical clock. No outside
literature search was made.

## Standing

Proved, tier 0. Working arguments supplied the moderate
estimate, the two tests, and the change of weights for
strict arrivals. The GPT-6 card author read these arguments
in full and derived the comparison retaining the minimum,
the product normalization, and the endpoint and tail sums
here. The author read the cited results at the scopes
used and took them as inputs. No independent verification
record is filed.
A separate GPT-6 reader checked the argument in the working
text at the stated hypotheses. This reading confers no tier.

**Dependency roles.** All are tier 0.
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]]
gives countable additivity and positivity on invariant sets.
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814]]
supplies the strict inverse identities and recovery at
fixed duration.
[[theory/models_computation/tao_power_rate/L13856_the_mean_terminal_valuation/_index|L13856]]
gives the ternary digit recursion conditional on duration
and reversed minimum.
[[theory/g0_cycles/L13889_distinct_odd_product/_index|L13889]]
bounds the correction at distinct odd departures.
[[theory/models_computation/tao_power_rate/L14316_product_measure_on_components/_index|L14316]]
identifies the weak product law used to normalize the phase.

## How to verify

In the [proof](_proof.md) check the period exponent left at
each cut, the restricted maximum in (10), the sign of
$\log U$ in (14), and the mesh of two in the tail sum.
The [[theory/models_computation/tao_power_rate/L15867_moderate_ballot_heights/evidence/_index|finite checks]]
test the strict decomposition, the changed weights, and
the barrier count.

## Roadmap

The estimates hold in the stated ranges. To infer universal
convergence from (2) still requires the lower bound on
the first statistic.
