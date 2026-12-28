---
name: theory/g0_cycles/L15504_adaptive_slices_for_odd_spread/height
desc: |
  Three cubic factors give a two-sided logarithm estimate
  with exponent 4.12 and explicit constants. An integer
  sieve bounds the denominator through 64 million.
tags: []
sources: []
created: 2026-12-26T09:43:05Z
updated: 2026-12-26T09:43:05Z
---

# theory/g0_cycles/L15504_adaptive_slices_for_odd_spread/height

***

For the [proof of the spread bound](_proof.md) we need
the second line of the following estimate. Assume
$\vartheta(y)<(1+1/36260)y$ for $y>0$, where $\vartheta$
sums the natural logarithms of primes through $y$.
For integers $A$ and $K\ge1$,
$$
 |A\ln2-K\ln3|>K^{-4.12}
 \begin{cases}
  2^{-5040} &\text{for every }K\ge1,\\
  2^{-512} &\text{for }K\ge2^{2^{24}}.
 \end{cases}                                                     \tag{1}
$$
We use $\log=\log_2$. The [finite checks](evidence/_index.md)
supply the comparisons and the sieve below.

## The cost of clearing denominators

Put $D_h=\operatorname{lcm}(1,\ldots,h)$. For positive integers $h$,
$$
 \ln D_h<1.0001795h+
 \begin{cases}
  637&\text{for every }h\ge1,\\
  60&\text{for }h\ge8\,000\,000.
 \end{cases}                                                     \tag{2}
$$
For $h\ge64\,000\,000$ sum the assumed
[[../library/dusart_2010_estimates_some_functions_over_primes_without_r_h/proposition_5_1|prime estimate of Dusart, Proposition 5.1]]
over the prime powers. Then
$$
 \frac{\ln D_h}{h}
 =\frac1h\sum_{a\ge1}\vartheta(h^{1/a})
 <(1+1/36260)
 \left(1+\sum_{a=2}^9h^{1/a-1}+h^{-9/10}\log h\right)<1.0001795 .
$$
There are fewer than $\log h$ nonzero terms after the ninth.
The varying terms in parentheses decrease, and their sum
at the lower endpoint is below $0.000137$.

For $h\le64\,000\,000$ add an upper bound on $\ln p$
at each prime power $p^a$ in increasing order. Sieve odd
integers in blocks by marking the odd multiples of each
odd prime through $8000$ from its square onward. Include
two and merge the higher powers of primes through $8000$.
The upper estimate minus the linear term decreases between
jumps. Include $h=1$ and $h=8\,000\,000$ as left endpoints.

In units of $10^{-16}$, tabulate upper bounds on
$\ln(1+i/65536)$ from $i=0$ to $65536$, starting at zero.
To pass from $i$ to $i+1$, round up the alternating series
bound
$$
 \ln(1+1/j)\le 1/j-1/(2j^2)+1/(3j^3),\qquad j=65536+i.
$$
With $b=\lfloor\log p\rfloor$ add $b$ times the final entry
and the entry at $\lceil65536p/2^b\rceil-65536$.
The maxima of the upper excess, in these units, are
$6366670565496275148$ at $h=3445943$ on the full interval
and $596829568545514646$ at $h=12871811$ on the interval
starting at eight million. These give (2).

## The two integrals

Use the following constants.
$$
 R_*=13.003485,\quad U_*=7.98528,\quad L_*=7.98529,\quad
 C_*=3.885909,\quad g=U_*-C_*=4.099371 .
$$
Choose the row for the desired bound in (1).

| Range | $D$ | $e$ | $c$ | $d$ | Rounding to even integers |
| --- | --- | --- | --- | --- | --- |
| All $K$ | 920 | 42 | 26 | 10 | Up |
| $K\ge2^{2^{24}}$ | 87 | 0 | 0 | 0 | Down |

Let $l$ be the least positive odd integer with
$2^{gl}\ge2^{D+e}K$. It exceeds $230$ in the first row
and $4\,000\,000$ in the second. Round $0.003057l$ and
$0.000829l$ to even integers $j,k$ in the indicated direction.
Then $j+k<l$. Set
$$
 \begin{aligned}
 s&=(x-35)^2,\qquad v=x(70-x)=1225-s,\\
 P&=s(s-25)(s-49),\\
 Q&=32P+s(s-25)v=s(s-25)(31s-343),\\
 W&=-872P-17s(s-25)v+2v^2+2s(s-49)v,\\
 R(x)&=P^{l-j-k}(Q/2)^j(W/2)^k/v^{2l+1}.
 \end{aligned}
