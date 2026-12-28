---
name: theory/models_computation/tao_power_rate/L15413_binary_length_variation
desc: |
  Iterate the odd-return map a prescribed number of times
  at neighboring starts. Under the finite-place rational
  Subspace Theorem the mean square root of the absolute
  difference of binary lengths has a limit. Its vanishing
  is equivalent to every positive start reaching one.
  The limit is not evaluated.
tags: []
sources:
- Evertse and Ferretti, A further improvement of the Quantitative Subspace Theorem, Annals of Mathematics 177 (2013), 513-590, equation (1.1).
id: L15413
statement: |
  Assume the finite-place rational Subspace Theorem at
  infinity, 2 and 3. Use T(2x)=x, T(2x+1)=3x+2 on positive
  integers, binary logs, theta=log 3, gamma=1-theta/2,
  B=log X, N=floor(B/gamma), m=floor((B-B^.90)/gamma).
  Put R(y)=3y+2^v_2(y), L_j(y)=floor(log R^j(y)).
  Let J_t count odd departures before shortcut date t.
  Take x uniform on the integers of [X,2X) and integer
  k>=1 with log k=o(B). Write L(k) for the limiting mean
  of abs(J_t(u+k)-J_t(u)) on fair low bits as t increases.
  Components C under meeting at arbitrary dates have natural
  densities d_C. On cyclic C with least shortcut lap of
  duration p_C and odd count q_C put
  a_C=(p_C/q_C-theta)/(2 gamma), zero on escape.
  For fixed p>0, alpha>1/2 and j=floor(alpha N), as X
  tends to infinity, N^(1/2-p) E|L_j(x+k)-L_j(x)|^p / L(k)
  tends to (2/sqrt(pi)) (2 gamma (alpha-1/2))^p times
  sum_(C,D) d_C d_D |a_C-a_D|^p. In particular at k=1
  the unscaled mean of sqrt(|L_N(x+1)-L_N(x)|) tends to
  zero iff every positive start reaches 1.
  Write tau for the first date of equal shortcut sites and
  counts. For the actual components C,D of the two rows the
  pth power of the absolute length difference divided by N^p
  differs from 1_{tau=infinity} (2 gamma (alpha-1/2)
  |a_C-a_D|)^p by o(L(k)/sqrt N) in L^1, also for the
  supremum over alpha in any compact subset of (1/2,infinity).
  On tau>m each normalized length is within o_P(1) of
  gamma+theta alpha+2 gamma (alpha-1/2) a_C for its own C.
  In the full family setting of L15412 on permanent survival
  or more than one site at m, for both representatives y_i with
  predicted odd count j_i^* and component C_i, uniformly
  for 0<=j<=AN with fixed A>0, log(R^j(y_i)/(3^j y_i))
  equals 2 gamma a_(C_i) (j-j_i^*)_+ + o_P(sqrt N).
  Thus with W=sqrt(N/2) at j=floor(N/2+W(u+B_X/(2 gamma)))
  this log divided by 2 gamma W has joint limit
  a_(C_i) (u-(G(1) +/- R_*)/(2 gamma))_+ on compact
  u intervals after interpolation, using the centering B_X,
  Brownian motion G and Rayleigh endpoint R_* of L15412.
  [map: shortcut T and odd-return map R]
status: proved
tier: 0
depends_on: [L15410, L15411, L15412]
created: 2026-12-26T08:18:26Z
updated: 2026-12-26T08:18:26Z
---

# theory/models_computation/tao_power_rate/L15413_binary_length_variation

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15413_binary_length_variation/_proof|_proof]]: Count odd departures in the integer update. Bound the
transient and an incomplete lap by harmonic sums. Separate
pairs already in counted agreement before taking moments.

[[theory/models_computation/tao_power_rate/L15413_binary_length_variation/evidence/_index|evidence/]]: Check binary lengths, the product of odd corrections and
the restart identity by exact arithmetic on two octaves.

***

**The mean square root of the absolute difference of two
binary lengths tends to zero exactly when every positive
integer reaches one. The two lengths use neighboring starts
and the same prescribed number of iterations.**

## Statement

Assume the [[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|finite-place rational Subspace Theorem]]
at infinity, $2$ and $3$. Use $T(2x)=x$, $T(2x+1)=3x+2$ on
positive integers. Let $J_t(y)$ count the odd departures before
shortcut date $t$. Write $v_2(y)$ for the exponent of two
in $y$. Use binary logs and define
$$
 \mathcal R(y)=3y+2^{v_2(y)},\qquad
 \mathcal L_j(y)=\lfloor\log \mathcal R^j(y)\rfloor .
$$
The binary length is $\mathcal L_j+1$. Put
$$
 \theta=\log 3,\quad \gamma=1-\theta/2,\quad
 B=\log X,\quad N=\lfloor B/\gamma\rfloor,\quad
 m=\lfloor(B-B^{0.90})/\gamma\rfloor,\quad W=\sqrt{N/2}.
