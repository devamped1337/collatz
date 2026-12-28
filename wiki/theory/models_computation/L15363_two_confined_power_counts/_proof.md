---
name: theory/models_computation/L15363_two_confined_power_counts/_proof
desc: |
  Separate integer differences of disjoint blocks. For Mahler
  words combine three early moments with the strict terminal
  count. For the binary alphabet sum Fourier weights in two
  different residue systems.
created: 2026-12-26T09:42:14Z
updated: 2026-12-26T09:42:14Z
---

# theory/models_computation/L15363_two_confined_power_counts/_proof

***

We prove [[theory/models_computation/L15363_two_confined_power_counts/_index|the two interval bounds]]
using the [[theory/models_computation/L15363_two_confined_power_counts/separation|separation lemma (S)]].
Part (a) uses the left estimate in the proof of
[[theory/models_computation/L14499_coupled_mahler_count/_index|L14499]]
and the modular estimate of
[[theory/models_computation/L15362_terminal_collisions_for_mahler_words/_index|L15362(d)]].
Part (b) uses the
[[theory/models_computation/L15363_two_confined_power_counts/evidence/_index|five rational certificates]]
in Section 4. All discrete norms use counting measure unless
a probability is specified. Write $e(t)=\exp(2\pi i t)$ and
$\|t\|$ for distance to the nearest integer.

## 1. Coding and projections

Use $(p,q)=(3,2)$ in (a) and $(9,8)$ in (b). For a word $w$
of length $u$ with integer letters set
$$
 C(w)=\sum_{i=0}^{u-1} p^{u-1-i}q^i w_i,\qquad
 C(wv)=p^{|v|}C(w)+q^{|w|}C(v).
$$
For a block of length $u$ starting at $s$ in a word of length $N$
define the phase
$$
 \phi_{s,u}(x)=q^s p^{-s-u}x/q^N\bmod1.
$$
Take the inverse modulo $q^N$. Thus the phase of $C$
for a whole word is the sum of the block phases. If
$qM_{i+1}=pM_i-\sigma d_i$ with bits $d_i$, then
$$
 M_0\equiv \sigma p^{-N}C(d)\pmod{q^N}.
 \tag{1}
$$
When $\sigma$ is a unit modulo $q$, the congruence recovers
the first bit from $pM_0\equiv\sigma d_0\bmod q$. Subtract
$\sigma d_0$ from $pM_0$ and divide by $q$ to obtain the
shorter congruence for the next integer. Thus the word fixes
a class and each integer in the class realizes that word
in the recurrence.

In (a) take $M_i=\lfloor\xi(3/2)^i\rfloor$ and
$y_i=2\{\xi(3/2)^i\}$. Successful dates have $0\le y_i<1$.
For two successive such dates,
$$
 2M_{i+1}-3M_i=(3/2)y_i-y_{i+1}
 =\lfloor(3/2)y_i\rfloor=d_i .
$$
Here the middle expression is an integer. Thus $\sigma=-1$
and $d_i=M_i\bmod2$. Every subword is strict, meaning that
iteration of $y\mapsto(3/2)y-\lfloor(3/2)y\rfloor$ from some
$0\le y<1$ gives those letters. Equivalently, backward
iteration from terminal value zero with the specified bits
keeps every value below one, by monotonicity.

In (b) the boundary values $x_i=T_c^{3i}x$ are odd, including
the final one. Set $M_i=(x_i+7c)/2$. The respective blocks
$101,110$ give
$$
 8x_{i+1}=9x_i+(7-2d_i)c,\qquad
 8M_{i+1}=9M_i-cd_i
$$
with $d_i=0,1$ respectively. Conversely $M_i\equiv cd_i\bmod8$
gives these blocks and an odd endpoint. Indeed the corresponding
$x_i$ are $-7c,-5c\bmod16$, and for those representatives the
three subsequent values are $(-10c,-5c,-7c)$ and
$(-7c,-10c,-5c)$ respectively. Changing the input by 16
preserves these parities. This gives (1) with $\sigma=c$.

