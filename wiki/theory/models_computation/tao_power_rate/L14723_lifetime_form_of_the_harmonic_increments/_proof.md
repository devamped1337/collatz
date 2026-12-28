---
name: theory/models_computation/tao_power_rate/L14723_lifetime_form_of_the_harmonic_increments/_proof
desc: |
  Condition on the first gap to move the law one step along the
  odd map. Exchange the sum over sites with the sum over starts,
  which telescopes. Two elementary integrals give the first signed
  sum. The increment identity of L15049 turns the sums into the
  centered harmonic sum. For 3x+5 the inverse site -1 adds a source
  at 1.
tags: []
sources: []
created: 2026-12-27T06:56:47Z
updated: 2026-12-27T06:56:47Z
---

# theory/models_computation/tao_power_rate/L14723_lifetime_form_of_the_harmonic_increments/_proof

***

For [[theory/models_computation/tao_power_rate/L14723_lifetime_form_of_the_harmonic_increments/_index|L14723]].
Use the notation of the statement. Every sum over $x$, $y$ or $z$
runs over positive odd integers. Sections 1 to 5 use no other
claim. Section 6 and the last step of each part of Section 7 use
the statement of
[[theory/models_computation/tao_power_rate/L15049_harmonic_sampling_and_reflection/_index|L15049]]:
for $d\in\{1,-1,5\}$,
$$
 G(R_{j+1}^{(d)})-G(R_j^{(d)})=\frac\lambda2-D_j^{(d)}+
 \frac32R_j^{(5)}(-1)\,[d=5],\qquad
 D_j^{(d)}=d\sum_x\frac{R_j^{(d)}(x)}{x(3x+d)} .
$$
For $d=1$ the sum $D_j^{(1)}$ is the $D_j$ of the statement, since
$u_j(y)/(3y+1)=R_j(y)/(y(3y+1))$.

## 1. Transport

**Lemma 1.** For $j\ge0$ and every $y$,
$u_{j+1}(y)=\sum_{Sx=y}b(x)u_j(x)$, and the series converges.

