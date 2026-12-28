---
name: theory/g2_divergence/L16061_translated_tschakaloff_values/_proof
desc: |
  Duplicate homogeneous columns at the upper end of a mixed
  determinant. An exposed minimum gives the exact order.
  Filtering and divisibility at roots of unity reduce the
  degree available for a nonzero integer evaluation.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g2_divergence/L16061_translated_tschakaloff_values/_proof

***

Use [the card's notation](_index.md). The proof uses elementary
polynomial operations and the product bound for a nonzero integer.
All estimates are for fixed $p,q,z,L$ and fixed real parameters
$a,b$ chosen below. Since
$T_Q(Qt)=1+tT_Q(t)$, we can suppose $|z|\ne1$ in ordinary
absolute value. Otherwise replace $z$ by $q^Lz$. This is an
invertible rational affine change on the list of values since
$|q|\ne1$. Clearing its fixed denominators costs a bounded
amount in logarithmic height and valuation. All final exponents
have strict slack.

## 1. Combining the phases

For $s=Lw+r$ with $0\le r<L$, including negative $s$, set
$$
 p_s=Lw(w+1)/2+r(w+1),\qquad C_s=z^w c_r
$$
for rational coefficients $c_r$, not all zero. Direct subtraction gives
$$
 p_s-p_{s-1}=\lceil s/L\rceil,\qquad p_s-p_{s-L}=s,\qquad
 p_{s+Lj}=p_s+p_{Lj}+sj.
$$
Thus $p_s$ is convex with $p_{-1}=0$ and
$p_s=s^2/(2L)+O(|s|+1)$. Put
$$
 \xi=\sum_{s\ge0} C_s q^{-p_s}=\sum_{r<L}c_r q^{-r}Y_r.
$$
Use indeterminates $U,X$ and the two sequences
$$
 w_{-1}=X,\qquad w_s=U^{\lceil s/L\rceil}w_{s-1}-C_s,\qquad
 h_s=U^{p_s}.
$$
The recursion in either direction from $-1$ uses only nonnegative
powers of $U$. Each $w_s$ is a polynomial of $U$-degree at most
$p_s$, affine in $X$ with coefficient $h_s$. For $|s|=O(n)$
the coefficients are linear in $X,c_0,\ldots,c_{L-1}$. Before
these variables are specialized their rational multipliers have
common denominator dividing $D^{O(n)}$ for fixed $D$ and total
absolute sum $\exp(O(n))$, by iteration.

Choose
$$
 a>-1,\qquad 0\le b<1,\qquad u=1-b,\qquad 0<c=1+a+b<2,
 \qquad u+a/L>1/L\ \text{if }b>0 .
$$
For each large positive integer $n$ take $B=\lfloor bn\rfloor$,
$N=n+B$. With $A=an+O(1)$ specified next, form the determinant
$D_n(U,X)$ on rows $0\le i<N$ with columns
$$
 \begin{array}{ll}
 w_{A+i+Lj} & 0\le j<n,\\
 h_{A+i+Lj} & n-B\le j<n .
 \end{array}
$$
The last $B$ indices occur in both groups. Hence the $X$-degree
is at most $n-B$.

## 2. Exact order and stability

Write $v=v_p$ with $v(0)=+\infty$, and $f(s)=Mp_s+v(C_s)$.
Choose a positive irrational $\nu$. The minimum over integer $s$
of $f(s)-\nu s$ is attained and unique, say at $\theta_0$,
by quadratic growth and integrality of the finite values of $f$.
For $d=\lfloor(1+a)n/L\rfloor$ set
$$
 \theta=\theta_0+Ld,\qquad A=\theta-n,\qquad \sigma=\nu+Md.
$$
Translation by $Ld$ adds $M(ds+p_{Ld})+d v(z)$ to $f(s)$.
Consequently
$$
 f(s)\ge f(\theta)+\sigma(s-\theta)
 \quad\text{with equality only at }\theta.                 \tag{1}
$$
For now take the coefficients fixed. The estimates are uniform
also when all $v(c_r)$ have a fixed lower bound and their minimum
has a fixed upper bound. Indeed comparison at a minimizing
residue for $v(c_r)$ bounds both $|\theta_0|$ and $|f(\theta_0)|$.
In particular, writing $P(x)=x^2/(2L)$,
$$
 f(\theta)=M P(1+a)n^2+O(n),\qquad
 \sigma=M(1+a)n/L+O(1).
$$

On evaluation at $(q,\xi)$ each ordinary entry becomes
$$
 w_{A+i+Lj}(q,\xi)=
 \sum_{r\ge1} C_{A+i+r} q^{p_{A+i}-p_{A+i+r}}z^j q^{-jr}.    \tag{2}
$$
This is the tail formula for the recurrence, valid at $-1$
and hence for every index in either direction. Expand in the
last $B$ columns. On the remaining rows $I$, apply Cauchy–Binet
to (2) using its factorization through the levels $r$. One can
truncate first, since orders grow quadratically in $r$ for
fixed $n$. Each product assigns $n$ distinct positive levels
to rows $i\in I$ as $r_i$ and, separately, the same levels to
ordinary columns as $\pi(j)$. Write $i_j$ for the row of the
appended column with index $j$. Its total product order is
$$
\begin{aligned}
 &-M\sum_{i<N}p_{A+i}
 +\sum_{i\in I} f(A+i+r_i)
 +v(z)\sum_{j<n} j + M\sum_{j<n}j\pi(j)\\
 &\hspace{28mm}{}-M\sum_{n-B\le j<n}\big(p_{Lj}+(A+i_j)j\big).
                                                               \tag{3}
\end{aligned}
$$
The sum of the arguments of $f$ is at least
$nA+n(n-1)/2+n(n+1)/2=n\theta$. By (1) their cost is at
least $nf(\theta)$, attained only on the first $n$ rows
with $r_i=n-i$. Reverse pairing $\pi(j)=n-j$ minimizes the
ordinary column cost since the ordered levels are at least
$1,\ldots,n$. The appended indices maximize their subtracted
sum on the last $B$ rows in increasing order. These choices
are simultaneous and unique, and $C_\theta\ne0$. The least
product cannot cancel.

With $I(t,k,y)=\int_0^y P(t+kx)\,dx$, summing at this minimum gives
$$
\begin{aligned}
 v(D_n(q,\xi)) &= MR n^3+O(n^2),\\
 R &= P(1+a)-I(a,1,1)+1/6-I(a+1+Lu,L+1,b).
                                                               \tag{4}
\end{aligned}
$$
Here the ordinary rows contribute the first three terms,
including $\int_0^1 x(1-x)\,dx$ from their column pairing.

For the coefficient of $Y^h$ in $D_n(q,\xi+Y)$ with $h>0$,
replace $h$ ordinary columns by homogeneous ones. All replacements
have indices $j<n-B$ in a nonzero term. The same expansion has
$n-h$ tail rows and levels. We bound the loss relative to (3).

* Their $f$ arguments sum to at least $(n-h)(\theta-h)$, so
  (1) loses at most $h f(\theta)+\sigma h(n-h)$. The missing
  powers of $z$ cost $O(hn)$.
* The increasing pairing on the last $B+h$ rows maximizes the
  subtracted homogeneous sum. The original $B$ columns retain
  their bound, while each new one has row at most $n-1$.
  Thus $p_{Lj}+(A+i_j)j\le (Lu^2/2+(1+a)u)n^2+O(n)$ there.
* For the tail columns retain the smallest $n-h$ levels and
  pair in reverse order. Deleting an index $t$ loses its old
  contribution $t(n-t)$ and lowers the level of each retained
  smaller index by one. Charging $t(n-t)+\sum_{j<t}j$ for each
  deletion bounds all losses from above by
  $h(u-u^2/2)n^2+O(hn)$.

Consequently the coefficient has order at least
$v(D_n(q,\xi))-h(MK n^2+O(n))$, with
$$
 K=P(1+a)+(1+a)/L+Lu^2/2+(1+a)u+u-u^2/2.                       \tag{5}
$$
The constants here are independent of $h$. For any fixed
$\varepsilon>0$ and sufficiently large $n$, (4) holds with
the very same exact order at $X$ whenever
$v(X-\xi)>(K+\varepsilon)Mn^2$.

## 3. Upper degree by removing paired homogeneous terms

In formal Laurent series at infinity use
$\xi(U)=\sum_{s\ge0}C_s U^{-p_s}$. For $j\ge n-B$ subtract
$(X-\xi(U))$ times the appended column from its ordinary
partner. The partner becomes (2) with $U$ in place of $q$.
Expand along the $B$ resulting tail columns. Cauchy–Binet
again requires $B$ distinct positive levels in each minor.
Their cost in *negative* degree is the sum of
$p_{A+i+r}-p_{A+i}$ on the rows and $jr$ on the columns.

The first difference is nondecreasing in $i$ by convexity, so
we can take rows $0,\ldots,B-1$ to bound that cost from below.
Lowering a level by one decreases the column cost by at least
$n-B$ and changes the row cost by at most $-an/L+O(1)$ upwards.
Thus the minimum uses levels $1,\ldots,B$, by decreasing them
in increasing order into those positions. Pair $r=B-i$ on
rows to minimize by convexity and $r=n-j$ on columns by
rearrangement. This bounds the cost below by $T n^3+O(n^2)$
where
$$
 T=bP(a+b)-I(a,1,b)+b^2/2-b^3/3 .
$$
For $B=0$ the cost is zero. Formal truncation is valid since
each term in (2) tends to arbitrarily negative degree with $r$.

The other $n$ columns have one index $j$ each from $0$ to $n-1$.
Increasing pairing maximizes the sum of their degree bounds
$p_{A+i+Lj}$ by the cross term $ij$. The row for $j$ lies
between $j$ and $j+B$, so convexity allows the larger endpoint.
For $x=j/n$ the larger square is the left one up to
$t=\max(0,-(a+b/2)/(L+1))$ and the right one afterwards.
This gives
$$
\begin{aligned}
 \deg_U D_n &\le E n^3+O(n^2),\\
 E &= I(a,L+1,t)+I(a+b,L+1,1)-I(a+b,L+1,t)-T .               \tag{6}
\end{aligned}
$$

## 4. Order at zero

Let $S$ shift $s$ by $-L$ and define
$$
 F_t=\prod_{r=0}^{L-1}(1-zU^{Lt+r}S),\qquad
 W_{l,s}=(F_0\cdots F_{l-1}w)_s,\qquad H_0=L(L+1)/2 .
$$
In the $L$-step recursion
$$
 w_s=U^s w_{s-L}-\sum_{r=0}^{L-1} C_{s-r} U^{p_s-p_{s-r}},
$$
the summand at $r$ is multiplied by $zU^r$ under $s\mapsto s+L$.
Hence $F_0$ kills the sum. Commuting the other factors and
$F_0$ through multiplication by $U^s$ gives
$$
 W_{l,s}=U^s(F_{-1}W_{l-1})_{s-L},\qquad
 \operatorname{ord}_U W_{l,s}\ge ls-H_0 l^2.                   \tag{7}
$$
For the inequality, start with polynomial entries. The coefficient
of $S^j$ in $F_{-1}$ has order at least $j(j-1)/2-Lj$.
Inserting the preceding bound at $s-L-Lj$ gives the smallest
lower bound at $j=L$, with total loss
$H_0+L(L+1)(l-1)+H_0(l-1)^2=H_0 l^2$.

Filter the ordinary columns in descending order of $j$ to levels
$$
 l_j=\left\lfloor\min\left(\frac jL,
              \frac{cn+(L-1)j}{L(L+1)}\right)\right\rfloor.
$$
The operation has diagonal one and uses only the original earlier
columns since $Ll_j\le j$. The lower bound in (7) has slope
$l_j\le n/L$ in the row. The appended orders $p_{A+i+Lj}$
have increments at least $(u+a/L)n+O(1)>n/L$ when present.
Exchanging rows therefore puts the appended columns first
in a minimizing assignment. Within each group pair in reverse
order by convexity or the nondecreasing $l_j$.

Let $Q_n$ be the sum of those bounds in that assignment, or zero
if the sum is negative. Then $U^{Q_n}$ divides $D_n$ and
$$
\begin{aligned}
 Q_n &= Q n^3+O(n^2),\\
 Q &= I(a+L,1-L,b)
 {}+ \frac{c^2+c(L-1)+(L-1)^2/3-c^3/6}{2L(L+1)}.              \tag{8}
\end{aligned}
$$
Indeed, on the ordinary group the integrand is
$w(c+(L-1)x)-H_0 w^2$ with
$w=\min(x/L,(c+(L-1)x)/(2H_0))$. Relative to the free maximum
one subtracts $(c-2x)^2/(4H_0)$ up to $x=c/2$.
The appended integral pairs $i$ with $j=n-1-i$.

## 5. Factors at roots of unity

At a primitive $m$-th root $\omega$ put $U=\omega\exp(t)$
and work over $\mathbb Q(\omega,X)$ in formal series in $t$.
The recurrence has a particular solution
$$
 w_s^*=z^{\lfloor s/L\rfloor}\sum_{j\ge0}t^j P_j(s)
$$
with $P_j$ polynomial of degree at most $j$ on each residue
class modulo $Lm$. Indeed after division by the power of $z$
the order-zero operator is $g_s\mapsto g_s-\beta_s g_{s-1}$
with
$\beta_s=\omega^{\lceil s/L\rceil} z^{-\mathbf 1_{L\mid s}}$.
It preserves the finite-dimensional space of these sequences.
The product of the multipliers around a period has modulus
$|z|^{-m}\ne1$. A kernel sequence would grow by that factor
or its reciprocal along each nonzero class in one direction,
impossible for polynomials. Thus the operator is invertible.
At order $j$ the earlier terms have degree at most $j$ on
each class since the coefficient of $t^r$ in
$\exp(t\lceil s/L\rceil)$ has degree $r$. This proves the
assertion inductively on all integer indices. The complementary
solution is $w_s-w_s^*=A(t,X)h_s$ for one scalar series by
the first-order recurrence.

Expand the ordinary columns using this decomposition. At every
duplicated index the ordinary column must supply the particular
part. For a residue $r$ modulo $m$ let $b_r$ count duplicated
indices and $u_r$ count the remaining indices. If $v_r$ of those
remaining choose particular columns, the homogeneous and particular
counts in the residue are respectively
$$
 H_r=b_r+u_r-v_r,\qquad P_r'=b_r+v_r,\qquad d=\sum_r P_r'.
$$
In a Laplace expansion by type of column the combined order
is at least
$$
 \sum_r\left(\binom{H_r}{2}+\binom{P_r'}{2}\right)
       +\sum_{j=0}^{d-1}\left\lfloor\frac{j}{Lm}\right\rfloor . \tag{9}
$$

For the homogeneous minor, remove scalars, row factors
$U^{p_{A+i}}$, and column factors $U^{p_{Lj}+Aj}$.
What remains has entries $\omega^{ij}\exp(tij)$. For
$j$ in a fixed residue the coefficient of $t^k$ is one
row vector times a column scalar. A nonzero minor therefore
pays at least $0+\cdots+(H_r-1)$ in that residue.
For the particular minor remove the row and column factors of
$z$. At order $k$ and fixed $i\bmod Lm$, $j\bmod m$ the
coefficient is a polynomial in $i,j$ of total degree at most
$k$. Expand in row patterns $i^a$ on single classes modulo
$Lm$ and column patterns $j^b$ on single classes modulo $m$.
The coefficient connecting these patterns has order at least
$a+b$. By Cauchy–Binet on both sides, a nonzero term needs
distinct row patterns and distinct column patterns. The former
cost the last sum in (9), and the latter cost
$\sum_r\binom{P_r'}2$. All expansions may be truncated modulo
an arbitrary power of $t$.

The binomial cost in a residue equals
$$
 b_r(b_r-1)+b_ru_r+\binom{u_r}{2}-v_r(u_r-v_r).
$$
Use as baseline its minimum
$b_r(b_r-1)+b_ru_r+\lfloor(u_r-1)^2/4\rfloor$.
There are two choices for the extra order above the sum of these
baselines. Write $x_+=\max(0,x)$.

**First choice.** Use $d\ge B$ in the row cost, giving
$\sum_{j\ge1}(B-Lmj)_+$.

**Second choice.** For each integer $l\ge0$ the row cost
$\sum_{j\ge1}(d-Lmj)_+$ is at least $ld-Lml(l+1)/2$.
Including $lv_r$ from $ld$ with the excess in residue $r$
pays at least
$$
 \left\lfloor u_r^2/4\right\rfloor-
 \left\lfloor (u_r-l)^2/4\right\rfloor
 \ \ge\ lu_r/2-l(l+1)/2.
$$
For $l=0$ both sides vanish. For $l>0$ use the loss at
most $1/4$ on rounding the first square. Maximizing over
$l$ gives extra order at least
$\sum_{j\ge1}((n+B)/2-(L+1)mj)_+$.
One may round that whole sum down.

Let $G_n$ be the product of the cyclotomic polynomials $\Phi_m$
to these baseline plus extra powers, using the same choice for
all $m$. They vanish as exponents for $m>n$. Since $t$ is a
local parameter at every primitive root, $G_n$ divides $D_n$
over $\mathbb Q[U,X]$. Its degree is $C n^3+O(n^2)$ where
$$
 C=\frac{b^3}{3}+\frac{bu}{2}+\frac{u^3}{24}
   +\begin{cases}
       b^3/(6L^2)&\text{first choice},\\
       ((1+b)/2)^3/(6(L+1)^2)&\text{second choice}.
     \end{cases}                                               \tag{10}
$$
For the first two costs sum $\varphi(m)$ over divisors of
the distance between indices. This gives the distance itself,
by counting roots of unity by exact order. Sum over ordered
distinct pairs in the final $B$ indices, then over one index
in each group, whose mean distance is $n/2$. For the third,
$\lfloor(h-1)^2/4\rfloor=\sum_{j\ge1}(h-2j)_+$ for
integer $h\ge0$. Summing over the residues of $n-B$ consecutive
indices gives $\sum_{j\ge1}(n-B-2mj)_+$ by counting pairs
at distance $2mj$. This and both extra costs follow from
$$
 \sum_{m,j\ge1}\varphi(m)(y-kmj)_+
 =\sum_{d\ge1}d(y-kd)_+=y^3/(6k^2)+O_k(y^2+1).
$$
Rounding costs at most $\sum_{m\le n}\varphi(m)=O(n^2)$.

## 6. Comparison with an integer

The quotient $D_n/(U^{Q_n}G_n)$ has degree $d_n$ in $U$
bounded by
$$
 d_n\le D n^3+O(n^2),\qquad D=E-Q-C\ge0
$$
since the original determinant is nonzero by (3).
At any $X$ in the stability range of Section 2, its order
on evaluation is $M(R+Q+C)n^3+O(n^2)$, using monicity
and integrality for $G_n(q)$. Consider two specializations.

* For general forms use $X=\eta_*$ and $c_r=q^r\eta_r$
  for integers $\eta_*,\eta_r$ of maximum magnitude $H$.
  Thus $X-\xi=\eta_*-\sum_r\eta_r Y_r$. Set $\rho=1$.
* For a fixed combination $\beta+\sum_r\beta_rY_r$ take
  $c_r=q^r\beta_r$, $X=s/t-\beta$ for integers $s,t$ with
  $t\ne0$ and $H=\max(|s|,|t|)$. Multiply the quotient by
  $t^{n-B}$ and set $\rho=u$. The order can only increase.

In either case the resulting polynomial has a common coefficient
denominator $D'_n$ with $\log D'_n=O(n^2)$ and coefficient
absolute sum at most $H^{\rho n+O(1)}\exp(o(n^3))$. Before
division this follows by the entry bounds, the $N!$ products,
and, for the second case, the $X$-degree bound $n-B$.
Monic division preserves the denominator. For the size bound
remove the monomial first and multiply at zero by $1/G_n$
through degree $O(n^3)$. The exponents used for $\Phi_m$ are
$O(n^2/m)$ for $m\le n$ by their sums in Section 5. Each
cyclotomic polynomial is, up to sign, a product of at most
$2\sqrt n$ binomials $1-U^d$ or their reciprocals by Möbius
inversion. The truncated series for each such factor has
absolute sum $O(n^3+1)$. The extra logarithmic cost is
$O(n^{5/2}\log^2 n)=o(n^3)$.

Write $q=A_0/B_0$ in lowest terms with $B_0>0$. Evaluate and
multiply by $D'_n B_0^{d_n}$ to obtain a nonzero integer.
Its order times $\log p$ is at most its ordinary log magnitude.
Since $v(B_0)=M$, this gives
$$
 M(R+Q+C)n^3+M d_n
 \le \lambda M d_n +(\rho n+O(1))\log_p H+o(n^3).
$$
Here $d_n$ can be taken before specializing $X$, even if the
degree drops. Since $\lambda\ge1$, we obtain
$$
 M\Delta n^3\le(\rho n+O(1))\log_p H+o(n^3),\qquad
 \Delta=R+E-\lambda D.                                       \tag{11}
$$

Suppose $\Delta>0$. A rational relation with some nonzero
series coefficient would give $X=\xi$ in the first case for
fixed $H$ and all $n$, contradicting (11). To bound orders,
first use primitive integer vectors with order $V$ of the form
tending to infinity. In the first case $\min_r v(\eta_r)$
stays bounded above. Otherwise $\eta_*$ is a unit and all
other summands have positive order. Thus Section 2 applies
uniformly. In the second case $v(t)$ stays bounded by the same
argument for the fixed value, and $v(X-\xi)=V-O(1)$.
Pure constant forms present no difficulty.

For fixed $\varepsilon>0$ take
$n=\lfloor\sqrt{V/((K+2\varepsilon)M)}\rfloor$. Eventually
the stability condition holds. Substitution in (11), then
letting $\varepsilon$ decrease to zero, bounds the upper limit
of $V/\log_p H$ by $\rho K/\Delta$. Nonprimitive scaling by an
integer $m$ adds at most $\log_p|m|$ to the order and exactly
that to $\log_p H$. Thus every strict upper bound greater than
one applies to all sufficiently large vectors, including
those with bounded primitive part.

## 7. Parameters

For (i) put $x=\sqrt L$, $a=0$, $b=1-1/x$. If $L=1$ there
are no appended columns. Otherwise $u>1/L$. Take the first
choice in (10). Substituting
$I(t,k,y)=y(t^2+tky+k^2 y^2/3)/(2L)$ in (4), (6), (8), and
(10) gives at $\lambda=1+16/(8x+11)$
$$
 \Delta=
 \frac{119x^6+264x^5-301x^4+572x^3-474x^2+292x-108}
      {24x^7(8x+11)(x^2+1)}.
$$
For $x\ge\sqrt2$ each successive pair after $119x^6$ is positive,
so $\Delta>119/(24x(8x+11)(x^2+1))$. Also
$K=1/2+2/x+1/x^2<3$. Hence $K/\Delta<10(L+1)^2$ by
$614x^2-792x+1190>0$. At $x=1$ one has $K=7/2$ and
$\Delta>1/3$. In all cases $u=1/x$ gives the stated fixed
combination bound.

For (ii) take the second choice in (10) and the parameters below.
The last two rows give strict bounds on $K/\Delta$ at $8/5$
and on $uK/\Delta$ at $4701/2966$ respectively.
$$
\begin{array}{c|rrrrrr}
 L&2&3&4&5&6&7\\ \hline
 100a&6&-4&-17&-27&-37&-45\\
 100b&31&42&48&53&56&59\\
 J&15&27&47&86&201&4761\\
 F&10&15&23&36&67&241
\end{array}
$$
For an exact check, $D>0$ and the respective values of
$\Delta$ at $8/5$ are
$$
 \frac{90101527}{540000000},\quad
 \frac{878123}{12000000},\quad
 \frac{6728603}{187500000},\quad
 \frac{12204853}{720000000},\quad
 \frac{7367933}{1102500000},\quad
 \frac{3500723}{13440000000}.
$$
Substitution in (5) gives $K<J\Delta$ and
$uK<F(\Delta+(8/5-4701/2966)D)$ at these values.
All rows have $u+a/L>1/L$ and $0<c<2$ as required.
Smaller $\lambda$ only increases the margin.

## 8. Repeated parity words

Write $F_W$ for the rational affine map obtained by applying the
prescribed branches of $W$ in reading order. The inverse branches
$2x,(2x-c)/3$ take $\mathbb Z_2$ onto its even and odd classes,
respectively, multiplying distances by $1/2$. Thus nested
prefixes specify exactly one start. Two starts matching $\ell$
bits differ by an element of $2^\ell\mathbb Z_2$.

Set $A_1=3^{o(U)}/2^{|U|}$. The fixed point $y$ of $F_U$
is rational with odd denominator since $2^{|U|}-3^{o(U)}$
is odd. If $F_{V_j}$ has multiplier $B_j$, set
$$
 \gamma_j=F_{V_j}(y)-y,\quad h_j'=-\gamma_j/B_j,\quad
 P_s'=\prod_{j<s}B_j^{-1},\quad D_s'=\sum_{j=1}^s d_j .
$$
The deviation $y_j$ of the state from $y$ at the start of
stage $j$ satisfies $y_{j+1}=B_j A_1^{d_j} y_j+\gamma_j$.
Inverting and using contraction to discard the final term gives
$$
 y_0=A_1^{-d_0}\sum_{s\ge0} h_s'P_s'A_1^{-D_s'} .
$$
Since $d_{j+L}=d_j+k$, summing in whole periods gives
$$
 D_{Lw+r}'=D_r'+Lkw(w+1)/2+(D_L'-Lk+kr)w .
$$
With $q=A_1^k$, $z=P_L'A_1^{Lk-D_L'}$, the deviation is
$$
 y_0=A_1^{-d_0}\sum_{r<L}h_r'P_r'A_1^{-D_r'}Y_r .
$$
At $p=2$ this $q$ has $M=k|U|$ and exactly the claimed
$\lambda$. A finite prefix acts by an invertible rational
affine map on the start.

A nonempty $V$ fixes $y$ exactly when $V^\infty=U^\infty$,
by uniqueness for the inverse branches. The shortest period
of a one-sided purely periodic word divides every period,
since the positive difference of two periods is a period.
Thus the words fixing $y$ are exactly the powers of the
shortest root of $U$, including the empty word. If all spacers
fix $y$ the start is rational. Otherwise some coefficient in
the sum is nonzero. The start is irrational and for a reduced
rational $s/t$ of odd denominator matching $\ell$ bits the
form $s-t\,\mathrm{start}$ has order at least $\ell$.
Bounded heights cannot occur for unbounded $\ell$ by
irrationality. The fixed combination measure proves the claim.

Finally $3^{2966}<2^{4701}$ by integer powering. For $110$
and $101$ the repetitions are distinct, and with
$\delta=2\cdot4701/(3\cdot2966)-1>0$ one has
$(2/\delta-11/8)^2>1151$. Thus (i) applies in the stated
example.
