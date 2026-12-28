---
name: theory/g0_cycles/L15415_multipliers_in_rational_intervals/_proof
desc: |
  Track the multiplier at a cut. A pair of Bernoulli weights
  offsets its contribution to the interval length, while
  congruences limit the number of starts with the same image.
created: 2026-12-26T08:11:36Z
updated: 2026-12-26T08:11:36Z
---

# theory/g0_cycles/L15415_multipliers_in_rational_intervals/_proof

***

Use the notation of [[theory/g0_cycles/L15415_multipliers_in_rational_intervals/_index|L15415]].
We first derive the common word bounds. The three estimates of
[[theory/g0_cycles/L15414_fractions_at_two_moduli/_index|L15414]] will be applied separately.

## From starts to residues

The denominator $d$ is preserved. Indeed the next numerator
is $n/2$ or $(3n+d)/2$, coprime to $d$ in either case.
Iteration gives
$$
 T^i x=L_i(x+C_i),\qquad
 C_i=\sum_{\substack{0\le v<i\\ T^v x\ {\rm odd}}}\frac1{3L_v}.
 \tag{1}
$$
For bounded $M$ the spacing $>1/(4D^2)$ suffices. Take $m$
large. Put $\lambda=\log_3 2$,
$$
 H(z)=-\lambda\log_2 z-(1-\lambda)\log_2(1-z),\qquad
 h=H(\lambda),\qquad
 \beta=\lambda\log_2\frac{\lambda}{1-\lambda}.
$$
We use $0.949955<h<0.949956$ and $0.488<\beta<1$.

The first $l=\lceil m\rceil+3$ bits separate the starts. Indeed
two equal words imply by (1) that $2^l$ divides their cross
determinant, whose magnitude is less than $4M$. The words have
at least $\lambda(l-\eta m)$ ones. Each has Bernoulli probability
at parameter $\lambda>1/2$ at least $2^{-lh-\beta\eta m}$.
The count is $O(M^{h+\eta})$, proving the first bound of (a).

Now place the observation at date $u\le m$, with $j=J_u$.
Look ahead another $t$ dates and group starts by $u,j$, and the
weight $r$ of these next $t$ departures. The choices below fix
$t$ from $u,j$ or the original parameters. They keep $u+t$
within the assumed horizon, with $O((1+m)^3)$ groups.
Write
$$
 y=T^u x,\qquad Q=3^j,\qquad P=2^t,\qquad
 q=\log_M Q,\qquad \gamma=\log_M L_u=q-u/m.
$$
A past word fixes $y\bmod Q$ since $2^u y=Qx+QC_u$ and
$QC_u$ is integral. A future word of weight $r$ fixes $y\bmod P$
since $3^r y+3^r C_t(y)$ is divisible by $P$ in the ring of
odd-denominator rationals. Taking all allowed residues $A$ modulo
$P$ and $B$ modulo $Q$ can include extra pairs. We have
$$
 Z=|A||B|\le\binom uj\binom tr,\qquad
 j+r\ge\lambda(u+t-\eta m).
 \tag{2}
$$

Within the group the multiplier is fixed and $0\le C_u\le mM^\eta$.
So the images lie in an interval of length at most
$$
 U=XM^{\gamma+2\eta}.
$$
Here $1+mM^\eta\le M^{2\eta}$ for sufficiently large $m$.
For a fixed $y$ the integers $QC_u$ agree modulo $Q$.
The starts $x=y/L_u-C_u$ differ by integers, leaving at most
$O(M^{2\eta})$ starts per image. All these bounds hold for
arbitrary real translations, including negative starts.

## Choosing the date for the two second moments

Put $\theta=\log_M X\in[0,1]$. First consider the ranges
$\theta\le0.4$ for (b) and $\theta\le0.48$ for (c). Take
$t=\lfloor pm\rfloor$ with the following parameters.
$$
 \begin{array}{c|cc|cc}
 &p&b&a&f\\ \hline
 \text{(b)}&0.9433&p-3/4&0.646608&0.62784\\
 \text{(c)}&0.93522+0.024\theta&25p/64-\theta/2&0.644632&0.62575
 \end{array}
