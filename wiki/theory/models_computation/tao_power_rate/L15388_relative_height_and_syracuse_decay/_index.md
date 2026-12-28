---
name: theory/models_computation/tao_power_rate/L15388_relative_height_and_syracuse_decay
desc: |
  Three varying bases can give the required local gain at
  only O(K^3 ln K) geometric scales above one. The resulting
  joint digit error for the geometric Syracuse walk is at most
  exp(-c (ln n)^(7/3)/(ln ln n)^(1/3)). The argument gives
  neither exponential decay in n nor a bound on individual
  integer orbits.
tags: []
sources: []
id: L15388
statement: |
  A. Let eta>0, K>=2 integral. A real T>=1 is admissible if
  some x in Z^d, 1<=d<=K, satisfies log_2 ||u||_infty >= eta T/K
  for all nonzero u in Z^d with u.x=0, and the following data exist.
  At each v in {2,3,infinity} take a basis of forms with entries
  in {-1,0,1} and weights w(v,L) in [-30,30] with
  log_2 |L(x)|_v <= -T w(v,L) and sum_(v,L) w(v,L) >= 1/8.
  Use |p|_p=1/p, ordinary modulus at infinity, log_2 0=-infinity.
  All data may vary with T. There are absolute C_1,C_2>0
  such that for K>=K_eta any increasing finite list of admissible
  scales with successive ratios >=exp(C_1 K ln K) has fewer than
  2^38 K^2 entries. For every positive integer n at most
  C_2 K^3 ln K integers j>=0 give admissible n 20^(-j)>=1.
  B. Let g_i be independent with Pr(g_i=g)=2^(-g) for integers
  g>=1, L_i=sum_(j=1)^i g_j, Y_n=sum_(i=1)^n 3^(i-1) 2^(-L_i),
  e_n(x)=exp(2 pi i [x]_(3^n)/3^n) using modular inverses.
  For integers 0<=t<n, r=n-t, let F_r give the totals of
  disjoint consecutive pairs among the first r gaps and the
  last gap if r is odd. Count integers j>=0 with
  n 20^(-j)>=max(sqrt n,400(t+1)) by H. For absolute c,C>0, K_0>=2,
  and integer K>=K_0 with H>=CK^3 ln K, every integer a
  prime to 3 satisfies sum_l abs E[1_(L_r=l) e_n(aY_r)]
  <= E abs E(e_n(aY_r) given F_r) <= exp(-c K H ln n).
  C. Put Phi(n)=(ln n)^(7/3)/(ln ln n)^(1/3).
  On Z/3^n with uniform probability norms and lifts by reduction,
  let rho_(n,l)(x)=3^n Pr(L_n=l,Y_n=x mod 3^n), rho_n=sum_l rho_(n,l).
  Let h_(n,l) be rho_(n,l) minus its average over the three lifts
  of each parent mod 3^(n-1). The infinite sum has Haar density
  rho on Z_3. For each fixed 1<=p<2, for all large n,
  sum_l ||h_(n,l)||_p + ||rho_n-rho||_p <= exp(-c_p Phi(n)),
  c_p>0, with rho_n lifted to Z_3 for the second norm.
  For fixed 0<delta<1, integers 1<=q<=n and 0<=u<=n^(1-delta),
  replacing digits q+1 through n+u of Y_n mod 3^(n+u) by
  independent uniform trits, retaining L_n and Y_n mod 3^q,
  costs <=exp(-c_delta Phi(q)) in summed absolute mass
  for all large q, c_delta>0.
  [map: three-place linear forms and geometric Syracuse offset]
status: proved
tier: 0
depends_on: [L15365, L15366]
created: 2026-12-26T10:36:39Z
updated: 2026-12-26T10:36:39Z
---

# theory/models_computation/tao_power_rate/L15388_relative_height_and_syracuse_decay

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15388_relative_height_and_syracuse_decay/_proof|_proof]]: A weighted count in local rings measures the multiplicities
of successive cuts. A degree bound on coordinate power maps
makes the costs of these cuts telescope, giving the sparse
scale count needed for the joint digit estimate.

