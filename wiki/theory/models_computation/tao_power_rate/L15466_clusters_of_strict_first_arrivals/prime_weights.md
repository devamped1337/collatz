---
name: theory/models_computation/tao_power_rate/L15466_clusters_of_strict_first_arrivals/prime_weights
desc: |
  Under a primitive character estimate, compare a fixed
  number of late orbit records under several sieve measures.
  Keep constants uniform in the number of prime tests.
tags: []
sources: []
created: 2026-12-26T08:23:12Z
updated: 2026-12-26T08:23:12Z
---

# theory/models_computation/tao_power_rate/L15466_clusters_of_strict_first_arrivals/prime_weights

***

We give the prime comparison used in
[[theory/models_computation/tao_power_rate/L15466_clusters_of_strict_first_arrivals/_index|L15466]]. Assume (P) there. The comparison
concerns individual prime restrictions on a common square
weight. It requires no simultaneous prime asymptotic.

## 1. Data and bounds

Fix $0<d_0\le1$. Write $X$ for a large integer,
$\mathcal D=(X,2X]\cap\mathbb Z$, $N=\log_2 X$,
$\gamma=1-(\log_2 3)/2$. Choose
$$
 \beta=c_*d_0^2,\qquad \delta=\beta/100,\qquad
 \xi_0=\delta/10000,\qquad R_*=X^{\xi_0}
$$
with $c_*>0$ a sufficiently small absolute constant.
Take the omission $p_0$ in (P), dropping it from all
products if absent or larger than $X^{10\beta}$.

Take $2\le k\le(\ln X)^{1/5}$ forms $L_i(u)=a_i u+b_i$
with positive even slopes supported on two and three,
nonnegative intercepts, $(a_i,b_i)=1$ and
$a_i,b_i\le X^{o(1)}$. Let $W=X^{o(1)}$ be squarefree
and odd, divisible by all odd primes through
$w=(\ln X)^{3/5}$ except $p_0$, and prime to $p_0$.
Fix $\rho\bmod W$ with $(L_i(\rho),W)=1$ for every $i$.
Require distinct roots of all forms modulo every prime
outside $2Wp_0$.

There are nonnegative weights $v(u)$ for $u\in\mathcal D$,
used on $u\equiv\rho\bmod W$ only. Write $V$ for their
sum there, $V_i$ for the sum with $L_i(u)$ prime, and
$\nu,\nu_i$ for the corresponding probability laws after
normalization. They satisfy
$$
 V\ge X^{1-o(1)},\qquad
 V_i/V\gg \xi_0\frac{\ln k}{k},\qquad
 \sum_{u\equiv\rho\bmod W}v(u)^2\le X^{1+o(1)},\qquad
 \max_u \nu_i(u)\le X^{-1+2\xi_0+o(1)} .                       \tag{1}
$$
Here and below sums are on $\mathcal D$ unless specified.
Every binary class modulo $2^{\lfloor N/3\rfloor}$ has
probability $O(2^{-\lfloor N/3\rfloor})$ under either law.

Use up to three rows $z=gu+b$ with $g$ a positive odd
integer, $b$ a nonnegative integer, $g,b\le X^{o(1)}$.
For each record $T^{n_*}z,J_{n_*}(z)$ and the date, site
and odd count at first entry into $[1,y]$, with one symbol
for no entry. Here $y$ is fixed and
$n_*=\lceil(1-\beta/2)N/\gamma\rceil$. Allow also the label
of $u$ in a partition into $X^{o(1)}$ intervals. For any
function $F$ of these data in $[0,1]$ of ordinary mean
$d=X^{-1}\sum F(u)\ge d_0$ we have
$$
                    \mathbb E_{\nu_i} F\ge d/2,\qquad
                    \mathbb E_\nu F\le 2d .                    \tag{2}
$$
All bounds are uniform with the indicated fixed parameters
and prescribed subpower bounds. In particular one may vary
the test with $i$.

