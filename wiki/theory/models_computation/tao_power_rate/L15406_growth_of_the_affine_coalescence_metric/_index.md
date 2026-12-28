---
name: theory/models_computation/tao_power_rate/L15406_growth_of_the_affine_coalescence_metric
desc: |
  The affine coalescence metric has finite balls with binary
  logarithm asymptotic to pi R^2. Real and denominator limits
  give separate terms, both in a ball and at a fixed fair
  deadline. The maximum for integer shifts and the order of the
  largest four-point defect follow. These are fair-input results.
tags: []
sources: []
id: L15406
statement: |
  Use T(2x)=x, T(2x+1)=3x+2 on Z_2, x Haar, J_t the
  number of odd inputs before t. For g=(d,q) acting by
  gx=3^d x+q with d integral, q in Z[1/3], let
  D_t=d+J_t(gx)-J_t(x), psi(g)=lim E|D_t|, L(q)=psi(0,q).
  Let p_n(g) be the probability of no j<=n with D_j=0 and
  T^j(gx)=T^j(x). Use binary logs, theta=log 3, gamma=1-theta/2.
  For a,b in [0,infinity] write B_N(a,b) for |q|<=2^(aN)
  and 3^floor(bN) q integral, omitting a bound at infinity.
  Put E_N(t)=B_N(gamma t,t/2), Phi(a,b,t)=min(a,gamma t)
  +theta min(b,t/2), Z standard normal, G(u,t)=E|u+sqrt(t/2) Z|.
  The metric psi(gh^(-1)) is proper. If |d|/R -> u finite,
  limsup sup over q in E_(R^2)(t) of psi(d,q)/R <=G(u,t)
  for t>0. For u<=1 let G(u,s(u))=1, s(1)=0. Then
  R^(-2) log(1+#{q in B_(R^2)(a,b): psi(d,q)<=R})
  -> Phi(a,b,s(u)). For the whole radius R ball about id,
  the integer translations in it, and its translations with
  |q|<=1, log count divided by R^2 tends respectively to
  pi, pi gamma, pi(1-gamma). The L14684 action is metrically
  proper and the log count with cocycle norm <=R is
  (pi+o(1))R^4. In the metric ball the maximum over four
  points of the largest minus second largest of the three
  paired distance sums is of order R, even restricting to maps
  of nonnegative degree and integral intercept.
  If |d|/sqrt(n) -> lambda finite put F(t)=E erf(
  |lambda+sqrt(t/2) Z|/sqrt(1-t)) for 0<=t<1, F(1)=1.
  Then liminf inf_q p_n(d,q)>=erf(lambda), and for t<1
  limsup sup over E_n(t) of p_n(d,q)<=F(t). For erf(lambda)<p<1,
  n^(-1) log #{q in B_n(a,b): p_n(d,q)<=p} -> Phi(a,b,F^(-1)(p)).
  For d=0 the rate over all positive integers is gamma sin^2(pi p/2).
  For positive integers k and W=sqrt(log X/(pi gamma)),
  max_{k<=X} L(k)~W. Uniformly sampling any subset of [1,X]
  of size X^(1-o(1)) gives L(k)/W -> 1 in probability.
  For every epsilon>0, nonzero integral k satisfies
  L(k)<=(1+epsilon)sqrt((log|k|-gamma v_2(k))/(pi gamma))
  +O_epsilon(1), sharp to first order. For 0<v,p<1 and
  n=floor(log X/gamma), the positive integers k<=X with
  L(k)<=vW and p_n(0,k)<=p number X^(min(v^2,sin^2(pi p/2))+o(1)).
  With only L(k)<=vW their number is X^(v^2+o(1)), even
  without k<=X.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L14682, L14684]
created: 2026-12-26T08:18:26Z
updated: 2026-12-27T03:28:03Z
---

# theory/models_computation/tao_power_rate/L15406_growth_of_the_affine_coalescence_metric

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15406_growth_of_the_affine_coalescence_metric/_proof|_proof]]: Compare two translates at many scales to bound the longest
holds. Count moves only on active dates. Read the translation
backwards from the active words and apply reflection at a
fixed deadline.

[[theory/models_computation/tao_power_rate/L15406_growth_of_the_affine_coalescence_metric/evidence/_index|evidence/]]: Enumerate prefix pairs of both degree signs. Check the
departure drift, the parity lift, and reverse decoding of
translations including negative terminal gaps.

***

**Removing holds at tied counts from the clock gives the sharp
growth of the coalescence metric.**

## Statement