$$
Write $r$ for the residue at zero and $J_1,J_2$ for the
integrals of $R$ on $[35,40]$ and $[40,42]$, respectively.
Then $J_1>0>J_2$ by the odd power of $P$ and even powers of
$Q,W$. We claim that with $C=70\cdot2^lD_{2l}$,
$$
 \begin{gathered}
 C<70\cdot2^{C_*l+D},\\
 Cr,\quad C(J_1-r\ln(4/3)),\quad C(J_2-r\ln(9/8))\in\mathbb Z .
 \end{gathered}                                                   \tag{3}
$$
The inequality follows from (2),
$1+2\cdot1.0001795/\ln2<C_*$, $637/\ln2<920$, and
$60/\ln2<87$. The second row has $2l>8\,000\,000$.

For integrality substitute $x=840t$ and put $B=70\cdot840$.
Then $v=Bt(1-12t)$. For $a=0,25,49$ the polynomial $s-a$
is its constant term $1225-a$ times an integer polynomial
in $t$. In fact $1225-a$ divides $B$ and $840^2$. Use
$$
 2\cdot1225\cdot1200\cdot1176=B^2,\qquad
 1225\cdot1200=25B,\qquad 2\cdot1225\cdot1176=49B .
$$
Thus each of $2P,Q,W$ is divisible by $B^2$ in $\mathbb Z[t]$,
and the numerator of $2^lR$ by $B^{2l}$.

By symmetry the principal parts of $R$ sum to
$\sum_{a=1}^{2l+1}r_a(x^{-a}+(70-x)^{-a})$, with $r_1=r$.
Expanding $2^lx^{2l+1}R$ at $x=840t$ gives $840^{2l}/70$
times an integer power series. The coefficient of $t^{2l+1-a}$
gives $70\cdot2^lr_a/840^{a-1}\in\mathbb Z$. For $a>1$
the integral of the corresponding terms from $35$ to
$Y=40,42$ is
$$
            r_a\frac{(70-Y)^{1-a}-Y^{1-a}}{a-1}.
$$
Both bases divide $840$. The polynomial quotient of $2^lR$
has integral coefficients and degree at most $2l-2$, by
division with leading coefficient $-1$ in the divisor.
Thus $C$ clears the integrals apart from the simple poles.
Those give $r\ln(4/3)$ and $r\ln(3/2)$ starting from $35$.
Subtract to obtain (3).

## Bounding the integrals and residue

For the row parameters we will prove
$$
 \begin{aligned}
 |r|&<2^{R_*l+c}/45,\\
 |J_1|+|J_2|&\le(7/1176)2^{-U_*l+e},\\
 J_1&>2^{-L_*l-d}/2450000.
 \end{aligned}                                                   \tag{4}
$$
Put
$$
 F_0=P/v^2,\quad F_1=Q/(2v^2),\quad F_2=W/(2v^2),\qquad
 G=|F_0|^{1-u-w}|F_1|^u|F_2|^w
$$
for
$$
 0.0030565\le u\le0.003057,\qquad
 0.0008285\le w\le0.000829 .
$$
Downward rounding gives $u=j/l,w=k/l$ in this rectangle,
and then $|vR|=G^l$.

All zeros of the three cubics are real and in $[0,49]$.
For $W$, substitution gives opposite signs at the ends of
$(10.19,10.20)$, $(10.46,10.47)$, and $(32.81,32.82)$.
On $|x|=25$ each numerator factor $|x-a|$ has $28\le a\le42$
and is largest at $x=-25$. The quotient $|x-a|/|70-x|$
is largest there too. Differentiating its square with
respect to $\cos(\arg x)$ gives sign
$(70-a)(625-70a)<0$. Pair $2l$ numerator factors with
the factors $|70-x|$ from $|v|^{2l}$. This bounds $|vR|$
by its value at $s=3600$. At each corner of the rectangle
$\log G(3600)<R_*$. Since $\log G$ is affine in the two
parameters, the bound holds throughout the rectangle.
The residue estimate for downward rounding follows by
integrating on the circle, using $|v|\ge25\cdot45$.