In either case take $h=\lceil\log_q X\rceil$, $K=N-h$.
For $q^h$ consecutive initial integers $M_0$ each class in
(1) contributes at most one. Their phases $M_0/q^N\bmod1$
are in an arc of length $q^{-K}$. The floors in (a) require
at most one additional integer. In (b) the $M_0$ lie in an
interval of length $X/2$, so $8^h$ consecutive integers
suffice. It remains to bound the number of words in any
such arc, counting phases with multiplier $\sigma$. We work
throughout with $h$ sufficiently large. The finite remaining
lengths cost only a constant, independently of the translate.

We use the following form of Hölder. Suppose each projection
onto a set $P$ of coordinates is injective on a finite set
$\mathcal D$ of tuples. Assign the projections weights
$\theta_P>0$ with sum one and put
$r_j=\sum_{P\ni j}\theta_P>0$. For nonnegative functions $a_j$,
$$
 \begin{aligned}
 \sum_{x\in\mathcal D}\prod_j a_j(x_j)
 &\le \prod_P\left(\sum_{x\in\mathcal D}
              \prod_{j\in P} a_j(x_j)^{1/r_j}\right)^{\theta_P}\\
 &\le \prod_j \|a_j\|_{1/r_j}.
 \end{aligned}
 \tag{2}
$$
Indeed the factors inside the first bound reproduce each
$a_j$ with total power one. Injectivity allows summation over
the full product of the selected coordinate ranges.

## 2. Mahler floors

Write $\alpha=\log_2 3$ and
$$
 n=K=\lfloor5\alpha h/21\rfloor,\quad M=2^n,\quad
 u=\lfloor(1-10^{-8})h/21\rfloor,\quad B=h-21u .
$$
Fix the first $B$ letters in at most $2^B$ ways. Partition the
remaining $21u$ positions before $h$ into blocks of length
$u$. Assign them in turn to groups 1, 2, and 3, seven blocks
per group. Let group 4 be the last $n$ positions. Allow each
block and the last segment any strict word of its length,
ignoring constraints across the cuts.

Sum the negative phases of the blocks in each group. Take
the fractional part, multiply by $M$, and round down to an
index modulo $M$. Group 4 already has an exact integer index
$-3^{-N}C(w)\bmod M$ because its start is $h$. The sum of
the four indices must lie in at most five classes. Indeed the
prefix translates the arc, which has scaled length one, and
the three rounding losses sum to less than three.

Write $F_i(t)$ for the sum of $e(tj/M)$ over group $i$
choices, with their indices $j$ counted with multiplicity.
For a given sum class, orthogonality and Hölder bound the
count by
$$
 M^{-1}\sum_{t\bmod M}\prod_{i=1}^4|F_i(t)|
 \le\prod_{i=1}^4 B_i^{1/4},\qquad
 B_i=M^{-1}\sum_{t\bmod M}|F_i(t)|^4 .
$$
Each $B_i$ counts ordered quadruples with equal pair sums
of indices modulo $M$. For group 4 this is the number $R_n$
of strict quadruples with
$\Delta=C(w_1)+C(w_2)-C(w_3)-C(w_4)$ divisible by $2^n$.
The odd multiplier cancels. By
[[theory/models_computation/L15362_terminal_collisions_for_mahler_words/_index|L15362(d), the strict modular rate]],
$$
 B_4\ll R^n,\qquad R=2.572222258 .
$$
The base $R$ is strictly above the upper endpoint there.

