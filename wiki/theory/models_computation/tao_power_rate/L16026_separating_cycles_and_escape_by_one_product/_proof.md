---
name: theory/models_computation/tao_power_rate/L16026_separating_cycles_and_escape_by_one_product/_proof
desc: |
  Separate the product by type. The escape support
  excludes contributions from two escapes. A harmonic
  survives the average over the octave and gives a
  nonconstant profile exactly when there is escape.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16026_separating_cycles_and_escape_by_one_product/_proof

***

We prove [[theory/models_computation/tao_power_rate/L16026_separating_cycles_and_escape_by_one_product/_index|L16026]]
using the late limit in [[theory/models_computation/tao_power_rate/L16025_single_products_at_moving_odd_counts/_index|L16025]].
Its [[theory/models_computation/tao_power_rate/L16025_single_products_at_moving_odd_counts/_proof|cyclic and angular probabilities]]
will be used at (4), (5), (8), and (9) there.

## 1. Type tests and negative products

On two late draws, with the common angle held fixed,
the product is $+1$ for $11$ against $00$, and $-1$ for
$10$ against $01$, in either order. Otherwise it is zero.
All tests in (1) vanish on equal tagged pairs. Distinct
ordered tags have the asserted limiting masses by independence.
Extra cycles contribute mass $b=p-2M$ to each of $10,01$
by (5) of L16025. Hits contribute neither. Thus the negative
test excluding escapes has limit $2b^2$. Against a hit an
escape contributes a positive product exactly on the arc
$[0,a)$ in its own angle. Writing $z=x/X$, the weight
$w=1/(z\ln2)$ gives $w\,dz=d\log z$, so this arc has mass
$a$ for every mark. Both orders give $2ade$. This proves (1).

For the rest use
[[theory/g0_cycles/L15502_cycles_and_escaping_components/_index|L15502 on the full escape correction]].
Its nonnegative sum includes a supremum for each escaping
component, over all starts. Thus the escape measure $\mu$
of L16025 is supported on $[0,\sigma]$, with
$\sigma=0.136923<1/6<\delta$. For any two such marks at
distance $h\le\sigma$, place the first bit arcs at $[0,c)$
and $[h,c+h)$ by a common rotation and exchange. Their
disagreement is $[0,h)\cup[c,c+h)$. A translate by
$\delta$ is disjoint from this set since
$h<\delta$, $\delta+h<c$, and $c+\delta+h<1$.
Thus two escaping draws contribute zero to either sign.

With a cycle against one escape, a negative product needs
a split angular reading and the opposite cyclic split.
The split probability at fixed escape mark lies between
$7/24$ and $7/18$ by (8) of L16025 and interpolation.
Multiplication by $b$ and integration over both orders adds
between $2be(7/24)$ and $2be(7/18)$ to the two-cycle term
$2b^2$. This proves (2), since $b\ge0.168p$ by (4) of
L16025 and $p>0$ exactly when an extra cycle exists.

## 2. The second harmonic

For an angle $t$ define
$$
 A(t)=\int\mathbf1_{\{\{t+u\}<c\}}\,d\mu(u),\qquad
 D_1(t)=\int\mathbf1_{\{\{t+u\}<a\}}\,d\mu(u).
$$
For a draw of the two late bits, their means are
$M+A(t)$ and $M+A(t+\delta)$ and the mean of their product
is $3M-p+D_1(t)$. The mean $G(t)$ of the signed product
on two independent draws is twice the covariance of these
bits. The zero contribution from any two escape marks gives
$A(t)A(t+\delta)=eD_1(t)$ by expanding that contribution.
Consequently
$$
 G(t)=2\big(3M-p-M^2+(1-e)D_1(t)
                  -M(A(t)+A(t+\delta))\big).                    \tag{5}
$$

Put $s=\log X+j\theta$. The complex weight in (3)
is $\exp(-4\pi\mathrm i s)$ times a fixed continuous
function of $z$. Hence the weighted formula of L16025
gives the second Fourier coefficient
$$
 Y=\int_0^1\exp(-4\pi\mathrm i t)G(t)\,dt ,
$$
since integration in $t=s+\log z$ covers one turn.
The interval $[0,h)$ has second coefficient
$\exp(-2\pi\mathrm i h)\sin(2\pi h)/(2\pi)$.
A shift of the argument by $u$ multiplies it by
$\exp(4\pi\mathrm i u)$. The two terms with $A$ add
a factor $1+\exp(4\pi\mathrm i\delta)$, so $c-\delta=a$
gives
$$
 \begin{aligned}
 Y&=\frac{\exp(-2\pi\mathrm i a)}{\pi}
     \big((1-e)\sin(2\pi a)
              -2M\cos(2\pi\delta)\sin(2\pi c)\big)
     \int\exp(4\pi\mathrm i u)\,d\mu(u).
 \end{aligned}
