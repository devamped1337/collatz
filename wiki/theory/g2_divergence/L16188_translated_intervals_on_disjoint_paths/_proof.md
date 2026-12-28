---
name: theory/g2_divergence/L16188_translated_intervals_on_disjoint_paths/_proof
desc: |
  Count parity words by four observations. Two-coordinate separation
  bounds the missing symbol, and separate weights on the two sides of
  each block minimum control the cost of completion. Compress the starts
  failing the local test by their first contracting iterate.
tags: []
sources: []
created: 2026-12-27T11:46:43Z
updated: 2026-12-27T11:49:18Z
---

# theory/g2_divergence/L16188_translated_intervals_on_disjoint_paths/_proof

***

For
[[theory/g2_divergence/L16188_translated_intervals_on_disjoint_paths/_index|L16188]]
we bound the number of starting labels that meet a local multiplier
condition. Only after proving that estimate do we use injectivity.

Use the shortcut map $T$ on positive integers, with $T(x)=x/2$ on evens and
$T(x)=(3x+1)/2$ on odds. Write $x_i=T^i x$, $\lg=\log_2$, $\theta=\lg3$,
$\kappa=1/\theta$, $\beta=\theta-1$ and
$$
 c(x)=\lg(1+1/(3x)),\qquad
 \alpha=0.94045,\qquad \gamma=0.9405=1881/2000.
$$
The binary entropy $h=-\kappa\lg\kappa-(1-\kappa)\lg(1-\kappa)$ lies strictly between
$0.94995552$ and $0.94995553$. All decimals used as bounds are rational.

A repeat makes the future periodic. Without a repeat, every bounded interval is
eventually left forever. Call the second alternative escape and its forward path a
ray. Two starts are in the same component if their futures intersect, allowing
different dates. Determinism makes this an equivalence relation. Write $B$ for an
escaping component, $C$ for a primitive nontrivial cycle counted once up to rotation,
and $\mathcal P$ for the union of the sites of all such cycles, excluding the cycle
through 1. A unit means an integer prime to three. Let $y_j$ be the successive odd
departures from a given start, at shortcut dates $t_j$, beginning with $j=0$. There
are infinitely many since an integer cannot be halved indefinitely.

## 1. Affine observations

Write $J_t$ for the number of odd departures before $t$ and $\Lambda_t=3^{J_t}2^{-t}$.
Iterating the rule gives
$$
 \frac{x_t}{\Lambda_t}=x+\frac13\sum_{i<t,\ x_i\ {\rm odd}}\Lambda_i^{-1},
 \qquad \lg(x_t/x)=\lg\Lambda_t+\sum_{i<t,\ x_i\ {\rm odd}}c(x_i).       \tag{4}
$$
Division by the successive multipliers proves the first identity, multiplication of
ratios the second. Integration of $1/(1+t)$ gives $1/(4x)\le c(x)<1/(3x\ln2)<1/(2x)$.
A lap contains an odd site, since halving strictly decreases. Its minimum is odd and
its excess $S_C-p_C\theta$ equals its total odd correction. Every odd step produces a
unit modulo three, and halvings preserve units. In particular all periodic sites are
units.

A parity word of $l$ bits specifies exactly one residue modulo $2^l$, and for
$0\le b<2^l$
$$
                T^l(b+2^l v)=T^l b+3^{J_l(b)}v,\qquad
                        0\le T^l b<3^{J_l(b)} .                 \tag{5}
$$
Allow zero, and the same affine rule on all integers where needed. Induct from length
zero. Lifts differing by $2^l$ differ at the endpoint by the odd slope $a=3^{J_l(b)}$,
hence give opposite next bits. Advancing proves the new slope. On the two least lifts
the old endpoint lies in $[0,2a)$, so halving gives less than $a$ and an odd step
gives less than $3a$.

## 2. Counting a local condition on four blocks

Let $l=\lfloor n/3\rfloor$. In **any** interval of $2^n$ consecutive positive integers
the number of starts with
$$
          \Lambda_t\ge n^{-12}\quad(0\le t\le4l)                \tag{6}
$$
is $O(2^{\alpha n})$ for $n\ge1$. No disjointness is needed here.

### 2.1. Pair norms with variable weights

On the residues modulo $2^l$ give a word weight $\prod_{i<l}z_i^{e_i}$ for its
parities $e_i$, with $z_i>0$. For the resulting function $f$, put
$C(v)=\sum_x f(x)f(x+v)$. Then
$$
 \|C\|_2\le\prod_{i<l} V(z_i),\qquad
                  V(z)=\sqrt{(1+z^2)^2+4z^2}.                 \tag{7}