For the earlier groups let $c_u(x)$ count strict quadruples
of length $u$ with integer $\Delta=x$. These counts are
bounded term by term by those for the language $W_{14}$
used in the early estimate. With $P=10100000100100$, the
first fourteen greedy digits at one, it forbids the factors
$P_0\cdots P_{j-1}1$ for $0\le j<14$ with $P_j=0$.
Indeed, starting below one and matching its
initial digits leaves the current value smaller until a
first difference, which can only be downwards. Applying this
at every starting position gives the stated subset. The
[[theory/models_computation/L14499_coupled_mahler_count/_proof|left inequality in (1) of L14499, from (4)]]
therefore gives
$$
 \|c_u\|_{7/2}\ll L^u,\qquad L=267490555/10^8.
$$
This is the estimate for integer differences alone. Its proof
uses the finite witness at modulus $3^5$.

For group $i\le3$ let $s_1,\ldots,s_7$ be the block starts.
Undoing the rounding in the moment gives
$$
 B_i\le\sum_{x\in\mathcal D}\prod_{j=1}^7 c_u(x_j),
$$
where $\mathcal D$ consists of the integer vectors satisfying
$$
 |x_j|\le2\cdot3^u,\qquad
 \left\|\sum_{j=1}^7\phi_{s_j,u}(x_j)\right\|\le 2/M .
$$
Here $0\le C(w)<3^u$, and each side of a pair sum loses
less than two index units.

Any two coordinates determine the vector in $\mathcal D$.
Subtract two vectors agreeing there. Apply (S) to the five
remaining intervals with $K=n$. The differences are bounded
by $4\cdot3^u$ and the phase distance by $4/M$. The product
margin in base two is
$$
 n-5\alpha u\ge 5\alpha B/21-1 .
$$
The initial unused length is at least $B$. Consecutive starts
and consecutive ends within the group differ by at least $3u$,
and the final start is at least $u+n$ before $N$. Thus both
local margins in (S) are at least
$$
 \min\{\alpha B,(3-\alpha)u,n-(\alpha-1)u\}.
$$
All margins are bounded below by positive multiples of $h$
eventually. This proves injectivity. With equal weights on
the 21 pairs, each position occurs six times, so (2) gives
$B_i\le\|c_u\|_{7/2}^7$.

The count of floors is therefore
$$
 \ll 1+2^B L^{21u/4} R^{n/4}.
$$
The second term has base-two logarithm bounded above by
$(10^{-8}+\gamma)h+O(1)$, where
$$
 \gamma=\tfrac14\left(\log_2 L+
             \tfrac{5\alpha}{21}\log_2 R\right)<0.483462950.
$$
The scalar inequality is checked in the local evidence.
As $h<\log_2 X+1$, this gives (a) at the finite deadline.

At infinite depth the initial floor fixes all successive
floors. The real is their limit after scaling at each date
$i$ by $(2/3)^i$. In particular floor zero would give zero.
Thus the same count applies to the reals, which are at least
one. For $s=0.483463$ and small $\delta>0$, put
$Y=\delta^{-1/(1+s)}$. There are $O(Y^s)$ reciprocals of
solutions up to $Y$, and the rest with zero lie in $[0,1/Y]$.
This costs $O(1+1/(Y\delta))$ further intervals of length
$\delta$. The upper box dimension is at most $s/(1+s)$.

## 3. From the binary count to weighted arcs

Now $(p,q)=(9,8)$. Write $T=8^K$ and define
$$
 \Psi_T(t)=\left|T^{-1}\sum_{l=0}^{T-1}e(lt)\right|^2
 =\sum_{|f|<T}\mu_T(f)e(ft),\qquad
 \mu_T(f)=\frac{1-|f|/T}{T}.
$$
The weights sum to one. The geometric sum and the bounds
$2y\le\sin(\pi y)\le\pi y$ for $0\le y\le1/2$ give
$$
 \Psi_T(t)\le\min\{1,(2T\|t\|)^{-2}\},\qquad
 \Psi_T(t)\ge4/\pi^2\quad(\|t\|\le1/(2T)).
