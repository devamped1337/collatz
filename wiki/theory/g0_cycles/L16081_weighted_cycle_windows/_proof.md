---
name: theory/g0_cycles/L16081_weighted_cycle_windows/_proof
desc: |
  Bound reciprocal heights by the rank of each window.
  Sum a positive linear function over integer ranks, count
  level lists at each deficit, and use an integer basis for
  the initial test. A coefficient estimate gives the uniform
  loss without a floor on the sites.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g0_cycles/L16081_weighted_cycle_windows/_proof

***

Use the notation of the [statement](_index.md). Only Section 6
uses L14700(a). The minimum of a shortcut cycle is odd since
an even site has a smaller successor. The actual odd gaps are
$g_i=v_2(3y_i+1)$ and sum to $n$. Multiplication around the lap
gives
$$
  0<\Lambda=\sum_{i<K}\ln(1+1/(3y_i))
               <\frac13\sum_{i<K}\frac1{y_i}.                    \tag{4}
$$

## 1. Rank of a window

Take a circular occurrence of a gap word $g$ at site $y_i$.
The recurrence $2^{g_i}y_{i+1}=3y_i+1$ gives
$$
     y_{i+s}=2^{c_s}\left(y_i+\frac13\sum_{j<s}2^{-c_j}\right).    \tag{5}
$$
In particular starts of two occurrences differ by a multiple
of $2^{G_r+1}$, by subtracting (5) at $r$, since the final sites
are odd. They are distinct at distinct indices modulo $K$.
At the index with $c_s=-D$, (5) gives
$y_i\ge 2^D(m-r/3)$. Ordering all starts for this word increasingly,
the one of rank $j$, beginning at zero, therefore satisfies
$$
       y_i\ge 2^D(m-r/3)+j2^{G_r+1}.
$$

If $m\le r/3$ then (1) is immediate. Otherwise put
$A_g=2^{G_r+1-D}=2\cdot3^r2^{-b}$. Since $y_{i+s}\ge2^{c_s}y_i$,
$$
    \left(1-\frac r{3m}\right)\sum_{s=0}^r w_s\frac m{y_{i+s}}
                       \le\frac E{1+j A_g/m}.
$$
Here we used $m-r/3+jA_g\ge(m-r/3)(1+j A_g/m)$.
Summing over $i$, (4) gives a strict lower bound
$(3m-r)W\Lambda$ on the sum of the left sides. Also
$\sum_{i<K} c_r(g^{(i)})=-r\eta$ for the windows $g^{(i)}$
since each gap occurs $r$ times. Thus the corresponding sum of
$u$ is $Kt+\kappa r\eta$. We have $u>0$ since $c_r\le r(\theta-1)$.
For each occurrence
$$
       \frac E{1+jA_g/m}-u
          \le (E-u-ju A_g/m)_+ .
$$
The pairs of words and ranks are distinct. A word can contribute
only if $t-\kappa c_r<E\le W$, bounding $G_r$ since $\kappa>0$.
Each such word has only finitely many contributing ranks.

For constants $v>0$ and $d>0$ the function
$$
           \frac1x\sum_{j\ge0}(v-jd/x)_+
                  =\frac{(k+1)v}x-\frac{k(k+1)d}{2x^2},
            \qquad k=\lfloor xv/d\rfloor
$$
is nonincreasing for $x>0$. It is continuous at the breaks and
its derivative has the sign of $kd-xv$ between breaks. Thus
$C_t(m)/m\le C_t(X)/X$. Divide the summed bound by $m$, moving
$rW\Lambda$ to the right. All terms on the right can now be
bounded by replacing $m$ by $X$. Multiply by $X$ to obtain (1).
The multiple test follows by scaling $K$ and $\Lambda$ together.

## 2. The initial test and the loss

Apply (5) at the minimum through $K$ gaps and put $a_i=i\theta-J_i$.
Since $y_K=m$ and $a_K=-\eta$,
$$
  1+\frac1{3m}\sum_{j<K}2^{-a_j}=2^\eta,\qquad
  m\le y_i\le m2^{a_i+\eta}\quad(0\le i\le K).
$$
Thus $a_i+\eta=\phi_i+h_i\ge0$ with $h_i\ge0$ integral.
A zero level implies $m\le y_i<2m$, while a positive level
implies $y_i\ge 2^{1-\eta}m$ by (5). We have
$$
       3m(1-e^{-\Lambda})=\sum_{i<K}2^{-\phi_i-h_i}.
$$
Each positive level lowers its unshifted term by more than
$1/4$, proving (3).

For any convergent denominator $q$ of $\theta$, each block of
$q$ successive phases is a shifted regular grid with each point
moved by less than $1/q$ in a common direction. Indeed, consecutive
convergents have determinant of magnitude one and bracket
$\theta$, giving $|\theta-p/q|<1/q^2$ for the convergent $p/q$.
For $q=1$ the grid assertion is immediate. Consequently in
oriented cells of length $1/q$ based at the grid points there is
one phase per cell. For any initial interval of the unit circle
its count differs from $q$ times its length by at most two, from
the boundary cells. Integrating this discrepancy over the level
sets of $2^{-x}$ on $0\le x<1$, whose range has length $1/2$,
bounds the error of the sum by one. Its integral is $1/(2\ln2)$.
Apply this to the greedy blocks. Even allowing $3/2$ for the
error per block gives (2) from (3) when $m\ge X$.

