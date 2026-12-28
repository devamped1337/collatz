---
name: theory/g0_cycles/L15417_periods_and_reduced_odd_frequencies/_proof
desc: |
  Count primitive pairs in an initial strip by including the
  origin. A translated strip needs control of a primitive line
  direction. Apply the gap counts outside the strip.
created: 2026-12-26T08:11:36Z
updated: 2026-12-26T08:11:36Z
---

# theory/g0_cycles/L15417_periods_and_reduced_odd_frequencies/_proof

***

We prove [[theory/g0_cycles/L15417_periods_and_reduced_odd_frequencies/_index|L15417]] from the
[[theory/g0_cycles/L15416_cycle_gaps_across_denominators/_index|two gap estimates of L15416]].
The proof of (a) requires only the elementary estimate there.
The proof of (b) uses the chosen weighted estimate and L328.

## Return words and least periods

Let $w$ be a word of length $v$ with $j>0$ ones, indexed from
zero. The prescribed composition of branches is
$$
 x\longmapsto(3^j x+S(w))/2^v,\qquad
 S(w)=\sum_{i:w_i=1}2^i3^{\#\{t>i:w_t=1\}}.
$$
This follows by appending one bit at a time. The unique fixed
point and its reduced denominator are
$$
 x=\frac{S(w)}{2^v-3^j},\qquad
 b(w)=\frac{|2^v-3^j|}{\gcd(S(w),2^v-3^j)} .
$$
The denominator before cancellation is prime to six, and the
numerator has parity $w_0$. Applying the first branch sends
the fixed point to the fixed point of the rotated composition.
The same argument on all rotations proves that the prescribed
word is realized, including for a negative fixed point.

Its least period $n$ divides $v$, so $w$ is a repetition of the
parity word of one least lap. Conversely every repetition of a
word fixes the same point by uniqueness of the affine fixed
point. A primitive word thus has least period $v$.
In particular if $(v,j)=l(c,u)$ with $\gcd(c,u)=1$ then
$(n,k)=d(c,u)$ for some positive $d\mid l$, whence
$$
 b=b(w),\qquad \Delta=|n\ln2-k\ln3|=d\,|c\ln2-u\ln3|.
 \tag{1}
$$

## The elementary count of reduced pairs

Fix $0<r<1/4$. In $1\le c\le H$ consider primitive pairs
with $|c\ln2-u\ln3|\le r$. Include the origin. The set lies
in a parallelogram of area $2Hr/\ln3$. If noncollinear, a
triangulation with every point as a vertex has at least $J-2$
nondegenerate triangles for $J$ points. Indeed start with the
convex hull and insert the remaining points in triangles or on
edges, including boundary edges. Each insertion adds at least
one triangle. Every lattice triangle of positive area has area
at least $1/2$. If collinear, there is at most one primitive
point with positive first coordinate. Thus there are
$O(1+Hr)$ pairs.

For each other realized pair choose one witnessing cycle.
Different pairs require different cycles. By (1) each selected
cycle has $\Delta\ge r$, with no sum over $l$ or $d$.
L15416(a) now gives
$$
 \ll 1+Hr+B^{2.95}r^{-0.85}+B^{1.5}r^{-0.95}.
$$
The constants are independent of $r$, giving the infimum in
(a). For $B=H^{0.01}$ take $r=H^{-197/390}$ for large $H$.
The first and last variable terms have exponent
$$
 1-\frac{197}{390}
 =0.015+0.95\frac{197}{390}=\frac{193}{390}.
$$
The middle exponent $0.0295+0.85(197/390)$ is below $0.46$.
For bounded $H$ use the finite number of possible pairs.
With $H=512m\,2^m$, $2^{m/100}\le H^{0.01}$ and
$193/390<0.495$. The polynomial factor in $m$ is absorbed by
the strict exponent difference. Projection to distinct $c$
cannot increase the count.

## A strip in a translated interval

Let $I$ consist of $N$ consecutive positive integers. The
number of $j\in I$ with $|j\ln2-i\ln3|\le r$ for some integer
$i$ satisfies
$$
 \ll 1+Nr+(rN^\kappa)^{1/(1+\kappa)},\qquad \kappa=13.3 .
 \tag{2}
$$
There is at most one $i$ per $j$ since $2r<\ln3$. The
triangulation argument without the origin proves the bound
for a noncollinear set. For two or more collinear points
write the difference of the extreme points as $h(v,w)$
with $v>0$, $\gcd(v,w)=1$, and $h\ge1$. Then
$$
 hv\le N,\qquad h|v\ln2-w\ln3|\le2r<1/2.
$$
These bounds force $0\le w\le v$. For $w\ge1$ apply
[[theory/g1_tower/L328_rhin87_effective_measure/_index|the irrationality measure of L328]]
at $p=v,q=w$ to obtain
$$
 |v\ln2-w\ln3|>\frac{\ln2}{360}w^{-13.3}
                 \ge\frac{\ln2}{360}v^{-13.3}.
$$
The lower bound in $v$ also holds for $w=0$. Hence
$h\ll\min(N/v,rv^\kappa)\le(rN^\kappa)^{1/(1+\kappa)}$,
and the line contains at most $h+1$ of the points. Only
differences of labels were used, which gives uniformity in
the interval location.

## Weighted counts at either label

Use either pair $\sigma,\tau$ and its hypothesis in L15416(b).
For each fixed positive label $j$ the gaps of contributing
cycles are bounded below by
$\min_{1\le i\le j}|j\ln2-i\ln3|>0$ by unique factorization
and (1). Thus for every finite denominator cutoff the sum is
finite, by L15416(b) at $s=0$, $R=1$, reducing the gap cutoff
to at most one and increasing the denominator cutoff to at
least two if needed. Finiteness also follows from L15416(a).

Discard labels below $R\ge1$. If a cycle has gap less than
$r$, both its labels satisfy the test in (2). On all other
retained labels the contributing cycles have $n\ge j\ge R$
and $\Delta\ge r$. For a fixed choice of label each such cycle
occurs once in the sum over labels. Dividing the weighted
gap bound by $y>0$ gives, for $B\ge2$,
$$
 \begin{aligned}
 \#\{j\in I:Y_j(s,B;\ell)>y\}
 \ll_s{}& R+Nr+(rN^\kappa)^{1/(1+\kappa)}\\
 &+\frac{B^{2\sigma-s}r^{-\tau}
             +B^{2-s}\ln(2B)/R}{y}.
 \end{aligned}
 \tag{3}
$$

For $0\le s<4\sigma-2$ we have $s<2\sigma$ and
$(2-s)/(2\sigma-s)<2$. If $0<\alpha<1/(2\sigma-s)$,
choose
$$
 \max(0,\alpha(2-s)-1)<\rho<1.
$$
Put $R=N^\rho$, $B=N^\alpha$, and $r=y=N^{-\epsilon}$ with
$$
 0<\epsilon<
 \min\left(1-\rho,\frac1\kappa,
 \frac{1-\alpha(2\sigma-s)}{2+\tau},
 \frac{1+\rho-\alpha(2-s)}2\right).
$$
Then every term in (3) is $O(N^{1-\epsilon})$. In particular
the line exponent $(\kappa-\epsilon)/(1+\kappa)$ is at most
$1-\epsilon$, and the last term leaves room for the logarithm.

For the explicit unweighted statement take $s=0$, $y=1/2$,
$R=N^{1/2}$, $B=N^a$, and $r=N^{-0.000026}$. The two
large-gap exponents, ignoring the logarithm in the second,
are
$$
 \begin{array}{c|cc}
 a&2a\sigma+0.000026\tau&2a-1/2\\ \hline
 0.5346&0.999973058&0.5692\\
 0.53&0.999922986&0.56
 \end{array}
$$
Both rows and the strip terms are below exponent $0.99998$.
The threshold $1/2$ detects every nonempty label. Take the
union over the two labels. In both uses of (3), bounded $N$
for which the parameter constraints fail are covered by the
trivial bound $N$, independently of the interval location.

## Multiples of exceptional labels

For $j\le X$ with $j\in E$, a witnessing cycle has $b\le X^a$.
Thus $\#(E\cap[1,X])\ll X^{0.99998}$ by the initial interval
case, first for integral $X$. This also proves the assertion
about primitive words using the return formula above. Summing
reciprocals over dyadic blocks gives a convergent series.
For any $J$, eventually $g(v)\ge J$. Apart from finitely many
$v$, the count of the indicated multiples up to $X$ is at most
$$
 \sum_{\substack{j\in E\\j\ge J}}\lfloor X/j\rfloor
 \le X\sum_{\substack{j\in E\\j\ge J}}\frac1j .
$$
Divide by $X$ and then let $J$ tend to infinity. Both labels
divide the length of every return word, so this argument allows
repetitions while retaining the denominator test on the label.
