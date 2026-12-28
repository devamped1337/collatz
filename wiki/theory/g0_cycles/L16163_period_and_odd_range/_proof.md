---
name: theory/g0_cycles/L16163_period_and_odd_range/_proof
desc: |
  Use rational approximants and a logarithmic integral to bound
  the least odd site in terms of the odd count. A restricted range
  then permits too few binary words to distinguish all odd sites.
tags: []
sources: []
created: 2026-12-27T10:46:50Z
updated: 2026-12-27T10:46:50Z
---

# theory/g0_cycles/L16163_period_and_odd_range/_proof

***

For [[theory/g0_cycles/L16163_period_and_odd_range/_index|L16163]] let $C$ be
a positive shortcut cycle other than $1,2$, with least period $S$, odd count
$p$, minimum $m$, and greatest odd site $B$. Use $\lg=\log_2$, $\theta=\lg3$,
and $\eta_C=S-p\theta$. From
[[theory/g0_cycles/L16161_periodic_excess_clock/_index|L16161]] we use
$m>M=3\cdot2^{33}$, $p\ge190537$, the slope bounds in Section 2, the binary
bijection (2), and the identity (1)
$$
 \eta_C=\sum_{x\ {\rm odd\ in}\ C} c(x),\qquad
 c(x)=\lg(1+1/(3x))<1/(2x).
$$
The labels (1) and (2) below refer to that proof. The two estimates here use
neither the total excess bound nor an estimate for the number of periodic
sites.

## 6. A height bound for every period

We prove $m<p^{16}$ for all $p$ and $m<p^4$ for $p<2^{512}$ before using them
for the range. Write $t=\lg p>17$. Equation (1) gives $m<p/\eta_C$. Also
$3p/2<S<2p$ by the period slope bounds in Section 2 of L16161.

### 6.1. Periods below $2^{512}$

For each integer $17\le i\le511$, the program exhibits relatively prime $a,c$
with
$$
 2^{i+2}\le c<2^{2i},\qquad |c\theta-a|<2^{-i-2}.
$$
To generate candidates apply Euclidean division to the numerator and
denominator of the lower rational bound for $\theta$ from the log series in
Section 2 of L16161, using the cutoff 1301. Starting with columns
$(1,0),(0,1)$ replace the pair by (quotient times first plus second, first).
Use the first new column with denominator at least $2^{i+2}$. The inequalities
and gcd are checked directly, so no convergent theorem is being invoked. If
$i=\lfloor t\rfloor$, $c>p$ implies $Sc-pa\ne0$, hence
$c\eta_C\ge1-p|c\theta-a|>1/2$. This gives $m<2pc<2p^3<p^4$.

### 6.2. Bounding the common denominator

Write $L(m)=\operatorname{lcm}(1,\ldots,m)$ in this subsection only. We show
$$
                         \lg L(m)\le1.62m.                    \tag{13}
$$
The program checks $L(m)^{50}\le2^{81m}$ through 4096. For larger $m$ consider
the factorial ratio
$$
 D(m)=\frac{m!\,\lfloor m/30\rfloor!}
 {\lfloor m/2\rfloor!\lfloor m/3\rfloor!\lfloor m/5\rfloor!}.
$$
A prime power $q$ contributes
$k-\lfloor k/2\rfloor-\lfloor k/3\rfloor-\lfloor k/5\rfloor+\lfloor k/30\rfloor$
to the valuation at its prime, with $k=\lfloor m/q\rfloor$, by counting
multiples in the factorials and summing over powers of that prime. The
expression is periodic of period 30, nonnegative by the 30 checks, and at
least one for $1\le k<6$. Thus $L(m)$ divides $D(m)L(\lfloor m/6\rfloor)$,
since each prime power in $(m/6,m]$ contributes one needed additional prime
factor.

For $1\le x\le m$ the error between $\lg(\lfloor x\rfloor!)$ and
$\int_1^x\lg u\,du$ has absolute value at most $\lg m$. At integer endpoints
compare the upper and lower rectangle sums, whose difference is the log of the
endpoint. The remaining fractional interval subtracts at most $\lg m$ from
this nonnegative error. Evaluating the five integrals gives
$$
 \lg D(m)\le m\left(\frac12+\frac{\lg3}{3}+\frac{\lg5}{5}
                         -\frac{\lg30}{30}\right)+5\lg m
              \le1.33m+5\lg m .
$$
The coefficients of the terms linear in $x$ cancel, and the constant from the
lower limits is negative. The check of the coefficient raises
$2^{15}3^{10}5^6/30$ to the tenth power and compares with $2^{399}$. Now
$5\lg m\le0.02m$ from 4096 on, by differentiation. Induction gives (13) since
$1.33+0.02+1.62/6=1.62$.

### 6.3. A rational integral for large $p$

Let $t\ge512$ and let $n$ be the least even integer at least $3t/5+4$. Put
$$
 P(x)=(x-2)^2(x-3)^3(x-4)^2(5x-12),\quad
 (3-x)P(x)^n=\sum_j c_j x^j,\quad C=c_{4n}.
$$
On $[2,4]$ we have $|P(x)|/x^4<1/288$. For each hundredth interval
$[k/100,(k+1)/100]$, $200\le k<400$, majorize each absolute linear factor by
its larger endpoint magnitude and use $x\ge k/100$. The verifier checks all
200 products. On $[3.60,3.61]$ the corresponding lower bound exceeds $2^{-9}$
by using factors $1.60,0.60,0.39,6$ with multiplicities and $x\le3.61$. Also
$$
 |C|\le 6(5^2 6^3 7^2\cdot27/3^4)^n<6\cdot2^{17n}.