For a common indicator $F$, (1)–(2) give at least
$X^{1-o(1)}$ inputs passing it with
$\gg d_0^2\ln k$ prime forms. Indeed integrate $F$ times
the number of prime forms against $\nu$. The result is
$\gg d\xi_0\ln k$, while $F$ has mass at most $2d$.
Inputs with fewer than a suitably small multiple of
$\xi_0\ln k$ primes supply at most half this result. The
rest have $\nu$-mass $\gg d\xi_0(\ln k)/k$. Apply
Cauchy–Schwarz and the second moment in (1).

## 2. Two expectations of the square

Put
$$
 \lambda=\frac{\varphi(2W)}{2W},\qquad
 \lambda'=\frac{\varphi(2Wp_0)}{2Wp_0},\qquad
 \mathcal P=\{p\le R_*:p\nmid2Wp_0\},
$$
where $\varphi$ is Euler's totient and $p$ always denotes
a prime. For $p\in\mathcal P$ use
$$
 B_{j,p}=\frac{1-p{\bf1}_{p\mid L_j(u)}}{p-1},\qquad
 A=100k\ln(2k),\qquad f(t)=(1+At)^{-1}.
$$
Over tuples of squarefree pairwise coprime $r_j$ supported
on $\mathcal P$ with $\prod_j r_j\le R_*$ set
$$
 S=\sum_{\mathbf r}\prod_j\left(
       f(\ln r_j/\ln R_*)\prod_{p\mid r_j}B_{j,p}\right),\qquad v=S^2 .
$$
For $v_i$ replace every $B_{i,p}$ by $1/(p-1)$ before
squaring, giving $v_i=v$ when $L_i$ is prime on $\mathcal D$.

Independently at each $p\in\mathcal P$ take a uniform
residue of $u$. Write $M$ for the expectation of $v$
and $M_i$ for that of $v_i$ conditioned to avoid the
root of $L_i$ everywhere. We claim
$$
             M,M_i\ge1,\qquad
             M_i/M\gg\lambda\ln R_*\frac{\ln k}k .              \tag{3}
$$

Expand both copies of $S$. The array at $p$ gives the
expectation of the product of the selected $B$ factors,
indexed by the two vectors of exponents of $p$, with zero
on unsupported vectors. In the ordinary model omission
by both gives one, single selection gives zero, selection
twice at the same index gives $1/(p-1)$ and two different
indices give $-1/(p-1)^2$. Compare the array with one
allowing an arbitrary common exponent $e_j\ge0$ in the
two copies at each $j$, of weight $\prod_j p^{-e_j}$.
The sum of absolute differences is $O(k^2/p^2)$. Indeed
the terms of total degree at least two in this comparison
array sum to $(1-1/p)^{-k}-1-k/p=O(k^2/p^2)$.

For the conditioned array allow **two independent**
exponents at $i$, again with weight $p^{-e}$ per free
exponent, and common exponents elsewhere. Among $p-1$
allowed residues, a root at $j\ne i$ has probability
$1/(p-1)$. A single selection at $i$ gives $1/(p-1)$,
one at $j\ne i$ gives $-1/(p-1)^2$ and a double selection
at $j\ne i$ gives $1/p+O(p^{-2})$. All other nonconstant
terms are $O(p^{-2})$. The same error bound follows with
$k+1$ free exponents.

In either product of arrays expand each factor as comparison
array plus signed difference. For terms using differences
take absolute values and drop those primes from the test
formed by the $f$ factors and the two cutoffs. This can
only increase the test. Sum freely over the dropped exponents.
The remaining comparison sum is at most the full one, by
including the missing primes with exponent zero. Thus the
relative error is at most $\exp(O(k^2/w))-1=o(1)$.

Put
$$
 H_j=\sum_{\substack{a\le R_*\\(a,2Wp_0)=1}}
                     f(\ln a/\ln R_*)^j/a \qquad(j=1,2).
