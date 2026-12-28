---
name: theory/g2_divergence/L15340_rank_at_a_first_peak/_proof
desc: |
  Complementary minors at two radii and a divisible
  integer evaluation constrain the same polynomial. A bound
  on its circle values gives the first-peak estimate. A tilted
  maximum gives a separate valuation formula.
tags: []
sources: []
created: 2026-12-26T02:57:51Z
updated: 2026-12-26T05:02:01Z
---

# theory/g2_divergence/L15340_rank_at_a_first_peak/_proof

***

Proof of [[theory/g2_divergence/L15340_rank_at_a_first_peak/_index|rank at a first peak]]. The first six
sections prove part 1. The last section uses only Section 1
for the other conclusions.

## 1. The affine identity

Set $X_i=4x_i+1$, $Z_i=U_i X_i$, $\rho=3/2$, $q=2/3$.
Use natural logarithms in Sections 1 to 6 except in $H_i$.
Put $a=\ln 3$, $l=\ln 2$, $g=\ln\rho$.
With $D$ denoting the forward shift, direct substitution gives
$$
 (2D-3)Z=3U,\qquad
 \ln U_i=gi+\ln X_0-\ln X_i+\sum_{j<i}\ln(1+1/X_j).
 \tag{1}
$$

The states through $s$ are distinct since a repeat would
place the maximum earlier. On any such distinct segment
$\sum 1/x_j=O(1)$ absolutely. Indeed count visits below $2^k$
and omit the last $k$ sites. The $k$-step shift is injective
on the remaining sites. If there are $J$ odd steps from such
a site $x$ in the next $k$ steps then $T^k x<3^J$, by
following $x-2^k$ with the same parities. The latter remains
negative and the output difference is $3^J$. For $J\le3k/5$
there are at most $3^{3k/5}$ possible outputs. The remaining
words number at most $(5/2)^k(3/2)^{-3k/5}$ by weighting
each word by $(3/2)^J$. Each word fixes the input residue
modulo $2^k$, by the odd numerator coefficient $3^J$.
Both bases are below two, so summation over dyadic intervals
proves the estimate. Thus the correction sum in (1) is
bounded through the peak.

### The two tests

In both tests suppose there is a relation of order $m$
on the list ending at $s-1$. Shorter relations also give
one of that order by padding with zeros. Put
$$
 \epsilon=\ln(500m)/m,\quad m\ge250000,\quad
 \ell_i=\ln U_i,\quad C=20/9,\quad D_1=11/5.
$$
Then $8\epsilon<597/10^6$.

* **Small entry.** Take $m=\lfloor9H/20\rfloor$ and
  restrict the relation to start at a minimum of $H_i$
  through $s$. Divide by the power $U_i$ there. Renumber
  from zero, writing $s$ for the remaining duration. Now
  $H_0\le H/100<(m+1)/45$ and $H-H_0\ge D_1m$.
  Since $x_{i+1}+1\le\rho(x_i+1)$ and
  $4(x_0+1)/(4x_0+1)\le8/5$, we get
  $D_1ml\le gs+\ln(8/5)$. Thus $s>15m/4$ and
  $s-H_0\ge2.91m$. In particular the restriction has
  enough rows.
* **Late peak.** Take $m=\lfloor H/2\rfloor$ and keep the
  original start. Then $H_0\le H<2m+2<3m$ and $s\ge18m$.

Put $h=s-m$. Take a primitive integral polynomial $P$
of least degree $r\le m$ killing the $h$ shifts, on these
**fixed** rows. Positivity gives $r\ge1$. Use $t=h-r$ in
the first case and $t=16m$ in the second. Put
$$
 w=t/m,\quad z=1/w,\quad J_0=t+2r\le s.
$$
Thus $w>7/4$. By distinctness, the correction in (1)
through $J_0$ is at most $(1+\ln J_0)/4\le t\epsilon/4$,
since $J_0\le3t$ and $\ln(500t)/t$ decreases. In the small
entry test this holds through $s$ as well. Through $r$ the
bound is $m\epsilon/4$. Hence
$$
 \begin{aligned}
 \ell_s/t&\le B_0+\epsilon/4,\quad
       B_0=g-(D_1l-2g)z &&\text{for small entry},\\
 \ell_{J_0}/t&\le(18g+3l)/16+\epsilon/4 &&\text{for a late peak}.
 \end{aligned}                                                \tag{2}
$$
In particular $\ell_{J_0}\le at$ in both cases.

## 2. Complementary minors and two radii