$$

A component consists of starts whose forward paths meet at
possibly different dates. Write $C(y)$ for the component of
$y$ and $d_C$ for its natural density. For a cyclic component
let $p_C,q_C$ count **steps and odd departures**, respectively,
in the least shortcut lap. Define
$$
 a_C=
 \begin{cases}
 (p_C/q_C-\theta)/(2\gamma), & C\text{ cyclic},\\
 0, & C\text{ escaping}.
 \end{cases}
$$
Then $a_{C(1)}=1$ and on every other component
$$
                   0\le a_C\le\frac{\log(10/9)}{2\gamma}<1.
$$

### 1. The length variation

Draw $x$ uniformly among the integers in $[X,2X)$ and use
an integer $k\ge1$ with $\log k=o(B)$. Define
$$
 L(k)=\lim_{t\to\infty}
             \mathbb E_{\rm fair}|J_t(u+k)-J_t(u)|.
$$
For this limit hold $k$ fixed and take $u$ uniform modulo
$2^t$. These low bits determine all $t$ parities. The number
$L(k)$ is finite and at least one. Let $\tau$ be the first
date of both equal shortcut sites and equal odd counts for
$x,x+k$, infinity if absent.

For fixed $\alpha>1/2$, $p>0$ let
$j=\lfloor\alpha N\rfloor$ and
$\Delta_j=\mathcal L_j(x+k)-\mathcal L_j(x)$. Along every
such sequence of shifts,
$$
 \frac{N^{1/2-p}}{L(k)}\,\mathbb E|\Delta_j|^p
    \longrightarrow \frac2{\sqrt\pi}
       \big(2\gamma(\alpha-1/2)\big)^p
        \sum_{C,D} d_Cd_D |a_C-a_D|^p .
$$
The sum uses all ordered pairs of components. In particular
$$
 \lim_{X\to\infty}
 \mathbb E\sqrt{|\mathcal L_N(x+1)-\mathcal L_N(x)|}
   =2L(1)\sqrt{\gamma/\pi}
          \sum_{C,D} d_Cd_D\sqrt{|a_C-a_D|}.
$$
This limit vanishes if and only if **every positive integer
reaches one**. If that fails, at $k=1$ and every fixed
$\alpha>1/2$, $p>1/2$ the unnormalized mean $\mathbb E|\Delta_j|^p$
grows as a positive constant times $N^{p-1/2}$.

### 2. Approximation on the actual sample

Put $c_\alpha=2\gamma(\alpha-1/2)$ and use the actual components
$C=C(x)$, $D=C(x+k)$. For every nonempty compact interval
$I\subset(1/2,\infty)$,
$$
 \mathbb E\sup_{\alpha\in I}
   \left|
    \frac{|\Delta_{\lfloor\alpha N\rfloor}|^p}{N^p}
    -\mathbf1_{\{\tau=\infty\}}
                \big(c_\alpha|a_C-a_D|\big)^p
   \right|
      =o\big(L(k)/\sqrt N\big).
$$
Moreover, conditional on $\tau>m$ or on $\tau=\infty$, for
both rows $y=x,x+k$ uniformly on $I$,
$$
    \frac{\mathcal L_{\lfloor\alpha N\rfloor}(y)}N
        =\gamma+\theta\alpha+c_\alpha a_{C(y)}+o_{\Pr}(1).
$$
The two components tend jointly to independent draws with
masses $d_C$.

### 3. The transition in odd count

Use the family experiment of [[theory/models_computation/tao_power_rate/L15412_arrival_times_and_meeting_lags/_index|L15412]]. Thus the starts are
$x+k_i$ with $0=k_1<\cdots<k_r$, $r\ge2$,
$h=1+\log(1+k_r)$. Allow bounded $r$ with $h=o(N)$, or
$h\le N^{1-\eta}$ and $r\le N^{\eta/100}$ with fixed
$0<\eta<1$. Condition on permanent failure of the whole
family to agree in site and count, or on more than one
shortcut site at $m$. Use the least-index representatives
$y_+,y_-$ of the two groups at $m$ in decreasing count order,
with arbitrary distinct defaults. For $i=+,-$ put
$$
 C_i=C(y_i),\qquad b_i=(J_m(y_i)-m/2)/W,\qquad
 j_i^*=N/2+W b_i/\gamma .
$$
For both representatives and each fixed $A>0$, uniformly
in integers $0\le j\le AN$,
$$
 F_j(y_i):=\log\frac{\mathcal R^j(y_i)}{3^j y_i}
       =2\gamma a_{C_i}(j-j_i^*)_++o_{\Pr}(W).
$$
Here $v_+=\max(v,0)$.

Take the selection date $l$ and centering
$B_X=(J_l(y_+)+J_l(y_-)-l)/W$ of L15412. For
$h=o(N/\log N)$ one may set $B_X=0$. Put
$$
          j(u)=\left\lfloor N/2+W(u+B_X/(2\gamma))\right\rfloor .