Use $T(2x)=x,\ T(2x+1)=3x+2$ on $\mathbb Z_2$. Let $J_t$
count odd inputs before $t$. Take $x$ Haar and
$g=(d,q)$ in the group $G$ of maps $gx=3^dx+q$ with
$d\in\mathbb Z,\ q\in\mathbb Z[1/3]$. Put
$$
 D_t=d+J_t(gx)-J_t(x),\quad
 \psi(g)=\lim_{t\to\infty}\mathbb E|D_t|,\quad
 L(q)=\psi(0,q).
$$
Write $\tau$ for the first $t$ with $D_t=0$ and $T^tgx=T^tx$,
and $p_n(g)=\Pr(\tau>n)$. The metric is $\psi(gh^{-1})$.
Use binary logarithms and set
$\theta=\log 3,\ \gamma=1-\theta/2$.

For $a,b\in[0,\infty]$ let $B_N(a,b)$ consist of translations
$q$ satisfying
$$
 |q|\le2^{aN},\qquad 3^{\lfloor bN\rfloor}q\in\mathbb Z ,
$$
omitting a restriction at infinity. For $t\ge0$ put
$$
 \Phi(a,b,t)=\min(a,\gamma t)+\theta\min(b,t/2),\qquad
 E_N(t)=B_N(\gamma t,t/2).
$$

### Balls