$$
For odd $a$, the squared norm in $v$ of $\sum_x f(x)f(ax+v)$ is $\sum_t C(t)C(at)$ by
expanding and grouping by base difference $t$. This is at most $\|C\|_2^2$ by
Cauchy-Schwarz, which follows by minimizing the sum of squares of $a_i-tb_i$ in $t$.

For $v=2w$ the two base parities yield $C'(w)+z_0^2 C'(3w)$ for the child function
with the first weight removed. For $v=2w+1$ the two pairs of child arguments are
$(u,3u+3w+2)$ and $(3u+2,u+w+1)$. Both give cross-correlations times $z_0$ with the
shift parameter permuted, interchanging arguments if necessary. The triangle
inequality (by expanding the square and applying Cauchy-Schwarz) gives respective norm
bounds $(1+z_0^2)\|C'\|_2$ and $2z_0\|C'\|_2$ on the even and odd shifts. Start from
$C(0)=1$ at length zero.

If the block is divided into pieces of lengths $b$ with specified odd counts $j$, take
$z$ constant on each piece but possibly different between pieces. The pair count
$P(v)$ of allowed residues with ordered difference $v$ satisfies
$$
                    \|P\|_2\le\prod_{\rm pieces} V(z)^b z^{-2j}.
                                                                    \tag{8}
$$
Indeed every such pair contributes the same weight. Appending any deterministic
integer to the symbol and including its ordinary integer difference in the shift only
splits each count, so (8) still holds.

### 2.2. The completion costs

For large $n$, divide the first $4l$ bits into four consecutive blocks of length $l$.
Freeze $J$ at all block boundaries. In each of the first three blocks also freeze the
first date of minimum $\lg\Lambda$ on the closed block and $J$ there. This costs only
polynomially many classes. Fix an extremizing translate for each $n$, possible because
there are finitely many cardinalities. Consider a sequence of largest classes for
growing $n$ and pass to limits of the normalized cut times and log multipliers divided
by $n$. All are bounded, so consecutive bisection of a finite box and subsequence
selection suffice. Write $F_i$ for the limiting log multiplier at $il$, $F_0=0$, and
$m_i$ for the minimum limit on block $i$, $1\le i\le3$. Set
$$
                 G_i=F_i-m_i,\qquad P=G_1+G_2+G_3.
$$
All $F_i,m_i$ are nonnegative by (6), $m_1=0$, and $0\le G_i\le\beta/3<1/3$. Errors
denoted $o(n)$ below are uniform in a class. We may begin along any subsequence
realizing the upper limiting count exponent, ignoring empty classes.

At each block record its initial state modulo $2^l$. For each of the first three
blocks append the integer $2^l y'-3^j y$, with actual input and output $y,y'$ and
fixed odd count $j$. This is determined by the residue by (5). For a difference of two
trajectories or a difference of two such differences, let $U_t$ denote the signed sum
of the states. The signed coefficients sum to zero, hence $|U_0|\le2(2^n-1)$
independently of the translation. A vanishing signed symbol forces divisibility of the
input sum by $2^l$, and if augmented it gives $2^l U_{t+l}=3^j U_t$. Thus $k$
consecutive vanishing symbols give divisibility by $2^{kl}$ at their start, using
oddness. In particular the four symbols determine an individual start for large $n$.

Suppose three signed symbols vanish with block $i$ missing. For any fixed
$0<\epsilon<1/4$, if $i\le3$ and
$$
                    |U_0|\le2^{(1-G_i-\epsilon)n},             \tag{9}
$$
then the remaining signed symbol has at most $2^{o(n)}$ possibilities. For $i=1$,
$U_l$ is divisible by $2^{3l}$ and by (4),(6),(9) its size is at most
$2^{(1-\epsilon)n+o(n)}$, so it is zero. Then $U_0$ is polynomially bounded by
(4),(6), giving polynomially many possibilities even for the appended difference. For
$i=4$ no restriction (9) is needed. The first three symbols force $2^{3l}\mid U_0$
with only $O(1)$ possibilities, and $U_{3l}$ follows exactly.

