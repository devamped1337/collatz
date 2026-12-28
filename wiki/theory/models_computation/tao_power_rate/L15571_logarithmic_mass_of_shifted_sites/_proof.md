---
name: theory/models_computation/tao_power_rate/L15571_logarithmic_mass_of_shifted_sites/_proof
desc: |
  Normalize the short classes and use Fourier integrals to
  estimate logarithms. Bound the constant by projection and
  compare its value on a string of shifts with a three by
  three Gram determinant.
tags: []
sources: []
created: 2026-12-26T19:01:37Z
updated: 2026-12-26T19:01:37Z
---

# theory/models_computation/tao_power_rate/L15571_logarithmic_mass_of_shifted_sites/_proof

***

Use the notation of the [statement](_index.md). A unit vector
may depend on the path and interval. All estimates below
are uniform over those choices.

## 1. Sums of independent phases

For independent uniform circle variables $\zeta_j$ put
$V=\sum_j c_j\zeta_j$ with $\sum_j |c_j|^2=1$. Suppose
$b=\max_j |c_j|\le1/4$. We prove uniformly for $w\in\mathbb C$
and $s>0$ that
$$
        \Pr(|V-w|^2\le s)\ll s,\qquad
        \mathbb E\ln|V|^2=-\gamma_E+O(b^2).                   \tag{4}
$$

Let $J(t)$ be the mean of $e^{it\cos\theta}$ on the circle.
For $|t|\le1$ it is positive, with
$\ln J(t)=-t^2/4+O(t^4)$ and $J(t)\le e^{-c t^2}$ by
Taylor expansion and strict inequality $|J(t)|<1$ away
from zero. For $t\ge2$ remove intervals of length
$t^{-1/2}$ at both ends of $[0,\pi]$. On the rest integrate
by parts using $1/(-it\sin\theta)$. The endpoint terms
and total variation are $O(t^{-1/2})$ by monotonicity on
each side of $\pi/2$. Thus $J(t)=O(t^{-1/2})$. Together
with compactness on any remaining range these bounds give
$|J(t)|\le(1+c_0 t^2)^{-1/4}$ for an absolute $c_0>0$.

The characteristic function in the plane at radius $r$ is
$\phi(r)=\prod_j J(r|c_j|)$. By concavity of the logarithm,
$$
 |\phi(r)|\le(1+c_0 b^2r^2)^{-1/(4b^2)}
           \le(1+c_0r^2/16)^{-4}.
$$
Indeed $\ln(1+ax)/x$ is decreasing in $x>0$ for $a>0$.
The Gaussian Fourier integral in two real coordinates gives
$$
 \mathbb E e^{-t|V-w|^2}\le
       \frac1{2t}\int_0^\infty r e^{-r^2/(4t)}|\phi(r)|\,dr
       \ll t^{-1}\quad(t>0).
$$
For $w=0$ equality in the first step holds with $\phi$ in
place of $|\phi|$. This follows by integrating the plane
wave against $(4\pi t)^{-1}e^{-|\xi|^2/(4t)}$ in polar
coordinates. The one-dimensional Gaussian transform
follows by differentiation and integration by parts.
Take $t=1/s$ for the first assertion in (4).

For comparison let $Z$ have density $e^{-|z|^2}/\pi$ on
the plane. Its characteristic function is $e^{-r^2/4}$ and
$|Z|^2$ is exponential of mean one. Use
$\ln x=\int_0^\infty(e^{-t}-e^{-tx})\,dt/t$, by integrating
$e^{-tu}$ in $u$ between one and $x$. The two logarithms
are integrable by the disk bounds and second moments.
Applying the Gaussian identity to their difference gives
$$
 \left|\mathbb E\ln|V|^2+\gamma_E\right|
 \le 2\int_0^\infty|\phi(r)-e^{-r^2/4}|\frac{dr}{r}.