The metric is proper. Write $Z$ for a standard normal and
$G(u,t)=\mathbb E|u+\sqrt{t/2}Z|$. For $0\le u<1$ let $s(u)$
solve $G(u,s(u))=1$ and put $s(1)=0$. Thus $s(0)=\pi$.
If $|d|/R\to u\in[0,1]$ as $R\to\infty$, then
$$
 R^{-2}\log\left(1+\#\{q\in B_{R^2}(a,b):\psi(d,q)\le R\}\right)
 \longrightarrow\Phi(a,b,s(u)).
$$
For every finite $u\ge0$ with $|d|/R\to u$ and fixed $t>0$,
$$
 \limsup_{R\to\infty}\sup_{q\in E_{R^2}(t)}\frac{\psi(d,q)}R
 \le G(u,t).
$$

The logarithms of the following counts, divided by $R^2$,
have the indicated limits.

| Elements of the radius $R$ ball about the identity | Limit |
|---|---|
| All of $G$ in the ball | $\pi$ |
| Integer translations | $\pi\gamma$ |
| Translations with $\lvert q\rvert\le1$ | $\pi(1-\gamma)$ |

The invariant wall action of L14684 is metrically proper.
The count with cocycle norm at most $R$ has logarithm
$(\pi+o(1))R^4$. In the metric ball the largest four-point
defect is of order $R$, already on maps with $d\ge0$ and integral
$q$. Here the defect is the largest minus the second largest
among the three sums of two distances from pairing four points.

### Deadlines

For $0\le t<1$ put
$$
 F_\lambda(t)=\mathbb E\operatorname{erf}
 \left(\frac{|\lambda+\sqrt{t/2}Z|}{\sqrt{1-t}}\right),\qquad
 F_\lambda(1)=1,\qquad
 \operatorname{erf}(y)=\frac2{\sqrt\pi}\int_0^y e^{-v^2}\,dv .
$$
If $|d|/\sqrt n\to\lambda$ finite, then for $0\le t<1$,
$$
 \limsup_n\sup_{q\in E_n(t)}p_n(d,q)\le F_\lambda(t),\qquad
 \liminf_n\inf_q p_n(d,q)\ge\operatorname{erf}(\lambda).
$$
For $\operatorname{erf}(\lambda)<p<1$,
$$
 n^{-1}\log\#\{q\in B_n(a,b):p_n(d,q)\le p\}
 \longrightarrow \Phi(a,b,F_\lambda^{-1}(p)).
$$
In particular the number of positive integers $k$ with
$p_n(0,k)\le p$ has logarithm
$(\gamma\sin^2(\pi p/2)+o(1))n$ for $0<p<1$.

### Extremes and joint counts

For $X\to\infty$ set $W_X=\sqrt{\log X/(\pi\gamma)}$ and
$n=\lfloor\log X/\gamma\rfloor$. Then
$\max_{1\le k\le X} L(k)\sim W_X$, and $L(k)/W_X\to1$ in
probability under uniform sampling on **any** subset of
$[1,X]\cap\mathbb Z$ of size $X^{1-o(1)}$. For fixed $0<v,p<1$,
$$
 \#\{1\le k\le X:L(k)\le vW_X,\ p_n(0,k)\le p\}
   =X^{\min(v^2,\sin^2(\pi p/2))+o(1)}.
$$
With only the metric test the exponent is $v^2$, even if all
positive integers are allowed. For integer $k\ne0$ and every
$\epsilon>0$ we have the sharp leading coefficient in
$$
 L(k)\le(1+\epsilon)\sqrt{\frac{\log|k|-\gamma v_2(k)}{\pi\gamma}}
           +O_\epsilon(1).
$$

## What it says

A date is active when the adjusted counts differ or the parities
are about to differ. On this clock the gap moves about half the
time, uniformly even for very large translations. The walk bounds
how many active dates a short pair can need. The parity words on
those dates determine the translation. Decoding them backwards
separates the real constraint from the denominator constraint.
The same count applies to pairs that must agree by a deadline.

At positive degree $d$ and radius $d+\kappa+\xi$ with fixed
$\xi>0$, the degree ratio tends to one. Assuming the finite-place
rational Subspace Theorem, [[theory/models_computation/tao_power_rate/L15789_affine_maps_near_the_least_distance/_index|L15789]]
finds the smaller scale $d^2/\ln d$ for the log count and gives
the dependence on the allowance above the limiting correction
$\kappa$.

## What it does not give

The estimates give leading logarithmic rates. They give neither
a bounded error for the maximum nor a matching asymptotic for
every individual shift. The law samples a common fair binary
input. A finite or permanent test on ordinary positive integers
requires a separate transfer.

## What was on file and what is new

L14682 supplies the right-invariant metric, its one-step relations,
and a tail law at fixed parameters. L14683 gives unbounded
translation lengths. L14684 reduces properness of its action to
properness on translations. L14685 gives a four-point defect at
least of order $\sqrt R$. L14665 bounds every integer shift with
an extra factor $\sqrt2$ in the leading term. L14666 bounds how
many shifts have small distance in a finite range. L14667 gives
the typical integer constant, a typical arcsine law, and the
integer ball lower exponent. The block comparison in
`paper/parts/p07_machinery/two_paths_common_bits.tex` treats the
clock before a small gap. Here we control the clock on all active
dates for arbitrary translations, including rationals. This gives
properness, both slice laws, the joint count, the sharp extremal
bound, and the linear defect.

**The search behind "new".** On 2026-12-26 the ledger, theory and
research pages, and library were searched for coalescence metric,
properness, finite balls, ball growth, four-point defect, active
dates, fraction of moves, holds at a tie, the constants of
translations, $\pi\gamma$, the error function, and the arcsine
law. The related cards and the manuscript clock argument were
read for comparison. No outside literature search was made.

## Standing

Author-recorded, tier 0. The working argument was written by
Astra. A separate Astra reader read the source independently
of the writer and the card's author. The author, Astra in another
context, derived the pair estimates, packing, uniform clock,
backward counts, box and deadline estimates, and extremal
consequences. The reader compared the outline and proof before
final transcription. These roles use the same model family. No
independent verification record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14682_coalescence_metric_on_the_affine_group/_index|L14682]]
is used as stated for the metric, its degree bound, and almost sure
coalescence. The [proof](_proof.md) also derives the latter two
properties directly.
[[theory/models_computation/tao_power_rate/L14684_invariant_walls_for_the_coalescence_metric/_index|L14684 (a)]]
is used as stated for the squared norm identity only. The metric
construction and the wall representation were read and taken as
given. The block comparison and other cards above are comparisons.
The argument uses textbook probability and no Subspace Theorem.

## How to verify

In the [proof](_proof.md) check the two distinct uses of a common
input. In Section 3 both rows must depart simultaneously. In
Section 5 one input need only serve a fixed fraction of the
translations. Check that the clock estimate in Section 4 is
uniform in the location of the interval of intercepts, then that
Section 7 uses a walk avoidance event without conditioning on
the walk's clock. The
[[theory/models_computation/tao_power_rate/L15406_growth_of_the_affine_coalescence_metric/evidence/_index|finite checks]]
test the drift, local words, and reverse decoding.

## Roadmap

Find a second term for the logarithmic ball counts. Determine
whether the normalized largest four-point defect has a limit.

For translations of binary height in $[n,n+1)$,
[[theory/models_computation/tao_power_rate/L15787_translations_at_bounded_relative_cost/_index|L15787]]
uses the ball estimate on a remainder. Under the finite-place
rational Subspace Theorem it gives a logarithmic count
at each fixed normalized cost above the minimum, also
for prescribed reduced denominators $3^{b_n}$ with
$b_n=n/2+x\sqrt{n/2}+o(\sqrt n)$ for fixed real $x$.
