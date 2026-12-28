---
name: theory/g0_cycles/L16162_periodic_site_exponent/_proof
desc: |
  Separate two integer coordinates by a polynomial index bound.
  Count compatible shifts of four parity blocks using a graph of
  periodic starts, then sum the resulting octave estimates.
tags: []
sources: []
created: 2026-12-27T10:46:50Z
updated: 2026-12-27T10:46:50Z
---

# theory/g0_cycles/L16162_periodic_site_exponent/_proof

***

We prove the site and excess bounds of
[[theory/g0_cycles/L16162_periodic_site_exponent/_index|L16162]]. Let
$\mathcal P$ contain all positive periodic sites for the shortcut map $T$
except 1 and 2. On a cycle $C$ with least period $S$ and $p$ odd departures
put $\eta_C=S-p\theta$, where $\theta=\lg3$ and $\lg=\log_2$. Write
$\kappa=1/\theta$ and use
$$
 H(u)=-u\lg u-(1-u)\lg(1-u),\qquad H(0)=H(1)=0.
$$
We use the permutation of periodic sites, the odd-site formula (1) for
$\eta_C$, and the parity bijection (2) from
[[theory/g0_cycles/L16161_periodic_excess_clock/_index|L16161]]. For $J_t(x)$
the number of odd departures before date $t$, each residue $r$ modulo $2^t$
has its own length-$t$ parity word. For $0\le r<2^t$ and $u\ge0$,
$$
 T^t(r+2^t u)=T^t r+3^{J_t(r)}u .
$$
The numerical bound on the sum of excesses is unnecessary. Sections 4 and 5
continue the numbering of that proof.

## 4. An elementary two-coordinate separation lemma

We compare signed sums of states from up to four trajectories. We first prove
the Diophantine fact used to compare two separated observations. In this
section polynomial height means the largest absolute coefficient.

**Lemma 1.** Fix $C,\delta>0$. For sufficiently large integers $n$ there are
no nonzero distinct integers $U,V$ of maximum absolute value at most $2^{Cn}$
and nonnegative integers $a,b$ with
$$
 3^a\mid U,\qquad 2^b\mid V,\qquad
                 |V|\,|U-V|\le 2^{-\delta n}3^a2^b .       \tag{8}
$$

We give the auxiliary polynomial proof. The elementary multiplicity argument
is included because a qualitative approximation theorem would otherwise be
needed.

### 4.1. A polynomial index bound

In a sequence with parameter $D\to\infty$ let there be a fixed number $r$ of
rational points $z_i=u_i/v_i$ in lowest terms and positive integer degrees
$d_i$, with $d_1=o(D)$, $d_{i+1}/d_i\to0$ and $d_i\lg\max(|u_i|,|v_i|)\gg D$.
Suppose $P$ is a nonzero integer polynomial of individual degrees at most
$d_i$ and log height $o(D)$. Its least Taylor weight at these points is
$o(1)$, where the weight of the term with multi-index $j$ is $\sum j_i/d_i$.

For one variable, a root of multiplicity $k$ gives an integral factor
$(vX-u)^k$. To see integrality, a product of primitive polynomials is
primitive by reduction modulo each prime, so clearing denominators in the
rational factorization and comparing contents gives the claim. Its leading or
lowest nonzero coefficient in the product has absolute size at least
$\max(|u|,|v|)^k$ by choosing the appropriate end. This proves the base case.