$$
The unweighted harmonic sum through $Y\le R_*$, $Y\ge1$,
is $\lambda'\ln Y+O((\ln\ln X)^2)$. Indeed inclusion
and exclusion costs at most a constant times
$\sum_{b\mid 2Wp_0}(1+\ln b)/b$, including the missing
$b>Y$. By [[theory/models_computation/tao_power_rate/L15466_clusters_of_strict_first_arrivals/_proof|the elementary estimates (2)]],
$\prod_{p\mid2Wp_0}(1+1/p)\ll\ln\ln X$ and
$\sum_{p\mid2Wp_0}(\ln p)/p\ll\ln\ln X$. Split at
$(\ln X)^2$ and use $\ln(2Wp_0)=O(\ln X)$ above that.
Likewise $\lambda'\asymp\lambda\gg1/\ln\ln X$.
Partial summation, with the same additive error, gives
$$
 H_1\sim\lambda'\ln R_*\frac{\ln(1+A)}{A},\qquad
 H_2\sim\lambda'\ln R_*\frac1{1+A}.
$$
Both main terms dominate the error uniformly.

Before the product cutoffs, keeping each coordinate at
most $R_*$, the sums are $H_2^k$ and $H_2^{k-1}H_1^2$.
Under normalized $H_2$ weights the mean of
$\ln a/\ln R_*$ is at most $H_1/(A H_2)$. Multiplying
by $k$ gives less than $1/4$ for large $X$, by the choice
of $A$. Thus the sum of the common coordinates is at
most $1/2$ with probability at least $1/2$. Independently,
each free $H_1$ coordinate is at most $1/2$ with probability
bounded below, by the same partial summation through
$\sqrt{R_*}$. So each cutoff sum retains a fixed fraction.
Now $H_2\to\infty$ and $H_1^2/H_2\gg
\lambda\ln R_*(\ln k)/k$, proving (3).

## 3. Counting the weights in progressions

Expand $v$ or $v_i$ in divisibility indicators. Each
nonzero monomial selects one residue modulo a squarefree
$D\le R_*^2$ supported on $\mathcal P$. The sum of absolute
coefficients is $\le R_*^2 X^{o(1)}$. Indeed for one copy
it is bounded by
$$
       \sum_{r\le R_*}\mu(r)^2(3k)^{\omega(r)}
            \le R_*\prod_{p\le R_*}(1+3k/p)=R_*X^{o(1)},
$$
where $\mu$ is the Möbius function and $\omega$ counts
distinct prime factors. For $v^2$ use $R_*^4 X^{o(1)}$.
In the independent model,
$$
 \mathbb E v^2\le\prod_{p\in\mathcal P}
         \mathbb E(1+\textstyle\sum_j|B_{j,p}|)^4\le X^{o(1)} .
$$
Each expectation is $1+O(k/p)$, since at most one root
can occur and $k/p=o(1)$. Counting each residue with
error at most one gives
$$
        V\sim XM/W,\qquad \sum_{u\equiv\rho\bmod W}v(u)^2
                                   \le X^{1+o(1)} .
$$
The same count for $v$ on a binary class modulo
$2^m$, $m=\lfloor N/3\rfloor$, has main term $XM/(W2^m)$
and error at most $R_*^2 X^{o(1)}$. For an interval of
length at least $H=\lfloor X^\delta\rfloor$ within
$\mathcal D$, replace $X/2^m$ by its length. These give
the binary bound for $\nu$ and relative $o(1)$ error
from uniform mass on all such intervals.

## 4. The prime mass on long intervals

For $I\subset(X,2X]$ of length $sX$, $s\ge X^{-2\beta}$,
put $Y=a_i X$, $B=a_iW$. We claim
$$
 \sum_{\substack{u\in I,\ u\equiv\rho\bmod W\\L_i(u)\ {\rm prime}}}v(u)
       =(1+\theta_I)\frac{sY M_i}{\varphi(B)\ln Y},
                         \qquad|\theta_I|\le1/20 .              \tag{4}