For $i=2,3$ set $t=il$, $u=(i-1)l$, $v=(4-i)l$, $J=J_t$. Then $2^u\mid U_0$,
$2^v\mid U_t$, and
$$
             |U_t/\Lambda_t-U_0|\le 2^{-m_i n+o(n)}.          \tag{10}
$$
The observed blocks before the omission transport the signed sum exactly. In the
omitted block (4) bounds the change by the sum of at most $4l$ terms of size at most a
constant times the reciprocal minimum multiplier there. Set $A=3^J U_0/2^u$,
$B'=2^t U_t/2^u$. They are integers divisible by $3^J$ and $2^{t+v-u}$ respectively,
of size $2^{O(n)}$ regardless of translation. The approximation (10)
gives $|A-B'|\le3^J 2^{-u-m_i n+o(n)}$. Since $G_i+\epsilon<1$,
(9) also gives $|B'|\le3^J 2^{-u+(1-G_i-\epsilon)n+o(n)}$. Thus
$$
 \frac{|B'|\,|A-B'|}{3^J2^{t+v-u}}
 \le 2^{(1-G_i-\epsilon+F_i-m_i)n-u-v+o(n)}
 =2^{-\epsilon n+o(n)} .
$$
Here $u+v=3l$. Appendix A with $\delta=\epsilon/2$ forces zero in one coordinate or
equality. Equality gives $2^{t+v}\mid U_0$, hence zero since $t+v=4l$. If $U_t=0$,
(10) and $2^u\mid U_0$ force $U_0=0$. Conversely if $U_0=0$, (10) gives
$|U_t|\le2^{G_i n+o(n)}<2^v$, so $U_t=0$. Both ends of the missing block are zero in
the signed combination. This proves the assertion.

Make a simple bipartite graph joining the ordered first two symbols to the ordered
last two for each retained start. On either side consider ordered vertex pairs sharing
a neighbor, including diagonals. Each pair gives two shifts on its side and zero
shifts on the other. For the set of realized shift pairs, fixing one shift leaves at
most
$$
                     2^{(G_i+\epsilon)n+o(n)}                 \tag{11}
$$
possibilities for the missing shift $i$, using $G_4=0$ for this formula. Indeed choose
one witness pair of starts per realized pair of shifts. Bin their initial differences,
of size at most $2^n$, into intervals of width $2^{(1-G_i-\epsilon)n}$. Comparison
within each bin to one reference pair gives three vanishing symbols and (9). The
signed symbol bound counts the possibilities relative to that reference.

Let the two counts of vertex pairs be $P_L,P_R$ and the edge count $E$. For a
nonisolated vertex $x$, its set of same-side vertices sharing a neighbor includes the
neighborhood of each neighbor of $x$. Its cardinality is at least their average
degree. Summing gives $P_L\ge\sum_{xy}\deg(y)/\deg(x)$ over edges from left to right,
and the reciprocal bound for $P_R$. Thus $E^2\le P_L P_R$. At a fixed shift pair the
number of ordered vertex pairs is at most the product of the local pair counts. Sum
over realized shifts and apply Cauchy-Schwarz. In each squared sum the local shift is
repeated at most (11) times for the other index. Hence
$$
              E\le 2^{(P/4+\epsilon)n+o(n)}
                         \left(\prod_{i=1}^4\|P_i\|_2\right)^{1/2}.   \tag{12}
$$
No count of the possible shared neighbors appears.

### 2.3. Paying for rises by varying the tilt

Split each of the first three blocks at the frozen minimum. Keep the last block whole.
Put
$$
       L(w)=\lg V(2^w),\quad w_0=\lg(83/50),\quad A_0=1.01.
$$
A piece of positive limiting length $b$ in units of $n$ and limiting slope $v$ of the
log multiplier has normalized odd count $\kappa b(1+v)$. Its contribution from (8) to
$\lg E/n$ in (12) is bounded by
$$
                b\,[L(w)/2-\kappa(1+v)w].
$$
Zero limiting lengths cost $o(1)$ at fixed tilt. A global second derivative bound is
$$
                L''(w)\le D_0=2(\ln2)\,9/32 .
$$
Indeed differentiation gives $2\ln2$ times the variance of $0,1,2$ with relative
weights $1,6s,s^2$, $s=2^{2w}$. For $t=(s+s^{-1})/2$ the variance is
$(1+3t)/(3+t)^2\le9/32$ by squaring $3t-7$.

