---
name: theory/models_computation/L15574_joint_norm_bound_for_mahler_floors/_proof
desc: |
  Estimate a fourth moment by pairing lists twice on each
  of two sides. Combine the resulting six box norms in
  one calculation with eight ternary digits.
created: 2026-12-26T19:28:31Z
updated: 2026-12-26T19:28:31Z
---

# theory/models_computation/L15574_joint_norm_bound_for_mahler_floors/_proof

***

We prove the
[[theory/models_computation/L15574_joint_norm_bound_for_mahler_floors/_index|interval count]].
The first two sections reduce it to a weighted sum on lists
of integers. Sections 3 to 5 bound this sum on the integers
and on finite abelian groups. Sections 6 and 7 use the
specific weights and finish the count. Norms and sums on
discrete groups use counting measure. All weights have
finite support and are nonnegative unless indicated otherwise.

## 1. Four groups of words

Put $\beta=3/2$. On successive successful dates let
$g_i=\lfloor\beta^i\xi\rfloor$ and $y_i=2\{\beta^i\xi\}$.
Then $0\le y_i<1$ and
$$
 2g_{i+1}-3g_i=\beta y_i-y_{i+1}
 =\lfloor\beta y_i\rfloor=d_i=g_i\bmod 2 .
$$
Thus all bits are determined by the initial floor.
Let $\mathcal A_u$ consist of binary words of length $u$ for which
backward iteration $y_i=(d_i+y_{i+1})/\beta$ from $y_u=0$
keeps every $y_i<1$. Every block of a successful word belongs
to this language, by monotonicity. For integer letters put
$$
 C_u(d)=\sum_{i=0}^{u-1}3^{u-1-i}2^i d_i .
$$
After $l$ steps we have $g_0\equiv-3^{-l}C_l(d)\bmod 2^l$.
A block of length $u$ at position $s$ contributes $-\phi_{s,u}(x)$ to
$g_0/2^l$ modulo one, where
$$
 \phi_{s,u}(x)=2^s3^{-s-u}x/2^l\bmod1,\qquad x=C_u(d).
$$
Here the block indices in $C_u$ start again at zero and the
inverse is taken modulo $2^l$.

Fix $m=10000$ and use
$$
 \begin{aligned}
 n&=244m,\qquad r=80m,\qquad \alpha=\log_2 3,\\
 H&=(3n+1)u,\qquad K=\lceil((n-r)\alpha+1)u\rceil,\\
 l&=H+K,\qquad D=2^K .
 \end{aligned}                                                     \tag{1}
$$
Choose the least positive integer $u$ with $2^H\ge X+2$.
Section 7 checks that $l$ is within the deadline for all
sufficiently large $X$. The possible floors are covered by
$2^H$ consecutive integers, so each word contributes at most
one floor. Their scaled residues $g_0/2^l$ must lie in an arc
of length $1/D$.

Fix the initial $u$ digits in at most $2^u$ ways. Distribute
the next $3n$ blocks of length $u$ cyclically to three groups.
Use the last $K$ bits as a fourth group. Enlarge the choices
to independent words in $\mathcal A_u$ on each early block
and in $\mathcal A_K$ at the end. Within each group multiply
the signed sum of phases by $D$ and take the floor modulo $D$.
The last index already equals $-3^{-l}C_K\bmod D$. The sum of
the four indices lies in at most five classes, since the arc
has scaled length one and the three rounding errors sum to
less than three.

For each group let $a(z)$ count its choices of index
$z\bmod D$, and put
$$
 M(a)=\frac1D\sum_{t\bmod D}
 \left|\sum_{z\bmod D}a(z)\exp(2\pi i tz/D)\right|^4 .
$$
This counts ordered choices with two equal pair sums of
indices, by orthogonality. For any prescribed total index
the number of choices is bounded by the product of the four
$M(a)^{1/4}$, by Fourier inversion and Hölder. For the last
group, multiplication by an odd unit preserves equalities,
so
[[theory/models_computation/L15362_terminal_collisions_for_mahler_words/_index|L15362(d)]]
gives $M(a)=O(2.572223^K)$.

