---
name: theory/g1_tower/L15355_ordered_blocks_with_gaps/_proof
desc: |
  Two returns have the same scale and different polynomials.
  Their difference carries a series with a natural boundary.
  An explicit count pays the cost of the growing real prefixes.
created: 2026-12-26T05:10:50Z
updated: 2026-12-26T05:10:50Z
---

# theory/g1_tower/L15355_ordered_blocks_with_gaps/_proof

***

For [[theory/g1_tower/L15355_ordered_blocks_with_gaps/_index|L15355]] take $\rho=2/3$,
$C=32$, and the prescribed choices of $h_j$. We use the full
profile in L12288, the counting argument of L12297, and the
qualitative rank result L12285.

## The two returns

From $x_0=31$ the first step gives $x_1=47$, $c_1=E_1=0$.
The common part of a return from 47 is
\[
 47,71,107,161,121,91,137,103,155,233,175,263,395,593,445.
\]
At 445 the odd part of $3\cdot445+1$ is 167 and $v_2(168)=3$.
The remaining three steps use gaps $(2,0,0)$ or $(1,0,0)$.
They give $(41,31,47)$ or $(83,125,47)$, respectively. Thus all
states are positive odd integers and each choice is legal.
In particular these are walks with extra choices, since the
ordinary odd return at 445 gives 167.

In each return the exponent $E$ increases by ten. With the incoming
factor $2^E$ removed and the first step numbered one, the coefficient
polynomials are $B$ and $B+\Delta$, where
\[
 \begin{aligned}
 B(z)&=z^4+2z^5+4z^7+8z^{10}+16z^{14}+96z^{15}+512z^{16},\\
 \Delta(z)&=256z^{16}(3z-2).
 \end{aligned}
\]
Indeed the two suffixes after degree 15 are $512z^{16}$ and
$768z^{17}$. For $W(t)=\sum_{k\ge0}w_k t^k$ it follows that
\[
 F(z)=\frac{zB(z)}{1-1024z^{17}}+z\Delta(z)W(1024z^{17}).
 \tag{1}
\]
The leading $z$ retains the initial step. Each nonzero $c_j$ has
ones at binary positions $E_{j-1}$ through $E_{j-1}+r_j-1$.
Since $E_j=E_{j-1}+r_j+h_j$, no later block uses those positions.
On a complete tape with $h_j=0$ the sum $1+\sum_{a=1}^j c_a$
would equal $2^{E_j}$ by telescoping. Here it equals 640 at $j=17$.

## The two values

Set $G_j=2^{E_j}(x_j+1)/2$, so $G_0=16$. Substitution gives
\[
 2G_j=2^{E_{j-1}}\left(\frac{3x_{j-1}+1}{2}+2^{r_j}\right)
     =3G_{j-1}+c_j.
\]
Consequently $\sum G_j z^j=(F+32)/(2-3z)$ has integer coefficients.
Telescoping gives
\[
 S_l+32=2^{E_l}(x_l+1)\rho^l.
 \tag{2}
\]
The right side has dyadic valuation at least $l+E_l+1$, proving
the value $-32$. At $l=1+17b$ the state is 47, so in the reals
\[
 S_{1+17b}+32=32(2^{27}/3^{17})^b.
\]
Since $2^{27}>3^{17}$ and the sums increase weakly between
successive returns, $S_l=\Theta(2^{\delta l})$ as claimed.

## Transcendence

The ones of $W$ occur at $a_s=s(s+3)/2-1$ for $s\ge1$. Its
radius is one. At a primitive root of unity $\zeta$ of odd order
$m$ the sequence $\zeta^{a_s}$ has period $m$, since
$a_{s+m}-a_s=ms+m(m+3)/2$. Its sum over a period has squared
modulus $m$. In the double sum, group by the difference $h$ of
the two indices modulo $m$. The inner sum is
\[
 \zeta^{h(h+3)/2}\sum_{s=1}^m\zeta^{hs},
\]
which vanishes except at $h=0$. Thus the mean is nonzero.
After subtracting the mean, partial sums are bounded. Summation
by parts against the decreasing weights $r^{a_s}$ for $0<r<1$
keeps this centered contribution bounded uniformly in $r$.
The contribution of the mean diverges in modulus as $r$ tends to
one. These roots are dense on the unit circle.

The map $z\mapsto1024z^{17}$ is locally invertible at every point
of $|z|=2^{-10/17}$. Except at finitely many zeros and poles of
the prefactors in (1), continuation across that circle would
continue $W$ across its natural boundary. The circle is therefore
a natural boundary for $F$. An algebraic function over $\mathbb C(z)$
can have only finitely many finite singular points, by taking the
leading coefficient and discriminant of its irreducible equation.
This proves transcendence.

## What cheap contacts can do

