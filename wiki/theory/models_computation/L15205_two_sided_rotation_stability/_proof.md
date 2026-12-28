---
name: theory/models_computation/L15205_two_sided_rotation_stability/_proof
desc: |
  At a min-cut the path is the ceiling path plus a nonnegative excess,
  which gives the largest value exactly from below; subadditivity of
  the ceiling bounds every rotation by the rotated excess. The mirror
  argument at a max-cut treats the smallest value. Geometric sums
  bound the weights. For integer cycles the product of the points
  bounds the letters by 2, so support one is a unit carry; a monomial
  difference, L1064 and a block factor rule out support zero and one.
tags: []
sources: []
created: 2026-12-24T23:38:08Z
updated: 2026-12-24T23:38:08Z
---

# theory/models_computation/L15205_two_sided_rotation_stability/_proof

***

This proves
[[theory/models_computation/L15205_two_sided_rotation_stability/_index|L15205]]
in the notation of its statement. Clauses (i)-(iv) use nothing beyond
the definitions. Clause (v) uses, on coprime types, the one-carry
exclusion of
[[theory/g0_cycles/L1064_one_carry_mechanical_cycle_exclusion/_index|L1064]].

## 1. Paths

Write $u$ for the word with path $U$ and $l$ for the word with path
$L$; both have type $(K,A)$ since $U_{n+K}=U_n+A$ and
$L_{n+K}=L_n+A$. Put $H^u_n=U_n-n\theta\in[0,1)$ and
$\varphi_n=n\theta-L_n\in[0,1)$.

**(a) Subadditivity.** For all integers $r,j$,
$$
 U_{r+j}\le U_r+U_j,\qquad L_{r+j}\ge L_r+L_j,
$$
because $\lceil x+y\rceil\le\lceil x\rceil+\lceil y\rceil$ and
$\lfloor x+y\rfloor\ge\lfloor x\rfloor+\lfloor y\rfloor$.

**(b) Cuts.** $P^r_j=j\theta+H_{r+j}-H_r$, and $H$ is $K$-periodic.
If $r$ is a min-cut, then $P^r_j\ge j\theta$, and since $P^r_j$ is an
integer, $P^r_j\ge U_j$. So $t_j=P^r_j-U_j\ge0$, $t_0=0$, and
$t_{j+K}=t_j$ for the extension of $t$ to all $j$, since both
$P^r$ and $U$ gain $A$ over $K$ steps. In the same way a max-cut gives
$P^r_j\le L_j$ and a $K$-periodic $s\ge0$ with $s_0=0$.

**(c) Residues.** $KH^u_j=K\lceil jA/K\rceil-jA$ is the least
nonnegative residue of $-jA$ modulo $K$, and $K\varphi_j$ is that of
$jA$. The map $j\mapsto jA$ is an endomorphism of $\mathbb Z/K$ with
kernel of size $g$ and image $g\mathbb Z/K\mathbb Z$. Hence, as $j$
runs over $0,\dots,K-1$, each of $H^u_j$ and $\varphi_j$ takes each
value $0,1/k,\dots,(k-1)/k$ exactly $g$ times. (For $A=0$ this reads
$g=K$, $k=1$, all values $0$.)

**(d) The profiles do not depend on the cut.** Let $r_0$ be a min-cut
with profile $t$, and let $v$ be the rotation of $w$ at $r_0$. Its
path is $Q_n=U_n+t_n$ for all $n$, and $H^v_n=H^u_n+t_n\ge0$ with
$H^v_0=0$. Every min-cut of $w$ is $r_0+r$ for an $r$ with
$H^v_r=0$, that is $H^u_r=0$ and $t_r=0$. Then $r\theta$ is an
integer, so $U_{r+j}=r\theta+U_j=U_r+U_j$, and the profile at $r_0+r$
is
$$
 Q_{r+j}-Q_r-U_j=U_{r+j}+t_{r+j}-U_r-U_j=t_{r+j}.
$$
It is a cyclic shift of $t$, so $\Theta^+$ and the multiset of
excesses are the same. The same computation with $L$, $\varphi$ and
$s$ shows that $\Theta^-$ and $\sigma$ do not depend on the max-cut.

## 2. Clause (i)

Rotation does not change the set of rotation values, so the chosen
min-cut may be taken to be $0$: $E_n=U_n+t_n$ for all $n$. Then
$$
 V_0=\sum_jc_j\alpha^{U_j+t_j}
   =N_U+N_U\sum_j\pi^+_j(\alpha^{t_j}-1).