$$
Jointly with the limits there, after linear interpolation on
the $u$ grid, on each compact interval in uniform norm,
$$
 \left(\frac{F_{j(u)}(y_\pm)}{2\gamma W}\right)_\pm
   \ \Longrightarrow\
    \left(a_{C_\pm}
         \left(u-\frac{G(1)\pm R_*}{2\gamma}\right)_+\right)_\pm.
$$
Here $G$ is the independent standard Brownian motion from the
count sum, and $R_*$ is the endpoint of the same meander
governing the count gap. It has density $z e^{-z^2/2}$ on
$z>0$.

## What it says

For the test at $k=1$ the observations require only $N$ updates
of two positive integers and their final binary lengths. The
normalization at exponent $1/2$ needs no fair distance or
component data. The two rows usually agree by the earlier
date $m$ in both site and count. The contribution on the
remaining sample is determined by how much the two slopes
differ, weighted by the probability of that sample.

## What it does not give

No estimate here forces the displayed square-root mean to
vanish. An observation at one finite $X$ does not decide
whether an exceptional component exists. No rate of decay
under full convergence is claimed. The variation formula
requires $\alpha>1/2$ and fixed $p$.

## What was on file and what is new

In `paper/parts/p01_one_random_start/critical_time.tex`,
`odd_return_clock` gives the map and the same slope. There
$p_C$ is the odd frequency, whose reciprocal here is $p_C/q_C$.
The lemma `lap_correction` gives a uniform bounded error,
stronger than the elementary harmonic bound needed here.
The theorem `critical_time_law` and corollary `critical_time_tests`
give one-start limits and tests by raw moments at the critical
time. [[theory/models_computation/tao_power_rate/L13790_critical_odd_count/_index|L13790]] studies the count on one shortcut path.
[[theory/models_computation/tao_power_rate/L15107_errors_modulo_one_lap/_index|L15107]] projects segment corrections modulo a lap.

[[theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_index|L14401]] gives the label law and a squared increment for
bounded marks on permanent disagreement. [[theory/models_computation/tao_power_rate/L14677_mean_disagreement_in_a_short_window/_index|L14677]] averages
invariant disagreements over a window.
[[theory/g2_divergence/L14055_rare_heads_and_neighbor_energies/_index|L14055]]
uses neighbor differences of truncated hitting times. Here
the observable is the binary length at a prescribed odd
count. The pair law needs a comparison on the surviving
sample with its actual labels and an error negligible at the
survival probability on the whole octave. The transition
also identifies the two slope changes on that sample.

**The search behind "new".** On 2026-12-26 the ledger, theory,
research and library pages were searched for binary length,
length variation, the odd-return update, critical time,
permanent disagreement, Rayleigh limits and component densities.
Related passages in the paper were searched and the one-start
length formulas checked. This comparison is within the local
corpus. No outside priority is claimed.

## Standing

Recorded at tier 0. An Astra writer supplied the argument in
a working text. An Astra reader independent of the writer and
the card's author challenged it assuming the preceding family
and arrival laws and supplied the uniform harmonic bound.
That reader had earlier exposure to related
work and took no part in writing the length argument. The
card's author, Astra in another context, read both accounts,
derived the steps here and made the whole-sample error explicit.
No independent verification record is filed.

**Dependency roles.** [[theory/models_computation/tao_power_rate/L15410_oriented_splits_and_lifetimes/_index|L15410]] gives the fair mean range, integer
survival mass, two independent labels on survival and the count
comparison. [[theory/models_computation/tao_power_rate/L15412_arrival_times_and_meeting_lags/_index|L15412]] gives the cycle entrance estimate, the
representative ordering and the joint fluctuation used in
Section 3. [[theory/models_computation/tao_power_rate/L15411_meeting_probabilities_on_two_clocks/_index|L15411]] gives positivity of every component density.
These inputs were read for their stated roles and taken as
given. The residue estimate behind the integer limits uses
the finite union of proper subspaces in
[[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|Evertse and Ferretti (1.1)]]
over $\mathbb Q$ at infinity, $2$ and $3$, with fixed
dimension, coordinate forms except for one sum at $2$, and
$\epsilon=1/12$. The library checked the statement. The proof
of the published theorem was not verified.

## How to verify

In the [proof](_proof.md) check the length identity during
even runs, the error for incomplete laps, the two uses of
the survival probability and the coefficient at $p=1/2$.
The [[theory/models_computation/tao_power_rate/L15413_binary_length_variation/evidence/_index|finite checks]]
compare exact integer lengths to shortcut histories and the
product of corrections, including pairs after counted agreement.

## Roadmap

Prove an $o(1)$ bound on the square-root mean at $k=1$.
By Section 2 the unresolved part is the length difference
on the pairs still apart at $m$.
