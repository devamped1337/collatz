---
name: theory/models_computation/tao_power_rate/L16041_marked_plateau_and_response
desc: |
  A fixed rational marking table gives a plateau close to
  a prescribed linear rank. Scaling at finitely many sites
  gives a normal limit there. The response to perturbations
  has a jump for cycles and a slope measuring the squared
  weights of escaping components. Neither is excluded.
tags: []
sources: []
id: L16041
statement: |
  Use positive shortcut T or F changing only F(1201)=1819,
  odd return U, x_i=U^i x, and heads of L16020. Logs are
  binary except ln. Set a=1/16, A=53/256. Group paths by
  meeting at possibly unequal dates. Sum the head weights at
  A to give component weights W_D, total b on hits of one,
  b_c on other cycles including transients, b_e on escapes,
  kappa=b+b_c+b_e=ln(4/3)/2. For integers n>=512 and
  r>=1 write H_r(h) for the sum of
  G_(n,r)(h) in L16040 and Z(h)=sqrt(n)(H_R(h)-H_(R+1)(h)),
  j=floor(n/512), k=floor(n/5), R=j+k, rho=1/512+1/5.
  Rapid error means O_B(n^(-B)) for every B>0.
  All tables have value 1/2 at one. With g(x) the gap
  to Ux, c(x)=g(x)+log(Ux/x), d=7/4, e=63/32, u=517/560,
  put M_h(x)=max sum_(i<m)(g(x_i)-h) through first hit of one
  or all m>=0 on misses, F_h(x)=(h-g(x)-M_h(Ux))_+ for x>1.
  Set f(x)=u(F_e(x)-F_d(x)) there. For fixed 0<eta<1/2,
  H_r(f)=kappa up to rapid error uniformly for
  1<=r<=R-n^(1/2+eta). For some absolute C2>C1>0,
  liminf of the average of Z(f) on N<=n<64N is >=C1(kappa-b)
  and limsup Z(f)<=C2(kappa-b).
  Label sites by the least positive odd z<=ceil(log(n+1))
  visiting them through odd date 2n. For L=n+1 set
  S=sum_(i<L) f(U^i z), t=clip(rho L/S) to [0,21/20],
  V=sum_(i<L) t f(U^i z)(1-t f(U^i z)). Define h_s from f
  by multiplying at labeled sites other than one by
  clip((rho L+s sqrt(V))/S) for that label, taking both
  multipliers one for S=0. Then H_R(h_s) tends to
  b+(kappa-b)Phi(s) uniformly for s in compact intervals,
  Phi the standard normal cdf. The same bounds as for Z(f)
  hold for Z(h_0) with the lower limit taken without averaging.
  For all tables 0<=l<=19/20 supported on A-heads with l(1)=1/2
  take the supremum of abs(H_R(l)-H_R(h_0)) within distance
  epsilon of h_0. With counting p-norm the upper and lower
  limits in n then epsilon down to zero are b_c/2 for
  1<=p<=2 and (b_c+b_e)/2 for 2<p<=infinity. For squared
  distance sum (l-h_0)^2/(h_0(1-h_0)), requiring agreement
  at zeros, the limit for fixed epsilon>0 is
  b_c/2 + sup sum_E W_E(Phi(t_E)-1/2) over escaping components
  E and t_E>=0 with sum t_E^2<=epsilon^2. Its right derivative
  after extension by b_c/2 is sqrt(sum_E W_E^2/(2 pi)).
  Both results hold restricting changes to labeled sites.
  Separately set p=1/8 on a-heads other than one, zero on
  nonheads. With Q(x)=log x-max_(m>=0) sum_(i<m)
  (g(x_i)-c(x_i)/(1-A)), B=min(Q,3n/10), put q=p except at
  x>1 with Q(x)<3n/10, where 2q(x)=A c(x)/(1-A)+B(Ux)-B(x).
  For sets of o(n) odd sites eventually containing each fixed
  odd site, let q-,q+ equal q on the set and its complement
  respectively, p elsewhere. At j all four tables give kappa
  up to rapid error, at j+2k all tend to b, and at R the
  limits for p,q-,q+,q are b,b+b_c,b+b_e,kappa respectively,
  the last with rapid error. Put Delta=q-p. The signed site
  measure integrating the derivative of H_R along p+t Delta
  in the direction Delta restricted to each site over 0<=t<=1
  differs by o(1) in first norm from the sum over missing
  components D of W_D times the occupation measure of dates
  0 through n of one fixed odd path in D, weighted by Delta
  and normalized to mass one (zero for zero denominator).
  [map: positive shortcut T and its change at 1201]
status: proved
tier: 0
depends_on: [L16020, L16040]
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16041_marked_plateau_and_response

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L16041_marked_plateau_and_response/_proof|_proof]]: Use two rational slopes to set the mean count on misses.
Translate paths onto a common labeled segment before
changing the mean. A separate capped potential identifies
the location of the change by integrated derivatives.

