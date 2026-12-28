---
name: theory/models_computation/tao_power_rate/L15380_resonances_of_integer_stopping_sums
desc: |
  At the first odd return below a power of the start, the
  landing ratio has moments whose exact logarithmic rates
  depend on rational approximation to log_2 3. Marking both
  ends and the affine offset can cancel all nearby poles.
  The estimate averages over starts.
tags: []
sources: []
id: L15380
statement: |
  Take positive odd n, g(n)=v_2(3n+1), Sn=(3n+1)/2^g(n),
  theta=log_2 3, theta/2<gamma<1, d=1-gamma, q>0, and
  I=1-H_2(gamma/theta) for binary entropy H_2. Take the first
  j>=1 with S^j n<n^gamma, or infinity if none. At finite j
  set L_j=sum_(0<=i<j) g(S^i n), Y_j=S^j n-3^j 2^(-L_j)n,
  R_n=S^j n/n^gamma and
  f(n)=R_n^q a_0(n)b_0(S^j n) phi(S^j n,Y_j).
  At infinity set R_n=f(n)=0. Use fixed complex tests a_0,b_0
  that are 1/2-Holder on X_2=1+2 Z_2 with distance 2|x-x'|_2,
  and bounded complex Lipschitz phi on Z_3 x [0,infinity)
  with distance |z-z'|_3+sqrt(|y-y'|). Unmarked means all
  tests are one.
  (a) D_f(w)=sum_(n odd) f(n)n^(-w) continues meromorphically
  to Re w>1-min(I,d/2), and in the unmarked case to Re w>1-I.
  In the respective region all poles are simple and among
  w=1+dp with Re p<=0 and 2^(1+p)=1+3^p. In the unmarked
  case every such point in the continuation region is a pole.
  The real parts of these poles accumulate at 1. Only w=1 lies on
  Re w=1. Write mu=2 ln 2-ln 3.
  For (l,k,r,D)=(53,84,.009,.17),(306,485,.0018,.19)
  and d<=D, each disk of radius r in p centered at
  +/-(2 pi i l/ln 2+2 pi i(l theta-k)/mu) contains exactly
  one such root giving an unmarked pole.
  (b) C_f=Res_(w=1) D_f (zero if regular) is the limiting
  mean X^(-1) sum_(n odd<=X) f(n). With iid gaps of masses
  2^(-g), g>=1, take H the first strictly positive height of
  the walk from zero with steps g ln 2-ln 3, and B the
  chronological composition up to that time of the maps
  (z,y) -> 2^(-g)(3z+1,3y+1). Let pi be its unique stationary
  probability of finite first moment for the stated metric.
  Then C_f equals the product of the two odd Haar averages
  times E[(1-exp(-qH)) integral phi(Bu) dpi(u)]/(2q E H).
  (c) For E_f(X) equal to the mean minus C_f, either
  E_f(X)=O(X^(-epsilon)) for some epsilon>0 or there is
  an integer m>=0 such that for every real b>0,
  E_f(X)=O((ln X)^(-b-m/2)) iff inf_(j>=1) j^(1/b)||j theta||>0,
  and the little-oh estimate holds iff j^(1/b)||j theta|| tends
  to infinity over positive integers j, with ||.|| distance to Z.
  For finite m, limsup_(X->infinity) (ln X)^(1+m/2)|E_f(X)|>0.
  C_f nonzero forces m=0. With b_0=phi=1 each m occurs for
  a_0=sum_(k=0)^m binom(m,k)(-1/2)^(m-k) 1_(first k gaps all one).
  A difference of two initial gap cylinder indicators of equal
  length and equal total has C_f=0 and a power saving for all
  allowed terminal tests. [map: positive odd return S]
status: proved
tier: 0
depends_on: []
created: 2026-12-26T10:16:07Z
updated: 2026-12-26T10:19:08Z
---

# theory/models_computation/tao_power_rate/L15380_resonances_of_integer_stopping_sums

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15380_resonances_of_integer_stopping_sums/_proof|_proof]]: Separate the poles by bands of imaginary parts. Their
residues are values of one analytic function of the
rotation error. A lower bound on a fixed interval of log
size detects one coefficient even in the presence of all
the other poles.

