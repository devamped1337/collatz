---
name: theory/g0_cycles/L16055_paired_paths_in_translated_intervals/_proof
desc: |
  Bound fourth moments of rational block translations at four
  relative 3-adic valuations. Separate short binary projections
  by the Subspace Theorem and iterate on interval length after
  any large contraction.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g0_cycles/L16055_paired_paths_in_translated_intervals/_proof

***

For [L16055](_index.md) we use the two-variable rational Subspace
Theorem. Only the final spread estimate uses L14700(a).
Write $\log=\log_2$.

## 1. A partial injection on integers

An odd return of exponent $g$ sends $x$ to $(3x+1)/2^g$.
The blocks $1^j22$, $0\le j\le2$, act respectively by
$$
 (9x+7)/16,\qquad (27x+23)/32,\qquad (81x+73)/64.
$$
An odd output after two returns of exponent two is $1\bmod18$
by the first formula modulo nine and oddness. At these boundaries
write $x=18z+1$. Substitution gives
$$
 F_j(z)=\frac{3^{2+j}z+t_j}{2^{4+j}},\qquad
 (t_0,t_1,t_2)=(0,1,5).
$$
Allow any step with nonnegative integral input and integral output.
Solving the three congruences gives respective input classes
$0\bmod16$, $13\bmod32$, $11\bmod64$. They are disjoint.
Outputs are respectively $0\bmod9$, $11\bmod27$, $14\bmod81$.
These too are disjoint, even modulo nine. Thus we have a partial
map $F$ which is injective, as is each fixed iterate.

For a word $W$ of $n$ letters with sum $J$ put
$$
 a=4n+J,\quad k=2n+J,\quad P=2^a,\quad Q=3^k,\quad
 d_W=k\log3-a,\quad F_W(z)=(Qz+\tau_W)/P.
$$
We use word subscripts as needed. Chronological concatenation gives
$\tau_{UV}=Q_V\tau_U+P_U\tau_V$. On all dyadic rationals the
outputs of the three final maps have distinct residues $0,2,5$
modulo nine. Consequently the $3^n$ rationals
$r_W=F_W(0)=\tau_W/P_W$ are distinct by peeling off final letters.

## 2. Fourth moments at four relative valuations

Fix $t>0$. Give each $r_W$ for $n$ letters mass $t^J$ to form
$\nu_n$, with $\nu_0$ unit mass at zero. For $0\le l\le3$ let
$R_l(n,m)$ be the supremum over rational $u$ with $v_3(u)=0$
of the mass of
$$
 x-x'=3^l u(y-y')
$$
in $\nu_n^2\times\nu_m^2$, where powers denote product measures.
We show
$$
 R_l(n,m)\le 2 C_l K^{n+m},\qquad (C_0,C_1,C_2,C_3)=(1,A,B,C)
 \tag{1}
$$
for each row. The last column bounds $\sqrt{AB}$ from above.

| $t$ | $K$ | $A$ | $B$ | $C$ | $r$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 1.748 | 14.6816 | .75176 | .61695 | .73744 | .68103 |
| 1.581 | 10.8280 | .76046 | .63350 | .73994 | .69409 |
| 1.428 | 8.0975 | .76711 | .65111 | .74058 | .70674 |
| 1.288 | 6.1557 | .77066 | .66956 | .73932 | .71834 |

If either length is zero, the mass is $(1+t^2+t^4)^{n+m}$
by distinctness. In each row $K>1+t^2+t^4$ and $2C_l\ge1$.
By Cauchy–Schwarz on the masses of each difference,
$R_0(n,m)\le\sqrt{R_0(n,n)R_0(m,m)}$, and the supremum at
equal lengths is attained with $u=1$.

For $l=0$, $n=m>0$, write $x+y'=x'+y$. The six nonzero ordered
differences of $0,2,5$ modulo nine are distinct. Thus the two
sides have the same multiset of last letters. If all four
letters agree, removing them leaves an equality of differences
at valuation zero. Otherwise match the equal letters across
the equality and cancel their translations. The new differences
have multiplier ratio of valuation $|i-j|$ up to interchanging
the pairs, for two distinct letters $i,j$. There are four
arrangements per unordered pair, with mass $t^{2i+2j}$ each.
Using (1) for lengths $n-1,m-1$, it suffices that
$$
 1+t^4+t^8+4(t^2+t^6)A+4t^4B\le K^2. \tag{2}