For the induction put $t=X_r$, $d=d_r$, and write
$P=\sum_{\nu=1}^k A_\nu B_\nu(t)$ over the rationals with both lists linearly
independent and $A_\nu$ in the preceding variables. This follows by choosing a
basis for the coefficients in $t$, hence $k\le d+1$. Choose $k$ divided
derivatives (ordinary partial derivatives divided by the multi-index
factorial) of total orders at most $k-1$ giving a nonzero determinant on the
$A$ list. Here is the justification. Over the rational function field the row
spans of all derivatives up to successive total orders start in rank one. If
growth stops before full rank, the span is closed under every partial
derivative by the product rule. Its reduced echelon basis has derivatives in
the span with zero pivot coordinates, hence all derivatives vanish and its
entries are constants. A rational function with zero derivative in a variable
is independent of it, by differentiating its relatively prime numerator and
denominator in characteristic zero. A proper row space with a constant basis
would have a nonzero rational column in its kernel. Evaluating the row of
order zero against this column contradicts independence. Thus full rank is
attained. For the $B$ list the same reasoning gives orders $0,\ldots,k-1$.

The determinant of the $k$ by $k$ matrix of mixed divided derivatives of $P$
factors as the product of the two nonzero determinants $A,B$ by matrix
multiplication. The mixed determinant is integral, has individual degrees at
most $kd_i$, and log height $o(kD)$. Indeed each derivative has coefficient
sum at most $2^{\sum d_i}$ times that of $P$ by binomial expansion, the number
of monomials is at most $\prod(d_i+1)$, and $\lg(k!)\le k\lg k=o(kD)$. A
nonzero coefficient in $t$ gives a rational scalar multiple of $A$ satisfying
the integral bounds. Taking a coefficient in the other variables gives the
same for $B$. The degree ratios and normalized degree-height products are
unchanged by scaling both degrees and parameter by $k$. Induction on the
preceding variables and the one-variable bound in $t$, with degrees $kd_i$ and
parameter $kD$, show that both factors have least Taylor weight $o(k)$ in the
**original** weights.

If $P$ has weight at least some fixed $0<\beta<1$ along a subsequence, the
coefficients of $(t-z_r)^j$ for $j<h_0=\lceil\beta d/2\rceil$ have weight at
least $\beta/2$ in the other variables. Let their rank be $l$. Choose these
$l$ independent columns first in a basis of the $A$ span. Basis changes only
scale its determinant. Each derivative costs at most $(k-1)/d_{r-1}=o(1)$ in
weight, so $A$ has weight at least $l(\beta/2-o(1))$ and $l=o(k)$. In the $B$
span the projection to the first $h_0$ Taylor coefficients has rank $l$, by
independence of the $A$ list. Elimination gives a basis of distinct vanishing
orders with $k-l$ orders at least $h_0$. The first $l$ orders are at least
$0,\ldots,l-1$ in order and the others at least $h_0,\ldots,h_0+k-l-1$. The
sum of orders minus $k(k-1)/2$ for differentiations is at least
$(k-l)(h_0-l)$. Dividing by $d$ contradicts weight $o(k)$ for $B$ since
$k\le d+1$. Indeed $l/d=o(1)$ while $h_0/d\ge\beta/2$. This proves the index
bound.

### 4.2. Proof of Lemma 1

Suppose (8) holds on an unbounded sequence. Divide out the common gcd $g$,
reducing the two required powers by their gcds with $g$. Since the powers are
coprime, their product decreases by a factor at most $g$, whereas the left
side decreases by $g^2$. Retain the notation for the reduced data. With
$H=\max(|U|,|V|)$ we have $|U-V|\le 2^{-\delta n}|U|$, so $H\ge2^{\delta n}$
and $|V|\ge H/2$ eventually. Put
$$
 A=a\lg3,\quad B=b,\quad E=\lg(H/|U-V|),\quad L=\lg H.
$$
All four lie in $[0,Cn]$ eventually, and $A+B+E\ge2L+\delta n-1$. Pass to a
subsequence where their ratios to $n$ converge to $\alpha,\beta,e,\lambda$.
Such a subsequence exists by repeatedly bisecting a bounded box and keeping a
subbox containing infinitely many terms. Then
$\alpha+\beta+e\ge2\lambda+\delta$.