## 2. Separation for an early group

Let $c_u(x)$ count ordered quadruples in $\mathcal A_u^4$
with $C_u(d_1)+C_u(d_2)-C_u(d_3)-C_u(d_4)=x$ over the
integers. In a group at positions $s_1<\cdots<s_n$, every
collision counted by $M(a)$ gives a vector in
$$
 \mathcal D=\left\{x\in\mathbb Z^n:
 |x_j|\le 2\cdot3^u,\quad
 \left\|\sum_{j=1}^n\phi_{s_j,u}(x_j)\right\|\le 2/D
 \right\}.
$$
Here $\|\cdot\|$ denotes distance to the nearest integer.
The two positive and two negative rounding errors give the
factor two. Consequently
$$
 M(a)\le \sum_{x\in\mathcal D}\prod_{j=1}^n c_u(x_j).               \tag{2}
$$

For integers $1\le r\le n$ and $B\ge2$, a finite set in $G^n$
with $G$ abelian satisfies $P(n,r,B)$ if every integral
combination of its members with coefficient
sum zero and sum of absolute coefficients at most $B$ which
vanishes on at least $r$ coordinates vanishes everywhere.
In particular $P(n,r,2)$ gives injectivity on any $r$
coordinates, by taking the difference of two members.

For all sufficiently large $u$, $\mathcal D$ satisfies
$P(n,r,8)$. Indeed any combination under consideration
has at most $n-r$ nonzero coordinates. They have magnitude
at most $16\cdot3^u$ and their combined phase has distance
at most $16/D$ from zero. Apply the
[[theory/models_computation/L15363_two_confined_power_counts/separation|separation lemma (S) of L15363]]
with $p=3,q=2$, scale $u$, total length $l$ and the chosen
nonzero blocks. There are only finitely many possible block
counts. The first product bound follows from
$3^{(n-r)u}\le 2^{K-u}$. The first start is at least $u$,
the gaps between starts at least $3u$, and the distance
from the last start to $l$ at least $2u$. Hence the two
individual gap powers are at least $3^{2u}$ and $2^{2u}$,
both greater than $3^u 2^{u/4}$. We can take the margin
$1/4$ and a fixed size constant covering $16$ and $l/u$.
Thus no nonzero coordinates remain. This is the only step
needing the ineffective separation threshold.

## 3. Pair estimates

For a list of axis lengths $B=(b_1,\ldots,b_k)$ define
$$
 Q_B(f)=
 \sum_{x,(t_{ij})}\prod_{j_1,\ldots,j_k}
 f(x+t_{1j_1}+\cdots+t_{kj_k}),\qquad V_B=\prod_i b_i .
$$
Here $1\le j_i\le b_i$, each $t_{i1}=0$ and all other
parameters vary freely in $G$. Write $1,22,223$ for the
axis lists $(1),(2,2),(2,2,3)$ and similarly for others.
In particular $Q_1(f)=\sum_x f(x)$. With $f_d(x)=f(x)f(x+d)$
define a linked pair of boxes by
$$
 Q_{[B,C]}(f)=Q_C(d\mapsto Q_B(f_d)),\qquad
 V_{[B,C]}=2V_B V_C .
$$
Thus $Q_{[222,1]}=Q_{2222}$ by using $d$ as one more axis
shift. For either type put $N_S(f)=Q_S(|f|)^{1/V_S}$.

For a set satisfying $P(n,r,2)$ and weights $f_j$ we have
$$
 \sum_{x\in\mathcal D}\prod_j f_j(x_j)
 \le \prod_j\|f_j\|_{n/r}.                                       \tag{3}
$$
Write each summand as the geometric mean over all $r$-subsets
of the products of $f_j^{n/r}$ there. Use Hölder to move
the sum inside the geometric mean, then injectivity to sum
over all tuples on each subset.

