---
name: theory/g0_cycles/L16050_prime_support_near_an_odd_maximum/_proof
desc: |
  Bound a common divisor by the intervening carry. Separate
  small and large prime powers, then average lcm losses in
  shorter windows. Under rational abc, fixed groups of
  successive sites lose little log mass to repeated factors.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g0_cycles/L16050_prime_support_near_an_odd_maximum/_proof

***

Use the notation and lengths of
[[theory/g0_cycles/L16050_prime_support_near_an_odd_maximum/_index|L16050]].
Only Sections 4 and 5 use rational abc.

## 1. Distance between sites with a common factor

For either length, $y_i\ge X2^{i-L}$ since $y_{i+1}\le2y_i$.
Thus $\min_i\ln y_i\gg H$ and
$\sum_{i<L}\ln(1+1/(3y_i))=o(1)$. Multiplying the equations
from site $i$ to the end gives
$$
 \ln y_i\ge H-(L-i)\ln(3/2)-o(1),\qquad
  (\ln 2)\sum_{i<L}a_i\le L\ln3+o(1),
$$
where the second estimate uses $y_0\le X$.

Let $A_i=\sum_{k<i}a_k$. Put $u_0=0$,
$u_{i+1}-u_i=\max(\ln3,a_i\ln2)$, $U=u_L$, and $E=\ln(L+1)$.
The smaller of the two increments is at least $\ln2$, so
$L\ln3\le U\le DL+o(1)$. For $i<j$,
$$
 2^{A_j-A_i}y_j-3^{j-i}y_i
    =\sum_{k=i}^{j-1}3^{j-1-k}2^{A_k-A_i}.
$$
A common divisor divides this positive integer. Each summand
is at most $\exp(u_j-u_i)$, by using the binary increments
before $k$ and the ternary ones after $k$. Consequently
$$
             \ln\gcd(y_i,y_j)\le u_j-u_i+E.                 \tag{1}
$$

## 2. The contribution of one prime on the short arc

Here $L=\lfloor H/\sqrt{\ln H}\rfloor$, so
$\ln y_i=(1+o(1))H$ uniformly. To bound $w$ from below
it suffices to consider $w\le3H/\ln H$, since $c<3$.
For each prime $p$ put $q_i(p)=v_p(y_i)\ln p$. Set
$B=\sqrt H/\ln H$.

Divide the $u$ axis into half-open cells of width $B$
starting at zero. In each cell retain for each prime a
site of greatest weight $q_i(p)$. Its contribution truncated
at $B$ is at most $B$. Each discarded weight before truncation
is the minimum of its own and the retained weight. Charging it
to that pair, then summing over primes, costs at most the sum
of log gcds over all pairs in the cell. Each cell has at most
$1+B/\ln3$ sites. By (1),
$$
 \sum_{i,p}\min(q_i(p),B)
 \le (1+U/B)\left(wB+\tfrac12(1+B/\ln3)^2(B+E)\right)
 =O(L(w+B^2))=o(LH).                                         \tag{2}
$$

Fix $p$ and insert the coordinates with $q_i(p)>B$ in
nonincreasing order of weight. Their mutual distances
exceed $s=B-E>0$ for large $H$, by (1). The first costs at
most $H$. Every later weight is at most $E$ plus the distance
to the nearest earlier insertion. There are at most $U/s$
such later insertions. Those extending the span contribute
at most $U$ in distances, because the distance equals the
increase of span.

