---
name: theory/models_computation/tao_power_rate/L15400_prime_orbit_records/_proof
desc: |
  Compare two averages using a mixed mean for products.
  Approximate the joint test with counts read on short
  digit intervals, retaining the terminal sites in a step
  function.
tags: []
sources: []
created: 2026-12-26T08:23:12Z
updated: 2026-12-26T08:23:12Z
---

# theory/models_computation/tao_power_rate/L15400_prime_orbit_records/_proof

***

Use the map and notation of [[theory/models_computation/tao_power_rate/L15400_prime_orbit_records/_index|L15400]]. The argument separates two
lengths. A short translation is unlikely to affect the records,
but prime counts need only be asymptotic on a longer length.
Between those lengths we prove cancellation against exponentials
multiplied by step functions. We then construct the required
approximation of any test on the joint records.

## 1. Two elementary prime estimates

Write $P_X=\pi(2X)-\pi(X)$. The hypothesis (1) implies
$P_X\sim X/\ln X$. Indeed sum the inner prime counts for one
allowed $a$ and divide by $L$. The result differs from $P_X$ by
$O(L)$ since only the ends have unequal multiplicities. It follows
also that $\pi(X)\sim X/\ln X$. Sum over a fixed number of successive
dyadic intervals below $X$, rounding endpoints at cost $O(1)$ each.
For an upper bound on the remainder, the intervals with lower
endpoint at least $\sqrt X$ cost at most a constant times their
total length divided by $\ln X$, plus $O(\ln X)$ for rounding.
The rest cost $O(\sqrt X)$.

We also need an upper bound independent of (1). In a length $Y$
interval take one progression modulo $q$, a power of $\ell$ including
$1$. Write $B=Y/q\to\infty$. The number of primes in the progression
is $O_\ell(B/\ln B)$. To see this take $z=B^{1/8}$ and let
$\mathcal D$ consist of squarefree $d\le z$ prime to $\ell$.
With $\varphi$ the totient and $\mu$ the Möbius function, put
$$
 G=\sum_{d\in\mathcal D}\frac1{\varphi(d)},\qquad
 \frac{\lambda_e}{e}=\frac1G
       \sum_{\substack{d\in\mathcal D\\e\mid d}}
             \frac{\mu(d/e)\mu(d)}{\varphi(d)}
        \quad(e\in\mathcal D).
$$
Grouping the reciprocal sum over integers up to $z$ prime to $\ell$
by the product $d$ of their distinct primes gives $G\gg_\ell\ln z$.
For each $d$ even the unrestricted group sums to
$\prod_{p\mid d}(p-1)^{-1}$, and the integers $1\bmod\ell$
alone give the lower bound.

We have $\lambda_1=1$ and $|\lambda_e|\le e$. Each prime above
$z$ contributes one to the sum over the progression of
$(\sum_{e\in\mathcal D,\ e\mid n}\lambda_e)^2$. Expanding gives
$$
 B\sum_{e,f\in\mathcal D}\frac{\lambda_e\lambda_f}{[e,f]}
   +O(z^4)
 = B\sum_{d\in\mathcal D}\varphi(d)
       \left(\sum_{\substack{e\in\mathcal D\\d\mid e}}
                      \lambda_e/e\right)^2+O(z^4)
 = B/G+O(z^4).
$$
Here $[e,f]$ is the least common multiple. Divisibility by it
costs the fraction $1/[e,f]$ up to an error of one in the count.
Use $\gcd(e,f)=\sum_{d\mid e,\ d\mid f}\varphi(d)$ and then Möbius
inversion. Adding at most $z$ smaller primes proves the bound.

### From (4) to (1)

Fix $2/15<\theta<a<1$ and put $h_u=\lfloor u^\theta\rfloor$.
Condition (4) gives convergence to one in measure of the normalized
von Mangoldt sums on the integers $X\le u\le3X$. Indeed use two
dyadic intervals. Replacing a real start by its integer part and
rounding the length changes the sum by $O(\ln X)$ and the length
by $O(1)$. Higher prime powers cost $O(X^{-1/2}\ln^2 X)$ in mean
after division by $h_u$, since there are $O(\sqrt X\ln X)$ of
them through $4X$ and each belongs to $O(X^\theta)$ windows.
The logarithms on primes equal $\ln X+O(1)$. The upper bound
just proved at $q=1$ makes
$$
            \frac{\ln X}{h_u}(\pi(u+h_u)-\pi(u))
$$
uniformly bounded for this fixed $\theta$. It therefore tends to
one in mean absolute deviation.

