---
name: theory/models_computation/tao_power_rate/L15469_harmonic_sums_in_one_octave
desc: |
  The exponential rate in one octave comes from a strict arrival
  and the path after a minimum. A relative formula for shrinking
  tilts tests convergence to one with or without a specified
  power of the logarithm for the entrance time.
tags: []
sources: []
id: L15469
statement: |
  Use positive T(2v)=v,T(2v+1)=3v+2, D_n twice the odd count
  minus n, theta=log_2 3, delta=1-theta/2, beta_0=2/theta-1,
  L=(ln 3)/2. Let G,B sum exp(zD_n(x))/x on [2^A,2^(A+1)),
  A=an, 0<a<=1, over all starts or the largest subtotal with
  one endpoint T^n x. Write P_i=limsup n^(-1)ln i. Put
  p(u)=exp(u)/(2cosh u), I(p)=ln2+p ln p+(1-p)ln(1-p),
  f(s)=delta s ln2+lncosh(z-Ls), b(s)=1-theta p(z-Ls),
  s_beta the local increasing root of f(s)=beta z.
  Put F_B(s)=min_(s<=w<=1)(f(w)-aw ln2), F_G(s)=max(F_B(s),
  sup_((1-a)/theta<=p<=1)(z(2p-1)-I(p))). For z<=0 the limits
  equal F_i(s_0), s_0 in [z/L,0]. For any beta in [0,1] with
  D_t(v)<=beta t+O(ln(2v)) uniformly, let beta_* be the
  infimum over such beta. Then F_i(s_beta_*)<=P_i<=F_i(s_beta)
  for all sufficiently small z>0 independently of a.
  Let V contain the positive v with 2^(j/16)T^j v>=v for all j.
  Write psi_i(s)=limsup t^(-1)ln sum v^(s-1)exp(zD_t(v))
  over V prime to three, using the same endpoint rule at t.
  For small z>0 and C_0 z<=a<=1 with absolute C_0, P_i=F_i(s)
  at the unique local crossing f(s)=psi_i(s). On 1<=x<=2^n
  the upper rates are max(lncosh z,psi_i(0)) for small z>0
  and the limits are lncosh z for z<=0.
  For 0<alpha'<alpha<1/2, |z|=O(n^(-alpha)),
  |A-delta n|=O(n^(1-alpha)), M=floor(n^(1-alpha')), G/ln2
  is asymptotic to (cosh z)^n Pr(Bin(n,p(z))>=(n-A)/theta)
  plus beta_0 sum_(v<=2^M) pi_v sum_(0<=t<=M)
  exp(-gI(q)+z(g(2q-1)+D_t(v)))/sqrt(2 pi g),
  g=n-t, q=(g-A+log_2 v)/(theta g), pi_v the limiting law
  of the earliest global tilted minimum in L14130.
  For a=b(0) put R=G/((ln2)(cosh z)^n). Given 0<r<1 let
  b_r be the infimum of b in [0,1] with D_t(v)<=bt+
  O(ln(2v)^(1/r)) uniformly. At z=s n^(-(1-r)/(2-r)),
  s>0 fixed, limsup ln R/(nz^2)>=b_r^2/(2beta_0^2), tending
  to equality as s decreases to zero. A zero rate for some
  s is equivalent to reaching one in O(ln(2x)^(1/r)) steps
  uniformly. At z=lambda/sqrt n for any fixed lambda>0,
  liminf R=1 iff every start reaches one. As lambda tends to
  infinity, ln(limsup R)/lambda^2 tends to B_*^2/(2beta_0^2)
  for B_*=sup_v limsup_t D_t(v)/t. [map: shortcut T]
status: proved
tier: 0
depends_on: [L13897, L14130, L14147, L15430, L15467]
created: 2026-12-26T08:29:50Z
updated: 2026-12-26T08:29:50Z
---

# theory/models_computation/tao_power_rate/L15469_harmonic_sums_in_one_octave

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15469_harmonic_sums_in_one_octave/_proof|_proof]]: Cut at the first tilted minimum and keep the subsequent path
unchanged. Compare fixed exponential rates by varying the weight
of the starting height. Recover a lower bound at one octave by
prepending arrivals of a prescribed count.

