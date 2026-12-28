---
name: theory/g0_cycles/L15896_shapes_with_a_small_side/_proof
desc: |
  Take logarithms of two comparable gaps. Transform
  their second moment and bound the nonzero shifts
  by KH up to subpower factors, using two choices
  of differencing lengths and a pointwise continuation.
tags: []
sources: []
created: 2026-12-27T03:53:13Z
updated: 2026-12-27T03:53:13Z
---

# theory/g0_cycles/L15896_shapes_with_a_small_side/_proof

***

For [[theory/g0_cycles/L15896_shapes_with_a_small_side/_index|L15896]] use the
[[theory/g0_cycles/L15668_fourth_moment_for_the_exponential_rank_profile/_proof|analytic estimates and restricted mean of L15668]],
the [[theory/g0_cycles/L15881_longer_radius_for_the_exponential_rank_profile/_proof|second transform of L15881]],
and the [[theory/g0_cycles/L15895_shapes_with_one_restricted_side/_proof|twisted correlation estimate of L15895]].
We use [[../library/bourgain_2017_decoupling_exponential_sums_riemann_zeta/theorem_4|Bourgain's Theorem 4]]
with the uniformity in the statement and
[[../library/robert_sargos_2003_third_derivative_test/theorem_1|Robert and Sargos, Theorem 1]]
for the auxiliary mean. All upper bounds with $K^{o(1)}$
allow $C_\varepsilon K^\varepsilon$ for every
$\varepsilon>0$, including the losses in the given
width and length. Constants can depend on the fixed
parameters.

## 1. A second moment for the logarithm of a gap

Put $A=K/\ln 2$, $\lambda=2^{1/K}$,
$e(t)=\exp(2\pi i t)$ and $d=c-b$. The strip is
$$
       |(\lambda^a-1)-\lambda^b(\lambda^d-1)|
                  \le E_K=K^{-2+\delta+o(1)} .
$$
For $1\le x\le CK$ we have $\lambda^x-1\asymp x/K$.
The error is $o(1/K)$, so $d\asymp a$ uniformly.
Restricting $b$ also restricts $a$, and restricting
$c-a$ also restricts $d$. Thus any side choice implies
$a\ll L$.

Split $a$ into dyadic shells $a\asymp X$ with
$1\le X\ll\min(K,L)$. Then $a,d$ both belong to
a common interval $I$ of integers at $x\asymp X$
with fixed comparison constants. Taking logarithms
and multiplying by $A$ gives the necessary condition
$$
 |G(a)-G(d)-b|\ll K^2 E_K/X,\qquad
            G(x)=A\ln(\exp(x/A)-1).                          \tag{1}
$$
This follows from the derivative of the logarithm
at arguments $\asymp X/K$. Counting integer $b$ for
each $a,d$ gives the direct bound
$$
                  O(X^2+XK^{\delta+o(1)}).                   \tag{2}
$$

For a fixed target $\tau\ge\delta$ take a factor
$U=K^{o(1)}\ge1$ large enough that (1) has right
side at most $U K^\tau/(4X)$. Put
$J=\lfloor X/(UK^\tau)\rfloor$. For $J<2$, (2)
is $\ll X K^{\tau+o(1)}$. Otherwise the integer $b$
is unique for each pair and $G(a)-G(d)$ is within
$1/(4J)$ of an integer. The kernel
$J^{-1}|\sum_{j=1}^J e(jy)|^2$ is $\gg J$ there by
the geometric sum formula. Its Fourier coefficients
are at most one. Expanding over all pairs in $I$
bounds the count by
$$
  \ll \frac1J\left(X^2+
       \sum_{1\le h\le J}
          \left|\sum_{x\in I}e(hG(x))\right|^2\right).         \tag{3}
$$
The choices of $\tau$ below are bounded away from zero
whenever we use (3), so $X$ grows as a positive power.

## 2. Transforming the gap sum

Split the positive frequencies into integer dyadic
bands $H<h\le2H$, with a possible final truncation,
and use $H=1$ also for the separate $h=1$. Put
$M=KH/X$, so $M\le K^{1-\tau}$. The absolute
derivatives of $hG$ of orders two and three are
$\asymp KH/X^i$ at order $i$. Indeed with
$y=\exp(x/A)$ we have
$$
 (hG)'=hy/(y-1),\qquad (hG)''=-hy/(A(y-1)^2),\qquad
 (hG)'''=hy(y+1)/(A^2(y-1)^3).
$$
Here $X\ll K$, so $y$ is bounded and $y-1\asymp X/K$.
Apply L15668 (3) after conjugation with scales $X,KH$.
At the frequency $m=hy/(y-1)$ before conjugation both
$m$ and $m-h$ are $\asymp M$. Substituting $y=m/(m-h)$
gives the phase
$$
 hG(x)-mx=Ah\ln h-Am\ln m+A(m-h)\ln(m-h).
$$
The amplitude is $\sqrt{Ah/(m(m-h))}$, monotone in $m$
and $\ll\sqrt{X/M}$. The error is
$O(\sqrt{X/M}+\log(2K))$.

Take a common integer interval $I_*$ at $n\asymp M$
containing all the $m$ and $m-h$ in this band.
Put $a_n=e(-An\ln n)$ there and zero off it. By
partial summation with $n=m-h$ the absolute main term
is $\ll\sqrt{X/M}\,V_h$ with
$$
 V_h=\max_{I_h\subseteq I_*}
      \left|\sum_{n\in I_h}a_n\overline{a_{n+h}}\right|
$$
over integer subintervals. It suffices to prove
$$
          \sum_{h\ {\rm in\ the\ band}} V_h^2
                          \ll K^{1+o(1)}H .                  \tag{4}
$$
Indeed the main squares then cost $\ll X^2 K^{o(1)}$
since $KH=MX$. The squared errors cost
$\ll H(X/M+\log^2(2K))\ll X^2 K^{o(1)}$ since $H\le J\le X$.
This makes (3) at most $X K^{\tau+o(1)}$.

For $M\le\sqrt K$ use $V_h\ll M$, valid also when
$M<1$ since $M\gg1$ with fixed comparison constants.
Suppose $\sqrt K<M\le K^{5/8}$ and $H>M^2/K$.
Complete all subinterval indicators on a common cyclic
group of order $\asymp M$ as in L15895. Their absolute
normalized Fourier coefficients have one majorant
of mass $O(\log K)$. Thus each $V_h$ is bounded by
a positive combination of absolute twisted correlations
with the same weights for all $h$. By Cauchy–Schwarz
with these weights and L15895 (2) at $D=2H$, the sum
in (4) is
$$
     \ll K^{o(1)} M^2(1+HK/M^2)\ll K^{1+o(1)}H .
$$
When $H<M^2/K$ that argument would leave the cost
$M^2$ of the zero shift. We now use the absence of
that shift.

## 3. The off-diagonal mean

Assume $\sqrt K<M\le K^{5/8}$ and $H\le M^2/K$. Write
$$
 \sigma=\log_M K\in[8/5,2],\qquad
 \eta=\log_M H=2-\sigma-\rho,\qquad
 \ell=1-\rho,\qquad X=M^\ell .
$$
Then $0\le\rho\le2/5$. For each $h$ choose an
interval attaining $V_h$, intersected with the two
supports. Its phase is
$A((n+h)\ln(n+h)-n\ln n)$. The magnitude of the
third derivative is $\asymp KH/M^3=X/M^2$. Hence
L15668 (2) gives
$$
 V_h\ll M^{2/3}X^{1/6}+M^{5/6}X^{-1/6}.                     \tag{5}
$$
For $3/10\le\rho\le2/5$ both powers are at most
$M^{4/5}$ by substitution, enough for (4).

For $0\le\rho\le3/10$ use the second transform
in L15881 (3). Its error is uniform in the chosen
endpoints, and its output already takes a maximum
over subintervals. With $F(y)=-A\ln(1-\exp(-y/A))$
we get
$$
  V_h\ll M^{\rho/2}(E_h+\log M),\qquad
  E_h=\max_{I_h'\subseteq D'}
              \left|\sum_{n\in I_h'} e(hF(n))\right| ,
$$
where $D'$ is a common interval of length $\asymp X$
at $n\asymp X$. Empty or singleton sums cost $O(1)$.
For $T=KH=M^{2-\rho}$, $X=T/M$ satisfies
$7/17\le\log_T X\le1/2$. The normalized derivatives
for $hF$ on this scale meet Bourgain's test by the
analytic expansion in L15881 Section 2. In detail
$-\ln(1-\exp(-y))+\ln y$ is analytic near zero,
$X/A=o(1)$, and the normalized logarithmic phase
has derivatives two through four bounded away from
zero on compact positive intervals. All fixed
derivatives are uniformly bounded after removal of
a constant. Use a sufficiently small fixed multiple
of $X$, rounded down, covering the interval by
boundedly many integer translates of the dyadic
block. Subinterval completion adds a logarithm and
a linear twist of frequency of magnitude at most
$1/2$, hence bounded normalized first derivative.
Since $7/17>17/42$, Theorem 4 gives
$$
 V_h\ll M^{p+o(1)},\qquad p=1/2+(13/84)(2-\rho).
$$
This proves (4) unless we are in the region
$$
 8/5\le\sigma\le34/21-13\rho/42,\qquad
              0\le\rho\le4/65 .                             \tag{6}
$$
In particular the case $h=1$ is covered already,
since $\eta=0$ is impossible in (6).

For the remaining bands use L15668 (10) at length
$X$, phase $f=HF$, derivative size
$\lambda_0=M^\nu$, $\nu=-1+2\rho$. Indeed
$|f^{(i)}|\asymp KH/X^i$ for $i=2,3,4$ as above.
Take $Q,R,N$ the integer parts of powers of $M$
with exponents
$$
 q=\begin{cases}
      9/50 &\eta\ge9/25,\\
      21/125 &\eta<9/25,
    \end{cases}
       \qquad r=11/50,\qquad n_0=7/25 .
$$
The length tests and the two losses there are
controlled by
$$
 \begin{aligned}
 &0<r<\eta,\qquad 0<q<n_0<-\nu/3,\qquad
 n_0<\ell,\qquad r+n_0<\eta+q,\qquad \ell+\nu\ge0,\\
 &\nu+\eta+2q+n_0>0,\qquad
       \max(q-r,2q-\eta,(\eta-r)/2-q,-q)\le0.                \tag{7}
 \end{aligned}
$$
In particular $1+1/(\lambda_0 H Q^2 N)$ and
$Q/R+Q^2/H+\sqrt{H/R}/Q+1/Q$ are bounded.

The auxiliary mean over $1\le j\le R$ of
$|\sum_{m\in D'}e(jF(m))|$ is $\ll M^{s_1+o(1)}$, where
$$
 \begin{aligned}
 u(v)&=\nu+v-\eta=\sigma-3+3\rho+v,\\
 s_1&=\max_{v\in\{0,r\}}\max\left(
      \ell+u(v)/6-v/9,\ \ell+u(v)/5,\ 3\ell/4,\ -u(v)/3\right).
 \end{aligned}
$$
Indeed translate $D'$ to start at one and on each
band $H'<j\le2H'$ with $H'=M^v$ apply Robert and
Sargos, Theorem 1, to $-H'F$ with that translation,
using the entire interval. The third derivative is
positive and comparable to $M^{u(v)}$ with $u(v)<0$.
Take a small fixed multiple of this power as the lower
bound. The summands have phase $-jF$, preserving their
absolute sums under conjugation. The theorem gives the
four displayed powers up to $M^{o(1)}$ for the mean
with denominator $H'$. They are affine in $v$ on
$[0,r]$. Include the unit frequency by using $H'=1$
and $-F/2$ since the only index is two. Extend a
partial final band by positivity and weight by $H'/R$.

On a level $V\le V_h<2V$ partition the band into
consecutive blocks of $R$ integers, with a possible
short last block. Group occupied blocks by dyadic
level population and take the indices of the level in
one class. Write $\Delta$ for their number divided by
$H$. Thus every occupied block of the class contains
between $\xi R$ and $2\xi R$ such indices for some
common $1/R\le\xi\le1$. By (7) and L15668 (10),
including the factor $M^{\rho/2}$ of the transform,
$$
 \begin{aligned}
 \Delta V&\ll M^{o(1)}\left(
                   \Delta^{1/2} M^{s_0}+\Delta^{1/4}M^{s_3}\right),\\
 s_0&=\max\left(1-(\rho+q+r)/2,\ (1+s_1-q)/2,\ (1+n_0)/2\right),\\
 s_3&=(3+q)/4 .
 \end{aligned}
$$
Here $\Delta^{1/2}\le\Delta^{1/4}$ for the sieve term
and the first term absorbs the error. The required
comparisons are
$$
                 2s_0\le\sigma,\qquad
                4s_3+2p\le3\sigma.                         \tag{8}
$$
For the first term square after dividing by
$\Delta^{1/2}$. For the second use
$\Delta V^2=(\Delta^{3/4}V)^{4/3}V^{2/3}$ and the
pointwise bound. Whichever term dominates, (8)
therefore gives $\Delta V^2\ll M^{\sigma+o(1)}$.
Multiplying by $H$ and summing logarithmically many
classes and dyadic levels above one gives (4).
The smaller terms cost $O(H)$.

For the arithmetic put $a_0=8/5$, $b_0=34/21$,
$w=13/42$, $c_0=9/25$, and
$s_*=(b_0-w(2-c_0))/(1-w)$. The line
$\eta=c_0$ cuts (6) at
$$
      (a_0,2-c_0-a_0),\qquad (s_*,2-c_0-s_*).
$$
Check both points for each $q$. For $q=9/50$ add
$(a_0,0),(b_0,0)$, and for $q=21/125$ add
$(a_0,4/65)$. These are all vertices of the two
polygons. All comparisons are affine after splitting
the maxima. Substitution gives (7), $u(r)<0$, and
the following minimum slacks in (8).

| $q$ | Vertices | $\sigma-2s_0$ | $3\sigma-4s_3-2p$ |
| --- | ---: | ---: | ---: |
| $9/50$ | 4 | $0$ | $1/1050$ |
| $21/125$ | 3 | $41/4500$ | $19/750$ |

The [[theory/g0_cycles/L15896_shapes_with_a_small_side/evidence/_index|rational checks]]
give the substitutions. Thus (4) holds through
$M=K^{5/8}$. Taking $\tau=\max(\delta,3/8)$ and
summing (2) or (3) over the shells proves the
all-scale estimate. Summing (2) alone gives the
entry $\alpha$ in the table.

## 4. Finer shells

Only $K^{5/8}<M\le K^{1-\tau}$ can require more.
Write $\gamma=\log_K X$, $\mu=\log_K M$.
In both cases below $X\ll K^{29/50+o(1)}$, hence
$X<M$ and $H<M^2/K$. In particular $h\ll M$ and
the third derivative calculation giving (5) applies
unchanged.

For $1/3\le\alpha\le1/2$ take
$\tau=\max(\delta,(1+\alpha)/4)$. For
$\gamma\le1/3$ use (2). For
$1/3\le\gamma\le\alpha+o(1)$ we have
$$
 4\mu+\gamma\le3+o(1),\qquad
             5\mu-\gamma\le3 .
$$
Indeed $\mu\le1-(1+\alpha)/4$ and the second inequality
is tight at $\alpha=\gamma=1/3$. Thus both terms of
(5) are $\le K^{1/2+o(1)}$, proving (4) and then the
bound for this initial segment.

For $47/100\le\alpha\le29/50$ set
$\tau=\max(\delta,13(1+\alpha)/55)$.
First use $56/125\le\gamma\le\alpha+o(1)$. Apply the
second transform as in Section 3 with $T=KH=MX$ and
output length scale $X$. The logarithmic expansion
and derivative bounds there still hold. Now
$$
 \frac{\gamma}{\gamma+\mu}>\frac{17}{42},\qquad
                 \mu+\frac{13}{42}(\mu+\gamma)\le1+o(1).
$$
For the first inequality with fixed slack, substitute
$\mu\le1-13(1+56/125)/55$ and $\gamma\ge56/125$.
The second follows on inserting $\alpha+o(1)$ for
$\gamma$ and the upper bound $1-13(1+\alpha)/55$
for $\mu$. Since $X<M$, the scale $X$ also satisfies
the upper length test. Thus Bourgain's Theorem 4
after completion gives
$$
   V_h\ll K^{o(1)}\sqrt{M/X}\, X^{1/2}(MX)^{13/84}
                       \le K^{1/2+o(1)} ,
$$
including the transform error
$O(\sqrt{M/X}+\log K)$. This gives (4).

The smaller shells are covered together by the
preceding initial segment bound with exponent
$\alpha_0=56/125$, taking the restriction on $a$.
They fit because
$$
 \alpha_0+(1+\alpha_0)/4
       <47/100+13(1+47/100)/55
$$
and $\alpha_0<47/100$, so taking the maximum of
each second term with $\delta$ preserves the inequality.
Summing the bounds over dyadic shells proves every
entry.
