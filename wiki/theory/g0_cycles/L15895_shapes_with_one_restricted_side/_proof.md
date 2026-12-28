---
name: theory/g0_cycles/L15895_shapes_with_one_restricted_side/_proof
desc: |
  Use triangle weights to control twisted correlations
  by untwisted ones at short shifts. Transform a mixed
  fourth moment with one angular twist, then localize
  one side by a nonnegative Fourier weight.
tags: []
sources: []
created: 2026-12-27T03:53:13Z
updated: 2026-12-27T03:53:13Z
---

# theory/g0_cycles/L15895_shapes_with_one_restricted_side/_proof

***

For [[theory/g0_cycles/L15895_shapes_with_one_restricted_side/_index|L15895]] we need the short range of
correlations in the [[theory/g0_cycles/L15881_longer_radius_for_the_exponential_rank_profile/_proof|proof of L15881, (2)]]
with no shortening, and the
[[theory/g0_cycles/L15668_fourth_moment_for_the_exponential_rank_profile/_proof|transform in L15668, (3)]].
Take $e(t)=\exp(2\pi i t)$, $A=K/\ln 2$, and
$\lambda=2^{1/K}$. All upper bounds with $K^{o(1)}$
allow a factor $C_\varepsilon K^\varepsilon$ for each
$\varepsilon>0$. Constants can depend on the fixed
parameters and the compact ranges used below.

## 1. A bound for twisted correlations

Let $1\le M\le K^{d-1}$ and let $I$ be any integer
interval in $[c_1M,c_2M]$ for fixed $0<c_1<c_2$.
Set $a_n=e(-An\ln n)$ there and zero elsewhere. Write
$$
 C_r(s)=\sum_n a_n\overline{a_{n+r}}e(sn),\qquad
 C_r=C_r(0),\qquad J=\lceil M^2/K\rceil .
$$
The estimate we use from L15881 is
$$
                   \sum_{|r|<J}|C_r|^2\ll M^2 K^{o(1)} .    \tag{1}
$$
Indeed its proof with shortening parameter zero treats
the whole range $\sqrt K<M\le K^{303/482}$, since
$\log_M K\ge482/303$. That argument from (2) onwards
uses only the size and location of $I$ in $n\asymp M$.
In particular it allows these fixed constants and real
$M$, since the shift bands are taken in the integer
indices. For $M\le\sqrt K$ only the zero shift occurs.

For every real $s$ and $D\ge0$ we claim
$$
       \sum_{|r|\le D}|C_r(s)|^2
              \ll K^{o(1)} M^2(1+D/J).                      \tag{2}
$$
For a positive integer $W$ use
$w_W(r)=\max(1-|r|/W,0)$. In the square define
$b_n=a_n\overline{a_{n+l}}$ for each index difference
$l$. Then
$$
 |C_r(s)|^2=\sum_l e(-sl)\sum_n b_n\overline{b_{n+r}}.
$$
For any integer $u$ the sum of the inner expression
against $w_W(r-u)$ is
$$
  \frac1W\sum_k
    \left(\sum_{j=0}^{W-1} b_{k+j}\right)
    \overline{\left(\sum_{j=0}^{W-1} b_{k+u+j}\right)} .
$$
At $u=0$ this is nonnegative. For general $u$ its
modulus is bounded by the value at zero by
Cauchy–Schwarz. Thus the centered triangular sum of
$|C_r(s)|^2$ is bounded by the centered sum for $s=0$,
and any translated triangular sum of $|C_r|^2$ is
bounded by its centered sum.

Take $W=2\lceil1+D\rceil$ so the centered weight
is at least $1/2$ on $|r|\le D$. Cover its support
by $O(1+D/J)$ translated triangles of width $J$
with a fixed lower bound on their sum. Use spacing
$\lfloor J/2\rfloor$ for $J\ge2$ and unit spacing
for $J=1$. The comparisons above and (1) prove (2).

## 2. An angular average