[[theory/models_computation/tao_power_rate/L15469_harmonic_sums_in_one_octave/entrance|entrance]]: Centering at the biased count gives one test for each power of
the logarithm in a uniform time bound. At the normal scale it
gives a test for convergence with unrestricted entrance times.

[[theory/models_computation/tao_power_rate/L15469_harmonic_sums_in_one_octave/evidence/_index|evidence/]]: Compare each endpoint weight from forward paths and reverse
strict arrivals. Check the finite walk decomposition and the
product period for the two tests at the minimum.

[[theory/models_computation/tao_power_rate/L15469_harmonic_sums_in_one_octave/moving_bias|moving_bias]]: A relative estimate for a moving tilt from the strict offset
measure and the actual continuation at a fixed set of integers.
The error is relative to the entire sum.

***

**A harmonic sum over one octave detects long entrance
times. The same sum with a smaller tilt detects any miss,
regardless of entrance times on the other paths.**

## Statement

Use $T(2v)=v$, $T(2v+1)=3v+2$ on positive integers.
Let $J_n(x)$ count the odd inputs at dates $0,\ldots,n-1$,
including repeats. Put $D_n=2J_n-n$. For $0<a\le1$,
$A=an$, use the **entire** octave $I_A=[2^A,2^{A+1})$,
including at $a=1$. Set
$$
 G_{n,a}(z)=\sum_{x\in I_A}\frac{e^{zD_n(x)}}x,\qquad
 B_{n,a}(z)=\max_{y\ge1}\sum_{\substack{x\in I_A\\T^nx=y}}
                                    \frac{e^{zD_n(x)}}x .
$$
Throughout, sums and maxima over starts and sites use
positive integers. For $i=B,G$ write
$P_i(a,z)=\limsup_{n\to\infty}n^{-1}\ln i_{n,a}(z)$.
Put
$$
 \begin{gathered}
 \theta=\log_2 3,\qquad \delta=1-\theta/2,\qquad
 \beta_0=2/\theta-1,\qquad L=(\ln3)/2,\\
 p(u)=e^u/(2\cosh u),\qquad
 I(p)=\ln2+p\ln p+(1-p)\ln(1-p),\\
 f_z(s)=\delta s\ln2+\ln\cosh(z-Ls),\qquad
 b_z(s)=f'_z(s)/\ln2=1-\theta p(z-Ls).
 \end{gathered}
$$
Use $0\ln0=0$. For $0\le\beta\le1$ and small $|z|$ let
$s_\beta=s_\beta(z)$ be the unique root near zero of
$f_z(s_\beta)=\beta z$. At every $z\le0$ use $s_0$
in $[z/L,0]$. Let $\beta_*$ be the infimum of
$\beta\in[0,1]$ for which some $K$ gives
$$
                D_t(v)\le\beta t+K\ln(2v)\quad(t\ge0,\ v\ge1).
 \tag{1}
$$
Thus $\beta_*=1-2c_*$ with $c_*$ as in
[[theory/g2_divergence/L15467_harmonic_sums_and_even_departures/_index|L15467]].

### Fixed tilts

Define
$$
 \begin{aligned}
 F_B(a,z;s)&=\min_{s\le w\le1}(f_z(w)-aw\ln2),\\
 F_G(a,z;s)&=\max\left\{F_B(a,z;s),
  \sup_{(1-a)/\theta\le p\le1}\big(z(2p-1)-I(p)\big)\right\}.
 \end{aligned}
$$
For every $z\le0$ both time limits exist and equal
$F_i(a,z;s_0)$. For every $\beta$ satisfying (1) and
all sufficiently small $z>0$, independently of $a$,
$$
 F_i(a,z;s_{\beta_*})\le P_i(a,z)\le F_i(a,z;s_\beta).
 \tag{2}
$$
This gives equality if (1) holds at $\beta_*$. Without
any assumption the two bounds with $\beta=1$ agree for
$B$ at $a\ge b_z(s_1)$, and
$P_G(a,z)=\ln\cosh z$ for
$a\ge(z-\ln\cosh z)/(s_1\ln2)$.