$$
Choose the first $u$ satisfying
$$
 (3J_u/\lambda-u)/2\ge bm .
$$
Through the horizon the expression on the left is at least
$u-3\eta m/2$, so $u\le\lceil(b+3\eta/2)m\rceil$.
For (b) we have $p+b=1.1366$. For (c),
$0.1298<b<0.3654$ and $p+b<1.301$. Thus $u+t$ fits.
Let the overshoot be $em$. Bounded increments give
$0\le e\le(3/\lambda-1)/(2m)$ and
$$
 q=b-\gamma/2+e,\qquad u/m=b-3\gamma/2+e .
 \tag{3}
$$
As $u\ge j=\lambda qm$ and $\gamma\ge-\eta$, this gives
$$
 -\eta\le\gamma\le
 \frac{2(1-\lambda)}{3-\lambda}(b+e)\le0.312 b
$$
uniformly for large $m$. In particular $\gamma\le0.07$ for
(b) and $\gamma\le0.115$ for (c).

In L15414 take $V=D^2U=M^{1+\gamma+2\eta}$, $K=V/P$.
We have $U\ge1$, $K\ge1$, and
$$
 \log_M(K/Q)=1-p-b+3\gamma/2+2\eta+O(1/m)<-0.01 .
 \tag{4}
$$
Indeed $p+0.532b>1.015$ throughout, by substitution at the two
endpoints in (c). This suffices for either fixed size requirement
on $Q/K$.

## Balancing the real and residue bounds

In (b) assume W and use L15414(b). Under the square root, apart
from $Z$, the relevant exponents in base $M$ are, up to $O(1/m)$
and the divisor loss,
$$
 \begin{aligned}
 \log_M(V/Q)&=1-b+3\gamma/2+2\eta+O(1/m),\\
 \log_M(KD^{3/2}\sqrt{1+U})
    &=1-p+3/4-\theta/4+3\gamma/2+3\eta+O(1/m),\\
 \log_M(KDU)&=1-p+1/2+\theta/2+2\gamma+4\eta+O(1/m).
 \end{aligned}
$$
Since $b=p-3/4$ and $\theta+\gamma\le0.47$, they and the
exponent zero are bounded by $1-b+3\gamma/2+4\eta+O(1/m)$.
The divisor loss costs $M^{o(1)}$ in exponent estimates, since
$2DK$ is bounded by a fixed power of $M$ and we can take any
fixed positive power loss.

In (c) assume H and use L15414(c). The first line is unchanged.
The remaining exponent under that square root is
$$
 \log_M(VP^{-25/64}\sqrt U)
 =1-b+3\gamma/2+3\eta+O(1/m)
$$
by the choice of $b$. Thus in either calculation both the
mean $ZK/Q$ and the expression under the square root involve
$$
 ZM^{3\gamma/2}.
$$

Give the past and future Bernoulli parameters $a,f$ respectively.
Multiplying the binomial product in (2) by
$a^j(1-a)^{u-j} f^r(1-f)^{t-r}$ gives at most one.
In the negative log probability the coefficient of $j+r$
is $-\log_2(f/(1-f))<0$. Use (2), $j/m=\lambda q$,
$u/m=q-\gamma$, and then (3). With
$$
 W_0=H(a)-H(f),\quad z_0=\log_2\frac{1-f}{1-a},\quad
 R=pH(f)+bH(a),\quad E=\tfrac32(1-H(f))-W_0/2-z_0
$$
we obtain
$$
 \begin{aligned}
 \log_M(ZM^{3\gamma/2})
 &\le \frac{u+t}m H(f)+qW_0+(3/2-z_0)\gamma+\eta\\
 &\le R+E\gamma+eH(a)+\eta .
 \end{aligned}
$$
The cost of the $\eta$ in (2) uses
$\lambda\log_2(f/(1-f))<1$. Empty groups need no estimate.

