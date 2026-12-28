---
name: theory/g0_cycles/L15414_fractions_at_two_moduli/determinant
desc: |
  Center the ternary test at the scale of the determinant.
  A Fourier line vanishes before completion, allowing a divisor
  estimate even for frequencies sharing factors with the modulus.
created: 2026-12-26T08:11:36Z
updated: 2026-12-26T08:11:36Z
---

# theory/g0_cycles/L15414_fractions_at_two_moduli/determinant

***

This proves [[theory/g0_cycles/L15414_fractions_at_two_moduli/_index|L15414(b) under W]].
Use the [Fourier conventions](_proof.md) there. The interval
begins at $z$, $K\ge1$, and $100K\le Q$.

## Subtract a conditional mean

For reduced fractions $x=n/d$ with $d>0$ prime to six use
$$
 w(x)=W_0((x-z)/U)R(d/D)
$$
where $R$ is a fixed smooth nonnegative function at least one
on $[1,2]$ and supported on $[1/2,3]$. Let $Q_0$ be the first
power of three strictly greater than $27K$, so $Q_0\le81K<Q$.
On the residue ring modulo $Q$ put
$$
 G=1_B-\mathbb E(1_B\mid x\bmod Q_0),\qquad
 \rho=Q^{-1}\sum_{b\bmod Q}|G(b)|^2\le |B|/Q
$$
using uniform measure. Distinct fractions in the support satisfy
$$
 0<|nd'-n'd|\le27D^2U<PQ_0.
$$
Thus at most one occurs in each pair of classes modulo $P,Q_0$.
For each fixed binary class the sum of the conditional mean over
all coarse classes is $Q_0|B|/Q$. Since weights are bounded, the
mean costs $O(ZK/Q)$.

The centered sum over $A$ has absolute value at most
$$
 \left(|A|\sum_{a\bmod P}|S_a|^2\right)^{1/2},\qquad
 S_a=\sum_{x\equiv a\bmod P}w(x)G(x\bmod Q).
$$
The diagonal in the second moment is $O((Q+V)\rho)$.
Fractions in a fine ternary class are separated by at least
$Q/(9D^2)$ in an interval of length $3U$.

## The line that vanishes

Fix $d$ and the determinant $nd'-n'd=Pk$ with
$0<|k|\le27K$. Use Möbius inversion for the second pair alone.
In the term of coefficient $\mu(e)$ set $n'=em$, $d'=ev$.
We have $(e,6)=1$ and $e\mid k$. Then
$$
 c=Pk/e,\qquad (n,d)=1,\qquad nv\equiv c\pmod d,\qquad
 m=(nv-c)/d,\qquad x'=n/d-c/(dv).
$$
Keep the weight at the original denominator $ev$. Set $q=2Q$.
The residue factor is periodic modulo $q$ in $n,v$,
$$
 F(n,v)=1_{(v,6)=1}G(n/d)\overline{G(n/d-c/(dv))},
$$
with value zero at forbidden $v$. For $h=(k,Q)$ we claim
$$
 \widehat F(r,0)=0,\qquad
 |\widehat F(0,s)|\le\rho,\qquad
 \sum_{r,s\bmod q}|\widehat F(r,s)|^2\ll h\rho^2.
 \tag{1}
$$
Indeed units modulo $q$ project bijectively to units modulo $Q$.
The shifts $c/(dv)$ are uniform on the classes of gcd $h$ with
$Q$, as the other factors are units. Since $h<Q_0$, this support
is a union of complete fibers modulo $Q_0$. For every $n$ the
second factor has average zero over admissible $v$, proving the
first claim. For fixed admissible $v$, Cauchy–Schwarz in $n$
bounds the mean absolute product by $\rho$. Finally the shift
distribution is bounded by $3h/2$ times uniform measure. Average
$|F|^2$ first in $v$ and then in $n$, and apply Parseval.

## Completion in two variables

Use real variables $x_1=(n-dz)/(dU)$, $x_2=ev/D$.
Apart from $R(d/D)$ the smooth weight becomes
$$
 \Phi(x_1,x_2)=
 W_0(x_1)W_0\left(x_1-\frac{Pk}{dDUx_2}\right)R(x_2).
$$
It extends by zero near $x_2=0$. All fixed derivatives are
bounded uniformly on a fixed compact support because
$|Pk|\le27D^2U$ and $d\asymp D$.

