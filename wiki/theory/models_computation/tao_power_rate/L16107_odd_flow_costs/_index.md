---
name: theory/models_computation/tao_power_rate/L16107_odd_flow_costs
desc: |
  Exact growth tests for odd inverse flows with a running
  budget. The quadratic cost through depth n needs an extra
  iterated logarithm when a cut may adapt to the ray. This
  does not determine the total visitor mass.
tags: []
sources: []
id: L16107
statement: |
  On the positive odd tree of first visits to 1 under Ux the
  odd part of 3x+1, omit the loop. Let D_j be depth j,
  Kf(y)=sum_(Ux=y,x>1) (y/x) f(x), F(y)=ln(4/3)/2 times
  the natural density of positive shortcut starts visiting y,
  H(y)=yF(y), nu the ray measure with cylinder masses F,
  M=F(1). A certificate consists of finite real h,g with
  finite sums, h>=0, Kh>=h, h+Kg<=1+g, g>=0 on units modulo
  three and g>=-b elsewhere for fixed b in [0,1]. Write
  f_0=h, f_1=max(g,0), L_n=ln(2+n), alpha=(2+b)/3.
  The supremum of h(1) is alpha M. Each restriction below
  preserves it exactly under the stated test, failing which
  every restricted certificate has h(1)=0. The same holds
  requiring Kh=h and for any finite combination of restrictions
  with all their tests. Bounds use arbitrary finite implied
  constants. (i) For r=0,1 and a positive nondecreasing B
  on the positive integers, f_r(y)<<B(n) with n the positive
  depth or bit length of y passes iff sum_(n>=1) L_n^r/B(n)
  converges. (ii) For finite increasing convex Phi,Psi on
  [0,infinity) vanishing at zero, uniformly bounded sums of
  (Phi(h)+Psi(abs(g)))/y on D_j pass iff the integral on
  [2,infinity) of (Phi(t)+Psi(t ln t))/t^3 converges.
  (iii) For r=0,1, p>=1, C_(p,r)(n) the supremum of sums
  f_r(y)^p/y over antichains of unit sites through depth n,
  C_(p,r)(n)<<B(n) passes iff B(n)>>n^(p-1)L_n^(pr) for
  p<2, iff sum_(m=2^k,k>=1) exp(-c B(m)/(m L_m^(2r)))
  converges for some c>0 for p=2, and iff sum_(n>=1)
  (n L_n^(pr)/B(n))^(1/(p-2)) converges for p>2.
  Also let R,K_0,m_3 be the stationary density, tail constant
  and ternary Haar probability of L16106. Along nu rays Y_j,
  Z=lim h(Y_j)/H(Y_j) exists almost surely in [0,1]. For
  bounded continuous p, sum_(D_j) p(h(y))/y tends to the
  integral of p(Z R) against nu times m_3. For N_j(f,t)
  the sum of 1/y on D_j where f>t, t^2 times either the
  liminf or limsup in j of N_j(h,t) tends as t tends to
  infinity to K_0 times the nu integral of Z^2, of infimum
  K_0 s^2/M at h(1)=s in (0,alpha M). At positive rate,
  liminf_j N_j(f_r,t)>>t^(-2)(ln t)^(2r) for large t, and
  for every epsilon>0 there exists a certificate with Kh=h,
  h(1)>alpha M-epsilon, and both reverse bounds uniformly
  in j, with constants allowed to depend on the certificate. [map: shortcut T and odd return U]
status: proved
tier: 0
depends_on: [L14315, L16023, L16106]
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16107_odd_flow_costs

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16107_odd_flow_costs/_proof|_proof]]: Test high visitor weights on a short part of one odd level.
Predict an inverse run from its first large weight to pay for
many thresholds at one stopping time. Construct bounded costs
by restricting the ray law and paying future deficits.

[[theory/models_computation/tao_power_rate/L16107_odd_flow_costs/evidence/_index|evidence/]]: Check that path deficits pay for finite subtree choices,
and that prediction gives actual cuts within the optimal
quadratic stopping cost, including when the path deviates.

***

**The cost on a cut through depth $n$ can be much larger
than the cost on any single level. At the quadratic exponent,
the sharp growth test contains an iterated logarithm.**

## Statement

Use $T(2x)=x$, $T(2x+1)=3x+2$ on positive integers and
$Ux$ the odd part of $3x+1$ on odd sites. Take the tree of
odd first visits to one without its loop. Let $D_j$ be
depth $j$. A unit means $3\nmid y$. Write
$$
 Kf(y)=\sum_{Ux=y,\ x>1}(y/x)f(x),\qquad
 F(y)=\tfrac12\ln(4/3)\operatorname{dens}\{x\ge1:\exists i\ge0,\
 T^i x=y\},\quad H(y)=yF(y).
$$
Here density is natural. Use the ray measure $\nu$ of
cylinder masses $F(y)$, with total $M=F(1)$, and let $Y_j$
be the site at depth $j$.

Fix $0\le b\le1$. A certificate is a pair of finite real
functions on this tree with finite indicated sums and
$$
 h\ge0,\quad Kh\ge h,\quad h+Kg\le1+g,\qquad
 g\ge0\ \text{on units},\qquad g\ge-b\ \text{on leaves}.