**One cut.** Take $0<a<r\le n-a$, $P(n,r,B)$ with $B\ge4$,
and weights $A_j,B_j$ satisfying $A_j^a B_j^{n-a}\ge f_j^n$.
By the same geometric mean over $a$-subsets $I$, it suffices
to estimate the sums with $A_j$ on $I$ and $B_j$ on its
complement $J$. Group by $x|_I$ and apply Cauchy. The factor
on $I$ is bounded by $\prod_{j\in I}\|A_j\|_2$. The square
of the other factor sums ordered pairs with common $I$
coordinates. Record the first member on $J$ and the shift
from it to the second member on $J$. This is injective
because the first member on $J$ determines $x|_I$.

The first projections form a set $\mathcal L$ satisfying
$P(n-a,r,B)$ by lifting each member. The possible shifts form
a set $\mathcal R$ satisfying $P(n-a,r-a,\lfloor B/2\rfloor)$.
Indeed a combination of shifts lifts to a combination of pairs
at twice the cost and vanishes also on $I$. The square in
question is therefore at most
$$
 \sum_{d\in\mathcal R}\sum_{x\in\mathcal L}
 \prod_{j\in J}(B_j)_{d_j}(x_j).                                  \tag{4}
$$
This enlargement drops compatibility between the two lists.

**Two cuts on first members.** Suppose $P(n,r,4)$, with
$0<a,b<r$, $n-a-b\ge r$, $4a=2r+b$, and $t=r/(r-b)$ an
integer. Given three weights $v_0,v_1,v_2$ at each coordinate
(suppressing $j$) with
$$
 f^n\le v_0^{a/2}v_1^{b/2}v_2^r,
$$
the left side of (3) is at most the product over coordinates
of
$$
 \left(
 Q_1(v_0)^{a/2}
 Q_{22}(v_1)^{b/8}
 Q_{22t}(v_2)^{(r-b)/4}
 \right)^{1/n}.                                                  \tag{5}
$$
Here $22t$ means the axes $(2,2,t)$.

Take the first cut with $A=v_0^{1/2}$ and
$B^{n-a}=v_1^{b/2}v_2^r$. For fixed $d$ in (4) apply a
second cut of size $b$ to the first members. In each
coordinate its two weights are $((v_1)_d)^{1/2}$ and
$((v_2)_d)^{r/(n-a-b)}$. For the inner sum over the remaining
$n-a-b$ first coordinates at a fixed second shift $e$, use
(3) with rank $r$. Per coordinate this gives
$$
 \left(\sum_x (v_2)_d(x)(v_2)_d(x+e)\right)^{r/(n-a-b)} .
$$
Use (3) on the second shifts with rank $r-b$. The power
inside their single-coordinate sum becomes $t$. For any $v$,
$$
 \sum_e\left(\sum_x v(x)v(x+e)\right)^t=Q_{2t}(v),
$$
where the $t$ independent base points give one base and
$t-1$ more shifts. Taking the square root and averaging the
second cut gives a product on $J$ of factors $g(d)$ with
$$
 g(d)^{n-a}= Q_1((v_1)_d)^{b/2}
              Q_{2t}((v_2)_d)^{(r-b)/2}.
$$
Apply (3) to the first shifts with rank $r-a$. In the sum
of $g^{(n-a)/(r-a)}$ use Hölder with shares
$b/(4(r-a))$ and $(r-b)/(2(r-a))$, of sum one. This leaves
the sums over $d$ of $Q_1((v_1)_d)^2$ and $Q_{2t}((v_2)_d)$,
respectively $Q_{22}(v_1)$ and $Q_{22t}(v_2)$. The square
root from the first cut and the geometric mean over $I$
give (5).

## 4. Combining the two sides

Use the following shapes and weights.

| $i$ | $S_i$ | $V_{S_i}$ | $w_i$ |
|---|---|---:|---:|
| 0 | $1$ | 1 | 28 |
| 1 | $[1,223]$ | 24 | 24 |
| 2 | $[1,22]$ | 8 | 1 |
| 3 | $[22,22]$ | 32 | 20 |
| 4 | $[222,22]$ | 64 | 16 |
| 5 | $[222,1]$ | 16 | 64 |