## 3. A finite sum for the seventeen tests

Fix $r=41,\kappa=1/4,X=2^{71}$ and weights one. Use
$M=128$ and $t_0=23$. For each word the minimum of $c_s$ is
attained at a unique index $i$ by irrationality. Set
$$
     k_s=\lfloor(s-i)\theta\rfloor,\qquad
     \psi_s=(s-i)\theta-k_s,\qquad
     A_s=2^{-\psi_s}=\frac{2^{k_s}}{3^{s-i}} .
$$
The $k_s$ follow from the bit length of $3^{|s-i|}$. The
identity $D+c_s=\psi_s+l_s$ gives a bijection, for fixed $i$,
with lists of integers satisfying
$$
          l_s\ge0,\qquad l_i=0,\qquad
          l_{s+1}\le l_s+k_{s+1}-k_s-1 .                         \tag{6}
$$
Indeed $g_s=k_{s+1}-k_s+l_s-l_{s+1}$ recovers positive
gaps, and $\psi_s>0$ for $s\ne i$. In particular
$c_r=\psi_r-\psi_0+l_r-l_0$ and $2^{-b}=A_r2^{-l_r}$.
The bit $k_{s+1}-k_s-1$ is zero or one. Its sum on any
subinterval is at most $F=\lceil3r/5\rceil=25$ since
$\theta<317/200<8/5$. In particular $l_r\le F$.

Define the integer base value and losses by
$$
 \begin{aligned}
  T_i&=\left\lceil M\left(\sum_{s=0}^r A_s+
                   (317r/200-k_r+k_0)/4\right)\right\rceil,\\
  d_s(l)&=\lfloor M A_s(1-2^{-l})\rfloor,\qquad
  q=\frac M4 l_0+\sum_{s=0}^r d_s(l_s).
 \end{aligned}
$$
Here $3^{200}<2^{317}$ justifies the rounding of $\theta$.
Writing $e=l_r$ gives
$$
    M(E-u)\le T_i+Me/4-q-Mt,\qquad
             u\ge t-(e+1)/4>0.                                  \tag{7}
$$
Only first levels up to
$L=\max(0,\lfloor4(T_i-Mt_0)/M\rfloor)$ are needed.
Indeed reaching $e$ from zero after $i$ costs at least $e$
positive sites. Their unrounded losses total at least $e/4$,
cancelling the increase $e/4$ in $E+\kappa c_r$. Hence
$E+\kappa c_r\le T_i/M-l_0/4$. The other levels are at most
$L+F$. By (7) we can discard degrees
$q>T_i-Mt_0+MF/4$. All increments in $q$ are nonnegative.

