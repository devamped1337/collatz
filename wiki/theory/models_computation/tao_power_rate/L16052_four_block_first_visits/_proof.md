---
name: theory/models_computation/tao_power_rate/L16052_four_block_first_visits/_proof
desc: |
  Project across four blocks while advancing one test.
  Score the first four prefix masses together, route
  to a selected residue, and count distinct starts by
  adjustment of the last inverse gap.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16052_four_block_first_visits/_proof

***

For [[theory/models_computation/tao_power_rate/L16052_four_block_first_visits/_index|L16052]]
write $C$ and $R$ for the
[[theory/models_computation/tao_power_rate/L13795_explicit_first_visit_bound/counting|counting]]
and [[theory/models_computation/tao_power_rate/L13795_explicit_first_visit_bound/routing|routing]]
proofs of [[theory/models_computation/tao_power_rate/L13795_explicit_first_visit_bound/_index|L13795]].
Equation numbers prefixed by these letters refer to those
inputs. Set $\theta=\log_2 3$, $\nu=2-\theta$.
We use $1.584<\theta<1.585$, by integer powers, and
$0.678<\ln2<0.694$, by the series
$\ln 2=2\sum_{j\ge0}3^{-2j-1}/(2j+1)$, bounding the tail
after three terms geometrically.

## 1. Inverse words and the inputs for counting

Take independent gaps $g_i$ with $\Pr(g_i=g)=2^{-g}$
for positive integers $g$. Write
$$
 H_j=\sum_{i=1}^j g_i,\qquad
 Y_j=\sum_{i=1}^j3^{i-1}2^{-H_i},\qquad
 w_j=3^j2^{-H_j}.
$$
Starting at a positive odd $t$, apply $v\mapsto(2^{g_i}v-1)/3$
in order. The result is $(t-Y_j)/w_j$. Every step is integral
precisely when $Y_j\equiv t\bmod 3^j$, inverting two in
the residue ring. Indeed shorter congruences are projections.
Each integral step gives a positive odd predecessor under $S$.
At fixed $j,H_j$, the odd integer $2^{H_j}Y_j$ identifies
the word. For $j>1$ subtract $3^{j-1}$ and take the binary
valuation to read $g_j$, then divide by $2^{g_j}$ and repeat.
The total fixes $g_1$.

For integers $30000\le q\le d$ and $|f|\le1$ define
$$
 R_h^f(v)=3^h\mathbb E[f(H_d){\bf1}_{Y_d\equiv v\bmod 3^h}]
              \qquad(h=q,d).
$$
Use $C$(11) with uniform probability modulo $3^d$.
For $r=q/30000$ it gives
$$
 R_d^f-R_q^f=g+h',\qquad
 \|g\|_2\le0.0014r^{-4.1},\qquad
 \|h'\|_1\le1.12\cdot10^{-9}r^{-2.5}.
$$
The second input, $C$(12), is
$$
     3^8\Pr(Y_8\equiv6275\bmod3^8,\ Y_\infty\le3/4)>0.764,
$$
where $Y_\infty=\lim_jY_j$.

## 2. Prefix tests and spacing

Let $P=178000$, $a=1.04$, $b=1.040006$, $p_0=P$,
$p_{i+1}=\lceil ap_i\rceil$. Put
$$
 x_i=p_i/P,\quad l_i=p_{i+1}-p_i,\quad q_i=p_{i+4}-p_i,
 \qquad Q=p_4=208236.
$$
Then $a\le x_{i+1}/x_i<b$, $l_i\ge7120x_i$, and
$30210x_i<q_i<0.171p_i$, since
$(a^4-1)P>30210$ and $b^4<1.171$.

Require $Y_8\equiv6275\bmod3^8$, $Y_P\le3/4$, and
$|H_P-2P|\le9\sqrt P$. On each subsequent block of
$l_i$ gaps require its total to be within
$10\sqrt{l_i}x_i^{0.05}$ of $2l_i$.
Let $A_i$ mean that all tests through $p_i$ pass.