Writing $u_+=\max(u,0)$, we have
$$
 \begin{aligned}
 \partial_{z+}P_G(a,0)&=\beta_*(1-a/\delta)_+,\\
 \partial_{z+}P_B(a,0)&=\beta_*(1-a/\delta)
                                      &&(0<a\le\delta),\\
 \lim_{z\downarrow0}P_B(\delta,z)/z^2
                     &=\tfrac12(\beta_*/\beta_0-1)_+^2,\\
 \lim_{z\downarrow0}P_G(\delta,z)/z^2
                     &=\tfrac12\max\{1,(1-\beta_*/\beta_0)^2\}.
 \end{aligned}
$$

Here is an exact formula keeping one function of the
actual trajectories. Put
$$
 \mathcal V=\{v:2^{j/16}T^jv\ge v\text{ for all }j\ge0\},
 \qquad
 W_{G,t}(z,s)=\sum_{\substack{v\in\mathcal V\\3\nmid v}}
                         v^{s-1}e^{zD_t(v)} .
$$
For $W_{B,t}$ take the largest subtotal with one
$T^tv$. Let $\psi_i(z,s)=\limsup_t t^{-1}\ln W_{i,t}(z,s)$.
For all sufficiently small $z>0$ there is a unique
solution near zero to
$f_z(\zeta_i)=\psi_i(z,\zeta_i)$. For some absolute $C_0$,
$$
 P_i(a,z)=F_i(a,z;\zeta_i)\qquad(C_0z\le a\le1).
$$
Moreover $\beta_*\le f_z(\zeta_i)/z\le1$ and this ratio
tends to $\beta_*$ as $z\downarrow0$.

For the sums $i_n$ of L15467 on $1\le x\le2^n$, the
upper rates at small positive $z$ are
$\max(\ln\cosh z,\psi_i(z,0))$. At every $z\le0$ the
limits exist and equal $\ln\cosh z$.

At every $z>0$ the lower rate for $B_n$ is strictly
positive, so the boundedness test of L15467 at $c=1/2$
would fail even for a single maximizing endpoint.

Each cycle $C$ has centered odd fraction
$\beta_C=2\#\{\text{odd sites in }C\}/|C|-1$. It gives
$F_i(a,z;s_{\beta_C})$ as a lower bound even on the
**lower** time limit for small positive $z$. If there is
an escaping orbit, the same holds with $\beta_0$.
In particular escape forces the endpoint rate at
$a=\delta-\theta z/2$ to be at least $z^2$ in the
lower limit.

### Relative estimates for moving tilts

Write $\pi_v$ for the limiting probability from
[[theory/models_computation/tao_power_rate/L14130_first_hits_and_masses_of_tilted_minima/_index|L14130]]
that the site at the earliest minimum of $2^{j/16}T^jx$
over all $j\ge0$ is $v$, for uniform positive $x$ through
a growing cutoff. It has support on $\mathcal V$ prime
to three and gives the natural density of every invariant
set. In particular let $d_C$ be the density of the basin
of $C$ and $d_E$ the density of escape to infinity.

