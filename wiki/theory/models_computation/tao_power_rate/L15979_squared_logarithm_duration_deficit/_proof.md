---
name: theory/models_computation/tao_power_rate/L15979_squared_logarithm_duration_deficit/_proof
desc: |
  Pair changes of winner so the tight cycle has zero error in
  either phase. If too few errors remain, align their positions
  and use two auxiliary polynomials to contradict divisibility
  at three. Sum the error counts on disjoint intervals.
tags: []
sources: []
created: 2026-12-27T08:01:42Z
updated: 2026-12-27T08:09:56Z
---

# theory/models_computation/tao_power_rate/L15979_squared_logarithm_duration_deficit/_proof

***

For [[theory/models_computation/tao_power_rate/L15979_squared_logarithm_duration_deficit/_index|L15979]]
use the potential and the repeated pairs from the duration
argument. Sections 2 and 3 adapt the arithmetic of Mo Li,
[A uniform log-squared bound for powers of 3/2](https://hexagonmath.org/pdf/2612.06378),
Sections 2 to 4, to the multiplier $32/9$ and errors depending
on the loss. All logarithms without a base are binary.

## 1. An integer recurrence

Put $\Delta_i=h_{i+1}-h_i$. By (1) and (4) and the initial
step of the [[theory/models_computation/tao_power_rate/L14166_duration_of_an_optimal_inverse_path/_proof|proof of L14166]],
$$
 \begin{aligned}
 2^{\Delta_i}z_i&=3z_{i+1}+\beta_i,\qquad
 0<\beta_i\le1,\qquad \Delta_i\le4,\\
 e_i&=5-2\Delta_i+\Phi_i-\Phi_{i+1}\ge0.
 \end{aligned}                                                    \tag{1}
$$
These hold even for a decrease in duration. The integer losses
on $[a,a+n)$ sum to $E$. By Section 1 of the
[[theory/models_computation/tao_power_rate/L15978_duration_deficit_at_unit_targets/_proof|proof of L15978]],
this interval splits into at most $E+1$ groups. Each has at
most twelve changes outside a single stretch of the direct
cycle with changes $2,3$ and residues $1,2,1$ modulo three.

Write $N=\lfloor n/2\rfloor$. For $0\le j\le N$ set
$$
 c_i=\begin{cases}11&z_i\equiv1\pmod3,\\
                    7&z_i\equiv2\pmod3,\end{cases}
 \qquad t_j=5j+6-(h_{a+2j}-h_a),\qquad
 W_j=2^{t_j}(23z_{a+2j}-c_{a+2j}).
$$
Twice $t_j$ equals $12-\Phi_a+\Phi_{a+2j}$ plus the loss on
the first $2j$ changes. Hence $0\le t_j\le12+E/2$ and $W_j$
is a positive integer. Multiplying
$3z_{i+1}<2^{\Delta_i}z_i\le4z_{i+1}$ and using
$12z_i\le23z_i-c_i\le23z_i$ gives
$$
 12z_a\,2^{j+6}\le W_j\le 23z_a\,2^6(32/9)^j.                    \tag{2}
$$
For $i=a+2j$, $0\le j<N$, put $b_j=9W_{j+1}-32W_j$.
Applying (1) twice gives
$$
 b_j=32\cdot2^{t_j}c_i
 -2^{t_{j+1}}\big(23(2^{\Delta_{i+1}}\beta_i+3\beta_{i+1})+9c_{i+2}\big).
$$
Thus $|b_j|\le 2^{22+E/2}$ since $32\cdot11+23(16+3)+99<2^{10}$.
A pair wholly within a cycle stretch gives zero in either phase.
Indeed $\beta=1$ on both steps, $4\cdot11-23=3\cdot7$,
$8\cdot7-23=3\cdot11$, and $t_{j+1}=t_j$. A stretch of length
$l$ contains at least $l/2-1$ complete pairs aligned with
the partition starting at $a$. The stretches have total length
at least $n-12(E+1)$, so
$$
 \#\{0\le j<N:b_j\ne0\}\le7(E+1).                               \tag{3}
$$

## 2. Aligning the nonzero positions

For an integer $h\ge16$ take $m=8^h$ satisfying
$$
 8m\le N,\qquad m\ge4(20+\log z_a),\qquad E\le2^{3h/2+1}.
$$
We claim that the number $r$ of nonzero $b_j$ on $[m,8m)$ obeys
$$
 8r>3h/2-10.                                                     \tag{4}
$$
Suppose instead $8r\le3h/2-10$. Put $\ell=7m$ and $u=9/32$.
Then
$$
 32W_m+\sum_{j=0}^{\ell-1} b_{m+j}u^j=32u^\ell W_{8m}.           \tag{5}
$$

Set $P=m/16$. For integers $v=0,\ldots,256^r$ consider
the vectors of fractional parts of $vj/P$ at the $r$ offsets
$j$ with $b_{m+j}\ne0$. Two lie in the same half-open cube
of the partition with side $1/256$. Taking their difference
gives an integer $1\le q\le256^r\le2^{3h/2-10}$ and integers
$a_j\ge0$ with $|qj/P-a_j|\le1/256$. For empty support take $q=1$.
Write $L=\lceil P/q\rceil$ and $d=\lfloor L/128\rfloor$. Then
$$
 2^{3h/2+6}\le L\le m/16,\qquad
 a_j\le112q+1\le L/512,\qquad |j-a_jL|\le d.
$$
The last difference is integral and bounded by $L/256+a_j$.

Set $V=u^L$, $Y=32\cdot288^d W_m$ and
$$
 G(T)=\sum_{j:\ b_{m+j}\ne0} b_{m+j}288^d u^{j-a_jL}T^{a_j}
$$
over those offsets. For $|e|\le d$ the factor
$288^du^e=9^{d+e}32^{d-e}$ is integral and at most $2^{10d}$.
Thus $G$ has integer coefficients and by (5)
$$
 Y+G(V)=32\cdot288^du^\ell W_{8m}.
$$
With $M=1+\sum_i|[T^i]G|$, we have
$$
 \log(3M)\le28+3h+E/2+10d\le L/8.                              \tag{6}
$$
Indeed $r\le7m$, $28+3h\le L/32$, $E/2\le L/64$, and
$10d\le5L/64$.

## 3. A multiple of a large power of nine

Put $k=\lfloor\ell/L\rfloor$, $p=\lfloor11k/20\rfloor$,
and $D=2^{\lfloor3L/2\rfloor}$. There exist integer polynomials
$A,B$ of degree at most $p$, with coefficients bounded by $D$
in absolute value and not both zero, such that
$$
 A+BG\equiv0\pmod{T^k}.
$$
Indeed, for pairs with coefficients in $[0,D]$, each of the
first $k$ output coefficients lies in $[-DM,DM]$. By (6)
and $L/8<(\log D)/10$ the number of output lists is at most
$$
 (3DM)^k<(D+1)^{11k/10}<(D+1)^{2(p+1)}.
$$
Subtract two pairs with the same list.

The number $Z=32^{pL}(A(V)-YB(V))$ is an integer divisible
by $9^{kL}$. In fact $(A+BG)(V)$ is divisible by this power in
$\mathbb Z[1/2]$, as is $B(V)(Y+G(V))$ since $\ell\ge kL$.
Their difference has the required divisibility, which survives
clearing powers of two.

We have $|A(V)|,|B(V)|\le2D$. Also $\log W_m\le9m/4$ by (2),
$m\ge4(20+\log z_a)$, and $32/9<4$. Hence
$$
 \log(2D(1+Y))\le7+3L/2+9d+9m/4\le2L+9m/4 .
$$
Consequently
$$
 |Z|\le 2^{(11/4)kL+9m/4+2L}<9^{kL}.
$$
Indeed $\log 9>79/25$ by $9^{25}>2^{79}$, $kL>7m-L$,
$L\le m/16$, and
$(41/100)(7-1/16)>9/4+2/16$. Thus $A(V)=YB(V)$.

For any nonzero integer polynomial $C$ with these coefficient bounds,
let $i$ be its least occupied degree. The term at $i$ has
valuation at three in $[2Li,2L(i+1))$ since $D<9^L$.
All later terms have valuation at least $2L(i+1)$, so
$C(V)\ne0$ and $\lfloor\nu_3(C(V))/(2L)\rfloor=i$.
Moreover
$$
 V^i/2\le |C(V)|\le2DV^i
$$
since $DV/(1-V)<1/2$ by $(32/9)^5>2^9$ and the lower bound
on $L$. It follows that both $A,B$ are nonzero. As $Y$ is
an integer, the least occupied degree of $A$ is at least that
of $B$. Taking the real ratio gives $Y\le4D$, whereas
$Y\ge W_m\ge2^m>4D$ by (2) and $L\le m/16$.
This contradiction proves (4).

## 4. Summing disjoint blocks

Put $J=\lfloor\log_8(U/2)\rfloor$. Since $y>1$ and $S1=1$,
the unit $z_a$ is at least five, so $J\ge0$. For $h=J+i$
with $0\le i<H$, the blocks $[m,8m)$ are disjoint and
$$
 8m\le8^{J+H}\le n/2,\qquad m>8^i U/16.
$$
For $H\ge64$ take $\lceil H/4\rceil\le i<H$. We can assume
$E\le H^2$ for (a). Then $h\ge16$, $m\ge4(20+\log z_a)$,
and $2^{3h/2+1}\ge2^{3H/8+1}\ge H^2$. Each block satisfies
(4). There are at least $3H/4-1$ of them and the mean of $i$
is at least $5H/8-1/2$. Hence (3) and (4) give
$$
 7(E+1)>\frac{(3H/4-1)(15H/8-43/2)}{16}
 \ge\frac{7H^2}{100}.
$$
The last comparison holds at $64$ and the ratio of the middle
expression to $H^2$ increases thereafter.

For (b) take $H\to\infty$ and $I=\lceil4\log H\rceil$.
We can restrict to $E\le(J+H)^2$ since
$$
 (\log n)^2-(\log U)^2=(9+o(1))(H^2+2JH)                         \tag{7}
$$
uniformly in $J\ge0$, by $\log R=3H+O(1)$ and
$\log U=3J+O(1)$. Use $I\le i<H$. The size conditions again
hold for large $H$, now because
$2^{3h/2+1}\ge2^{3J/2+1}H^6\ge(J+H)^2$ uniformly in $J$.
Summing (4) gives
$$
 7(E+1)\ge\sum_{i=I}^{H-1}\frac{3(J+i)-20}{16}
 =\frac3{32}(H^2+2JH)+O((J+H)\log H).
$$
The error divided by $H^2+2JH$ tends to zero uniformly.
Combining with (7) proves (b). For $a=0$ we have
$E=5n+12-2h_n-\Phi_n$ with $U=1+\log y$ fixed when $y$
is fixed. Nonnegativity of $\Phi_n$ gives (c).
