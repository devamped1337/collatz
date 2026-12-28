---
name: theory/models_computation/tao_power_rate/L15442_ternary_poisson_equation/_proof
desc: |
  Recover the integer recurrence by lifting one cylinder.
  Construct the inverse by centered sums, then remove the
  remaining functional by averaging the absolute value of
  each iterated test over its full period.
tags: []
sources: []
created: 2026-12-26T08:36:06Z
updated: 2026-12-26T08:36:06Z
---

# theory/models_computation/tao_power_rate/L15442_ternary_poisson_equation/_proof

***

We use the notation of the [[theory/models_computation/tao_power_rate/L15442_ternary_poisson_equation/_index|statement]].
The first-visit and tilted-minimum laws give the means.
The comparison of a prescribed starting class with all
starts gives convergence and uniqueness.

## 1. The locally constant part and the integer limit

A function of depth $s$ is constant modulo $3^s$.
The operator $P$ preserves this space. The operator $K$
increases depth by at most one. Changing Haar variables gives
$$
 H(gK\phi)=H((Pg)\phi),\qquad H(K\phi)=H(\phi).
$$
Indeed $x\mapsto(3x+1)/2$ maps Haar probability to uniform
probability on the class $2\bmod3$.

In $n$ fair affine steps read the bits in reverse order.
If their ones have positions $s_1<\cdots<s_j$, the endpoint is
$$
             3^j2^{-n}x+\sum_{l=1}^j3^{l-1}2^{-s_l}.
$$
Extend these reversed bits by fresh fair bits. At depth $s$
the endpoint agrees with the infinite sum once $j\ge s$.
For fixed $s$ the probability of $j<s$ decays exponentially.
Thus $P^nh\to\nu(h)$ uniformly and exponentially. The sum of
$P^nh-\nu(h)$ over $n\ge0$ solves the equation for $g$ in (4).
Subtract its Haar mean. Any locally constant difference fixed
by $P$ is constant by the same convergence, proving uniqueness.

The cylinder tables are consistent by addition under lifting.
For $q=3^r$ and $1\le i\le q$, (2) gives
$$
 U_r(i)-U_{r+1}(i)
 =U_{r+1}(i+q)+U_{r+1}(i+2q)=O((1+r)^A/q).
$$
Both new representatives exceed $q$, including when $i=q$.
Sum at the same $i$ over all further lifts. The geometric
tail with its polynomial factor gives
$$
 w(i)=\lim_{s\to\infty}U_s(i),\quad |w(i)|\le C/i,\quad
 |U_r(i)-w(i)|\ll (1+r)^A/q.                                   \tag{8}
$$

Fix a positive integer $x$ and use its class modulo $q>x$
as the test in (1). The two terms from $K$ give
$U_r(x/2)/2$ and $3U_{r+1}((3x+1)/2)/2$ by modular division.
For odd $x$ the first subscript is $(x+q)/2$. For even $x$
the second is $(3x+1+3q)/2$. These entries tend to zero.
The other subscript is $Tx$. The Haar term tends to zero
and the absolutely summable sequence contributes $\sigma(x)$
in the limit. This proves the first line of (3).

## 2. Means of functions with small changes

For any bounded real $f$ suppose
$$
                   |f(x)-f(Tx)|\le L/x .                        \tag{9}
$$
This holds for $f(x)=xw(x)$ under the first line of (3), since
$f(x)-d(x)f(Tx)=x\sigma(x)$ and $1-d(x)\le1/(3x)$.

We first bound the sum of reciprocals on a segment of
consecutive distinct sites. A word of $j$ departure parities
fixes one class modulo $2^j$. Indeed, after fixing a word
with $k$ ones, adding $2^j$ to the start preserves the word
and adds $3^k$ at date $j$, so the next parity splits the
class in two. This proves the assertion by induction.