Add $w_\infty=91$ with $N_\infty=\|\cdot\|_\infty$.
If $P(244m,80m,8)$ holds and
$f^{244}\le u_\infty^{91}\prod_{i=0}^5 u_i^{w_i}$, then
$$
 \sum_{x\in\mathcal D}\prod_{j=1}^{244m} f(x_j)
 \le \left(N_\infty(u_\infty)^{91}
     \prod_{i=0}^5 N_{S_i}(u_i)^{w_i}\right)^m .                  \tag{6}
$$
We can assume $N_\infty(u_\infty)=1$ by dividing every
weight including $f$ by this norm, the zero case being
immediate. Hence $f^{244}\le\prod_{i=0}^5u_i^{w_i}$.

Take a cut of size $56m$ with $A=u_0^{1/2}$ and
$B^{188}=u_1^{24}u_2u_3^{20}u_4^{16}u_5^{64}$. It costs
$Q_1(u_0)^{28m}$ outside the square root. In (4) both sets
now have $188m$ coordinates. The first members have rank
$80m$ and budget eight. The shifts have rank $24m$ and
budget four.

First keep the shifts fixed. Apply (5) to the first members
with $(a,b)=(50m,40m)$ and $t=2$. Its three inputs for a
coordinate of shift $d$ are
$$
 (u_1^{24/25}u_2^{1/25})_d,\qquad
 (u_3)_d,\qquad (u_4^{1/5}u_5^{4/5})_d .
$$
Their powers $25m,20m,80m$ multiply to $B_d^{188m}$.
In the resulting $Q_1$ and $Q_{222}$ sums split products
by Hölder in the proportions of the displayed exponents.
With $H_{B,i}(d)=Q_B((u_i)_d)$ the bound on the inner sum
is the product of weights $g(d)$ given by
$$
 g^{188}=H_{1,1}^{24}H_{1,2}H_{22,3}^{5}
          H_{222,4}^{2}H_{222,5}^{8}.
$$

Now apply (5) to these shift weights, with
$(a,b)=(16m,16m)$ and $t=3$. The inputs are
$$
 H_{222,5},\qquad
 (H_{1,2}H_{22,3}^{5}H_{222,4}^{2})^{1/8},\qquad H_{1,1}.
$$
Their powers $8m,8m,24m$ multiply to $g^{188m}$.
Both applications satisfy the size conditions, since
$188-50-40\ge80$ and $188-16-16\ge24$. The outer box powers
from (5), after multiplying over coordinates and taking the
square root of the bound in (4), are $4m,m,m$. Split the middle box by
Hölder with shares $1/8,5/8,2/8$. The resulting factors,
excluding $Q_1(u_0)^{28m}$ and in the order of the table,
have powers of $Q_{S_i}$ equal to
$m(1,1/8,5/8,1/4,4)$. This proves (6).

## 5. One norm on the six shapes

**Mixed bounds.** In any box sum allow a different function
at each vertex. Its absolute value is at most the product
of their $N_S$ norms for that shape $S$. First take a finite
abelian group. For an ordinary box of $k$ axes on $G$ use
$b_i$ independent variables on axis $i$ and evaluate at the
sum of the selected variables. Each original configuration
occurs $|G|^{k-1}$ times, from splitting the base into $k$
summands. Fix all but one axis and sum over its variables.
This gives a product of $b_i$ sums. Hölder on the remaining
variables bounds the result by the geometric mean of the
$b_i$ expressions copying one slice to all positions on
that axis. Repeating over the axes proves the bound, since
the common multiplicity cancels.

For $[B,C]$, the shifts $d_i$ at the $V_C$ outer vertices
form a subgroup $H_C$ of $G^{V_C}$ as the parameters vary.
The base and its axial neighbors determine the parameters,
so the sum visits each vector in $H_C$ once. Apply the mixed
$C$ bound to the inner sums as functions of $d_i$. It suffices
to treat identical assignments across the outer vertices.
For each $d_i$ apply the mixed $B$ bound to the products
$f_j(x)g_j(x+d_i)$, then Hölder over $H_C$ with shares
$1/V_B$. We are left with one pair $f,g$ repeated everywhere.