The initial duration test fails with probability below
$5\cdot10^{-8}$. A test on $h\ge7120x_i$ fresh gaps with
tolerance $10\sqrt h\,x_i^{0.05}$ fails with probability
below $1.3\cdot10^{-9}x_i^{-2}$. Indeed the centered log
moment generating function $-u-\ln(2-e^u)$ has second
derivative $2e^u/(2-e^u)^2$, at most $2.30$ for
$|u|\le0.031$, and $2.36$ for $|u|\le0.053$. For tolerance
$s$ on $h$ gaps use the corresponding bound $c=2.30,2.36$
respectively. The choices $u=\pm s/(ch)$ are in range.
The exponential tail bound is $2e^{-s^2/(2ch)}$.
Use $x_i^{0.1}\ge1+0.1\ln x_i$ for the second estimate.

On $A_i$, put $G=H_{p_i}$ and $B_i=92x_i^{0.55}-83$.
Then
$$
 |G-2p_i|\le\sqrt P B_i,\qquad
 G>(2-29/421)p_i>\theta p_{i+5}+0.002p_i.                    \tag{1}
$$
To sum tolerances telescope using
$10\sqrt{b-1}<92(a^{0.55}-1)$. The maximum of
$(92x^{0.55}-83)/x$ is below $29$, attained at
$x^{0.55}=83/(92\cdot0.45)$. Now use $421<\sqrt P<422$
and $2-29/421>1.585b^5+0.002$.

The increment of $Y$ across any $j$ further gaps is at most
$3^{p_i}2^{-G}(3/2)^j$, by taking all these gaps equal to one.
For $j=l_i$ this is below $2^{-0.3p_i}$, and for
$j=p_{i+5}-p_i$ below $2^{-0.19p_i}$, by (1).
Even the first bounds summed over all integers $p_i\ge P$
give less than $0.001$. Thus $Y_{p_i}<0.751$ on $A_i$,
and $Y_j<0.752$ there for $p_i\le j\le p_{i+5}$.

At a fixed odd $t$, sum over selected prefixes through $p_i$
for which $v=(t-Y_{p_i})/w_{p_i}$ is integral. For fixed $G$
and nonnegative $F$ modulo $3^d$, $0\le d\le p_{i+5}-p_i$,
$$
                 \sum w_{p_i}F(v)\le0.376\operatorname{av} F. \tag{2}
$$
For one residue of $v$, the distinct odd integers $2^G Y_{p_i}$
are congruent modulo $3^{p_i+d}$. Their spacing is at least
$2\cdot3^{p_i+d}$ in an interval of length $0.751\cdot2^G$.
By (1), $0.751/2+3^{p_i+d}2^{-G}<0.376$. Summing over $G$
replaces $0.376$ in (2) by $\Lambda_i=318 B_i$ since
$0.376(2\sqrt P B_i+1)\le318B_i$. The same bound applies
to functions depending on $G$ with a common mean bound.

## 3. Advancing one block

For integer $d\ge0$ define a measure on totals by
$$
 M_{i,d}(h)=3^{p_i+d}\Pr(A_i,H_{p_i+d}=h,
                       Y_{p_i+d}\equiv t\bmod 3^{p_i+d}).
$$
Let $D_i=\|M_{i,0}\|_1$, $M_i=M_{i,q_i}$,
$Z_i=\|M_i\|_1$ with counting measure.
Then $D_{i+4}\le Z_i$ by imposing four extra tests.
Write $\pi_h$ for the law of $H_h$ and put
$$
 c_i=0.0014(1.007x_i)^{-4.1}\sqrt{\Lambda_i},\quad
 b_i=3\cdot10^{-9}\Lambda_i x_i^{-2},\quad
 E_i=c_i\sqrt{D_i}+b_i .
$$
For $q_i\le d\le p_{i+5}-p_i$,
$$
 \begin{aligned}
 \|M_{i,d}-M_i*\pi_{d-q_i}\|_1&\le E_i,\\
 \|M_{i+1}-M_i*\pi_{p_{i+5}-p_{i+4}}\|_1&\le E_i .
 \end{aligned}                                                \tag{3}
$$
For the first bound test the measures against an arbitrary
$f$ bounded by one in absolute value. Given a prefix, the
offset at $p_i+d$ is $Y_{p_i}+w_{p_i}Y'_d$ for a fresh suffix.
The contribution tests its density at $v$ with weight $w_{p_i}$
and test $f(G+\cdot)$. In $C$(11) take $q=q_i$,
so $r>1.007x_i$. The projection tests only the first $q_i$
trits. Since $Y'_d\equiv Y'_{q_i}\bmod3^{q_i}$, the
remaining gaps give exactly the independent convolution.
For the $L^2$ part $g_G$ use (2) and Cauchy–Schwarz,
$$
 \sum w_{p_i}|g_G(v)|
 \le\sqrt{D_i}\left(\sum w_{p_i}|g_G(v)|^2\right)^{1/2}
 \le c_i\sqrt{D_i}.