Expand $F$ with frequencies $0\le r,s<q$. For each unit
$y\bmod d$ sum on the progressions $n\equiv y$ and
$v\equiv c\bar y\bmod d$. The dual frequencies in the
summation formula are $a/d-r/q$ and $b/d-s/q$ for integers
$a,b$. The residue phases sum to $\mathcal K(a,cb;d)$.
The translation contributes a phase of modulus one and the
Jacobian divided by $d^2$ is $DU/(de)$. The transform of
$\Phi$ has arguments
$$
 U(aq-rd)/q,\qquad D(bq-sd)/(deq).
$$
Thus the absolute value for this $d,k,e$ is bounded up to a
constant by
$$
 \frac Ue \sum_{\substack{r,s\bmod q\\s\ne0}}
 \sum_{a,b\in\mathbb Z}
 |\widehat F(r,s)|\,|\mathcal K(a,cb;d)|\,
 H(aq-rd)J(bq-sd),
$$
where $H(l)=(1+U|l|/q)^{-4}$ and $J(l)=(1+|l|/(eq))^{-4}$.
Here (1) allowed the restriction $s\ne0$.

Since $(q,d)=1$, the map $(b,s)\mapsto bq-sd$ is bijective
onto the integers before this restriction. It preserves gcd
with $d$. Excluding $s=0$ removes the frequency $bq-sd=0$.
It still allows $b=0$ when $s\ne0$. Thus
$$
 \begin{aligned}
 \sum_{s\ne0,b}(b,d)J(bq-sd)&\ll eq\tau(d),&
 \sup_s\sum_b J(bq-sd)&\ll e,\\
 \sum_{aq-rd\ne0}H(aq-rd)&\ll q/U,&
 \sup_r\sum_a H(aq-rd)&\ll1+1/U.
 \end{aligned}
 \tag{2}
$$
For the first estimate use
$\sum_{1\le l\le Y}(l,d)\le\sum_{f\mid d}f\lfloor Y/f\rfloor
\le Y\tau(d)$ and sum dyadically. The other estimates follow
by comparison with integrals of decreasing functions, on both
sides of the maximum. In particular the sum for $H$ with zero
removed costs $O(q/U)$ even for $U>q$.

## The two axes and the remaining terms

If $aq-rd=0$ then $a=r=0$. We use
$|\mathcal K(0,g;d)|\le(g,d)$. Indeed inversion permutes units.
At prime powers $p^l$ the sum is
$p^l1_{p^l\mid g}-p^{l-1}1_{p^{l-1}\mid g}$ by subtraction,
and the Chinese remainder theorem multiplies these sums up to
unit changes of frequency. The modulus one gives one.
Using $(cb,d)\le(k,d)(b,d)$, (1), and (2) gives a bound
$O(Uq(k,d)\tau(d)\rho)$ on this part.

For $aq-rd\ne0$, W costs at most
$\tau(d)\sqrt{d(k,d)}\sqrt{(b,d)}$. Use Cauchy–Schwarz
with weights $HJ$. By (1) and (2),
$$
 \sum|\widehat F|^2 HJ\ll he(1+1/U)\rho^2,\qquad
 \sum(b,d)HJ\ll(q/U)eq\tau(d).
$$
Restoring the prefactors gives
$$
 \ll \tau(d)^{3/2}\sqrt{d(k,d)h}\,q\sqrt{1+U}\,\rho.
$$
In particular $b=0$ with $s\ne0$ was allowed with its full
gcd cost.

Sum over $e\mid |k|$, $d\le3D$, and $0<|k|\le27K$. Use
$\sqrt{(k,d)}\le(k,d)$ and
$$
 \sum_{d\le3D}(k,d)\le3D\tau(|k|),\qquad
 \sum_{1\le k\le27K}\sqrt{(k,Q)}
 \le27K\sum_{i\ge0}3^{-i/2}.
$$
The fixed powers of divisor counts cost
$O_\varepsilon((2DK)^\varepsilon)$. Thus the off-diagonal
part of the second moment is
$$
 \ll_\varepsilon
 \rho(2DK)^\varepsilon KQ(D^{3/2}\sqrt{1+U}+DU).
$$
Add the diagonal and use $\rho\le |B|/Q$ in the initial
Cauchy–Schwarz estimate to finish (b).