Write $A_f(x,t)$ for the product over a $B$ box with base
$x$ and shifts $t$. For fixed inner shifts $t_i$ the remaining
sum over bases and outer shifts is
$$
 \sum_{\mathbf x\in G^{V_C},\,\mathbf d\in H_C}
 \prod_i A_f(x_i,t_i) A_g(x_i+d_i,t_i)
 =
 \sum_{L\in G^{V_C}/H_C}
 \left(\sum_{\mathbf x\in L}\prod_i A_f(x_i,t_i)\right)
 \left(\sum_{\mathbf y\in L}\prod_i A_g(y_i,t_i)\right).
$$
Indeed the two vectors range over all pairs in a common
coset. Cauchy over the coset and the inner shifts gives
the geometric mean of the two diagonal sums. This supplies
the last factor $1/2$ in the exponent $1/(2V_BV_C)$.
For integer inputs of finite support take a sufficiently
large cyclic group. Each configuration is determined by
its ordered vertices, since the inner bases, shifts, and
paired differences recover all parameters. Its defining
equalities among the vertices lift to the integers when
the modulus exceeds the possible absolute errors on these
finite supports.

Multilinear expansion now gives the triangle inequality
for every $N_S$. All shifts zero show $N_S(f)\ge\|f\|_\infty$.
The norms are invariant under translations and automorphisms.
For nonnegative integer-indexed $f$ and any modulus $M$,
let $\bar f$ be its sum in each residue class. Then
$N_{S;\mathbb Z}(f)\le N_{S;\mathbb Z/M}(\bar f)$, since
each ordered integer configuration contributes once to the
expanded sum on the right. For finite $G$ and subgroup $H$,
$$
 N_{S;G}(f)\le N_{S;G/H}\big(c\mapsto N_{S;H}(f|_c)\big).          \tag{7}
$$
Identify each coset with $H$ by translation. Fixing all
parameters modulo $H$ leaves a full set of parameters on
$H$, with a fixed translation at each vertex from the
chosen representatives. Apply the mixed bound there and
sum over the quotient. Both inequalities also hold for
the supremum norm.

**Combining the norms.** Write $\theta_i=w_i/244$, including
$i=\infty$, so $\sum_i\theta_i=1$. With $N_i=N_{S_i}$ for
finite $i$ define
$$
 \Phi_G(f)=
 \inf_{\prod_i u_i^{\theta_i}\ge |f|}
 \prod_i N_{i;G}(u_i)^{\theta_i}.                                 \tag{8}
$$
This is finite by $u_i=|f|$ and at least $\|f\|_\infty$.
It is homogeneous, monotone on nonnegative functions, and
invariant under translations and automorphisms. For $f\ne0$
one can rescale each input by the objective divided by its
own norm. This keeps the pointwise product and makes each
norm equal to the objective. Given such balanced inputs
for $f,g$, their termwise sums are feasible for $f+g$
by Hölder at each point. Each resulting norm is bounded by
the sum of the two objectives. Taking infima proves the
triangle inequality and hence convexity.

Folding gives $\Phi_{\mathbb Z}(f)\le\Phi_{\mathbb Z/M}(\bar f)$
for $f\ge0$. For any feasible inputs on the residues,
distribute each input at $c$ over that class in proportions
$f(x)/\bar f(c)$, using zero if $\bar f(c)=0$. Feasibility
follows from the sum of the shares being one. Folding each
new input back is bounded by the original input, which
proves the inequality by folding for each norm.

We also have
$$
 \Phi_G(f)\le \Phi_{G/H}(c\mapsto\Phi_H(f|_c)).                    \tag{9}
