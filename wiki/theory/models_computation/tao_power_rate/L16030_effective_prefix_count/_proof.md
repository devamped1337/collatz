---
name: theory/models_computation/tao_power_rate/L16030_effective_prefix_count/_proof
desc: |
  Choose the second length by a window test. Separate its
  offsets by two Padé orders with common prime divisors, or
  by a radical bound. The last piece occupies distinct bins.
  Two energy bounds and an entropy estimate count each class.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16030_effective_prefix_count/_proof

***

For [[theory/models_computation/tao_power_rate/L16030_effective_prefix_count/_index|L16030]]
we use [[theory/spine_potential/L13532_block_energy_half_floor/_index|L13532 (a)]]
for the energy in Section 6. The two prime estimates occur only
in Section 3 and the radical hypothesis only in Section 4.
The [program](evidence/main.py) supplies the finite certificates
of Sections 1, 3, and 7. Logs are binary except $\ln$.

## 1. The words and two exceptional sets

Put $a=1/r$, $\theta=\log 3$, $p=1/\theta$, $K=1/(L-1)$,
$t=\lfloor h/K\rfloor$, $Q=h+t=\lfloor Lh\rfloor$, and $M=2^t$.
Thus $K=37/8$ in (a) and $K=2$ in (b). Throughout,
$Kt\le h<K(t+1)$, $t>10^{10}$, $1.5849<\theta<1.585$,
and $10^{-7}\le a\le1/158$.

For a binary word $w$ of length $v$, write $J_i$ for its count
of ones in positions $0,\ldots,i-1$. Define
$$
 C(w)=\sum_{\substack{0\le j<v\\w_j=1}}2^j3^{J_v-J_{j+1}} .
$$
For the first $v$ parities of an integer $n$, iteration gives
$2^vT^v n=3^{J_v}n+C(w)$. Changing $n$ by $2^i$ preserves its
first $i$ letters and changes $T^i n$ by $3^{J_i}$, an odd
integer. Thus words of length $v$ correspond bijectively to
residues modulo $2^v$, the residue being $-3^{-J_v}C(w)$.
In particular, the first $h$ letters distinguish the starts
of $\mathcal I$.

Keep words satisfying $\theta J_j\ge(1-a)j$ for $1\le j\le Q$.
In (a) first set aside those satisfying either
$$
 J_h>ph+0.041t,\qquad J_{2t}>(2p+0.18)t.                          \tag{3}
$$
Set $v=t/h$ and $f(b)=\log(1+2^b)$. The two counts are at most
$2^{E_1 h}$ and $2^{E_2 h}$ respectively, where
$$
 \begin{aligned}
 E_1&=f(\lambda)-\lambda(p+0.041v),\\
 E_2&=f(c)-c(1-a)p
     +v\{2f(b+c)-2f(c)-b(2p+0.18)\},\\
 (\lambda,b,c)&=(0.818933,0.90,0.47).
 \end{aligned}
$$
Indeed sum $2^{\lambda(J_h-ph-0.041t)}$ over all first words,
and for the second sum use
$2^{b(J_{2t}-(2p+0.18)t)+c(J_h-(1-a)ph)}$. Every word under
consideration contributes at least one to the respective sum.
As $v$ lies between $1/(K+1)$ and $1/K$, the endpoint checks of
these affine functions in the program give $E_i<1-g-0.001$.

It follows from the tilt at $h$ and $aph\le0.003t$ that
the other words in (a) satisfy
$$
 ph-0.003t\le J_h\le ph+0.041t,\qquad J_{2t}\le(2p+0.18)t.         \tag{4}
$$
Part (b) uses no exclusions.

## 2. Existence of a cut in (a)

Fix a word satisfying (4). For **each** integer $1\le u<t$
we claim there exists $t\le i\le h-u$ such that
$$
  3^{J_{i+u}}m\equiv w\pmod{2^{Q-i}},\qquad
  |m|\le2^{h-i+1},\qquad 0<|w|\le2^{t-4}                        \tag{5}