Take $w=w_0+2\kappa v/D_0$ separately on every piece. Taylor's upper bound gives,
after division by $b$,
$$
 L(w_0)/2-\kappa w_0+
 \left[-\kappa w_0+\frac{\kappa}{D_0}(L'(w_0)-2\kappa)\right]v
             -(\kappa^2/D_0)v^2 .                            \tag{13}
$$
The linear coefficient is below $-1/8$. Indeed $L'(w_0)=(6s+2s^2)/(1+6s+s^2)$ at
$s=(83/50)^2$ and the numerical comparisons below apply. The constant over total
length $4/3$ is below $0.93529$, and $\kappa^2/D_0>A_0$. The sum of signed changes
$\sum bv$ is $F_4$. In the first three blocks the total upward change on the chosen
pieces is $P$, the downward magnitude $P-F_3$. Thus
$\sum b v^2\ge(2P-F_3)^2+3(F_4-F_3)^2$ by Cauchy-Schwarz on length one and the slope
on the last third.

Let $\epsilon$ decrease to zero in (12). Writing $a=2P-F_3$, $b'=F_3-F_4$, the
limiting exponent is at most
$$
 0.93529+(a+b')/8-A_0(a^2+3b'^2)
 \le 0.93529+\frac1{192 A_0}<0.94045.                         \tag{14}
$$
Here $F_4\ge0$ makes the total linear contribution including the
completion cost at most $P/4-F_4/8=(a+b')/8$. The last step completes
two squares, contributing $1/(256A_0)$ and $1/(768A_0)$ respectively.
The polynomial class count
does not change the exponent. This proves the count for (6) with a strict margin,
uniformly by choosing extremizing intervals at each $n$.

### 2.4. From local counts to translated packing

Let $A(n)$ be the supremum of $|D\cap I|$ over all intervals $I$ of
$2^n$ consecutive positive integers and all forward-invariant sets $D$
on which $T$ is injective. At a first failure of (6) group starts by
$t,J_t$, giving $O(n^2)$ groups. By (4) their images at $t$ lie in an interval of
diameter at most $n^{-12}(2^n+4l\,n^{12})$. For large $n$ each such interval of
integers fits into one of length $2^{m}$ for $m=\lceil n-10\lg n\rceil$. This is where
injectivity enters. Each image is in $D$ and distinct within the group, since all
iterates are injective on $D$. Thus
$$
                A(n)\le C2^{\alpha n}+C n^2 A(m).
$$
For large $n$, $Cn^2 2^{\alpha(m-n)}<1/2$, so induction gives $A(n)\ll2^{\alpha n}$ by
enlarging the constant for the finite initial range.
Rounding a general interval length $X\ge1$ up to a power of two
therefore yields $|D\cap I|\ll X^\alpha$ with an absolute constant.
On disjoint rays and cycles the map is injective because successors within each piece
are distinct and different pieces are disjoint. Apply the count to the interval from 1
to the maximum of any finite selection of distinct sites.

More precisely, using $t+1$ consecutive sites or $m+1$ consecutive
odd departures of a ray, we obtain
$$
 \max_{0\le i\le t}x_i\gg (1+t)^{1/\alpha},\qquad
 \max_{0\le j\le m}y_j\gg (1+m)^{1/\alpha}.
$$
The index origin in either maximum may be shifted along the ray. In particular
$1/\alpha>1/\gamma=2000/1881>1.0632>1/h$. The power gain dominates both a fixed power
of $\log t$ and $2^{O((\log t)^{1/3})}$ multiplying $t^{1/h}$, by taking logarithms.
These estimates apply to maxima. We do not deduce a chronological lower bound of this
form for the final label.

## Numerical inequalities for the tilt

All logarithm certificates use, for odd $b\ge3$ and $0<z<1$,
$$
 0<\ln\frac{1+z}{1-z}-2\sum_{j=1,3,\ldots,b-2}\frac{z^j}{j}
 \le\frac{2z^b}{b(1-z^2)}.
$$
Integrate the finite geometric expansion of $2/(1-z^2)$. Use $z=(u-1)/(u+1)$ for
$\ln u$ with $u>1$, reversing sign for the reciprocal. Use $b=81$ and increase to 401
for the norm estimate in (13). In particular $0.693147<\ln2<0.694$ and
$1.584<\theta<1.585$.

This also gives $0.63092975<\kappa<0.63092976$. Substitution of the two rational
endpoints in the binary entropy bounds $h$ as stated since its derivative
$\lg((1-u)/u)$ is negative there. For (13), $L'(w_0)=198251642/157043321<1.27$,
$2\kappa>1.26$, $\kappa/D_0<2$ and $w_0>1/2$, so the linear coefficient is below
$-0.3+0.02$. These rational log bounds give $(2/3)(L(w_0)-2\kappa w_0)<0.93529$ and
$\kappa^2>1.01D_0$.

The separation proof below gives no practical starting threshold for
the interval estimate. The numerical checks here concern the constants.

## Appendix A. An elementary two-coordinate separation lemma

We first prove the Diophantine fact used to compare two separated observations.
Symbols in this appendix are local. Polynomial height means the largest absolute
coefficient, and coefficient sum means the sum of absolute coefficient values.

**Lemma 1.** Fix $C,\delta>0$. For sufficiently large integers $n$ there are no
nonzero distinct integers $U,V$ of maximum absolute value at most $2^{Cn}$ and
nonnegative integers $a,b$ with
$$
 3^a\mid U,\qquad 2^b\mid V,\qquad
                 |V|\,|U-V|\le 2^{-\delta n}3^a2^b .       \tag{A1}
$$

We give the auxiliary polynomial proof. The elementary multiplicity argument is
included because a qualitative approximation theorem would otherwise be needed.

### A.1. A polynomial index bound

In a sequence with parameter $D\to\infty$ let there be a fixed number $r$ of rational
points $z_i=u_i/v_i$ in lowest terms and positive integer degrees $d_i$, with
$d_1=o(D)$, $d_{i+1}/d_i\to0$ and $d_i\lg\max(|u_i|,|v_i|)\gg D$. Suppose $P$ is a
nonzero integer polynomial of individual degrees at most $d_i$ and log height $o(D)$.
Its least Taylor weight at these points is $o(1)$, where the weight of the term with
multi-index $j$ is $\sum j_i/d_i$.

For one variable, a root of multiplicity $k$ gives an integral factor $(vX-u)^k$. To
see integrality, a product of primitive polynomials is primitive by reduction modulo
each prime, so clearing denominators in the rational factorization and comparing
contents gives the claim. Its leading or lowest nonzero coefficient in the product has
absolute size at least $\max(|u|,|v|)^k$ by choosing the appropriate end. This proves
the base case.

For the induction put $t=X_r$, $d=d_r$, and write $P=\sum_{\nu=1}^k A_\nu B_\nu(t)$
over the rationals with both lists linearly independent and $A_\nu$ in the preceding
variables. This follows by choosing a basis for the coefficients in $t$, hence
$k\le d+1$. Choose $k$ divided derivatives (ordinary partial derivatives divided by
the multi-index factorial) of total orders at most $k-1$ giving a nonzero determinant
on the $A$ list. Here is the justification. Over the rational function field the row
spans of all derivatives up to successive total orders start in rank one. If growth
stops before full rank, the span is closed under every partial derivative by the
product rule. Its reduced echelon basis has derivatives in the span with zero pivot
coordinates, hence all derivatives vanish and its entries are constants. A rational
function with zero derivative in a variable is independent of it, by differentiating
its relatively prime numerator and denominator in characteristic zero. The constant
proper row space would give a rational linear dependence. Thus full rank is attained.
For the $B$ list the same reasoning gives orders $0,\ldots,k-1$.

The determinant of the $k$ by $k$ matrix of mixed divided derivatives of $P$ factors
as the product of the two nonzero determinants $A,B$ by matrix multiplication. The
mixed determinant is integral, has individual degrees at most $kd_i$, and log height
$o(kD)$. Indeed each derivative has coefficient sum at most $2^{\sum d_i}$ times that
of $P$ by binomial expansion, the number of monomials is at most $\prod(d_i+1)$, and
$\lg(k!)\le k\lg k=o(kD)$. A nonzero coefficient in $t$ gives a rational scalar
multiple of $A$ satisfying the integral bounds. Taking a coefficient in the other
variables gives the same for $B$. Induction with degrees $kd_i$ and parameter $kD$
shows that both factors have least Taylor weight $o(k)$ in the **original** weights.

If $P$ has weight at least some fixed $0<\beta<1$ along a subsequence, the
coefficients of $(t-z_r)^j$ for $j<h_0=\lceil\beta d/2\rceil$ have weight at least
$\beta/2$ in the other variables. Let their rank be $l$. Choose these $l$ independent
columns first in a basis of the $A$ span. Basis changes only scale its determinant.
Each derivative costs at most $(k-1)/d_{r-1}=o(1)$ in weight, so $A$ has weight at
least $l(\beta/2-o(1))$ and $l=o(k)$. In the $B$ span the projection to the first
$h_0$ Taylor coefficients has rank $l$, by independence of the $A$ list. Elimination
gives a basis of distinct vanishing orders with $k-l$ orders at least $h_0$. The sum
of orders minus $k(k-1)/2$ for differentiations is at least $(k-l)(h_0-l)$. Dividing
by $d$ contradicts weight $o(k)$ for $B$ since $k\le d+1$. This proves the index
bound.

### A.2. Proof of Lemma 1

Suppose (A1) holds on an unbounded sequence. Divide out the common gcd $g$, reducing
the two required powers by their gcds with $g$. Their product decreases by a factor at
most $g$, whereas the left side decreases by $g^2$. Retain the notation for the
reduced data. With $H=\max(|U|,|V|)$ we have $|U-V|\le 2^{-\delta n}|U|$, so
$H\ge2^{\delta n}$ and $|V|\ge H/2$ eventually. Put
$$
 A=a\lg3,\quad B=b,\quad E=\lg(H/|U-V|),\quad L=\lg H.
$$
All four lie in $[0,Cn]$ eventually, and $A+B+E\ge2L+\delta n-1$. Pass to a
subsequence where their ratios to $n$ converge to $\alpha,\beta,e,\lambda$. Such a
subsequence exists by repeatedly bisecting a bounded box and keeping a subbox
containing infinitely many terms. Then $\alpha+\beta+e\ge2\lambda+\delta$.

Choose a fixed $0<\epsilon<1/4$ so $(1/2-2\epsilon)(\alpha+\beta+e)>\lambda$. Choose a
fixed integer $r>2/\epsilon^2$. In successive batches take $r$ indices $n_i$ tending
to infinity with $n_{i+1}/n_i\to\infty$ by selecting sufficiently separated members.
Use $D=n_r^2$ and $d_i=\lfloor D/n_i\rfloor$. Then $d_i n_i=D+o(D)$ and the hypotheses
of Section A.1 hold at $U_i/V_i$.

Construct a nonzero integral polynomial of these degree bounds as follows. In the
usual monomials retain only indices with
$$
    \left|\sum j_i/d_i-r/2\right|\le\epsilon r.
$$
In the expansion about $(1,\ldots,1)$ force all coefficients with weight less than
$(1/2-\epsilon)r$ to vanish. For a uniformly random index in the full box, the weight
has mean $r/2$ and variance at most $r/4$, by independence and the range $[0,1]$ in
each coordinate. The fraction outside the central band is at most
$1/(4\epsilon^2 r)<1/8$ by averaging the squared deviation. Thus for $N=\prod(d_i+1)$
there are at least $7N/8$ variables and at most $N/8$ equations, each entry at most
$2^{\sum d_i}$. A solution has log height $o(D)$ by pigeonholing. Indeed assign
integers from 0 to $J=2^{2\lceil\lg(2N)+\sum d_i\rceil}$ to the variables. Each
equation has at most $1+NJ2^{\sum d_i}\le J^2$ outputs. Two assignments coincide in
every output, giving the desired nonzero difference.

By Section A.1 a mixed divided derivative of weight $o(1)$ evaluates nonzero at the
chosen points. Call this polynomial $Q$. It has integer coefficients with coefficient
sum $2^{o(D)}$ both at zero and about one by the same binomial bound. Every surviving
monomial in the ordinary expansion has weight at least $(1/2-2\epsilon)r$, and so do
its complementary indices $d_i-j_i$. Every term about one has at least that weight
too, because differentiation reduces weight by $o(1)$.

The nonzero integer $Z=Q(U_i/V_i:1\le i\le r)\prod V_i^{d_i}$ is divisible termwise in
the ordinary expansion by powers of three and two whose combined log is at least
$$
       D(1/2-2\epsilon)r(\alpha+\beta)-o(D).
$$
Indeed these two logs are bounded below separately by the minima of $\sum j_i A_i$ and
$\sum(d_i-j_i)B_i$. In the expansion about one, factors
$(U_i-V_i)^{j_i} V_i^{d_i-j_i}$ instead give
$$
       \lg|Z|\le Dr\lambda-D(1/2-2\epsilon)re+o(D).
$$
The two bounds contradict the choice of $\epsilon$. Lemma 1 follows.
