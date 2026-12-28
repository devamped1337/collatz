---
name: theory/models_computation/tao_power_rate/L15526_moving_cutoff_for_the_next_parity
desc: |
  At one odd count, weight the next parity sign by the reciprocal
  of the start. As the lower cutoff moves, the balanced row
  measures escape and recovers all moments of the component
  slopes. The sign estimate needed for convergence remains open.
tags: []
sources: []
id: L15526
statement: |
  Use T(2x)=x and T(2x+1)=3x+2 on positive integers. Write J_n
  for the number of odd departures before n, e(y)=2[y odd]-1,
  theta=log_2 3, gamma=1-theta/2, c=gamma ln 2, lambda=1/theta.
  Write d_E for the natural density of starts never repeating,
  d_C for the basin density of each positive cycle C, d_1 for
  the density reaching one, and r_C for the odd fraction of C.
  Put A_C=(1-theta r_C)/gamma, beta_C=1/A_C-1, a_C=A_C/(2r_C).
  For integers n>=1, 0<=k<=n and 1<X<=D=2^n 3^(-k) set
  N=ln X/c, t=(2k-n)/sqrt N, u=2 log_3(D/X)/sqrt N and
  B_(n,k)(X)=sum_C d_C Phi(t-beta_C u) for the standard normal cdf Phi.
  Uniformly as X tends to infinity, for fixed 0<=l<r<infinity
  the number of integers lX<x<=rX with J_(n+h)(x)<k+i divided
  by (r-l)X is B_(n,k)(X)+o(1) for any bounded integer shifts h,i.
  Write S(n,k,X) for the sum of e(T^n x)/x over X<x<=2^n with
  J_n(x)=k. Then S(n,k,X)/(2c)=Phi((2k-n)/sqrt n)-B_(n,k)(X)+o(1)
  uniformly in the same range. For even n, k=n/2, X=D 3^(-v sqrt n/2)
  and fixed v>=0, S(n,k,X)/c tends to
  F(v)=d_E+sum_C d_C erf(beta_C v/sqrt 2). For v tending to
  infinity with X tending to infinity the limit is 1-d_1.
  At each v>0, F(v)=0 iff every positive start reaches 1.
  Let mu have mass d_E at zero and contributions d_C at a_C.
  For independent R of density r exp(-r^2/2) on r>0 and W_j
  a sum of j independent mean-one exponentials, the moments
  are m_0=1 and m_j=1-E F(2 lambda W_j/R) for integers j>=1.
  For independent A,B of law mu put H_j=E(A-B)^(2j) and
  L_h=sum_(j=1..h) (-1)^(j+1) binom(h,j) H_j.
  Then E sqrt(abs(A-B))=sum_(h>=1) (-1)^(h+1) binom(1/4,h) L_h
  with nonnegative terms and tail at most (K+1)^(-1/4) after K.
  [map: positive shortcut T]
status: proved
tier: 0
depends_on: [L13778, L13790, L14039]
created: 2026-12-26T11:32:34Z
updated: 2026-12-26T11:32:34Z
---

# theory/models_computation/tao_power_rate/L15526_moving_cutoff_for_the_next_parity

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15526_moving_cutoff_for_the_next_parity/_proof|_proof]]: Stop a fair walk at bounded height and compare the remaining
count to the threshold before taking a normal limit. Remove
the first parity at the lower cutoff. A product of independent
random variables converts the resulting profile to moments.

[[theory/models_computation/tao_power_rate/L15526_moving_cutoff_for_the_next_parity/evidence/_index|evidence/]]: Exact finite checks of the next parity split and the pair
polynomials. Numerical checks of the clock conversion and
the product integral used for the moments.

***

**Moving the lower cutoff at one balanced count recovers the
distribution of the component slopes, including the atom at zero
from escape.**

## Statement