$$
Since $M^+\ge V_0$, this gives $\rho^+\ge\sum_j\pi^+_j(\alpha^{t_j}-1)$,
and every term $\alpha^{t_j}-1$ is nonnegative, so the sum is at least
$\min_j\pi^+_j\,\Theta^+$.

For any $r$, by (a) and $t_r\ge0$,
$$
 P^r_j=(U_{r+j}-U_r)+t_{r+j}-t_r\le U_j+t_{r+j}.
$$
As $c_j>0$ and $\alpha>1$,
$$
 V_r\le\sum_jc_j\alpha^{U_j}\alpha^{t_{r+j}}
 =N_U+N_U\sum_j\pi^+_j(\alpha^{t_{r+j}}-1)
 \le N_U\Bigl(1+\max_j\pi^+_j\sum_{n\in\mathbb Z/K}(\alpha^{t_n}-1)\Bigr),
$$
because $j\mapsto r+j$ permutes $\mathbb Z/K$ and every term is
nonnegative. The last sum is $\Theta^+$. Taking the maximum over $r$
gives $\rho^+\le\max_j\pi^+_j\,\Theta^+$.

## 3. Clause (ii)

Take the chosen max-cut to be $0$: $E_n=L_n-s_n$. Then
$$
 V_0=\sum_jc_j\alpha^{L_j-s_j}=N_L-N_L\sum_j\pi^-_j(1-\alpha^{-s_j}),
$$
and $M^-\le V_0$ gives the two lower bounds. For any $r$, by (a) and
$s_r\ge0$,
$$
 P^r_j=(L_{r+j}-L_r)-s_{r+j}+s_r\ge L_j-s_{r+j},
$$
so
$$
 V_r\ge N_L-N_L\sum_j\pi^-_j(1-\alpha^{-s_{r+j}})
 \ge N_L\bigl(1-\max_j\pi^-_j\,\Theta^-\bigr).
$$
Taking the minimum over $r$ gives $\rho^-\le\max_j\pi^-_j\,\Theta^-$.

Sections 2 and 3 use only $c_j>0$.

## 4. Clause (iii)

Let $c_j=\beta^{K-1-j}$ and $\lambda=\log_\alpha\beta$, so
$\delta=A-K\lambda$ and $\theta-\lambda=\delta/K$. Then
$$
 \beta^{K-1-j}\alpha^{U_j}=\beta^{K-1}\alpha^{\gamma_j},\qquad
 \gamma_j=U_j-j\lambda=H^u_j+j\delta/K,
$$
and $\pi^+_j=\alpha^{\gamma_j}/\sum_i\alpha^{\gamma_i}$. Likewise
$\pi^-_j=\alpha^{\gamma^-_j}/\sum_i\alpha^{\gamma^-_i}$ with
$\gamma^-_j=L_j-j\lambda=-\varphi_j+j\delta/K$. For $0\le j<K$ the
term $j\delta/K$ lies between $0$ and $\delta$.

By 1(c),
$$
 S=\sum_{i<K}\alpha^{H^u_i}=g\sum_{m<k}\alpha^{m/k}
   =\frac{g(\alpha-1)}{\alpha^{1/k}-1},\qquad
 S^-=\sum_{i<K}\alpha^{-\varphi_i}=\frac{g(1-\alpha^{-1})}{1-\alpha^{-1/k}}.
$$
With $x=\ln\alpha/k$, the inequalities $x\le e^x-1\le xe^x$ and
$xe^{-x}\le1-e^{-x}\le x$ give, using $gk=K$,
$$
 \frac{K(\alpha-1)}{\alpha^{1/k}\ln\alpha}\le S\le\frac{K(\alpha-1)}{\ln\alpha},
 \qquad
 \frac{K(1-\alpha^{-1})}{\ln\alpha}\le S^-\le
 \frac{K(1-\alpha^{-1})\alpha^{1/k}}{\ln\alpha}.
$$
Since $|\gamma_j-H^u_j|\le|\delta|$ and $\gamma_j-H^u_j$ has the sign
of $\delta$,
$$
 \alpha^{\min(\delta,0)}S\le\sum_i\alpha^{\gamma_i}\le\alpha^{\max(\delta,0)}S,
$$
and the same holds for $\gamma^-$ and $S^-$.

*The weights $\pi^+$.* Here $\min(\delta,0)\le\gamma_j\le
(k-1)/k+\max(\delta,0)$. Hence
$$
 \pi^+_j\ge\frac{\alpha^{\min(\delta,0)}}{\alpha^{\max(\delta,0)}S}
 =\frac{\alpha^{-|\delta|}}S\ge\frac{\alpha^{-|\delta|}\ln\alpha}{(\alpha-1)K}=\kappa_-,