[[theory/models_computation/tao_power_rate/L15388_relative_height_and_syracuse_decay/evidence/_index|evidence/]]: Check branch multiplicities, weighted truncations on a cusp,
Chow polynomials on power covers and rounding of scales.

***

**Counting only the dimensions lost at each cut improves
the joint digit estimate for the geometric Syracuse walk.**

## Statement

**A. Scales.** Fix $\eta>0$ and an integer $K\ge2$. Call a
real $T\ge1$ admissible if there are an integer $1\le d\le K$
and $x\in\mathbb Z^d$ with
$$
 \log_2\|u\|_\infty\ge\eta T/K
      \qquad (0\ne u\in\mathbb Z^d,\ u\cdot x=0)
$$
and the following data. At each $v\in\{2,3,\infty\}$ use
a basis of linear forms on $\mathbb Q^d$ with coefficients
in $\{-1,0,1\}$ and weights $w(v,L)\in[-30,30]$. Require
$$
 \log_2 |L(x)|_v\le -T w(v,L),\qquad
                   \sum_{v,L} w(v,L)\ge1/8 ,
$$
where $|p|_p=1/p$, the infinite place has ordinary modulus,
and $\log_2 0=-\infty$. The bases, weights, point, and
dimension may all vary with $T$.

There are absolute $C_1,C_2>0$ such that for each $\eta>0$
the following hold for all integers $K\ge K_\eta$.

* Every increasing finite list of admissible scales with
  successive ratios at least $\exp(C_1K\ln K)$ has fewer
  than $2^{38}K^2$ entries. The ratios may be real.
* For each integer $n\ge1$ there are at most $C_2 K^3\ln K$
  integers $j\ge0$ with $n20^{-j}\ge1$ admissible.

**B. Prefix phases.** Let $g_i$ be independent with
$\Pr(g_i=g)=2^{-g}$ on positive integers $g$. Put
$$
 L_i=\sum_{j=1}^i g_j,\qquad
 Y_n=\sum_{i=1}^n3^{i-1}2^{-L_i},\qquad
 e_n(x)=\exp(2\pi i[x]_{3^n}/3^n),
$$
where residues of dyadic rationals use modular inverses.
For integers $0\le t<n$ put $r=n-t$ and
$$
 \begin{aligned}
 B_{n,r}(a)&=\sum_l\left|\mathbb E[1_{L_r=l}e_n(aY_r)]\right|,\\
 H&=\#\{j\in\mathbb Z_{\ge0}:
             n20^{-j}\ge\max(\sqrt n,400(t+1))\}.
 \end{aligned}
$$
Let $\mathcal F_r$ specify the totals of successive pairs
$(g_1,g_2),(g_3,g_4),\ldots$ among the first $r$ gaps
and the remaining singleton if $r$ is odd. There are
absolute $c,C>0$ and $K_0\ge2$ such that for all integers
$K\ge K_0$ with $H\ge CK^3\ln K$ and every integer
$a$ prime to three,
$$
 B_{n,r}(a)\le
 \mathbb E\left|\mathbb E(e_n(aY_r)\mid\mathcal F_r)\right|
                     \le\exp(-cKH\ln n).
$$

**C. Joint digits.** Use uniform probability norms on
residues modulo $3^n$ and lift functions by reduction.
Write
$$
 \rho_{n,l}(x)=3^n\Pr(L_n=l,\ Y_n\equiv x\bmod 3^n),
 \qquad \rho_n=\sum_l\rho_{n,l}.
$$
Let $h_{n,l}$ be $\rho_{n,l}$ minus its average over the
three lifts of the same parent modulo $3^{n-1}$.
The infinite sum $Y_\infty$ has density $\rho$ for Haar
probability on $\mathbb Z_3$. For each fixed $1\le p<2$
there is $c_p>0$ such that for all sufficiently large $n$,
$$
 \sum_l\|h_{n,l}\|_p+\|\rho_n-\rho\|_p\le\exp(-c_p\Phi(n)),
 \qquad \Phi(n)=\frac{(\ln n)^{7/3}}{(\ln\ln n)^{1/3}} .