$$
Indeed the integral in $t$ of $r e^{-r^2/(4t)}/(2t^2)$
is $2/r$. On $r\le1/b$ the difference on the right is
$O(b^2 r^4 e^{-c r^2})$ by the expansion of $\ln J$,
$\sum_j |c_j|^4\le b^2$ and the mean value theorem for
the exponential. Beyond $1/b$ the fourth-power bound
gives $O(b^8)$ after integration. These bounds justify
absolute integration of the difference and prove (4).

If $Y$ is independent of $V$ with finite second moment,
rotation invariance gives
$$
 0\le \mathbb E\ln|V+Y|^2-\mathbb E\ln|V|^2
   =\mathbb E\big(\ln(|Y|^2/|V|^2)\big)_+
   \ll \mathbb E|Y|^2 .                                       \tag{5}
$$
Use value zero in the positive part at $Y=0$. For the
bound condition on $Y$, apply (4) at $s=|Y|^2 e^{-t}$
and integrate in $t>0$. The equality uses the circle
mean $\int\ln|z-a|\,dz=\ln\max(1,|a|)$. For $|a|<1$
use the power series, and for $|a|>1$ factor out $a$.
For $|a|=1$ approach radially from within. After rotation,
$|z-r|^2=(1-r)^2+r|z-1|^2$ on the circle. For $r\ge1/2$
the negative part is dominated by an integrable function
since the chord is comparable to angular distance.

## 2. Independent phases from a single orbit

Use the good event and the notation $G,E,L$ in the proof
of [[theory/models_computation/tao_power_rate/L15570_first_returns_from_character_correlations/_index|L15570]], taking $m=N/\log\log X$. Condition on $z$.
Within a class of proportional functions the characters
differ by known factors from the two fixed phases. Across
different classes the representative characters are
independent uniform phases. Indeed by [[theory/models_computation/tao_power_rate/L15569_prime_directions_through_first_descent/_index|L15569]] we can
condition on every prime except the distinct primes of
the triangular minor. In the last representative, the
last such prime occurs to exponent one and all earlier
such primes to exponent zero. Reading the representatives
in reverse order repeatedly gives a fresh uniform phase,
possibly rotated by already exposed phases.

In $W/\sqrt N$, separate classes of temporal diameter at most
$2L$ from the others. Normalize the short sum by its positive
standard deviation $\sigma$, writing
$$
      W/\sqrt N=\sigma(V+Y),\qquad
      \sigma^2=v^*(G-E)v=v^*Kv+O(m^{-1/2}).
$$
Here $V$ is the normalized short sum and $Y$ the long sum
on the same scale. The last estimate is (7) in the proof
of [[theory/models_computation/tao_power_rate/L15570_first_returns_from_character_correlations/_index|L15570]], giving $1/12\le\sigma^2\ll1$ for large $m$ by
the bounds on $K$. Each short class has at most one
occurrence per date. Its normalized coefficient in $V$
has modulus at most $(2L+1)/(\sqrt N\sigma)=o(1)$ since
$L=\lceil8\log m\rceil$. The complementary sum $Y$ is
independent of $V$ given $z$, with second moment
$v^*E v/\sigma^2$. Therefore (4) and (5) give
$$
 \begin{aligned}
   \mathbb E_\chi\ln |W|^2
       &=\ln N-\gamma_E+\ln(v^*K v)\\
       &\quad+O(m^{-1/2}+L^2/N+v^*E v).
 \end{aligned}
$$
By Section 4 of the proof of [[theory/models_computation/tao_power_rate/L15570_first_returns_from_character_correlations/_index|L15570]], $\int E$ is diagonal
with every entry $O(L^2/m)$. Integration gives (1) at
$\eta=0$ since $L^2/m=O(m^{-1/2})$.

## 3. Products and regularization

