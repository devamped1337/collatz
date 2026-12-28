---
name: theory/models_computation/tao_power_rate/L15591_sharp_width_for_strict_arrivals/_proof
desc: |
  Retain a short initial row of the backward tree and sum
  the later binomial rows. Their periodic approximation
  gives both the spacing test and the obstruction.
tags: []
sources: []
created: 2026-12-27T07:43:02Z
updated: 2026-12-27T07:43:02Z
---

# theory/models_computation/tao_power_rate/L15591_sharp_width_for_strict_arrivals/_proof

***

Use the notation in the
[[theory/models_computation/tao_power_rate/L15591_sharp_width_for_strict_arrivals/_index|statement]]
and write $e(v)=\exp(2\pi i v)$. Unless specified,
intervals are closed on the left and open on the right.
All bounds are uniform in the positive integer $z$.

## 1. The signed errors in the strict rows

Let $h$ count the odd departures among the first $t$ steps.
In row $D_t(h)$ each $x\in\mathcal A_z(t)$ of count $h$
places mass $\lambda=3^h2^{-t}$ at $U=z-\lambda x$.
Set $P_t(h)=2^{-t}\binom th$ for $0\le h\le t$.
Take rows outside their index ranges to be zero. Put
$$
 E_t(h)=D_t(h)-\tfrac12(D_{t-1}(h)+D_{t-1}(h-1)).
$$
In particular $E_0=D_0$. We use three facts from
`paper/parts/p04_backward_tree/first_arrivals_uniform.tex`.

1. By `strict_bands_rows` and the subsequent offset and product
   bounds, the supports satisfy $0\le U\le8$ and
   $d_z(U)=1-U/z\ge\exp(-8/z)$. This applies also to $E_t$.
2. By `strict_bands_measure` the measures $\sum_h D_t(h)$
   converge on intervals to an atomless $B_z$ of bounded
   mass on this support. It vanishes for $3\mid z$. Otherwise
   $B_z((0,1/4))$ has an absolute positive lower bound.
3. By `strict_bands_variation`, for every $Q>0$,
   $$
     \sum_h\sup_{\|F\|_\infty+\operatorname{var}F\le1}
       \left|\int F\,dE_t(h)\right|\ll_Q (t+1)^{-Q},       \tag{2}
   $$
   with tests on $[0,8]$. Each count allows its own test.

On the rest of $[0,8]$ extend $d_z$ constantly past
$\min(8,z(1-\exp(-8/z)))$ before taking logarithms
or reciprocals. Then $1/d_z$ is nondecreasing
and bounded by $e^8$ even at $z=1$. Multiplying by an
interval indicator in $\log_2 d_z$ keeps its supremum
and variation bounded by absolute constants.

The identity $\lambda/d_z(U)=z/x$ and convergence against
the continuous reciprocal give
$$
 b_z=\frac1\gamma\int\frac{dB_z(U)}{d_z(U)} .
$$
This proves all asserted mass bounds. Moreover, summing the
rows in $h$ makes $\sum_h E_t(h)$ the consecutive difference.
Summing (2) from $t=n+1$ to infinity bounds the error at row
$n$ against the reciprocal by $O_Q((n+1)^{1-Q})$ for $Q>1$.

## 2. Summing over time

Use $\delta_a$ for a unit atom at $a$. Introduce
$$
 \nu_z=\sum_{x\in\mathcal A_z}\frac z x\,\delta_{\log_2(x/z)},
 \qquad
 R=\sum_{t\ge0}\sum_{h=0}^t P_t(h)\,\delta_{t-\theta h}.
$$
Take $n=\lfloor L^{1/4}\rfloor$ and set
$$
 \kappa=\sum_{h=0}^n\int
    \delta_{n-\theta h+\log_2 d_z(U)}
                          \frac{D_n(h,dU)}{d_z(U)} .