$$
Put $f_0=h$, $f_1=g^+$, $\alpha=(2+b)/3$, $L_n=\ln(2+n)$.
The supremum of $h(1)$ is $\alpha M$. The following restrictions
preserve that supremum exactly when their tests hold. Otherwise
they force $h(1)=0$. This also holds for any finite combination,
requiring every test, and with $Kh=h$. Implied constants
may depend on the certificate. In each test $r=0$ or $1$
and $B$ is positive nondecreasing on the positive integers.

### Pointwise bounds

Require $f_r(y)\ll B(n)$ where $n$ is either positive depth
(omit the root) or bit length of $y$. The test is
$$
                  \sum_{n\ge1} L_n^r/B(n)<\infty .
$$

### Individual levels

For finite increasing convex $\Phi,\Psi$ on $[0,\infty)$
vanishing at zero, require
$$
        \sup_j\sum_{y\in D_j}\frac{\Phi(h(y))+\Psi(|g(y)|)}y
                   <\infty .
$$
The test is
$$
              \int_2^\infty\frac{\Phi(t)+\Psi(t\ln t)}{t^3}
                        \,dt<\infty .
$$

### Adaptive cuts

For $p\ge1$ require $C_{p,r}(n)\ll B(n)$, where
$$
 C_{p,r}(n)=\sup_{\mathcal D}\sum_{y\in\mathcal D} f_r(y)^p/y
$$
over antichains of units through depth $n$. One can equivalently
use cuts of all unit rays through that depth. The tests are
$$
 \begin{array}{ll}
 1\le p<2 & B(n)\gg n^{p-1} L_n^{pr},\\
 p=2 &\displaystyle\sum_{m=2^k,\ k\ge1}
          \exp\big(-cB(m)/(mL_m^{2r})\big)<\infty
                       \quad\text{for some } c>0,\\
 p>2 &\displaystyle\sum_{n\ge1}
         (n L_n^{pr}/B(n))^{1/(p-2)}<\infty .
 \end{array}
$$

### Limiting level law

Let $R,K_0,m_3$ be the stationary density, its tail constant,
and Haar probability of [[theory/models_computation/tao_power_rate/L16106_clipped_odd_flow/_index|L16106]].
Almost surely $Z=\lim_j h(Y_j)/H(Y_j)$ exists in $[0,1]$.
For bounded continuous $p$ on $[0,\infty)$,
$$
          \sum_{y\in D_j}p(h(y))/y
           \longrightarrow\iint p(ZR)\,d\nu\,dm_3 .
$$
Write $N_j(f,t)=\sum_{y\in D_j,\ f(y)>t}1/y$. Then
$$
 \lim_{t\to\infty}t^2\liminf_j N_j(h,t)
 =\lim_{t\to\infty}t^2\limsup_j N_j(h,t)
 =K_0\int Z^2\,d\nu .
$$
Its infimum for fixed $h(1)=s\in(0,\alpha M)$ is $K_0s^2/M$.
Every positive rate forces
$\liminf_j N_j(f_r,t)\gg t^{-2}(\ln t)^{2r}$ for large $t$.
For every $\epsilon>0$ there exists a certificate with
$Kh=h$ and $h(1)>\alpha M-\epsilon$ satisfying both upper
bounds $\sup_j N_j(f_r,t)\ll t^{-2}(\ln t)^{2r}$ for $t\ge2$.
The constants may depend on the certificate.

## What it says

At $p=2$ the budget $n L_n^{2r}\ln\ln(16+n)$ suffices.
Any nondecreasing budget of smaller order fails. Stopping
at a single threshold loses the logarithmic range of peaks.
When a visitor weight is high, the child with greatest mass
predicts enough of the subsequent run to recover that range.

## What it does not give

The estimates do not compute $M$ or show attainment at the
endpoint. The stopping rules use the actual vertex functions.
There is no assertion that these are computable from a finite
search. Dropping the budget inequality removes a key bound
on $h$.

## What was on file and what is new

L16023 determines the value for a wider class of rewards.
L16106 treats maximum flow with a fixed site capacity.
Here the two functions in the running budget have different
pointwise, level, and stopping costs. The comparison concerns
these records and makes no claim of external priority.

## Standing

Proved at tier 0. The GPT-6 card author read the working
argument on sharp odd flow bounds, derived the construction
and the stopping tests here, and used a fixed-depth reciprocal
sample for the lower bounds. The source of the stopping
rule is the working argument. The card author took the
following inputs from their statements and proof passages.
No independent verification record is filed.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14315_ancestry_of_heavily_visited_integers/_index|L14315, proof Sections 3–4]] supplies the positive
trit approximations and their exceptional-set bounds.
[[theory/models_computation/tao_power_rate/L16023_adaptive_rewards_on_odd_inverse_paths/_index|L16023 (3) and proof Section 1]] supplies the
unrestricted supremum and the comparison of moving rows.
[[theory/models_computation/tao_power_rate/L16106_clipped_odd_flow/_index|L16106 and proof Sections 1, 2, and 4]] supplies
the ray normalization, level and height comparisons, trit
mixing, stationary tail, and the moment controlling disagreement
of two incoming paths. All three inputs are tier 0.

## How to verify

In the [proof](_proof.md) check the joint class comparison,
the difference between the reciprocal and visitor weights,
the summable drops of the submartingale, and the stopping
rule fixed at the first trigger. The
[[theory/models_computation/tao_power_rate/L16107_odd_flow_costs/evidence/_index|finite checks]] compare charged
subtrees, predictions, and optimal cut values.

## Roadmap

The tests characterize the stated bounds with a running
budget. Removing the budget raises a separate question
about flows singular with respect to the visitor law.