$$
Use the lower bound at the difference from the center of the
target arc. Expanding and summing over all binary choices,
each bit contributes $1+e(fc\phi_{i,1}(1))$. Thus the count
is bounded by a constant times
$$
 2^N\sum_{|f|<T}\mu_T(f)
          \prod_{i<N}|\cos(\pi f c\phi_{i,1}(1))|.
 \tag{3}
$$

Use the card's $\lambda,D$ and set
$$
 \ell=\log_8 9<\lambda,\qquad r=8/35,\qquad
 u=\frac1{\lambda(1-r)},\qquad
 v_i=\frac{\lambda^{i-1}}{\lambda+\lambda^2+\lambda^3}
 \quad(1\le i\le4).
$$
Then $D=2u+\sum_i v_i$ and
$$
 \lambda\sum_{j<i}v_j+\sum_{j>i}v_j=1
 \quad(1\le i\le4).
 \tag{4}
$$
Indeed this holds for $i=1$, and increasing $i$ by one adds
$\lambda v_i-v_{i+1}=0$. Take $\epsilon=10^{-6}$ and
$$
 m=35\lfloor(1-\epsilon)uK/35\rfloor,\qquad
 n_i=\lfloor(1-\epsilon)v_i K\rfloor,\qquad n=\sum_i n_i .
$$
Use two consecutive blocks of length $m$ followed by one of
length $n$, ending at $N$. Since $K=\lfloor h/(D-1)\rfloor$,
the unused prefix has length
$N-2m-n=\epsilon DK+O(1)$. Also $n>K$ by a positive multiple
of $K$ eventually, as $\sum_i v_i>1.29$.

Delete the prefix factors in (3), which are at most one.
Use Hölder for the probability $\mu_T$ with exponents
$P_0=40/13$ on both middle blocks and $P_1=20/7$ on the last,
so $2/P_0+1/P_1=1$. It suffices to estimate the three moments
$$
 \sum_f\mu_T(f)\prod_{i\text{ in the block}}
             |\cos(\pi f c\phi_{i,1}(1))|^P .
 \tag{5}
$$

For each $P$, Section 4 supplies a trigonometric polynomial
of degree 96 majorizing $|\cos(\pi t)|^P$, with coefficient
magnitudes bounded by $c_P(j)$ for $-96\le j\le96$.
Replace each factor by that nonnegative polynomial.
Expand with its signed coefficients and **first** sum over
$f$. The resulting kernel is nonnegative. We can now take
absolute values of the coefficients. If the block is split
into consecutive pieces of lengths $u_j$ at starts $s_j$,
the kernel at a tuple of signed frequency words $w_j$ is
$$
 \Psi_T\left(c\sum_j\phi_{s_j,u_j}(C(w_j))\right).
$$
The weight bound is the product of $c_P$ over all letters.
Partition the circle into arcs of length $1/T$ starting at
zero. The sum of the suprema of $\Psi_T$ over the arcs is
bounded absolutely, by the inverse square estimate. Thus
(5) is at most a constant times the largest total weight
for which the displayed argument belongs to a single arc.

## 4. Coefficient bounds and residue norms

**Majorant.** For $2<P<4$ let $I_P=\int_0^1|\cos(\pi t)|^P\,dt$.
The Fourier coefficients of the integrand are $I_P A_{|j|}$,
where
$$
 A_0=1,\qquad A_{j+1}=A_j\frac{P-2j}{P+2j+2}.
$$
To see this, integrate the derivative of
$\cos^{P+1} t\,\sin((2j+1)t)$ from $-\pi/2$ to $\pi/2$.
The boundary terms vanish. The product formulas leave
$2j-P$ times the cosine integral at $2j$ plus $2j+P+2$
times the one at $2j+2$, up to a common factor. For $j\ge2$,
$$
 \sum_{l\ge j}|A_l|=|A_j|(2j+P)/(2P).
