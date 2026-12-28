---
name: theory/models_computation/tao_power_rate/L16116_early_and_separated_products
desc: |
  Neighboring lifted lengths agree up to a lower
  fluctuation window with a Gaussian tail. Separated
  signed products measure the variance of the eventual
  slope. A short growing interval of lags suffices,
  while a fixed lag retains phase information.
tags: []
sources: []
id: L16116
statement: |
  Let T halve evens and send odd y to (3y+1)/2, J_t count
  earlier odd departures, R(y)=3y+2^v_2(y), L_i=floor(log R^i)
  with binary logs. Take x uniform on integers in [X,2X),
  D_i=L_i(x+1)-L_i(x), V_i=D_(i+1)-D_i, B=log X, theta=log 3,
  gamma=1-theta/2, N=floor(B/gamma), m=floor(N/2), r=floor(B/8).
  Use Pr_*,E_* conditional on unequal (site,count) pairs at r.
  For 1<=u<=sqrt(N)/2 the conditional chance of any nonzero
  D_i through m-u sqrt(N) is O_P(exp(-a u^2)+N^(-P)) for some
  a>0 and every P>0. Sum of unconditioned E abs(V_i) from r
  through m+C sqrt(N) is O_C(1) for fixed C.
  Put f=0 on escape and f=p/q-theta on periodic basins of
  shortcut period p with q odds, S=f(x+1)-f(x).
  The two minima are conditionally tight, their first odd
  counts k are m+O_Pr*(sqrt(N)), and
  max_(0<=i<=N) abs(D_i-S(i-m)_+)=O_Pr*(sqrt(N)).
  For some delta>0 the conditional expectation of S given
  the first floor(delta B) low bits tends to zero in L1(Pr_*),
  also for any common bounded function of the minima differenced
  in that order, uniformly at norm one.
  E_* S^2 tends to V=2 sqrt(gamma/8) Var(f) under natural mass.
  For 1<=h<N-r and b=N-m-h with b/sqrt(N) tending to infinity,
  the ordered E_* sum of V_i V_j on r<=i,j<N, abs(i-j)>=h
  is asymptotic after division by b(b+1) to V in additive error o(1).
  For b<=0 it is O_P(N exp(-a b^2/N)+N^(-P)).
  For integers h>=0,W>=1 let Q(h,W) average V_i V_(i+h+j)
  over r<=i<N, 0<=j<W using zero for second index >=N and
  denominator NW. Then Q(h,W) equals S^2 times the average
  of (1/2-(h+j)/N)_+ over these j, plus O(1/W) and
  O_Pr*(1/sqrt(N)) simultaneously. If W tends to infinity,
  W/N tends to w>=0 finite and h/N tends to t>=0 finite,
  E_* Q tends to V times the integral from 0 to 1 of
  (1/2-t-wz)_+ dz. In L1(Pr_*) uniformly
  for 0<=h<N with the supremum inside the norm, Q(h,1)
  equals (1/2-h/N)_+ times the limiting time mean of V_i V_(i+h)
  on that pair up to o(1). For fixed 1/2<alpha<1 and
  0<=rho<1-alpha, sample ordered dates I,J uniformly in
  [alpha N,N) with abs(I-J)>=rho N. Conditional on both
  minima and their k's the two V readings factor in mean
  total variation up to o(1), both means S+o_L1(1).
  V=0 iff all positive starts visit one. [map: shortcut T and lift R]
status: proved
tier: 0
depends_on: [L16115]
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16116_early_and_separated_products

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16116_early_and_separated_products/_proof|_proof]]: Keep the survival factor in each dyadic block of
prefix bits. Erase the residual progression on one
row, estimate its minimum, and separate phase averages
from single lags by interval discrepancy.

[[theory/models_computation/tao_power_rate/L16116_early_and_separated_products/evidence/_index|evidence/]]: Check exact survival support and the two orders of
summation in finite separated products.

***

**Averaging the lag over any growing number of dates
removes phase dependence from the signed correlation.
At one exact lag the phases remain.**

## Statement

Use binary logs and the positive shortcut map
$T(2u)=u$, $T(2u+1)=3u+2$. Let $J_t$ count odd sites
before date $t$. Set
$$
 \begin{gathered}
 R(y)=3y+2^{v_2(y)},\quad L_i(y)=\lfloor\log R^i(y)\rfloor,
 \quad D_i=L_i(x+1)-L_i(x),\quad V_i=D_{i+1}-D_i,\\
 \theta=\log3,\quad \gamma=1-\theta/2,\quad B=\log X,
 \quad N=\lfloor B/\gamma\rfloor,\quad
 m=\lfloor N/2\rfloor,\quad r=\lfloor B/8\rfloor .
 \end{gathered}
$$
Sample $x$ uniformly on the integers in $[X,2X)$.
Let $A_t$ denote unequal pairs $(T^t y,J_t(y))$ for
$y=x,x+1$. Write $\Pr_*,\mathbb E_*$ for conditioning
on $A_r$. A bound $O_{\Pr_*}$ denotes tightness after
division by the specified scale.

### Before and after the middle date

For absolute $a>0$, any $P>0$, $1\le u\le\sqrt N/2$,
and fixed $C$, we have
$$
 \begin{aligned}
 \Pr_*(\exists\,0\le i\le m-u\sqrt N:\ D_i\ne0)
    &\ll_P e^{-a u^2}+N^{-P},\\
 \sum_{r\le i\le m+C\sqrt N}\mathbb E|V_i|&\ll_C 1 .
 \end{aligned}                                                  \tag{1}