$$
The $L^1$ part costs at most $1.12\cdot10^{-9}\Lambda_i x_i^{-2.5}$.
For the second inequality take $d=p_{i+5}-p_i$ and also
impose the test on the first $l_i$ gaps of the suffix.
The discarded density, averaged over residues before any
conditioning, has mean below $1.3\cdot10^{-9}x_i^{-2}$.
By (2) this loss together with the $L^1$ loss fits in $b_i$.
This proves (3) by duality.

## 4. A score visible at precision Q

Put $C_0=\sum_{i\ge0}c_i$ and $C_4=\sum_{i\ge4}c_i$.
We have $C_0<0.755$ and $\sum b_i<0.0017$.
Indeed, set $U=(1-a^{-3.825})^{-1}<7.18$,
$V=(1-b^{-4.375})^{-1}>6.34$. Applying Cauchy–Schwarz
to $x_i^{-3.825/2}$ and $\sqrt{B_i x_i^{-4.375}}$ gives
$$
 C_0\le0.0014(1.007)^{-4.1}\sqrt{318U(92U-83V)} .
$$
For the other sum use $\sum x_i^{-1.45}<19$.

Set $L=7/8$ and on residues modulo $3^Q$ define
$$
 W=(1-C_4/(2L))Z_0-\sum_{i<4}c_iD_i/(2L)-LC_0/2 .
$$
These masses depend only on the given residue since
$p_i\le Q$ for $i<4$ and $p_0+q_0=Q$. Average over
extensions of $6275\bmod3^8$. The mean of $Z_0$ equals
$\mu=3^8\Pr(A_0)>0.763$ by $C$(12), monotonicity of $Y_j$,
and the initial duration tail. By inclusion each $D_i$ for
$i<4$ has mean at most $\mu$. Thus
$\mathbb E W\ge(1-C_0/(2L))\mu-LC_0/2>0.103$.
The bound (2) with the suffix density of mean one gives
$W\le Z_0\le\Lambda_0=2862$. Hence a fraction above
$0.093/2862>e^{-10.6}$ of those extensions have $W\ge0.01$.

For every positive odd $t$ in any such residue and every $j$,
put $M=\max_{i\le j}Z_i$. Telescope the second inequality of
(3) from an index attaining $M$ to $j$. Convolution preserves
mass and $D_i\le M$ for $4\le i\le j$. Using
$\sqrt x\le x/(2L)+L/2$ gives
$$
 Z_j\ge(1-C_4/(2L))M-\sum_{i<4}c_iD_i/(2L)-LC_0/2-0.002
     \ge W-0.002\ge0.008.                                    \tag{4}
$$
In the other direction $D_i\le\Lambda_i<6000$ for $i<4$
by (2) and $x_i^{0.55}\le b^2$. Telescoping from zero to
the maximum gives
$M\le2862+0.755\sqrt{6000}+0.755\sqrt M+0.002$,
so $M<3600$. Thus $D_i\le3600$ for $i\ge4$.

## 5. Routing with the smaller precision

A unit is prime to three. For each unit $u_0\bmod3^9$
choose $1\le g\le13122$ so that
$2^g u_0\equiv1+3\cdot6275\bmod3^9$. Two has order
$2\cdot3^8$ by successive cubing starting from $4-1=3$.
The inverse step of gap $g$ maps the extensions of $u_0$
modulo $3^{Q+1}$ bijectively onto extensions of
$6275\bmod3^8$ modulo $3^Q$, since on the extension indices
it has unit slope $2^g$. Mark each input whose output has
$W\ge0.01$. In each nonzero digit modulo three the marked
fraction exceeds $e^{-10.6}$.

### Block inequalities

Use $R$, Sections 1–9. We spell out the inequalities needed,
their range at the smaller precision, and the numerical
recurrence. For lower precision $n$ and parameter $k$ put
$$
 N=\lceil(1.585n+20)/18\rceil,\quad m=18N,\quad
 r=k+4+\lceil1585k/34415\rceil,\quad D_0=m+4441+4r .