Choose a fixed $0<\epsilon<1/4$ so $(1/2-2\epsilon)(\alpha+\beta+e)>\lambda$.
Choose a fixed integer $r>2/\epsilon^2$. In successive batches take $r$
indices $n_i$ tending to infinity with $n_{i+1}/n_i\to\infty$ by selecting
sufficiently separated members. Use $D=n_r^2$ and $d_i=\lfloor D/n_i\rfloor$.
Then $d_i n_i=D+o(D)$, $d_i\lg H_i\sim\lambda D$ with $\lambda\ge\delta>0$,
$d_1=o(D)$, and $d_{i+1}/d_i\to0$. Thus Section 4.1 applies at $U_i/V_i$.

Construct a nonzero integral polynomial of these degree bounds as follows. In
the usual monomials retain only indices with
$$
    \left|\sum j_i/d_i-r/2\right|\le\epsilon r.
$$
In the expansion about $(1,\ldots,1)$ force all coefficients with weight less
than $(1/2-\epsilon)r$ to vanish. For a uniformly random index in the full
box, the weight has mean $r/2$ and variance at most $r/4$, by independence and
the range $[0,1]$ in each coordinate. The fraction outside the central band is
at most $1/(4\epsilon^2 r)<1/8$ by averaging the squared deviation. Thus for
$N=\prod(d_i+1)$ there are at least $7N/8$ variables and at most $N/8$
equations, each entry at most $2^{\sum d_i}$. A solution has log height $o(D)$
by pigeonholing. Indeed assign integers from 0 to
$J=2^{2\lceil\lg(2N)+\sum d_i\rceil}$ to the variables. Here $\lg J=o(D)$
since $r$ is fixed and $d_1=o(D)$. Each equation has at most
$1+NJ2^{\sum d_i}\le J^2$ outputs. Two assignments coincide in every output,
giving the desired nonzero difference.

By Section 4.1 a mixed divided derivative of weight $o(1)$ evaluates nonzero
at the chosen points. Call this polynomial $Q$. It has integer coefficients
with coefficient sum $2^{o(D)}$ both at zero and about one by the same
binomial bound. Every surviving monomial in the ordinary expansion has weight
at least $(1/2-2\epsilon)r$, and so do its complementary indices $d_i-j_i$.
Every term about one has at least that weight too, because differentiation
reduces weight by $o(1)$.

The nonzero integer $Z=Q(U_i/V_i:1\le i\le r)\prod V_i^{d_i}$ is divisible
termwise in the ordinary expansion by powers of three and two whose combined
log is at least
$$
       D(1/2-2\epsilon)r(\alpha+\beta)-o(D).
$$
Indeed these two logs are bounded below separately by the minima of
$\sum j_i A_i$ and $\sum(d_i-j_i)B_i$. In the expansion about one, factors
$(U_i-V_i)^{j_i} V_i^{d_i-j_i}$ instead give
$$
       \lg|Z|\le Dr\lambda-D(1/2-2\epsilon)re+o(D).
$$
The two bounds contradict the choice of $\epsilon$. Lemma 1 follows.

## 5. Paired observations on the periodic set

### 5.1. An elementary shift norm

For length $l$ take residues modulo $2^l$ with exactly $j$ odd steps. Write
$P(v)$ for the number of ordered pairs of these residues differing by $v$.
With $z=83/50$ set
$$
        V=\big((1+z^2)^2+4z^2\big)^{1/2}.
$$
Then
$$
        \left(\sum_v P(v)^2\right)^{1/2}\le V^l z^{-2j}.    \tag{9}
$$
Indeed let $f(x)=z^{J_l(x)}$ on the residue group and let
$C_l(v)=\sum_x f(x)f(x+v)$. The left side is bounded by $z^{-2j}\|C_l\|_2$.
Any cross-correlation $\sum_x f(x)f(ax+v)$ with odd $a$ has squared norm
$\sum_t C_l(t)C_l(at)$ by expanding the square and grouping by the difference
$t$ of the two bases. This is at most $\|C_l\|_2^2$ by Cauchy-Schwarz.

