---
name: theory/models_computation/tao_power_rate/L16129_walsh_bounds_for_counted_disagreement/_proof
desc: |
  Couple the gaps with partly shared bits. A power on a
  wedge gives negative drift away from ties. Sum the
  remaining drift using the expected departures from zero
  and apply Walsh orthogonality.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16129_walsh_bounds_for_counted_disagreement/_proof

***

We prove [[theory/models_computation/tao_power_rate/L16129_walsh_bounds_for_counted_disagreement/_index|the refresh and mask bounds]]
using the fair pair estimates of L14135 and L15406.

## 1. The cost of returning to zero

At date $t\le n$, both sites are affine in the unread
quotient with slopes $3^{J_t}$ for the respective counts.
Indeed each next bit determines the next parity and leaves
an odd slope after the division. This also works across the
carry in $x+1$. Equal counts give equal slopes, so the low
$t$ bits determine $A_t$. Once the records agree, equality
persists. Extend by fresh fair bits when counting later
departures, using positive lifts at each finite horizon.

Write $d_t$ for the absolute count gap. Put the larger-count
site first in the relation $Y=3^{d_t}Z+I_t$, breaking ties
in a fixed order, and set
$$
 G_t=\sqrt{|I_t|/(1+3^{d_t})}.
$$
The intercept is integral and known before the next bit.
The parities disagree exactly when it is odd. In this case
the signed count gap moves by the next fair sign up to a
predictable reversal. Otherwise the gap holds. For a live pair,
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|the uniform survival bound]]
over $l\ge1$ fresh dates is $\ll(1+d_t+G_t)/\sqrt l$.
The lower-count site has odd slope and hence uniform low bits.
Starting from the unit pair gives
$$
 \Pr(A_t)\ll(1+t)^{-1/2},\qquad
 \mathbb E d_t^2\le\sum_{s<t}\Pr(A_s)\ll\sqrt{1+t}
$$
by orthogonality of signed increments.

By (3) and (4) of
[[theory/models_computation/tao_power_rate/L15406_growth_of_the_affine_coalescence_metric/_proof|L15406, Section 1]],
the expected number of further moves from a tie is
$O(1+G_t)$ on a live prefix, and
$\mathbb E G_{t+1}\le\kappa\mathbb E G_t+\Pr(A_t)$ for an
absolute $\kappa<1$ since $G$ vanishes on agreement.
Iteration gives $\mathbb E G_t\ll(1+t)^{-1/2}$. Hence
$$
 \sum_{t\ge s}\Pr(d_t=0,\ d_{t+1}=1)\ll (1+s)^{-1/2}.          \tag{4}
$$
A hold at a tie will require no positive drift allowance.

## 2. A function of two gaps

For $0<p\le1/20$ let $\alpha=\arccos(-1+p/2)$,
$\beta=\pi/\alpha$. Thus $1<\beta<11/10$ and
$\beta-1\asymp\sqrt p$. For positive $x,y$ in this section set
$$
 z=x+e^{i\alpha}y,\qquad \phi=\arg z\in(0,\alpha),\qquad
 P(x,y)=\Im(z^\beta).
$$
This function is positive. It is increasing in each variable
and separately concave. Indeed, the first derivatives have
the signs of the sines at $(\beta-1)\phi$ and
$\alpha+(\beta-1)\phi$, both in $[0,\pi]$. The pure second
derivatives use $(\beta-2)\phi$ and $2\alpha+(\beta-2)\phi$,
in $[-\pi,0]$ and $[\pi,2\pi]$. Also
$$
 \begin{aligned}
 P(x,x)&=p^{\beta/2}x^\beta,\\
 P_{xy}&=\beta(\beta-1)|z|^{\beta-2}
         \sin(\alpha+(\beta-2)\phi)\gg p|z|^{\beta-2},\\
 (P_{xx}+P_{yy})/2&=-(1-p/2)P_{xy}.
 \end{aligned}
$$
The mixed angle is between $\pi-\alpha$ and $\alpha$, so its
sine is at least $\sin\alpha\asymp\sqrt p$. The last identity
follows from $1+2(1-p/2)e^{i\alpha}+e^{2i\alpha}=0$.

During refresh use
$$
 Z_t=\mathbf1_{A_t\cap A'_t}P(R+d_t,R+d'_t),\qquad R=C_0p^{-2},
$$
with $C_0$ a sufficiently large absolute constant. Conditional
on both pasts the two move decisions are known. Except at a
departure from a tie, each moving absolute gap changes by a
fair sign. Killing the test at agreement can only decrease it.
One move alone gives nonpositive expected drift by concavity.
For two moves the signs have correlation $\lambda=\pm(1-p)$
and simultaneous sign-reversal symmetry, since each is the
new input sign up to a reversal fixed by its own past.
Consequently the linear and cubic Taylor terms average to zero.
The expected quadratic term is
$$
 (\lambda-1+p/2)P_{xy}\le -c p^2 |z|^{\beta-2}.