$$
has no integer solution. Here $w$ denotes an integer difference.

Suppose every cut has witnesses $m_i,w_i$. Each $m_i$ is
nonzero. With $\epsilon=J_{i+u+1}-J_{i+u}$, consecutive
congruences give
$$
     w_i3^\epsilon m_{i+1}-w_{i+1}m_i\equiv0\pmod{2^{Q-i-1}}.
$$
The absolute value is at most $5\cdot2^{t-4+h-i}<2^{Q-i-1}$.
Thus $w_i/(3^{J_{i+u}}m_i)$ is a fixed reduced fraction $N/D$,
$D>0$. Write $w_i=Ng_i$ and $3^{J_{i+u}}m_i=Dg_i$ for nonzero
integers $g_i$. We have $D\ne N$ since at $i=h-u$ equality
would give $|w_i|\ge3^{J_h}>2^{t-4}$.

Write $D=3^{2\ell+j}B_0$, $j\in\{0,1\}$, $3\nmid B_0$.
Put
$$
 Y=\frac{\log|N|}{t},\quad B=\frac{\log B_0}{t},\quad
 k_0=v_2(D-N),\quad k=\min(k_0,\lfloor Kt\rfloor),\quad
 \kappa=k/t,\quad l=\ell/t .
$$
Here $Y$ is local to the Padé argument. We will use the region
$$
 \begin{aligned}
 0\le Y,B&\le1,\qquad K-1+Y\le\kappa\le K,\\
 0.315(K-1+Y)&\le l\le
  0.316\min(\kappa+1.32-B,\ K+1.07-B).                         \tag{6}
 \end{aligned}
$$

Indeed $|N|\le2^{t-4}$ and $B_0$ divides the last $m_i$, so
$B_0\le2^{u+1}\le2^t$. At $i=t$, $2^h\mid(D-N)g_t$ and
$\log|g_t|\le t-4-Yt$. This gives the lower bound on $\kappa$
even after taking the minimum, since $Yt\le t-4$.

At the last cut $J_h\le2\ell+j+v_3(g_{h-u})$. Using
$v_3(g_{h-u})\le p(t-4-Yt)$ gives
$$
 l\ge (p/2)(K-1+Y)-0.0015-1/(2t).
$$
This suffices since $(p/2-0.315)(K-1)>0.0016$.
At the first cut $|g_t|\ge2^{\max(0,h-k_0)}$, so
$$
 \log D\le\theta J_{t+u}-t+1+\min(k_0,h)
      \le (\kappa+1+0.18\theta)t+7 .
$$
Here $h<K(t+1)$ and $J_{t+u}\le J_{2t}$. The last cut gives
$\log D\le\theta J_h+u+1\le(K+1+0.041\theta)t+5$.
Since $2\ell\le p(\log D-Bt)$, $p/2<0.316$, and $t>10^{10}$,
these imply both upper bounds of (6).

We now have
$$
                      9^\ell 3^j B_0\equiv N\pmod{2^k}.          \tag{7}
$$
Section 3 rules this out on (6), proving the claim.

## 3. The Padé comparison

### Two orders

For integers $0<U<\ell$ and $n\ge1$ define
$$
 \begin{aligned}
 P_n(X)&=\sum_{i=0}^U(-1)^i
       \binom{\ell+n}{i}\binom{U+n-i}{n}X^i,\\
 Q_n(X)&=\sum_{i=0}^n
       \binom{\ell-U+i-1}{i}\binom{U+n-i}{U}X^i .
 \end{aligned}
$$
Then $(1-X)^\ell Q_n(X)-P_n(X)$ is divisible by $X^{U+n+1}$.
To see this, write
$$
 Q_n(X)=[y^n]\,(1-Xy)^{U-\ell}(1-y)^{-U-1}.
$$
Expand $(1-X)^\ell$ as $((1-Xy)-X(1-y))^\ell$.
The term using $(-X(1-y))^d$ contributes to degree $m$ the amount
$$
 (-1)^m\binom\ell d\binom{U-d}{m-d}
       [y^{n-m+d}]\,(1-y)^{d-U-1},