$$
This is the positive contribution of the strict starts at
time $n$. Since $z\le x\le2^n z$ there, its support lies in
$[0,n]$. By §1 its mass is $\gamma b_z+O_P(L^{-P})$ for
every $P>0$. On any interval $I\subset[L,L+2]$ we have
$$
                \nu_z(I)=(\kappa*R)(I)+O_P(L^{-P}).       \tag{3}
$$

Indeed, strictness and $x/z\le2^t$ restrict the actual
times to $L\le t\le16(L+2)$. No start is counted twice.
Sum over $n\le t\le100L$. The test on the final row
$D_t(h)$ is
$$
            \frac{\mathbf1_I(t-\theta h+\log_2 d_z(U))}
                 {d_z(U)} .
$$
In the count variable the exact expansion is
$$
 D_t=P_{t-n}*D_n+\sum_{j=n+1}^t P_{t-j}*E_j .
$$
At each $j$ and each count of $E_j$, average the final
test over the binomial shift of the count. Its supremum
and variation stay bounded by §1. Thus the entire second
term costs $O_Q(L\sum_{j>n}(j+1)^{-Q})$ over these times,
which suffices with $Q>4P+5$. The first term gives the
convolution in (3) through row $100L-n$ of $R$.

The omitted tail has exponentially small mass on $I$ after
convolution. For $H\sim P_m$,
$$
 \Pr(|2H-m|\ge a)\le2\exp(-a^2/(2m))\quad(m>0,\ a\ge0)
$$
by the exponential moment $(\cosh v)^m\le\exp(mv^2/2)$
at $v=a/m$ and $-a/m$. For $m>100L-n$ the event
$m-\theta H\le L+2$ requires $2H-m\gg m$ since the
mean displacement is $\gamma m$. This also gives local
finiteness of $R$.

## 3. A periodic approximation

Let $T_0=L/\gamma$, $h_0=T_0/2$ and $s=\sqrt{T_0}/(2\gamma)$.
With $\phi$ the standard normal density put
$$
 \rho=\sum_{h\in\mathbb Z}\frac1s
       \phi\left(\frac{h-h_0}s\right)
              \sum_{a\in\mathbb Z}\delta_{a-\theta h}.
$$
For any $J\subset[L-n,L+2]$ of length at most one,
$$
 R(J)=\frac{\rho(J)}\gamma(1+O(L^{-1/5}))+O_P(L^{-P}).
                                                               \tag{4}
$$
In fact if $|h-h_0|\le\sqrt L\ln L$ and $t-\theta h\in J$
for integral $t$, then
$$
 t=T_0+O(\sqrt L\ln L),\qquad
 2h-t=2\gamma(h-h_0)+O(n+1).
$$
Thus $0<h<t$ for large $L$. For $a=(2h-t)/t$ we have
$|a|\ll L^{-1/2}\ln L$. Stirling's formula with relative
error $O(1/t)$ for all three factorials gives
$$
 P_t(h)=\sqrt{\frac{2}{\pi t(1-a^2)}}\,
          \exp(-ta^2/2+O(ta^4+1/t)),
$$
using $(1+a)\ln(1+a)+(1-a)\ln(1-a)=a^2+O(a^4)$.
Replacing $t$ in the prefactor and denominator of
$(2h-t)^2/(2t)$ by $T_0$ and $2h-t$ in its numerator by
$2\gamma(h-h_0)$ changes the logarithm of the estimate by
$O(L^{-1/4}(1+\ln^3 L))$. Consequently the mass is
$\phi((h-h_0)/s)/(\gamma s)$ with relative error
$O(L^{-1/5})$.

Outside this range the terms of $\rho$ have negligible
Gaussian tail since at most two values of $t$ occur per
$h$. For $R$ through $t\le100L$ the second identity for
$2h-t$ still holds, so $|2h-t|\gg\sqrt L\ln L$ and the
binomial bound of §2 suffices even after summing in $t$.
Later times have exponentially small total by the same
argument. This proves (4). By positivity and (3), with the
period-one measure $\xi=\kappa*\rho/\gamma$, we obtain
$$
 \nu_z(I)=\xi(I)(1+O(L^{-1/5}))+O_P(L^{-P})               \tag{5}