[[theory/models_computation/tao_power_rate/L15380_resonances_of_integer_stopping_sums/evidence/_index|evidence/]]: Certify two phase and strip bounds, check the order of the record
products and compare predicted and actual strict crossings.

[[theory/models_computation/tao_power_rate/L15380_resonances_of_integer_stopping_sums/landing_comparison|landing_comparison]]: Count the binary classes stopped at the largest threshold
on one octave. The length of the stopped word pays for
refinement of both binary tests and gives a power bound
for the discrepancy on actual odd integers.

[[theory/models_computation/tao_power_rate/L15380_resonances_of_integer_stopping_sums/record_operators|record_operators]]: Factor the first strictly ascending record through the
one-step operator. Two contracting blocks leave one
scalar denominator. Integrating the overshoot gives the
Dirichlet transform and its residues.

***

**For the first odd site below $n^\gamma$, one fixed moment
of the landing ratio detects how closely multiples of
$\log_2 3$ approach integers. Its mean error cannot be
$o(1/\ln X)$.**

## Statement

Use positive odd starts $n$ and set
$$
 g(n)=v_2(3n+1),\qquad Sn=(3n+1)2^{-g(n)},\qquad
 \theta=\log_2 3 .
$$
Fix $\theta/2<\gamma<1$ and $q>0$. Write $d=1-\gamma$,
$I=1-H_2(\gamma/\theta)$, where
$H_2(a)=-a\log_2 a-(1-a)\log_2(1-a)$.
Stop at the first $j\ge1$ with $S^j n<n^\gamma$.
At that time put
$$
 L_j=\sum_{0\le i<j}g(S^i n),\qquad
 Y_j=S^j n-3^j2^{-L_j}n,\qquad R_n=S^j n/n^\gamma .
$$
The unmarked summand is $R_n^q$. More generally take
$$
 f(n)=R_n^q\,a_0(n)b_0(S^j n)\phi(S^j n,Y_j).              \tag{1}
$$
Set $R_n=f(n)=0$ if the stopping time is infinite.
All tests are fixed and complex valued. Use half-Hölder
$a_0,b_0$ on $X_2=1+2\mathbb Z_2$ with distance
$2|x-x'|_2$, and bounded Lipschitz $\phi$ on
$Y=\mathbb Z_3\times[0,\infty)$ with distance
$|z-z'|_3+|y-y'|^{1/2}$. The terminal integer in $\phi$
is read in $\mathbb Z_3$, while $Y_j$ is a real offset.
Taking all three tests equal to 1 recovers the unmarked case.

**(a) Poles.** The series
$D_f(w)=\sum_{n\ {\rm odd}} f(n)n^{-w}$ continues
meromorphically from $\Re w>1$ to $\Re w>1-\min(I,d/2)$,
and in the unmarked case to $\Re w>1-I$. In the respective
region all poles are simple and belong to
$$
 w=1+dp,\qquad \Re p\le0,\qquad 2^{1+p}=1+3^p.             \tag{2}
$$
In the unmarked case every such point in the continuation
region is a pole. The real parts of these poles accumulate at
1 from below. Only $w=1$ lies on $\Re w=1$. The restriction
$\Re p\le0$ matters since $p=1$ also solves the equation.

For $\mu=2\ln 2-\ln 3$ take the two disks in the $p$ plane
with centers
$$
 \pm\left(\frac{2\pi i l}{\ln 2}
          +\frac{2\pi i(l\theta-k)}{\mu}\right).
$$
In each row below and for $d$ at most the indicated bound,
each disk contains exactly one root giving an unmarked pole.

| $l$ | $k$ | Radius | Upper bound for $d$ |
| --- | --- | --- | --- |
| 53 | 84 | 0.009 | 0.17 |
| 306 | 485 | 0.0018 | 0.19 |