$$
The right side decreases by $|A_j|$ per step and tends to
zero since the successive ratios are $1-2P/(2j+P)$.
The absolutely convergent series gives the function. Indeed
convolving with $T\Psi_T$, of integral one and with mass
tending to zero off every neighborhood of zero, recovers
the continuous function in the limit and gives the same
limit for the series. Truncate at $|j|\le96$ and add
$I_P |A_{97}|(194+P)/P$ to the constant. This covers both
tails at every point.

For a rational upper bound on $I_P$, put $a_0=b_0=1$ and
$$
 a_j=a_{j-1}(j-1-P/2)/j,\qquad b_j=b_{j-1}(2j-1)/(2j).
$$
These are the coefficients of $(1-t)^{P/2}$ and the
integrals of $\sin^{2j}(\pi t)$ over $[0,1]$, respectively,
by the binomial series and integration by parts. The $a_j$
are positive from $j=2$ on, so passage to $t=1$ by monotone
convergence after the linear term gives $\sum a_j=0$.
Apply the series with argument $\sin^2(\pi t)$ and use
$b_j\le b_{320}$ on the tail. Then
$$
 I_P\le I_P^*=\sum_{j=0}^{320}a_j b_j
                  -b_{320}\sum_{j=0}^{320}a_j .
$$
Let $Q=10^{15}$. To obtain $c_P(j)$ round $I_P^*|A_{|j|}|$
up to multiples of $1/Q$, adding at zero a separately
rounded $I_P^*|A_{97}|(194+P)/P$. Only the coefficient
magnitudes after the frequency sum use this rounding.

**Residue norms.** For length $l$ let $S_l^{(b,P)}$ sum the
product weights over signed words with each given value of
$C(w)\bmod b^l$. The following are the bounds used in (5).
Each row asserts $\|S_l^{(b,P)}\|_k\ll L_i^l$.

| $i$ | $b$ | $P$ | $k$ | $10^{10}L_i$ |
|---|---|---|---|---|
| 0 | 9 | $40/13$ | $35/8$ | 4397615654 |
| 1 | 8 | $20/7$ | $130/35$ | 4628789488 |
| 2 | 8 | $20/7$ | $130/33$ | 4582248899 |
| 3 | 8 | $20/7$ | $130/32$ | 4560251947 |
| 4 | 8 | $20/7$ | $130/30$ | 4518939781 |

Set $a=17-b$, $M=b^3$. Multiplying $C(w)$ by the unit
$a^{1-l}$ permutes the residue classes and gives the sum
$\sum_{i<l}j_i(b/a)^i$ with letters read from the right for
$b=9$ and from the left for $b=8$. Write $F_l(z)$ for the
resulting weight array. For $l\ge3$ let $H_l(w)$ be its
$k$-norm over $z\equiv w\bmod M$. Then $H_{l+1}\le\mathcal T H_l$
coordinatewise, with
$$
 (\mathcal T V)(w)=\left\|
 \left(\sum_{j\equiv w\bmod b}
 c_P(j)V\left(\frac{a(w+tM-j)}b\bmod M\right)
 \right)_{0\le t<b}\right\|_k .
 \tag{6}
$$
Indeed, split the parent lifts by $z\equiv w+tM\bmod bM$.
After the first letter $j$ the argument $a(z-j)/b$ runs
bijectively through the indicated child lifts modulo $b^l$,
as $a$ is a unit. Apply the triangle inequality for each $t$,
then take the norm across $t$. Any positive vector with
$\mathcal T V\le L_i V$ bounds $H_3$ up to a constant and
hence $H_l$ up to that constant times $L_i^{l-3}$, by
monotonicity and homogeneity. Taking the norm over the fixed
$M$ classes and absorbing $l<3$ proves the row.