$$
Use intervals open on the left and closed on the right.
For either function in (P) set
$\Psi(a)=\psi((a/Y-t)/s)$ with
$t=\inf I/X+b_i/Y$. Here $1\le t\le3-s$, $X\le Y\le X^2$
for large $X$.

Expand $v_i$ as $\sum_j c_j{\bf1}_{u\equiv r_j\bmod D_j}$.
Together with $\rho\bmod W$, each term selects a reduced
class $s_j\bmod BD_j$ on $a=L_i(u)$. Indeed $L_i(u)$
is a unit modulo $B$, and at every prime of $D_j$ the
root of another form excludes that of $L_i$. By character
orthogonality and induction from primitive characters,
on the full support of $\Psi$ we have
$$
 \begin{aligned}
 \sum_{u\equiv\rho\bmod W}v_i(u)\Lambda(L_i(u))\Psi(L_i(u))
 &=\frac1{\varphi(B)}\sum_{\chi\ {\rm primitive}}
             C_i(\chi)\sum_{a\ge1}\Lambda(a)\chi(a)\Psi(a)
                         +O(R_*^2 X^{o(1)}),\\
 C_i(\chi)&=\sum_{j:\,{\rm cond}(\chi)\mid BD_j}
               \frac{c_j\overline{\chi}(s_j)}{\varphi(D_j)} .
 \end{aligned}
$$
The inducing error comes from powers of primes dividing
the modulus, $O(\ln^2 X)$ per monomial after averaging
over characters. All conductors used are at most
$BR_*^2\le X^{10\beta}$ and prime to $p_0$.

For each occurring character, $C_i(\chi)$ is the expectation
of $v_i\overline{\chi}(L_i)$ under the conditioning of
Section 2, with $L_i$ fixed modulo $B$ by the progression.
Indeed at each conductor prime outside $B$ the component of
the character is nonprincipal and $L_i$ is uniform among
units. Omitting that prime from a monomial gives expectation
zero. If every such prime occurs, the indicator fixes the
character and has probability $1/\varphi(D_j)$. Hence
$$
                    C_i(1)=M_i,\qquad |C_i(\chi)|\le M_i
$$
by nonnegativity. Applying (P) **after** this grouping
gives main term $sY M_i\int\psi/\varphi(B)$ with error at
most $(1/100+o(1))sY M_i/\varphi(B)$.
Proper powers cost $O(R_*^2 Y^{1/2}X^{o(1)})$, negligible
here. On the primes in the support $v_i=v$ and
$\ln a=\ln Y+O(1)$. The smooth upper and lower bounds
therefore give (4).

Since $\varphi(B)/B=\lambda$, the full interval and (3)
give $V_i/V$ in (1). In particular $V_i\ge X^{1-o(1)}$.
The expansion bound for $v$ now gives the point mass bound
in (1). Each full interval inside $\mathcal D$ of length
$L=\lfloor X^{1-\beta+2\delta}\rfloor$ has $\nu_i$-mass
between $0.8L/X$ and $2L/X$.

## 5. Short intervals and binary classes

We show
$$
       \nu_i(u\equiv a\bmod 2^m)\ll 2^{-m},\qquad
                \nu_i(I_H)\ll H/(\delta X)                      \tag{5}
$$
for intervals $I_H$ of length $H$. Extend partial intervals
to full length. The constants are absolute.

Restrict the progression modulo $W$ by one of the two
conditions. Let $B_0$ be the number of remaining terms.
Set $Z=X^{1/1000}$ for the binary class and $Z=X^{\delta/1000}$
for the interval, so $Z\ge R_*$. At primes $p\le Z$
outside $2Wp_0$ sieve out the root of $L_i$ using the
nonnegative upper truncations in
[[theory/models_computation/tao_power_rate/L15466_clusters_of_strict_first_arrivals/_proof|Section 2 of the proof]], with degree
$2(j+2)$ in band $j$. The product has coefficient sum
at most $Z^{12}$, since its terms correspond to distinct
squarefree products bounded by
$Z^{\sum_{j\ge0}2(j+2)2^{-j}}$. Multiply by $v_i$.
Counting on the progression gives $B_0$ times the
unconditioned independent expectation, with error bounded
by $R_*^2 Z^{12}X^{o(1)}$. Here independent residues are
used at all the sieving primes.