**(b) Mean.** Take independent gaps of probabilities
$2^{-g}$ for $g\ge1$. Starting at zero, add $g\ln 2-\ln 3$
at each step and let $H$ be the first strictly positive
height. In the same order, up to and including that step,
apply the maps
$$
 B_g(z,y)=2^{-g}(3z+1,3y+1).
$$
Call the resulting random map $B$. It has a unique
stationary probability $\pi$ of finite first moment for
the metric on $Y$, so $\pi=\mathbb E B_*\pi$. With $m_2$
the odd Haar probability on $X_2$, define
$$
 C_f=\frac{m_2(a_0)m_2(b_0)}{2q\,\mathbb E H}
       \mathbb E\left[(1-e^{-qH})
       \int_Y\phi(Bu)\,d\pi(u)\right].                      \tag{3}
$$
The two occurrences of the record in the expectation use
the same gaps. The constant $C_f$ is the residue at $w=1$,
zero if regular, and
$$
 E_f(X)=\frac1X\sum_{\substack{n\le X\\n\ {\rm odd}}} f(n)
             -C_f\longrightarrow0\qquad(X\to\infty).
$$
In particular the unmarked limit is
$(1-\mathbb E e^{-qH})/(2q\,\mathbb E H)>0$.

**(c) Rates and cancellation.** The analytic function $J$ in
[[theory/models_computation/tao_power_rate/L15380_resonances_of_integer_stopping_sums/_proof|the residue test (19)]]
either vanishes identically near zero, giving
$E_f(X)=O(X^{-\epsilon})$ for some $\epsilon>0$, or has
finite order $m\ge0$ there. In the latter case,
for every $b>0$, writing $\|u\|$ for distance to the nearest
integer, we have
$$
 \begin{aligned}
 E_f(X)=O((\ln X)^{-b-m/2})
 &\iff \inf_{j\ge1}j^{1/b}\|j\theta\|>0,\\
 E_f(X)=o((\ln X)^{-b-m/2})
 &\iff j^{1/b}\|j\theta\|\to\infty .
 \end{aligned}                                             \tag{4}
$$
Here $j$ runs through positive integers. In this case
$\limsup_{X\to\infty}(\ln X)^{1+m/2}|E_f(X)|>0$.
Any nonzero $C_f$ forces the finite case with $m=0$.

For $b_0=\phi=1$, every integer $m\ge0$ occurs by taking
$$
 a_0=\sum_{k=0}^m\binom mk(-1/2)^{m-k}
          1_{\{\text{first }k\text{ gaps all equal }1\}}.
$$
The $k=0$ term uses the full space. An initial gap cylinder
is the set of odd binary inputs beginning with one fixed
finite gap word. If $a_0$ is the difference of indicators
of two such cylinders with the same word length and gap
sum, then $C_f=0$ and the power saving in $X$ holds for
every allowed $b_0,\phi$.

## What it says

The poles measure the contribution of each small rotation
error. Averaging up to a size $X$ introduces a second
frequency denominator. For the unmarked ratio the term
with index $j$ near the imaginary axis therefore has
coefficient of order $j^{-2}$. Near cancellation at one
$X$ can conceal that term. A fixed interval in $\ln X$
suffices to detect it.

The initial gaps $(1,2)$ and $(2,1)$ give an example of
complete cancellation. They have different real offsets
after two steps but equal lengths and total gap. Their
difference removes the nearby poles even when the terminal
test reads the offset.

## What it does not give

No bound at $b=1$ in the big-oh part of (4) is proved.
The continuation widths are sufficient widths. There is
no assertion of optimality, uniformity as $\gamma$ tends
to an endpoint, or control of individual orbits after the
stopping time. The limit allows exceptional starts.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14159_rate_of_first_entrance_into_a_finite_set/_index|L14159]]
already gives a two-sided arithmetic criterion with the
same characteristic equation. Its error is the supremum
over $R$ of the total variation error for first shortcut
entrance into $[1,R]$ at sample size $R2^h$. Its power is
$h^{-1/(2\tau)}$ for the condition
$\inf_j j^\tau\|j\theta\|>0$ with $\tau\ge1$. The lower
bound lets $R$ grow at fixed $h$. The paper argument in
`paper/parts/p01_one_random_start/entrance_rates.tex`
also treats little-oh. Here the threshold varies with
each input, the clock counts odd returns, and a single
fixed moment gives the power $(\ln X)^{-1/\tau}$.
We also obtain the actual integer poles and the order
of cancellation for fixed marks.