Use $T(2x)=x$ and $T(2x+1)=3x+2$ on the positive integers.
Put
$$
 J_n(x)=\sum_{i=0}^{n-1}[T^i x\text{ odd}],\qquad
 e(y)=2[y\text{ odd}]-1,\qquad
 \theta=\log_2 3,\quad \gamma=1-\theta/2,\quad
 c=\gamma\ln2,\quad \lambda=1/\theta .
$$
Write $d_E$ for the natural density of starts never repeating
a state. Count each positive cycle $C$ once, with basin density
$d_C$ and fraction $r_C$ of odd sites on one lap. Write $d_1$
for the basin density of $\{1,2\}$. Set
$$
 A_C=\frac{1-\theta r_C}{\gamma},\qquad
 \beta_C=\frac1{A_C}-1,\qquad
 a_C=\frac{A_C}{2r_C}=\frac{1/r_C-\theta}{2\gamma}.
$$
The two slopes $A_C$ and $a_C$ use shortcut steps and odd
departures respectively.

For integers $n\ge1$, $0\le k\le n$, and real $1<X\le D=2^n3^{-k}$
put
$$
 N=\frac{\ln X}c,\qquad t=\frac{2k-n}{\sqrt N},\qquad
 u=\frac{2\log_3(D/X)}{\sqrt N},\qquad
 B_{n,k}(X)=\sum_C d_C\Phi(t-\beta_C u)
$$
with $\Phi$ the standard normal distribution function. For each
fixed $0\le l<r<\infty$ and bounded integer shifts $h,i$,
uniformly as $X\to\infty$,
$$
 \frac{\#\{lX<x\le rX:J_{n+h}(x)<k+i\}}{(r-l)X}
       =B_{n,k}(X)+o(1).                                      \tag{1}
$$
On the same range the signed reciprocal sum satisfies
$$
 \begin{aligned}
 S(n,k,X)&=\sum_{\substack{X<x\le2^n\\J_n(x)=k}}
                         \frac{e(T^n x)}x,\\
 \frac{S(n,k,X)}{2c}
     &=\Phi\left(\frac{2k-n}{\sqrt n}\right)-B_{n,k}(X)+o(1).
 \end{aligned}                                                 \tag{2}
$$

Take $n$ even, $k=n/2$, and $X=D3^{-v\sqrt n/2}$. For fixed $v\ge0$,
$$
 \lim_{n\to\infty}\frac{S(n,n/2,X)}c
   =F(v)=d_E+\sum_C d_C\operatorname{erf}
                         \left(\frac{\beta_C v}{\sqrt2}\right),
 \qquad \operatorname{erf}(z)=2\Phi(\sqrt2 z)-1 .               \tag{3}
$$
We have $F(0)=d_E$ and $\lim_{v\to\infty}F(v)=1-d_1$.
The latter value is also the limit of $S/c$ along every sequence
with $v\to\infty$ and $X\to\infty$.

### Recovering the slopes

Let $\mu=d_E\delta_0+\sum_C d_C\delta_{a_C}$ on $[0,1]$, where
$\delta_s$ is unit mass at $s$. Let $R$ have density $r e^{-r^2/2}$
for $r>0$, and independently let $W_j$ sum $j$ independent
mean-one exponential variables. The moments of $\mu$ satisfy
$$
 m_0=1,\qquad
 m_j=\int x^j\,d\mu(x)=1-\mathbb E F(2\lambda W_j/R)
                       \qquad(j=1,2,\ldots).                    \tag{4}
$$
For independent $A,B$ of law $\mu$ put
$$
 \begin{aligned}
 H_j&=\sum_{i=0}^{2j}(-1)^i\binom{2j}i m_i m_{2j-i},\\
 L_h&=\sum_{j=1}^h(-1)^{j+1}\binom hj H_j,\qquad
 w_h=(-1)^{h+1}\binom{1/4}h .
 \end{aligned}
$$
Then
$$
 \mathbb E\sqrt{|A-B|}=\sum_{h=1}^\infty w_h L_h,\qquad
 0\le\sum_{h>K}w_h L_h\le(K+1)^{-1/4}\qquad(K\ge1).            \tag{5}
$$
All terms are nonnegative. The pair average counts both orders
and includes the mass $d_E$ at zero in each draw.

## What it says

At the cutoff $D=(4/3)^{n/2}$ only escape contributes to (3).
At every fixed $v>0$ each additional cycle contributes strictly
positively. Thus $F(v)=0$ at any such $v$ is equivalent to every
positive integer reaching one. The same equivalence holds for
$L_1=0$, since $L_1$ is twice the variance and $d_1>0$.

The moments determine $\mu$ by polynomial approximation on $[0,1]$.
In particular (4) recovers the total basin density at each odd
fraction. The random argument is applied to the limiting profile.

## What it does not give

The proof gives no upper bound forcing (3) to vanish at any
positive $v$. It cannot separate cycles of the same odd fraction.
The tail in (5) uses exact limiting moments. It gives no error
estimate for substituting a finite row.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13790_critical_odd_count/_index|L13790]]
gives the critical lower tail and a count process on bounded
windows of normalized time. Its $a_C$ is $A_C$ here.
[[theory/models_computation/tao_power_rate/L14440_boundary_regularity_of_critical_odd_counts/_index|L14440]]
studies boundary regularity of that lower tail.
[[theory/models_computation/tao_power_rate/L13783_one_more_parity_bit/_index|L13783]]
uses the next sign on odd starts and
[[theory/g2_divergence/L14039_signed_sources_and_odd_count_jumps/_index|L14039]]
on the full interval at two slopes.
[[theory/models_computation/tao_power_rate/L14363_splitting_the_signed_balanced_row/_index|L14363]]
splits a sign from the last two bits *inside* the count at $D$.
Here the sign comes from the next bit, and (2) keeps the lower
cutoff anywhere from a diverging value through $D$.