Fix $0\le\kappa\le2-d$, $p=K^{-\kappa}$ and
$B=1+\lceil C\rceil$. Put
$$
 P_\alpha(t)=K^{-1}\sum_{0\le j<BK}
                         e(t\lambda^j+\alpha j),\qquad P=P_0 .
$$
Take an even smooth compactly supported probability
density $\chi$ with Fourier transform
$\widehat\chi(u)=\int\chi(x)e(-ux)\,dx$ nonnegative
everywhere and bounded below by a positive constant
on $[-C,C]$. Convolve a sufficiently narrow even
smooth probability density of compact support with
itself for this purpose. Average $\alpha$ with density
$Kp\chi(Kp\alpha)$. We prove
$$
 \int_{-K^d}^{K^d}|P(t)|^2\,\mathbb E|P_\alpha(t)|^2\,dt
                                      \ll pK^{o(1)} .        \tag{3}
$$

For $|t|\le K$ expand the twisted square. The sum of
$|\widehat\chi((j-k)/(Kp))|$ over $k$ is $O(Kp)$
by rapid decay, so the expectation is $O(p)$.
The integral of $|P|^2$ there is $O(1+\log K)$
by expansion, using $|\lambda^j-\lambda^k|\gg|j-k|/K$
and bounding each off-diagonal integral by the
reciprocal of its frequency.

On a dyadic band $t\asymp KM$, $1\le M\le K^{d-1}$,
take $t>0$ by symmetry in $(t,\alpha)$. Apply the
transform in L15668 (3) at scales $K,t$ on the actual
integer endpoints. The derivatives of orders two and
three have magnitudes comparable to $t/K^2,t/K^3$.
The stationary condition is $n-\alpha=t\lambda^x/A$.
With $y=A(1+\ln(t/A))$ the phase apart from $1/8$ is
$$
 \begin{aligned}
  &(n-\alpha)y-A(n-\alpha)\ln(n-\alpha)\\
  &\qquad =ny-An\ln n+\alpha A\ln(nA/t)+O(K\alpha^2/M).
 \end{aligned}
$$
Indeed the second derivative of the expression in
$n-\alpha\asymp M$ is $-A/(n-\alpha)$. Since
$|\alpha|\ll1/(Kp)$ and $\kappa\le3/8$, we have
$K\alpha^2\ll1$. The total phase error across the
$O(M)$ terms therefore costs $O(1)$ before the
amplitude factor. Restoring the untwisted endpoints
changes $O(1)$ terms, and replacing
$\sqrt{A/(n-\alpha)}/K$ by $\sqrt{A/n}/K$ costs a
relative $O(|\alpha|/M)$ per term.

Thus up to a common phase the main sum $U_\alpha(t)$
has coefficients $\sqrt{A/n}/K$ on a subinterval of
one common $I$ as in Section 1 and terms
$a_n e(ny+\alpha A\ln n)$. The remainder is bounded by
$$
     E=O\big((KM)^{-1/2}+K^{-1}\log K\big).
$$
The integral of $E^4$ on the band is $O(K^{-1+o(1)})$.
In the product in (3), replacing the untwisted square
by twice its main square plus $O(E^2)$ costs
$O(K^{o(1)}M/K)$ from the error by
$|P_\alpha|\ll\sqrt{M/K}+E$. This fits since $M\le Kp$.
For the twisted error against $|U_0|^2$ it suffices
by Cauchy–Schwarz to have
$\int_{t\asymp KM}|U_0|^4dt\ll K^{o(1)}$, since
$K^{-1/2}\le p$.

To see this and bound the mixed main term, write
$$
 S_\alpha(y)=\sum_n a_n e(ny+\alpha A\ln n),\qquad S=S_0 .