The branches send $2u,2u+1$ to $u,3u+2$ respectively. For $v=2w$ the even and
odd bases give $C_{l-1}(w)+z^2 C_{l-1}(3w)$. For $v=2w+1$, even bases $2u$
give child arguments $u,3u+3w+2$, and odd bases $2u+1$ give $3u+2,u+w+1$. Each
contributes $z$ times a cross-correlation at level $l-1$, with the shift
parameter permuted as $w$ varies. For the second pair put $x=u+w+1$, reverse
the two factors, and use the shift $-3w-1$. Thus the two parity classes have
norms at most $(1+z^2)\|C_{l-1}\|_2$ and $2z\|C_{l-1}\|_2$ by the triangle
inequality, itself obtained by expanding the squared norm and applying
Cauchy-Schwarz. Start with $C_0(0)=1$. This proves (9). Appending a
deterministic integer label to each residue preserves the bound when shifts
include the difference of the appended labels. Each old pair count splits into
nonnegative counts with sum of squares at most its square.

### 5.2. Large octaves have small height fluctuations at the cuts

Let $A_n$ count $\mathcal P$ in $[2^n,2^{n+1})$ and let
$\xi=\limsup_n n^{-1}\lg(1+A_n)$. Suppose $\xi\ge0.9493$ and take a sequence
of octaves with $2^{\xi n+o(n)}$ such points. Put $l=\lfloor0.338n\rfloor$. We
may retain that exponent while requiring
$$
             T^t x\ge2^{n-o(n)}\qquad(0\le t\le4l) .       \tag{10}
$$
For each fixed $0<\nu<1$, the number falling below $2^{(1-\nu)n}$ is at most
$(4l+1)2^{\xi(1-\nu)n+o(n)}$ by injectivity at a fixed time and summing the
octave bounds (bound the tail by $2^{(\xi+\epsilon)k}$ for every fixed
$\epsilon>0$). First take $\nu=1/2$, then $1/3$, and so on, changing only once
the discarded fraction is below $1/2$ for the new choice. This proves (10)
uniformly, even if the observations span multiple laps, since each iterate
permutes the periodic set. Freeze $J_t$ at $t=l,2l,3l,4l,n$ by taking a
largest class, at polynomial loss.

Write $\Lambda_t=3^{J_t}2^{-t}$. On each trajectory up to $4l$,
$$
  \frac{T^t x}{\Lambda_t}=x+O(2^{o(n)}),\qquad
                       \Lambda_t\ge2^{-o(n)}.               \tag{11}
$$
Indeed the product of correction factors differs from 1 by at most
$\exp(4l\,2^{-n+o(n)}/3)-1=2^{-n+o(n)}$, by (10) and the elementary
exponential series. Use $x<2^{n+1}$ for the additive estimate. Pass to limits
of $n^{-1}\lg\Lambda_t$ at the frozen dates, writing $F_t$ for these limits
with the date indicated by its sequence. All are nonnegative.

For a proportion $u$ of ones in $m$ bits the binomial count is at most
$2^{mH(u)}$, by using the corresponding term in $(u+1-u)^m$ or the endpoint
count one. Equation (2) gives one starting label per length-$n$ word in the
octave. Split at $t=l$ or $2l$ with limiting fraction $r=t/n$ in the sense of
limits. The two limiting proportions are $\kappa(1+F_t/r)$ and
$\kappa(1+(F_n-F_t)/(1-r))$. The product of the two binomial bounds has log
divided by $n$ at least $\xi-o(1)$ since it covers the retained set. Put
$h=H(\kappa)$. Differentiation gives
$$
 H'(\kappa)=\lg((1-\kappa)/\kappa),\qquad
 H''(v)=-1/((\ln2)v(1-v))\le-4/\ln2.