**Integer certificates.** Here are the construction and the
exact test in the [[theory/models_computation/L15363_two_confined_power_counts/evidence/_index|local evidence]].
Write $k=A/B$ in lowest terms. For integer $V$ let $S_t$ be
the inner sum in (6) multiplied by $Q$, at coordinate $w$.
Start all entries at $Q$. Perform seven updates, each using
$$
 W(w)=\left\lfloor\left(\sum_t\lfloor S_t^k\rfloor\right)^{1/k}
       \right\rfloor,\qquad
 V_{\rm next}(w)=1+\lfloor QW(w)/W(0)\rfloor .
$$
Each residue has a positive-weight letter and the sums
at zero are positive. The updates only select a vector.
For the resulting $V$, put $H=Q L_i V(w)$, an integer, and
$r_t=1+\lfloor Q(S_t/H)^k\rfloor$. The finite tests at
every $w$ are
$$
 r_t^B H^A>Q^B S_t^A\quad(0\le t<b),\qquad
 \sum_t r_t<Q .
$$
These give $\sum_t(S_t/H)^k<1$ and hence the required bound.
Each floor can be computed by comparing integer powers after
clearing denominators. Each vector has $9^3$ or $8^3$ entries,
irrespective of the word length.

## 5. The binary projections

Fix an arc of length $8^{-K}$ in the reduction of (5).
For each piece of length $l$ group the values of $C(w)$
by residue modulo $b^l$. In each occupied class choose one
integer value at random in proportion to its total weight
and assign it the full class weight. Make the choices
independently between pieces. For each tuple of classes the
expected weight counted in the arc is exactly the original
contribution, by independence. It suffices to bound the
weight there for every fixed choice of representatives.

Within a run of adjacent pieces, the aggregate $C$ value
determines every representative. For $b=9$ reduce modulo
$9^l$ where $l$ is the length of the last piece. By the
concatenation formula the last value is multiplied by a
unit, so equality of residues gives equality of that chosen
value. Subtract and divide, continuing from the right.
For $b=8$ the same argument reads from the left, now with
powers of nine as units. In this case congruence modulo
$8^l$ for the total length $l$ already suffices.