*Proof.* Let $Y'=\sum_{1\le i\le j}3^{i-1}2^{-(H_{i+1}-g_1)}$. It
is built from the gaps $g_2,\dots,g_{j+1}$, so it is independent
of $g_1$ and has the law of $Y_j$. Taking the factor $2^{-g_1}$
out of every term of $Y_{j+1}$ gives
$Y_{j+1}\equiv2^{-g_1}(1+3Y')$ modulo $3^{j+1}$, and $3Y'$ modulo
$3^{j+1}$ depends only on $Y'$ modulo $3^j$. Condition on
$g_1=g$:
$$
 \Pr(Y_{j+1}\equiv y)=\sum_{g\ge1}2^{-g}\,
 \Pr\bigl(1+3Y'\equiv2^gy\bmod3^{j+1}\bigr).
$$
If $2^gy\not\equiv1$ modulo $3$ the event is empty. Otherwise
$x=(2^gy-1)/3$ is an integer and the event is $Y'\equiv x$ modulo
$3^j$, of probability $3^{-j}R_j(x)$. Hence
$$
 R_{j+1}(y)=3\sum_{g\ge1,\ 3\mid2^gy-1}2^{-g}\,
 R_j\Bigl(\frac{2^gy-1}3\Bigr). \tag{1.1}
$$
For such $g$ the integer $x$ is positive, because $2^gy\ge2$. It
is odd, because $3x=2^gy-1$ is odd. And $3x+1=2^gy$ with $y$ odd,
so $a(x)=g$ and $Sx=y$. Conversely, if $x$ is positive and odd
with $Sx=y$, then $2^{a(x)}y=3x+1$, so $x$ is the site of
$g=a(x)$. So the sites in (1.1) are exactly the $x$ with $Sx=y$,
each once, and $2^{-g}=y/(3x+1)$. Dividing (1.1) by $y$ gives
$$
 u_{j+1}(y)=\sum_{Sx=y}\frac{3R_j(x)}{3x+1}
 =\sum_{Sx=y}b(x)\,u_j(x).
$$
The series converges because $R_j\le3^j$ and the terms are at
most $3^{j+1}2^{-g}/y$. $\square$

## 2. Exchange of sums

For a function $h\ge0$ on the positive odd integers, with values
in $[0,\infty]$, induction on $n$ gives
$$
 (A^nh)(y)=\sum_{S^nx=y}b_n(x)\,h(x). \tag{2.1}
$$
Indeed $(A^{n+1}h)(y)=\sum_{Sz=y}b(z)\sum_{S^nx=z}b_n(x)h(x)$, and
$b(S^nx)b_n(x)=b_{n+1}(x)$. Every $x$ has exactly one image
$S^nx$. So for $f\ge0$, by Tonelli's theorem,
$$
 \sum_yf(y)\,(A^nh)(y)=\sum_xf(S^nx)\,b_n(x)\,h(x). \tag{2.2}
$$
For a real $h$ with $A^n|h|$ finite at every site, (2.1) holds
for $h$, and (2.2) holds for real $f$ and $h$ whenever
$\sum_y|f(y)|(A^n|h|)(y)$ is finite.

By Lemma 1, $u_j=A^ju_0$ with $u_0(x)=1/x$, and more generally
$u_{j+k}=A^ku_j$. The sum $D_j$ is finite, because $R_j\le3^j$
and $\sum_y1/(y(3y+1))$ converges.

**Lemma 2.** For $j,K,m\ge0$,
$$
 D_j=\sum_x\frac{b_j(x)-b_{j+1}(x)}{x},\qquad
 \sum_{k<K}D_{j+k}=\sum_xu_j(x)\,(1-b_K(x)),\qquad
 \sum_{j<m}D_j=\sum_x\frac{1-b_m(x)}{x},
$$
with all terms nonnegative.

*Proof.* Apply (2.2) with $f=1-b$, $h=u_j$ and $n=k$:
$$
 D_{j+k}=\sum_y(1-b(y))\,(A^ku_j)(y)
 =\sum_xu_j(x)\,b_k(x)\,(1-b(S^kx))
 =\sum_xu_j(x)\,(b_k(x)-b_{k+1}(x)).
$$
Since $0<b<1$, the terms are nonnegative. Summing over $k<K$
inside the sum over $x$ telescopes and gives the second identity.
The first is the display at $j=0$ with $k$ renamed $j$, and the
third is the case $j=0$, $K=m$, both with $u_0(x)=1/x$. $\square$

Since $3z+1=2^{a(z)}Sz$, the product telescopes:
$$
 b_m(x)=\prod_{i<m}\frac{3S^ix}{2^{a(S^ix)}S^{i+1}x}
 =\frac{3^mx}{2^{H_m(x)}S^mx},
$$
which gives the last form in clause (a). This proves (a).

**Lemma 3.** For $0\le k\le N$ put $r_k=R_{k+1}-R_k$. Then
$$
 D_N-D_k=\sum_x\frac{r_k(x)\,(1-b_{N-k}(x))}{x}, \tag{2.3}
$$
and the sum converges absolutely.

*Proof.* By definition $u_{k+1}-u_k=r_k/x$, and
$|r_k(x)|/x\le u_{k+1}(x)+u_k(x)$. For $n\ge k$, by Lemma 1 and
(2.1), $u_{n+1}-u_n=A^{n-k}(r_k/x)$, where $A^{n-k}$ of the
absolute value is at most $u_{n+1}+u_n$. By (2.2) with $f=1-b$,
which applies because $D_{n+1}+D_n$ is finite,
$$
 D_{n+1}-D_n=\sum_x\frac{r_k(x)}{x}\,
 \bigl(b_{n-k}(x)-b_{n-k+1}(x)\bigr).
$$
Sum over $k\le n<N$. The sum of the absolute values is at most
$\sum_x(u_{k+1}(x)+u_k(x))(1-b_{N-k}(x))$, which is
$\sum_{i<N-k}(D_{k+1+i}+D_{k+i})$ by Lemma 2 and is finite. So
the sums may be exchanged, and they telescope to (2.3).
$\square$

## 3. Two closed forms

**The value of $D_0$.** Since $1/(x(3x+1))=1/x-1/(x+1/3)$ is the
integral of $t^{x-1}-t^{x-2/3}\ge0$ over $0<t<1$, monotone
convergence and $\sum_xt^{x-1}=1/(1-t^2)$ give
$$
 D_0=\sum_x\frac1{x(3x+1)}=\int_0^1\frac{1-t^{1/3}}{1-t^2}\,dt
 =\int_0^1\frac{3s^2(1-s)}{1-s^6}\,ds
 =\int_0^1\frac{3s^2\,ds}{(1+s)(s^2+s+1)(s^2-s+1)},
$$
with $t=s^3$ and $1-s^6=(1-s)(1+s)(s^2+s+1)(s^2-s+1)$. The
partial fraction decomposition is
$$
 \frac{3s^2}{(1+s)(s^2+s+1)(s^2-s+1)}
 =\frac1{1+s}-\frac32\,\frac{s+1}{s^2+s+1}+
 \frac12\,\frac{s+1}{s^2-s+1}.
$$
To check it, multiply out with $(1+s)(s^2-s+1)=s^3+1$ and
$(1+s)(s^2+s+1)=s^3+2s^2+2s+1$: the right side has numerator
$(s^4+s^2+1)-\tfrac32(s+1)(s^3+1)+\tfrac12(s+1)(s^3+2s^2+2s+1)
=3s^2$. With
$$
 \int_0^1\frac{ds}{s^2+s+1}=\frac{\pi}{3\sqrt3},\qquad
 \int_0^1\frac{ds}{s^2-s+1}=\frac{2\pi}{3\sqrt3},
$$
which come from the arctangent of $(2s\pm1)/\sqrt3$, with the
logarithms of $s^2+s+1$ and $s^2-s+1$, which change by $\ln3$
and by $0$ over the interval, and with
$s+1=\tfrac12(2s+1)+\tfrac12=\tfrac12(2s-1)+\tfrac32$, the three
integrals are $\ln2$, $\tfrac12\ln3+\pi/(6\sqrt3)$ and
$\pi/\sqrt3$. Hence
$$
 D_0=\ln2-\frac34\ln3-\frac{\pi}{4\sqrt3}+\frac{\pi}{2\sqrt3}
 =\ln2-\frac34\ln3+\frac{\pi}{4\sqrt3}. \tag{3.1}
$$

**The first signed sum.** In increasing order the odd $x$ have
$\epsilon(x)=0,-1,1$ for $x\equiv1,3,5$ modulo $6$. A partial sum
$\sum_{x\le X}\epsilon(x)/x$ differs by at most one term, of size
at most $3/X$, from a sum of complete pairs
$1/(6k+5)-1/(6k+3)$. Each pair is minus the integral of
$t^{6k+2}-t^{6k+4}\ge0$ over $0<t<1$. So the limit exists, and by
monotone convergence
$$
 E_0:=\lim_{X\to\infty}\sum_{x\le X}\frac{\epsilon(x)}x
 =-\int_0^1\frac{t^2(1-t^2)}{1-t^6}\,dt
 =-\int_0^1\frac{t^2\,dt}{t^4+t^2+1}.
$$
Since $t^4+t^2+1=(t^2+t+1)(t^2-t+1)$ and
$t(t^2+t+1)-t(t^2-t+1)=2t^2$,
$$
 \frac{t^2}{t^4+t^2+1}=\frac12\Bigl(\frac t{t^2-t+1}-
 \frac t{t^2+t+1}\Bigr).
$$
With $t=\tfrac12(2t-1)+\tfrac12=\tfrac12(2t+1)-\tfrac12$ and the
two integrals above, the integrals of the two fractions are
$\pi/(3\sqrt3)$ and $\tfrac12\ln3-\pi/(6\sqrt3)$. Hence
$$
 E_0=\frac{\ln3}4-\frac{\pi}{4\sqrt3}. \tag{3.2}
$$
By (3.1), $\lambda/2-D_0=\ln2-\tfrac12\ln3-D_0
=\tfrac14\ln3-\pi/(4\sqrt3)$. So
$$
 E_0=\frac\lambda2-D_0. \tag{3.3}
$$

## 4. The signed form

Since $R_0=1$, the function $r_0$ of Lemma 3 is $\epsilon$. By
(2.3) with $k=0$ and $N=n$,
$D_n-D_0=\sum_x\epsilon(x)(1-b_n(x))/x$, absolutely convergent.
Therefore
$$
 \sum_{x\le X}\frac{\epsilon(x)\,b_n(x)}x
 =\sum_{x\le X}\frac{\epsilon(x)}x-
 \sum_{x\le X}\frac{\epsilon(x)\,(1-b_n(x))}x
 \longrightarrow E_0-(D_n-D_0)=\frac\lambda2-D_n
$$
as $X\to\infty$, by (3.3). With (3.1) this proves (b).

## 5. Centering

Let $f\ge0$ be a function on the integers of period $P=3^j$ whose
sum over one period is $P$. The $P$ odd integers in an interval
$(2kP,2(k+1)P)$ represent every class modulo $P$ once, because
$x$ and $x+P$ have opposite parity. So $f$ and the constant $1$
have the same sum $P$ over these integers.

Fix $k\ge1$ and put $c=1/(2(k+1)P)$. Over the odd $x$ in
$(2kP,2(k+1)P)$,
$$
 B_k:=\sum\frac{f(x)-1}x=\sum f(x)\Bigl(\frac1x-c\Bigr)-
 \sum\Bigl(\frac1x-c\Bigr),
$$
and $0\le1/x-c\le1/(2kP)-c$. Both sums on the right lie between
$0$ and $P(1/(2kP)-c)=\tfrac12(1/k-1/(k+1))$, so
$|B_k|\le\tfrac12(1/k-1/(k+1))$. A sum over an initial part of
the same interval is at most $\sum(f(x)+1)/x\le1/k$ in absolute
value. Hence the limit $G(f)$ exists, and
$$
 G(f)=\sum_{x<2P}\frac{f(x)-1}x+E,\qquad|E|\le\frac12 .
$$
Put $Q(f)=\sum_{x\le P}(f(x)-1)/x$. Then
$$
 G(f)-Q(f)=\sum_{P<x<2P}\frac{f(x)}x-\sum_{P<x<2P}\frac1x+E .
$$
The first sum lies in $[0,1]$, because its weights are below
$1/P$ and $f$ has total at most $P$. The second lies in
$[0,1/2]$, because it has $(P-1)/2$ terms below $1/P$. Therefore
$$
 -1\le G(f)-Q(f)\le\frac32 . \tag{5.1}
$$
Each $R_j$ is such a function, with $Q(R_m)=Q_m$.

## 6. Consequences of the increment identity

By L15049 at $d=1$,
$G(R_{j+1})-G(R_j)=\lambda/2-D_j$, and $G(R_0)=G(1)=0$.

**The stored mass.** Summing over $j<m$ and using Lemma 2,
$$
 G(R_m)=\frac{m\lambda}2-\sum_{j<m}D_j
 =\frac{m\lambda}2-\sum_x\frac{1-b_m(x)}x .
$$
Summing over the depths $j,\dots,j+K-1$ and using the second
identity of Lemma 2,
$$
 G(R_{j+K})-G(R_j)=\frac{K\lambda}2-\sum_xu_j(x)\,(1-b_K(x)).
$$
Every term of the last sum is nonnegative. Keeping the term of
one site $y$ gives
$u_j(y)(1-b_K(y))\le K\lambda/2+G(R_j)-G(R_{j+K})$.

**The signed forms.** Fix $0\le k<m$. By the definition of $G$
and the increment identity,
$$
 \lim_{X\to\infty}\sum_{x\le X}\frac{r_k(x)}x
 =G(R_{k+1})-G(R_k)=\frac\lambda2-D_k .
$$
For $k\le n<m$ subtract the absolutely convergent sum (2.3) with
$N=n$:
$$
 \lim_{X\to\infty}\sum_{x\le X}\frac{r_k(x)\,b_{n-k}(x)}x
 =\frac\lambda2-D_k-(D_n-D_k)=\frac\lambda2-D_n .
$$
Summing over $k\le n<m$, with
$\Lambda_{m-k}=\sum_{k\le n<m}b_{n-k}$,
$$
 \lim_{X\to\infty}\sum_{x\le X}\frac{r_k(x)\,\Lambda_{m-k}(x)}x
 =\sum_{k\le n<m}\Bigl(\frac\lambda2-D_n\Bigr)=G(R_m)-G(R_k).
$$
At $k=0$ the weight $r_0$ is $\epsilon$.

**The bound for $Q_m$.** By (5.1), $Q_m\le G(R_m)+1$, and
$G(R_m)\le m\lambda/2$ because $1-b_m\ge0$. This proves (c).

## 7. The offsets $-1$ and $5$

Let $d\in\{-1,5\}$. For a positive odd $x$ the integer $3x+d$ is
even and positive, so $S_dx$ is a positive odd integer. Write
$u_j(y)=R_j^{(d)}(y)/y$, $b=\beta_d$ and $A$ for the operator
$(Af)(y)=\sum_{S_dx=y}b(x)f(x)$ over positive odd $x$. Then
$D_j^{(d)}=\sum_y(1-b(y))u_j(y)$, since $1-b(y)=d/(3y+d)$.

**Transport.** By definition $R_j^{(d)}(y)=3^j\Pr(dY_j\equiv y)$.
As in Section 1, $dY_{j+1}\equiv2^{-g_1}(d+3dY')$, so
$$
 R_{j+1}^{(d)}(y)=3\sum_{g\ge1,\ 3\mid2^gy-d}2^{-g}\,
 R_j^{(d)}\Bigl(\frac{2^gy-d}3\Bigr).
$$
The integer $x=(2^gy-d)/3$ is odd, and $3x+d=2^gy$. If $x$ is
positive, then $S_dx=y$ with gap $g$, and every positive odd $x$
with $S_dx=y$ arises once, as in Section 1.

**The offset $-1$.** Here $x=(2^gy+1)/3$ is always positive.
Hence $u_{j+1}=Au_j$. In this case $b=3x/(3x-1)>1$ and
$1-b(y)=-1/(3y-1)<0$. In (2.2) with $f=1-b$ and $h=u_j\ge0$ every
term has the same sign, and $D_j^{(-1)}$ is finite because
$R_j^{(-1)}\le3^j$. So the proof of Lemma 2 applies and gives
$$
 D_j^{(-1)}=\sum_x\frac{b_j(x)-b_{j+1}(x)}x,\qquad
 \sum_{j<m}D_j^{(-1)}=\sum_x\frac{1-b_m(x)}x,
$$
with every term at most zero, since $b_m\ge1$ increases with $m$.
By L15049 at $d=-1$, summed over $j<m$ from $G(R_0^{(-1)})=0$,
$G(R_m^{(-1)})=m\lambda/2-\sum_x(1-b_m(x))/x$.

**The offset $5$.** Here $x=(2^gy-5)/3\le0$ needs $2^gy\le5$,
so $y=1$ and $g\in\{1,2\}$. For $g=2$ the number $2^gy-5=-1$ is
not divisible by $3$. For $g=1$ it gives $x=-1$. So the only
term of the transport formula at a nonpositive site is the term
$3\cdot2^{-1}R_j^{(5)}(-1)$ at $y=1$. With
$\rho_j=R_j^{(5)}(-1)\ge0$ and $\delta_1$ the indicator of the
site $1$,
$$
 u_{j+1}=Au_j+\frac32\rho_j\,\delta_1 .
$$
Since $3\cdot1+5=8$, the site $1$ is fixed, $S_51=1$, with
$b(1)=3/8$, so by (2.1)
$A^n\delta_1=(3/8)^n\delta_1$. Induction on $j$ gives
$$
 u_j=A^ju_0+\frac32\sum_{i<j}\rho_i\,(3/8)^{j-1-i}\,\delta_1 .
$$
Here $0<b<1$, and $1-b(1)=5/8$. Apply (2.2) to the first term as
in Lemma 2:
$$
 D_j^{(5)}=\sum_x\frac{b_j(x)-b_{j+1}(x)}x+
 \frac32\cdot\frac58\sum_{i<j}\rho_i\,(3/8)^{j-1-i}.
$$
Sum over $j<m$. For fixed $i$ the factor
$\tfrac58\sum_{i<j<m}(3/8)^{j-1-i}$ equals $1-(3/8)^{m-1-i}$.
Hence
$$
 \sum_{j<m}D_j^{(5)}=\sum_x\frac{1-b_m(x)}x+
 \frac32\sum_{i<m}\rho_i\bigl(1-(3/8)^{m-1-i}\bigr).
$$
By L15049 at $d=5$, summed over $j<m$,
$G(R_m^{(5)})=m\lambda/2-\sum_{j<m}D_j^{(5)}+
\tfrac32\sum_{i<m}\rho_i$. Substituting the last display gives
$$
 G(R_m^{(5)})=\frac{m\lambda}2-\sum_x\frac{1-b_m(x)}x+
 \frac32\sum_{i<m}\rho_i\,(3/8)^{m-1-i}.
$$
This proves (d).
