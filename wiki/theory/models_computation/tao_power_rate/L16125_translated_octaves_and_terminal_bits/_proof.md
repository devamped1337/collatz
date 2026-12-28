---
name: theory/models_computation/tao_power_rate/L16125_translated_octaves_and_terminal_bits/_proof
desc: |
  List the first possible crossings of a tripled binary
  threshold. Control the resulting error near powers of two.
  Differentiate the octave average and locate the four
  disjoint strips where the derivative of the integrand
  can be nonzero.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16125_translated_octaves_and_terminal_bits/_proof

***

Use the notation of [[theory/models_computation/tao_power_rate/L16125_translated_octaves_and_terminal_bits/_index|L16125]]. Section 1
uses only the integer rule. The remaining sections use
the Subspace Theorem hypothesis through the cited results.

## 1. Reading the endpoint

For $1\le j\le\min(n,6)$ start at $Y=R^{n-j}(y)$ and
$K=2^{\lfloor\log Y\rfloor}$. Clearly $R^j(Y)>3^jK$.
Consider a first crossing $R^t(Y)\ge 2K3^t$, $1\le t\le j$.
The preceding value $w$ is below $D=2K3^{t-1}$. Unless
$2K$ divides $w$, the gap $D-w$ is a positive multiple
of $2^{v_2(w)}$, giving $R(w)<3D$. Otherwise $w=2Km$
for $1\le m<3^{t-1}$ and $R(m)\ge3^t$ by homogeneity
under powers of two.

Direct substitution gives these lists.

| $t$ | Possible $m$ by the two inequalities |
| --- | --- |
| 1, 2 | none |
| 3 | 8 |
| 4 | none |
| 5 | 64, 80 |
| 6 | 240 |

The last candidate is divisible by three, impossible for
an output of $R$. The others have $R(m)=32$ or $256$,
a power of two, and every subsequent value is a power
of two. Thus an endpoint that is not a power lies strictly
between $3^jK$ and $2\cdot3^jK$, proving (1). For sharpness,
direct iteration gives
$$
 R^7(3968)=R^7(4097)=137\cdot 2^{16},\qquad
 b_0(3968)=0,\quad b_0(4097)=1 .
$$

Write $H(y)$ for the first power-of-two index, infinity
if absent. At all endpoints we have
$$
 \begin{aligned}
 b_{n-1}&=C,\\
 b_{n-3}&=\mathbf1_{\{1<z<9/8\}}+
             \mathbf1_{\{z>27/16\}}+\mathbf1_{\{H=n\}}.
 \end{aligned}                                                     \tag{4}
$$
Indeed off powers, (1) gives the three cuts $3/2,9/8,27/16$
by subtracting the floors. None can occur exactly since the
output is prime to three. For a first power at index $H$,
the floor gain through the last $k\le\min(H,2)$ updates
is an integer greater than $k\theta$, hence exactly $2k$
by growth at most four. Every bit from $H$ on is zero.
If $H=n$ the three-step gain is at least five, and six
would give a crossing by step three, which requires a
power already at step two. Thus it is five, proving (4).

Put $F_l=\mathbf1_{\{1<z<1+2^{-l}\}}+\mathbf1_{\{H=n\}}$.
Then $b_{n-3}=A_l+F_l$ and $F_l C=0$. Consequently
$$
 Q_{n,l}-P_n=F_l(x)C(x+1)+F_l(x+1)C(x)\ge0.
$$
For $B=\lfloor16z\rfloor$ we have $C=\mathbf1_{\{B\ge24\}}$
and $A_4=\mathbf1_{\{B=17\}}+\mathbf1_{\{B\ge27\}}$.
The table gives a negative entry for bins 17 and 24,
without asserting their joint realization by neighbors.
Direct iteration gives bins 26 and 16 at $x=27$, $n=5$,
with $P_5=-1$ but $Q_{5,4}=0$.

## 2. Controlling the loss