$$
Throughout a step the modulus stays at least $|z|-2$.
The fourth derivatives of the complex power bound the remainder
by $O(|z|^{\beta-4})$ uniformly since
$|z|^2=(x-y)^2+pxy\ge pR^2$ at its start. Our choice of $R$
absorbs this error. At a departure from a tie bound the
positive drift by $O((R+t+2)^{\beta-1})$ using first derivatives
and $d_t,d'_t\le t$.

## 3. Retaining enough fresh dates

Refreshing a larger set of positions cannot increase joint
survival. Indeed the Walsh characters are an orthonormal basis
by independence and dimension. Conditional expectation after
refresh on $J$ multiplies $\chi_D$ by $(1-p)^{|D\cap J|}$,
so joint survival is the sum of these weights times the
squared coefficients of $\mathbf1_{A_r}$.

Use refresh only from $s=\max(u,\lceil C p^{-8}\rceil)$
through $t-1$, $t=\lfloor v/2\rfloor$, with $C$ large enough
that $R\le\sqrt s$. First suppose $s<t$. The two histories
agree through $s$ bits. The diagonal formula and Hölder give
$$
 \mathbb E Z_s=p^{\beta/2}
   \mathbb E\big[\mathbf1_{A_s}(R+d_s)^\beta\big]
     \ll p^{\beta/2}s^{(\beta-1)/2},
$$
using $\Pr(A_s)\ll s^{-1/2}$ and $\mathbb E d_s^2\ll\sqrt s$.
On each interval of dates $[2^j s,2^{j+1}s)$, the sum of expected
positive drift allowances for the two marginals is
$O((2^j s)^{\beta-3/2})$ by (4). The geometric sum is
$O(s^{\beta-3/2})\ll p^{\beta/2}s^{(\beta-1)/2}$ since
$s\ge p^{-8}$ and $\beta<11/10$.

Write $E=A_t\cap A'_t$. Monotonicity and the diagonal formula
at the smaller gap therefore imply
$$
 \mathbb E\big[\mathbf1_E\min(d_t,d'_t)^\beta\big]
       \ll s^{(\beta-1)/2}.
$$
Hölder and $\Pr(E)\ll t^{-1/2}$ give
$\mathbb E[\mathbf1_E\min(d_t,d'_t)]\ll(s/t)^\eta$ with
$\eta=(\beta-1)/(2\beta)$. Over the remaining $r-t\ge r/2$
dates, use the survival bound on the pair with the smaller gap.
Its future bits are marginally fair given the joint past.
The additional numerator terms have expectations bounded by
$\Pr(E)+\mathbb E(G_t+G'_t)\ll t^{-1/2}$. This proves
$\Pr(A_r\cap A'_r)\ll r^{-1/2}(s/t)^\eta$ for this partial
refresh, hence for full refresh. For $s\ge t\ge1$ the same
bound follows from one marginal.

Now $\eta=\arcsin(\sqrt p/2)/\pi\ge\sqrt p/(2\pi)$, and
$\eta=O(\sqrt p)$. Replacing $s/t$ by $(1+u)/v$ costs only
an absolute factor because $(C' p^{-8})^{O(\sqrt p)}$ stays
bounded. For $v=1$ use the marginal directly. This gives (1).

## 4. The Walsh projection

Apply the refresh identity from Section 3 to $\chi_S F$.
Multiplication by $\chi_S$ replaces the index $D$ by
$D\triangle S$, so
$$
 \sum_D (1-p)^{|(D\cap I)\triangle S|}|\widehat F(D)|^2
 \le \Pr(A_r\cap A'_r).
$$
On the indicated masks divide by $(1-p)^k$. If $L>0$, take
$\sqrt p=L/(8\pi(k+L))$, within the permitted range. Since
$-\ln(1-p)\le2p$, the exponent is bounded above by
$$
 2pk-\frac{\sqrt p L}{2\pi}
 \le -\frac{L^2}{32\pi^2(k+L)} .
$$
At $L=0$ use Parseval and the survival bound. This proves (2).

Finally $3y\le R(y)\le4y$, so $b_i$ is a bit. The identity
$R^{J_r(y)}(y)=2^r T^r y$ follows by induction, as even
departures leave the right side unchanged and odd ones
apply $R$. Thus for $i\ge r$, $|V_i|\le\mathbf1_{A_r}$.
Apply (2) to the two factors and use Cauchy–Schwarz over masks.
The exponential tends to zero for $k=o(L^2)$ and $L\to\infty$.
There are $O(N)$ dates and $r\asymp N$, proving (3).