Among the sites in $[2^j,2^{j+1})$ at most
$2^{j H_2(3/5)}$ have $k\ge3j/5$ in their next $j$ steps.
Here $H_2$ is binary entropy. Each such word has probability
at least $2^{-j H_2(3/5)}$ under bits with success probability
$3/5$. For the other sites the $j$-step endpoint is at most
$3\cdot 3^{3j/5}$, since the linear part is at most $2\cdot3^k$
and the affine offset at most $(3/2)^k-1$ by the formula in
Section 1. On a finite segment discard its final $j$ sites
for this count, or all sites if fewer. The retained endpoints
are distinct. On an infinite segment there is no discard.
The reciprocal sum in this interval is therefore at most
$$
            (99/100)^j+3(97/100)^j+j2^{-j},
$$
using $2^{H_2(3/5)-1}<99/100$ and $3^{3/5}/2<97/100$.
The last term is omitted on an infinite segment. Thus the
tail on sites above $Y$ is $O(Y^{-\delta})$ for an absolute
$\delta>0$. The total on an infinite segment is at most $200$.

Every path either repeats and becomes periodic, or is
distinct and tends to infinity. On an escape (9) and the
reciprocal bound give a limit of $f$ along the path. Denote
it by $v_C$ on its component $C$. On a periodic component
take $v_C$ to be the value at the smallest cycle site.
Define $f_Y$ by the value of $f$ at the first visit to
$[1,Y]$, including time zero, and use $v_C$ on a path with
no visit. Then
$$
          \|f-f_Y\|_\infty\ll L Y^{-\delta}.
$$
Indeed the path before the first visit has distinct sites.
Without a visit use the entire escape, or stop on first
reaching the cycle minimum, again with distinct departures.

Use [[theory/models_computation/tao_power_rate/L14130_first_hits_and_masses_of_tilted_minima/_index|L14130]].
For uniform starts through $X$ the site at the first minimum
of $2^{j/16}T^j x$ has a limiting law in total variation.
It determines the component. Thus the component densities
sum to one. Each is positive. After the first odd departure
all sites are prime to three. The tilted minimum starting
from that successor is odd, since a halving decreases the
tilted value. It is its own first tilted minimum, so the
positive head mass bound applies there.

The same claim gives a total variation limit for the first
site visited in $[1,Y]$, including a symbol for no visit.
Start with $v_{C(x)}$, then for each first site $y$ add
$f(y)-v_{C(y)}$ on its event. This gives $f_Y$.
Thus $f_Y$ has a natural mean, uniformly over bounded
choices of the values at fixed $Y$. The uniform approximation
gives a natural mean $b_f$ for $f$ uniformly on bounded
$\|f\|_\infty,L$. The same decomposition works after applying
a continuous function to the approximant, transforming both
values before subtraction. Uniform continuity on the common
compact range then gives weak convergence for $f$.

## 3. Centered sums and the change of cutoff

Continue with (9). For each $B>1$ choose $\eta>0$ sufficiently
small. Uniformly for odd $q\le X^\eta$, $X\le Z\le2X$ and
any $i$, we have
$$
 \left|\sum_{X<x\le Z} f(x)(q{\bf1}_{x\equiv i\bmod q}-1)\right|
                  \ll_B X(\ln X)^{-B}.                         \tag{10}
$$
Constants here allow fixed bounds on $\|f\|_\infty,L$.
For $t=\lfloor(\log_2 X)/4\rfloor$ the cost of replacing
$f(x)$ by $f(T^t x)$ is at most $L2^t/X$ per site by (9)
and $T^j x\ge2^{-j}x$. The sum of absolute multipliers on
$D$ sites is at most $2D+q$. For $D\ge\sqrt X$ use
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897 (1)]]
with step one, exponent $B$, and $t\ge(\log_2 D)/5$ at
large $X$. Take $\eta$ below half the modulus exponent
there and below $1/2$. Replacing the actual class count by
$D/q$ costs $O(q)$ after scaling. For $D<\sqrt X$ count
sites directly. This proves (10).

Put $w(x)=f(x)/x$. By partial summation a whole or partial
interval $(X,2X]$ now costs $O_B((\ln X)^{-B})$ with the
same multiplier and weight $w$. For $B=3$ sum the resulting
series over successive doublings of $\max(2,q^{1/\eta})$.
The limit defining $W_q(i)$ exists and this tail costs
$O(1/q)$ after removing the factor $q$. Up to that cutoff,
separate $w(i)$, bound later terms in the class by
$\|f\|_\infty/(jq)$ at $i+jq$, and use the harmonic sum for
the centering term. Thus
$$
                   W_q(i)=w(i)+O((1+\ln q)/q).                 \tag{11}