Set $n=N$. In [[theory/models_computation/tao_power_rate/L16025_single_products_at_moving_odd_counts/_proof|L16025, Sections 2 to 4]]
take $j=N-3$, with the same lift and difference order.
The scale constant there is $C_0>0$. By (6) there, except
at cost $o(N^{-1/2})$ the rows either agree in site and
odd count by the early date $m'$ or never so agree. In
the first case the common count is at most $N-3$ outside
a further $o(N^{-1/2})$ by the count bound there. Both
products then vanish by equality of all subsequent lifts.
Permanent disagreement has probability asymptotic to
$C_0/\sqrt N$.

Condition on permanent disagreement. Each periodic row has
entered its cycle by $N-3$ up to vanishing error, since the
cycle entry count is $N/2+O_{\Pr}(\sqrt N)$ on this event
in the sense of Section 4 there. Discard all but finitely
many cycles up to arbitrarily small probability by the
component law in Section 3. On the retained cycles there
are finitely many possible mantissas, and the first power
cannot occur at $N$. Thus $F_l$ vanishes there for any
$l\to\infty$ eventually.

For an escaping row there is no power. Along a subsequence
with $\log X+N\theta$ converging to $s$ modulo one,
Section 4 there gives the limiting log mantissa on
escape as $\{s+\log w+u\}$, where
$w$ is uniform on $[1,2]$ independently of the escape
mark $u$. Indeed the correction at $j+3$ converges to
the full mark after truncation to bounded entries. This
law has density bounded by $2\ln2$ before normalization
since the mark measure has mass at most one. Thus the
upper limit for being within any fixed distance $\epsilon$
of zero on the circle is $O(\epsilon)$, uniformly in the
limiting phase. The event $F_l=1$ on escape eventually
requires this for every such $\epsilon$. Compactness of
the phase circle and then $\epsilon\downarrow0$ prove (2).

If all starts visit one, both rows under the conditioning
are on its cycle by $N-3$ with probability tending to one.
Then even the fixed upper test is zero, giving
$\sqrt N\,\mathbb E Q_{N,4}\to0$. Conversely (4) and
[[theory/models_computation/tao_power_rate/L16025_single_products_at_moving_odd_counts/_index|L16025 (3)]] at $j=N-3$ give visitation
from the stated lower limit for the upper test.

## 3. The phase arc for a progression

Let $\mu$ be the limiting octave measure of the full
correction $\lim_j\log(R^j(y)/(3^j y))$ restricted to
escaping starts, of mass $e$. We use $r=0.136923$,
$\delta=1-2c$, $a=3c-1$, and $p$ for the mass of extra
cycles. By [[theory/g0_cycles/L15502_cycles_and_escaping_components/_index|L15502 on escaping paths]]
the support of $\mu$ is in $[0,r]$. We have $r<\delta<a<c$
and $a+\delta=c$ since $0.415<c<0.416$ by integer powers.
By L16025 the density of the basin of one is positive,
$e<1$, and $0\le M\le cp\le c(1-e)$. In particular
$1-e-M>0$.

Put $A(t)=\int\mathbf1_{\{\{t+u\}<c\}}\,d\mu(u)$ and
$D_1(t)=\int\mathbf1_{\{\{t+u\}<a\}}\,d\mu(u)$ on the
circle, with inner braces denoting fractional parts. By
[[theory/models_computation/tao_power_rate/L16026_separating_cycles_and_escape_by_one_product/_proof|L16026, Section 2, equation (5)]],
dividing its profile by two for our normalization, we have
$$
 \begin{aligned}
 H&=3M-p-M^2,\\
 g(t)&=H+(1-e)D_1(t)-M(A(t)+A(t+\delta)),\\
 W(s)&=\int_1^2 g(s+\log w)\,dw,\\
 Z(X)&=W(\log X+(N-3)\theta)+o(1).
 \end{aligned}                                                     \tag{5}
