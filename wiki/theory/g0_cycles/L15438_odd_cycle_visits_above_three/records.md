---
name: theory/g0_cycles/L15438_odd_cycle_visits_above_three/records
desc: |
  Binary records for shifts of one stay. Equal sums force a
  product of root distances to be small. Three terms use forward
  propagation below 27/8 and two use backward propagation up to
  a limiting band ratio of four.
tags: []
sources: []
created: 2026-12-26T08:01:10Z
updated: 2026-12-26T08:29:14Z
---

# theory/g0_cycles/L15438_odd_cycle_visits_above_three/records

***

This part of the [proof of L15438](_proof.md) gives the
single-word bound (5) and the root comparison (7). It also
gives their two-term versions for
[[theory/g0_cycles/L15439_odd_cycle_stays_up_to_four/_index|L15439's wider bands]].
The calculation uses only the logarithm estimate stated on
[the card](_index.md).

## The rotation and the record

Throughout, $\log$ is binary. Set
$$
 \theta=\log 3,\qquad p=\theta-1,\qquad c=1-p,\qquad g=5.11631.
$$
Thus $0<c<p$, $p<2c$, $2p-c<2c$, and $3p-2c<1$.
The logarithm hypothesis with $a$ nearest to $j\theta$, $b=j$
has height at most $2j$. Since $4.1163051+0.000004<g-1$, it gives
$$
 \|j\theta\|\gg j^{-(g-1)}\qquad(j\ge1),
 \tag{1}
$$
where the norm is distance to the nearest integer. Irrationality
absorbs the finitely many small $j$.

In any cycle the reduced denominators agree because at a step
the odd denominator can only decrease by divisibility. Denote it
by $q$. Put $e_i=v_2(3y_i+1)$ and reduce the mean as $a/u$.
Multiplying the step ratios gives
$$
 0<\frac au-\theta
   =\frac1K\sum_i\log(1+1/(3y_i))\ll M^{-1},
 \qquad M\ll u^g.                                             \tag{2}
$$
The second assertion follows from (1). A bounded integer minimum
allows only finitely many cycles since a single site fixes a cycle.
Thus $M,u$ both tend to infinity with $K$ for integer cycles.

A block of $m$ consecutive multiples of $\theta$ has discrepancy
$O(m^{-1/g})$ on all arcs, uniformly in translation. Indeed, take
a reduced approximation $a/d$ by the pigeonhole principle with
$d\le H=\lfloor m^{(g-1)/g}\rfloor$ and $|d\theta-a|\le1/H$.
Then $d\gg H^{1/(g-1)}$ by (1). Each block of $d$ phases is
within $1/H\le1/d$ of a translated grid, point by point. Complete
blocks and a final remainder give discrepancy $O(1/d+d/m)$.

Consider $L=\lfloor M^\sigma\rfloor$ successive sites
$y_0,\ldots,y_{L-1}$ in $[M,RM]$, where $0<\sigma<1$ is fixed and
$q=M^{t+o(1)}$ for some finite $t\ge0$. Put
$$
 D_M=\log(R/2),\quad D=\lim D_M,\quad
 W=(\log M)^{-2},\quad \Delta=L/M.
$$
Use the bands of [L15438](_index.md) and the additional bands
$R=27/8$ and $R=4-1/\log M$ for two terms. In all rows $D_M<1$.
Writing $G_j=\sum_{i<j}e_i$ from the start of this stay and
$z=\log(y_0/M)$ gives
$$
 \log(y_j/M)=z+j\theta-G_j+\epsilon_j,\qquad
 0\le\epsilon_j\le L/(3M\ln 2)=o(W).
$$

Choose a fixed $B$ so every block of $B$ successive rotation
phases meets $I=[0.80,0.81]$. Choose three distinct primes
$b>3(4^B-3^B)$, each greater than four. Let $P$ be their maximum
and fix $C_1>1000P$. Use all shifts
$$
 0\le h\le L/C_1,\qquad p_h=\lfloor h\theta\rfloor,\qquad
 v_h=h\theta-p_h\in[0,W],\qquad x_h=2^{v_h}.
$$
Their number $J$ is $M^{\sigma+o(1)}$, also on each fixed
subinterval of positive relative length in $[0,W]$, by discrepancy.

For $0\le i\le\lfloor3L/4\rfloor$ set
$$
 m_i=\lfloor z+i\theta+2PW\rfloor,\quad
 w_i=z+i\theta+2PW-m_i,\quad f_i=m_{i+1}-m_i .
$$
We use $f_i$ only where both dates are present. The phase advances
by $p$ modulo one, and $f_i=1$ below $c$, $2$ otherwise. For $b=1$
or a chosen prime, put
$$
 \begin{aligned}
 A^{(b)}_{i,h}&=2^{1+G_{i+bh}-bp_h-m_i},\\
 Y^{(b)}_{i,h}&=A^{(b)}_{i,h}y_{i+bh}
       =M\,2^{1+w_i-2PW+bv_h+\epsilon_{i+bh}} .
 \end{aligned}
$$
All indices fit. The logarithm of $Y^{(b)}_{i,h}/M$ lies in
$[1-2PW,2)$ for large $M$, and $D'=D_M+2PW<1$. Hence the
integer $\log A^{(b)}_{i,h}$ lies strictly between $-1$ and $2$.
Thus $A^{(b)}_{i,h}$ is one or two. It must be two at every
**forced** date $w_i>D'$. Direct substitution gives
$$
 2^{f_i}Y^{(b)}_{i+1,h}=3Y^{(b)}_{i,h}+A^{(b)}_{i,h}.           \tag{3}
$$

Drop the superscript when $b=1$. Record $A_{i,h}-1$ at each
unforced date of the $m=\lceil\log_3(128qM)\rceil$ dates just
before a common date $i_0$. Use $i_0=\lfloor L/4\rfloor$ for
three terms and $\lfloor2L/3\rfloor$ for two. There is room in
both cases. At $0\le w_i\le D'-p$, the dates $i,i+1$ are
unforced and $f_i=1$. Mark each such pair wholly inside the
record. They are disjoint, since $D'-p<c<p$. As
$$
 e_{i+h}=f_i+\log A_{i+1,h}-\log A_{i,h}\ge1 ,
$$
a pair takes only the values $00,01,11$. The table in L15438 and both bands in L15439 have
$D\ge p$. For the total number $N$ of bits and the number $d$
of marked pairs, discrepancy on these $m$ dates gives
$$
 \frac{(N,d,N-2d)}{\log M}=(1+t)(n_0,d_0,l_0)+o(1),\qquad
 n_0=\frac D\theta,\quad d_0=\frac{D-p}{\theta},\quad
 l_0=n_0-2d_0.                                                  \tag{4}
$$
In particular the number of different words is at most
$M^{(1+t)Q+o(1)}$ for $Q=l_0+\theta d_0$.

## What an equal sum forces

Take two tuples of the same size $k\le3$ with equal sums of
recorded words, coordinatewise over the integers. Let $a_h$ be
the difference of their multiplicities. Form
$$
 U_i^{(b)}=\sum_h a_h Y^{(b)}_{i,h},\qquad
 V_i^{(b)}=\sum_h a_h A^{(b)}_{i,h}.
$$
They obey (3) in place of $Y,A$, with $|U_i^{(b)}|\le12M$,
$|V_i^{(b)}|\le k$, $qU_i^{(b)}$ integral, and $V_i^{(b)}=0$
at forced dates. The equality gives $V_i=0$ on the entire
recording window. Thus $3^m\mid qU_{i_0}$ and $U_{i_0}=0$.

For $k=1$, equality of $Y_{i_0,h}$ determines the factor $A$
by the parity of $qY_{i_0,h}$ and hence determines the site
$y_{i_0+h}$. In a stay of length at most $K$ all these sites are
distinct. Thus the single-word count gives
$$
                 \sigma\le(1+t)Q.                               \tag{5}
$$

For $k\le2$ read (3) backwards from a zero. If $U_{i+1}=0$
then $U_i=-V_i/3$. On a cycle $q$ is prime to three, since
composition around one lap gives a denominator dividing
$2^{G_K}-3^K$. Thus $3$ divides $V_i$, forcing $V_i=U_i=0$.
In particular all earlier dates are zeros for the integer cycles
used in the two-sum bound.

For three terms use $R\le27/8-1/\log M$, as holds eventually
throughout the first table. Thus $D'<2p-c$. Read forward from
$i_0$. Each $U_i$ is integral as its denominator divides both
$q$ and a power of two. Every forced date through $2L/3$
has $U_i=0$. Indeed a zero with $f_i=2$ gives another zero
since $|V_i|\le3$. A nonzero successor requires $w_i<c$ and
$U_{i+1}=\pm1$. Now $w_{i+1}=w_i+p\ge p$, so $f_{i+1}=2$.
If this date were forced, $4U_{i+2}=\pm3$ would be impossible.
Thus
$$
 w_i\le D'-p<p-c,\quad w_{i+2}=w_i+p-c\le D'-c<c,\quad
 |U_{i+2}|\le6/4.
$$
A forced date $i+2$ gives $2\mid U_{i+2}$ and hence a zero.
In any event $w_{i+3}=w_i+2p-c$ lies strictly between $D'$
and $3p-2c<1$. Thus $4\mid U_{i+3}$ while $|U_{i+3}|\le3$.
Continue from this zero. The extra dates for this check fit.

## From zero to power sums

Let $F_j=2^{G_j}y_j$, let $T$ shift a sequence by one, and put
$\mathcal A=\sum_h a_h2^{-p_h}T^h$. Then
$U_i=2^{1-m_i}(\mathcal A F)_i$. For three terms take the dates
in $[L/3,L/2]$ with $w_i\in I$ and for two terms take every date
there. At each selected date $(\mathcal A^b F)_i=0$ for each
chosen prime. Indeed every evaluation of $\mathcal A F$ in
$\mathcal A^{b-1}(\mathcal A F)$ shifts the date by at most
$PL/C_1$ and the phase by at most $PW$ modulo one. For three
terms the phases remain in $[0.79,0.82]$, all forced.

Let $i,i+r$ be successive selected dates, so $1\le r\le B$.
The sequence $F_{j+r}-3^rF_j$ is integral since
$F_{j+1}=3F_j+2^{G_j}$. Apply $\mathcal A^b$ to that sequence
at $i$ and reduce modulo $b$. Its coefficients have only powers
of two in their denominators. The commuting shifts in
characteristic $b$ give
$$
 \begin{aligned}
 0&\equiv 2^{1-m_i}\sum_h a_h 2^{-bp_h}
                     (F_{i+r+bh}-3^r F_{i+bh})\\
  &=2^{m_{i+r}-m_i}U^{(b)}_{i+r}-3^r U_i^{(b)}\\
  &=\sum_{j=0}^{r-1}3^{r-1-j}2^{m_{i+j}-m_i}V_{i+j}^{(b)}
                                                      \pmod b .
 \end{aligned}
$$
This reduction uses no inverse of $q$ modulo $b$. The last
integer has magnitude at most $3(4^r-3^r)<b$. It vanishes.
Iterate from first to last selected date. A power of three of
exponent $\gg L$ divides the final $qU^{(b)}$, whose magnitude
is at most $12qM$. Thus it vanishes. Dividing by the common
factor $M2^{1+w_i-2PW}$ gives
$$
                   \left|\sum_h a_h x_h^b\right|\ll\Delta .       \tag{6}
$$

Cancel any common shifts, and use $k$ for the remaining size
on each side. Take $k$ of the primes. In the elementary symmetric
functions $s_j$ of the $k$ numbers $x_h-1$ on one side, the
map to the $k$ power sums of $x_h$ is polynomial. Its derivative
at zero has entries $(-1)^{j-1}j\binom bj$ by Newton's identities.
Indeed the coefficient of $z^\ell$ in
$-z(d/dz)\ln(1+\sum_j(-1)^js_jz^j)$ is the power sum of order
$\ell$ of the shifted roots, with linear term
$(-1)^{\ell-1}\ell s_\ell$ for $\ell\le k$ and none thereafter.
The columns of the derivative are independent since a relation
would give a polynomial of degree at most $k$ vanishing at zero
and at the $k$ primes. Both vectors of symmetric functions tend
to zero. The local inverse has bounded derivative there, even
when some roots coincide. Thus (6) makes corresponding
coefficients of the two monic root polynomials differ by
$O(\Delta)$. Evaluation at any root of either side gives
$$
              \prod_{j=1}^k |x_h-\widetilde x_j|\ll M^{\sigma-1}, \tag{7}
$$
where the tildes denote the opposite roots. This also holds
before cancellation.

## Separation and the full period

Pass to a sequence with $r=\lim\log_M u$. If $\sigma+r<1$,
then for shifts incongruent modulo $u$,
$$
 |x_h-x_j|\ge(\ln 2)\|(h-j)\theta\|
       \ge(\ln 2)(1/u-O(L/M))\gg1/u                              \tag{8}
$$
by (2). All shifts are distinct modulo $u$ when $\sigma<r$.
For $k$ disjoint phase intervals of length and mutual gaps
comparable to $W$ inside $[0,W]$, take one shift from each.
If $\sigma<r$ and $\sigma+r<1$, the sum of the $k$ words
determines the ordered choices whenever (7) holds. An unmatched
root would have one opposite distance $\gg1/u$ and all the
others $\gg W$, contradicting (7) since $L/M=o(W^{k-1}/u)$.

If the entire integer cycle has odd spread at most eight, then
$u=K$. To see this, suppose
the spread is at most eight and $u<K$. Put
$$
 k_i=a-\sum_{j=0}^{u-1}e_{i+j},\qquad
 B_i=y_{i+u}-2^{k_i}y_i .
$$
There are no zeros by oddness and minimality of $K$. The ratios
$y_{i+u}/(2^{k_i}y_i)$ have product one since $\sum_i k_i=0$,
so there is a downcrossing $B_i>0>B_{i+1}$. But
$2^{e_{i+u}}B_{i+1}=3B_i+1-2^{k_i}$ forces $k_i>0$, making
$B_i$ a positive integer, then $k_i\ge3$. This gives
$y_{i+u}>8M$, a contradiction.