$$
The centered sum in (4) defines a linear functional $U^w$
of total zero since any locally constant test is a finite
combination of class indicators. Adding $gH$ changes each
entry at depth $r$ by at most $\|g\|_\infty/3^r$.

Suppose now that the first line of (3) holds. In the
centered sum for $\phi-K\phi$ the centering cancels. On
positive integers $K\phi(y)=\sum_{Tx=y}a(x)\phi(x)$.
Changing the cutoff in this finite sum gives
$$
 \begin{aligned}
 U^w(\phi-K\phi)
   &=\sum_{x\ge1}\sigma(x)\phi(x)\\
   &\quad+\lim_{R\to\infty}
       \sum_{x\ge1}w(x)\phi(x)
                  ({\bf1}_{x\le R}-{\bf1}_{Tx\le R}).
 \end{aligned}
$$
Indeed the source initially has cutoff $Tx\le R$ and is
absolutely summable.

In each fixed class modulo $3^s$ the average of $f$ tends
to $b_f$ by (10), summing over dyadic intervals and bounding
the small initial part by its length. Its even members have
the same mean by halving, since $f(2x)=f(x)+O(1/x)$.
Subtracting gives the same for the odd members.
The cutoff loses the evens in $(R,2R]$ and gains the odds
in $((2R-1)/3,R]$. By partial summation their signed limit
is
$$
          \tfrac12 b_f H(\phi)(-\ln2+\ln(3/2))
                    =-\kappa b_f H(\phi).                     \tag{12}
$$
This proves sufficiency in (3), using $g-Pg=h-\nu(h)$.
The constructed tables satisfy (5) by (11), and recover
the given $w$.

## 4. Excluding a remaining functional

For every fixed test $\phi$ of depth $s$ and Haar mean zero
we have
$$
              H(|K^n\phi|)\ll_{\phi,B}(1+n)^{-B}
                            \qquad(B>0).                        \tag{13}
$$
Take $x$ uniform through $D=2^n3^{s+n}$. The first $n$
parities are independent fair bits, independent of the
starting class modulo $3^{s+n}$ by the parity bijection
and coprimality. Thus for any test $\psi$ of depth $s+n$,
$$
 H(\psi K^n\phi)=H(\phi P^n\psi)
                      =\mathbb E[\phi(x)\psi(T^n x)] .
$$
Use $\psi=\operatorname{sgn}(K^n\phi)$, of depth at most
$s+n$. Apply L13897 (1) to the starting modulus $3^s$
and time $n\ge(\log_2 D)/4$ for large $n$. The modulus is
fixed, and the estimate in total variation permits this
varying sign test. Replacing each conditional expectation
by the full one costs $O_{\phi,B}(n^{-B})$. The main term
vanishes by the mean of $\phi$, proving (13).

For a solution $U$ of (1)–(2), recover $w$ as in Section 1
and construct $U^w$ without yet imposing the second line
of (3). Put $F=U-gH-U^w$. By (8) and (11),
$$
 F(1)=0,\qquad |F_r(i)|\ll(1+r)^A3^{-r}.
$$
By (12), $F(\phi-K\phi)$ is a constant times $H(\phi)$.
For $\phi$ of mean zero all the iterates have mean zero.
Using their depth bound gives
$$
 |F(\phi)|=|F(K^n\phi)|
          \ll(1+s+n)^A H(|K^n\phi|)\longrightarrow0 .
$$
Thus $F$ vanishes on mean-zero tests and on constants.
Its equation at $\phi=1$ now gives
$\nu(h)+\kappa b_f=0$, as required.

## 5. Solving the recurrence

Let $S=\sup_x x^2|\sigma(x)|$ and $x_j=T^j x$. Then
$$
          x\sum_{j\ge0}|G_j(x)\sigma(x_j)|
                    \le S\sum_{j\ge0}D_j(x)/x_j .