$$
$$
 \pi^+_j\le\frac{\alpha^{(k-1)/k+\max(\delta,0)}}{\alpha^{\min(\delta,0)}S}
 =\frac{\alpha^{1-1/k+|\delta|}}S
 \le\frac{\alpha^{1+|\delta|}\ln\alpha}{(\alpha-1)K}=\kappa_+.
$$

*The weights $\pi^-$.* Here $-(k-1)/k+\min(\delta,0)\le\gamma^-_j
\le\max(\delta,0)$. Hence
$$
 \pi^-_j\ge\frac{\alpha^{-1+1/k-|\delta|}}{S^-}
 \ge\frac{\alpha^{-1+1/k-|\delta|}\ln\alpha}{K(1-\alpha^{-1})\alpha^{1/k}}=\kappa_-,
 \qquad
 \pi^-_j\le\frac{\alpha^{|\delta|}}{S^-}
 \le\frac{\alpha^{|\delta|}\ln\alpha}{K(1-\alpha^{-1})}=\kappa_+.
$$

With (i), (ii) and $\Theta^\pm\ge0$ this gives
$\kappa_-\Theta^\pm\le\rho^\pm\le\kappa_+\Theta^\pm$.

*Sharpness of the weight bounds.* Put $\Lambda=\ln\alpha/(\alpha-1)$.
For $\pi^+$ take $j=0$, where $\gamma_0=0$:
$\pi^+_0\le\alpha^{|\delta|}/S\le\alpha^{1/k+|\delta|}\Lambda/K$. Take
$j^*$ with $H^u_{j^*}=(k-1)/k$: $\gamma_{j^*}\ge(k-1)/k-|\delta|$ and
$\sum_i\alpha^{\gamma_i}\le\alpha^{|\delta|}S\le\alpha^{|\delta|}K/\Lambda$,
so $\pi^+_{j^*}\ge\alpha^{1-1/k-2|\delta|}\Lambda/K$. For $\pi^-$ take
$j^*$ with $\varphi_{j^*}=(k-1)/k$: $\gamma^-_{j^*}\le-(k-1)/k+|\delta|$
and $\sum_i\alpha^{\gamma^-_i}\ge\alpha^{-|\delta|}S^-
\ge\alpha^{-|\delta|}K/(\alpha\Lambda)$, so
$\pi^-_{j^*}\le\alpha^{1/k+2|\delta|}\Lambda/K$. Take $j=0$, where
$\gamma^-_0=0$: $\sum_i\alpha^{\gamma^-_i}\le\alpha^{|\delta|}S^-
\le\alpha^{|\delta|+1/k}K/(\alpha\Lambda)$, so
$\pi^-_0\ge\alpha^{1-1/k-|\delta|}\Lambda/K$. These are the stated
bounds on $K\min_j\pi^\pm_j$ and $K\max_j\pi^\pm_j$. With
$K\kappa_-=\alpha^{-|\delta|}\Lambda$, $K\kappa_+=\alpha^{1+|\delta|}\Lambda$
and the weight bounds above they give
$$
 1\le\frac{\min_j\pi^\pm_j}{\kappa_-}\le\alpha^{1/k+3|\delta|},\qquad
 \alpha^{-1/k-3|\delta|}\le\frac{\max_j\pi^\pm_j}{\kappa_+}\le1.
$$
If $\lambda$ is irrational, its continued-fraction convergents $A/K$,
in lowest terms, give types with $|\delta|=|A-K\lambda|<1/K$ and
$k=K\to\infty$, along which all four ratios tend to $1$. If
$\lambda=p/q$ in lowest terms, then $\delta=(Aq-Kp)/q$ is a multiple
of $1/q$, so $|\delta|<1/q$ forces $\delta=0$, $A/K=p/q$ and $k=q$;
there the window is not approached in this way.

## 5. Clause (iv)

Let $\alpha=2$, $\beta=3$, $e_j\ge1$ and $D=2^A-3^K>0$, so
$\delta>0$, $\kappa_-=2^{-\delta}\ln2/K$, and $P^r_j\ge j$.

*The transport identity.* For every $r$,
$$
 3V_r+D=\sum_{j=0}^{K-1}3^{K-j}2^{P^r_j}+2^A-3^K
 =\sum_{i=0}^{K-2}3^{K-1-i}2^{P^r_{i+1}}+2^{P^r_K},