Take $P_0(z)$ a product of $k$ factors in the statement.
Each has logarithmic mean zero by Section 1. Thus the
unregularized expectation is unchanged. For $0<b<1$ the
bound $\Pr_\chi(|W|^2/N\le t)\ll t$ follows from (4)
by conditioning on $Y$. Integrating it gives
$\mathbb E_\chi(|W|^2/N)^{-b}\ll_b1$. Since
$\ln(1+t)\ll_b t^b$ for $t\ge0$, the increase upon
adding $0\le\eta\le1$ inside the logarithm is at most
$$
             O_b\left(N^{-b}\int|P_0(z)|^{-2b}\,dz\right).
$$
With no factors use $b=1/2$. With $k>0$ take $b=1/(4k)$.
By Hölder the integral is bounded by
$\int|1-z|^{-1/2}\,dz$ since each $az^h$ is uniform.
This proves the asserted uniform estimates.

## 4. A uniform lower bound using even predecessors

By the positive-lag expansion of $K$ in Section 3
of the proof of [[theory/models_computation/tao_power_rate/L15570_first_returns_from_character_correlations/_index|L15570]], enlarging $D$ and extending
$v$ by zeros does not change $v^*K v$. We use this
purely algebraic fact even for added coordinates
outside the sampling range. Include both immediate
integer predecessors whenever present, for every
original coordinate. On this enlarged set let
$$
   A=(\mathrm{Id}-B^*B)^{1/2},\qquad
   f(z)=A(\mathrm{Id}-B(z))^{-1}v .
$$
The positive diagonal matrix $A$ is constant on
the circle and $A^2\ge\mathrm{Id}/2$. Use this same
$A$ for all complex $z$. Since $B(0)=0$ and
$\|B(z)\|\le1/\sqrt2$ on the closed disk by the same
return count, $f$ is rational and analytic in a
neighborhood of the disk. On the circle
$\|f(z)\|^2=v^*K v$.

Let $\Pi$ be orthogonal projection on the span of
$f(0)$. The vector function
$$
        g(z)=\Pi f(z)+z^{-1}(\mathrm{Id}-\Pi) f(z)