Between consecutive zeros on $[0,49]$, put $L=\ln G$.
Since all roots are real,
$$
 L''(s)\le -(1-u-w)\left(\frac1{s^2}+\frac1{(s-25)^2}
                 +\frac1{(s-49)^2}\right)+\frac2{(1225-s)^2}
 <-0.012 .
$$
The two surrounding roots of $P$ contribute at least
$8/25^2$ in parentheses. Thus at any point $t$ in the
same interval $L(s)\le L(t)+L'(t)^2/0.024$. The following
six points lie one in each interval, in order.
$$
 10.01175,\quad10.33448,\quad10.63128,\quad11.39965,\quad
 32.80224,\quad38.95962 .
$$
At each point and each corner, the finite checks give
$$
 \log G(t)<-7.985285,\qquad
 \left|(1-u-w)\frac{P'}P+u\frac{Q'}Q+w\frac{W'}W+
                         \frac2{1225-t}\right|<0.00004 .
$$
The expression in absolute values is $L'(t)$. Affinity
again suffices. Since $0.00004^2/(0.024\ln2)<10^{-7}$,
we have $G<2^{-U_*}$ everywhere on $[0,49]$.

At both $x=38.164$ and $x=38.1645$ and each corner,
$\log G((x-35)^2)>-L_*$. These points lie before the first
positive zero. Concavity in $s$ gives the lower bound
between them. Since $1176\le v\le1225$, the total length
seven and the lower interval of length $1/2000$ give the
two bounds for $J_1,J_2$ in (4) for downward rounding.

For upward rounding take the upper corner $u,w$. On
$[0,49]$ write
$$
 |vR|=G^{l-5}|F_0|^{5-a-b}|F_1|^a|F_2|^b,\qquad
 a=j-u(l-5),\quad b=k-w(l-5).
$$
Here $0<a<2.016$, $0<b<2.005$, and $5-a-b>0.979$.
The [[theory/g0_cycles/L15499_fixed_distance_bounds_for_odd_spread/height|real polynomial estimates of L15499]]
give $|F_0|<1/251$. Since $|31s-343|\le1176$,
$|F_1|\le49\cdot25/(2\cdot1176)<1$. Also
$$
 |F_2|\le436/251+17\cdot49\cdot25/(2\cdot1176)+1+49^2/1176<16.
$$
The loss in the upper real estimate is below
$5U_*+4\cdot2.005-0.979\log251<42$ bits.
At the two endpoints for the lower estimate,
$|Q/(2P)|>1/4$ and $|W/(2P)|>1/8$. Comparing directly
with $G^l$ costs less than $2\cdot2+2\cdot3=10$ bits.
The logarithm of the rounded product is still concave
there since $(l-j-k)/l>1-0.003057-0.000829-4/230>0.97$.
At $s=3600$ the two ratios have magnitudes below $16,512$,
respectively. The circle estimate costs less than
$2(4+9)=26$ additional bits. This proves (4).

## The integer relation

Write $\Lambda=A\ln2-K\ln3$. Outside $19/12<A/K<2$
the endpoint values give $|\Lambda|>K/1500$. Inside,
$a=2A-3K$ and $b=2K-A$ are both between zero and $K$,
with $a>K/6$. Since $\Lambda=a\ln(4/3)-b\ln(9/8)$,
(3) and (4) give
$$
 0<T=C(aJ_1-bJ_2)<(5/12)K2^{D+e-gl}\le5/12,\qquad
 I=Cr\Lambda-T\in\mathbb Z .
$$
If $I\ne0$ then $|Cr\Lambda|>1/2$. If $I=0$ then
$r\Lambda>KJ_1/6$. The respective lower bounds for
$|\Lambda|$ are
$$
 \frac{45}{140}2^{-(R_*+C_*)l-D-c},\qquad
 \frac{45K}{6\cdot2450000}2^{-(R_*+L_*)l-c-d}.
$$
The ratios $(R_*+C_*)/g$ and $(R_*+L_*)/g$ are below
$4.12$ and $5.12$, respectively. Use
$2^{g(l-2)}<2^{D+e}K$. The remaining two powers and
the prefactors apart from $K$ cost less than $36$ and
$61$ bits, respectively. The loss relative to $K^{-4.12}$
is therefore below
$$
 \max\{36+D+c+4.12(D+e),\ 61+c+d+5.12(D+e)\}.
$$
This is below $5040$ in the first row and $512$ in the
second, proving (1).