$$
for $I\subset[L,L+2]$ of length at most one. The relative
error on the first term is important when $I$ is short.

Use $\widehat\rho(k)=\int_{[0,1)}e(-kv)\,d\rho(v)$ for
integral $k$. Then
$$
 \widehat\rho(k)=\sum_{j\in\mathbb Z}
      e((k\theta-j)h_0)\exp(-2\pi^2s^2(k\theta-j)^2).       \tag{6}
$$
Indeed, periodize $s^{-1}\phi((v-h_0)/s)e(k\theta v)$ in
$v$. The $j$th Fourier coefficient is the $j$th term on
the right by Gaussian integration. Evaluate the absolutely
convergent Fourier series at zero. In particular the mass
per period is $1+O(\exp(-cL))$ for an absolute $c>0$.

## 4. Sufficiency

Assume the spacing condition in (1). Pigeonholing the first
$\lfloor 1/\delta\rfloor+1$ multiples starting at zero gives
$\sqrt L\,\delta\to\infty$. Fix a large $A$ and let
$M=\lfloor A/\delta\rfloor$ and
$\eta=\min_{1\le k\le M}\|k\theta\|$. All numbers
$k\theta-j$ with $1\le k\le M$ and $j\in\mathbb Z$ have
distance at least $\eta$ from zero and from each other.
Since $L\eta^2\to\infty$, (6) gives
$$
        \sum_{k=1}^M|\widehat\rho(k)|
           \ll\sum_{i\ge1}\exp(-cL i^2\eta^2)=o(1).
$$
The Fejér kernel
$K_M(v)=M^{-1}|\sum_{j=0}^{M-1}e(jv)|^2$ has integral
one on the circle and Fourier coefficients at most one in
modulus, supported on $|k|<M$. Thus the density
$K_M*\rho$ is uniformly $1+o(1)$. With $r=\delta/\sqrt A$
the kernel mass at $\|v\|>r$ is
$\tau\ll1/(Mr)\ll A^{-1/2}$ by the geometric sum.

For an interval $J$ of length $w\in[\delta,1]$, enlarge it
by $r$ at both ends to $J^+$ and contract it by the same
amount to $J^-$. Integrate on the line using the periodic
lift, so that $J^+$ may have length greater than one.
A shift of size at most $r$ takes $J$ into $J^+$. Hence
$$
 (1-\tau)\rho(J)\le\int_{J^+}K_M*\rho\le(w+2r)(1+o(1)).
$$
In particular $\rho(J)\le2w$ for large fixed $A$ and
large $L$, uniformly over translates. In the integral
over $J^-$, shifts of size at most $r$ contribute at most
$\rho(J)$ and every other shift samples at most $2w$,
by containment in an interval of length $w$. Therefore
$$
 (w-2r)(1-o(1))\le\int_{J^-}K_M*\rho\le\rho(J)+2\tau w .
$$
First let $L$ grow and then $A$ grow. We obtain
$\rho(J)/w=1+o(1)$ uniformly. Integrating over $\kappa$
and applying (5) gives $\nu_z(I)/w=b_z+o(1)$ for every
such $I\subset[L,L+2]$. Here $1/w\le1/\delta=o(\sqrt L)$.