$$

By $0.413<c<0.416$ we have $1/6<\delta<1/4$,
$0.239<a<0.248$, and $\sin(2\pi a)>0.95$ by the
quadratic lower bound for cosine at $2\pi(1/4-a)$.
The bracket lies between $(1-e)/2$ and $1-e$ since
$M\le c(1-e)$ and $0<2\cos(2\pi\delta)<1$. Projecting
the integral on the direction $\exp(2\pi\mathrm i\sigma)$
gives modulus at least $e\cos(2\pi\sigma)\ge e/2$, and it
is at most $e$. This proves (3). As $d>0$, $e<1$, and
$e=0$ is equivalent to the absence of escape by L16025.

Without the weight we have $Z(P_j)=H(s)+o(1)$ with
$$
 H(s)=\int_0^1 G(s+v)2^v\ln2\,dv.
$$
This function is continuous by translation continuity of
the density in first norm. Its second coefficient is
$Y\ln2/(\ln2+4\pi\mathrm i)$ by integration. For five
products the profile is $\sum_{h=0}^4 H(s+h\theta)$.
Its second coefficient has the additional factor
$\sum_{h=0}^4\exp(4\pi\mathrm i h\theta)$, nonzero by
irrationality of $\theta$. Both profiles are constant
if $e=0$ by (5), and nonconstant otherwise. At
$X=\lceil2^{cn/2}\rceil$ we have $N=n$ for large $n$.
For $j=N-l$ with $l=3,7$, the arguments are
$n(1+\theta/2)-l\theta+o(1)$, dense modulo one.
This proves the two assertions on convergence.

## 3. Five consecutive products

For one product the comparison $31v\le11u$ of L16025 (9)
for the positive and negative probabilities $u,v$ extends
to all cases here. With a hit, $v=0$, and with two escapes
both vanish. Hence $u+v\le(21/10)(u-v)$, proving the single
product ratio.

For five products sum the five marginal expectations.
No independence between dates is needed. At a fixed escape
mark let $A_5,B_5$ sum the probabilities of $11$ and a
split at the five starting angles $s',s'-c,\ldots,s'-4c$
modulo one. The cuts for the first angle are at
$0,a,c,1-\delta$ and $a=3c-1$, $1-\delta=2c$. Thus all
changes of formula are at $kc$ modulo one with $0\le k\le7$.
Between consecutive cuts in circular order the sums are
affine in $2^{-\{s'\}}$ by L16025 (8). At each cut the
values are as follows, using a common denominator in each
row. For instance to compute row $k$ use the five scales
$q=2^{\{(k-h)c\}}$ for $h=0,\ldots,4$ in (8), interpolating
in $1/q$. These scales are the binary mantissas of
$(4/3)^{k-h}$.

| $k$ | $A_5$ numerator | $B_5$ numerator | denominator |
| ---: | ---: | ---: | ---: |
| 0 | 2668 | 3737 | 2187 |
| 1 | 1757 | 2539 | 1458 |
| 2 | 2321 | 3355 | 1944 |
| 3 | 1595 | 2215 | 1296 |
| 4 | 2105 | 2923 | 1728 |
| 5 | 1451 | 1927 | 1152 |
| 6 | 1913 | 2539 | 1536 |
| 7 | 2529 | 3459 | 2048 |

Against a hit the signed mean is $A_5$ for an escape
or $5(3l-1)$ for a cycle of mean $l$. Both lie between
$2321/1944$ and $1451/1152$ by the table and L16025 (4).
Now let $u,v$ denote the summed probabilities of the two
signs. Against a cycle of mean $l$, an escape gives
$$
 u=l A_5+(3l-1)(5-A_5-B_5),\qquad v=(1-2l)B_5.
$$
Two cycles of means $l,l'$ give
$$
 u=5\big((3l-1)l'+(3l'-1)l\big),\qquad
 v=10(1-2l)(1-2l').
$$
Each expression is separately affine in its arguments,
using the common interpolation parameter for $A_5,B_5$.
At the table rows and mean endpoints $0.413,0.416$ the
twenty cases give
$$
 \frac{68431}{100000}\le u-v\le\frac{5849}{7680},\qquad
 \frac{u+v}{u-v}\le\frac{128983}{68431}<1.89 .
$$
The [finite checks](evidence/_index.md) give the table and
these comparisons. Clearing the positive denominator gives
a linear inequality in $u,v$, so the inequalities hold
throughout. These cases have total mass $p^2+2pe$.
One hit against a miss has mass $2d(1-d)$ and no negative
terms. The remaining cases contribute zero. Applying L16025
at the five dates proves (4).