$$
Partial summation bounds $|U_\alpha|$ by
$O((KM)^{-1/2})$ times the largest subinterval sum.
Complete on a cyclic group of order $\asymp M$
covering $I$. The normalized interval Fourier
coefficients admit a common majorant of mass
$O(\log(2M))$ by the geometric sum formula. Apply
Cauchy–Schwarz with these positive weights before
integrating each product of squares. Periodicity,
$dt/dy\asymp M$, and a $y$ range of length $O(K)$
give the bound for the mixed main term
$$
 \frac{K^{o(1)}}{KM}\sup_u
        \int_0^1 |S(y+u)|^2 \mathbb E|S_\alpha(y)|^2dy.    \tag{4}
$$
The same estimate without the twist gives the desired
fourth moment of $U_0$. Indeed by Cauchy–Schwarz its
integral in (4) is bounded by $\int_0^1|S|^4$.
Averaging $J$ shifts of $S$ as in Section 1 of L15881
bounds this by $O((M/J)\sum_{|r|<J}|C_r|^2)$, which
is $O(KM K^{o(1)})$ by (1).

## 3. The twisted coefficients

Expanding the integral in (4) bounds it by
$\sum_r |C_r B_r|$, where the coefficient of
$e(-ry)$ in the averaged twisted square is
$$
 B_r=\sum_{n,\ n+r\in I}a_n\overline{a_{n+r}}
        \widehat\chi\left(\frac{\log_2(1+r/n)}p\right).
$$
Indeed $A/K=1/\ln 2$. For each fixed $D_0>0$,
$$
 |B_r|\ll_{D_0}(1+|r|/(Mp))^{-D_0}
          \int_{\mathbb R}\frac{|C_r(s/M)|}{1+s^2}\,ds .     \tag{5}
$$
Insert smooth cutoffs on $x=n/M$ and $x+r/M$, equal to
one on $[c_1,c_2]$ and supported in a fixed compact
positive interval. On their common support the argument
of $\widehat\chi$ has magnitude comparable to
$|r|/(Mp)$ and its first two $x$ derivatives are
$O(|r|/(Mp))$. The multiplier and its first two
derivatives therefore decay faster than every power
of $1+|r|/(Mp)$. Fourier inversion in $x$, integrating
by parts twice for $|s|\ge1$, gives (5).

Use Cauchy–Schwarz and (2) for both factors first on
$|r|\le Mp$ and then on dyadic shells above $Mp$.
Taking $D_0>2$ yields
$$
 \sum_r |C_rB_r|\ll K^{o(1)}M^2(1+Mp/J)
                         \ll K^{o(1)} KMp ,
$$
since $M\le Kp$ and $J\ge M^2/K$. The bound also
covers $Mp<1$, when the central sum has just one
term. Substituting in (4) and summing the bands
proves (3).

## 4. Restricting a side

Write the strip width as $E_K=K^{-2+\delta+o(1)}$,
and take $T=\min(K^d,1/(8E_K))$. Every admitted shape
gives $K$ ordered quadruples by shifting all four
indices by $j=0,\ldots,K-1$. Their exponential
discrepancies are at most $2E_K$. Each permitted
side joins opposite signs, so arrange the signs
of the whole discrepancy, negating if needed, to
place that side in the twisted pair with its larger
index positive. Use a fixed order for the other
two positions. All four indices lie in $[0,BK)$,
and their minimum recovers $j$, so all images are
distinct.

Expand the expression
$$
 \frac{K^4}T\int_{-T}^T (1-|t|/T)|P(t)|^2
      \mathbb E\big[e(-v\alpha)|P_\alpha(t)|^2\big]\,dt .
$$
A quadruple with signed discrepancy $z$ and twisted
index difference $u$ contributes
$$
   \left(\frac{\sin(\pi Tz)}{\pi Tz}\right)^2
                      \widehat\chi((u-v)/(Kp))
$$
by convolution of two interval indicators, with the
ratio one at zero. This is nonnegative and bounded
below by a positive constant on the required images
since $|Tz|\le1/4$ and $|u-v|\le CKp$. Taking absolute
values before integrating, (3) bounds the entire
expression by $K^{4+o(1)}p/T$. Divide by $K$ and
use $T=K^{\min(d,2-\delta)+o(1)}$ to get the claim.