$$
Here $D_0$ denotes a block valuation only in this section.
Mark a unit class at precision $n+r$ if a block of $r$
inverse gaps of total $D_0$ takes it to a marked class at
precision $n$. This works for every positive odd representative.
A deficit is minus the natural log of a fraction within one
unit digit. For growth of marked classes upward or of failures
downward, let $d_0$ denote the input deficit and $d_1$ the
output deficit. Starting with any nonempty input in one
digit, the comparison holds for either output digit. By
$R$(1), Section 5, and $R$(4), for the entropy deficit
$\eta$ and entropy gain $G$ of that construction,
$$
 d_0-d_1\ge g\ge\max((G-39)/36,(G-0.000021)/51),\qquad
                 \eta\ge d_1-10^{-5}.                        \tag{5}
$$
For the last inequality the minimizing subset of $R$(1)
has size at most that of the input set used there and
the binary fibers change the deficit by less than $10^{-5}$.

The construction in $R$, Section 2, starts at $n\ge300001$.
Its use here at $n\ge208237$ follows from the same estimates.
In Sections 2–4 the exponent layout and corrections depend
on $m$ by translation above the $N$ cells. The terminal
positions $1,\ldots,18$ lie below the first cell, the extra
cell ends at $m+36$, and the correction positions range
from $m+37$ to at most $m+36h+54$, with
$h=1+\lceil1585k/34415\rceil\le2+k/20$.
This leaves more than $4\cdot54$ positions below $D_0$ for
initializations. The row assignments and congruences impose
no further size requirement on $n$. Section 5 uses
$2^m/3^{n-1}>2^{20}$, immediate from $\theta<1.585$, and
$r\ge7$ for the extra translates. Its completion fits since
$m+36+30+4374+4(r-7)<D_0$. Sections 6–8 use the clock bounds
below and $N>\ell$ for fixed intervals, automatic for
$\ell\le33$. Thus (5) and the gains below apply throughout
the schedule, where $k\ge7$.

### Two passes

Start with $n=208237$, $d=10.6$. On the upward pass use the
first row of the table while $d>0.678$. Then reset $d=0.678$
and build blocks for the downward pass, still in increasing
precision, while $d<0.177n$. Use the first applicable row.
The last column is the lower bound from $R$, Section 9.

| Condition | $\tau$ | $L$ | $\ell$ | $10^5\beta_0$ |
| --- | ---: | ---: | ---: | ---: |
| $d<0.018n,\ d<6$ | 0.35 | 3.30 | | 35040 |
| $d<0.018n,\ d<40$ | 0.30 | 3.50 | | 31006 |
| $d<0.018n,\ d<400$ | 0.25 | 3.75 | | 26314 |
| $d<0.018n,\ d<3000$ | 0.30 | 3.50 | | 31006 |
| $d<0.018n$ | 0.20 | 4 | | 21359 |
| $d<0.029n$ | | | 33 | 24208 |
| $d<0.045n$ | | | 27 | 28066 |
| $d<0.072n$ | | | 22 | 32367 |
| $d<0.110n$ | | | 18 | 36886 |
| $d<0.177n$ | | | 14 | 42842 |

Write $[x]_-=10^{-8}\lfloor10^8x\rfloor$ and
$[x]_+=[x]_-+10^{-8}$, including for exact multiples.
Set $z_0=[0.99d]_- -0.0001$ upward and $z_0=d-0.0001$
downward. For the adaptive rows with $\tau,L$ set
$$
 \begin{aligned}
 B&=d+[\sqrt{d+16}]_++0.7,\\
 k&=1+\left\lceil
 \frac{\tau[\sqrt{(N-1)B}]_+}
 {L(1+(0.5-\tau)[\sqrt{d/(3(N-1))}]_-)}
 \right\rceil,\\
 G_0&=\left[\beta_0 z_0
   \left(1-\frac{1}{2[\sqrt{z_0+16}]_-}\right)\right]_- .
 \end{aligned}