$$
with zero for negative coefficient indices or $d>m$.
For $U<m\le U+n$ this vanishes. If $d\le U$ the second binomial
is zero, and otherwise the requested coefficient is above the
degree $d-U-1$. For $m\le U$ the last two factors after
$\binom\ell d$ multiply to
$\binom{U+n-m}{n}\binom n{m-d}$ by factorials. Summing gives
the coefficient of $P_n$ by Vandermonde's identity.

Consequently $P_n Q_{n+1}-P_{n+1}Q_n$ is a multiple of
$X^{U+n+1}$. Its degree is at most $U+n+1$ and its coefficient
there is $(-1)^U\binom{\ell+n}U\binom{\ell-U+n}{n+1}\ne0$.
It therefore does not vanish at $-8$.

For either order put
$$
            \Delta_n=3^jB_0 P_n(-8)-NQ_n(-8).
$$
By (7), $2^{3(U+n+1)}$ divides $\Delta_n$ if $3(U+n+1)\le k$.
We will force both $\Delta_n$ and $\Delta_{n+1}$ to vanish,
contradicting the determinant.

### Size

The binomial series, expanding in $8z/(1+z)$, gives
$$
 \begin{aligned}
 P_n(-8)&=[z^U]\,(1+9z)^{\ell+n}(1+z)^{U-\ell},\\
 Q_n(-8)&=[z^n]\,(1+z)^{\ell+n}(1+9z)^{U-\ell}.
 \end{aligned}
$$
Use Cauchy's estimate on circles of radii $1/20$ and $1/16$.
For the first integrand the log modulus increases with
$x=\cos(\arg z)$, since the derivative in natural logs is
$$
 \frac{(\ell+n)v}{1+v^2+2vx}
       -\frac{(\ell-U)w}{1+w^2+2wx},
 \qquad v=9/20,\quad w=1/20,
$$
and $v/(1+v)^2>w/(1-w)^2$. For the second integrand take
$v=1/16$, $w=9/16$. The derivative then has positive
denominator and numerator affine in $x$ of positive slope
$2vw(n+U)$. Hence the maximum is at an endpoint. We obtain
$$
 \begin{aligned}
 |P_n(-8)|&\le20^U(29/20)^{\ell+n}(20/21)^{\ell-U},\\
 |Q_n(-8)|&\le16^n\max\big((17/16)^{\ell+n},
                     (15/16)^{\ell+n}(16/7)^{\ell-U}\big).
 \end{aligned}                                                     \tag{8}
$$

### Common odd prime divisors

Take a prime $p_0>2$ and write $i,j',s',b'$ for the floors
after dividing $U,n,U+n,\ell+n$ respectively by $p_0$. Suppose
$$
 s'=i+j'+1,\qquad b'>s',\qquad \ell-U\le (b'-s')p_0.             \tag{9}
$$
Then $p_0$ divides every coefficient of $P_n$ and $Q_n$.
Use subscript $0$ for residues in $0,\ldots,p_0-1$, and write
$w_0=U_0+n_0-p_0$ and $v_0=(\ell+n)_0$. We have
$0\le v_0\le w_0$ by the last inequality. A carry in the
units of $A+B$ in base $p_0$ implies $p_0\mid\binom{A+B}A$
by counting multiples of powers of $p_0$ in factorials.

For the coefficient of $X^m$ in $P_n$, if $m_0\le w_0$ or
$m_0>U_0$, then $(U-m)+n$ carries. Otherwise $m_0>v_0$,
so $m+(\ell+n-m)$ carries. For $Q_n$ the sum $U+(n-m)$
carries if $m_0\le w_0$ or $m_0>n_0$. Otherwise $m_0>w_0$ and
$(\ell-U-1)_0=p_0+v_0-w_0-1$, so $(\ell-U-1)+m$ carries.
In each case one binomial factor is divisible as claimed.

### A finite cover