$$

At $l=2,3$ and positive lengths, the congruence modulo nine
forces equal last letters $j$ on $x,x'$. Their removal changes
$l$ to $|l-2-j|$ after a possible exchange of the two sides.
The rational unit can change. The sum of lengths drops by one,
so the required inequalities are
$$
 1+t^2 A+t^4 B\le KB,\qquad A+t^2+t^4 A\le KC. \tag{3}
$$

At $l=1$, the equal-letter case similarly costs
$A+t^2B+t^4C$ in units of $2K^{n+m-1}$. Unequal letters on
$x,x'$ must be $1,2$ in some order by reduction modulo three.
For dyadic $v,w$,
$$
 \frac{F_1(v)-F_2(w)}3=\frac{18v-27w-1}{64}
 \equiv-1/64\pmod9.
$$
Hence $y,y'$ have last letters $0,i$ for $i=1$ or 2. For each
order on the left, the residue after division by three fixes
the order and $i$ on the right, if possible. Indeed $u$ times
the four classes $\pm2,\pm5$ gives four distinct classes modulo
nine. Reversing both orders preserves $i$. Thus the branch has
weight $2t^{3+i}$ for **one** $i$ at fixed $u$.

After these four letters are removed, the coefficients of the
four remaining variables have valuations $3,4$ from the left,
and $3,3+i$ from the right. Combine the first left variable
with the second right variable and the second left with the
first right, ordered by valuation within each side. The two
linear combinations must agree up to a fixed translation.
By Cauchy–Schwarz their matching mass is at most
$$
 \sqrt{R_i(n-1,m-1) R_1(m-1,n-1)}.
$$
Indeed the squared norm of each mass function counts two
independent copies of that combination with equal value.
Subtracting the copies and placing the lower valuation first
gives lengths $n-1,m-1$ in the first comparison and $m-1,n-1$
in the second. Both exponents of $K$ in (1) are $n+m-2$.
It suffices that
$$
 A+t^2 B+t^4 C+\frac{2t^3}K\max(tA,t^2r)\le KA. \tag{4}
$$

All four rows satisfy (2)–(4) by rational substitution. To order
the induction, suppose the zero-valuation equal-length estimates
hold for lengths below $L$. Cauchy–Schwarz gives the remaining
zero-valuation estimates in that square. For $l>0$ induct on
$n+m$ within the square using (3)–(4). Now (2) gives the
zero-valuation estimate at $(L,L)$. Starting with length zero
proves (1).

## 3. Removing prefixes with a large contraction

Let $N(m)$ count the most nonnegative integer starts in any
real interval of length $2^m$ admitting $20000m$ steps of $F$,
for integer $m\ge1$. Write $\epsilon=1/20000$, $b=m/3$.
Cut four successive pieces $W_i$, each ending when its own
$a_i$ first reaches $b$. Then $b\le a_i<b+6$. For large $m$
the total number of letters is below $0.4m$, since each costs
at least four. Write $D_i=\sum_{j\le i}d_{W_j}$ and $D_0=0$.

For one letter the drift per unit of $a$ is at most
$4(\log3)/6-1<.057$. The affine translation in any prefix
through these four pieces is $O(m2^{.057(4b+24)})$. Indeed
each one-step translation is below one and multiplies by the
linear part of the suffix following it.