$$
is analytic at zero and has the same boundary norm.
It follows that
$$
         C(v)\ge\|g(0)\|^2
           =\|A v\|^2+
             \operatorname{dist}(A B'(0)v,\mathbb C A v)^2.    \tag{6}
$$
Indeed project $g$ onto the unit direction of $g(0)$
and apply the scalar log mean inequality. For a
rational function with no poles on the closed disk
this follows by factoring numerator and denominator
and using $\int\ln|z-a|=\ln\max(1,|a|)$, by the circle integral in Section 1.

Let $\mu$ be the sum of $|v_q|^2$ over $q\not\equiv2\bmod3$.
For a coordinate of the original set the first-return
branches entering it all have length one, since every
immediate predecessor is present. It has two such
predecessors for $q\equiv2\bmod3$, and one otherwise.
Hence $\|A v\|^2=1/2+\mu/4$.

Put $J=B'(0)$. This keeps just the length-one edges
with their phases and coefficients $1/2$, so
$\|J\|\le1/\sqrt2$. The second term of (6) is at
least $\tfrac12\operatorname{dist}(Jv,\mathbb C v)^2$.
Write $\alpha$ for the scalar minimizing
$\|Jv-\alpha v\|$. Then $|\alpha|\le1/\sqrt2$.
On coordinates $2q$ for $q\equiv2\bmod3$ in the
original set, $Jv$ has norm $\sqrt{1-\mu}/2$.
These coordinates are $1\bmod3$, so the restriction
of $v$ there has norm at most $\sqrt\mu$. Therefore
$$
         C(v)\ge\tfrac12+\tfrac\mu4+
                \tfrac18(\sqrt{1-\mu}-\sqrt{2\mu})_+^2.
$$
For $\mu\ge1/3$ this is at least $7/12$. Otherwise
the last two terms combine to
$(1+3\mu-2\sqrt{2\mu(1-\mu)})/8$, at least
$(5-\sqrt{17})/16$ by Cauchy on
$(1-2\mu,2\sqrt{\mu(1-\mu)})$. This proves the claimed
lower bound.

## 5. Equality at one and singletons

Put $S_0(z)=v^*K(z)v$. By the positive-lag expansion
used in Section 4, its constant coefficient is one.
Concavity gives $C(v)\le\int S_0=1$, with equality
precisely when $S_0$ is constant. With both fixed phases
one and positive real coefficients, its positive
Fourier coefficients are sums of nonnegative terms.
The coefficient at $h>0$ is positive exactly when
$T^h r=q$ for some $r,q\in D$. This proves the equality
criterion. For a singleton the log determinant identity
for $K$ in Section 5 of the proof of [[theory/models_computation/tao_power_rate/L15570_first_returns_from_character_correlations/_index|L15570]] gives (2),
since the first positive return, if finite, occurs
at the least period.

## 6. The constant on an injective orbit

Fix the orbit $O=\{T^j s:j\ge0\}$ of an integer $s$.
There is no sampling bound $H$ in this deterministic part
of the argument. We can set both fixed phases to one when
minimizing over unit vectors on subsets of $O$. Indeed
put $\xi_r=\chi(3^{r\bmod 2}/2)$. Choose unit numbers
$d_r$ with $\xi_r d_{Tr}/d_r=\theta$. If there is a cycle
of length $p$, take $\theta$ with $\theta^p$
equal to the product of $\xi_r$ around the cycle. Otherwise take
$\theta=1$. The equations are consistent by construction.
By Section 3 of the proof of [[theory/models_computation/tao_power_rate/L15570_first_returns_from_character_correlations/_index|L15570]], using $d_r v_r$ in
the phased formula just rotates the variable $z$ of the
unphased formula to $\theta z$.

Suppose $T$ is injective on $O$. This covers unbounded
orbits and cycles from the start. Index the sites in
order from zero, periodically in the cycle case. Extend
$v$ by zeros and use $v_j$ here for the coordinate at
site $j$. On a cycle of length $p$ use indices from
zero to $p-1$. For $h>0$ the coefficient of $z^h$ in
$g=v^*K v$ is $2^{-h}a_h$, where
$$
 a_h=\sum_j\bar v_j v_{j+h}=\int w^h\,d\mu(w),\qquad
 d\mu(w)=\left|\sum_j v_j\bar w^j\right|^2\,dm(w).
$$
Here $m$ denotes uniform circle measure on an unbounded orbit
and uniform on the $p$th roots on a cycle. Orthogonality
proves the formula and $\mu$ has mass one. Write
$$
          P(z)=\frac{3/4}{|1-z/2|^2},\qquad
          g(z)=\int P(zw)\,d\mu(w).
$$
The second formula follows by the geometric series.
Hence $C(v)\ge3/4$ by concavity of $\ln$. The constant
vector on a full cycle gives $g=P$ and equality.

We need a sharper estimate. Rotate the measure and $z$
oppositely to take $a_1=A=|a_1|$. Set
$$
 M(A)=\tfrac38(5/4+\sqrt{25/16-A^2}),\qquad
 \Delta=(1-A^2)^2-|a_2-A^2|^2.
$$
We will show, with absolute comparison constants,
$$
                       C(v)-M(A)\asymp\Delta.                    \tag{7}
$$
When $A=1$ the measure is a point mass and both sides
vanish. For $A<1$ and $|u|<1$, let
$$
 F(u)=\int\frac{1+uw}{1-uw}\,d\mu(w),\quad
 uf(u)=\frac{F(u)-1}{F(u)+1},\quad
 t(u)=\frac{f(u)-A}{1-A f(u)} .
$$
Since $\Re F>0$, $|uf(u)|<1$. Division by $u$ gives
$|f|\le1$ by applying the maximum principle on circles
of radii increasing to one. The power series gives
$f(0)=A$, $f'(0)=a_2-A^2$. Similarly $t(u)=u\psi(u)$
with $|\psi|\le1$ and $\psi(0)=(a_2-A^2)/(1-A^2)$.

Take $u=z/2$ on the integration circle $|z|=1$. We have
$g=\Re F(u)=(1-|f|^2/4)/|1-uf|^2$. The denominator has
logarithmic mean zero by analyticity, absence of zeros
and value one at zero. The same is true of $|1+At|^2$
and $|1+\beta t|^2$ below. With $M=M(A)$ put
$$
          \beta=\frac{3A}{4M},\qquad c=4-A^2-4M.
$$
Then $0\le\beta\le1$ and
$$
 \begin{aligned}
  |1+At|^2-\tfrac14|A+t|^2
     &=M|1+\beta t|^2+c(1/4-|t|^2),\\
  c&=\frac{8(1-A^2)^2}{17-8A^2+\sqrt{225-144A^2}} .
 \end{aligned}
$$
Both are direct expansions. Substituting
$f=(A+t)/(1+At)$ gives
$$
 \ln(C(v)/M)=
   \int\ln\left(1+\frac{c(1-|\psi(z/2)|^2)}
                           {4M|1+\beta t(z/2)|^2}\right)dz .
$$
The fraction is nonnegative and bounded. Its denominator
is bounded below by a positive constant. The power series
of $\psi$ has squared coefficients summing to at most
one by integration on circles of radius increasing to
one. Therefore
$$
 \tfrac34(1-|\psi(0)|^2)
 \le\int(1-|\psi(z/2)|^2)\,dz\le1-|\psi(0)|^2 .
$$
Since $M$ and $C(v)$ lie in $[3/4,1]$, this proves (7).

## 7. Finite supports and the sharp gap

Consider a proper finite support on the orbit. If the
longest string of consecutive nonzero coordinates has
length $l$, then
$$
      A\le\sum_j |v_jv_{j+1}|\le\cos\frac{\pi}{l+1}.
$$
On a string of $b$ positions the symmetric matrix with
entries $1/2$ immediately above and below the diagonal
has eigenvectors $\sin(\pi k j/(b+1))$, $1\le j\le b$,
with distinct eigenvalues $\cos(\pi k/(b+1))$,
$1\le k\le b$. Apply the largest eigenvalue bound on
each string, cutting a cycle at a missing coordinate.
Since $M$ decreases, every proper support of size at most
$n$ gives $C(v)\ge M(A_n)>3/4$, $A_n=\cos(\pi/(n+1))$.

On $n$ consecutive sites take the unit vector
$s_j=\sqrt{2/(n+1)}\sin(\pi j/(n+1))$, $1\le j\le n$.
On an unbounded orbit or a cycle with $p\ge n+2$ its
first two coefficients are
$$
               a_1=A_n,\qquad a_2=2A_n^2-1+s_n^2 .
$$
This follows by summing $s_j s_{j+2}$ using
$s_{j+2}=2A_n s_{j+1}-s_j$ and $s_{n+1}=0$.
There is no wrap at these lags. Thus
$\Delta\le 2(1-A_n^2)s_n^2=O(n^{-5})$.
When $p=n+1$, instead take $e^{i\pi j/p}s_j$.
On all $p$ positions, including the zero at $j=0$, this
is proportional to $e^{2\pi i j/p}-1$. Hence $\mu$ has
two equal atoms separated by $2\pi/p$. After rotation
$a_1=A_n$, $a_2=2A_n^2-1$ and $\Delta=0$, giving
equality in the sharp bound.

We show that each minimum in (3) uses $n$ consecutive sites.
For $n\ge3$ the sine trial, even without modulation, gives
$$
 C(v)\le\int g(z)|1-z/2|^2\,dz
       =3/4+(1-A_n)/2<M(A_{n-1}).
$$
The first step is Jensen. Squaring shows the strict
inequality is equivalent to
$$
 \sin^2(\pi/n)-\sin^2(\pi/(n+1))>\tfrac{25}9(1-A_n)^2 .
$$
At $n=3$ this is $1/4>(25/9)(3/2-\sqrt2)$.
For $n\ge4$ integrate $\sin(2x)\ge4x/\pi$ on the interval
between the two angles and use
$1-A_n\le\pi^2/(2(n+1)^2)$. It suffices that
$(2n+1)(1+1/n)^2>25\pi^3/72$, which follows from
$2n+5>25\pi^3/72$. For $n=2$ the unbounded-orbit sine
trial gives $g=1+\Re z/2$ and
$C(v)=(2+\sqrt3)/4<15/16=M(0)$ by factoring $g$ as
a constant times $|1+a z|^2$ with $0<a<1$. On a cycle
take the trial $e^{ij\alpha}s_j$ and replace $z$ by
$ze^{-i\alpha}$. Averaging $g$ in $\alpha$ removes
exactly the terms passing the end of the cycle, since
each passage supplies $e^{-ip\alpha}$. Jensen gives at
least one trial no worse than on the unbounded orbit.
The case $n=1$ is immediate. All consecutive strings
of length $n$ give the same forms after relabeling,
so the common compact unit sphere suffices and the
infimum is attained.

For an unbounded orbit or $p\ge n+2$ we also give a
matching lower error. Take a minimizing vector on
positions $1,\ldots,n$ and rotate the first coefficient
to $A\ge0$. On the string this is equivalent to a linear
change of phases $v_j\mapsto e^{ij\alpha}v_j$. By the
upper estimate and the derivative of $M$ near one,
$0\le A_n-A=O(n^{-5})$. Let $L$ be the path matrix
with diagonal two and entries $-1$ next to the diagonal.
Then $\langle v,Lv\rangle=2(1-A)$. Its smallest
eigenvalue is $2(1-A_n)$ and the gap to the next is
$\gg n^{-2}$. Writing $v=\lambda s+b$ with $b\perp s$
gives
$$
         \|b\|^2=O(n^{-3}),\qquad
         \langle b,Lb\rangle=O(n^{-5}).
$$
The latter is the sum of squared consecutive differences
with zeros at both ends, so $|b_1|=O(n^{-5/2})$.
Thus $|v_1|\gg n^{-3/2}$ for large $n$.

Let $S$ be the shift $(Sv)_j=v_{j+1}$ on the cycle
or on all of $\mathbb Z$ by zero extension of $v$.
For the first two moments there is no wrap, so the
changed phases give $\langle v,S^h v\rangle=a_h$
for $h=1,2$. The vectors $Sv-A v$ and $S^*v-A v$
each have squared norm $1-A^2$. The determinant of
their Gram matrix is $\Delta$. At position zero just
before the string the first vector has value $v_1$
and the second vanishes. Thus $\Delta\ge(1-A^2)|v_1|^2$
by Cauchy on the remaining positions. This is
$\gg n^{-5}$ for large $n$. For every $n$ the determinant
is strictly positive since $v_1\ne0$. Equations (7)
and the trial estimate prove (3), including the strict
inequality. Taylor expansion of $M$ at one gives
$$
 M(A_n)=\tfrac34+\tfrac12(1-A_n)
              -\tfrac{25}{36}(1-A_n)^2+O(n^{-6}).
$$

## 8. Orbits with a tail

If there is a nonempty tail leading into a cycle of length
$p$, give the last site before the cycle amplitude $y$
and each cycle site amplitude $x/\sqrt p$, where
$x^2+y^2=1$ and $0<y<x/\sqrt p$. In the unphased
formula the coefficient of $z^h$ for every $h>0$ is
$2^{-h}(x^2+xy/\sqrt p)$. The quantity in parentheses
is greater than one. Thus $g|1-z/2|^2$ has mean
$5/4-(x^2+xy/\sqrt p)/2<3/4$. This gives the claimed
strict upper bound by Jensen. For any bounded orbit
there are finitely many sets and each unit sphere is
compact with continuous objective by the lower bound
on $K$. For an unbounded orbit (3) gives infimum $3/4$
without attainment. This proves the criterion.