$$
Group each run of evens with the following odd site $x_j$.
Every even run ends. The factor $D_j$ is unchanged through
the run, whose reciprocal sum is at most $1/x_j$. At the
odd site,
$$
       D_j(x)/x_j\le 4(D_j(x)-D_{j+1}(x)).
$$
This proves the bound $8S$ by telescoping. Removing the
first term proves the recurrence for $w_0$.

If the path becomes periodic, each lap includes an odd
departure and hence $D=0$. On escape the sum of reciprocals
is at most $200$ by Section 2. Consequently
$$
        0<-\ln D(x)
        =\sum_{j:\ x_j\ {\rm odd}}\ln(1+1/(3x_j))
        \le 200/3<100\ln2 .
$$
There is at least one odd departure, and $\ln2>2/3$ by
integrating $1/u$ on $[1,2]$ and using strict convexity.
The tails of this convergent series give $D(T^j x)\to1$.

For the homogeneous recurrence put $F(x)=x(w(x)-w_0(x))$.
Iteration gives $F(x)=D_j(x)F(T^j x)$. Thus bounded $F$
vanishes off escape, while $F/D$ on escape is bounded and
constant along each edge. This gives exactly the components
in (6). Conversely every bounded list gives a bounded
homogeneous solution. The mean of each $\mathbf1_E D$ exists
by Section 2 and is positive by the pointwise lower bound
and positive density. To sum the means, first take finitely
many components. The omitted absolute contribution is at
most $\sup_E|c_E|$ times the density of the omitted union
in the limit. This tends to zero by the component law,
proving (6).

## 6. The profile at growing moduli

Here assume the finite-place rational Subspace Theorem
through [[theory/models_computation/tao_power_rate/L14125_joint_progression_comparison_for_translated_inputs/_index|L14125]]. Fix $0<\beta<1$ and
a finite set of odd primes. For any $D$ consecutive positive
integers and $q\le D^\beta$ supported there, the class mean
of $f$ differs from the full mean on that interval by $o(1)$
as $D\to\infty$. This is uniform at fixed bounds in (9)
and on $\|f\|_\infty$.

Indeed first fix $Y$ and use $f_Y$. Take one input of slope
one with no shift, $0<\xi<1-\beta$, and observation time
$$
       p=\left\lceil\frac{2\log_2 D}{1-(\log_2 3)/2}\right\rceil .
$$
This exceeds the comparison threshold by a fixed positive
multiple of $\log_2 D$. For large $D$ the fixed $Y$ sites
fit the allowed $D^\xi$ targets. Use the first visit if
it occurs before $p$, and otherwise evaluate $f_Y$ at the
endpoint. The rule reads $f_Y$ exactly, so the total variation
comparison applies. Now send $Y$ to infinity in the uniform
approximation of Section 2.

Through $q$ the sum for $qW_q(i)$ equals
$$
              q w(i)-\sum_{x\le q}f(x)/x
                  =q w(i)-b_f\ln q+o(\ln q)
$$
by the uniform mean and partial summation. Fix a small
$\epsilon>0$. The part from $q$ to $q^{1+\epsilon}$ costs
$O(1+\epsilon\ln q)$ by counting lifts and the centering
separately. On $(X,2X]$ with $X\ge q^{1+\epsilon}$, the
left side of (10) is $o_\epsilon(X)$ even without the
small power restriction there. For lengths
$D\ge X^{(1+\epsilon/2)/(1+\epsilon)}$, use the comparison just
proved with $\beta=1/(1+\epsilon/2)$ and count normalization
error $O(q)$. Shorter pieces cost $O(D+q)=o_\epsilon(X)$.

Partial summation therefore costs $o_\epsilon(1)$ per
doubling up to $q^{1/\eta}$ with $\eta$ from (10) at $B=3$.
Beyond that cutoff Section 3 bounds the scaled tail by
$O(1)$. Divide by $\ln q$, take the upper limit, then let
$\epsilon$ decrease to zero. This proves the profile for
$W_q(i)$. The scaled Haar contribution on ternary classes is
bounded by $\|g\|_\infty$, proving (7).