Count by final level and degree. For each starting level
$0\le l\le L$ begin with the monomial $z^{Ml/4}$. At site $s$
multiply the polynomial for level $l$ by $z^{d_s(l)}$, keeping
only level zero when $s=i$. To pass to each level $l'$ at the
next site, sum the polynomials at
$l\ge\max(0,l'-(k_{s+1}-k_s-1))$. This is the suffix sum
prescribed by (6). Truncate after the degree bound above.

The program stores these coefficients as digits in base $2^w$
with $w>2r+L+\log_2(L+1)$. For any prefix of length $j\le r$
steps and given starting level, the nonnegative slacks in (6)
sum to at most $L+r$. Their number of possible lists is at most
$\binom{L+r+j}{j}\le 2^{L+2r}$. Hence even a full suffix sum of
counts over all starts fits one digit. No carry between degrees
is possible.

For each final level $e$, degree $q$, and $t$ take
$$
        v=T_i+Me/4-q-Mt,\qquad
        d=\frac{2\cdot3^r A_r}{X2^e}\left(Mt-M(e+1)/4\right).
$$
Both bounds in (7) give an upper sum per occurrence list of
$M^{-1}\sum_{j\ge0}(v-jd)_+$. For $v>0$ this is
$$
          \frac{(k+1)v-dk(k+1)/2}{M},\qquad k=\lfloor v/d\rfloor .
$$
Multiply by the coefficient and add over $i,e,q$. Rounding each
of the seventeen final totals up gives precisely the ceilings in
the statement. These are upper bounds for $C_t(X)$, with no
claim of exact equality to the unrounded sum in (1).

## 4. Enumeration of pairs

Here and in Section 3 the
[[theory/g0_cycles/L16081_weighted_cycle_windows/evidence/_index|integer program]]
performs the finite calculations. For $K\le10^{13}$ the right
side of (2) is less than $3K/4$ since $s(K)\le K$ and
$\ln2>2/3$. If $\Lambda\ge K/X$, then
$X(1-e^{-\Lambda})\ge K-K^2/(2X)>3K/4$. Thus it suffices
to enumerate $0<\Lambda<K/X$.

Use the integer basis
$$
    (p,q)=(217976794617,137528045312),\qquad
    (h,k)=(1193652440098,753110839881).
$$
The determinant has magnitude one, and $|p-q\theta|<2\cdot10^{-12}$.
Write $(n,K)=u(p,q)+v(h,k)$. Then
$$
   |v|=|qn-pK|< K(2q/X+2\cdot10^{-12})<1200.
$$
For each such $v$, the bounds $1\le uq+vk\le10^{13}$ give the
entire interval of integers $u$. For positive $n$, first test
the gap, then (2), and then all the inequalities (1) with the
listed ceilings until a failure. Count each pair only once.
Coprimality is tested directly by the greatest common divisor.

To bound the logarithms of two and three, use the first $96$
terms of $2\sum_{j\ge0}z^{2j+1}/(2j+1)$ for $z=(x-1)/(x+1)$.
In units $2^{-192}$ add $97$ to the sum rounded down term by
term to get an upper bound, since $z\le1/2$ and the geometric
tail costs less than one unit. Both ends of the resulting
interval for $\theta$ give identical continued fraction digits
through the first denominator above $10^{13}$. For (2) on the
short positive gaps, use
$\Lambda-\Lambda^2/2\le1-e^{-\Lambda}\le\Lambda$. The
enclosures separate every decision. This gives the two rows
of counts and the least excluded $K$.

## 5. Counting windows with few positive levels

The following count uses no fixed floor. Take $1\le r<K$ and
integer $d\ge0$. Consider the $K-r$ starts from zero through
$K-r-1$. At most $2N$ have a positive level at one of the
endpoints. At most $(r-1)N/(d+1)$ have more than $d$ positive
interior levels, by counting incidences.

For the others the two endpoint levels are zero. The bits
$$
          f_j=\lfloor(j+1)\theta+\eta\rfloor
                        -\lfloor j\theta+\eta\rfloor-1
$$
in any window have at most $r+1$ lists, by cutting the initial
fractional phase at the $r$ possible jumps. Their sum $F'$
is at most $F=\lceil3r/5\rceil$. We have
$g_j=1+f_j+h_j-h_{j+1}$ and $0\le h_{j+1}\le h_j+f_j$.

For one bit list, start at level zero and give weight $z$ to
each arrival at a positive level. The formal identity
$$
             1+z\sum_{s=1}^{l+f}(1-z)^{-s}=(1-z)^{-l-f}
$$
shows that summing over all paths with an additional final
factor $(1-z)^{-h_{\rm end}}$ gives $(1-z)^{-F'}$. Indeed
sum the last transition first, and continue backwards. The
paths ending at zero and using at most $d$ positive arrivals
are therefore no more numerous than the sum through degree
$d$ of these coefficients, namely $\binom{F'+d}d$.

The bits and levels fix the gaps. Formula (5) fixes the terminal
site modulo $3^r$ since multiplication by $2^{G_r}$ gives the
same integer offset for the word. As the terminal site is in
$[m,2m)$, at most $1+\lfloor m/3^r\rfloor$ distinct terminals
are possible. Each determines its index. Combining the counts
gives
$$
 N\ge\frac{d+1}{r+2d+1}
       \left(K-r-(r+1)(1+\lfloor m/3^r\rfloor)
                           \binom{F+d}d\right).                  \tag{8}
$$

## 6. Uniform constants

Take $2^a\le K<2^{a+1}$ and $a\ge13$.
By [[theory/g0_cycles/L14700_two_sided_log_bound/_index|L14700(a)]]
and (4),
$$
         3m<2^{53} K^{98/19}.
$$
Take $r=\lceil10a/3\rceil+37$. Then $r<K$ and
$r\theta>53+(98/19)(a+1)$ by $3^{12}>2^{19}$. In particular
$\lfloor m/3^r\rfloor=0$. For $13\le a<160$ the program finds
an integer $0\le d\le\lfloor a/2\rfloor$ for which
$$
    c(d+1)\left(2^a-r-(r+1)\binom{F+d}d\right)
                             >2^a(r+2d+1),
$$
with $c=84$ below $36$ and $c=34$ thereafter. This suffices
for all $K$ in the range by (8) divided by $K$.

For $a\ge160$ use $d=\lfloor r/24\rfloor$. The same positive
coefficient bound evaluated at $z=1/16$ gives
$$
       \binom{F+d}d\le16^d(16/15)^F
               <2^{r/6+0.06r+0.1}\le 2^{0.82a}
$$
since $(16/15)^{10}<2$, $F\le3r/5+1$, and $r\le3.6a$.
The total subtracted in (8) is at most $8a\,2^{0.82a}\le2^a/8$.
The latter follows from $2^{0.18a}\ge64a$ at $160$ and the
increasing ratio thereafter. Finally
$(d+1)/(r+2d+1)>1/26$, and $7/(8\cdot26)>1/34$.
This proves both fractions.