To bound the expectation, condition at each prime through
$R_*$ on the root indicators of all forms other than $i$.
This fixes the nonnegative $v_i$. The remaining root tests
for $i$ are independent, with probabilities zero,
$1/(p-k+1)$ or $1/p$, at most $2/p$. In each band the
sum is bounded absolutely by the elementary prime estimates.
The true avoidance probability is bounded below absolutely,
and the expected upper truncation differs from it by at most
$C^{2(j+2)+1}/(2(j+2)+1)!$ by the first omitted sum.
Thus the ratio of upper to true joint probabilities is
bounded by an absolute constant. This still holds after
multiplication by $v_i$ and removal of the conditioning.
The expectation with true avoidance equals
$$
      M_i\prod_{\substack{p\le Z\\p\nmid 2Wp_0}}(1-1/p)
                           \ll M_i/(\lambda\ln Z).
$$
The counting error is negligible since $B_0\ge X^{1/2}$
or $B_0\ge X^{\delta/2}$ respectively. Divide by (4) on
the full interval to obtain (5).

## 6. Cancellation in the middle frequency range

Write $e(t)=\exp(2\pi it)$, $\sigma=\beta/6$ and take
$|G|\le1$ on $\mathcal D$ with at most $X^{\beta-\sigma}$
changes. We claim
$$
   |\mathbb E_{\nu_i}G(u)e(\xi u)|\ll X^{-\delta/40}
    \quad\text{if}\quad
        X^{-1+\beta-5\delta/2}\le|\xi|\le X^{-\delta/2}.         \tag{6}
$$
Use the expansion of $v_i$ as for (4). For one term the
prime variable $a=L_i(u)$ is restricted to a reduced
class modulo $q=a_i W D_j\le X^{3\xi_0}$ in the interval
$(Y+b_i,2Y+b_i]$. The frequency is $\xi'=\xi/a_i$
up to a constant phase. Extend $G$ by constant steps to
the integer $a$ variable and cut to any subinterval, so
there are $J\ll X^{\beta-\sigma}$ changes including ends.

First use $\Lambda$ on this class. As in
[[theory/models_computation/tao_power_rate/L15400_prime_orbit_records/_proof|L15400, Sections 2–3]],
take $V_0=X^{\delta/8}$ in Vaughan's identity
$$
 \Lambda=\Lambda_{\le V_0}+\mu_{\le V_0}*\ln
     -\mu_{\le V_0}*1*\Lambda_{\le V_0}
     +(\mu_{> V_0}*1)*\Lambda_{> V_0} .