$$
The second estimate also bounds the sum of
$\mathbb E|V_i V_{i+2}|$ there.

Write $z(y)$ for the least site ever attained, $k(y)$
for the number of odd departures before its first occurrence,
and $\mathcal M$ for both such records. Set $f(y)=0$ for
an escaping trajectory and $f(y)=p/q-\theta$ on a basin
of a cycle with shortcut period $p$ and $q$ odd departures.
Put $S=f(x+1)-f(x)$ and let $\mathcal P$ reveal the first
$\lfloor\delta B\rfloor$ low bits of $x$. For some fixed
$\delta>0$, for both rows,
$$
 \begin{gathered}
 z(y)=O_{\Pr_*}(1),\qquad k(y)=m+O_{\Pr_*}(\sqrt N),\\
 \max_{0\le i\le N}|D_i-S(i-m)_+|=O_{\Pr_*}(\sqrt N),\\
 \mathbb E_*|\mathbb E_*(S\mid\mathcal P)|=o(1).
                                                               \tag{2}
 \end{gathered}
$$
The last bound holds also with $S$ replaced by
$g(z(x+1))-g(z(x))$, uniformly for $|g|\le1$.

### Separation and lag averages

With variance under natural component masses set
$\mathcal V=2\sqrt{\gamma/8}\operatorname{Var}(f)$.
Then $\mathbb E_* S^2\to\mathcal V$, and
$\mathcal V=0$ exactly when every positive start visits
one. For $1\le h<N-r$ put $b=N-m-h$ and
$$
 W_h=\mathbb E_*\sum_{\substack{r\le i,j<N\\ |i-j|\ge h}}V_iV_j.
$$
Then
$$
 \begin{aligned}
 W_h/(b(b+1))&=\mathcal V+o(1) &&(b/\sqrt N\to\infty),\\
 |W_h|&\ll_P N e^{-a b^2/N}+N^{-P} &&(b\le0).
 \end{aligned}                                                  \tag{3}
$$
The absolute $a>0$ can be reduced throughout.
For integral $h\ge0,W\ge1$ put
$$
 Q(h,W)=\frac1{NW}\sum_{i=r}^{N-1}\sum_{j=0}^{W-1}
           V_i V_{i+h+j}\mathbf1_{\{i+h+j<N\}} .
$$
Simultaneously for all such $h,W$,
$$
 Q(h,W)=\frac{S^2}{W}\sum_{j=0}^{W-1}
 \left(\frac12-\frac{h+j}N\right)_+
       +O(1/W)+O_{\Pr_*}(N^{-1/2}).                            \tag{4}
$$
The random error bound is common to all windows.
If $W\to\infty$, $W/N\to w$ and $h/N\to\lambda$
with finite $w,\lambda\ge0$, then
$$
 \mathbb E_* Q(h,W)\longrightarrow
 \mathcal V\int_0^1(1/2-\lambda-wz)_+\,dz .
$$
For $W=o(N)$ the coefficient is $(1/2-\lambda)_+$.
For $h=0,W=N$ it is $1/8$.

For each pair let $\Lambda_h$ be the limiting time mean
of $V_iV_{i+h}$ as $i$ ranges from zero through a growing
integer. It exists and
$$
 \mathbb E_*\sup_{0\le h<N}
 |Q(h,1)-(1/2-h/N)_+\Lambda_h|\to0.                            \tag{5}
$$
Finally take fixed $1/2<\alpha<1$, $0\le\rho<1-\alpha$.
Independently of $x$ sample ordered dates $I,J$ uniformly
from the integers in $[\alpha N,N)$ subject to
$|I-J|\ge\rho N$. Given $\mathcal M$ under $\Pr_*$, the
joint law of $V_I,V_J$ differs from the product of its
marginals by $o(1)$ in mean total variation. The two
conditional means are $S+o_{L^1}(1)$.

## What it says

Even $W$ growing as slowly as $\lceil\log\log N\rceil$
in (4) gives a test at $h=\lfloor N/4\rfloor$. The
low bits in (2) leave the signed contrast unpredictable
in first mean. The minimum records determine the two
late tails, even though the dates are random.

## What it does not give

At lag two (4) leaves an error of constant order.
The late factorization uses random dates and includes
the clocks of both minima. It does not imply that the
two trajectories become independent.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L16009_five_late_products_of_length_differences/_index|L16009]]
bounds cancellation on intervals and detects a visit
paired with a miss in a late window. The conditional
laws here start at the earlier disagreement event $A_r$.
They distinguish arbitrary single lags from moving
averages and quantify the remaining variance.

**The search behind "new".** The comparison covers the
local moving-product and neighbor-arrival estimates,
including L14417 and L16025. It makes no claim of
outside priority.

## Standing

Proved, tier 0. The card author (GPT-6) reconstructed
the early and separated estimates from working arguments
on survival and minimum records, using a single fixed
delay before the early test. No independent verification
record is filed.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.** [[theory/models_computation/tao_power_rate/L16115_delayed_pair_restart/_index|L16115]]
supplies the survival estimates, trit comparison,
bounded visits, and permanent label law. Its
component positivity is used for the zero criterion.

## How to verify

Check the conditioning ratio and remaining height in
the [proof](_proof.md), then the two orders of summation
in (4). The [[theory/models_computation/tao_power_rate/L16116_early_and_separated_products/evidence/_index|finite checks]]
test support, the post-minimum readings, and the
counts in the window comparisons.

## Roadmap

It remains to control the signed correlations for the
actual map at a separation with a nonzero coefficient
of $\mathcal V$.