$$
This is the triangle inequality on the sum of absolute coefficient
contributions at radius 3, divided by $3^{4n}$.

For $(a,b)=(2,3),(3,4)$ integrate termwise to get
$$
 I(a,b)=\int_a^b(3-x)P(x)^n x^{-4n-1}\,dx
        =C\ln(b/a)+\sum_{j\ne4n} c_j\frac{b^{j-4n}-a^{j-4n}}{j-4n}.
$$
The rational part has denominator dividing $D=L(4n+1)$. Indeed $|j-4n|$
divides $D$, and for $j<4n$, $y^{4n-j}$ divides $c_j$ at each endpoint
$y=2,3,4$. To see this, for the prime dividing $y$ let its exponent in $y$ be
$e$. Give each linear factor in $P$ the valuation of its constant term capped
at $e$. With multiplicities the sums at $2,3,4$ are respectively $5,4,8$, at
least $4e$. Each of at most $j$ choices of a linear term in the product loses
at most $e$ from the assigned count. The factor $3-x$ costs nothing in this
lower bound.

Consequently
$$
 W=(2p-S)I(2,3)+(p-S)I(3,4)=C(p\ln3-S\ln2)+R_0,\quad DR_0\in\mathbb Z.
$$
Both contributions to $W$ are positive since $n$ is even, the integrand
changes sign at 3, and $2p-S>0>p-S$. Using $S-p>p/2$, the lower interval above
of length $1/100$ where $(x-3)/x>1/8$, and $|3-x|/x\le1$ everywhere, we get
$$
 p\,2^{-9n}/1600<W\le2p\,288^{-n},\qquad
 DW\le 2^{t+1+1.62}2^{-5n/3}<1/2 .
$$
Here (13) gives $D\le2^{6.48n+1.62}$ and $288^{75}>2^{486+125}$. If $R_0\ne0$,
$|W-R_0|\ge1/D-W>W$. For $R_0=0$ it equals $W$. Thus $C\ne0$ and
$\eta_C>p\,2^{-26n}/9600$ since $\ln2<1$. We conclude
$$
       \lg m<26n+14<15.6t+170<16t .
$$
This uses the factor $p$ in the lower bound for $W$.

## 7. Counting odd itineraries in a strip

Suppose $\lg(B/m)\le1.09$. From any odd start on the lap let $x_j$ be the
successive odd sites, $h_j=\lg(x_j/m)$, and $G_j$ the sum of the first $j$
gaps, $G_0=0$. Then
$$
 0\le h_j=h_0+j\theta-G_j+e_j\le1.09,\qquad
 0\le e_j=\sum_{i<j}c(x_i)\le j/(2m).
$$
Take $l=\lceil(\lg m+3)/\theta\rceil$. Through $j=l$ the last bound is less
than $\epsilon=1/20000$ by $m>M$ and the decrease of $(\lg m+4)/m$ there. Also
$G_l\ge l\theta-1.09>\lg m+1.09$. A gap string through $l$ supplies $G_l$ bits
by concatenating one followed by $g-1$ zeros for each gap. By (2), two odd
labels with the same string coincide, since all lie below $2^{G_l}$. There
must be at least $p$ strings.

Set $a_j=\lfloor h_0+j\theta+\epsilon\rfloor$, with fractional part $r_j$. The
integer $a_j-G_j$ is 0 or 1 because $0\le h_j+\epsilon-e_j<2$. If this integer
is 1, then $r_j\le0.09+\epsilon<0.0901$. Use the half-open interval
$[0,0.0901)$ for these possible choices. The positions of the possible choices
and all differences $a_{j+1}-a_j$ are fixed on at most $2(l+1)$ half-open arcs
for $h_0\bmod1$. Cut at the two endpoints of each translated interval, one of
which is the floor discontinuity. Integer changes to $h_0$ cancel from
differences.

In every group of 53 consecutive positions the phases differ from a translate
of the grid of step $1/53$ by displacements in an interval of length less than
$0.004$, since $84<53\theta<84.004$ and $84$ is coprime to 53. Thus the number
in the possible-choice interval is at most five because $53(0.0901+0.004)<5$.
This also holds in a shorter final group by extension. Each assignment of the
optional bits fixes the gaps by differencing. With $N=l+1$,
$$
 p\le 2N\cdot 2^{5\lceil N/53\rceil},
 \qquad t=\lg p\le\lg(2N)+5+5N/53.
$$
Use $N\le N_h(t)=(ht+3)/1.584+2$, where $h=4$ on $17\le t<512$ and $h=16$ on
$t\ge512$. The verifier bounds $\lg(2N_h(t))$ by its next integer at the left
endpoints and checks the right side is strictly below $t$. It stays below,
since the derivative of the unrounded right side is at most
$1/(t\ln2)+5h/(53\cdot1.584)<1$ on each respective range. The integer log
bounds at $t=17$ and $t=512$ are 7 and 14 respectively. Substitution gives
upper bounds $172283/10494<17$ and $483931/954<512$. This contradiction rules
out the closed strip, so $\lg(B/m)>109/100$. The argument leaves open cycles
with larger odd range.