Use the caps and the original image of the statement. The first $n$
coefficients determine
\[
 Q_0=-\left[\sum_{j=1}^4 Q_jF^j\right]_{<n}.
\]
For $n\le l<N$ let $M_{l,(j,a)}=[z^{l-a}]F^j$ with $1\le j\le4$
and $0\le a\le n-2$. The remaining equations are $Mq=0$.
Write $u=4(n-1)$, $s_l=\|M_l\|_1$,
$D=\prod_{l=n}^{N-1}(1+s_l)$, and $H=\lceil D^{1/(3n-2)}\rceil$.

By [[theory/g1_tower/L12288_native_dyadic_profile_content/_index|the divisor and full head bound of L12288]],
\[
 2^\mu\mid J(32),\qquad
 |J(32)|\le3^{n-1}(32^4+\max(1,S_{n-1})^4)\|q\|_1.
\]
The profile is finite since (1) has nonzero coefficients arbitrarily
far out. Thus every cheap contact has $J(32)=0$.

Use [[theory/g1_tower/L12297_native_nonzero_image_supply/_index|the fixed-order division and box count of L12297]].
On the integer box $[0,H]^u$, the number of images under $M$ is at
most $H^{n-2}D\le H^u<(H+1)^u$. A nonzero difference gives
a contact of cost at most $uH$. If $J\equiv0$, all five components
are divisible in $\mathbb Z[z]$ by $3z-2$. Division preserves the
caps and the full order of contact, and strictly lowers the counted
cost by L12297. Iteration yields $J\not\equiv0$ within the same
bound. This division requires the whole polynomial to vanish.
Vanishing at 32 alone gives no such division.

The polynomial prefix bound in L12297 does not apply here.
Use its proof, equation (3), with $S=\max(1,S_{N-1})$. Indeed
positivity gives $1+s_l\le(u+1)\rho^{-l}S^4$. Put
$\alpha=\log_2 3$ and $\beta=\alpha-1$. Summing over these rows,
\[
 \log_2(uH)
 \le\log_2 u+1+
 \frac{\beta(n-2)(3n-3)/2+(n-2)(\log_2(u+1)+4\log_2 S)}{3n-2}.
\]
Equation (2) and the bound $\mu\ge N$ now give
\[
 \begin{aligned}
 \log_2(uH)&\le(\beta/2+8\delta/3)n+O(\log n),\\
 \log_2 T_n&\ge(2-\alpha-4\delta)n-O(1).
 \end{aligned}
\]
The first slope is strictly smaller, equivalently $2^{825}<3^{527}$.
This proves eventual supply with strict cost inequality.

Finally [[theory/g1_tower/L12285_native_contact_cofinal_image_rank/_index|the full-rank conclusion of L12285]]
applies since $F$ is nonrational and $\rho\ne0$. The sign change and
common nonzero scale in $J$ preserve rank. At each of the resulting
unbounded orders, five independent integral images cannot all lie
in the four-dimensional subspace vanishing at 32. This proves
existence of nonroots without a price estimate from rank.

## Two finite certificates

The [checker](evidence/main.py) reconstructs the coefficients through
degree 171. Both computed minima $\mu$ are below 171. A later
coefficient has index alone greater than the attained minimum,
so no later term can decrease either minimum.

At $n=72$ the checker gives $\mu=170$ and verifies
\[
 3565359^{214}<D\le3565360^{214},\qquad
 uH=1012562240<T_{72},\qquad
 \lceil T_{72}\rceil=189912812284.
\]
The box and division argument therefore works at this order.

At $n=40$ it gives $\mu=87$ and $\lceil T_{40}\rceil=37$.
Take $w$ here to be the column representing evaluation, so
$J(32)=w^tq$. With $b_i=2^i3^{39-i}$, its entries are
\[
 w_{j,a}=(-32)^jb_a-\sum_{i=a}^{39} b_i[z^{i-a}]F^j.
\]
The subtraction pays for the complete head. The
[integer multipliers](evidence/assets/multipliers.txt) give a
column $\lambda$ with $w-M^t\lambda\equiv0\bmod g$ for $g=2^{92}$.
Thus $g$ divides every value on the integer kernel. The
[contact](evidence/assets/contact.txt) has cost 216,036 and value
exactly $g$, proving the upper price and attaining the divisor.

For the lower price, solve $(MM^t)y=Mw$ over the rationals and put
$r=w-M^ty$. The checker verifies $Mr=0$ and
\[
 97839\|r\|_\infty<g\le97840\|r\|_\infty.
\]
On the kernel $r^tq=w^tq$, so a nonroot has
$g\le |r^tq|\le\|r\|_\infty\|q\|_1$. Integral cost gives the
lower bound 97,840. This comparison covers all integral contacts,
independently of the search for the exhibited one.