$$
Indeed $d\le z_0+\sqrt{z_0+16}+\ln2\le B$, even upward
since $d\le10.6$ and $z_0\ge0.99d-0.00010001$.
Thus $(k-1)L$ covers the upper bound in $R$(6).
The calculation checks $(k-1)L<\sqrt3\,\tau(N-1)/2$,
so the clock also respects the upper limit
$\sqrt3(-\ln(1-\tau/2))(N-1)$ of $R$, Section 7.
Also $L\ge2\sqrt3(-\ln(1-\tau/2))$ by $\tau\le0.35$.
Consequently $R$(7) gives $G\ge G_0$ whenever $\eta\ge z_0$.
For a fixed row take $k=2+\lceil N/(\ell+1)\rceil$ and
$G_0=[\beta_0 z_0]_-$, using $R$(9) under the same condition.

Compute
$$
        g_0=\left[\max((G_0-39)/36,(G_0-0.000021)/51)\right]_- .
$$
Add $r$ to $n$ and $D_0$ to the cost. Subtract $g_0$ from
$d$ upward and add it downward. The
[[theory/models_computation/tao_power_rate/L16052_four_block_first_visits/evidence/_index|integer recurrence]]
checks $z_0>0$, $k\ge7$, $g_0>0$ and upward $100g_0<d$
at every applicable step. For square roots use the integer
square root of $\lfloor10^{16}x\rfloor$ for $10^8[\sqrt x]_-$.
The cumulative totals are

| Pass | Blocks | $n$ | Cost | $10^8 d$ |
| --- | ---: | ---: | ---: | ---: |
| Upward | 455 | 231365 | 161253903 | 67712250 |
| Both | 2650 | 5233065 | 2633674092 | 93076167547934 |

Upward, if $d_0\le d$ but $d_1>d-g_0$, then $d_1>0.99d$.
By (5) this implies $\eta\ge z_0$, hence $G\ge G_0$ and
$g\ge g_0$, a contradiction. Downward in reverse block order,
if $d_0\le d+g_0$ at the higher precision but $d_1>d$ at
the lower one, the same contradiction follows. Here $d$
is the threshold before building the block. Thus at
$n_*=5233065$ fewer than $e^{-0.177n_*}$ of the classes
in each unit digit fail. Otherwise failures would occupy
at least $e^{-0.678}$ of a digit at the junction where
the marked classes already occupy at least $e^{-0.678}$,
impossible since $0.678<\ln2$.

## 6. Reaching a marked class

We detail the use of $R$, Section 10, at this $n_*$.
Start at any positive odd unit $v$. Use the certificate
$R$(10) for probabilities of inverse steps to units
$y_a=(2^a v-1)/3$, $1\le a\le20$. With $p=0.98$ and a
function $148050\le f\le10^7$ on units modulo $3^{11}$,
each step has probability at most $p$ and at most
$(3/2^a)^{0.84}f(y_a)/f(v)$.

Put $M=\lfloor\theta(n_*-1)\rfloor$, $R_*=9M$,
$L_*=M-1088$. Then $8000000<M<8294407$ and $R_*<2^{27}$.
With $S_j=\sum_{i=1}^j(a_i-\theta)$ the endpoint is
$$
             2^{S_j}v-\tfrac13\sum_{i=1}^j2^{S_j-S_i}.
$$
At fixed $j$ it determines the path by forward iteration.
A first crossing below $-1024$ needs $j>1700$ and overshoots
by less than one. At fixed $j$ only one total is possible,
all summands are at most one, and there are at most $j+1$
integer endpoints. This event has mass at most
$\sum_{j>1700}(j+1)p^j=87550p^{1701}<0.001$.

Paths confined to $[-1024,L_*)$ through $R_*$ steps number
at most $20R_*(1+R_*2^{M-64})<2^{M-4}$, by counting
endpoints per total. The sum of powers $1.1$ of the step
probabilities is at most
$p^{1.1}+(1-p)^{1.1}<0.9916<2^{-0.012}$ by convexity and
the numerical comparisons in $R$, Section 10.
Successive conditioning and Hölder thus bound the confined
mass by $2^{(0.1(M-4)-0.012R_*)/1.1}<0.001$.