$$
The second norm uses the lift of $\rho_n$ to $\mathbb Z_3$.

For fixed $0<\delta<1$, integers $1\le q\le n$, and
$0\le u\le n^{1-\delta}$ integral, keep $L_n$ and
$Y_n\bmod 3^q$. Replace digits $q+1$ through $n+u$ of
$Y_n\bmod 3^{n+u}$ by independent uniform trits independent
of the retained data. The summed absolute difference of
the joint masses is at most $\exp(-c_\delta\Phi(q))$ for
all sufficiently large $q$, with $c_\delta>0$.

## What it says

Part A counts scales from one upwards. The same count
therefore applies when the largest scale is too small for
a separate initial height test. In part B only the number
of windows available for cancellation limits $K$. At full
depth one may take $K$ a small constant times
$(\ln n/\ln\ln n)^{1/3}$.

Part B allows a complex weight of modulus at most one
depending on the entire list of pair totals. Part C
keeps the exact total and controls the sum over all its
values, without a factor of one half in the first norm.

## What it does not give

The count locates no last admissible scale. The lower
cutoff matters for the count, as the proof shows using
$x=(1,2)$. The walk estimate does not imply exponential
decay in $n$. For the rare total $L_n=n$ the conditional
law is a point mass. No conclusion about the fate of an
individual integer orbit follows.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L15365_simultaneous_sparse_scales/_index|L15365 (7) and (8)]]
require an initial logarithmic size of order $K^4\ln K$,
with rational ratios in (7) and a square root cutoff in
(8). Here a relative degree and height estimate applies
inside the preceding variety. Degree ratios telescope,
so the cost over the entire chain has logarithm
$O(K^3\ln K)$. Increasing the separation constant lets
the first quarter of a putative list cover that cost.

[[theory/models_computation/tao_power_rate/L15366_joint_syracuse_decay/_index|L15366 A]]
uses $(\ln n)^{9/4}/(\ln\ln n)^{1/4}$ in the exponent.
The improvement in C comes from the larger choice of $K$.
The crossing, selection, and transfer arguments are the
same. The finite level calculation there is separate.

**The search behind "new".** On 2026-12-26 the local
comparison covered the ledger, nearby theory and research
on sparse scales, weighted multiplicities, Chow forms,
and joint Syracuse decay, and the proofs of L15365 and
L15366. No separate literature search was made.

## Standing

Proved at tier 0, recorded by Plasma AI. The card author
derived the relative estimate, its application to the scale
count, and the change of parameters in the walk argument.
Separate Astra readers examined the determinant, the local
counts at singular points, the coordinate power map, the
chain of components, and the transfer to the joint law.
These are mathematical checks. No formal proof or
independent verification record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L15365_simultaneous_sparse_scales/_index|L15365 supplies the local hypotheses and the proof of the coordinate and matching estimates]]
used in A.
[[theory/models_computation/tao_power_rate/L15366_joint_syracuse_decay/_index|L15366 supplies the walk definitions, the sparse window construction, and the transfer from prefix phases to digits]]
used in B and C. The relative elimination argument is
given here.

## How to verify

Read [[theory/models_computation/tao_power_rate/L15388_relative_height_and_syracuse_decay/_proof|the proof of the relative bound and the two applications]].
In particular, compare the two counts of the same paths
of cuts in (7) and (8), then check the height recurrence
in (10). The [[theory/models_computation/tao_power_rate/L15388_relative_height_and_syracuse_decay/evidence/_index|finite checks]]
cover the branch multiplicities, the weighted count on
a cusp, the Chow polynomials of plane curves, and rounding
the scales. They give no asymptotic estimate. From the
repository root run

```sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L15388_relative_height_and_syracuse_decay/evidence/main.py
```

## Roadmap

The scale and decay claims above are proved.
[[theory/models_computation/tao_power_rate/L1178_fixed_height_fourier_window/_index|L1178's uniform exponential bound for compositions in a fixed window]]
would suffice for exponential mixing with linear twists.
The logarithmic exponent here falls short of that bound.