The renewal argument in Section 2 of the proof of
[[theory/models_computation/tao_power_rate/L1150_twisted_mixing_power_density/_index|L1150]]
already gives the geometric transform and the roots
approaching its imaginary axis.
The [[research/models_computation/tao_power_rate/_index|sharp cutoff discussion]]
gives simple poles for the scalar renewal discrepancy.
The transform here stops at strict records and retains
the integer landing test. Neither the twisted mixing
hypothesis there nor the separate windowed Landau criterion
in the research note enters this proof.

[[../library/korec_1994_density_estimate/theorem_1|Korec's density estimate]]
gives descent on a set of natural density one for the same
exponent range on the shortcut clock.
[[theory/models_computation/tao_power_rate/L14130_first_hits_and_masses_of_tilted_minima/_index|L14130]]
gives a limiting law for visits to a fixed finite set,
including misses.
[[theory/models_computation/tao_power_rate/L13822_parities_at_first_entrance/_index|L13822]]
treats the future parities at first entrance below a common
moving threshold.
[[theory/models_computation/tao_power_rate/L13800_first_passage_at_an_odd_return/_index|L13800]]
takes harmonic mass at a prescribed count barrier.
[[theory/models_computation/tao_power_rate/L14360_cycle_poles_of_gap_likelihood_moments/_index|L14360]]
detects cycle rates by positive real poles in a series
indexed by depth.

**The search behind "new".** On 2026-12-26 the comparison
covered the ledger, selected theory and research pages on
first entrance, renewal, and spectra, the entrance-rate
section of the paper, and the relevant library cards.
No separate literature survey was made.

## Standing

Proved at tier 0, recorded by Plasma AI. A supplied working
text gives the integer resonances in a narrow strip, the
big-oh criterion, and the order of cancellation. An anonymous
reader examined these arguments and the two example bands
at $d=1/8,q=1$. Independence from the writer and card author
is unestablished. A separate Astra reader checked the
integer and operator arguments needed here and derived
the stopped binary length estimate, wider strips, extended
band ranges, and little-oh criterion. The Astra card author
reconstructed the integer transfer, triangular inverses,
residue comparison, and sharp rates, supplied the disk
comparison at the linearized centers, and checked the wider
bounds. No independent verification record or formal proof
is filed.

**Dependency roles.** The proof derives all needed
estimates here. The links above are comparisons.
[[theory/models_computation/tao_power_rate/L15381_essential_spectrum_of_the_skew_map/_index|L15381]]
computes the essential spectrum of the corresponding
one-step operator. Only its elementary triangular bounds,
derived here, enter the stopped transform.

## How to verify

Read the
[[theory/models_computation/tao_power_rate/L15380_resonances_of_integer_stopping_sums/landing_comparison|integer comparison]],
the [[theory/models_computation/tao_power_rate/L15380_resonances_of_integer_stopping_sums/record_operators|record transform]],
and the [[theory/models_computation/tao_power_rate/L15380_resonances_of_integer_stopping_sums/_proof|pole and rate proof]]
in that order. Run the
[[theory/models_computation/tao_power_rate/L15380_resonances_of_integer_stopping_sums/evidence/_index|finite checks]]
from the repository root.

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15380_resonances_of_integer_stopping_sums/evidence/main.py
```

## Roadmap

The endpoint $O(1/\ln X)$ for the unmarked mean requires
$\inf_{j\ge1}j\|j\theta\|>0$ by (4). The argument gives
no such Diophantine lower bound. Extending the comparison
to $\gamma=\theta/2$ would also require a new way to control
long binary prefixes, since $I$ vanishes there.