[[theory/models_computation/tao_power_rate/L16041_marked_plateau_and_response/evidence/_index|evidence/]]: Test both slope maxima, the cap by integer powers, and
calibration on an altered cycle. Compare the integrated
site derivative with trial changes in random order.

***

**The effect of changing probabilities at finitely many
sites distinguishes extra cycles from escape at a common
mark rank.**

## Statement

Use the positive shortcut $T$ halving evens and sending odd $x$
to $(3x+1)/2$, or $F$ differing only at $1201$, sent to $1819$.
Let $U$ be the return to odd sites, $x_i=U^i x$, $g(x)$ the number
of shortcuts to $Ux$, and $c(x)=g(x)+\log(Ux/x)$. Logs are
binary except $\ln$. Use the heads of L16020, the sites at which
the tilted minimum is attained at date zero. Take
$$
 a=1/16,\quad A=53/256,\quad j=\lfloor n/512\rfloor,\quad
 k=\lfloor n/5\rfloor,\quad R=j+k,\quad \rho=1/512+1/5 .
$$
Group paths meeting at possibly unequal dates into components
$D$. Sum the limiting weights $w_v$ of the $A$-heads on each
to give $W_D$. Write $b,b_c,b_e$ for the total weights of
components hitting one, reaching other cycles, and escaping,
respectively. Then $b+b_c+b_e=\kappa=\ln(4/3)/2$.

Use integers $n\ge512$, $r\ge1$. For site probabilities $h$
write $H_r(h)$ for the total of the row in L16040, so that
$$
 \begin{aligned}
 H_r(h)&=[z^{r-1}]\!
 \sum_{\substack{1\le x\le2^{12n}\\x\ {\rm odd}}}
 \frac{h(x_n)}x\prod_{i<n}(1-h(x_i)+zh(x_i)),\\
 Z(h)&=\sqrt n\big(H_R(h)-H_{R+1}(h)\big).
 \end{aligned}
$$
All tables here have value $1/2$ at one. A rapid error is
$O_B(n^{-B})$ for every $B>0$.

### 1. A fixed table near the middle rank

Let $\tau(x)$ be the first odd date at one, infinite on a miss.
For $h=d=7/4$ or $h=e=63/32$ put
$$
 \begin{aligned}
 M_h(x)&=\max_{0\le m\le\tau(x)}\sum_{i<m}(g(x_i)-h),\\
 F_h(x)&=(h-g(x)-M_h(Ux))_+\qquad (x>1).
 \end{aligned}
$$
Only finite integers $m$ occur in the maximum. Use
$$
      f(x)=u(F_e(x)-F_d(x))\quad(x>1),\qquad u=517/560 .
$$
These are computable multiples of $1/17920$. Uniformly for
$1\le r\le R-n^{1/2+\eta}$ with fixed $0<\eta<1/2$,
$H_r(f)=\kappa$ up to rapid error. There are absolute positive
constants $C_1,C_2$ such that
$$
 C_1(\kappa-b)\le
 \liminf_{N\to\infty}\frac1{63N}\sum_{n=N}^{64N-1} Z(f)
 \le\limsup_{n\to\infty} Z(f)\le C_2(\kappa-b).               \tag{1}
$$

### 2. A finite change at each date

From each positive odd $z\le\lceil\log(n+1)\rceil$, record
$U^i z$ through $i=2n$. Label each recorded site with the
least $z$ visiting it. With $L=n+1$ let $[\,\cdot\,]$ in the
next display mean clipping to $[0,21/20]$. Compute for each seed
$$
 \begin{aligned}
 S_z&=\sum_{i<L} f(U^i z),\qquad \lambda_0(z)=[\rho L/S_z],\\
 V_z&=\sum_{i<L}\lambda_0(z) f(U^i z)(1-\lambda_0(z) f(U^i z)),\\
 \lambda_s(z)&=[(\rho L+s\sqrt{V_z})/S_z]\qquad(s\in\mathbb R).
 \end{aligned}
$$
If $S_z=0$, use multipliers one. At a labeled site $y>1$
of label $z$, put $h_s(y)=\lambda_s(z)f(y)$. Elsewhere use
$f$. Uniformly on compact intervals of real $s$,
$$
             H_R(h_s)\longrightarrow b+(\kappa-b)\Phi(s),       \tag{2}
$$
where $\Phi$ is the standard normal distribution function.
For the rational table $h_0$, (1) holds with $Z(h_0)$ and
with $\liminf_n Z(h_0)$ in place of the lower limit of averages.

### 3. Size of the change

Take the supremum of
$$
               |H_R(l)-H_R(h_0)|
$$
over site probabilities $l\le19/20$ supported on $A$-heads,
with $l(1)=1/2$, at distance at most $\epsilon>0$ from $h_0$.
For counting $\ell^p$ distance on odd sites write this supremum
as $\Omega_n(p,\epsilon)$. The following equality also holds
with $\liminf$ in place of $\limsup$.
$$
 \lim_{\epsilon\downarrow0}\limsup_{n\to\infty}\Omega_n(p,\epsilon)
 =\begin{cases}
 b_c/2 & 1\le p\le2,\\
 (b_c+b_e)/2 & 2<p\le\infty .
 \end{cases}                                                  \tag{3}