Average these expressions over $y\le u<y+L$, then over
$X\le y\le2X$. Each $u$ occurs at most $L$ times, so the first
average still tends to one in mean absolute deviation over $y$.
Freeze $h_u$ at $h_y$ for each $y$. The count and denominator
together cost $O((L/X+X^{-\theta})\ln X)$ since
$|h_u-h_y|\ll LX^{\theta-1}+1$. Interchanging the two sums now
gives the normalized count in $(y,y+L]$ up to
$O(X^\theta\ln X/L)$ from the two ends. This proves (1) at
$\alpha=2/15$.

## 2. A mixed mean and cancellation for products

Write $e(v)=\exp(2\pi i v)$, $d\sim M$ for $M\le d<2M$,
and similarly for other variables. In this section use $d,r$ for
summation indices, with $1\le M\le R$, $MR\asymp X$. For any
coefficients of size at most $X^{o(1)}$ write
$$
 A(t)=\sum_{d\sim M}a_d d^{-1/2+it},\qquad
 B(t)=\sum_{r\sim R}b_r r^{-1/2+it}.
$$
For $1\le U\le T$ and any fixed $C$ we claim
$$
 \int_{|t|\le CT}|B(t)|^2
       \int_{|u|\le U}|A(t+u)|^2\,du\,dt
 \le X^{o(1)}(UT+UR+MR+T).                                    \tag{5}
$$
Majorize each interval indicator by a fixed multiple of a squared
sinc function scaled to the interval length, positive throughout
that interval. This has Fourier support of reciprocal size by
convolving two interval indicators. Expansion costs at most
$X^{o(1)}TU/(MR)$ per quadruple with
$$
 |d-d'|\ll M/U,\qquad |dr-d'r'|\ll MR/T.