For a polynomial $F$ put
$$
 B(F)=\ln M(F)/m,\quad
 d_c(F)=\min_{i:F_i\ne0}(a v_3(F_i)+ci)/m
$$
using $d_c$ only for rational coefficients. Here $M$ is
the absolute leading coefficient times the product of the
moduli of the roots outside the unit circle. Both quantities
are additive on products, with $m$ kept fixed. For $d_c$
take the product coefficient at the sum of the two least
minimizing indices. It has a unique summand of minimum cost,
so no cancellation at that valuation. Write $d_c=d_c(P)$.

For $r<h'\le h$ put $n=h'-r$. Take the matrix
$F=(U_{i+j})_{0\le i<r,\,0\le j<h'}$ and the coefficient
matrix $G_n$ of $P,XP,\ldots,X^{n-1}P$ in the indeterminate
$X$. The leading $r$-square of $F$ is nonsingular. Otherwise
a shorter relation on its first $r$ shifts would propagate by
$P$ through all $h$ shifts. Indeed the filtered sequence obeys
$P$ there by commutation, using original shifts at most
$h-2$ to compute its last term, and $P_r\ne0$.

The rows of $G_n$ span the orthogonal complement of the rows
of $F$. The absolute maximal minors of $F$ equal a common
positive integer $I$ times the complementary absolute minors
of $G_n$. Reduction to row bases $[I_r\mid A]$ and
$[-A^\top\mid I_n]$ after a column permutation proves
proportionality. Primitivity keeps the shifts independent
modulo every prime, so their maximal minors have gcd one.
This proves integrality of the common factor.

Let $\mathcal V_n(P)$ be the volume of the rows of $G_n$.
Then
$$
 n\ln M(P)\le\ln\mathcal V_n(P)\le r\ln U_{h'+r-2}+(r/2)\ln h'.          \tag{3}
$$
The right side follows by summing squared minors and applying
Hadamard's bound to $F$. On the left, each orthogonal residual
is $P$ times a monic polynomial. Its coefficient norm is at
least its Mahler measure, by reflecting roots outside the
circle and using orthogonality. In fact replacing $X-\xi$ by
$1-\bar\xi X$ for each such root preserves modulus on the
circle and makes the absolute leading coefficient the measure.

For $c=0,g$ write
$$
 B_c^* = B(P(e^c X)),\qquad
 V_c^*=\ln\mathcal V_t(P(e^c X))/(tm).
$$
Use $B,V$ for $B_0^*,V_0^*$ and $B_g,V_g$ for $B_g^*,V_g^*$.
Thus $0\le B\le V$ and $B_g\le V_g$. By (2) and (3),
$V\le B_0+3\epsilon/4$ for small entry and
$V\le(18g+3l)/16+3\epsilon/4$ for a late peak, using
$\ln(t+r)/t\le\epsilon$.

### Estimating the unweighted volume

For $c=a$ or $g$ choose the **least** $k$ attaining $d_c$.
The minor of $G_t$ on columns $k$ through $k+t-1$ has
valuation exactly $t v_3(P_k)$. Each permutation uses
indices with sum $tk$. To have minimum valuation all must
minimize the weighted cost, hence all are at least $k$.
This forces the diagonal, proving the assertion.

The complementary columns of $F$ are the first $k$ and the
last $r-k$. Write $L_-$ for the smallest logarithm of a term
in the permutation expansion of this complement, ignoring
sign. The terms are powers of three, so
$\ln I\ge L_--at v_3(P_k)$. Let $L_+$ be the largest log
term among all maximal minors of $F$. It can use the last
$r$ columns by monotonicity. For $c=a$ this gives
$$
 tm(V-d_a)\le L_+-L_--atk+\ln(r!)+\tfrac12\ln\binom{t+r}r.
$$
The last two terms together are at most $r\ln(t+r)\le tm\epsilon$.

Match the $r-k$ shared columns in the two assignments.
The unshared $k$ cost at most $k\ell_{J_0}\le atk$.
If $ym$ shared columns have positive row displacement,
their positive displacements sum to at most $ym(r-ym)$.
Indeed compare the largest and smallest $ym$ row indices.
Each step increases $\ell$ by at most $a$. Thus
$$
 V-d_a\le az y(1-y)+\epsilon\le az/4+\epsilon.                 \tag{3a}
$$

For **small entry** we need the following sharper inequality
for $0\le j\le1-z$.
$$
 \begin{aligned}
 (1+j)V-d_a&\le\mathcal D(z,j)+2\epsilon,\\
 \mathcal D(z,j)&=\max_{1/2\le y\le1}
 \left[az y(1-y)+j\,\frac{B_0-az(1-y)}{1-(2-y)z}\right].
 \end{aligned}                                                \tag{4}
$$
On those $ym$ columns take the dates $i$ of the lower
assignment, with repetitions. Put $v_i=(t+2r-2-i)/m$.
This is the sum of the row and column distances from the
last positions, divided by $m$. Each set of distances is
distinct in $\{0,\ldots,r-1\}$. Thus $0\le v_i\le2$ and
$\sum v_i\le ym(2-y)$.

Successive orthogonal residual norms of the polynomial
shifts are nonincreasing, since shifting a previous best
approximation gives a candidate. Hence
$\ln\mathcal V_n(P)\ge nmV$ for $1\le n\le t$.
At $n=i-2r+2=(w-v_i)m$ use (3) to get
$$
 \ell_i/m\ge(w-v_i)V-\ln(t+r)/(2m).
$$
For $n\le0$ this follows from nonnegativity. Bound each
positive increase by $\ell_s-\ell_i$. With $B_+=B_0+\epsilon$
and $D_y=1-(2-y)z$, the two estimates give
$$
 V-d_a\le\min\{az y(1-y),\ y(B_+-D_y V)\}+\epsilon.
$$
Here $B_+$ covers the correction and the logarithm in the
bound for $\ell_i$. The final error covers the expansion.

Both terms in the minimum increase up to $y=1/2$, since
$0\le V\le B_+$. We may therefore take $y\ge1/2$, so $D_y>0$.
If $yD_y\ge j$, give weight $j/(yD_y)$ to the second term
and the remaining weight to the first. Adding $jV$ cancels
the $V$ term, proving (4) since $j/D_y\le1$. If $yD_y<j$,
use the second term and $V\le B_+$ to obtain
$[j+zy(2-y)]B_+$ before the expansion error. This increases
up to the point $yD_y=j$, which exists since $j\le1-z$.
There the previous estimate applies. This proves (4).

### The weighted volume

Put $A_i=gi-\ell_i$ through $J_0$. Its range is at most
$Hl+t\epsilon/4$ by (1). We claim
$$
 V_g-d_g\le (Hl/m)z+\epsilon.                                  \tag{5}
$$
Multiply Hankel column $j$ by $\rho^{-j}$ and shift column
$j$ by $\rho^j$. Divide shift row $i$ by $\rho^i$, giving
the shifts of $P(\rho X)$. The resulting Hankel entries are
$\exp(gi-A_{i+j})$. With $I$ the original integer of
proportionality and $D'=r(t+r-1)$, Hadamard gives
$$
 tmV_g\le gD'-r\min A-\ln I+(r/2)\ln(t+r).
$$
Indeed in a complementary pair the column scaling contributes
the sum of all column indices, the shift rows subtract
$t(t-1)/2$ and the Hankel rows add $r(r-1)/2$, giving $D'$.
Use the least pivot for $d_g$ in the original unweighted
matrix. Each product of its Hankel complement has date sum
$D'-tk$. Hence
$$
 \ln I\ge g(D'-tk)-r\max A-at v_3(P_k)
        =gD'-r\max A-tmd_g.
$$
Subtracting gives (5).

## 3. Two moments

Write $\operatorname{ref}(\xi)=\xi$ for $|\xi|\le1$ and
$1/\bar\xi$ otherwise. For $c=0,g$ and each root $\xi$
of $P$ put $\omega_\xi=\operatorname{ref}(e^{-c}\xi)$.
Roots always count with multiplicities. Take $W>0$ and
$2(|p_1|+2|p_2|)<W$. When the weights are nonzero take
$t\le16m$. Then
$$
 WB_c^*-\frac1m\sum_\xi\Re(p_1\omega_\xi+p_2\omega_\xi^2)
 \le WV_c^*+\frac{p_1^2+2p_2^2}{2zW}+\frac{W\epsilon}2.        \tag{6}
$$
For zero weights use (3) directly.

Write $\sigma$ for normalized arc measure. Expanding the
squared monomial determinant and integrating gives
$$
 \mathcal V_t(P(e^c X))^2=\frac1{t!}\int\prod_i|P(e^c z_i)|^2
                \prod_{i<j}|z_i-z_j|^2\,d\sigma^t .
$$
Use independent samples with density
$1+2(p_1\cos\varphi+2p_2\cos(2\varphi))/W$ against $\sigma$.
This costs a factor of at most $2^t$. The mean of the log
of the polynomial modulus is $mB_c^*$ minus the moment sum
of (6) divided by $W$, and the double mean of
$\ln|z_i-z_j|$ is $-(p_1^2+2p_2^2)/W^2$. Both use
$$
 \ln|1-u e^{i\varphi}|
    =-\Re\sum_{j\ge1}u^j e^{ij\varphi}/j\qquad(|u|<1).
$$
At $|u|=1$ take radial limits. Near a zero the absolute log
is dominated by a constant plus the absolute log of angular
distance. Jensen's inequality gives (6), since
$\ln(2t)/(2m)\le\epsilon/2$.

## 4. The integer evaluation and the multiplier

Write $S_j=(P(D)Z)_j$ for $0\le j\le h$. By (1),
$2^hS_h=3^h S_0$, so $2^h$ divides $S_0$. Also
$$
 |S_0|\le X_0 e^{m\epsilon/4}\sum_i|P_i|\rho^i
       \le X_0 e^{m\epsilon/4}M(P)(1+\rho)^r .
$$
Use (1) through $r$ for the first inequality, then expand
over the roots. For small entry $h-H_0\ge1.91m$ and
$g+\ln(5/2)+3\epsilon<1.91l$. For a late peak
$3l+(18g+3l)/16+\ln(5/2)+3\epsilon<16l$.
Thus the bounds for $B$ in Section 2 give $|S_0|<2^h$.
Every $S_j$ vanishes. A root of $P$ at $\rho$ would allow
division by $2X-3$ in (1), giving a shorter relation on all
$h$ shifts. Consequently $P(\rho)\ne0$.

Use the reversal $R(X)=X^rP(1/X)$. Let $A$ be any complex
polynomial of degree $L\le h$ with $A(q)\ne0$. Then $RA$
gives a relation read backwards from $h+r$, by combining
$S_h,\ldots,S_{h-L}$. For $0\le j\le h+r$,
$$
 Z_{h+r-j}=q^{m-r+j}Z_s
         -\sum_{v=h+r-j}^{s-1}q^{v-(h+r-j)}U_v.
$$
The error is at most $3U_s$. Apply the relation and bound the
sum of absolute coefficients by Cauchy-Schwarz and Parseval,
obtaining
$$
 X_s\le 3\rho^{m-r}\sqrt{r+L+1}
  \frac{\sup_{|z'|=1}|R(z')A(z')|}{|R(q)A(q)|}.               \tag{7}
$$
The polynomial $A$ was introduced after the divisibility
argument, so it has no integrality requirement.

In particular the following positive integer is available.
$$
 \mathcal K(P)=|2^rP(\rho)|e^{-md_a}
              =3^r|R(q)|e^{-md_a}.                            \tag{8}
$$
Indeed $3^{md_a/a}$ divides every term in the evaluation.
The expression is multiplicative on integral factors.

For each root $\xi$ put $\lambda=\operatorname{ref}(\xi)$.
Choose $0\le b_\xi\le1$ with $|b_\xi\lambda|<1$ and an
integer $1\le L\le h$ such that
$$
 \sum_\xi\frac{1+|b_\xi\lambda|}{1-|b_\xi\lambda|}
       \le L+r\le18m.
$$
Writing $T_b(\lambda)=\ln(2/(1+b))+\ln|1-bq\lambda|$, we have
$$
 \frac{Hl}m\le a+B-d_a+
  \frac{\sum_\xi T_{b_\xi}(\lambda)-\ln\mathcal K(P)}m
  +4\epsilon.                                                  \tag{9}
$$

To prove this, $|R(z')|=M(P)\prod_\xi|1-\lambda z'|$ on
the circle. For $|u|<1$ let $\mu_u$ have density
$(1-|u|^2)/|v-u|^2$ at a circle point $v$ relative to
$\sigma$. Its moments of integer order $j\ge0$ are $u^j$ by
geometric expansion. The measure
$$
 \nu=(L+r)\sigma-\sum_\xi\mu_{b_\xi\lambda}
$$
is nonnegative and has mass $L$. Its integral of
$\ln|1-vz'|$ is $-\sum_\xi\ln|1-b_\xi\lambda z'|$
for $|z'|\le1$, by the series in Section 3.

Divide the circle in angular order into $L$ intervals of
$\nu$-mass one. Choose a point $v_j$ in each and put
$A(z')=\prod_j(1-v_jz')$. The difference between the point
sum of a function and its integral is at most its total
variation by summing the oscillations on these intervals.
At $z'=q$ this costs at most $2\ln5$. For $|z'|=1$ clip
the log below at $-\ln(18m)$. Its variation is at most
$2\ln(36m)$ and the increase of the integral at most $1/2$.
Indeed $\nu\le18m\sigma$ and
$|1-e^{i\varphi}|\ge2|\varphi|/\pi$ on $[-\pi,\pi]$.
Integrate the positive part of $\ln(\pi/(36m|\varphi|))$.
The unclipped point sum is no larger.

Finally $|1-u|/|1-bu|\le2/(1+b)$ for $|u|\le1$, $0\le b<1$,
by maximizing on the boundary. For $b=1$ the quotient is
one where used. In (7) this yields the sum of the $T$ terms
after taking logs. Use (8) and $ar+g(m-r)\le am$.
The combined errors before division by $m$ are at most
$$
 2\ln5+2\ln(36m)+1/2+\ln3+\tfrac12\ln(18m+1)\le4m\epsilon,
$$
checked at $250000$ and then by differentiation. This proves (9).

## 5. The small entry test

For a root $\xi$ put
$$
 W_\xi=\ln\frac{\max(\rho,|\xi|)}{\max(1,|\xi|)}.
$$
Thus $\sum_\xi W_\xi=m(B_g-B)$. Take nonnegative
$p,u,v,\kappa$ and put $S=1-\kappa>0$, $J=u+v$,
$W=S+J$, $j=J/S\le1-z$. The table below ensures $2p<W$
and $t\le10m$ whenever $p>0$.
For a lower bound $w_0\le\min(w,10)$ take
$b=(w_0+1)/(w_0+3)$ for all roots.
Then $L=\lceil(w_0+1)r\rceil\le t+r=h$, $L+r\le12m$,
so (9) applies.

### An angular bound

Let $K\ge0$ bound
$$
 \begin{aligned}
 T_b(\lambda)+p\Re\lambda&+u\ln|1+\lambda|\\
       &+\tfrac v2\ln|1+\lambda+\lambda^2|-\kappa W_\xi
 \end{aligned}                                                 \tag{10}
$$
on $|\xi|=1,\rho$, with terms of weight zero omitted.
The same bound holds everywhere. Apply the maximum principle
in the two disks (the second by inversion) and the intervening
annulus. All terms are harmonic there, with downward log
singularities on the boundary. At infinity the value is
given by continuity in $1/\bar\xi$. For $\kappa=0$ it suffices
to test $|\lambda|=1$, using the disk in the variable $\lambda$.

Remove the two monic factors $X+1,X^2+X+1$ of $P$ with
all their multiplicities. On the remaining roots the sum
of $\ln|1+\lambda|$ is at least $-mB$, by evaluation at
$-1$. The sum of $\tfrac12\ln|1+\lambda+\lambda^2|$ is
also at least $-mB$, using the product of the evaluations
at the two primitive cube roots of unity, a positive integer.
Reflection divides the boundary factors by the outside-root
contributions to Mahler measure. The removed polynomials
have measure one.

The removed roots have negative real part, and
$T_b(\lambda)\le\ln2$. The two factors contribute $5$ and
$19$ respectively to the integer (8), paying for one and two
such roots. Summing (10) on the remaining roots, including
the corresponding linear and $W_\xi$ terms on removed roots
and using $r\le m$, gives by (9)
$$
 \frac{Hl}m\le a+K+WB-d_a+\kappa B_g
          -\frac p m\sum_\xi\Re\lambda+4\epsilon .
$$
Use (6) at $c=0$ with $p_1=p,p_2=0$, then (5) and
$d_a\ge d_g$. This leaves the volume term
$WV-Sd_a=S((1+j)V-d_a)$. Apply (4) and $H/m\ge C$ to get
$$
 Cl(1-\kappa z)\le a+K+S\mathcal D(z,j)+\frac{p^2}{2zW}
                  +8\epsilon.                                 \tag{11}
$$
Indeed $4+W/2+\kappa+2S\le8$ in the table.

### The finite contradiction

Each row specifies the left endpoint in $w$. Its right
endpoint is the next left endpoint or infinity. Divide each
**reciprocal** interval into $n$ equal parts. The last four
entries are in thousandths.

```text
  w    n     p    u    v   kappa
 1.75  8   140   80  210     0
 2.50  8   155   84  175     0
 3.00 16   159   88  156     0
 3.40 32   147  103  148   153
 3.80  8   134  120  142   178
 4.50  4   113  146  140   200
 6.00  2    85  179  140   225
10.00  1     0  147    0   260
```

On a part $[z_0,z_1]$ choose $w_0=1/z_1$.
Use $z_1$ on the left of (11) and $z_0$ for the last
fraction, omitting it when $p=0$. Bound $\mathcal D(z,j)$
by $\mathcal D(z_0,j)+a(z_1-z_0)/4$. Indeed the derivative
in $z$ of the fraction in (4) has numerator
$3g-D_1l-(a-g)(1-y)<0$. At fixed $z_0$ its derivative in $y$
is $z_0[a(1-z_0)-B_0]/D_y^2\ge0$ and nonincreasing.
Replace the fraction by a tangent. Choose its point by 16
bisections on the derivative of the entire expression,
moving the left end to the midpoint for positive derivative
and the right end otherwise. Take the final midpoint and
maximize the resulting quadratic. For rational rounding,
increase $a$ first in the displacement cost of (3a) before
deriving (4). Use that same upper $a$ throughout (4),
upper $g$ and lower $l$ in $B_0$.

Subtract from the corrected left side of (11) the upper
bounds for $a$, the volume term, the last fraction and
$1/1000$. The result is a positive cap for (10).
On $|\lambda|=1$ write $x=-\Re\lambda$. Use
$$
 \begin{aligned}
 &\ln\frac2{1+b}+\tfrac12\ln(1+b^2q^2+2bqx)-px\\
 &\hspace{1em}+\tfrac u2\ln(2-2x)+\tfrac v2\ln|1-2x|-\kappa g .
 \end{aligned}
$$
This is concave separately on each side of $1/2$. Use one
tangent on each piece, chosen as above with 24 bisections.
Evaluate each tangent at both ends. When $\kappa>0$ also
check $|\lambda|=q$. With $R'=q$, $x=-\Re\lambda/R'$ and
$c=bqR'$ the expression there is
$$
 \begin{aligned}
 &\ln\frac2{1+b}+\tfrac12\ln(1+c^2+2cx)-pR'x\\
 &+\tfrac u2\ln(1+R'^2-2R'x)\\
 &+\tfrac v4\ln((1-R'^2)^2+R'^2+4R'^2x^2-2R'(1+R'^2)x).
 \end{aligned}
$$
On a cell replace each log by its tangent in its positive
argument at the midpoint. Bound the resulting quadratic by
its midpoint value plus the absolute slope times the half
width plus the nonnegative quadratic coefficient times the
squared half width. Start at $[-1,1]$ and bisect if needed.

Here and in Section 6 reduce the arguments of natural logs
to $[1,2]$ by powers of two. With $t'=(x-1)/(x+1)$ use
$2\sum_{j=1,3,\ldots,25}(t')^j/j$ as a lower bound for
$\ln x$ and add $2(t')^{27}/(27(1-(t')^2))$ for the upper
bound, by integration of the geometric series. Use the
appropriate end of the interval for $\ln 2$ when undoing
the scaling. The [[theory/g2_divergence/L15340_rank_at_a_first_peak/evidence/_index|exact calculation]]
passes all 79 parts and 237 inner cells. Thus the margin
before the error exceeds $1/1000$, contradicting (11).

## 6. The late peak test

Here $t=16m$. We use the two polynomials
$$
 F_2=X^2+3X+3,\qquad F_3=X^3+3X^2+3X+3,
$$
irreducible by Eisenstein at three. By (8) their integer
contributions are 13 and 47 respectively. Remove all copies
from $P$ to get $P'$. For $f=2,3$ write
$$
 H_f^*(\xi)=\tfrac1f\ln|F_f(\xi)|-\ln\max(1,|\xi|),
 \qquad c_2=g,\qquad c_3=a/3 .
$$
Then
$$
 \sum_{P'(\xi)=0}H_f^*(\xi)\ge m(d_{c_f}-B).                   \tag{12}
$$
Indeed a root $\eta$ of $F_f$ satisfies
$\eta^f=-3(1+\cdots+\eta^{f-1})$. The parenthesis is a
unit in $\mathbb Z[\eta]$ since its absolute norm is one.
Thus $\eta^{\min_i(fv_3(P'_i)+i)}$ divides $P'(\eta)$,
whose integer norm is nonzero. Its log absolute norm divided
by $f$ is at least $md_{c_f}(P')$, since $c_f\le a/f$.
Factoring the norm over the roots of $P'$ gives (12) first
for $P'$ on the right. Restoring removed factors can only
decrease the right side, as
$md_{c_f}(F_j)\le\ln3\le\ln M(F_j)$.

### Three circles

Take $\tau=17/19$. Use $b_\xi=\tau$ in (9) for
$|\xi|\le1/\tau$ and $b_\xi=1$ otherwise. Then
$|b_\xi\lambda|\le\tau$ always, giving $L=17r\le h$
since $(1+\tau)/(1-\tau)=18$. Set
$$
 \begin{aligned}
 b&=.239,\quad e=.244,\quad\phi=.479,\quad
 \theta=b+e+\phi=.962,\\
 h_1&=.028,\quad h_2=.012,\quad K=.1755,\quad
 \Psi(v)=\Re(h_1v+h_2v^2).
 \end{aligned}
$$
For each root put $\nu=\operatorname{ref}(\xi/\rho)$.
On the roots of $P'$ use
$$
 T_{b_\xi}(\lambda)+\Psi(\nu)+b H_2^*(\xi)+e H_3^*(\xi)
                       -\theta W_\xi\le K.                    \tag{13}
$$
We verify this for all $\xi$ by the maximum principle.
The left side is subharmonic in the regions separated by
$|\xi|=1,1/\tau,\rho$, with downward singularities at
polynomial zeros. The exterior extends through infinity
by inversion, since the growth in each $H_f^*$ cancels.
At $1/\tau$ use the larger of the two limiting bounds.
Indeed $T_1(\lambda)\le T_\tau(\lambda)$ by the disk
inequality in Section 4 with $u=q\lambda$.

On the three circles put $R'=|\lambda|=1,\tau,q$,
respectively. There $\nu=q\lambda/R'^2$ and
$W_\xi=\ln(R'/q)$. With $F_f^*(X)=X^f F_f(1/X)$ we have
$H_f^*=\ln|F_f^*(\lambda)|/f$, since the coefficients are
real. For $x=-\Re\lambda/R'$, $c=b_\xi qR'$ and
$A_f(x)=|F_f^*(\lambda)|^2$ the required comparisons are
$$
 \begin{aligned}
 &\ln\frac2{1+b_\xi}+\tfrac12\ln(1+c^2+2cx)
       -h_1(q/R')x+h_2(q/R')^2(2x^2-1)\\
 &\hspace{1em}+\tfrac b4\ln A_2(x)+\tfrac e6\ln A_3(x)
       <K+\theta\ln(R'/q).
 \end{aligned}
$$
The squared moduli are polynomials of degree at most three
by the cosine addition law. Use the tangent to each log
in its argument at the midpoint of a cell as in Section 5.
If the resulting polynomial in distance from the midpoint
has coefficients $v,s',p,c'$ in increasing order,
the upper bound on a cell of half width $\delta$ is
$v+\delta|s'|+\delta^2\max(0,p+\delta|c'|)$.
The exact check passes on 7, 8 and 22 cells respectively.

For the removed roots omit both log tests. We have
$T_{b_\xi}(\lambda)\le\ln(91/54)$ since
$2(1+b_\xi q)/(1+b_\xi)\le91/54$. Adding $h_1+h_2$ leaves
less than $\ln2$. Thus the contributions 13 and 47 in (8)
pay for all roots of each removed copy.

### Combining the estimates

Sum (13) and use (12), (9), $r\le m$ and the payments just
proved. This gives
$$
 \begin{aligned}
 \frac{Hl}m\le{}&a+K+B-d_a+\theta(B_g-B)\\
 &+b(B-d_g)+e(B-d_{a/3})-\frac1m\sum_\xi\Psi(\nu)+4\epsilon.
 \end{aligned}
$$
Since $d_a\ge d_g$ and $d_g-d_{a/3}\le(g-a/3)r/m$, the terms
between $K$ and the moment sum are at most
$$
 (1-\phi)(B-d_a)+\theta(B_g-d_g)+e(g-a/3).
$$
Use (6) at $c=g$, $W=\theta$, $p_1=h_1$, $p_2=h_2$.
By (3a), (5) and $H/m\ge2$ this forces
$$
 2l(1-\theta/16)\le a+K+(1-\phi)a/64
   +e(g-a/3)+8(h_1^2+2h_2^2)/\theta+7\epsilon .
$$
The margin before errors exceeds $1393/10^6$, while
$7\epsilon<525/10^6$. This contradiction completes the late
test. In either test $R_s>m$ and any shorter fit on the whole
list would restrict to one through $s-1$. This proves part 1.

## 7. A maximum after subtracting a line

Use binary logs in this section. Set
$A_i=\beta i-(\log_2 3)E_i$. By (1), $H_i=H_0+A_i+O(1)$
through $s$, with a nonnegative, strictly increasing correction.
The correction remains increasing at all later dates.

If $A_i-\gamma i$ has a unique maximum at $p$ for $0\le i<N$,
then for every $1\le d\le\min(p+1,N-p)$,
$$
 v_3\left(\det(U_{p-d+1+i+j})_{0\le i,j<d}\right)=d E_p.
$$
Indeed the line through $(p,E_p)$ of slope
$(\beta-\gamma)/\log_2 3$ lies strictly below $E_i$ at every
other index. The mean index in each permutation term is $p$,
so only the reversal attains the minimum valuation. This
proves $R_N\ge\min(p+1,N-p)$ by taking the square of order
one more than any proposed smaller fit.

If $s<N$ take $\gamma=0$. The $A_i$ are distinct by
irrationality of $\log_2 3$. The maximizing index $p$ is
at most $s$, since later heights are no greater and the
correction increases. Also
$\beta p\ge A_p\ge A_s\ge H-H_0-O(1)$, which proves part 2.

On a fixed escape all states are distinct. The running
maximum of $A_i$ then differs from $H(i)$ by $O(1)$, with
constant depending on the start. Tilting by a positive
$\gamma$ gives the same maximizing indices for the list
and its running maxima, since any earlier attainment beats
a later copy.

If $H(N)\sim bN^u$, the running maxima divided by $bN^u$
at indices $\min(\lfloor Nt\rfloor,N-1)$ converge uniformly
to $t^u$ on $[0,1]$, by monotonicity and finite grids.
Choose positive tilts with $\gamma_N N/(bN^u)\to u(1/2)^{u-1}$
avoiding the finitely many ties at each $N$. The limiting
tilted function has its unique maximum at $1/2$, so
$p/N\to1/2$. The rank bound and $R_N\le\lceil N/2\rceil$
by dimension prove the first assertion of part 3.

If $H(N)\sim b(\log_2 N)^u$, fix $0<c<e<1$ and use a
tie-free tilt in $[N^{-e},2N^{-e}]$. The tilted running
maximum at $\lfloor N^e\rfloor$ exceeds all values through
$\lfloor N^c\rfloor$ for large $N$. The difference of the
unweighted leading terms grows like
$b(e^u-c^u)(\log_2 N)^u$ while the tilt costs at most two.
Comparison to index zero bounds $p$ above by
$O(N^e(\log_2 N)^u)=o(N)$. Therefore $R_N>N^c$ eventually
for each $c<1$ in this range, completing the proof.

### Odd and shortcut dates together

For odd $x$ use $t_i,D_i,G_i$ from the statement. For
$0<\sigma<\beta$ put $\tau=\sigma/(1+\sigma)$. Between
$t_i$ and $t_{i+1}$ the quantity $E_t-\tau t$ first falls
by $\tau$ and then rises by $1-\tau$ per remaining step.
At the minimum within that interval,
$$
 (1+\sigma)(E_{t_i+1}-\tau(t_i+1))=D_i-\sigma i-\sigma.
$$
Here $E_{t_i+1}=D_i$. Thus a unique global minimizer $p$
of $D_i-\sigma i$ gives a unique global minimizer $t_p+1$
of $E_t-\tau t$.

On the stated escape, (1) and its bounded correction give
$D_i=\beta i-\log_2 x_{t_i}+O(1)$ by $t_i=i+D_i$.
In particular $t_i=O(i+1)$, so $D_i/i\to\beta$ by the
growth hypothesis. Each irrational $\sigma$ in this range
therefore has a finite unique minimizer. As $\sigma$ grows
to $\beta$ these minimizers tend to infinity, since
$D_i-\beta i\to-\infty$. Apply the same unique reversal
argument separately at the two minima. For the first list
use valuation at two, for the second at three. The leading
squares have precisely the orders and valuations claimed.
Multiplying $G_i$ by $x_{t_i}$ preserves every valuation
at two. Multiplying $U_j$ by $x_j$ can only raise valuations
at three, and preserves the one at $j=t_p+1$ since
$x_{t_p+1}=(3x_{t_p}+1)/2$ is prime to three. Thus the
unique reversal term still gives both values.
