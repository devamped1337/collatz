---
name: theory/g0_cycles/L15391_cycle_denominators_from_short_sums/_proof
desc: |
  A product of differences restricts the numerator to positions
  near the cuts. A change of basis bounds an integral matrix.
  Its nonzero eigenvalues control all surviving factors at once.
tags: []
sources: []
created: 2026-12-27T09:20:15Z
updated: 2026-12-27T09:20:15Z
---

# theory/g0_cycles/L15391_cycle_denominators_from_short_sums/_proof

***

We prove [[theory/g0_cycles/L15391_cycle_denominators_from_short_sums/_index|L15391]].
Use the notation in the statement and binary logarithms. Write
$\alpha=\log 3$, $U=\max(2^S,3^p)$,
$\Delta=|2^S-3^p|$, $E_p=\log(U/\Delta)$ and $Y=\log Q$.
Define
$$
 B(v)=2^{c(v\bmod p)-\lfloor v/p'\rfloor},\qquad
 P(z)=\prod_{q\in D}(z^q-1),\qquad C(v)=(P(E)B)(v-\sigma),
$$
where $E$ shifts $v$ forward by one and $\sigma=0$ or $1$.
The shift by one is useful for constant pieces. Assume
$w<p$. We allow both signs of $2^S-3^p$.

## 1. Values at the cuts

The only possible nonzero terms $C(v)$ occur at
$$
 v\equiv\xi+\sigma-b\pmod p,\qquad
 \xi\text{ a cut},\quad 1\le b\le w.                         \tag{1}
$$
Indeed, otherwise $[v-\sigma,v-\sigma+w]$ stays in one piece of the repeated
partition. The floor in $B$ is constant there by the mandatory
cuts, and the factor for the period of that piece kills its
periodic extension. For $0\le v<p$ we have
$$
 2^{2g}C(v)\in\mathbb Z,\qquad |C(v)|\le 2^{H+k+1},
$$
since $-1\le v-\sigma\le v-\sigma+w<2p$ and the sum of absolute coefficients of $P$
is at most $2^k$.

Put $\lambda=(a-S')/p'$. Take integers $b_0,c_0$ with
$pb_0+ac_0=1$ and set
$$
             \tau=(2^g)^{b_0}(2^\lambda3)^{c_0}.
$$
In congruences modulo $\Delta$ we may invert two and three.
Since $ga=S+\lambda p$,
$(2^g)^a\equiv(2^\lambda3)^p$, so
$$
             \tau^p\equiv2^g,\qquad \tau^a\equiv2^\lambda3.
$$
The phase $u_i=-ia+p\lceil ia/p\rceil$ satisfies
$\lfloor u_i/p'\rfloor=g\lceil ia/p\rceil-\lceil ia/p'\rceil$.
Also $A_i=\lceil is\rceil+c(u_i)$, with $s=S/p$.
Consequently
$$
         B(u_i)\tau^{u_i}\equiv 2^{A_i}3^{-i}\pmod\Delta .
$$
The summand $B(v)\tau^v$ is periodic modulo $\Delta$, since
$B(v+p)=2^{-g}B(v)$. Thus shifting $B$ forward by one
multiplies its sum against $\tau^v$ by $\tau^{-1}$. Write
$N_0=\sum_{i<p}3^{p-1-i}2^{A_i}$ with $i$ starting at zero.
We obtain
$$
 \Sigma=\sum_{0\le v<p} C(v)\tau^v
       \equiv \tau^\sigma P(\tau^{-1})3^{1-p}N_0\pmod\Delta.             \tag{2}
$$
By the closing formula in the
[[theory/g0_cycles/L15389_periodic_pieces_of_cycle_depths/_proof|proof of L15389, Section 1]],
$Q=\Delta/\gcd(\Delta,N_0)$. Below, gcd with a rational
number in $\mathbb Z[1/6]$ means gcd after clearing powers
of two and three. For the additive order $Q_*$ of $\Sigma$
modulo $\Delta$, equation (2) gives
$$
 Q_*=\frac{\Delta}{\gcd(\Delta,\Sigma)}
     =\frac{Q}{\gcd(Q,P(\tau^{-1}))},\qquad
       0\le Y-\log Q_*\le gw.                                \tag{3}
$$
Indeed each $\gcd(Q,\tau^{-q}-1)$ divides $2^{gq}-1$ by
raising to the $p$th power. Their product is a multiple of
$\gcd(Q,P(\tau^{-1}))$, as is seen one prime at a time.

## 2. A matrix with small entries

For $0\le v<p$ put
$$
 j(v)=a^{-1}v\bmod p,\qquad
 \nu(v)=g\lfloor j(v)a/p\rfloor-\lambda j(v)
       =sj(v)-v/p' .
$$
Take least nonnegative residues. Then
$\tau^v\equiv3^{j(v)}2^{-\nu(v)}\bmod\Delta$.
Suppose for some integer $N\ge1$ and some real $A\ge2$
that at every $v$ with $C(v)\ne0$ we can choose
$r_v\in\{0,\ldots,N\}$ such that
$$
          |j(v)-r_v p/N|\le L,\qquad L=2p/(AN).              \tag{4}
$$
Work in the rational algebra
$\mathcal A=\mathbb Q[x]/(3^p x^N-2^S)$. Set
$$
 a_i^*=\lfloor ip/N\rfloor,\qquad b_i^*=\lfloor iS/N\rfloor,
 \qquad e_i=3^{a_i^*}2^{-b_i^*}x^i .
$$
We have $e_{i+N}=e_i$. In the basis $e_0,\ldots,e_{N-1}$,
$$
 e_i e_j=3^{a_i^*+a_j^*-a_{i+j}^*}
         2^{b_{i+j}^*-b_i^*-b_j^*}e_{i+j}.
$$
Each multiplier is $1,2,1/3$ or $2/3$. Thus multiplication
by one basis vector is a weighted cyclic permutation.

In this algebra take the element
$$
 Z=6^{\lceil2L\rceil+3g+4}
      \sum_{\substack{0\le v<p\\C(v)\ne0}}
         C(v)3^{j(v)}2^{-\nu(v)} x^{r_v}.                     \tag{5}
$$
We can evaluate at one modulo $\Delta$ since the polynomial
$3^p x^N-2^S$ vanishes there and its leading coefficient
is a unit. The value has order $Q_*$ by (2) and (3).
Here and below all representatives used for evaluation have
coefficients in $\mathbb Z[1/6]$.

To express a summand in the basis, replace $x^{r_v}$ by
$3^{-a_{r_v}^*}2^{b_{r_v}^*}e_{r_v}$. At $r_v=N$ use
$a_N^*=p,b_N^*=S$, although $e_N=e_0$. The two remaining
exponents have bounds
$$
 |j(v)-a_{r_v}^*|\le L+1,\qquad
 |b_{r_v}^*-\nu(v)|\le 2L+g+1,
$$
by (4) and $1<s<2$. Thus the factor in front of the sum
clears the denominators of $C$, of both powers and of
the multiplication constants. The matrix for multiplication
by $Z$ has integer entries.

Write
$$
 B_* = 10 L+12R+19+\log\min(p,mw).
$$
Its largest absolute row sum is at most $2^{B_*}$. Indeed
each term contributes at most once in any row. There are at
most $\min(p,mw)$ terms by (1). The logarithm of the size
of each contribution is at most
$$
 (2L+3g+5)\log 6 +H+k+1+\alpha(L+1)+2L+g+1+1
 \le 10L+12R+19.
$$
Here $g\le m\le R$, $k\le R$ and $H+1\le R$. The last
inequality follows because the depths in time order fall by
at most one in each step, and the pieces have at most $R$
distinct values altogether. Applying the row bound at a largest
coordinate of an eigenvector bounds every eigenvalue in
absolute value by $2^{B_*}$.

## 3. The nonzero eigenvalues

Let $t$ be the rational rank. Factor
$$
                  3^p x^N-2^S=F_0(x)F_1(x)
$$
over the integers with both factors primitive and of positive
leading coefficient. Put in $F_0$ precisely the irreducible
factors on which $Z$ vanishes. A product over no factors
is one. The roots are simple, so the rational algebra is
a product of fields. Multiplication by $Z$ is zero on
the factors of $F_0$ and invertible on the others. Thus
$\deg F_1=t$.

For either factor of degree $e$, the absolute value of the ratio
of constant to leading coefficient is
$(2^S3^{-p})^{e/N}$, by the modulus of the roots.
Raising to the $N$th power and comparing valuations gives
$N\mid Se$ and $N\mid pe$. In particular $N\mid gt$.
The constant term divides $2^S$ and the leading coefficient
divides $3^p$, so their absolute values are exactly $2^{Se/N}$
and $3^{pe/N}$. The value at one is bounded by
$3^{pe/N}(1+(2^S3^{-p})^{1/N})^e\le 2^e U^{e/N}$.
Since $|F_0(1)F_1(1)|=\Delta$, this yields
$$
 \frac{t}{N}\log U-(N-t)-E_p
       \le\log|F_1(1)|\le\frac{t}{N}\log U+t.                 \tag{6}
$$

Take a polynomial representative of $Z$.
Polynomial division by either factor is possible over
$\mathbb Z[1/6]$ by its leading coefficient.
In particular $F_0\mid Z$, so $Q_*\mid |F_1(1)|$.
For the other direction use the characteristic polynomial of
the integral matrix. It is $y^{N-t}D_1(y)$, where $D_1$ is
monic integral of degree $t$ and
$$
                    0<|D_1(0)|\le 2^{tB_*}.
$$
This follows by multiplying the nonzero eigenvalues, including
multiplicity. Cayley-Hamilton on the $F_1$ factors gives
$F_1\mid D_1(Z)$ over $\mathbb Z[1/6]$. Hence
$$
 \gcd(|F_1(1)|,Z(1))\mid D_1(0),\qquad
 \frac{|F_1(1)|}{\gcd(|F_1(1)|,Z(1))}\ \mid\ Q_* .
$$
The second divisibility follows by reducing from modulus
$\Delta$ to its divisor $|F_1(1)|$. We never need $F_0(1)$
and $F_1(1)$ to be coprime.

Combining this with (3) and (6) proves the finite inequalities
$$
 -tB_*-(N-t)-E_p\le
       Y-\frac{t}{N}\log U\le t+gw.                            \tag{7}
$$
If $Y>gw$, then $Q_*>1$ and $t>0$. Neither the choice of the
matrix nor its rank calculation uses $Q$.

## 4. A small number of arbitrary cuts

Suppose $mWR=o(p)$ and $b=m-g+1=o(\log p)$. We first
check the hypotheses of (7). We have $W\ge mw$ and
$W\ge R\max D\ge R^2/m$, so $R=o(p^{1/3})$ and $w<p$
eventually. By
[[theory/g0_cycles/L15389_periodic_pieces_of_cycle_depths/_proof|L15389, Section 5, (8) and the separation estimate]],
$$
 Y\gg p/(mw),\qquad E_p=O(p^{13/80}).
$$
As $mgw^2\le mWR=o(p)$, we have $Y>gw$ for large $p$.

Use $\sigma=0$. For every integer $A\ge2$ we can take
$$
                g\mid N,\qquad 1\le N\le gw A^b.               \tag{8}
$$
Indeed, $j$ is additive modulo $p$ and $g j(\xi)/p$ is
integral at every mandatory cut. Partition each coordinate
of the vector $g j(\xi)/p$ for the $m-g$ other cuts into
$A$ intervals modulo one, and add the coordinate $g j(1)/p$
partitioned into $w A$ intervals. Among the first $w A^b+1$
nonnegative multiples two are in the same box. Multiply
the positive difference of their indices by $g$ to get $N$.
At $v=\xi-h\bmod p$, with $1\le h\le w$, we have
$\|N j(v)/p\|_{\mathbb R/\mathbb Z}\le 1/A+h/(w A)$.
This proves (4) by rounding to the nearest integer.

Take $A=\lfloor p^{1/(8b)}\rfloor$, which tends to infinity.
As $g^2 w^2\le mWR$, equation (8) gives
$N\le gw p^{1/8}=o(p^{5/8})$. Thus
$$
 \begin{aligned}
 N B_* &\le 20p/A+N(12R+19+\log p)=o(p),\\
 g(N+E_p+gw)&=o(p),
 \end{aligned}
$$
using $g\le R=o(p^{1/3})$. Since $N\mid gt$ and $t>0$,
write $t/N=h/g$ with $1\le h\le g$. Dividing (7) by
$(t/N)\log U$ now gives
$$
                    Y=(1+o(1))\frac hg\log U .                \tag{9}
$$
The error here is relative. It is also $o(p/g)$ in absolute
value if $b\log(2g)=o(\log p)$. Indeed
$g=p^{o(1)}$ and $g/A\to0$ under that extra condition, so
$gN B_*=o(p)$ as well.

## 5. Constant pieces

Take $g=1$ and use the maximal constant pieces. Now
$m=R=W$, $w=1$, and $k=1$. Use $\sigma=1$. The support
in (1) is contained in the cuts themselves. Every cut occurs,
since the depth at zero is zero and $B(-1)\ge 2$.
The cut at zero already has $j(0)=0$, leaving just $m-1$
coordinates to approximate. With $A$ equal divisions for
each of these, we get $N\le A^{m-1}$ and distance at most
$1/A$ to the nearest integer after multiplication by $N$.
Thus we can use (4) with parameter $2A$ and $L=p/(AN)$.

Here $P(z)=z-1$ and $\gcd(Q,\tau-1)=1$ by $\tau^p\equiv2$,
so $Q_*=Q$. For $m=1$ the only term in (2) with the
shift is $-1$, hence $Q=\Delta$. For $m\ge2$ and $Q>1$
we have $t=N$. Inserting this in (7) cancels $E_p$ and gives
$$
       \log(\Delta/Q)
        \le 10p/A+A^{m-1}(12m+19+\log m).                    \tag{10}
$$
If $p\ge2^m m$ take $A=\lfloor(p/m)^{1/m}\rfloor$. This is
at least half the unrounded value. The right side of (10) is
at most
$$
 (20+12+19/m+(\log m)/m)m^{1/m}p^{1-1/m}
 \le64p^{1-1/m},
$$
since $m^{1/m}\le3/2$ for integers $m\ge2$ by induction.
For $p<2^m m$ the bound follows from $\log\Delta<2p$.
At $m=o(\log p)$ we have $Q>1$ for all large $p$ by
Section 4, and $p^{1-1/m}=o(p)$. This argument does not
use an external irrationality measure.

### An explicit bound including integer laps

The only remaining case for the numerical bound is $Q=1$,
$m\ge2$. In fact $m=2$ is impossible. Put $r=S-p$. At
a residue $v\ge r$ the next residue is $v-r$ and the base
increment of $\lceil is\rceil$ is one. Positivity of the gap
implies $c(v-r)\ge c(v)$. If a single internal cut at $h$
separates the initial zeros from constant positive depth,
take $v=\max(h,r)$ to get a contradiction.

Use [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]]
only for this finite extension. It gives
$|S-p\alpha|>1/(360p^{13.3})$. Since $1-2^{-x}\ge
\min(x,1)/2$ for $x\ge0$, we have $E_p\le10+14\log p$.
At $Q=1$ the bound on $M$ in
[[theory/g0_cycles/L15389_periodic_pieces_of_cycle_depths/_proof|L15389, Section 5]]
gives $\log M\le\log p+m+E_p$. Thus part (a) there yields
$$
 p\le4m^2(\lceil\log M\rceil+H+6)
   \le4m^2(16+2m+15\log p).
$$
For $m\ge3$ this implies $p<32^m$. Indeed at $p=32^m$
the right side is $4m^2(16+77m)$, smaller than $32^m$
at $m=3$ and growing by a factor at most $(4/3)^3$ per
increment. For larger $p$ the ratio of the right side to $p$
decreases. Now $\log\Delta<2p\le64p^{1-1/m}$.

To compare with
[[theory/g0_cycles/L15356_gcd_at_fixed_residue_support/_proof|L15356, Section 1]],
rotate the list to the minimum as above. Its old exponents
$E-iS+pA_i$ become the same set in a new order, since the
minimum is subtracted in both constructions. Thus in
$\mathbb Z[z]/(z^p-2)$ its folded sum has coefficient
$2^{c(v)}$ at $v$. Multiplication by $z-1$ gives
$B(v-1)-B(v)$, including the coefficient at zero because
$B(-1)=2B(p-1)$. The support size there is precisely $m$.
The closing denominator is invariant under rotation.

## 6. Cuts near a grid

Use $\sigma=0$. Suppose every cut is within circular
distance $D_0$ of $jp/d$ for some integer $j$, with
$d\ge1$ an integer. Set $V=d(w+D_0+1)$.
Thus $d v$ modulo $p$ has a representative of absolute
value at most $V$ at every position in (1).

Take any integer $A\ge2$. Partition the unit interval into
$J=\lceil A V\rceil$ equal parts and use the first $J+1$
nonnegative multiples of $j(1)/p$ modulo one. This gives
$1\le n\le J$ with
$\|n j(1)/p\|_{\mathbb R/\mathbb Z}\le1/J$. Set $N=d n$.
By additivity of $j$ we have
$$
 \|N j(v)/p\|_{\mathbb R/\mathbb Z}
 =\|n j(1) d v/p\|_{\mathbb R/\mathbb Z}\le V/J\le 1/A.
$$
This gives (4).

When $R,d,D_0+1$ are bounded by a fixed power of $\log p$,
we have $mWR=o(p)$, so the nonvanishing argument of Section 4
applies regardless of the number of cuts. Take
$A=\lceil\sqrt p\rceil$. Now
$$
 t B_*\le N B_*\ll \sqrt p\,(\log p)^{O(1)}.
$$
The other error terms in (7) also satisfy this bound.
Since $N\mid gt$, this proves the grid assertion.
The examples in
[[theory/g0_cycles/L15389_periodic_pieces_of_cycle_depths/_proof|L15389, Section 6]]
use cuts rounded from a grid with $d=8K$ in the notation
there, and have $g=1$. Thus $\log(\Delta/Q)$ is at most
$\sqrt p\,(\log p)^{O(1)}$ for both roundings of $p\alpha$.