$$
Independently of the growth hypothesis, use the rational log bounds of L16161
with $z=(a-1)/(a+1)$ for $\ln a$, $a>1$, and negate the logarithm of the
reciprocal for $a<1$. The verifier bounds $0.63092975<\kappa<0.63092976$, and
evaluates $H$ at these endpoints using $H'<0$ there. It also checks
$-\kappa H'(\kappa)>0.48$ by raising the odds ratio to power 25 and comparing
with $3^{12}$, and $2\kappa^2/\ln2>1.14$. In particular
$0.94995552<h<0.94995553$. In the weighted sum of the two Taylor bounds at
$\kappa$, the mean displacement is $\kappa F_n$. The weighted mean square
displacement divided by $\kappa^2$ is
$$
 \frac{F_t^2}{r}+\frac{(F_n-F_t)^2}{1-r}
 = F_n^2+\frac{(F_t-rF_n)^2}{r(1-r)}.
$$
Taylor's inequality, extended by continuity, therefore yields
$$
 \xi\le h-0.48F_n
     -1.14\left(F_n^2+\frac{(F_t-rF_n)^2}{r(1-r)}\right).
$$
With $e_0=0.000656>h-0.9493$ this implies
$$
 F_n\le e_0/0.48,\qquad
 F_l,F_{2l}\le e_0/0.48+\sqrt{e_0/(4\cdot1.14)}<0.014.
$$
Also $F_{3l}\le e_0/0.48+0.59(0.014)<0.014$ since each additional log
multiplier is at most $\theta-1$. The strict margin below $3(0.338)-1$ will be
essential.

### 5.3. Recovering shifts

At each of the four successive length-$l$ blocks observe the starting residue
modulo $2^l$. On each of the first three append the integer label
$$
                 2^l T^l r-3^j r,
$$
where $r$ is the least residue and $j$ the fixed block odd count. By (2) this
equals $2^l y'-3^j y$ on the actual start and end $y,y'$ of the block. We
subtract residues cyclically and appended integers in $\mathbb Z$. The last
block has no appended label. Call the ordered first two symbols the left
vertex and the other two the right vertex.

Consider a difference of two members or a difference of two ordered pair
differences. Use $U_t$ for the corresponding signed sum of states at a cut. If
a symbol vanishes in this signed combination then $2^l\mid U_t$, and if
augmented then $2^l U_{t+l}=3^j U_t$. Thus a contiguous run of $k$ vanishing
symbols forces $2^{kl}\mid U_t$ at its start by oddness. At cuts, (11) gives
$$
                    U_t=\Lambda_t(U_0+O(2^{o(n)})).          \tag{12}
$$

**Claim.** If any three symbols vanish, the fourth signed symbol has only
$2^{o(n)}$ possible values (an upper bound uniform in the observed shifts).
For three consecutive symbols starting at 0 or $l$, the start is a multiple of
$2^{3l}$ of size at most $2^{(1+F_t)n+o(n)}$, hence zero. By (12),
$|U_0|\le2^{o(n)}$.

In the other two cases the observed runs begin at 0 and $t=2l$ or $3l$, with
$(u,t,v)=(l,2l,2l)$ or $(2l,3l,l)$ respectively. Put $J=J_t$ and
$$
                     U=3^J U_0,\qquad V'=2^t U_t .
$$
We have $2^u\mid U_0$ and $2^v\mid U_t$. Apply Lemma 1 to $U/2^u,V'/2^u$. The
second is then divisible by $2^{t+v-u}$ and the first by $3^J$. From (12),
$|U-V'|\le3^J2^{o(n)}$ and $|V'|\le3^J2^{n+o(n)}$. The ratio in (8) for the
divided numbers is at most
$$
 \frac{3^J 2^{n+o(n)}}{2^{t+u+v}}
                    =2^{(1+F_t-3\cdot0.338)n+o(n)}.
$$
This has a fixed negative exponent, and both numbers have at most exponential
size. Thus either one vanishes or they are equal. Equality would force
$2^{t+v}\mid U_0$ with $t+v=4l$, hence $U_0=0$ for large $n$. If $V'=0$ then
$U_t=0$ and (12) applies since $\Lambda_t$ is nonzero. In every case (12)
gives $|U_0|\le2^{o(n)}$.