For each point of (6) choose real degrees per unit $t$ by
$$
 \tau=(\kappa-0.0001)/3,\quad
 v=0.376385\tau+0.070777l+0.111659(Y-B),\quad w=\tau-v.
$$
Define $S$ to be the maximum of
$$
 \begin{aligned}
 &B+4.32193v+0.53606(l+w)-0.07038(l-v),\\
 &Y+4w+0.08747(l+w),\\
 &Y+4w-0.09310(l+w)+1.19265(l-v).
 \end{aligned}
$$
These are (8) in bits per unit $t$ with the coefficients
rounded up, including those with a minus sign. To count primes
take all indices
$$
 0\le i\le10,\quad i\le j'\le i+3,\quad s'=i+j'+1,\quad
 s'+1\le b'\le2s'+1 .
$$
Define the endpoints of each such band by
$$
 \begin{aligned}
 A&=\max\left(\frac v{i+1},\frac w{j'+1},\frac\tau{s'+1},
       \frac{l+w}{b'+1},\frac{l-v}{b'-s'}\right),\\
 Z&=\min\left(\frac vi,\frac w{j'},\frac\tau{s'},\frac{l+w}{b'}\right).
 \end{aligned}
$$
Omit a quotient with denominator zero. Taking $At<p_0\le Zt$
imposes (9) at real degrees $vt,wt$. Write
$G=1.44256 Z-1.44270 A$, retaining its sign.

The following exact calculation is implemented by
`check_cells`. On each cell the same at most 26 bands give
$$
       \min(v,w,l-v)>1/4,\qquad
       3\tau-S+\sum_{\rm selected}G>0.000089.                  \tag{10}
$$
Here are the domain and subdivision rules. Set
$\kappa=K-1+Y+R$, $Y,R\ge0$, $Y+R\le1$. Use $B,f\in[0,1]$
and interpolate $l$ a fraction $f$ from the lower to the upper
bound in (6). Split the triangle at $Y+R=3/4$, where the two
upper bounds exchange. Triangulate the remaining quadrilateral
along the segment from $(3/4,0)$ to $(0,1)$. On each of the
three triangles the bounds are affine in $Y,R,B$. The image of
a product of a subtriangle and two subintervals is therefore
in the convex hull of its twelve vertex images, by interpolation
first in $f$ and then in $Y,R,B$. For a fixed choice of bands
the margin in (10) is concave on this hull, since $S,A$ are
convex and $Z$ is concave. The degree bounds are affine.

Select the bands whose sum of $G$ over the twelve vertices is
positive. Accept a cell if the margin exceeds $10^{-5}$ at each
vertex. Otherwise join the midpoints of the triangle and halve
both intervals to obtain sixteen children. The program checks
the stronger (10) over the accepted cells. At depths zero
through eight the numbers accepted are
$$
                   0,42,92,55,134,148,181,170,96.
$$
All three cells at depth zero are covered, with 918 leaves
and 1971 distinct vertices. This calculation uses exact rational
arithmetic, including the band endpoints.

### Rounding and prime estimates

Use $U=\lfloor vt\rfloor$ and the two orders
$n=\lfloor\tau t\rfloor-U$ and $n+1$. By (10) these satisfy the
degree restrictions, and even $3(\lfloor\tau t\rfloor+2)\le k$.
In each order the quantities $U,n,U+n,\ell+n,\ell-U$
differ from the real specifications by less than two.
Thus (8) gives $|\Delta_n|\le 2^{tS+20}$ in either order.
Indeed the sum and factor $3^j$ cost at most $\log 6<3$,
and twice the sum of the absolute degree coefficients of
any one form defining $S$ is less than twelve.

Each prime in
$$
                           At+2<p_0\le Zt-2                       \tag{11}
$$
satisfies (9) for both orders. The intervals are disjoint on
primes, since the floors at the first order fix all four
indices. As $s'\le24$, each lower endpoint is at least
$\tau t/25+2>0.048t>e^{20}$. The last inequality follows from
$t\ge\lfloor47\cdot10^9/K\rfloor$.
The [[../library/broadbent_kadiri_lumley_ng_wilk_2021_explicit_bounds_theta/theorem_1_table_14|lower estimate]]
and [[../library/broadbent_kadiri_lumley_ng_wilk_2021_explicit_bounds_theta/corollary_2_1|upper estimate]]
of Broadbent, Kadiri, Lumley, Ng, and Wilk, used as published
inputs at the library's claims-checked scope, give
$$
           1.44256 x<\vartheta(x)/\ln2<1.44270 x
                                 \qquad(x>e^{20}).
$$
Hence the sum of binary logs of primes in (11) is at least
$tG-6$, since $2(1.44256+1.44270)<6$. The bound holds also
for an empty interval, for which the proposed lower bound
is negative. Let $\Pi$ be the product over the selected bands.
Then for each order
$$
 \log(2^{3(U+n+1)}\Pi)\ge
       3\tau t+t\sum_{\rm selected}G-26\cdot6>tS+20
$$
by (10). This integer divides $\Delta_n$ and exceeds its
absolute value. Both orders therefore vanish, as required
for the contradiction in Section 2.

## 4. A fixed cut under the radical hypothesis

For (b) put $\eta=10^{-6}$ and
$\Delta=\lceil\eta((1+\theta)h+2)\rceil$. We take $i=t$.
If $e\le h$ is a nonnegative integer and $\theta e>t$,
then there are no integers $m,w$ with
$$
 3^e m\equiv w\pmod{2^h},\qquad |m|\le2^{h-t+1},
 \qquad 0<|w|\le2^{t-4-\Delta}.                                  \tag{12}
$$

Otherwise write $3^e m=w+2^h n$. Both $m,n$ are nonzero by
the bounds on $w$. Divide all three terms by their positive
greatest common divisor $d\le|w|$. They are now pairwise
coprime. Their absolute values in some order satisfy
$A+B=C$ with
$$
          2^h|n|/d\le C\le 3^e2^{h-t+1}+2^{t-4-\Delta}.
$$
In particular $\ln C\ge t\ln2\ge Y$ because $h\ge3Y$,
$t=\lfloor h/2\rfloor$, and $Y\ge10^{13}$.
The radicals of the three terms are bounded respectively by
$3|m|$, $|w|/d$, and $2|n|$. The radical hypothesis (2)
of the card implies
$$
    2^h|n|/d\le C<6|mwn|C^\eta/d .
$$
Canceling gives $h<\log6+h-t+1+t-4-\Delta+\eta\log C$.
This is impossible since $\log C\le(1+\theta)h+2$.

## 5. Three pieces and an excess window

Return to the words that remain after Section 1. In (a) set
$\Delta=0$. Use the value in Section 4 in (b). Write
$$
 s=\lceil at\rceil+\lceil\log t\rceil+3,\qquad
 c_t=4+\lceil\log t\rceil+\Delta .
$$
We have $s<t/100$ and $c_t<t/100$ using $t>10^{10}$ and,
in (b), $h\le2t+1$. Let $x$ be the largest $j\le t$
with $\theta J_j\le t-2$. Then $x\ge s$ and
$$
                  (1-a)t\le\theta J_x\le t-2.                   \tag{13}
$$
For $x=t$ the lower bound is the prefix test. Otherwise
$\theta J_x>t-2-\theta$ and $at>2+\theta$.

Write $\#_1 D$ for the number of ones in an interval $D$ of
positions and $\operatorname{exc}(D)=\theta\#_1D-|D|$. A
length $1\le u<t$ is allowed if
$$
              \operatorname{exc}(D)\le t-c_t-u                  \tag{14}
$$
for the following nonempty windows. In (a) take all intervals
in $[t,h)$ of length at most $u$. In (b) take all suffixes of
$[t,t+u)$. The length $\lfloor t/2\rfloor$ is allowed, since
the excess is at most $(\theta-1)t/2$. The length $t-1$ fails,
since even one letter has excess at least $-1>1-c_t$.
Take the largest allowed $u$. Fix the first witness $D=[d_0,d_1)$
in lexicographic order to the failure of $u+1$. Thus
$$
     |D|\le u+1,\qquad \operatorname{exc}(D)>t-c_t-u-1 .         \tag{15}
$$
This argument does not require monotonicity in $u$.

In (a) now choose the least cut $i$ supplied by Section 2 for this
$u$. In (b) use $i=t$. The three pieces are
$$
            I=[s,x),\qquad P=[i,i+u),\qquad F=[h,Q).
$$
They are disjoint. In (b), $D$ is a suffix of $[t,t+u+1)$,
so $D\setminus P$ has length one and $P\setminus D=[t,d_0)$.

A class fixes $x,u,i,d_0,d_1$ and the nine prefix counts at
$s,x,t,i,i+u,d_0,d_1,h,Q$. There are at most $(Q+1)^{14}$
classes. These data give the total number of ones on each
of the eight sets below, called atoms. We list them in
the order used for the calculation.
$$
 [0,s),\ I,\ [x,t),\ P\setminus D,\ P\cap D,\ D\setminus P,\
 [t,h)\setminus(P\cup D),\ F.                                    \tag{16}
$$
Indeed the ordered breakpoints split the word into intervals
with known counts. An atom may be empty or disconnected.

**Widths.** For a piece $J=[b,d)$ let $C_J$ denote the offset of
its own word in local positions and put $e=J_d$. For $I$ each
one at position $j$ contributes $2^{j-s}3^{e-J_{j+1}}$. By the
prefix test this is at most $3^e2^{at-s-1}$. Hence
$$
                 C_I\le t3^{J_x}2^{at-s-1}\le3^{J_x}/16=:Y_I .
$$
For $P$ the log of the contribution at $j$ is
$u-\theta+\operatorname{exc}([j,i+u))$. By (14) it is below
$t-c_t-1$. Summing fewer than $t$ terms gives
$$
                         C_P\le2^{t-5-\Delta}=:Y_P .
$$

For each of $I,P$ the only integer $w$ with
$$
 |w|\le2Y_J,\qquad
       \left\|\frac{3^{-e}w}{2^{Q-b}}\right\|<2/M                \tag{17}
$$
is zero. Use the modular inverse modulo $2^{Q-b}$ and distance
to the nearest integer. The second inequality yields
$3^e m\equiv w\bmod 2^{Q-b}$ with $|m|<2^{h-b+1}$.
For $I$ we have $3^e\le2^{t-2}$ and $|w|\le3^e/8$, so
$|3^e m-w|<2^{Q-b}$ and $3^e m=w$ forces $w=0$.
For $P$ in (a) this is the choice of cut in (5), which only
uses data fixed by the class. For $P$ in (b) the tilt gives
$\theta J_{t+u}\ge(1-a)(t+\lfloor t/2\rfloor)>t$,
so (12) applies.

## 6. Two estimates for the size of a class

Take a fixed class. Write $n_A=|A|$, $k_A=\#_1A$, and
$H(A)=n_A H_2(k_A/n_A)$ with value zero if $n_A=0$.
The first $h$ letters give the upper bound
$$
                       \log\#\text{class}\le B=\sum_{A\ne F}H(A) \tag{18}
$$
where $A$ runs over (16). Indeed the words on each atom have at
most $\binom{n_A}{k_A}\le2^{H(A)}$ choices, by taking one term
of the binomial expansion at success probability $k_A/n_A$.

### Two projections

Fix all letters outside $I,P,F$. On each piece $J$ take all words
with the prescribed counts on its atoms and for $I,P$ impose the
corresponding width bound $C_J\le Y_J$. Call the sets $\mathcal W_J$.
For $J=[b,d)$ use the phase
$$
                  \phi_J(c)=-3^{-J_d}c/2^{Q-b}\pmod1 .
$$
By the offset formula of Section 1 the number $n/2^Q$ modulo one
is a fixed exterior term plus
$$
       \Phi=\phi_I(C_I)+\phi_P(C_P),\qquad \Psi=\phi_F(C_F)
$$
added together. In fact $2^b3^{J_Q-J_d}C_J$ is the contribution
to the full offset, and the totals on the pieces are fixed.

All the starts of $\mathcal I$ lie in an arc of length less than
$1/M$ after division by $2^Q$ modulo one. Group each phase
$\Phi,\Psi$ by the bin $\lfloor M\{\cdot\}\rfloor$ for its
fractional part. The bin sums modulo $M$ lie in at most four
residues, since replacing the phases by their lower bin endpoints
enlarges the arc by at most $2/M$. Let $E_\Phi,E_\Psi$ be the
sums of squares of bin populations for the two groups of pieces.
Cauchy-Schwarz for each possible bin sum bounds the number of
triples by $4\sqrt{E_\Phi E_\Psi}$. The $F$ phases are distinct
multiples of $1/M$ by the residue bijection at fixed count, so
$E_\Psi=|\mathcal W_F|$.

For $J=I,P$ write $c_J(w)$ for the count of ordered pairs of
its words with offset difference $w$. Pairs in one $\Phi$ bin
give differences $v,w$ satisfying
$$
 |v|\le Y_I,\quad |w|\le Y_P,\quad
             \|\phi_I(v)+\phi_P(w)\|<1/M .
$$
The projection onto **either** coordinate is injective on this
set of differences. For fixed $v$, subtracting two relations
gives (17) on $P$ for the difference of the $w$'s, and for fixed
$w$ it gives (17) on $I$. Therefore
$$
 E_\Phi\le\sum_{(v,w)}c_I(v)c_P(w)
              \le \|c_I\|_2\|c_P\|_2.                            \tag{19}
$$

### Energy of a piece

For $z>0$ let $E_b(z)$ sum $z^{\sum_{\nu=1}^4 J_b(n_\nu)}$
over residue quadruples with $n_1+n_2\equiv n_3+n_4\bmod 2^b$.
Use $E_0=1$ and $F_*(z)=(\log E_{12}(z))/48$. At fixed count
$k$ on $v$ letters, two ordered pairs with equal offset
difference give equal residue difference. They therefore
contribute $z^{4k}$ to $E_v(z)$, with distinct quadruples
for distinct choices. By
[[theory/spine_potential/L13532_block_energy_half_floor/_index|L13532 (a)]],
$E_{b+d}(z)\le E_b(z)E_d(z)$ for positive $b,d$. The use of
positive representatives there makes no difference by the
residue bijection. Now $E_1(z)=1+6z^2+z^4\le(1+z)^4$
and $E_{12}(z)\ge1$. Splitting off blocks of twelve and
then single letters gives
$$
 \|c_J\|_2^{1/2}\le E_v(z)^{1/4}z^{-k}
                   \le(1+z)^{12}\,2^{vF_*(z)-k\log z}.           \tag{20}
$$

Let $\mathcal E$ be the atoms outside $I,P,F$. For any positive
$z_I,z_P$ put
$$
 \begin{aligned}
 S&=\sum_{A\in\mathcal E}H(A)+\tfrac12 H(F)
       +\sum_{J=I,P}\big(n_J F_*(z_J)-k_J\log z_J\big),\\
 C_z&=2+12\log((1+z_I)(1+z_P)).
 \end{aligned}
$$
Here $n_P,k_P$ sum the two atoms of $P$. Counting the exterior
fillings by their atom counts, (19) and (20) give the second
bound $\log\#\text{class}\le S+C_z$.

## 7. A certificate for all positions of the window

Write $T(j)=\theta J_j-(1-a)j$ in this section only.
Let $\delta=0$ in (a) and $\delta=2(1+\theta)10^{-6}$ in (b).
Set $c=6$ in (a) and $c=8$ in (b). In (b),
$\Delta\le\delta t+2$ since $h\le2t+1$.
Use the ten nonnegative quantities below in the indicated
order. Set the last two to zero in (a).
$$
 \begin{aligned}
 b_0&=T(s),& b_1&=T(h),& b_2&=T(Q),\\
 b_3&=t-\theta J_x,& b_4&=\theta J_x-(1-a)t,&
 b_5&=at+\log t+5-s,\\
 b_6&=u+1-|D|,\qquad
 & b_7&=u+\operatorname{exc}(D)+(\delta-1)t+\log t+c,\\
 b_8&=T(d_0),& b_9&=1-|D\setminus P|.
 \end{aligned}                                                     \tag{21}
$$
The bounds follow from the tilt, (13), the choice of $s$, and
(15). In (b) the prefix at $d_0$ consists of the first four atoms
in (16), and $|D\setminus P|=1$. In (a) only membership in $P$
and $D$ matters in the middle part $[t,h)$. Thus the same
constraints work in all orders of their endpoints.

For any $0<\mu<1$ and $y_i\ge0$ bound the log count by
$$
               C_z+\mu B+(1-\mu)S+\sum_{i=0}^9 y_i b_i.           \tag{22}
$$
This follows by averaging the two bounds, rounding the additive
cost up to $C_z$, and adding nonnegative terms. Expand (22) as
constant terms and terms
$c_A H(A)+\alpha_A n_A+\beta_A k_A$ on the atoms. Here $c_A$
is $\mu$ on $I$ and the two atoms in $P$, $(1-\mu)/2$ on $F$,
and one elsewhere. For $c_A>0$ each term is bounded above by
$$
       n_A\left(\alpha_A+c_A\log(1+2^{\beta_A/c_A})\right)
$$
by maximizing $c_A H_2(p')+\beta_A p'$ over $0\le p'\le1$.
Let $\lambda_0,\lambda_1,\lambda_2$ be upper bounds for the
parentheses on the first three atoms, the middle four, and
the last atom, respectively. Their lengths sum in these groups
to $t,h-t,t$. As $0\le h-Kt<K$, (22) is bounded above by
$tV+C+C'\log t$ with
$$
 \begin{aligned}
 V&=\lambda_0+(K-1)\lambda_1+\lambda_2
                 +y_3+(a-1)y_4+ay_5+(\delta-1)y_7,\\
 C&=C_z+K\max(0,\lambda_1)+5y_5+y_6+cy_7+y_9,\qquad
 C'=y_5+y_7 .
 \end{aligned}                                                     \tag{23}
$$

The exact witnesses are the seven rows of `ROWS` in the
[program](evidence/main.py). Each row starts with $r$ and $10^8g$.
The remaining integers divided by $10^9$ give
$\mu,z_I,z_P,y_0,\ldots,y_9$. The polynomial $E_{12}$ is
computed by integer convolution. Namely square the polynomial
with coefficients $B_0^{J_{12}(n)}$ at indices $0\le n<2^{12}$,
where $B_0=2^{37}$, and fold indices modulo $2^{12}$.
Squaring each folded value and summing gives $E_{12}(B_0)$.
The sum of the coefficients of $E_{12}$ is $2^{36}$, so the
digits in base $B_0$ give those coefficients without carries.

For each row the program checks (23) using 160-bit ball
arithmetic with outward rounding. It verifies $V>0$, $C<50$,
$C'<1/2$, and, with $\rho=1-g-V/K$ and $h_*=47\cdot10^9$
in (a), $h_*=3\cdot10^{13}$ in (b),
$$
       \rho h_*>64+15\log h_*,\qquad \rho h_*\ln2>15 .
$$
The second inequality makes the margin in the first increase
for $h\ge h_*$. Since $t\le h/K$ and $Q+1\le2h$, the total
over the $(Q+1)^{14}$ possible classes has log at most
$$
 \frac VK h+50+\tfrac12\log h+14(1+\log h)
                \le(1-g)h-\tfrac12\log h .
$$
Each discarded set in (a) costs at most $2^{(1-g-0.001)h}$
by Section 1. As $h^{-1/2}+2\cdot2^{-0.001h}<1$ in the
stated range, this proves (1) in both parts.