With mass above $0.998$ the path therefore reaches $L_*$
by $R_*$ steps without the lower crossing. Stop there and
group by length, total, and output digit. There are at most
$42R_*$ groups since the overshoot is below 20. Endpoints
within each group lie in an interval of length at most
$R_*2^{M-44}<3^{n_*}$ by the endpoint formula, so they
are distinct modulo $3^{n_*}$. Multiplying the probability
bounds telescopes the factors involving $f$. Some group
therefore reaches at least
$$
 \frac{0.998\cdot148050}{42R_*\cdot10^7}2^{0.84 L_*}
       >2^{0.84L_*-39}>3^{n_*-1}e^{-0.177n_*}
$$
classes. For the final inequality, $M+1\le H_*=8294407$
and the recurrence checks
$0.84(H_*-1089)-39>H_*-0.177n_*/0.694$.
The difference only increases upon replacing $H_*$ by $M+1$.
Use $\ln2<0.694$ and $(n_*-1)\theta<M+1$.
Thus a marked class is reached, with total gap below
$L_*+20+R_*\theta<15.3M$.

From $z$ first take two inverse gaps $37-a,a$, choosing
$1\le a\le36$ with $2^a\equiv2^{37}z-12\bmod27$.
There are two choices by the order of two. Each gives
$(2^{37}z-2^a-3)/9\equiv1\bmod3$ at the second step.
The two immediate predecessors are distinct and at most
one can be periodic, so choose a nonperiodic one. From
the second step apply the stopped path just proved, follow
the marked blocks in decreasing precision, and append the
gap $g\le13122$ from Section 5. This reaches a fixed
$t$ with $W\ge0.01$. The route takes $s$ inverse steps
with total gap $E$ satisfying
$$
 \begin{aligned}
 s&\le3+9H_*+n_*<81000000,\\
 2633674092\le E
 &\le37+2633674092+\lceil15.3H_*\rceil+13122=2760591679 .
 \end{aligned}                                                \tag{6}
$$
The block lengths telescope in precision. Each inverse gap
$g$ multiplies the site by at least $2^{g-2}$ and less
than $2^g$, since $2^g v\ge4$ for an integral step.
Thus $E-2s\le\log_2(t/z)<E$, and $t\ge3$ by its residue.

## 7. A finite interval of totals

Take $D=10^6$, $m=\log_2(X/t)$,
$n=(m-2D)/\nu$, $u=\max(1,\sqrt n/D)$. By (6) and the
hypothesis, $m>15D$, $n>30D$. Choose $i$ least with
$x_i\ge60u^{3/2}$. Then $i\ge4$, $x_i\le63u^{3/2}$, and
$$
 p_{i+4}\le63P\cdot1.171 u^{3/2}<0.45n ,
$$
since $n\ge30D u^{3/2}$ in both ranges of $u$.
By the bound on $D_j$ for $j\ge4$ in Section 4,
$$
 \sum_{j\ge i} E_j
 \le104 x_i^{-3.825}+0.0017 x_i^{-1.45}<0.000022/u .           \tag{7}
$$
Indeed $\Lambda_j\le318\cdot92 x_j^{0.55}$.
Sum the two geometric bounds using $x_{i+r}\ge a^r x_i$
and the series estimates from Section 4. At $x_i=60$
the two terms are below $0.000017$ and $0.000005$,
and both powers of $u$ in their denominators exceed one.

In $M_i$ keep only the suffix totals on $q_i$ gaps within
$10\sqrt{q_i}x_i^{0.05}$ of $2q_i$. The discarded density
costs at most $1.3\cdot10^{-9}\Lambda_i x_i^{-2}<0.001$
by (2) and the tail estimate in Section 2. For the remaining
totals $h'$,
$$
 |h'-2p_{i+4}|
 \le(92+10\sqrt{0.171})422x_i^{0.55}<0.42Du
$$
using $96.5\cdot422\cdot63^{0.55}<0.42D$ and $u\ge1$.
By (4) the retained mass exceeds $0.007$.

For each integer $n-\sqrt n\le k\le n-\sqrt n/2$ choose
$j\ge i$ with $p_{j+4}\le k<p_{j+5}$. Telescope (3)
from $i$ to $j$ and use its first line at $d=k-p_j$.
Convolution by a probability contracts the sum norm and
$\pi_a*\pi_b=\pi_{a+b}$, hence for $r=k-p_{i+4}$,
$$
       \|M_{j,k-p_j}-M_i*\pi_r\|_1<0.000022/u.