$$
Set $p_c=\Phi_H(f|_c)$. On a nonzero coset restriction
take balanced inputs of norms at most $(1+\epsilon)p_c$.
For feasible quotient inputs $U_i$ for $p$, multiply these
local inputs by $U_i(c)/p_c$ and take zeros on the other
cosets. This is feasible for $f$ and (7) bounds each norm
by $(1+\epsilon)N_{i;G/H}(U_i)$. Let the quotient objective
approach its infimum and $\epsilon$ tend to zero.
Finally (6) and (8) bound (2) by $\Phi_{\mathbb Z}(c_u)^n$.

## 6. A bound using eight ternary digits

Write $G_u=\mathbb Z/3^u\mathbb Z$. Use
[[theory/models_computation/L15362_terminal_collisions_for_mahler_words/_index|L15362(b)]]
with $b_0=1$, $P_i=\lfloor\beta b_i\rfloor$ and
$b_{i+1}=\beta b_i-P_i$. Read the words backwards, rejecting
the reversals of factors $P_0\cdots P_{i-1}1$ for $P_i=0$
and $i<16$. This permits every reversed strict word.
The reader retains the longest suffix which is a proper
prefix of one of the excluded strings, starting with the
empty suffix. A transition rejects if it finishes an
excluded string. Identifying states with the same future
tests gives the finite table in the
[[theory/models_computation/L15574_joint_norm_bound_for_mahler_floors/evidence/_index|transfer calculation]].

Run four readers. Let $a$ be their state vector and write
$a\xrightarrow{j}a'$ for one transition with
$j=d_1+d_2-d_3-d_4$, keeping each ordered bit choice. Let
$F_u(a,z)$ count paths from $a$ with
$$
 z=\sum_{i=0}^{u-1} j_i(3/2)^i\quad\text{in }G_u .
$$
At the initial state $a_0$ we have
$$
 F_u(a_0,z)\ge \sum_{x\equiv 2^{u-1}z\bmod 3^u} c_u(x).
$$
Indeed, reversing the original blocks multiplies their
signed $C_u$ sum by the unit $2^{1-u}$ in this formula.