$$
These follow from the two cutoffs on logarithmic ratios.
For $d=d'$ there are $O(MR(1+R/T))$ quadruples.
For $d\ne d'$ put $g=\gcd(d,d')$. Each fixed difference of products
divisible by $g$ gives $O(1+Rg/M)=O(Rg/M)$ solutions by fixing
$r\bmod d'/g$. Nonzero differences give $O(MR/(Tg))$ choices
and there are $O(M^2/U)$ distinct-index pairs. Their contribution
after normalization is $X^{o(1)}MR$. For difference zero use
$$
 \sum_{\substack{d,d'\sim M\\0<|d-d'|\ll M/U}}\gcd(d,d')
 \ll\sum_{j\le2M}j\frac{M^2}{j^2 U}
 \ll \frac{M^2}{U}\ln(2M).
$$
Indeed there are $O(M/j)$ multiples for the first index and
$O(M/(Uj))$ nonzero differences that are multiples. This gives
the last term of (5).

Let $g$ be a step function on the integers bounded in modulus by one,
zero off $D_X$, with $J$ changes including its ends. Take
$\lambda=|\xi|>0$, $1\le W\le X/4$, $T=\lambda X$,
$U=\lambda W\ge X^c$ for fixed $c>0$. We will use
$$
 \frac1X\left|\sum_{d\sim M,r\sim R}a_db_r g(dr)e(\xi dr)\right|
 \le X^{o(1)}
 \left(\frac{JW}{X}+
     \sqrt{\lambda+\frac1M+\frac1U+\frac1W}\right).              \tag{6}
$$
Extend $g$ to the reals by giving $(k-1,k]$ the value $g(k)$.
Convolve with a smooth probability density scaled from $[-1,1]$
to $[-W,W]$, giving $w$ with derivatives $w^{(j)}\ll_j W^{-j}$.
Only $O(JW)$ integer values can change. Each integer has
$X^{o(1)}$ factorizations here. Indeed for any fixed $\epsilon>0$
one has $a+1\le p^{a\epsilon}$ for every exponent $a\ge0$ at
all sufficiently large primes $p$, and a constant factor for each
of the finitely many remaining primes suffices.

Set $D_0=2\pi\xi X$, $h(v)=\exp(v/2)w(X\exp v)$ and
$$
 F(t)=\int_{\mathbb R} h(v)\exp(i(D_0\exp v-tv))\,dv .
$$
Fourier inversion at $v=\ln(dr/X)$ gives the smoothed sum as
$$
 \frac{\sqrt X}{2\pi}\int_{\mathbb R} F(t) X^{-it}A(t)B(t)\,dt .
$$
On the support, $3/4\le\exp v\le9/4$. Outside $1/2\le t/D_0\le3$
the phase derivative has magnitude $\gg T+|t|$ and each fixed
derivative of its reciprocal is $O_j(1/(T+|t|))$.
Integrating by parts $j$ times gives
$|F(t)|\ll_j((X/W)/(T+|t|))^j$ there. The integral of this bound
for $j>1$ is $O_j((X/W)U^{1-j})$. Since
$|AB|\le X^{1/2+o(1)}$, choose $j$ large in terms of $c$ to make
the normalized error smaller than $X^{-2}$.

For $1/3\le s=t/D_0\le4$ put
$F_0(t)=\exp(-i(t-t\ln s))F(t)$. On this larger range
$$
               \|F_0\|_2\ll1,\qquad \|F_0'\|_2\ll U^{-1}.
$$
The first bound is Plancherel. Differentiation inserts
$-i(v-\ln s)$, where
$$
 v-\ln s=(\exp v-s)C(v,s),\qquad
 C(v,s)=\int_0^1\frac{dy}{s+y(\exp v-s)}.
$$
Integration by parts in $v$ thus replaces $h$ up to unit phase by
$D_0^{-1}\partial_v(hC)$. To handle the dependence $s=t/D_0$,
multiply $C$ by a fixed smooth cutoff equal to one on the support
of $h$ and expand periodically on a larger fixed interval.
Three integrations by parts give Fourier coefficients bounded
by $O((1+|k|)^{-3})$ uniformly in $s$. Even after a $v$ derivative
these bounds are summable. Each mode translates the transform
of $h$ or $h'$ multiplied before transformation by
$\exp(iD_0\exp v)$. Plancherel and summation therefore give the
bound $O((\|h\|_2+\|h'\|_2)/T)=O(X/(WT))$ for the derivative.

Cover $1/2\le t/D_0\le3$ with consecutive intervals $I$ of length
$U$ disjoint except at endpoints, extending the last inside the larger
range since $U/|D_0|\le1/(8\pi)$. Starting at a point of at most
mean square on each interval and integrating the derivative gives
$$
 \sum_I\sup_I|F|^2
   \ll U^{-1}\|F_0\|_2^2+U\|F_0'\|_2^2\ll1/U .
$$
Also
$$
 \sum_I\left(\int_I |AB|\right)^2
 \le\sum_I\left(\int_I |A|^2\right)\left(\int_I |B|^2\right)
 \le X^{o(1)}(UT+UR+MR+T)
$$
by (5), since any two points of $I$ differ by at most $U$.
Cauchy–Schwarz over $I$ and division by $\sqrt X$ give the
square root in (6). The smoothing error gives its other term.

## 3. Comparing a test with two averages

Let $\mathbb E_P,\mathbb E_I$ denote the prime and integer
expectations in $D_X$, and $\Delta=\mathbb E_P-\mathbb E_I$.
For $0<\sigma<1-\alpha$ and $0<\delta<\min(\sigma/10,1/100)$
consider the band
$$
               X^{-\alpha-5\delta/2}\le |\xi|\le X^{-\delta/2}.
$$
For $|g|\le1$ on $D_X$ with at most $X^{1-\alpha-\sigma}$
changes we have, uniformly on this band,
$$
              |\Delta(g(x)e(\xi x))|\le X^{-\delta/16+o(1)}.   \tag{7}
$$
Restrict $g$ to any subinterval of $D_X$ and extend by zero,
so $J\ll X^{1-\alpha-\sigma}$. The integer average is
$O(J/(X|\xi|))$ by geometric summation. For primes use the
Dirichlet convolution identity of Vaughan at $V=X^{\delta/8}$,
$$
 \Lambda=\Lambda_{\le V}+\mu_{\le V}*\ln
       -\mu_{\le V}*1*\Lambda_{\le V}
       +(\mu_{>V}*1)*\Lambda_{>V}.
$$
Subscripts restrict support. The formula follows by
$1*\Lambda=\ln$ and $\mu*1=1_{\{1\}}$.
The first term vanishes here. For the next two fix the product
$d\le V^2$ of short variables. Since $d|\xi|\le1/2$, the
remaining variable costs $O(J\ln X/(d|\xi|))$ by geometric
summation and partial summation for the logarithm. Thus together
these terms cost at most $X^{o(1)}J/|\xi|$ before normalization.

In the last term both factors vanish on indices at most $V$ and
both have size $X^{o(1)}$ on the relevant range. Split into
$O(\ln^2 X)$ dyadic boxes and interchange the two factors where
needed. Nonempty boxes have $MR\asymp X$, $V/2\le M\le R$.
Take $W=X^{\alpha+4\delta}$ in (6), so $U\ge X^{3\delta/2}$
and $JW/X\ll X^{-6\delta}$. Every term inside the square root
is $O(X^{-\delta/8})$. Hence the $\Lambda$ sum is
$O(X^{1-\delta/16+o(1)})$ on every subinterval. Remove higher
prime powers at cost $O(\sqrt X\ln^2 X)$. Partial summation
against $1/\ln x$ bounds the unweighted sum by the same bound
divided by $\ln X$. Use $P_X\sim X/\ln X$ to obtain (7).

Write $A_H F(x)=H^{-1}\sum_{0\le h<H}F(x+h)$.
The following two conditions suffice for $|\Delta F|=o(1)$
when $|F|\le1$ on the integers of $(X,3X]$.

* At $H=\lfloor X^\delta\rfloor$ one has
  $\lim_{\delta\downarrow0}\limsup_X
  (\mathbb E_P+\mathbb E_I)|F-A_H F|=0$.
* For some fixed $0<\sigma<1-\alpha$, for every
  $\varepsilon,\kappa>0$ and all sufficiently large $X$, there
  is a finite sum
  $P(x)=\sum_j c_j g_j(x)e(\xi_j x)$ with
  $\sum_j|c_j|\le X^\kappa$ and
  $X^{-1}\sum_{X<x\le3X}|F(x)-P(x)|\le\varepsilon$.
  Each $|g_j|\le1$ has at most $X^{1-\alpha-\sigma}$ changes.

To prove this take $L=\lfloor X^{\alpha+2\delta}\rfloor$ and write
$$
 F=(F-A_H F)+A_H(1-A_L)F+A_L A_H F.
$$
For $X+L\le z\le2X$, the prime and integer masses at $z$
after a uniform forward shift by $0,\ldots,L-1$ are
$$
          \frac{\pi(z)-\pi(z-L)}{L P_X},\qquad \frac1X.
$$
Their absolute differences sum to $o(1)$ by (1) and the estimate
for $P_X$. The ends cost $O(L\ln X/X)$. Thus the last term has
$\Delta$ of size $o(1)$ uniformly for $|F|\le1$.

After the shorter shift each point has probability
$O(1/(\delta X))$ by the upper bound in Section 1 at $q=1$.
A further shift preserves that bound. In the middle term replacing
$F$ by $P$ therefore costs $O(\varepsilon/\delta)$. For one summand
freeze $g_j$ at $x$ throughout the averages. There are at most
$X^{1-\alpha-\sigma}(H+L)$ starting points at risk, giving error
$O(X^{2\delta-\sigma}\ln X)$ per unit coefficient. Reduce $\xi_j$
modulo one to $|\xi_j|\le1/2$. The multiplier left by the
averages has modulus at most two. Below the band it is
$O(L|\xi_j|)$, above it $O(1/(H|\xi_j|))$. Both are
$O(X^{-\delta/2})$. Inside use (7). With $\kappa=\delta/32$ the
entire sum contributes $o(1)$. Take the upper limit in $X$,
then send $\varepsilon$ and finally $\delta$ to zero.
This proves the criterion, uniformly for uniform hypotheses.

## 4. Small translations of the actual input

The recurrence preserves positive integers by the assumptions on
$r_j$. We can also apply it to all integers when reading residues.
For a word of departure residues $j_i=T^iz\bmod\ell$ one has
$$
 T^tz=\ell^{-t}m^{J_t(z)}z+U_t,\qquad
 U_t=\sum_{i<t}\ell^{i-t}r_{j_i}m^{J_t(z)-J_{i+1}(z)}.          \tag{8}
$$
This follows by induction. Each length $t$ word specifies one
class modulo $\ell^t$ and conversely. Indeed increasing the input
by $\ell^t$ preserves the first $t$ residues and increases the
next site by the unit $m^{J_t(z)}$ modulo $\ell$. The next digit
therefore gives all extensions once. For a uniform class the
residues are independent and uniform. Then $J_t$ is binomial
with parameters $t,p$, and for some $s\in(0,1]$,
$$
                         \sup_t\mathbb E|U_t|^s<\infty .         \tag{9}
$$
In fact $\mathbb E[(m^{e_j}/\ell)^s]<1$ for small enough $s>0$
by the negative derivative at zero. Use
$U_{t+1}=(m^{e_{j_t}}U_t+r_{j_t})/\ell$ and subadditivity
of the $s$-power.

By [[theory/models_computation/tao_power_rate/L15405_balanced_merging_times_in_general_bases/_index|L15405(a)]], on a uniform residue $z\bmod\ell^u$, for any
integers $d\ge0,B$ and $u\ge1$, with $y=m^dz+B$,
$$
 \Pr\big((T^uy,d+J_u(y))\ne(T^uz,J_u(z))\big)
 \ll \frac{1+d+\sqrt{\ln(2+|B|/(1+m^d))}}{\sqrt u}.            \tag{10}
$$
Here and below the map and certificate are fixed. The compatibility
condition is automatic since $D=1$. Balanced equality persists,
and on equality of adjusted counts the two final sites change
by the same amount under a lift of $z$ by $\ell^u$, by (8).
Thus the test is well defined on a single period.

Take any test of (2) bounded by one and call its value $F(x)$,
extending the last partition interval to $3X$. The size bounds on
each $z_i$ extend with a larger upper constant. Since $\ell^{s_i}$
divides the slope, its first $s_i$ departure residues are fixed.
Write $b_i^0$ for their count. We have $s_i=o(N)$ and
$$
 Y_i(x)=T^{s_i}z_i(x)=a_ix+b_i,\qquad
 a_i=m^{b_i^0}a_i^0=X^{o(1)},\quad \gcd(a_i,\ell)=1,\quad
 Y_i(x)\asymp a_i X .
$$
Indeed (8) has offset $X^{o(1)}$ in this prefix, and both
coefficients are integral. For every positive start the one-step
lower bound $Tz\ge(z-R_0)/\ell$ gives
$$
                    T^u z\ge \ell^{-u}z-R_0/(\ell-1).          \tag{11}
$$

Put $b_*=\lfloor\eta N/4\rfloor$. Throughout the first $s_i+b_*$
steps (11) keeps each row above $K$ and $s_i+b_*<n$ for large $X$.
For $0\le h<H=\lfloor X^\delta\rfloor$ compare $Y_i(x+h)$ and
$Y_i(x)$ using (10) with $d=0$, $B=a_i h$, and $u=b_*$.
Since the slope is a unit, failure occurs on a fraction
$O_\eta(\sqrt\delta)+o(1)$ of classes of $x\bmod\ell^{b_*}$.
Each class has mass $O(\ell^{-b_*})$ in both samples. For primes
apply Section 1 with $Y=X$, $q=\ell^{b_*}$, and $\ln(X/q)\gg\ln X$.
On simultaneous success all records coincide. Crossing a partition
boundary costs at most $O(X^{-\alpha-\eta}H\ln X)$ in probability
under either law. Averaging over $h$ proves the first condition
of Section 3.

## 5. A single interval of digits

Work now only with uniform integers $x$ in $(X,3X]$. Fix one row
$Y=ax+b$ as in Section 4, after the fixed prefix. Put
$$
 \chi=\alpha+\eta/2,\qquad R=\lceil N^{2/3}\rceil,\qquad
 t_*=\chi N/\gamma+O(1),
$$
rounding $t_*$ to a multiple of $\ell$. All the following run
and cell endpoints are multiples of $\ell$ so their mean counts
are integers. A possible centered count $j$ at time $t\le t_*$
gives the site
$$
                       Z(t,j)=\lfloor m^{pt+j}\ell^{-t}Y\rfloor.
$$
At zero use $j=0$ only. At positive run starts, $t/N$ is bounded
away from zero for every fixed choice of the runs.

Set $\beta_0=0$, $\beta_t=R$ for $t>0$ and
$$
 \rho_t=m^{pt-\beta_t}\ell^{-t},\qquad
 \rho_tY=w+v,\quad w\in\mathbb Z,\quad 0\le v<1.
$$
For one run of length $L\le\eta N/8$, we may compare
$w\bmod\ell^L$ with a uniform word and $v$ with an independent
uniform fraction at $t>0$. Precisely, the total variation error
is $o(1)$ when keeping the word and the cell of $v$ in any
partition into $\ell^{o(N)}$ intervals, even one depending on
that word. At $t=0$, $v=0$ and complete periods of $Y$ give error
$O(\ell^L/X)$ for the word.

For $t>0$ add a uniform fraction in $[0,1)$ to $x$. The scaled
variable becomes continuous uniform on an interval of length
$2Xa\rho_t$. Reducing modulo $\ell^L$ costs
$O(\ell^L/(Xa\rho_t))$ in total variation by incomplete periods.
Undoing the perturbation changes a recorded cell only within
$a\rho_t$ of a boundary, including integers. Under the uniform
circle law the chance is $O(a\rho_t\ell^{o(N)})$. Both errors
vanish since $\log_\ell(a\rho_t)=-\gamma t+o(N)$ and
$N-\gamma t\ge(1-\chi)N-O(1)$ with $1-\chi>\eta/2$.
We use this comparison separately for each run.

### Updating and rounding a count

Use the update for a run of length $u$ starting at $t$,
$$
 M_{t,u}(j)=j+J_u\big(m^{j+\beta_t}(w\bmod\ell^u)\big)-pu.       \tag{12}
$$
At positive times use it for $|j|\le R$, extending by the identity
elsewhere. Take $u$ and a delay $h$ proportional to $N$, with
$u+h\le\eta N/8$, $t+u\le t_*$. Start with prescribed
$j=O(\sqrt N)$ and set $y=M_{t,u}(j)$, $z=Z(t,j)$.
On a chosen range of $y$, round it to an integer $j'=j'(y)$
with $|j'-y|\le A=O(\sqrt N)$. Alternatively hold $j'=j$
on the entire range of outputs and take $A=\sqrt u$ in the
estimate below. Set $z'=Z(t+u,j')$.

The probability that $y$ is in the range but either equality
$$
 T^{u+h}z=T^h z',\qquad
 j+J_{u+h}(z)=pu+j'+J_h(z')                                     \tag{13}
$$
fails is $O((1+A)/\sqrt h)+o(1)$.
To prove this, first use the comparison law for $u+h$ digits.
Given $v$,
$$
 z=m^{j+\beta_t}w+I,\qquad
 I=\lfloor m^{j+\beta_t}v\rfloor,\qquad
 v_1=m^{j+\beta_t}v-I.
$$
The multiplier is a unit. By (10) with shift $I$, the count
$b_1=J_u(z)$ agrees with the count in (12) except with probability
$O(\sqrt{(1+R)/u})=o(1)$. Also $b_1$ has the binomial law,
so $|b_1-pu|>R$ costs $o(1)$ by its variance.

On count agreement and the retained range put
$k=b_1-pu+j-j'$ and $P=m^{pu+j'-j}\ell^{-u}$.
Here $j'=O(R)$, so $P<1$ for large $X$. Writing
$z'=P(z+v_1)-v_2$ with $0\le v_2<1$, we obtain
$$
 T^uz-m^kz'=U_u+m^k(v_2-Pv_1),\qquad
 \frac{|T^uz-m^kz'|}{1+m^k}\le |U_u|+1.
$$
Given $v$ and the first $u$ digits of $w$, these counts, the
rounding, and both fractions are fixed. Indeed the slopes of
$T^uz$ and $z'$ in the unread quotient are
$m^{b_1+j+\beta_t}$ and $m^{pu+j'+\beta_t}$, respectively,
both integral units. Put the higher exponent second in (10).
The gap is $|k|$, the intercept is integral, and its normalized
magnitude is the displayed ratio even after exchanging the sites.
The next $h$ digits are fresh. Balanced equality gives (13).
The gap is at most $A$ in the rounded case and has mean at most
$\sqrt u$ before restriction in the holding case. The logarithmic
term has bounded mean by (9). Integrate these bounds over all
prefixes, retaining the indicated event.

Finally, per word the first floor needs at most $1+m^{2R}$
pieces in $v$. On each retained piece the next floor adds at
most one cut since $P<1$. Replacing $w$ by $w+\ell^{u+h}$
leaves all tested counts unchanged and, when the adjusted counts
agree, changes both final sites by the same amount. Thus the
success test uses only the indicated word and cuts, so the
comparison transfers it to the actual integers.

## 6. Projection onto a small number of cells

Take a positive-time run of length $u\asymp N$ at most $\eta N/8$.
Divide it into a fixed number $M$ of cells of lengths $u/M+O(1)$.
For the cell starting $a'$ steps into the run and of length $b'$,
use the word
$$
   \lfloor m^{pa'}\ell^{-a'}(w+v)\rfloor\bmod\ell^{b'}.           \tag{14}
$$
This is the word in (12) at its own start. For fixed $v$ the list
of cell words is a permutation of the run word. After the first
$a'$ digits are given, the next cell is the unread quotient times
the unit $m^{pa'}$ plus a fixed integer, reduced modulo $\ell^{b'}$.
The cell words are therefore independent under the comparison law.
At each boundary (14) costs at most one cut in $v$ per run word
because $m^{pa'}\ell^{-a'}\le1$.

Let $G$ be any function of (12) of modulus at most one for prescribed
$j=O(\sqrt N)$. We approximate $G$ by a sum $Q$ of at most $3^M$
terms, each bounded by one and each depending on at most $M^{3/4}$
cell words, so that
$$
                  \mathbb E_x |G-Q|\ll M^{-1/8}+o_M(1).        \tag{15}
$$
The leading constant is independent of $M$. Here $o_M(1)$ tends
to zero for each fixed $M$ as $X$ increases.

First, under the comparison law, replace (12) by the composition
of cell updates. The outputs agree except with probability
$o_M(1)$, even for an initial $|j|\le R/4$. Indeed follow the
orbit from $m^{j+R}w$. At a boundary $a'$ let $b_1$ be its count,
$U$ its offset, and $j_{a'}=j+b_1-pa'$. Except with probability
$o_M(1)$ all boundaries have $|j_{a'}|\le R/2$ and
$|U|\le N^{4/s}$ by the binomial variance and (9). At each
boundary compare its actual site with
$$
        m^{j_{a'}+R}\lfloor m^{pa'}\ell^{-a'}(w+v)\rfloor.
$$
Given $v$ and the prefix they have the same unit slope in the
unread quotient. They differ by at most $|U|+m^{j_{a'}+R}$
by (8) and $m^{pa'}\ell^{-a'}\le1$. The local bounds use only
the prefix. By (10) failure to agree in count across the next
cell on those bounds costs $O(\sqrt{(1+R)/b'})=o_M(1)$.
Summing over cells proves the assertion by induction on the
successive updates.

For any nonempty suffix of total length $u'$ the composed updates
from deterministic inputs $|j_1|,|j_2|\le R/4$ therefore disagree
with probability at most
$$
                   O((1+|j_1-j_2|)/\sqrt{u'})+o_M(1).           \tag{16}
$$
Generate that group of independent words by (14) from a fresh run
word and fraction. Replace the two compositions by whole-run
updates and use (10) with gap $|j_1-j_2|$ and zero intercept.
The initial powers of $m$ are units and equality of adjusted
counts is exactly equality of the two centered outputs.

Let $F$ be the composed test on the independent cell words, and
$F^{(i)}$ its value on resampling the $i$th word independently.
For either copy the centered counts are a martingale with
conditional variance per increment at most the cell length, also
with the identity extension. Stop when the absolute displacement
from $j=O(\sqrt N)$ first reaches or exceeds $R/8$, or at the end.
The expected squared displacement at that time is at most $u$ by
summing the conditional variances before stopping. Thus the chance
of leaving $[-R/4,R/4]$ is $O(u/R^2)=o(1)$. The expected absolute
gap immediately after resampling is $O(\sqrt{u/M})$. The suffix
is independent of the resulting two counts. By (16) the chance
of different outputs for $i<M$ is $O((M-i)^{-1/2})+o_M(1)$.
For the last cell use one. Thus
$$
                 \sum_{i=1}^M\mathbb E|F-F^{(i)}|^2
                         \ll\sqrt M+o_M(1).
$$

Let $E_i$ average just coordinate $i$. The commuting orthogonal
projections give
$$
 F=\sum_{S\subseteq\{1,\ldots,M\}}F_S,\qquad
 F_S=\prod_{i\in S}(1-E_i)\prod_{i\notin S}E_iF .
$$
Terms with different $S$ are orthogonal by averaging a coordinate
in their symmetric difference. The resampling sum equals
$2\sum_S|S|\|F_S\|_2^2$, since the contribution of $i$ is twice
the mean conditional variance with all other words fixed.
Discard $|S|>M^{3/4}$. The discarded squared norm is
$O(M^{-1/4})+o_M(1)$. Expanding the retained factors $1-E_i$
uses at most $\sum_S 2^{|S|}=3^M$ signed averages as required.
This proves (15) by Cauchy–Schwarz and the composition estimate.
The error is bounded at fixed $M$ and uses only the run word
and cuts in (14), giving (15) for actual $x$ by Section 5.

## 7. A finite approximation of the joint test

In one row interpret $(t,j)$ as starting the exact orbit at
$Z(t,j)$ at date $s_i+t$ with count $b_i^0+pt+j$, assuming no
earlier entry. Use a fixed default for any invalid record.
The initial $(0,0)$ gives the true record by Section 4.

Take $h=\eta N/64+O(1)$, a multiple of $\ell$.
Hold $j=0$ through an initial run of length $\tau_0N+O(1)$
for small fixed $0<\tau_0<\eta/32$. Divide the remaining time
through $t_*$ into a fixed number of nearly equal runs of lengths
$u<\eta N/32$, rounding endpoints as in Section 5. We can fix
the number independently of $\tau_0$ since $t_*/N$ tends to
$\chi/\gamma>\eta/2$. On each remaining run apply (12), then
round to a finite grid of integers of size $O(\sqrt N)$ in
absolute value, choosing a default grid point outside a covered
range. The cardinality of each grid will be bounded independently
of $X$.

Every such starting site is at least $X^{1-\chi-o(1)}$.
By (11) the two paths compared in (13) remain above $K$ through
the common date $s_i+t+u+h$ since $u+h\le\eta N/8$ and
$1-\chi=1-\alpha-\eta/2$. That date is below $n$ for large $X$
as $s_i+t_*+h\le(\chi/\gamma+\eta/64+o(1))N$.
Consequently on (13) the records read at the two nodes are
identical, even if the orbit never enters. The delay $h$ only
checks equality. The next run starts at $t+u$. Equality of
successive records composes even for overlapping checks.

For any fixed error budget choose $\tau_0$ first to make the
initial holding error small by (13), of order
$O(\sqrt{\tau_0/\eta})+o(1)$. For each later run the possible
input counts form an already fixed finite list. For each such
input (12) has a centered binomial increment under the comparison
law. Take the covered range wide enough in units of $\sqrt N$
to make its tail as small as needed. If the grid has rounding
error at most $\lambda\sqrt N+1$, the covered error is
$O(\lambda/\sqrt\eta)+o(1)$. Choose $\lambda$ small enough
after fixing the input list, and the next grid can still have
bounded cardinality. Sum over every possible input at each
stage and every row. These are unconditional estimates, so they
apply without any independence across runs or rows. The rounded
terminal records thus give arbitrarily small error in mean for
a bounded test.

### The cost of the approximation

Expand over tuples of grid histories. Each term is a product of
transition indicators $G_b$ for prescribed inputs and outputs
and a terminal factor $g(x)$ bounded by one. The number of
terms is bounded independently of $X$. For fixed terminal
counts the terminal sites are nondecreasing integer functions
of $x$, each of range contained in $[0,X^{1-\chi+o(1)}]$.
The terminal factor uses only these sites and the interval
label. Even for an arbitrary test of later behavior, the number
of changes is at most
$$
         X^{1-\alpha-\eta}+rX^{1-\chi+o(1)}
                         \le X^{1-\alpha-\eta/3}.
$$
Changes add because all rows are functions of one ordered variable.

Choose a fixed order of the retained runs of all rows. For
each $G_b$ apply (15) with its own number $M_b$ of cells.
Telescoping the product bounds its mean absolute error, also
with $g$ present, by
$$
      \sum_b 3^{\sum_{a<b}M_a}\big(O(M_b^{-1/8})+o_{M_b}(1)\big).
$$
Choose $M_b$ successively, accounting for earlier factors and
all histories. We may make this error arbitrarily small while
also imposing $\sum_b M_b^{-1/4}<\kappa/2$. All choices precede
the limit in $X$.

In each resulting product the selected cell words have total
length at most $N\sum_b M_b^{-1/4}+O(1)$ since each retained run
has length less than $N$. For a selected cell starting at date
$t>0$ after removal of the fixed prefix, of length $u$, equation
(14) shows that prescribing its word is an interval test on
$$
                  m^{pt-R}(a_ix+b_i)\pmod{\ell^{t+u}}.
$$
Indeed it specifies the quotient after division of the least
nonnegative residue by $\ell^t$, rounded down. The exponent
$pt-R$ is nonnegative for large $X$ by the initial omission.

On a cyclic group of order $q$ the absolute sum of normalized
Fourier coefficients of an interval is $O(1+\ln q)$. The
coefficient at $1\le k<q$ has modulus at most
$1/(2\min(k,q-k))$ by geometric summation. Integral affine
substitution preserves the upper bound, and products multiply
the bounds. Expand over all assignments of selected words.
There are at most $X^{\kappa/2+o(1)}$ assignments and a fixed
number of logarithmic factors, since $\ln q=O(N)$ at every
cell. Including the fixed number of signed averages and histories
still costs at most $X^\kappa$ for large $X$. Keep $g(x)$ as
the step multiplier.

This proves the second condition of Section 3 with
$\sigma=\eta/3$. The factor two between our mean on $(X,3X]$
and that condition is absorbed by choosing the error budget
smaller. Section 3 now proves (2), uniformly even for tests
depending on $X$.

## 8. Sets invariant above the cutoff

For an indicator satisfying $1_E(z)=1_E(Tz)$ above $K$, read
its value at the first entrance site if entrance is before
$n$ and at the date-$n$ site otherwise. Thus the single row
$z=x$ gives the comparison on $D_X$.

To obtain (3) apply (2) with $\eta/2$ on any fixed number of
successive dyadic intervals below $X$. The original cutoff
is allowed on all of them for sufficiently large $X$. Rounding
endpoints affects only boundedly many integers. By Section 1
the prime and integer weights of each interval have the same
limit. The remaining initial fraction can be made arbitrarily
small in both laws. All bounds are uniform in $E$.