$$
For $z>0$ the function $zW(s+\log z)$ is
$\int_z^{2z}g(s+\log w)\,dw$. Hence it is locally absolutely
continuous, with derivative $g(s+\log z)$ almost everywhere,
by periodicity. In particular $W$ is continuous, and if
$W$ is constant on an arc, $g$ equals the same constant
almost everywhere on that arc.

For $X=2^{b+\beta}$ the phase in (5) is
$$
 a-\beta+c\{(b+\beta)/\gamma\}\pmod 1.
$$
This follows from $\theta=2-c$ and $c/\gamma=2$.
Since $1/\gamma$ is irrational, the fractional parts
are dense in $[0,1]$ on every progression in the statement.
Thus convergence is equivalent to constancy of
$F(t)=W(a-\beta+ct)$ on $[0,1]$. The difference test
also forces constancy. On taking limits along sequences
of those fractional parts, it gives
$F(t)=F(\{t+v/\gamma\})$ away from the two cuts at zero
and $\{-v/\gamma\}$. Choose an orbit of that irrational
rotation avoiding both cuts. It is dense and $F$ is
constant along it. Continuity on the closed interval
includes both endpoint values.

If $e=0$, (5) gives $W=H$. Suppose now $e>0$. Then $\mu$
gives positive mass to $(0,\epsilon)$ for every $\epsilon>0$.
Indeed on each escaping component the law of $2^{-u}$
is the product law in [[theory/models_computation/tao_power_rate/L14316_product_measure_on_components/_index|L14316 (3)]], since
each odd departure from $y$ contributes $3y/(3y+1)$.
Its natural weak limit is unchanged on octaves by
subtraction. The full escape measure dominates each such
component law, and the indicated annuli approach one from
below.

For $M>0$ the distributional derivative of $g$ is a sum
of translates of the reflected measure $\mu$ at centers
$0,a,c,1-\delta$, with respective coefficients
$$
 1-e-M,\qquad -(1-e-M),\qquad M,\qquad -M .
$$
Indeed each interval indicator contributes the difference
of its endpoint masses. The strips $[t-r,t]$ for these
centers are disjoint since the successive gaps are
$a,\delta,c,\delta$. Every arc of length $c$ contains
a center in its interior or at its right endpoint, and
the corresponding strip carries positive mass arbitrarily
close on the left. The derivative cannot vanish on that
open arc. This excludes constancy of $W$ there. For
$M=0$, $g-H=(1-e)D_1$ is nonnegative with positive mean
and support in $[-r,a]$ of length $a+r<c$. Thus $W>H$
everywhere, while every arc of length $c$ has a subinterval
where $g=H$. Again constancy is impossible. Since every
nonempty component has positive density by L16025, this
proves both progression tests.

## 4. A cut in the phase profile

There are infinitely many indicated $n$ by irrationality
of $\gamma$. Write $t=\log z$. Since
$\log X_n=\gamma n+\{\gamma n\}$, for
$|t|<\min(\gamma/3,\delta-r)$ we have $N=n$ at $zX_n$
and phase $a+t$ modulo one. Thus
$zZ(zX_n)\to G(z)=zW(a+\log z)$ for each fixed such $z$.
In this neighborhood $A(a+t)=e$ and
$$
 A(a+t+\delta)=D_1(a+t)=\mu(\{u:u<-t\}).
$$
The derivative identity in Section 3 gives
$$
 G'(z)=H-Me+(1-e-M)\mu(\{u:u<-\log z\})
$$
almost everywhere. The last term vanishes to the right
of one. Integrate to either side of one and interchange
the finite nonnegative integral on the left to obtain
$$
 D(h)=(1-e-M)\int(h-1+2^{-u})_+\,d\mu(u).
$$
This gives zero when $e=0$. On each escaping component,
L14316 (3) with radius $h/2$ and inner ratio $1/2$
gives mass $\gg h$ where the integrand is at least $h/2$.
For a finite list take the smallest of the thresholds.
The sum of their limiting measures is dominated by
$\mu$ because the components are disjoint before taking
weak limits. This gives (3) with the claimed absolute
constant.