$$
The first term vanishes. For the next two, fixing the
short product $d\le V_0^2$ leaves one progression of step
$q$ in the long variable, or none if $(d,q)>1$.
Since $qd|\xi'|<1/2$, geometric summation and partial
summation cost $O(J\ln Y/(d|\xi'|))$ there. Summing over
$d$ with the divisor and logarithmic factors, then dividing
by $Y$, gives $X^{-\sigma+5\delta/2+o(1)}$ by
$Y|\xi'|=X|\xi|$.

For the last term expand the residue by characters modulo
$q$, absorbing each character into the two coefficients.
There is no loss in their number since the average has
factor $1/\varphi(q)$. Split into dyadic boxes with smaller
side $M_0\ge V_0/2$ and product of sides comparable to $Y$.
The coefficients are $Y^{o(1)}$ by the elementary divisor
bound used in L15400. Split the product range between
$(Y,2Y]$ and $(2Y,4Y]$. In each use (6) of that proof with
smoothing length $W_0=Y X^{-\beta+4\delta}$, below $Y/4$,
and $U=|\xi'|W_0\ge X^{3\delta/2}$. The resulting bound
after division by $Y$ is
$$
 X^{o(1)}\left(\frac{JW_0}Y+
       \sqrt{|\xi'|+M_0^{-1}+U^{-1}+W_0^{-1}}\right)
                           \le X^{-\delta/16+o(1)} .
$$
The logarithmic number of boxes is absorbed. The bound is
uniform on subintervals, so removing higher prime powers and
then the logarithm by partial summation preserves this bound.
Multiply by $Y R_*^2 X^{o(1)}$ and divide by $V_i$.
Since $Y=X^{1+o(1)}$ and $2\xi_0<\delta/16-\delta/40$,
this proves (6).

## 7. From records to the weighted comparison

Extend the interval label by its final value through $3X$.
Write $A_s F(u)=s^{-1}\sum_{0\le t<s} F(u+t)$. For either
law $\pi=\nu,\nu_i$,
$$
                 \mathbb E_\pi|F-A_H F|\ll\sqrt\delta+o(1).     \tag{7}
$$
Indeed, for each row compare $gu+b$ with its shift by $gt$
through date $m$. Neither can have entered the fixed cutoff
since $2^{-m}X\to\infty$. Agreement in site and count at
$m$ preserves the record. Failure depends only on the low
$m$ bits, by the word identity since equal counts give
equal slopes. The odd $g$ permutes the residues. Thus (5)
and [[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
give loss $O((1+\sqrt{\ln(2+gH)})/\sqrt m)$ per row.
Interval label changes cost $O(X^{o(1)}H/(\delta X))$ by
the short interval bounds. All constants in (7) are absolute.
By Section 3 the law $\nu$ after this shift has mass
$(1+o(1))/X$ at each interior point and at most
$(1+o(1))/X$ elsewhere. Hence $\mathbb E_\nu F\le
d+O(\sqrt\delta)+o(1)$.

For the prime law we show
$$
                 \mathbb E_{\nu_i} A_H(1-A_L) F=o(1).           \tag{8}
$$
Use the finite approximation in Section 7 of the proof of
L15400 with $\alpha=1-\beta$, $\eta=\beta/2$, in the
ordinary shortcut case. This step only uses estimates
on integer rows. Here $n_*$ meets the required lower bound,
the cutoff and interval count are at most $X^{\beta/2}$,
and $gu+b$ is between $gX$ and $4gX$ throughout. For any
fixed $\epsilon'>0$ we therefore have an approximation
on $(X,3X]$ of summed absolute error at most $\epsilon' X$,
$$
              \sum_j c_j G_j(u)e(\xi_j u),\qquad
                     \sum_j|c_j|\le X^{\delta/100}
$$
with $|G_j|\le1$ and at most $X^{\beta-\sigma}$ changes
per multiplier.

After the short shift the mass at each point is
$O(1/(\delta X))$ by (5), and the further shift preserves
this bound. Replacement in (8) thus costs $O(\epsilon'/\delta)$.
Holding each $G_j$ fixed at $u$ through both averages costs
$O(X^{\beta-\sigma} L/X)$ per unit coefficient by (4),
since only inputs within $L+H$ before a change matter.
Reduce the frequency modulo one to $|\xi_j|\le1/2$.
Below the range in (6) the long difference contributes
$O(L|\xi_j|)$ and above it the short average contributes
$O(1/(H|\xi_j|))$. Both are $O(X^{-\delta/2})$ in their
respective ranges. Within the range use (6). These errors
tend to zero after the coefficient cost. Let
$\epsilon'\downarrow0$ to prove (8).

Finally (4) gives mass at least $0.8/X$ per point of
$[X+2L,2X-2L]$ after both shifts. Thus
$\mathbb E_{\nu_i}A_H A_L F\ge0.8d-o(1)$. Combining
with (7)–(8) proves (2) by choosing $c_*$ small enough
that the short shift loss is at most $d_0/4$ for large $X$.