For counts we also need this conclusion on a smaller scale.
Choose integers $a_L\to\infty$ so slowly that
$\sqrt L\min_{1\le k\le a_L^2/\delta}\|k\theta\|\ge a_L$.
This is possible by (1) at each fixed squared integer.
Then $\delta'=\delta/a_L\to0$ still satisfies the spacing
condition for every fixed $A$. Partition $I$ into
$\lfloor w/\delta'\rfloor$ equal parts of length between
$\delta'$ and $2\delta'$. The reciprocal estimate holds
on all parts by the result on $[L,L+2]$ at scale $\delta'$.
On each part $2^v$ varies by a factor $1+O(\delta')$.
Since $b_z$ is uniformly bounded, summing gives
$$
 \frac{\int_I2^v\,d\nu_z(v)}{\int_I2^v\,dv}=b_z+o(1).
$$
This quotient is exactly the normalized count.

## 5. Necessity

If the spacing condition in (1) fails, there are a subsequence,
constants $A,K$ and integers $1\le k\le A/\delta$ with
$\sqrt L\|k\theta\|\le K$. When $k>2\sqrt L$ replace
it by a pigeonhole denominator at most $\lceil\sqrt L\rceil$,
enlarging $K$ to at least one. The new indices still satisfy
$k\delta\le A$ and tend to infinity by irrationality of
$\theta$.

Take any such sequence with $k\le2\sqrt L$. The term nearest
to $k\theta$ in (6) has modulus bounded below in terms of
$K$, and all other terms together are $O(\exp(-cL))$.
For $3\nmid z$ and $z\ge C k$, the factor
$\widehat\kappa(k)=\int e(-kv)\,d\kappa(v)$ also has modulus
bounded below for large absolute $C$. Indeed each phase is
within $O(n\|k\theta\|+k/z)$ of one, since
$|\log_2 d_z|\le8/(z\ln 2)$ and $0\le h\le n$.
The first error tends to zero and $\kappa$ has mass bounded
below by §§1 and 2. Thus
$|\widehat\xi(k)|=|\widehat\kappa(k)\widehat\rho(k)|/\gamma
\gg_K1$.

Put $w=(\lceil k\delta\rceil+1/2)/k$. Eventually
$\delta\le w\le1$, $w\gg L^{-1/2}$ and $kw\le A+3/2$.
By integrating first in $u$, the $k$th Fourier coefficient of
$$
           u\longmapsto\frac{\xi([L+u,L+u+w))}{w}-b_z
$$
has modulus $|\widehat\xi(k)|\,|\sin(\pi kw)|/(\pi kw)$.
This is bounded below in terms of $K,A$ as $kw$ is a
half-integer. Some $u\in[0,1]$ therefore gives absolute
error bounded below. On that interval (5) gives a relative
perturbation tending to zero plus an additive $o(1)$ after
division by $w$. The normalized count differs from the
reciprocal test by a factor between $2^{-w}$ and $2^w$.
Both errors stay bounded below since $b_z$ is bounded and
$w\to0$. Indeed for $a\ge0$ and $|\epsilon|\le1$ one has
$$
 |(1+\epsilon)a-b_z|\ge
       (1-|\epsilon|)|a-b_z|-|\epsilon|b_z .
$$
This proves the stated obstruction and both converses.

## 6. Powers

For $\delta=L^{-\alpha}$ over all large real $L$, take
$L=k^{1/\alpha}$ and $A=1$ for necessity of
$k^{1/(2\alpha)}\|k\theta\|\to\infty$. Conversely for
$k\le A L^\alpha$ one has
$\sqrt L\ge(k/A)^{1/(2\alpha)}$. This handles large $k$
uniformly, and bounded $k$ follow from irrationality.

The irrationality exponent is the supremum of $\beta$
for which $|\theta-p/k|<k^{-\beta}$ infinitely often for
integers $p$ and positive $k$. It is at least two by
pigeonholing. With $a=1/(2\alpha)$, if $a+1>\mu$ then any
$\mu<\beta<a+1$ gives $k^a\|k\theta\|\ge k^{a+1-\beta}$
eventually. If $a+1<\mu$ then any $a+1<\beta<\mu$ gives
the reverse inequality infinitely often. This proves the
supremum assertion for finite $\mu$, with equality tested
directly by the limit. For infinite $\mu$ no positive
power works.