Fix $0<\alpha'<\alpha<1/2$ and $C'>0$. Uniformly for
$|z|\le C'n^{-\alpha}$, $|A-\delta n|\le C'n^{1-\alpha}$,
put
$$
 M=\lfloor n^{1-\alpha'}\rfloor,\quad
 g=n-t,\quad q_{t,v}=\frac{g-A+\log_2 v}{\theta g},
 \qquad X_z\sim\operatorname{Bin}(n,p(z)).
$$
Then
$$
 \begin{aligned}
 \frac{G_{n,a}(z)}{\ln2}=(1+o(1))\Bigg[&
   (\cosh z)^n\Pr(X_z\ge(n-A)/\theta)\\
 &+\beta_0\sum_{v\le2^M}\pi_v\sum_{t=0}^M
 \frac{\exp\{-gI(q_{t,v})+z(g(2q_{t,v}-1)+D_t(v))\}}
      {\sqrt{2\pi g}}\Bigg].
 \end{aligned}
 \tag{3}
$$
The error is relative to the whole expression.
For $\alpha>1/3$ put
$h=2(\delta n-A)/(\theta\sqrt n)-\sqrt n z$.
Using the standard normal density $\varphi$ and
distribution function $\Phi$ gives
$$
 \frac{G_{n,a}(z)}{(\ln2)(\cosh z)^n}
 =(1+o(1))\left[
 1-\Phi(h)+\frac{\beta_0}{\sqrt n}\sum_{t\ge0}
 \varphi(h-\beta_0t/\sqrt n)\sum_v\pi_v e^{zD_t(v)}
 \right].
 \tag{4}
$$

For all $0<\alpha<1/2$ in (3), suppose $\sqrt n|z|\to\infty$.

* If $z<0$ and $a=\delta$, then
  $$
   \frac{G_{n,\delta}(z)}{(\ln2)\exp(-\delta n s_0\ln2)}
                   \longrightarrow d_{\{1,2\}} .
  $$
* If $z>0$ and $a=\delta-\theta z/2$, then
  $$
   \liminf_n
   \frac{G_{n,a}(z)}{(\ln2)\exp(n\beta z-A s_\beta\ln2)}
   \ge\begin{cases}
     d_E & \beta=\beta_0,\\
     \sum_{C:\,\beta_C=\beta}d_C & 0<\beta<\beta_0.
   \end{cases}
  $$
  For $\beta=\beta_0$ the exponent is exactly $nz^2$.

### Testing a time bound

In this part and the next, take
$$
 a=b_z(0),\qquad R_n(z)=G_{n,a}(z)/((\ln2)(\cosh z)^n).
$$
Fix $0<r<1$. Let $b_r^*$ be the infimum of $b\in[0,1]$
for which some $K$ gives
$$
 D_t(v)\le bt+K(\ln(2v))^{1/r}\qquad(t\ge0,\ v\ge1).
 \tag{5}
$$
At fixed $s>0$ take $z=s n^{-(1-r)/(2-r)}$. Then
$$
 P_r(s):=\limsup_n\frac{\ln R_n(z)}{nz^2}
    \ge\frac{(b_r^*)^2}{2\beta_0^2},\qquad
 \lim_{s\downarrow0}P_r(s)=\frac{(b_r^*)^2}{2\beta_0^2}.
$$
When (5) holds at the infimum, equality holds for all
sufficiently small $s>0$. There are three cases.

1. Unless there are finitely many cycles and every start
   enters one in $O((\ln(2x))^{1/r})$ steps, we have
   $P_r(s)\ge1/2$ for every $s>0$.
2. Suppose these two conditions hold and there is a
   further cycle. Then $b=b_r^*=\max_C\beta_C\in(0,\beta_0)$,
   and for sufficiently small fixed $s>0$,
   $$
    \frac{G_{n,a}(z)}{(\ln2)\exp(nb z-A s_b\ln2)}
        \longrightarrow\sum_{C:\,\beta_C=b}d_C .
   $$
3. If all starts reach one in $O((\ln(2x))^{1/r})$ steps,
   $b_r^*=0$ and for sufficiently small fixed $s>0$,
   $$
    \lim_n R_n(z)=
    \begin{cases}
      1 &r<2/3,\\
      1/2+e^{s^4/(8\beta_0^2)}(1-\Phi(s^2/(2\beta_0)))&r=2/3,\\
      1/2&r>2/3 .
    \end{cases}
   $$

### Testing convergence without a time bound

Now take $z=\lambda/\sqrt n$ for fixed $\lambda>0$.
For $F(u)=e^{u^2/2}\Phi(u)$,
$$
 \liminf_n R_n(\lambda/\sqrt n)\ge
  \frac12+\sum_C d_C F(\lambda\beta_C/\beta_0)+d_E F(\lambda).
$$
There is equality with a limit when $d_E=0$. Thus **all
starts reach one if and only if this lower limit is one**
for even one fixed $\lambda>0$. Also
$$
 B_*=\sup_{v\ge1}\limsup_{t\to\infty}\frac{D_t(v)}t,\qquad
 \lim_{\lambda\to\infty}
 \frac{\ln(\limsup_n R_n(\lambda/\sqrt n))}{\lambda^2}
                    =\frac{B_*^2}{2\beta_0^2}.
$$

[map: shortcut T]

## What it says

At the center of the tilted binomial count, a zero upper
rate $P_r(s)$ for even one $s>0$ detects convergence to
one with a uniform time bound of power $1/r$ in the
logarithm of the start. The remaining constant changes
at power $3/2$. On the smaller scale $\lambda/\sqrt n$
a single miss forces a strictly larger lower limit than
one, even when there is no control on entrance times
over the other starts.

## What it does not give

The exact positive crossing uses weighted sums over
actual paths on $\mathcal V$. There is no estimate here
of those paths sufficient to force the desired limit.
For fixed positive $z$ the crossing formula leaves out
$a<C_0z$, where (2) still applies. At shrinking positive
tilts the component lower bound need not account for
all the mass by this argument. On the negative side
replacing the exponential normalization at $a=\delta$
by $(\cosh z)^n$ changes the limit when $n|z|^3$
diverges, because
$-\delta s_0\ln2=\ln\cosh z+Lz^3/(2\delta\ln2)+O(z^4)$.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13790_critical_odd_count/_index|L13790]]
already detects missed starts from a critical count
threshold and gives a weak limit for the count process.
[[theory/models_computation/tao_power_rate/L14364_local_odd_counts_with_a_fair_suffix/_index|L14364]]
studies individual counts and smoothing with added bits,
and [[theory/models_computation/tao_power_rate/L14440_boundary_regularity_of_critical_odd_counts/_index|L14440]]
studies the regularity of the resulting limit.
[[theory/models_computation/tao_power_rate/L13901_harmonic_endpoint_sources/_index|L13901]]
gives a mixture of paths for reciprocal weights through
a height cutoff.
[[theory/models_computation/tao_power_rate/L14317_entropy_at_the_harmonic_cutoff/_index|L14317]]
tracks entropy near that cutoff. The harmonic criterion
in [[theory/models_computation/L15208_harmonic_rigidity_of_invariant_sets/_index|L15208]]
concerns changes of invariant membership.