Discard each start having a prefix $W$ in those pieces, measured
from the start, with $d_W<-\epsilon m$. Group such prefixes by
length and letter sum. Each group shares one slope, so even
for a translated starting interval all images lie in one
interval of length at most
$$
 2^{(1-\epsilon)m}+O(m2^{.057(4b+24)})\le 2^{m'},
 \qquad m'=\lceil(1-\epsilon)m\rceil+1.
$$
The images are distinct within a group by injectivity of the
fixed iterate. At least $20000m-0.4m\ge20000m'$ steps remain
for large $m$. There are $O(m^2)$ groups. This costs at most
$O(m^2)N(m')$ starts.

Group the rest by length $n_i$ and letter sum $J_i$ of each
piece, giving $O(m^8)$ groups. In one group $D_i\ge-\epsilon m$,
and any suffix in piece $i$ has drift at most $D_i+\epsilon m$
by subtraction of the preceding prefix drift. The same
translation estimate, now within a piece, gives
$$
 0\le \tau_i\ll m2^{b+D_i+\epsilon m}. \tag{5}
$$
Use as each list all words of the required type obeying (5)
with the absolute implied constant just obtained. Taking their
product can only enlarge the count.

## 4. A separation bound independent of the interval location

Set $H_i=\sum_{j=i}^4a_j$, $L_i=\sum_{j=1}^ik_j$. Define
a phase modulo one for any integer $v$ by
$$
 \phi_i(v)=\frac{(-v\,3^{-L_i}\bmod 2^{H_i})}{2^{H_i}},
$$
using a modular inverse. Successive substitution, eliminating
the terminal value modulo $2^{H_1}$, gives
$z/2^{H_1}\equiv\sum_i\phi_i(\tau_i)\pmod1$. Thus a tuple
determines at most one start, since $H_1\ge4b>m$. The sum of
the four phases must lie in an arc of length at most $2^{-b}$.

Fix $C_*>0$. In any arc of length $C_*2^{-b}$ the phases
$\phi_i(v)$ of **distinct integer differences** $v$ of two
allowed carries come from at most
$$
 2^{D_i+\epsilon m+\epsilon m\,\mathbf1_{i=1}+o(m)} \tag{6}
$$
such differences. To see this, fix $0<\delta<1/10$ and cut
their range in (5) into intervals of length
$2^{b-\epsilon m\,\mathbf1_{i=1}-\delta m}$. Two distinct
differences in one interval landing on the arc give their
nonzero difference $w$ and integers $u,v'$ with
$$
 3^{L_i}u=2^{H_i}v'+w,\qquad |u|\le C_*2^{H_i-b}.
$$
Here $u$ is a signed representative of the phase separation
in modulus units, with sign chosen for the displayed relation.
It cannot vanish since $|w|<2^{H_i}$. Also $v'\ne0$, since
$L_i\log3=\sum_{j\le i}a_j+D_i\ge ib-\epsilon m$ and
$|w|<3^{L_i}$.

Use the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
in dimension two. For fixed independent rational forms at each
of finitely many places including infinity, a product of all
the local absolute values at most a fixed negative power of
the largest absolute coordinate puts the nonzero integer vectors
on finitely many rational lines. Take $(X,Y)=(3^{L_i}u,w)$,
coordinate forms at infinity and three, and $X-Y,Y$ at two.
With $|p|_p=1/p$ the product is at most
$$
 |X|\,|w|\,3^{-L_i}2^{-H_i}
 \le C_*2^{-\delta m}.
$$
The height is at most $2^{O(m)}$, so a fixed positive exponent
works for each fixed $\delta$. The lines cannot contain such
vectors for arbitrarily large $m$ since $|X-Y|\ge2^{H_i}$
and $0<|Y/X|\to0$ uniformly. This proves the separation.
Counting the intervals costs an extra $\delta m+O(\log m)$
in the exponent of (6). Taking $\delta$ arbitrarily small
gives (6), uniformly over types and arcs.

## 5. Counting projected sums

Round the phases down to bins $\lfloor M\phi_i\rfloor$
in $\mathbb Z/M\mathbb Z$, $M=\lfloor2^b\rfloor$. Only
$O(1)$ bin sums occur for starts in the interval. For each
piece let $E_i$ count ordered quadruples from its list with
equal bin differences. For one fixed bin sum the number of
tuples is at most $\prod_i E_i^{1/4}$. Indeed apply
Cauchy–Schwarz to the two pair-sum counts. Each squared
norm counts a pair of equal sums, hence is the inner product
of the two corresponding difference counts, bounded by
$\sqrt{E_i E_j}$ for the appropriate pair.

For a fixed bin difference the possible carry differences
have phases on an arc of length at most $2/M$. By (6) and
Cauchy–Schwarz, the squared count for this bin difference
is bounded by the factor in (6) times the sum of squares of
counts split by integer difference. Summing over bins costs
nothing further, since for each integer difference the sum
of the squared parts is at most the squared total. At fixed
$P_i$, equal carry differences are equal differences of the
rationals $r_W$. The weight of each quadruple is $t_i^{4J_i}$.
Use row $i$ of (1), obtaining
$$
 E_i\le 2^{D_i+\epsilon m+\epsilon m\,\mathbf1_{i=1}+o(m)}
          2K_i^{2n_i}t_i^{-4J_i}. \tag{7}
$$

Write $n_i(\log K_i)/2-J_i\log t_i=h_i a_i-c_i(D_i-D_{i-1})$.
Matching the coefficients of $n_i,J_i$ gives
$$
 c_i=\frac{\tfrac12\ln K_i+4\ln t_i}{2\ln3},\qquad
 h_i=\frac{\tfrac12\ln K_i+2\ln t_i}{2\ln2}-c_i .
$$
The following are strict lower bounds, each within $10^{-6}$.

| $i$ | $h_i$ | $c_i$ |
| ---: | ---: | ---: |
| 1 | .146641 | 1.628047 |
| 2 | .144048 | 1.375962 |
| 3 | .143820 | 1.124544 |
| 4 | .146304 | .874308 |

These comparisons use only rational arithmetic. For each
argument $x>1$, set $z=(x-1)/(x+1)$ and sum
$2z^j/j$ for odd $1\le j<121$. The remainder by geometric
summation is between zero and $2z^{121}/(121(1-z^2))$.
The [arithmetic checks](evidence/_index.md) implement the
bounds and (2)–(4).

Put $c_5=0$. Every $1/4-c_i+c_{i+1}$ is negative. By (7)
the logarithm of the tuple count, for each nonempty group
of surviving starts, is at most
$$
 \frac m3\sum_i h_i+\sum_i(1/4-c_i+c_{i+1})D_i
       +\tfrac54\epsilon m+o(m)
 \le \left(\frac{.580817}{3}
        +\frac{1.628048+.25}{20000}\right)m+o(m).
$$
The coefficient is strictly below $s=31/160$. The polynomial
number of groups therefore gives at most $2^{(s-\xi)m}$
surviving starts for some fixed $\xi>0$ and large $m$.
In the recurrence
$$
 N(m)\le O(m^2)N(m')+2^{(s-\xi)m}
$$
we have $m-m'\ge\epsilon m-2$. Thus $N(m)\ll2^{sm}$ by
induction. After division by $2^{sm}$ the first coefficient
is eventually below $1/2$, and the finitely many smaller
values are bounded by the ordinary interval counts.

## 6. Ordinary paths and cycles

Take $m=\lceil\log X\rceil$. On each of the three first
blocks the image in coordinate $z$ lies in one interval of
length at most $X$, since all three slopes on $x$ are below
18. Each is injective. The remaining $20000m$ blocks give
the claimed count by $N(m)$. All forward-infinite starts
qualify. On a finite path only $O(\log X)$ last boundaries
can lack sufficient future. This gives the same bound on
distinct boundary values. Applying it to an interval covering
$B$ distinct boundaries gives range $\gg B^{1/s}$ for $B\ge2$,
using that two distinct integers have range at least one.
Boundaries in one least cycle lap and those on an escaping
path are distinct by determinism.

For the additional cycle assertion let $u,v$ be the minimum
and maximum odd sites and let $k,a$ be the numbers of odd
steps and halvings in the lap. Then $2B\le k\le4B$. A site
is at least $(3/4)^4$ times the preceding boundary, since
there are at most four steps, each with multiplier at least
$3/4$. Therefore at most $O(Y^s)$ odd sites lie below any
$Y\ge1$. Summing reciprocals in dyadic ranges from $u$
upwards gives $O(u^{s-1})$ since $s<1$. On the inputs of
[[theory/g0_cycles/L14700_two_sided_log_bound/_index|L14700(a)]],
multiplication around the lap now gives
$$
 2^{-53} k^{-79/19}<a\ln 2-k\ln 3
   =\sum_{x\ {\rm odd\ in\ the\ lap}}\ln(1+1/(3x))
   \ll u^{s-1}.
$$
It follows that $u\ll B^{12640/2451}$. As $v\gg B^{160/31}$,
the ratio is $\gg B^{320/75981}$.