$$
Let $I_k=[m+\theta k-3D,m+\theta k-D]$. For a retained
$h'$ the center of $I_k-h'$ differs from $2r$ by at most
$0.42Du+\nu\sqrt n<0.84Du$. The half lengths of
$I_k-h'$ and $[2r-\sqrt n,2r+\sqrt n]$ are $D$ and
$\sqrt n$, whose maximum is $Du$. Their intersection
therefore has length at least $\min(D,\sqrt n)=\sqrt n/u$
and contains at least $\sqrt n/(2u)$ integers.

For $0.54n<r<n$ as here, and integral $|v|\le\sqrt n$,
we have $\pi_r(2r+v)>0.05/\sqrt n$. Count the positions
of the first $r-1$ successes to get
$\pi_r(h)=2^{-h}\binom{h-1}{r-1}$. By $C$(2) its value
at $2r$ is at least $1/(2\sqrt{\pi(r+1/2)})$.
At the $j$th step away from $2r$ the successive ratio is
$1-(j+1)/(2r+2j)$ to the right and
$1-(j-2)/(2r-j)$ to the left. Bound either below by
$1-(j+1)/(2r-\sqrt n)$. The subtracted fractions are below
$1/2$. Using $\ln(1-w)\ge-2w$ there, the product is at least
$\exp(-(n+3\sqrt n)/(2r-\sqrt n))>e^{-1.1}$ since
$\sqrt n>5000$. This gives the asserted lower bound, even
using $\pi<4$ and $e^{1.1}<4$.
Consequently
$$
 M_{j,k-p_j}(I_k)>(0.007\cdot0.05/2-0.000022)/u>0.0001/u.
$$

## 8. Adjusting the last gap and counting starts

Each word counted at a total $h\in I_k$ has weight
$3^k2^{-h}\le 2^{3D}t/X$. It gives an odd predecessor
$v=2^h(t-Y_k)/3^k<X/4$, with $0<Y_k<0.752$ by Section 2.
Thus there are more than $0.0001X/(ut2^{3D})$ such
words at each $k$.

Increase the last inverse gap by $2a$ for the largest
integer $a\ge0$ with $y=4^a(v+1/3)-1/3<X$.
This leaves every earlier inverse site unchanged, since
$3y+1=4^a(3v+1)$. We have $4y+1\ge X$.
The first visit from $y$ to $z$ is at odd date $k+s$.
An earlier visit would place the immediate predecessor
of $z$ on a cycle, contrary to its choice in Section 6.
Hence different $k$ give disjoint sets. At fixed $k$
the forward orbit of $y$ recovers all modified gaps, and
the original $h$ recovers the only altered gap. Thus each
$y$ has multiplicity at most $2D+1$, the maximum number
of integers in $I_k$.

There are at least $0.4\sqrt n$ choices of $k$ and
$\sqrt n/u>5000$. Thus before discarding endpoints the
distinct count exceeds $2^{-3D-24}X/t$, since
$0.4\cdot0.0001\cdot5000/(2D+1)>2^{-24}$.
At most one integer lies in $[(X-1)/4,X/4]$.
After discarding it the count still exceeds
$2^{-3D-30}X/t$ by $m>15D$. By (6),
$E+3D+30<2764000000$, so the required bound follows
with a uniform factor of at least two to spare.

The adjusted total $h'=h+2a$ obeys
$$
 2^{h'}=\frac{3^k(y+1/3)}{t-Y_k+3^k/(3\cdot2^h)}
       \le\frac{3^k(X+1/3)}{t-0.752},
 \qquad h'\le m+\theta k+2 .
$$
Let $\lambda=\log_2(t/z)$. Since $\lambda\ge E-2s$,
(6) implies $\lambda-2>\nu s$ and
$3(\lambda-2)>\nu(s+E+2)$. With $k\le m/\nu$
and $\nu+1+\theta=3$ we have
$$
 k+s\le\frac{m+\lambda-2}{\nu},\qquad
 k+s+h'+E\le\frac{3(m+\lambda-2)}{\nu}.
$$
The left sides are the odd and ordinary times on the same
starts. The right sides suffice by $y>X/4$ and
$\nu=\log_2(4/3)$. For $z=1$, the floored count is zero
below the threshold and follows from the estimate above it.
The uniform slack in the count gives the strict lower
density bound by taking the lower limit of counts divided
by $N$.