For both choices $|E|<0.000002$. In (b),
$R<1.0798964$, so the last bound is below $S=1.079897$
for large $m$. Including image multiplicity, the exponents
of the mean and root terms are at most
$$
 S+1-p-b+4\eta,\qquad (S+1-b)/2+4\eta
 \tag{5}
$$
apart from vanishing losses. These are $0.943297004$ and
$0.943298504$. Both leave room below $p$ for the divisor loss
and the polynomial number of groups.

In (c) take $S=R+10^{-6}$ instead. The following are strict
upper bounds for the two expressions before adding $10^{-6}$
to $R$ and allowing for $\eta$.
$$
 \begin{array}{c|cc}
 \theta & R+1-p-b & (R+1-b)/2\\ \hline
 0 &0.935208&0.935214\\
 0.48 &0.946279&0.946510
 \end{array}
$$
Both expressions and $p$ are affine in $\theta$. The bounds
in (5) are therefore strictly below $p$ with a uniform margin.
This absorbs the logarithms and the grouping. The extra term
$|A|\le P\le M^p$ of L15414(c) costs at most
$O((1+m)^3M^{p+2\eta})$, within $O(M^{0.93523}X^{0.024})$.

To pass to the larger $X$ ranges use the first bound of (a),
since
$$
 0.9433+0.4(0.961-0.9433)>0.95,\qquad
 0.93523+0.48(0.967-0.93523)>0.95.
$$
The small-$X$ estimates imply their respective full-range
bounds directly since $X\ge1$ and $0.967-0.93523>0.024$.

## Large real intervals by Fourier series

We finish (a) without either second moment. Take
$\theta\ge0.84$, $d_0=1-\theta$, and $u=\lfloor\theta m\rfloor$.
The target exponent is $0.95-0.2d_0$.

If $\gamma>0.52d_0$, count the first $u$ bits with parameter
$\lambda$, then leave the rest free up to the separating
length $l$. Since $j=\lambda(u+\gamma m)$ the exponent for
each $j$, up to $O(1/m)$, is at most
$$
 h\theta-\beta\gamma+d_0
 \le h-(0.52\beta-(1-h))d_0 .
$$
Here $0.52\beta-(1-h)>0.203$ and $h<0.95$, so the uniform
saving absorbs the sum over $j$.

For $-\eta\le\gamma\le0.52d_0$ choose $t=\lfloor\log_2 Q\rfloor$.
Then $P\asymp Q\asymp M^{\theta+\gamma}$ and
$u+t\le(2\theta+0.52d_0)m\le2m$. Using $\lambda$ on both
parts in (2) gives $Z\le M^{h(2\theta+\gamma)+\eta}$.
Apply L15414(a) to the images, with the multiplicity already
proved. Since $U/P,U/Q\ll M^{2\eta}$, the two exponents
before arbitrarily small divisor and grouping losses are
bounded by
$$
 \begin{aligned}
 1-(1-h)(2\theta+\gamma)+5\eta
   &\le 1-0.1\theta+6\eta,\\
 (d_0+h(2\theta+\gamma))/2+5\eta
   &\le h-(0.74h-0.5)d_0+5\eta .
 \end{aligned}
$$
The first is uniformly less than $0.75+0.2\theta$ for
$\theta\ge0.84$. The second is below the same target since
$0.74h-0.5>0.202$ and $h+5\eta<0.95$. Also $PQ/U\ll M$,
so the losses fit. This proves (a).

## Numerical inequalities

All numerical comparisons above use rational constants. For
the logarithms, let $w=(x-1)/(x+1)$ for $x>0$. Integrating
the geometric series gives
$$
 \left|\ln x-2\sum_{i=0}^{39}\frac{w^{2i+1}}{2i+1}\right|
 \le \frac{2|w|^{81}}{81(1-w^2)} .
$$
The [rational check](evidence/_index.md) applies this at the
fixed arguments and at the endpoints of an enclosure of
$\lambda$. Monotonicity bounds the entropy and the log odds.
The only varying parameter in (5) is then affine.