For an insertion splitting a gap into lengths $v,w'$,
let $P(z)=z\ln(z/s)$. Then
$$
 2\ln2\cdot\min(v,w')\le P(v+w')-P(v)-P(w').
$$
After division by $v+w'$ this is the lower chord bound for
$-t\ln t-(1-t)\ln(1-t)$ from $0$ to $1/2$ and from $1/2$
to $1$. The potential decreases by the right side on each
split. A gap newly created by extending the span adds at most
its length times $\ln(U/s)$. Final potentials are nonnegative.
Thus for each $p$, including if there are no such insertions,
$$
 \sum_{i:q_i(p)>B} q_i(p)
 \le H+EU/s+U+\frac{U}{2\ln2}\ln(U/s)
 \le \left(\frac D{4\ln2}+o(1)\right)L\ln H.                 \tag{3}
$$
Indeed $\ln(U/s)=\tfrac12\ln H+O(\ln\ln H)$,
$E/s=o(1)$, and $H=o(L\ln H)$.

The total weight is $(1+o(1))LH$. Equations (2) and (3)
give the stated lower bound for $w$. Since $R\ge w!$,
using $\ln(w!)\ge w\ln w-w$ gives the bound for $\ln R$.
For $c>1.84$ one may check $2^{146}>9^{46}$.

## 3. Window averages

On the same short arc take $h=\lfloor\sqrt{2H/D}\rfloor$.
For each site let $d_i$ divide $y_i$, with $d_i>0$.
On a window $I$ of $h$ consecutive sites,
$$
 \ln\operatorname{lcm}_{i\in I} d_i
 \ge\sum_{i\in I}\ln d_i
       -\sum_{i<j,\ i,j\in I}\ln\gcd(y_i,y_j).
$$
For each prime, pairing a largest exponent in the $d_i$
with all others covers the loss from product to lcm.

Average over the $L+2-h$ windows. At lag $r$ each difference
$u_{i+r}-u_i$ occurs at most $h-r$ times, and an increment of
$u$ appears in at most $r$ such differences. By (1) the mean
subtraction is at most
$$
 \frac U{L+2-h}\sum_{r=1}^{h-1}r(h-r)+E\binom h2
 \le (D+o(1))h^3/6 .
$$
When $\sum_i\ln d_i=(1+o(1))LH$, the mean first term is
$(1+o(1))hH$, since only $O(h)$ sites have multiplicity less
than $h$, each log is at most $H$, and $h=o(L)$. Each window
lcm divides the full lcm. The resulting bound is
$$
 \ln\operatorname{lcm}_{0\le i\le L} d_i
 \ge hH-Dh^3/6-o(H^{3/2})=(b-o(1))H^{3/2}.
$$
Taking $d_i=y_i$ proves the unconditional lcm estimate.

## 4. Applying rational abc at fixed length

Assume rational abc as stated on the card. For fixed degree-one
integral polynomials $f_1,\ldots,f_t$ with distinct roots and
$t\ge2$, we first show that as positive integers $x\to\infty$,
$$
 \ln\operatorname{rad}\left|\prod_{j=1}^t f_j(x)\right|
             \ge(t-1-o(1))\ln x.                             \tag{4}
$$

Map the extreme roots to $0,1$ by a rational affine map.
While the images include an interior value
$r=a/(a+b')$ with positive integers $a,b'$, postcompose with
$$
             z\mapsto\frac{z^a(1-z)^{b'}}{r^a(1-r)^{b'}} .
$$
The map sends the unit interval into itself with both endpoints
going to zero and $r$ going to one. Its derivative can vanish
only at $0,1,r$. Thus each step reduces the number of images
and keeps $0,1$ among them. By the chain rule the resulting
polynomial $F$ has all finite critical values in $\{0,1\}$
and maps every original root there. If $\deg F=d$, the product
$F\cdot(F-1)$ has $d+1$ distinct complex roots. Indeed each
root of multiplicity $m$ absorbs $m-1$ zeros of $F'$ with
multiplicity, accounting for all $d-1$ zeros.

Choose a fixed positive integer $J$ clearing denominators
of $F$. Use $JF(x)+J(1-F(x))=J$, moving negative terms to
the opposite side and dividing out the common divisor,
which divides $J$. For large $x$ no term vanishes and the
largest reduced term has size comparable to $x^d$.
Outside a fixed finite set of primes, the primes in the
three terms divide the value of the squarefree part of
$F\cdot(F-1)$, by factoring over the rationals and clearing
denominators. This part is proportional to $\prod_j f_j$
times an integral polynomial of degree $d+1-t$. The latter
adds at most $(d+1-t)\ln x+O(1)$ to the log radical. By abc
the total log radical is at least
$d\ln x/(1+\epsilon)-O_\epsilon(1)$. Taking the lower limit
after division by $\ln x$, then letting $\epsilon$ decrease
to zero, gives (4).

For either arc length, partition into disjoint groups of $t$
sites, leaving fewer than $t$ at the end. With $x$ the first
site of a group and $A_j$ measured locally, the $j$th site
from index zero, multiplied by $2^{A_j}$, is
$$
           3^j\left(x+\sum_{k<j}2^{A_k}3^{-k-1}\right).
$$
These integral linear polynomials have distinct roots.
If the intervening gaps are at most a fixed integer $B_0$,
only finitely many lists occur, so (4) holds uniformly for
these groups. Removing powers of two costs at most $\ln 2$
in the log radical of the product. The sum of individual log
radicals is at least that log radical. As the sites rise by
at most a factor two per step, the group loses at most
$H+O_t(1)+o(H)$ compared with its sum of log sizes.

There are $O(L/B_0)$ groups with a larger gap by Section 1,
each costing at most $tH$. The remainder costs at most $tH$.
Taking $H\to\infty$ first, then $B_0\to\infty$, then
$t\to\infty$, proves
$$
       \sum_i\ln\operatorname{rad}(y_i)
                =\sum_i\ln y_i-o(LH).                        \tag{5}
$$
On the short arc Section 3 now applies to $d_i=\operatorname{rad}(y_i)$.
The lcm of these integers is $R$.

## 5. Counting primes on the longer arc

Let $L=\lfloor\alpha H\rfloor$ with $\alpha$ as stated.
It suffices to consider $w=O(H)$ since any subsequence
violating the lower bound has this property. For the primes
with $\ln p\le(\ln H)^2$, repeat the cell argument of Section 2
using width $B=H^{1/3}$ and weights $\ln p$ at occurrences.
Their entire contribution to (5) is at most
$$
    O\left((1+U/B)\left(w(\ln H)^2+B^3\right)\right)=o(H^2).
$$
For every other prime the consecutive occurrences have
distance at least $\ln p-E$ by (1). Its contribution is at most
$$
        \ln p+\frac{U\ln p}{\ln p-E}\le H+DL+o(H)
$$
uniformly. On the other hand (5) and Section 1 give a total
at least $LH-\ln(3/2)L^2/2-o(H^2)$. Division proves the bound.

Take $\alpha=5/4$. The inequalities
$\ln2<0.69315$, $\ln(3/2)<0.40547$, and $D<1.50408$
give the stated $0.324$ comparison by substitution.
For example for each $z=2,3/2,9/2$ put $r=(z-1)/(z+1)$.
Sum $2r^j/j$ over odd $j\le39$ and add
$2r^{41}/(41(1-r^2))$ for an upper bound on $\ln z$.
The primes on this arc are included among the cycle primes.