$$
For the weighted distance with square
$$
 \sum_{y:\,h_0(y)>0}
     \frac{(l(y)-h_0(y))^2}{h_0(y)(1-h_0(y))},
$$
require agreement at zeros of $h_0$. Then for fixed $\epsilon>0$
the limit of the supremum is
$$
 \frac{b_c}{2}+
 \sup_{\substack{t_E\ge0\\\sum_E t_E^2\le\epsilon^2}}
       \sum_E W_E(\Phi(t_E)-1/2),                               \tag{4}
$$
over escaping components $E$. After assigning value $b_c/2$
at zero the right derivative is
$\sqrt{\sum_E W_E^2/(2\pi)}$. Both (3) and (4) hold even
restricting changes to the labeled sites.

### 4. Locating a change of the original table

Let $p$ now denote the table giving $1/8$ to $a$-heads other
than one, zero to nonheads. Put
$$
 Q(x)=\log x-\max_{m\ge0}
     \sum_{i<m}\left(g(x_i)-\frac{c(x_i)}{1-A}\right),
 \qquad B(x)=\min(Q(x),3n/10).
$$
Take $q=p$ except where $x>1$ and $Q(x)<3n/10$, when
$$
  2q(x)=\frac{A}{1-A}c(x)+B(Ux)-B(x).
$$
Take any sets of $o(n)$ odd sites eventually containing each
fixed odd site. Use $q$ on the set and $p$ elsewhere to make
$q^-$, reversing the choices to make $q^+$. For these four
tables the limits of $H_r$ are
$$
 \begin{array}{c|ccc}
       &j&R&j+2k\\ \hline
 p     &\kappa&b&b\\
 q^-   &\kappa&b+b_c&b\\
 q^+   &\kappa&b+b_e&b\\
 q     &\kappa&\kappa&b
 \end{array}                                                   \tag{5}
$$
with rapid errors throughout the first column and at $(q,R)$.

Let $\Delta=q-p$. On any set of odd sites $I$ put
$$
 J_n(I)=\int_0^1\left.\frac{d}{ds}
 H_R(p+t\Delta+s\Delta\,1_I)\right|_{s=0}\,dt.
$$
Use polynomial differentiation. For each missing component
$D$ choose a fixed odd start $z_D$ in it. With $z_i=U^i z_D$
in that summand and zero ratios taken as zero measures,
$$
 \left\|J_n-\sum_{D\ {\rm missing}}W_D
    \frac{\sum_{i=0}^n\Delta(z_i)\delta_{z_i}}
         {\sum_{i=0}^n\Delta(z_i)}\right\|_1\to0 .             \tag{6}
$$
The norm sums absolute values over sites. Each denominator
is eventually $\gg n$ for its fixed path.

## What it says

The fixed rational table needs a block of dates in the lower
bound (1). The finite adjustments use $O(n\log n)$ sites and
give a lower bound at every sufficiently large date when there
is a miss. At positive but arbitrarily small weighted distance
the limiting change in (4) detects cycles through its jump
and escape through its derivative. Formula (6) keeps the
location of the change when moving between the two tables
in (5).

## What it does not give

No estimate here forces either response to vanish for the
ordinary rule. The weights on escaping paths in (6) need
not be visible at a fixed site.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L16021_marking_odd_visits_and_testing_convergence/_index|L16021]]
uses the three ranks in (5) with the table $p$.
[[theory/models_computation/tao_power_rate/L16040_marked_endpoint_peaks/_index|L16040]]
measures total and maximal escaping weights with differences
at low ranks. Here two rational slopes move the plateau of
a different table to within $n^{1/2+\eta}$ of the middle
rank. At that rank the weighted perturbation problem measures
the sum of squared escaping weights. No search of the external
literature or claim of priority is made.

## Standing

Author-recorded proof from working notes on marked visits at
two tilts. The card author (GPT-6) derived the two-slope identity,
the comparison at the common rank, the two norm limits, and
the signed measure estimate. No independent verification
record is filed.

A GPT-6 reader independent of the research writers and the
card author examined the statement, proof, and evidence.
The reader also examined the relevant working arguments.
This focused reading confers no tier.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L16020_strict_arrivals_at_tilted_heads/_index|L16020]]
supplies the arrival weights, error bounds, reciprocal tail,
and positivity for each component.
[[theory/models_computation/tao_power_rate/L16040_marked_endpoint_peaks/_index|L16040]]
supplies the rank and difference comparisons, the cutoff
estimate in its proof, and the identity for the head potential.
These inputs are not rederived here.

## How to verify

Read the [proof](_proof.md), checking that the same table
applies throughout each rank comparison and that the site
derivatives are bounded before replacing the arrival rows.
The
[[theory/models_computation/tao_power_rate/L16041_marked_plateau_and_response/evidence/_index|finite checks]]
test the slopes, calibration, and differentiation.

## Roadmap

An $o(\epsilon)$ upper bound on the limiting weighted response
as $\epsilon\downarrow0$ would force convergence of every start.