Now every observed start is zero in the signed combination, since it is
divisible by $2^l$ and has size at most $2^{0.014n+o(n)}$. Every observed
augmented block also ends at zero. If the missing block is the first, its
start is subexponentially bounded and its end is zero. For either interior
omission both endpoints are zero. For the last omission its start is zero and
only the residue is recorded. In the first case the augmented coordinate is
$-3^j U_0$, determined by that start. This bounds the number of signed symbols
by $2^{o(n)}$ in all cases, proving the claim. In particular for a single
difference with all four symbols vanishing, divisibility by $2^{4l}$ forces
equality of the original starts.

### 5.4. The graph estimate

Make a bipartite graph with one edge for each retained start, joining its two
vertices. It is simple by the last observation. Let $P_L,P_R$ be the numbers
of distinct ordered pairs of vertices sharing at least one neighbor on the
respective sides, including diagonal pairs. If there are $E$ edges then
$E^2\le P_L P_R$. Indeed the number of left vertices sharing a neighbor with
$x$ is at least the average of the degrees of its neighbors. Summing gives
$P_L\ge\sum_{xy}\deg(y)/\deg(x)$ over edges. The reverse sum bounds $P_R$ from
below, so Cauchy-Schwarz gives the assertion.

For the left pairs the two right shifts are zero, using any witness to the
shared neighbor. Among realized pairs of left shifts $(v_1,v_2)$, fixing
either leaves at most $2^{o(n)}$ possibilities for the other. Compare to any
one completion and apply the claim to the difference of the two ordered
differences. At fixed shifts the number of vertex pairs is at most the product
of the two local pair counts, with no cost for witnesses. By Cauchy-Schwarz
over realized shift pairs, the total is at most $2^{o(n)}$ times the product
of the two norms (9), since each single shift occurs at most that many times
in the projection. The same argument applies on the right. Consequently
$$
 E\le 2^{o(n)}V^{2l}z^{-J_{4l}},\qquad
 \xi\le0.676(\lg V-2\kappa\lg z)<0.9484 .
$$
We used $J_{4l}\ge4l\kappa-o(n)$ from (11). The numerical inequality uses the
rational log enclosure with upper bound on $\lg V$ from $\ln(V^2)$ at
truncation $b=401$ and a lower bound on $\kappa\lg z$. This contradicts
$\xi\ge0.9493$. The bound 0.9484 uses the large-growth hypothesis and serves
only to obtain the contradiction.

Since $\xi\ge0$, choose a positive $\gamma$ strictly between $\xi$ and 0.9493.
Then $A_n=O(2^{\gamma n})$. Summing up to $\lfloor\lg X\rfloor$ gives
$$
 \#(\mathcal P\cap[1,X])=O(X^\gamma).
$$
For $s>\gamma$ and $Y\ge1$, summing from $k=\lfloor\lg Y\rfloor$ gives
$$
 \sum_{\substack{x\in\mathcal P\\ x\ge Y}}x^{-s}
 \ll\frac{2^{(\gamma-s)k}}{1-2^{\gamma-s}}
 \ll_s Y^{\gamma-s}.
$$
For $0<s\le1$, $(\sum a_i)^s\le\sum a_i^s$ for nonnegative terms. For a
positive finite total, normalize to one and use $u^s\ge u$ for $0\le u\le1$.
Apply this at $s=0.9493$ to (1) with $c(x)=\lg(1+1/(3x))$. Disjointness of
cycles gives
$$
 \sum_C\eta_C^s
 \le\sum_C\sum_{x\ {\rm odd\ in}\ C}c(x)^s
 \le (3\ln2)^{-s}\sum_{x\in\mathcal P}x^{-s}<\infty .
$$
The same bound holds on every finite family, so taking the supremum introduces
no factor for the number of cycles. No numerical value for this sum is
obtained. The essential extra condition beyond word counts is the
compatibility of differences at separated dates of one integer trajectory.