Put $M=3^8$. For $u\ge8$ let $H_u(a,w)$ be the norm
$\Phi_{MG_u}$ of $F_u(a,\cdot)$ on the coset $w\bmod M$,
with $0\le w<M$. Define the operator $T$ on nonnegative
arrays by
$$
 \begin{aligned}
 Z_t(a,w)&=\sum_{\substack{a\xrightarrow{j}a'\\ j\equiv w\bmod3}}
 V\left(a',\,2(w-j)/3+tM/3\bmod M\right),\\
 (TV)(a,w)&=\Phi_{\mathbb Z/3}\big((Z_t(a,w))_{t=0,1,2}\big).
 \end{aligned}                                                     \tag{10}
$$
Then $H_{u+1}\le T H_u$. To see this, split the coset into
its three lifts $w+kM\bmod3M$ and use (9). At a fixed lift
and transition the change of variable $z\mapsto2(z-j)/3$
identifies its free subgroup $3MG_{u+1}$ with $MG_u$,
with a translation depending on the representatives.
The child coset is $2(w-j)/3+2kM/3\bmod M$. Apply the
triangle inequality over transitions, then permute the
lifts by $t=2k\bmod3$. By folding and (9),
$$
 \Phi_{\mathbb Z}(c_u)
 \le \Phi_{\mathbb Z/M}(\mathbf1)\max_{a,w}H_u(a,w).
$$

**Finite inequality.** The
[[theory/models_computation/L15574_joint_norm_bound_for_mahler_floors/evidence/_index|integer certificate]]
constructs a nonnegative vector $V$ with
$$
 TV\le L V,\qquad L=2658165218/10^9,\qquad
 \operatorname{supp}V=\operatorname{supp}(T^8\mathbf1).            \tag{11}
$$
Here are the reduction and the exact comparisons needed.

Permuting the readers within either pair preserves the
counts. Exchanging the two pairs negates the residue.
Arrays with these symmetries retain them under (10), as
the three lifts are permuted. Thus store unordered pairs
and then unordered pairs of these pairs, negating the
whole child residue, including the lift, when exchanging
pairs. With 15 state classes this uses $120\cdot121/2=7260$
rows and $7260M=47632860$ slots.

All permutations of three coordinates are affine on
$\mathbb Z/3$, so order the lift sums as $x\ge y\ge z$.
At $x=0$ return zero. Otherwise it suffices by homogeneity
to bound $\Phi_{\mathbb Z/3}(1,y/x,z/x)$. At grid points
$(1,i/256,j/256)$ with $0\le j\le i\le256$, use the
constant one for $u_\infty$ and six triples of the form
$(1,a_k,b_k)$ for $u_k$. The two checks
$$
 \prod_{k=0}^5 a_k^{w_k}\ge(i/256)^{244},\qquad
 \prod_{k=0}^5 b_k^{w_k}\ge(j/256)^{244}
$$
give feasibility. The grid entry divided by $2^{32}$
bounds from above
$$
 \prod_{k=0}^5 Q_{S_k}(1,a_k,b_k)^{w_k/(244 V_{S_k})}.
$$
Subdivide each grid square along its increasing diagonal.
Linear interpolation in the triangles bounds the norm from
above by convexity. Multiply by $x$ and round upwards to an
integer, returning $x$ exactly when $y=z=0$. This defines
a computable upper bound $W$ on $TV$ for any trial vector.

Start with $2^{40}$ in every slot. For 47 passes replace
the vector by $W$ divided by a common power of two, rounding
up. At pass 48 compare the raw $W$ to the input $V$ of that
pass, checking $10^9 W\le2658165218 V$ everywhere. This
includes zero slots. The rounded update is positive exactly
where the true operator is positive on the same input. Its
support after eight passes means that some path of length
eight realizes the required residue. Any later path has the
same residue as its first eight letters, and every state can
continue by zeros because the reversed forbidden strings
end in one. Thus the support stays fixed from then on.

The exact $T$ is monotone and positively homogeneous.
In particular $T^8\mathbf1\le C V$ for a fixed finite $C$.
Since $H_8$ is bounded, iterating (10) and then (11) gives
$$
 \Phi_{\mathbb Z}(c_u)=O(L^u).
$$
Only the comparison on the last pass is needed for the
growth rate. There is no monotonicity assumption on the
interpolated upper bound.

## 7. Exponent, deadline, and reciprocals

Combine the three early estimates (2) and the last moment
in Section 1. With $R=2.572223$, the number of starting
floors is
$$
 \ll 2^u L^{3nu/4} R^{K/4}.
$$
Put $B=(n-r)\alpha+1$. By minimality of $u$ in (1),
$\log_2 X=(3n+1)u+O(1)$, and $K=Bu+O(1)$. The
[[theory/models_computation/L15574_joint_norm_bound_for_mahler_floors/evidence/_index|rational comparisons]]
give
$$
 1+\frac{B}{3n+1}<1.355101<\frac{847}{625},\qquad
 \frac{4+3n\log_2 L+B\log_2 R}{4(3n+1)}
 <0.47360984<0.473610.
$$
Hence $l\le\lfloor847h/625\rfloor$ for all sufficiently
large $X$. The bounded range costs at most $X+2$ floors,
absorbed by changing the constant. No estimate depends
on the position of $I$.

On infinite success each floor determines the entire
sequence of floors by Section 1. At date $l$ the possible
interval for the initial real then has length at most
$\beta^{-l}/2$. Hence the count applies to the real numbers
themselves. Floor zero would force all floors to vanish
and is impossible at positive $\xi$. For $\gamma=0.473610$
and small $\delta>0$ put $Y=\delta^{-1/(1+\gamma)}$.
There are $O(Y^\gamma)$ solutions at most $Y$. Cover the
remaining reciprocals and zero in $[0,1/Y]$ with
$O(1+1/(\delta Y))$ intervals of length $\delta$. The total
is $O(\delta^{-\gamma/(1+\gamma)})$, as asserted.