The sums here use an entire octave and the exponential
of the actual centered count. The two upper rates separate
a single endpoint from the sum over endpoints. The relative
estimate includes tilts with $\sqrt n |z|\to\infty$ and
retains the actual paths at a single set of integers.
This supplies the family of entrance tests (5), including
the three remaining limits at convergence to one. The
global derivative in L15467 and the inverse counts at
positive targets in L15430 have different ranges of
summation.

**The search behind "new".** On 2026-12-26 the ledger,
theory, research and library pages were searched for
critical odd counts, tilted minima, harmonic octaves,
reciprocal endpoint sums, count pressure and powers of
logarithmic entrance bounds. The comparisons are with
the local corpus. They make no claim of outside priority.

## Standing

Recorded at tier 0. Astra working arguments supplied the
rate formulas, the relative estimates and the entrance
tests. A separate Astra reader checked these arguments.
The card author rederived them, used the actual earliest
minimum on both sides of zero and derived the needed
strict interval estimates from the count inputs below.
No independent verification record is filed.

**Dependency roles.** The fixed rates use
[[theory/models_computation/tao_power_rate/L15430_weighted_inverse_counts_at_positive_targets/_index|L15430]]
for its guarded upper weight and strict counts of prescribed
frequency, and L15467 for a sequence attaining the limiting
uniform coefficient. The moving calculation uses
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897]]
at modulus three for the fair interval recurrence and
[[theory/models_computation/tao_power_rate/L14147_uniform_counts_of_strict_first_arrivals/_index|L14147]]
for a positive lower mass on units. It adapts the strict
offset argument of
`paper/parts/p04_backward_tree/first_arrivals_uniform.tex`
under `strict_bands_error` and `strict_bands_measure`.
L14130 identifies the probability law and invariant
densities. These inputs are used at tier 0.

## How to verify

In the [fixed proof](_proof.md) check the count through
one endpoint, the treatment of multiples of three and
the rounding into the octave. In the
[moving calculation](moving_bias.md) check the interval
norm before removing the tilt and the two different
averages on either side of $v=2^t$. In the
[entrance tests](entrance.md) keep the order of limits
when selecting sites and taking the tilt large. The
[finite checks](evidence/_index.md) compare the complete
octave with sums reconstructed from strict arrivals,
including the largest endpoint subtotal.

## Roadmap

An upper estimate for the actual post-minimum counts
in (3) would address the positive-tilt question.
In particular the final convergence test asks for a
single normalized lower limit at one fixed $\lambda>0$.