We use (S) with $p=9,q=8$. Its positive margin parameter is
independent of the odd offset $c$. For differences on pieces
of total contiguous length $l$ we have
$$
 |c(C(w)-C(w'))|\le 192|c|(9^l-8^l).
$$
Thus the size constant in (S) may depend on $c$ and is
uniform in the representatives.

**Either middle block.** Use 35 pieces of length $m/35$
and $b=9$. Projection onto any eight cyclically consecutive
pieces is injective on the set in the arc. Indeed, subtract
two tuples agreeing on those pieces. The remaining positions
are one or two ordinary intervals of total length $(1-r)m$.
Combine the differences in each interval into an integer
$x_j$ including the factor $c$. Their phase sum has distance
at most $8^{-K}$ from an integer.

In base-eight logs the product margin is
$$
 K-\ell(1-r)m\ge\epsilon K .
$$
The first interval starts after at least $\epsilon DK+O(1)$
digits. For successive intervals the gap from the previous
end to the next start is $rm$ when there are two.
Each end difference minus the current length
equals the gap before the interval,
counting from zero at the first. This gives the powers of
nine in (S). For the powers of eight we need each gap after
an interval of length $l$ to exceed $(\ell-1)l$ by a positive
multiple of $h$. The interior gap suffices as $r>\ell-1$,
and the final gap is at least $n>K$, while
$(\ell-1)m\le(\lambda-1)uK<K/10$. All these margins grow
linearly in $h$. Thus (S) makes each $x_j$ zero, and reading
from the right recovers the representatives.

Each of the 35 cyclic windows has weight $1/35$, with
eight windows per position. Applying (2) and Section 4
bounds the middle moment by
$$
 \ll \|S_{m/35}^{(9,P_0)}\|_{35/8}^{35}\ll L_0^m .
$$

**Last block.** Take the four pieces of lengths $n_i$
with $b=8$. Each singleton projection is injective.
To prove this, let two tuples in the arc agree on the
piece of length $G=n_i$. Let $a=N-n$ be the start of the
last block, $U=\sum_{j<i}n_j$ and $V=\sum_{j>i}n_j$.
Then $n=U+G+V$. The phase difference is $z/8^n\bmod1$
with $|z|\le8^{n-K}$. For the two full last-block words
$w,w'$ representing the tuples, we have
$$
 z\equiv c\,9^{-a-n}(C(w)-C(w'))\pmod{8^n}.
$$
The representatives agree in the known piece, and the
suffix term is divisible by $8^{U+G}$. Hence
$$
 9^{a+U}z\equiv x\pmod{8^{U+G}},
$$
where $x$ is $c$ times the difference of the two aggregate
prefix values of length $U$.

If $U>0$, use (S) at the shorter total length $a+U+G$,
with one interval starting at $a$ of length $U$ and
with budget $K-V$. Indeed the phase of $x$ at this modulus
has distance at most
$|z|/8^{U+G}\le8^{-(K-V)}$. By (4),
$$
 K-V-\ell U\ge\epsilon K,\qquad
 U+G-\ell U=n-K+(K-V-\ell U).
$$
Thus the budget is positive and below $U+G$, both displayed
margins are linear, and $a$ gives the initial gap. We get
$x=0$, also true for an empty prefix. It follows that
$8^{U+G}\mid z$. Since $V<K$, we have $|z|<8^{U+G}$, so
$z=0$. The odd multiplier cancels modulo $8^n$. Reading
from the left determines the four representatives.

With weights $(w_1,w_2,w_3,w_4)=(35,33,32,30)/130$ on
these singleton projections, (2) bounds the final moment by
$$
 \ll\prod_{i=1}^4\|S_{n_i}^{(8,P_1)}\|_{1/w_i}
 \ll\prod_{i=1}^4 L_i^{n_i}.
$$
The estimates hold after averaging over representatives
and summing the arcs with the kernel bounds in Section 3.

## 6. Exponents and limits of uniformity

Combining (3) and the three moment bounds gives the count
$$
 \ll_c 2^N L_0^{2m/P_0}\prod_{i=1}^4 L_i^{n_i/P_1}.
$$
Put
$$
 A=\frac{2u}{P_0}\log_2 L_0+
        \sum_{i=1}^4\frac{v_i}{P_1}\log_2 L_i .
$$
The binary logarithm of the right side without the constant
is $K(D+(1-\epsilon)A)+O(1)$. As
$\log_2 X=3(D-1)K+O(1)$, the exponent is
$$
 \frac{D+(1-\epsilon)A}{3(D-1)}<0.277801 .
$$
This proves (b), including the versions without a final
parity test since the first symbol of another triple is odd.
Also $N/h\le D/(D-1)<7/5$. For (a) use
$1+5\alpha/21<7/5$. The logarithms in the proof can all be
enclosed rationally. For $t=(x-1)/(x+1)$, $x>0$, truncate
$2\sum_{j\ge0} t^{2j+1}/(2j+1)$ for $\log x$ before $j=m$.
The error is at most
$2|t|^{2m+1}/((2m+1)(1-t^2))$ by the geometric series.

Finally take $X=8^h$ with $h$ a large integer, let
$j=\lfloor(h-1)/\ell\rfloor$ and choose $c=9^j$. Use all
$j$-bit prefixes $v$, completing each to length $N$ by zeros.
Equation (1) reduces to $M_0\equiv C(v)\bmod8^N$.
The $2^j$ values are distinct and lie in $[0,9^j)$, since
the sum of the coefficients is $9^j-8^j$. Translate them
all by the same sufficiently large multiple of $8^N$.
The starts $x=2M_0-7c$ are then positive, pass the test
with odd endpoint, and fit in an interval of length $X$
since $9^j\le X/8$. As $2^j$ is comparable to
$X^{1/\log_2 9}$ and $1/\log_2 9>0.277801$, the constant
cannot be uniform in $c$.