The slope measure also occurs in
`paper/parts/p01_one_random_start/critical_time.tex` at
`critical_time_law` and in
`paper/parts/p01_one_random_start/component_spectrum.tex` at
`critical_law_and_spectrum`. Those statements use binary lengths
after odd returns. Equations (3) and (4) obtain this measure from
a single count at each even date.

**The search behind "new".** On 2026-12-26 the ledger, theory,
research, library, and pending claims were searched for critical
odd counts, signed and balanced rows, next parity, moving lower
cutoffs, slope moments, $J_n=k$, $2^n3^{-k}$, and $(4/3)^{n/2}$.
This comparison is internal to the corpus. No outside literature
search was made.

## Standing

Proved at tier 0, recorded by Plasma AI. The statement and
argument come from an Astra writer's working notes on moving
lower cutoffs.
A separate reader (Astra), independent of the writer and the
card's author, read the source arguments for (1) through (5),
including the escape case at equality and the moment transform.
The card's author (Astra) read the full arguments and derived
the two uniform estimates and both transforms, using the
full-interval identity below at the upper endpoint.
Only the indicated earlier inputs are used without derivation.
No independent verification record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (a) and (b)]]
give the density partition and positivity.
[[theory/models_computation/tao_power_rate/L13790_critical_odd_count/_index|L13790]]
supplies the stopped coupling in its proof, Sections 1 and 2.
[[theory/g2_divergence/L14039_signed_sources_and_odd_count_jumps/_index|L14039]]
supplies its proof's full signed sum (1), the tail bound (3)
for functions of the count, and the multiplier estimate (5)
on escape. All three inputs are used at tier 0.

## How to verify

In the [[theory/models_computation/tao_power_rate/L15526_moving_cutoff_for_the_next_parity/_proof|proof]]
check the order of the limits at the stop, the sign of the
lower boundary, and the different square roots in (2).
The [[theory/models_computation/tao_power_rate/L15526_moving_cutoff_for_the_next_parity/evidence/_index|finite checks]]
test the split at integer cutoffs, the change of slopes,
and the moment reconstruction.

## Roadmap

A nonpositive lower limit of the signed sum in (3) at a
single fixed $v>0$ would suffice for convergence. At $v=0$
the same bound would exclude escape alone.