$$
since the term $j=0$ is $3^K$ and $P^r_K=A$. As
$P^r_{i+1}=e_r+P^{r+1}_i$ for $0\le i<K$, the right side is
$2^{e_r}V_{r+1}$. So $2^{e_r}V_{r+1}=3V_r+D$, with indices modulo $K$
($V_{r+K}=V_r$).

*The cycle of $x_0$.* $V_r$ is odd: its term $j=0$ is $3^{K-1}$ and every
other term has $P^r_j\ge1$. $D$ is odd. So $x_r=V_r/D$ is a positive
rational with odd numerator and denominator, that is, odd. By the
identity, $T(x_r)=(3x_r+1)/2=2^{e_r-1}x_{r+1}$, and the next
$e_r-1$ steps halve the even values $2^ix_{r+1}$, $i\ge1$, down to
$x_{r+1}$. So $T$ takes $e_r$ steps from $x_r$ to $x_{r+1}$, each
with one halving, counting the one in $(3x+1)/2$. As $\sum_re_r=A$ and
$x_K=x_0$, $T^A(x_0)=x_0$, and the odd ones among $T^i(x_0)$,
$0\le i<A$, are $x_0,\dots,x_{K-1}$ in this order. If $w$ is a power
of a word of length $K'<K$, then $V_{r+K'}=V_r$ and the $x_r$ repeat.
If $x_r=x_{r'}$ with $0\le r<r'<K$, then $r'-r$ is a period of the
sequence $(x_n)_{n\in\mathbb Z/K}$, since $x_n$ determines $x_{n+1}$,
and of $(e_n)$, since $x_n$ determines $e_n$; so is
$\gcd(r'-r,K)<K$, and $w$ is a power of a shorter word.

*Uniqueness.* Let $y_0>0$ be odd with $T^A(y_0)=y_0$, and let the odd
ones among $T^i(y_0)$, $0\le i<A$, be $y_0,\dots,y_{K-1}$ in order,
with $e_r$ halvings from $y_r$ to $y_{r+1}$ and $y_K=y_0$. Then
$2^{e_r}y_{r+1}=3y_r+1$, and induction gives
$2^{E_j}y_j=3^jy_0+\sum_{i<j}3^{j-1-i}2^{E_i}$. At $j=K$ this is
$Dy_0=V_0$, so $y_0=x_0$, and the same at the other starting points
gives $y_r=x_r$.

*The least element.* An even element $x>0$ of the cycle of $x_0$ is
followed by $x/2<x$, so the least element of the cycle is odd:
$x_{\min}=M^-/D$. By (ii) and (iii),
$M^-=N_L(1-\rho^-)\le N_L(1-\kappa_-\Theta^-)$, which is
the first bound. Every term of $\Theta^-$ is nonnegative and each
term with $s_j\ge1$ is at least $1-2^{-1}=1/2$, so
$\Theta^-\ge\sigma/2$, which gives the second bound.

*Other maps.* For odd $m\ge1$ and odd $d$ and a positive cycle of
$x\mapsto(mx+d)/2^e$ on the odd points, with halving counts $e_r$, the
same induction gives $(2^A-m^K)y_0=dV_0$ with $\beta=m$, so
$y_r=dV_r/D$. When $d/D>0$ the least odd point is $(d/D)M^-$, and (ii)
and (iii) bound it by $(d/D)N_L(1-\kappa_-\Theta^-)$ with
$\delta=A-K\log_2m$.

## 6. Clause (v)

Assume in addition that the $x_r$ are pairwise distinct integers and
that the cycle is not $\{1,2\}$. If $K=1$, then $x_0=1/(2^A-3)$ is a
positive integer only for $A=2$, $x_0=1$, which is the cycle
$\{1,2\}$. So $K\ge2$. $D$ is prime to $6$, since $A,K\ge1$.

*The letters of $l$ are $1$ and $2$.* This step uses that the points
are integers. By (iv), $2^{e_r}x_{r+1}=3x_r+1$ for every $r$, with
indices modulo $K$. Multiplying over $r<K$ and using
$\prod_rx_{r+1}=\prod_rx_r$ gives
$$
 2^A=\prod_{r<K}\Bigl(3+\frac1{x_r}\Bigr).
$$
The $x_r$ are odd positive integers. If $x_r=1$ for some $r$, then
$2^{e_r}x_{r+1}=4$ with $x_{r+1}$ odd, so $x_{r+1}=1$; inductively every
$x_r$ is $1$, against distinctness with $K\ge2$. Hence every
$x_r\ge3$, so $2^A\le(10/3)^K<4^K$ and $\theta<2$. As $D>0$,
$\theta>\log_23>1$. So every letter $l_n=L_{n+1}-L_n$ is $1$ or $2$,
and $L_m\ge m$ for $m\ge0$.

Let $r_1$ be a max-cut and $v$ the rotation of $w$ at $r_1$, with path
$L-s$. The rotation values of $v$ are those of $w$, so $D$ divides
every one of them.

*Support zero.* Then $v=l$.

If $g\ge2$, then $L_{j+k}=L_j+A/g$, so $l$ has period $k<K$ and its
rotation by $k$ is $l$ itself. Hence $x_{r_1+k}=x_{r_1}$, against
distinctness.

If $g=1$, the rotation of $l$ at $r$ has path
$L_{r+j}-L_r=\lfloor j\theta+\varphi_r\rfloor$, and by 1(c) there are
$r,r'$ with $\varphi_r=(K-1)/K$ and $\varphi_{r'}=(K-2)/K$. Write
$jA=qK+\varrho$ with $0\le\varrho<K$. Then
$$
 \lfloor (jA+K-1)/K\rfloor=q+[\varrho\ge1]=U_j,\qquad
 \lfloor (jA+K-2)/K\rfloor=q+[\varrho\ge2]=U_j-[\varrho=1].
$$
There is exactly one $j_0\in\{1,\dots,K-1\}$ with $j_0A\equiv1$
modulo $K$, so the two rotation values differ by
$3^{K-1-j_0}(2^{U_{j_0}}-2^{U_{j_0}-1})=3^{K-1-j_0}2^{U_{j_0}-1}$.
$D$ divides both, and is prime to $6$, so $D=1$. Then
$2^A=3^K+1\ge10$, so $A\ge4$ and $3^K\equiv7\pmod8$, but $3^K$ is
$1$ or $3$ modulo $8$. This is a contradiction.

*Support one.* Then $s=d\,1_m$ for one $m$ and one integer $d\ge1$,
and $m\ne0$ since $s_0=0$, so $1\le m\le K-1$. The letters of $v$ are
$l_n+s_n-s_{n+1}$, so $v$ arises from $l$ by replacing $l_{m-1}$ by
$l_{m-1}-d$ and $l_m$ by $l_m+d$. The letter $l_{m-1}-d$ is a letter
of $w$, hence at least $1$, and $l_{m-1}\le2$, so $d=1$: $s=1_m$, and
$v$ arises from $l$ by replacing $l_{m-1}$ by $l_{m-1}-1$ and $l_m$
by $l_m+1$.

If $g=1$, this is the word that L1064's statement treats, with its
$v_i=\lfloor(i+1)A/K\rfloor-\lfloor iA/K\rfloor=l_i$, positions $i=m-1$
and $i+1=m$, and $\sigma=-1$ in its notation. Its hypotheses hold:
$K\ge2$, $\gcd(A,K)=1$, $2^A>3^K$, and every letter of $v$ is a letter
of $w$, hence positive. L1064 states that $2^A-3^K$ does not divide
$\rho(v)=\sum_i3^{K-1-i}2^{E_i(v)}$, which is the rotation value $V_0$
of $v$. This contradicts integrality of $x_{r_1}$.

If $g\ge2$, put $a=A/g$ and
$P=\sum_{r<g}2^{ar}3^{k(g-1-r)}$, so that $D=(2^a-3^k)P$ and $P>1$.
Since $l$ is the $g$-th power of its first $k$ letters $b$, its path
is $L_{rk+j}=ra+L^b_j$, and
$$
 \sum_{j<K}3^{K-1-j}2^{L_j}
 =\sum_{r<g}3^{k(g-1-r)}2^{ar}\sum_{j<k}3^{k-1-j}2^{L^b_j}
$$
is divisible by $P$. Only the term $j=m$ changes from $l$ to $v$, so
the value of $v$ at $0$ is
$$
 \sum_j3^{K-1-j}2^{L_j}-3^{K-1-m}2^{L_m-1},
$$
with $L_m-1\ge0$. If $D$ divides it, so does $P$, and then $P$
divides $3^{K-1-m}2^{L_m-1}$. But $P$ divides $D$, so it is prime to
$6$, and $P=1$. This is a contradiction.

Hence $\sigma\ge2$, $\Theta^-\ge1$, and (iv) gives
$x_{\min}\le(N_L/D)(1-2^{-\delta}\ln2/K)$.
