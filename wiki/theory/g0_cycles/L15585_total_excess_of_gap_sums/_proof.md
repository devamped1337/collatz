---
name: theory/g0_cycles/L15585_total_excess_of_gap_sums/_proof
desc: |
  Trim the height distribution and record translated prefixes.
  A determinant bounds the height of a second coordinate even
  without a monic relation there. A degree bound forces the
  two coordinates to be multiplicatively dependent.
created: 2026-12-27T09:20:15Z
updated: 2026-12-27T09:20:15Z
---

# theory/g0_cycles/L15585_total_excess_of_gap_sums/_proof

***

We prove the [[theory/g0_cycles/L15585_total_excess_of_gap_sums/_index|excess bound]].
Use binary logarithms except for $\ln$. All asymptotics are for $p$
tending to infinity with $C$ fixed. Put
$$
 \alpha=\log 3,\qquad L=\log\ell,\qquad
 \Delta=L^3/\ell^3,\qquad \log^+ x=\max(0,\log x)
$$
for $x>0$, and set $\log^+0=0$.

Sections 1 and 2 set up the arithmetic and the choice of
translations. Section 3 bounds the dimension and determinants of a
space of polynomial relations from a record of a few sums of digits.
Section 4 builds that record using the actual orbit. Section 5 uses
it to contradict small excess. Appendices A, B, and C prove the
arithmetic estimates used in these steps.

## 1. Trimming the heights

With the notation of the statement define
$$
 d=2^S-3^p,\quad \sigma=\operatorname{sgn} d,\qquad
 N_i=\sum_{t=0}^{p-1}3^{p-1-t}2^{A_{i+t}-A_i}.
$$
Iteration gives $d x_i=N_i$, with $d\ne0$. Each lap map has slope
different from one, so its unique fixed point gives the periodic
solution. Set $G=\gcd(N_0,|d|)$, $Q=|d|/G$, $X_i=N_i/G$, $Y=\log Q$,
$H=\log\max X_i$, and $W=\max y_i$.

Rotating the sum gives $2^{g_i}N_{i+1}=3N_i+d$, so the gcd at every
cut is $G$ since $d$ is prime to 6. The first and last summands show
that each numerator is prime to 2 and to 3, respectively. Thus
$$
 2^{g_i}X_{i+1}=3X_i+\sigma Q,\qquad (X_i,6Q)=1.    \tag{1}
$$
Here $(X_i,6Q)$ denotes a greatest common divisor. Equal sites force
identical future gaps by exact binary valuation. Primitivity
therefore gives distinct sites. A positive integer cycle here is a
cyclic trajectory on positive odd integers taking $x$ to
$(3x+1)/2^{v_2(3x+1)}$. On such a cycle, iteration gives
$d x_i=N_i$, so $Q=1,d>0$. A repeated word would already return
after its shorter block, whose affine map has positive slope
different from 1 and hence the same unique fixed point as each
iterate. The nontrivial cycle omits 1 since 1 is fixed. Multiplying
the steps shows $p<S<2p$ and
$$
 0<S-p\alpha=\sum_i\log(1+1/(3x_i))\le(1+\ln p)/(3\ln 2).
$$

The phases of $y_i$ form the grid $j/u$ with multiplicity $g$. The
two orientations of a pair whose lag times $s$ is nonintegral
contribute one mark below distance 1 and two at larger distance, by
comparing the two sums with floor and ceiling. At integral lag times
$s$ they contribute zero for equality and two otherwise. There are
$p(g-1)/2$ unordered pairs of equal phase. Thus the other pairs
supply the baseline, giving
$$
 D=\sum_{i<j,\ |y_i-y_j|\ge1}(1+[y_i-y_j\in\mathbb Z]).    \tag{2}
$$
Every forward drop in $y$ is at most $s-1<1$, hence $W<p$. From an
extreme at distance at least $W/2$ from a median take that date and
$\lfloor W/4\rfloor$ further dates forward from a high extreme or
backward from a low one. For $W\ge8$ they pair with the opposite
half. Each date is at distance at least $W/4$ from those partners.
Taking at least $W/4$ such dates gives $W\le8+8D/p$.

The separation estimate in Appendix A gives
$\max(2^S,3^p)/|d|\le p^{O(1)}$. Every summand of $N_i$ is bounded
by $2^W\max(2^S,3^p)$. At a minimum of $y$, the summand going to a
maximum of $y$ has size at least $2^W 3^{p-1}2^{-C\ell}$.
Consequently
$$
 H=Y+W+O_C(\ell),\qquad T\le Y+O_C(p\rho+\ell).
$$
Indeed $b\ge-1$ and the oscillation of $\log X_i+y_i$ is
$O_C(\ell)$. Its increments are $\alpha-s+\log(1+\sigma Q/(3X_i))$,
with corrections of one sign summing to $S-p\alpha$. Hence
$$
 \log X_i=T+b-y_i+O_C(\ell),\quad T\le H+O_C(\ell),\quad
 Y\le 2p,\quad T=O_C(p).    \tag{3}
$$

Now assume $\rho\le\ell^{-8}$. Write
$r_i(b)=\operatorname{dist}(y_i,[b,b+1])$ and call $[b,b+1]$ the
core. After trimming, the remaining span is less than one by (2),
since otherwise at least $(\lfloor p\sqrt\rho\rfloor+1)^2$ pairs
pay. The endpoints of the core are grid midpoints, so it misses at
most $2p\sqrt\rho$ dates. An exterior date at distance $r$ has at
least $p\min(1,r)-2p\sqrt\rho$ core partners. Indeed the opposite
end portion of length $r\le1$ includes at least $ur$ phase slots,
counting its closed inner end, since $r$ is a half-step multiple.
For larger distance all core dates qualify. Charging the distances
below $4\sqrt\rho$ trivially on missed dates and using at least
$p\min(1,r)/2$ partners for each larger distance gives
$$
 \sum_i\min(1,r_i(b))\ll p\rho .    \tag{4}
$$

For $k=\lfloor\rho^{-1/2}/16\rfloor$, at least half the starts stay
in $[b,b+1]$ through offset $k$ by the union bound. There are at
most $k+1$ lists of prefix totals, since for a starting phase
$z=\{y_i-b\}$ the totals there are $\lceil ts-z\rceil$,
$1\le t\le k$. Each list fixes $X_i$ modulo $2^k$ by iterating (1).
The distinct positive starting numerators are at most $2^T$. If
$T<k$, there would be at most one per list, impossible since
$k\le\sqrt p$. Thus
$$
 T\gg \rho^{-1/2}\ge\ell^4.
$$

Suppose $Y\le9T/10$. From (3) and this lower bound we have
$T\ll_C p\rho$. We show $T\rho\gg_C1/\ell$. This gives
$p\rho^2\gg_C1/\ell$, which cannot come from the floor $1/p$ in
$\rho$. If instead $D\le c(C)p^{3/2}/\sqrt\ell$ with sufficiently
small $c(C)>0$, then $\rho\le\ell^{-8}$ and we must have
$Y>9T/10\gg\rho^{-1/2}$. On positive integer cycles $Y=0$, and the
complementary range $\rho>\ell^{-8}$ already gives the desired
bound.

## 2. Choosing the translation lengths

Suppose contrariwise along a sequence in this branch that
$T\rho\ell\to0$. Define
$$
 \eta=\max\{\sqrt{T\rho\ell},1/L\},\qquad
 w=\eta/\ell,\quad \tau=w/\ell,\qquad n=\lceil4T\rceil.
$$
We use a long one-dimensional interval of exponents of length $K_0$
or a rectangle with lengths $K,B'$ where
$$
 K_0=\lceil Tw\ell^5\rceil,\qquad K=\lceil Tw L^4\rceil,\qquad
 B'=\lceil Tw/\ell^6\rceil .
$$
The positive lengths are at most $p^2$, $B'\le K\le K_0$, and
$Tw\gg\ell^3/L$. In both cases write $K_j$ for the chosen lengths.
We need times $h_j\ge1$ and integer totals $a_j$ with
$$
 \theta_j=h_js-a_j,\qquad v_j=3^{h_j}2^{-a_j},\qquad
 \sum K_j|\theta_j|\le\tau,\qquad
 R=\sum K_jh_j=o(T/\rho).    \tag{5}
$$
In the rectangle the two vectors $(h_j,a_j)$ must be independent.
The following budget suffices, including rounding of $B'$.
$$
 \frac{K^2+B'K_0}{\tau}
 \ll T^2w\ell L^8+T^2w+T\ell^6=o(T/\rho).
$$
Indeed $T\rho\ell\to0$, $\eta\to0$, and $\rho\le\ell^{-8}$.

Take $N=\lceil 8K/\tau\rceil$. By pigeonholing $0,s,\ldots,Ns$
modulo one into $N$ equal cells and reducing, find coprime $h,a$
with $1\le h\le N$ and $|\theta|=|hs-a|\le1/N$. Use these for the
first vector.

* If $h\ge4B'/\tau$, solve $ha'-ah'=1$ with $1\le h'\le h$. Then
  $|h's-a'|\le1/h+|\theta|$, so the rectangle works at time cost
  $O(K^2/\tau)$.
* If $h<4B'/\tau$ and $|\theta|\le\tau/K_0$, use the long interval,
  at cost at most $4B'K_0/\tau$.
* Otherwise $h<4B'/\tau$ and $|\theta|>\tau/K_0$. Solve
  $ha'-ah'=\operatorname{sgn}\theta$ with $h'$ in
  $[1/|\theta|,1/|\theta|+h)$, possible by coprimality. Then
  $|h's-a'|\le|\theta|$, and the rectangle costs
  $O((K^2+B'K_0)/\tau)$.

In particular $R=o(p)$ and
$$
 \sum K_j|\log v_j|\le\tau+R|s-\alpha|=O_C(\ell).
$$
Thus every monomial in the doubled box of lengths $2K_j$ has value
and reciprocal at most $p^{O_C(1)}$ at the vector $v=(v_j)$.

## 3. Entropy of records and the cost of relations

The Mahler measure $\mathcal M(F)$ of a nonzero polynomial in one
variable is the modulus of its leading coefficient times
$\prod_\xi\max(1,|\xi|)$ over roots with multiplicity. We first
derive general estimates, before constructing the records in Section
4.

Use a rectangle of monomials in $a=1$ or $a=2$ variables with
separate exponents in $[0,K_j)$, $K_j\le p^2$, and the doubled
rectangle with lengths $2K_j$ and $m$ entries. Digits are
independent uniform integers from 0 to $P=p^{20}$. A random set of
active positions, independent of the digits, includes each position
with probability at least half. Conditional on the realization, a
record with at most $2^E$ values is computed on active positions.
A difference means the polynomial formed by subtracting two digit
arrays for the same realization, setting inactive digits to zero.
Use all nonzero differences with equal records, over all
realizations. Include any specified extra generators from the
rectangle with integer coefficients of absolute value at most $P$.

**Truncated quotient.** In the doubled rectangle divide the rational
vector space by the span of shifts of generators by monomials
fitting there. Use all fitting shifts, including the translations by
$K_j$ in any subset of the coordinates. Use $B$ for the map into
this vector space and $f$ for its dimension. The integral images
generate a full lattice (clear denominators and use integer
elimination). No algebra structure is required. In particular the
difference of two equal-record polynomials maps to zero in each of
the translated original rectangles in the doubling.

Use binary Shannon entropy $\mathsf H$. For clarity, it is the
expectation of minus log probability. It is at most the log of the
support by concavity of log. The chain rule follows by factoring
probabilities, and conditioning reduces entropy by concavity of
$-x\log x$. The random choice of positions is made independently of
the digits, and the record may depend on the entire realization. For
a sum of independent random vectors in any abelian group the entropy
as a function of the set of summands has diminishing nonnegative
increments. Adding $X$ to an independent sum $U$ gives increment
$\mathsf H(X)-\mathsf H(X\mid U+X)$ by the chain rule. Adding
independent noise to the observation increases the conditional
entropy, by conditioning also on the noise. Telescoping in a fixed
order therefore gives
$$
 \mathsf H(\text{full sum})\le 2\,\mathbb E_{\rm set}
 \mathsf H(\text{restricted sum})    \tag{6}
$$
under the marginal condition. Indeed the contribution of an included
position is at least its increment after all earlier positions, and
it is included with probability at least $1/2$. No independence
between active positions is needed. In particular for a random
doubled box $Z$ we have $\mathsf H(BZ)\le 2^{a+1}E$, by splitting
into translates and using subadditivity. Thus $f\log(P+1)\ll E$ by
taking independent columns.

In fact $f\ll E/\ell$. In lattice coordinates every full determinant
made from columns of $B$ has modulus at most $2^{O(E+1)}$.

In lattice coordinates take any $f$ independent columns of $B$,
spanning a sublattice of index $D_0$ (absolute determinant by
ordinary integer elimination). The quotient modulo these columns has
representatives $Bz$ with integer $\|z\|_\infty\le mP+f$. Indeed the
real kernel plus those coordinate axes spans the whole space.
Subtract integer multiples of an independent system of the short
kernel shifts and the axes by rounding coefficients. For this
counting argument use digits up to $(P+1)^2-1$ in the form
$b+(P+1)b'$ with two independent digits, so the entropy bound
doubles. In the cube of side $S_0=(P+1)^2$, vectors with a given
residue modulo the columns translate injectively into distinct
residues in the cube enlarged by $mP+f$ at both ends, one
translation per residue. Hence any residue has probability at most
$$
 D_0^{-1}(1+2(mP+f)/S_0)^m\le 2/D_0.
$$
The last inequality follows from $m\le 4p^4$, $f\le m$, and
$2m(mP+f)/S_0\le 2m^2/(P+1)=o(1)$. Since the entropy of the
residue is at least minus log maximum probability, this proves
$\log D_0\ll E+1$.

**Expansion along one axis.** Suppose multiplication by the first
variable gives an operator $A$ on the quotient, with a basis of
monomial columns $U$ of first degree below the first length $K_1$.
Each column after applying $A^{K_1}$ must be the corresponding
shifted column in the doubled box. For the eigenvalues $\xi_i$
counted with multiplicity,
$$
 K_1\sum_i\log^+|\xi_i|\ll E+1.    \tag{7}
$$
All minors of $U^{-1}A^{K_1} U$ are ratios of replacement
determinants to $\det U$, hence bounded by $2^{O(E+1)}$. On the
exterior power of order equal to the number of expanding
eigenvalues, triangularization gives an eigenvalue of modulus
$\prod_i\max(1,|\xi_i|)^{K_1}$. The matrix entries there are the
minors by multilinearity. Bounding an eigenvalue by the maximum row
sum proves (7), since the dimension is at most $2^f$.

**Real evaluation.** Suppose the evaluation point $v$ is positive
coordinatewise, every fitting shift evaluates in absolute value to
at most $2^{-T/14}$, and $E\le\delta_0 T$, $\ell=o(T)$. Here
$\delta_0>0$ is a sufficiently small absolute constant. Every
nonzero real vector $G$ in the kernel satisfies
$$
 |G(v)|\le 2^{-T/16}\|G\|_\infty.    \tag{8}
$$
Quantize the real evaluation of a random doubled box to intervals of
size $\delta=2^{-T/15}$ by taking the floor after division by
$\delta$. Its entropy is $O(E+1)$. Indeed for a given active set the
evaluation for a fixed record meets at most two bins. For two sums,
knowledge of both bins leaves at most two possibilities for the sum
bin. To justify (6) with this rounding without accumulating errors
per digit, add **one** independent continuous uniform noise on
$[0,\delta]$. The function
$$
 h(U+N)-h(N)
$$
has diminishing nonnegative increments by the same conditional
entropy proof for finite summands, where $h$ is differential entropy
$-\int f\log f$. The increment formula follows by writing the
mixture density and conditional discrete probabilities. All
densities here are finite mixtures of uniform densities. This
function differs from the bin entropy by at most one bit in either
direction. Given the bin the noisy output lies in an interval of
length $2\delta$, whose entropy is at most $\log(2\delta)$ by
Jensen. Conversely the noisy output leaves at most two possible
bins, and the information about $U$ dominates that about its bin by
the chain rule. Apply the resulting bound separately in each of the
at most four subboxes.

Normalize $G$ to sup norm one. Join zero to $G$ by the straight
segment in the real kernel. Express the segment in a fixed basis of
short shifts, rounding each coefficient down, and at simultaneous
changes take the unit jumps separately. The resulting integer path
stays in the box of radius $1+mP$, starts at zero (use the exact
endpoint convention) and ends within $m2^{-T/14}$ of $G(v)$ in
evaluation. Each jump has evaluation at most $2^{-T/14}$ in absolute
value. Thus if (8) fails we can select $2^{\gg T}$ path points with
evaluations separated by $3\delta$, by first crossings of levels
spaced $4\delta$, reversing sign if needed. Apply the enlarged cube
count to a most probable bin, translating by these points. For the
two-digit cube the bin entropy is still $O(E+\ell+1)$, since the two
separate bins leave at most $P+3$ sum bins after scaling. The
translated sets are disjoint. Since $1/15-1/16=1/240$, the number
of selected points can be taken to be at least $2^{T/241}$ eventually.
Thus even the largest bin would have probability at most
$2\cdot 2^{-T/241}$ by the same cube enlargement. This contradicts
the entropy bound for small enough $\delta_0$, proving (8). This path
argument does not bound the length of the path.

The same estimate holds for complex coefficients at the price of a
factor two, by taking real and imaginary parts.

### Binary information on one axis

For a shorter record we will use binary digits on one axis only. We
give the Gaussian comparison in full.

**Binary lemma.** Let $\mathcal A\subset[0,M)\cap\mathbb Z$ have
$a>0$ members. Record a function of binary digits in these
positions, with at most $2^E$ values. If $E/a$ is sufficiently
small, the nonzero equal-record differences, read in ascending
powers, have a primitive common gcd $G$ with positive leading
coefficient satisfying
$$
 G\ \text{monic},\qquad
 \log\mathcal M(G)\ll E/a.    \tag{9}
$$
We use the gcd of the entire family. Zero roots need no restriction.

*Proof.* A collision exists. Its leading coefficient is a unit,
giving monicity. Form $G_+$ from all roots of $G$ outside the unit
disk with multiplicities, monic with real coefficients. If empty we
are done. On the real coefficient space of $\mathbb R[Z]/G_+$ let
$A$ be multiplication by $Z$, and let $e$ represent 1. Then $e$ is
cyclic, $A^{-1}$ is contracting in spectral radius, and
$|\det A|=\mathcal M(G)=m>1$. If $b_j$ are independent uniform bits
on $\mathcal A$, the sum $X=\sum b_j A^j e$ is determined by the
record. Its discrete entropy is at most $E$.

Here are details of the continuous comparison, using natural logs
for entropy through the end of the proof. The discrete entropy of
probabilities $p_i$ is $-\sum p_i\ln p_i$, bounded by the log of the
support size by Jensen. The relative entropy of positive densities
$f,g$ is $\int f\ln(f/g)$. Write $h$ for differential entropy
$-\int f\ln f$. For centered independent Gaussian noise $Z_0$ with
nonsingular covariance set $J(X,Z_0)=h(X+Z_0)-h(Z_0)$. For a finite
input this lies between zero and its discrete entropy. Concavity
gives the lower bound and the mixture density dominates the
probability times each component density for the upper bound. If
$Z_0'$ has the law of $Z_0+N$ for independent Gaussian $N$, possibly
singular, then
$$
 J(X,Z_0)-J(X,Z_0')
$$
is nonnegative and can only increase on adding an independent finite
summand to $X$. In fact it equals $h(Z_0+N)-h(Z_0)$ minus
$h(X+Z_0+N)-h(X+Z_0)$. For any such smoothed vector $V$, the gain
$h(V+N)-h(V)$ is the average over $z=N$ of the relative entropy of
the density of $V+z$ against that of $V+N$, by integration. Adding
an independent summand decreases this relative entropy by the
log-sum inequality, obtained by Jensen on $t\ln t$ with weights
proportional to the denominator densities. This proves both
statements, beginning with $V=Z_0$. All densities in the entropy
differences are Gaussians or finite Gaussian mixtures with finite
entropies.

The matrix $\Sigma=\sum_{k\ge1}A^{-k}ee^t(A^{-k})^t$ converges by
triangularization (powers decay exponentially times a polynomial),
is positive definite by cyclicity, and $A\Sigma A^t=\Sigma+ee^t$.
Taking determinants gives $e^t\Sigma^{-1}e=m^2-1$ by diagonalizing
the rank-one update after whitening. Take $Z_0$ with covariance
$(m^2-1)\Sigma/4$. Telescope $J(X,A^jZ_0)-J(X,A^{j+1}Z_0)$ for
$0\le j<M$. Each difference is nonnegative and their sum is at most
$E\ln2$. At an active index discard all the other independent
summands for a lower bound, and apply $A^{-j}$, which preserves
entropy differences by change of variables. After scaling by
$\Sigma^{-1/2}$ the two covariance matrices are proportional to $I$
and $I+uu^t$ with the same constant, where $u=\Sigma^{-1/2}e$ and
$\|u\|^2=m^2-1$. Orthogonal components cancel from the entropy
difference. Centering the bit, its two amplitudes are $\pm1$ in
noise standard deviations at the first scale and $\pm1/m$ at the
next. The gain difference is therefore $I(1)-I(1/m)$, where
$I(t)=h(Z+tB)-h(Z)$ for standard normal $Z$ and an independent
uniform sign $B$.

For clarity, the mixture formula gives
$I(t)=t^2-\mathbb E\ln\cosh(tZ+t^2)$. Differentiation under the
integral on $[0,1]$ is bounded by a constant times $1+|Z|$. Gaussian
integration by parts and
$\mathbb E\tanh(tZ+t^2)=\mathbb E\tanh^2(tZ+t^2)$
give $I'(t)=t\mathbb E\,\operatorname{sech}^2(tZ+t^2)$. The identity
follows by conditioning $B$ on $Z+tB$, whose conditional mean is
$\tanh(t(Z+tB))$, and using symmetry. On $[1/2,1]$ the derivative is
bounded below by a positive constant by restricting to $|Z|\le1$.
Hence $E\ln2\gg a\min(1,\ln m)$, proving (9). The covariance
calculation works in the full quotient, including Jordan blocks.
$\square$

## 4. Recording the translated prefixes

For a uniform origin $i$ on the lap, each exponent vector $e$ in the
box of lengths $K_j$ supplies a row starting at $j_e=i+e\cdot h$. It
is active if
$$
 r_{j_e+t}(b)\le w\qquad(0\le t<n).
$$
For each fixed row, failure has probability $O(T\rho/w)=o(1)$ by (4)
and the choice of $\eta$. Write $\phi(t)=\{y_i-b-ts\}$. Then on
active rows
$$
 y_{j_e+t}=b+\phi(t)-e\cdot\theta+z_{et},
 \qquad z_{et}\in\{-1,0,1\}.
$$
A nonzero adjustment requires $\phi(t)$ within $2w$ of zero on the
circle. Call these columns variable. For each fixed $t$, $\phi(t)$
is uniform on the $u$ midpoints of the phase grid. The chance of
being within $2w$ is at most $8w$, including when $2w$ is less than
half a grid step.

Restrict the origins as follows. Require row zero active, column
zero fixed, and at most $O(Tw)$ variable columns. Also require at
most $T/1000$ dates above $b+2$ in the interval $[i,i+R]$. For this
last condition the expected count is $O((R+1)\rho)=o(T)$ by (4) and
(5). Taking the implied constant on variable columns sufficiently
large, Markov's inequality leaves probability at least $3/4$ for all
requirements together. Under this conditioning each row is still
active with probability at least $1/2$.

Since $z_{e0}=0$, for active rows
$$
 A_{j_e}-A_i=e\cdot a,\qquad
 A_{j_e+t}-A_{j_e}=ts+\phi(t)-\phi(0)+z_{et}\qquad(0\le t<n).
$$
Use independent uniform integer digits $d_e$ from $0$ to $P=p^{20}$
at active positions. Record their sum and, for every variable column
$t$, the sum weighted by $2^{1+z_{et}}$. With the origin fixed, each
integer sum has at most $1+4p^4 P$ choices. The cost in bits
satisfies
$$
 E\ll Tw\ell=o(T).    \tag{10}
$$
Take any equal-record difference with coefficients $c_e$ and
polynomial $P_1$. We have
$$
 \sum_e c_e X_{j_e}=0.    \tag{11}
$$
Indeed, put $P_{j,t}=A_{j+t}-A_j$. The record gives
$\sum_e c_e 2^{P_{j_e,t}}=0$ for $0\le t<n$, including fixed columns.
For every $j$,
$$
 2^{P_{j,n}}X_{j+n}
 =3^n X_j+\sigma Q\sum_{t=0}^{n-1}3^{n-1-t}2^{P_{j,t}} .
$$
Since $P_{j,n}\ge n$ and $3^n$ is odd, the sum in (11) is divisible
by $2^n$. Its absolute value is at most $p^4P2^{T+1}<2^n$, since
$y_{j_e}\ge b-w$ on active rows.

At any active endpoint $t=j_e$ we have $b-1\le y_t\le b+2$. No
intermediate height from $i$ through $t$ exceeds $b+3+T/1000$, since
forward drops are less than one and there are at most $T/1000$ dates
above $b+2$. The homogeneous multiplier from any intermediate date
$r$ to $t$ is
$$
 2^{(\alpha-s)(t-r)+y_r-y_t}\le 2^{T/1000+O_C(\ell)} .
$$
For $r=i$ it is exactly $v^e$. Summing the inhomogeneous terms and
then applying (11) gives
$$
 |X_t-v^eX_i|\le Q 2^{T/1000+O_C(\ell)},\qquad
 |P_1(v)|\le2^{-T/12}.    \tag{12}
$$
Here $\log X_i\ge T-O_C(\ell)$ by (3) and $Y\le9T/10$.

### The first variable

Use as generators all equal-record differences from all the allowed
origins. The pure first-variable differences obtained by setting all
other digits to zero belong to this family. For some realization at
least half the first axis is active. In the long interval $K_1=K_0$
we have $K_0/2>E$ so there is a nonzero collision even using binary
digits only. In the rectangle we need a better bound on the cost of
recording the binary digits along this axis.

For the rectangle choose one realization with at least $K/2$
first-axis entries active, at most $O(T\tau)$ columns within $2\tau$
of phase zero, and at most $O(KT\rho/\tau)$ active first-axis
adjustments $z_{et}\ne0$ outside those columns. Indeed $o(K)$
first-axis entries are inactive in expectation. The other two
estimates follow by Markov's inequality with large constants. Use
the midpoint estimate at $\tau$ for the first, and (4) for the
second, since an adjustment outside these inner columns forces
$r_{j_e+t}(b)>\tau$ by (5). The unconditional expectation bounds
increase by at most $4/3$ under the earlier conditioning.

For the binary record the inner columns cost $O(T\tau\ell)$ bits. In
each other variable column subtract twice the recorded total. If
there are $c_t$ adjustments the residual sum has at most $1+3c_t$
possibilities. Concavity of the logarithm, padding by zero columns,
gives
$$
 E_b\ll\ell+T\tau\ell+Tw\log(1+O(K\rho/(\tau w)))\ll TwL .    \tag{13}
$$
Indeed $K\rho/(\tau w)=O(T\rho\ell L^4/w)=O(\ell L^5)$ and
$Tw\gg\ell^3/L$. Thus $E_b/K\ll L^{-3}$ and a binary collision
exists here too.

In either case strip off the initial power in a nonzero binary
collision on the first axis and change the sign if necessary. Add
the resulting monic polynomial with constant term $\pm1$ as a
generator, allowing the constant 1. Every generator and fitting
monomial shift still evaluates to at most $2^{-T/14}$ in modulus, by
(12) and the polynomial bounds on the monomial values and their
reciprocals. Thus (8) holds.

Let $F$ be the monic gcd of the pure first-variable generators,
including the extra equation. Write $f_1=\deg F<K_1$. It is integral
and has constant term $\pm1$ by the primitive product lemma, which
follows by reducing modulo each prime. The one-variable truncated
quotient is exactly $\mathbb Q[X]/F$. First reduce by the monic
generator. Each other generator can be multiplied by any residue
class using representatives of degree below $K_1$. All these
products fit inside the doubled interval, and polynomial division
there uses only fitting shifts of the monic generator. This
identifies the quotient, also when $F=1$. Restricting the same
records to that axis, the estimates of Section 3 give
$$
 f_1\ll Tw,\qquad
 K_1\log\mathcal M(F)\ll E+1 .    \tag{14}
$$
Indeed multiplication by $X$ has characteristic polynomial $F$ in
this quotient and (7) applies to the power basis.

In the long interval $\log\mathcal M(F)\ll\ell^{-4}$. By Appendix B
all roots have modulus one, since the measure is one and the
constant term is a unit. By Appendix A and (5),
$|1-v_1|\ge p^{-O_C(1)}$. Therefore
$$
 |F(v_1)|\ge 2^{-O_C(f_1\ell)},\qquad \|F\|_\infty\le2^{f_1}.
$$
Here and below this norm is the maximum coefficient modulus. As
$f_1\ell=o(T)$, this contradicts (8) for the kernel vector $F$,
including $F=1$.

In the rectangle $F$ divides every binary difference from the chosen
realization. Applying (9) to the axis with the binary record, and
using multiplicativity of measure and the integral quotient, gives
$$
 \log\mathcal M(F)\ll L^{-3}.    \tag{15}
$$

## 5. The second variable

Use variables $X,Z$ for the rectangle and write $v=v_1$, $v'=v_2$ in
this section. Use $h(x)$ for the logarithm of the Mahler measure of
the primitive integral minimal polynomial of a nonzero algebraic
number $x$, divided by its degree. We will use Appendix C in the
following form. If $x$ is an algebraic unit, $y\ne0$ is algebraic,
$$
 d_1=[\mathbb Q(x,y):\mathbb Q],\quad M=\max(2,d_1(h(x)+h(y))),
 \quad k=\lceil M+\log(2d_1)\rceil,
$$
then multiplicative independence implies $d_1\ll M^2 k^{600}$.

### Components above the first coordinate

Use the truncated quotient of Section 3 with all generators. Use
every fitting monomial shift throughout. For a fixed $Z$-row the
pure equations reduce the $X$-space exactly to $\mathbb Q[X]/F$, by
the one-variable division argument of Section 4. For each included
$Z$-shift, the other generators therefore have arbitrary multipliers
in that ring, since the reduced multipliers have degree below $K$.
Thus the quotient $V$ is a module for multiplication by $X$, and
$$
 f=\dim V\ll Tw.    \tag{16}
$$
There is no assumption that $Z$ acts on this entire space.

Let $A_0^r\parallel F$ with $A_0$ irreducible monic of degree $d_0$
and a root $x$ that is not a root of unity. Call such roots
nontorsion. Then
$$
 d_0>\ell^{10000}    \tag{17}
$$
eventually. Indeed the power-polynomial finiteness argument below
makes measure one equivalent to torsion for units. Run Appendix B
with size parameter $\lceil\ell^{10000}\rceil$ instead of $p$. The
resulting bound $\gg(\log L)^3/L^3$ exceeds the upper bound in (15)
eventually.

There is a generator whose leading coefficient as a polynomial in
$Z$ is nonzero at $x$. Otherwise choose active positions in the
first $d_0$ columns in $X$ and all $B'$ rows in $Z$, at least
$d_0B'/2$ positions on some realization by averaging. Vary just
these digits. Any nonzero equal-record difference on this
restriction has nonzero leading $Z$-coefficient of $X$-degree below
$d_0$, impossible. But $d_0 B'\log(P+1)/2>E$ by (10), (17). This
proves the assertion even if $B'=1$.

By coprime factor decomposition, over $\mathbb C$ the part at $x$
has coefficient ring $\mathcal R=\mathbb C[X]/(X-x)^r$. The
indicated generator has unit leading coefficient there (invert the
constant part and sum a finite geometric series in the nilpotent
part), so can be made monic in $Z$ of degree $<B'$. Consequently
this component of $V$ is the full algebra over $\mathcal R$ modulo
the generators. Reduce multipliers by the monic equation, multiply,
and reduce again. All the products fit, and division of a polynomial
of $Z$-degree $<B'$ or a product of two such polynomials uses shifts
of that monic generator of order at most $2B'-2-\deg_Z G$, where $G$
is the monic generator. Division anywhere in the doubled box uses
shifts up to $2B'-1-\deg_Z G$. The $Z$-degree of $G$ is unchanged in
making it monic, so the necessary shifts all fit. Conversely each
fitting shift dies in the full quotient. This also covers degree
zero, when the entire component dies. In particular an identity on
this component holds with the truncated kernel used in (8).

### A determinant for the short side

Let $(x,y)$ be any common zero above this $x$, and
$d_1=[\mathbb Q(x,y):\mathbb Q]$. All $d_1$ conjugate points give
independent evaluations, by interpolation on the full high-degree
components, so $d_1\le f$. For $y\ne0$ we have
$$
 d_1 h(x)\ll (E+1)/K,\qquad
 d_1 h(y)\ll (E+1)/B'.    \tag{18}
$$
The first inequality follows exactly as in (7), using a basis of
columns with $X$-degree below $K$ but any $Z$-degree in the doubled
box. The action of $X^K$ sends each of these to a column, and the
evaluations give the $x$-coordinates among the eigenvalues of $X$
with repetitions. The first coordinate is integral.

For the second inequality form the matrix whose columns in $V$ are
$$
 B(X^i Z^{j+B'})-t B(X^i Z^j),\qquad
 0\le i<2K,\quad 0\le j<B'.
$$
Here $B$ denotes the map in Section 3. On each component this is the
span of the images of $(Z^{B'}-t)$ times these monomials. The column
space splits into components because the multipliers include every
residue class modulo $F$. In a high-degree component it is precisely
the image of multiplication by $Z^{B'}-t$ since the first $B'$ rows
span. Its generic rank is full on that component. At a specified $t$
the rank loss is at least the number of distinct conjugate points
there with powered coordinate $y_\sigma^{B'}=t$, by their
independent evaluations. All other components have rank at most
their generic rank.

Let $s_0$ be the generic rank of the matrix. Take $s_0$ of these
columns and $f-s_0$ fixed monomial columns with determinant
$P_0(t)\ne0$ as polynomial. This is possible by completing a basis
over $\mathbb Q(t)$. In the integral image lattice $P_0$ is integral
with coefficient sum $\le 2^{s_0+O(E+1)}$ by the full determinant
bound in Section 3. A rank loss of $b_0$ forces divisibility by
$(t-t_0)^{b_0}$ by multilinear expansion at $t_0$. Thus $P_0$ is
divisible over $\mathbb Q$ by
$$
 \prod_\sigma(t-y_\sigma^{B'}),
$$
with repetitions, even when several conjugates merge. Taking
primitive parts and reducing products modulo each prime justifies
integral divisibility by the corresponding power of the primitive
polynomial. Its log measure is $B'd_1 h(y)$ by Appendix C. The
measure of any polynomial is at most its coefficient sum in absolute
values. Indeed integrate the natural log modulus around a circle of
radius $R>1$ avoiding the root moduli. Each linear factor
contributes mean $\ln\max(R,|\xi|)$ by the convergent series for
$\ln(1-z)$ inside the disk. Take $R\downarrow1$ in the bound by the
sum of coefficient moduli weighted by $R^j$. This proves (18),
including the possible nonunit leading coefficient.

### Separation and degree of the specialized equation

For $y\ne0$, (18) gives $M=O(\ell^7)$ in (D). Since
$d_1\le f\ll Tw\le p^2$, independence would give
$d_1\ll\ell^{4214}$, contradicting (17). Thus the pair is dependent.
In particular $y$ is a unit since $x$ is a nontorsion unit and thus
a nonzero power of $y$ is an algebraic unit, using monic equations
also for its inverse. We have uniformly
$$
 \max(|v-x|,|v'-y|)\ge p^{-C_5}.    \tag{19}
$$
For $y=0$ this follows from the lower bound $v'\ge p^{-O_C(1)}$ by
(5). Otherwise choose integers $a,b$ with $\gcd(a,b)=1$ and
$x^a y^b=\omega$ a root of unity by dividing a relation by its
exponent gcd. Complete the direction to a unimodular basis by
Bézout. The two new monomials generate $x,y$ by integral powers, so
the other monomial is a nontorsion unit $\gamma$. The two original
numbers are powers of it with absolute exponents $|b|,|a|$ times
roots of unity. Its sum of positive logarithms over all embeddings
is $\gg\Delta$ by Appendix B. The same holds for its inverse by the
unit norm. Thus $|a|+|b|\ll\ell^7/\Delta$. The order of $\omega$ is
at most $2d_1^2$ by the elementary facts below. Unless it is 1 its
distance from the positive ray is $\gg1/d_1^2$ by circle geometry.
When it is 1, the positive rational $v^a(v')^b$ differs from 1 by at
least $p^{-O_C(1)}$ by translation independence and Appendix A.
Indeed the two exponents are integers of polynomial size, inversion
handles negative time and separation outside the stated slope range
is immediate. If both errors in (19) were below $p^{-C_5}$, their
relative errors would be at most $p^{-C_5+O_C(1)}$ since the targets
and reciprocals are polynomially bounded. Taking the indicated
powers still leaves such a relative bound by a geometric sum.
Comparison to the unit-modulus product gives the same absolute
bound, impossible for large enough $C_5$.

Let $g_x(Z)$ be the monic gcd of the specialized generators in
$\mathbb C[Z]$ at $X=x$. This includes multiplicities and is defined
by the leading-coefficient result. It has
$$
 \deg g_x\ll \ell^9.    \tag{20}
$$
Indeed the $d_0$ conjugate specialized quotients of dimension
$\deg g_x$ are quotients of the corresponding local algebras modulo
$X-x$. Their contribution to expansion for $X$ is
$(\deg g_x)\log\mathcal M(A_0)$, bounded by $O((E+1)/K)\ll\ell$ as
in (18). Appendix B gives at least $c_*\Delta$ per copy. The
displayed looser exponent allows ample margin.

### Building one polynomial inside the rectangle

Construct a factor for each $A_0^r\parallel F$. For torsion use
$A_0^r$ itself, as every root on the unit circle is at distance at
least $|1-v|\ge p^{-O_C(1)}$. For a nontorsion factor choose a root
$x$ closest to $v$ among its own conjugates. If
$|v-x|\ge p^{-C_5}/2$ keep $A_0^r$. Otherwise use
$$
 \left(\prod_{\xi\ne x,\ A_0(\xi)=0}(X-\xi)
 \prod_{g_x(y)=0}\frac{Z-y}{\max(1,|y|)}\right)^r.    \tag{21}
$$
The factors in the second product include repetitions. They
annihilate the specialized quotient together, since they give a
scalar multiple of $g_x$. In the full local algebra this element
lies in the ideal generated by $X-x$, whose $r$-th power is zero.
The other conjugate components are killed by the first product. Thus
the product $P_*$ over all factors belongs to the truncated kernel
as soon as it fits. Indeed the low-degree components need only the
factor $(X-\xi)^r$, since $X$ acts there even without an action of
$Z$.

The total $X$-degree is $\le f_1<K$. Total $Z$-degree is
$O(\ell^9 f_1/\ell^{10000})<B'$ by (14), (17), (20). The coefficient
sum in absolute values is $2^{O(f_1+1)}$ by expansion and (15). For
the omitted root in (21) we have
$$
 \prod_{\xi\ne x}|v-\xi|\ \ge\ 2^{1-d_0}|A_0'(x)|
 \ \ge\ 2^{-O(d_0\ell)} .
$$
The first inequality is by closest choice. For the second, the full
Vandermonde has absolute value at least one by the nonzero integral
discriminant, and the determinant on the remaining roots is at most
$d_0!\,\mathcal M(A_0)^{d_0}$ by expansion. Each normalized
$Z$-factor at $v'$ costs only $O_C(\ell)$ bits by (19) when
$|y|\le2\max(1,v')$, and has modulus at least half otherwise.
Consequently
$$
 |P_*(v,v')|\ge 2^{-O_C(f_1\ell)} .
$$
For $F=1$ take the constant polynomial 1. Since $f_1\ell=o(T)$, the
lower bound and the coefficient bound contradict (8). Both
translation cases are now impossible. This proves the claims subject
only to the appendices.

**Elementary torsion facts used above.**

A monic integral polynomial with roots on the unit circle is a
product of cyclotomic polynomials. Indeed the polynomials on all
powers of the roots are integral by taking powers of the companion
matrix. Their coefficients are uniformly bounded by expansion, so
the union of their root sets is finite. The primitive-root factors
$\Phi_m$ are integral by monic division in
$Z^m-1=\prod_{k\mid m}\Phi_k$ and induction. If a root $\xi$ of an
irreducible factor $f$ of $\Phi_m$ has its $q$-th power in another
factor $k$ for a prime $q\nmid m$, then $f\mid k(Z^q)$. Reduction
modulo $q$ makes $f$ divide $k^q$ there, contradicting
squarefreeness of $Z^m-1$ by differentiation. Iteration gives
irreducibility since all primitive roots are obtained.
The degree of $\Phi_m$ is the number $\varphi(m)$ of primitive
residues. By inclusion-exclusion
$\varphi(m)=m\prod_{q\mid m}(1-1/q)\ge\sqrt{m/2}$, checking the
prime powers separately.

## Appendix A. Separation of the two powers

We prove the elementary separation
$$
 |\ln(3^h2^{-a})|\gg(2h)^{-C_*},\qquad h\le a\le2h,\quad h\ge1    \tag{A}
$$
for integer arguments. For $h>0$ and $a$ outside this range the
absolute logarithm is bounded below by an absolute constant. The
case $h=0$, $a\ne0$ is immediate. First
$\mathcal L(n)=\operatorname{lcm}(1,\ldots,n)\le(7/2)^n$. Check
$2^n\mathcal L(n)\le7^n$ successively by gcd through 600. For
$n>600$ put $b=\lceil n/6\rceil$. The integer
$\mathcal L(b)(6b)!/((3b)!(2b)!b!)$ is a multiple of
$\mathcal L(n)$. Each prime power $q^j$ in $(b,6b]$ contributes at
least one to the factorial quotient valuation since
$\lfloor t\rfloor-\lfloor t/2\rfloor-\lfloor t/3\rfloor-\lfloor t/6\rfloor$
is nonnegative and at least one on $[1,6)$, with $t=6b/q^j$. The
multinomial theorem at probabilities $1/2,1/3,1/6$ bounds the
quotient by $432^b\le(7/2)^{5b-5}$ for $b\ge101$, by the first case
and the ratio. This proves the induction.

Put
$m=2\lceil\log(4h)\rceil+1,\ f(t)=(t-2)^6(t-3)^7(t-4)^4/t^7,\ I_{ab}=\int_a^b f(t)^m\,dt/t$,
using subscripts for the endpoints. On $[2,4]$ one has
$|f|\le1/500000$. An integer certificate takes $b=10000$ and checks
at every $2b\le j<4b$
$$
 500000(j+1-2b)^6\max(|j-3b|,|j+1-3b|)^7(4b-j)^4\le b^{10}j^7
$$
by endpoint bounds on each mesh cell. On $[23/10,24/10]$ and
$[36/10,37/10]$ the respective lower bounds
$(3/10)^6(8/5)^4(1/4)^7$ and
$(8/5)^6(3/5)^7(3/10)^4/(37/10)^7$ exceed $2^{-22}$.

The Laurent constant $c_m$ of $f^m$ is nonzero by alternating signs,
with $|c_m|<2^{33m}$ by coefficient sums. The coefficient at $-j<0$
is divisible by $12^j$ since choosing $7m-j$ variable factors from
the numerator loses at most twice that many twos and that many
threes from $2^{14m}3^{7m}$. Integrating nonconstant terms therefore
leaves denominators dividing $\mathcal L(10m)$ at endpoints 2, 3,
and 4. For $I=(a-2h)I_{23}+(a-h)I_{34}$ the two summands are
nonnegative and at least one multiplier is nonzero. Hence
$$
 I>2^{-22m-6},\quad \mathcal L(10m)I\le h((7/2)^{10}/500000)^m
 <h(3/5)^m<1/2,\quad
 I-c_m(a\ln2-h\ln3)\in\mathcal L(10m)^{-1}\mathbb Z.
$$
The distance of $I$ to $\mathcal L(10m)^{-1}\mathbb Z$ is $I$
itself, so $|c_m(a\ln2-h\ln3)|\ge I$, proving (A). The finite
inequalities are checked by the accompanying program.

## Appendix B. The measure gap

For nonzero integral $f$ of degree at most $2p^3$,
$$
 \mathcal M(f)>1\quad\Longrightarrow\quad
 \log\mathcal M(f)\ge c_* L^3/\ell^3    \tag{B}
$$
eventually for an absolute $c_*>0$. The measure is multiplicative by
definition. It suffices to consider a monic irreducible factor with
some root outside the unit circle, since a leading coefficient of
modulus at least two suffices immediately. Denote its $d_0$ distinct
nonzero roots by $\xi_i$. Write $f_a=\prod_i(Z-\xi_i^a)$ for
$a\ge1$. This is integral, as the characteristic polynomial of
multiplication by $Z^a$ modulo the monic factor, diagonalized by
evaluation. It is a power of one irreducible polynomial since a
rational polynomial vanishing at one $\xi_i^a$ vanishes at all by
substitution. Different powers have disjoint root sets by their
different maximum moduli.

At most $\log d_0$ primes $q$ cause collisions in the $q$-powers.
Raise the set successively to distinct such primes. A witnessing
pair with quotient of order $q$ remains distinct until its turn, and
each turn at least halves the size by equal multiplicities. For
other primes $f_q\equiv f_1\bmod q$ by the following calculation.
Reduce the matrix for multiplication by $Z$ modulo $q$ and
triangularize over a splitting field, obtained by successively
adjoining roots via irreducible polynomial quotients. Taking the
$q$-th matrix power raises the diagonal to $q$-th powers. The
symmetric sums are in the prime field, so they are fixed by this
operation by the binomial theorem. Thus
$|\prod_i f_q(\xi_i)|\ge q^{d_0}$, since evaluating $(f_q-f_1)/q$
gives a nonzero integral multiplication determinant.

Take $k=\lceil20\ell/L\rceil,\ s_0=k^2$. Choose $s_0$ noncolliding
primes in $[\ell,C_1k^2L]$ for a sufficiently large absolute $C_1$.
This is possible since $\binom{2n}n\ge4^n/(2n+1)$ and its exponent
at each prime $q$ is at most $\lfloor\log_q(2n)\rfloor$ by the
factorial floor counts. Hence $\pi(2n)\ge(2n-\log(2n+1))/\log(2n)$.

Use the Vandermonde on the original roots with multiplicity $k$ and
the selected powers with multiplicity one, of size $N=d_0(k+s_0)$.
The row of order $a$ at $w$ has entries $\binom ja w^{j-a}$ for
$0\le j<N$, zero for $j<a$. The absolute determinant is the product
over pairs of distinct nodes of the distance raised to the product
of their multiplicities. In the ordinary alternating determinant
split each node of multiplicity $b$ into $w+it,\ 0\le i<b$, divide
by the within-cluster Vandermonde and take the lowest remaining
term. The distinct Taylor orders $0,\ldots,b-1$ give these rows.
Within each root set the distance product has square of modulus at
least one by the nonzero integral discriminant (the product of
derivatives up to sign). Between sets the product is the modulus of
a nonzero integral multiplication determinant. The preceding
$q$-divisibilities and the row length bound $N^{a+1/2}\max(1,|w|)^N$
yield
$$
 k d_0 s_0 L
 \le \tfrac12 d_0(k^2+s_0)\log N+
 N(k+\textstyle\sum q)\log\mathcal M(f_1).
$$
Here $\log N\le4\ell$ eventually, so the first term uses at most a
quarter of the left side. Since $N\ll d_0 k^2$ and
$\sum q\ll k^4 L$, division gives $\log\mathcal M(f_1)\gg k^{-3}$,
proving (B).

## Appendix C. Degree bound with one algebraic unit

Use $h(z)$ as in Section 5. The local notation below is independent
of the cycle parameters. In a field of degree $d$ containing $z$,
$d h(z)$ is the sum of positive logs over the embeddings plus
$d/\deg z$ times the log of the positive leading coefficient of the
primitive minimal polynomial.

**Degree lemma.** Let $x$ be an algebraic unit, $y\ne0$ algebraic,
$d=[\mathbb Q(x,y):\mathbb Q]$, and $d(h(x)+h(y))\le M,\ M\ge2$. Set
$k=\lceil M+\log(2d)\rceil$. For multiplicatively independent
coordinates,
$$
 d\ll M^2 k^{600}.    \tag{D}
$$

Here independence means that $x^a y^b=1$ for integers $a,b$ implies
$a=b=0$. The bound needs only a fixed exponent of $k$. We include
the argument to cover the possible denominator of $y$.

### Denominators and orbits

We recall elementary algebra used below. In characteristic zero
there are as many embeddings as the degree, by extending over one
generator at a time using the simple roots of its minimal
polynomial. In a common splitting field they extend to
automorphisms, by adjoining the remaining roots. Consequently
conjugate sets are transitive and invariants are rational (all roots
of an invariant's irreducible polynomial coincide). Sums and
products of algebraic integers are integral since the monomials
below the monic degrees span a finite integral module stable under
them, so their multiplication matrices give monic equations.
Rational algebraic integers are integers by clearing denominators.
In particular the absolute product of conjugates of a nonzero
algebraic integer is at least one.

**Denominator details.** Let $a$ be the positive leading coefficient
for $y$, of degree $d_y$. For any subset of the $d_y$ distinct
conjugates the product multiplied by $a$ is integral. Indeed take
the monic polynomial on all such scaled products of the given
cardinality. Its coefficient of index $j$ is $a^j$ times an integral
symmetric polynomial in the roots of individual degree at most $j$.
Such a symmetric polynomial uses at most $j$ elementary symmetric
factors in each term. To see this, cancel its leading lexicographic
monomial with sorted decreasing exponents by the product of
elementary functions of indices equal to the column lengths of the
exponent diagram, and repeat in fixed total degree. The number of
factors is the largest exponent. The subtracted product has no
larger individual degree and has leading coefficient one, so the
cancellation terminates. This proves integrality. Reduction modulo
each prime gives $h(y^b)=b h(y)$ for
positive integers $b$. In detail, the polynomial
$a^b\prod_\xi(Z-\xi^b)$ is the resultant, up to sign, of the
primitive polynomial and $U^b-Z$ in $U$. Modulo any prime it is
nonzero since it is the determinant of multiplication by the nonzero
reduced polynomial modulo $U^b-Z$ over the rational function field
in $Z$, a field extension by substitution $Z=U^b$ (the powers below
$b$ are independent by exponents modulo $b$). Over characteristic
zero taking the product over the roots of $U^b-Z$ gives the claimed
formula. Thus this polynomial is primitive, a power up to sign of
the primitive minimal polynomial by transitivity. Inversion
preserves height by reversing coefficients.

Consequently a polynomial with algebraic integer coefficients in the
conjugates of $y$, of individual degrees $\le R$, becomes integral
on multiplying by $a^R$, by grouping the factors of each monomial in
$R$ squarefree layers. In particular the norm of an integral
polynomial value of degree $D_0$ at $x^m,y^m$ has denominator
dividing $a^{mD_0 d/d_y}$. When the sums of absolute coefficients
are bounded by $B_0$ the cleared norm has log modulus at most
$$
 d\log B_0+mD_0 M .
$$
For a determinant on $r$ embedding rows (also with Taylor
coefficients) at this power, whose entries have degree at most $D_0$
before powering, or an integral combination of minors on the same
rows, the geometric mean of the absolute conjugates if nonzero is at
least $2^{-r mD_0 M/d}$. Indeed in the product over all
automorphisms of a splitting field, each conjugate of $y$ occurs in
the row arguments exactly $r$ times the group size divided by $d_y$.
Clear as just proved. The estimate counts denominators once per row
even for a determinant. In combining upper and lower bounds one can
use separately the archimedean and leading-coefficient terms of $M$.

We exclude primes dividing $a$ in all Frobenius arguments. There are
at most $M$ of them, zero for units. Work in $R=\mathbb Z[1/a,x,y]$,
free of rank $d$ over $\mathbb Z[1/a]$. Indeed it is finite by monic
equations after localization, and the lattice basis argument by
coordinate elimination works after inverting $a$ (or take the module
spanned by the bounded monomials before localization). Divisibility
in norms at the remaining primes is preserved on clearing the
indicated denominators.

We use that two coprime plane polynomials of total degrees $a,b$
have at most $2ab$ common points over the algebraic closure. After a
generic linear change their leading coefficients as polynomials in
the second variable are constants. The determinant for the shifted
coefficient rows with multipliers of degrees below $b,a$
respectively is nonzero by coprimality over the rational function
field (clear content). It has degree at most $2ab$ in the first
variable by expansion and vanishes at every common first coordinate.
This first proves finiteness, then choose a change separating all
these points. Rational coprime polynomials stay coprime here by
taking all conjugates of a normalized common factor. These arguments
use polynomial factorization over fields, obtained by the
one-variable division algorithm and clearing primitive content
successively.

Write $S$ for the set of conjugate pairs. At most $\log d$ primes cause
collisions in the points $S^q$ obtained by simultaneous powering.
Apply distinct bad primes successively. A pair with coordinatewise
quotient of order $q$ survives distinctly until its turn, and equal
fibers by transitivity give a decrease by at least a factor two each
time. Different positive powers give disjoint orbits for an
independent pair. Otherwise a permutation of the conjugates
identifies the two powers, and iteration along a permutation cycle
gives roots of unity.

### A polynomial with many vanishing derivatives

Work at large $d$. For a polynomial, vanishing to order $t$ means
vanishing of all coefficients of total order less than $t$ in its
translated Taylor expansion. We call that coefficient list the jets
below order $t$. We use the following construction at $S$, and also
at a noncolliding $S^q$ for $q\le k^{120}$. Call the current orbit
$S_0$, its expansion sum at most $M k^{120}$, and let $b$ be the
smallest total degree of a nonzero rational polynomial vanishing on
it. Then $b\le 2\sqrt d$ eventually by counting monomials against
the field dimension. The powered orbit still has degree $d$ since it
has $d$ distinct conjugates. A minimal polynomial $F$ in this sense
is rationally irreducible by evaluation at one point. Whenever
$b M k^{180}\le d$, there exists a nonzero integral polynomial $P_0$
with coefficients in $\{-1,0,1\}$ of total degree at most
$D_0=b k^4$, vanishing to order at least $k$ on $S_0$.

To see this, use the matrix of Taylor coefficients of total orders
below $k$ on all these points, with the $n_0=\binom{D_0+2}2$
monomials as columns. Its row space is rational by uniqueness of row
reduction and conjugation invariance. Its rank $r$ is $O(k b D_0)$,
since the multiples of $F^k$ lie in the kernel. For any choice of
$r$ independent rows, their maximal minors are proportional to a
primitive integral list. The common scalar is an integral
combination of these minors by primitivity, so the preceding
determinant estimate applies. A row at $(z,t)$ has entries bounded
by $(2D_0)^k\max(1,|z|,|t|)^{D_0}$. Take the geometric mean over all
conjugates of the nonzero minors, using the norm of the scalar. Each
of the $r$ rows sees the mean logarithmic expansion at most
$M k^{120}/d$. Thus the log of the largest primitive minor is at
most
$$
 O(r k\log(2D_0)+ r D_0 M k^{120}/d)=o(n_0),
$$
since $D_0 M k^{120}/d\le k^{-56}$ and $r/n_0=O(k^{-3})$. Normalize
a largest column minor to the identity. Entries have modulus at most
one by replacement determinants. The group of column sums modulo
$\mathbb Z^r$ has size at most the largest primitive minor $M_0$.
Indeed the lattice generated by the columns contains $\mathbb Z^r$,
and its covolume is an integer combination of the normalized
determinants by expanding a lattice basis in the columns, hence at
least $1/M_0$. Here the existence of a lattice basis follows after
clearing denominators by taking a smallest positive first coordinate
and inducting on the remaining coordinates. There are at most
$M_0(2n_0+1)^r=2^{o(n_0)}$ binary images. Subtract a collision.

### Small minimal degree

Write $(z,t)$ for a point of $S_0$. Throughout this case exclude the
primes dividing the leading coefficient $a$. For a prime
$k^6\le q\le k^8$, divisibility of the norm of $P_0(z^q,t^q)$ by
$q^{kd}$ forces vanishing. Indeed its log absolute cleared norm if
nonzero is at most
$$
 d\log n_0+D_0 q M k^{120}=O(dk),
$$
less than $(kd/2)\log q$ eventually.

Suppose that at the original orbit or any of the allowed
noncolliding powers we have
$$
 b\le \min(\sqrt d/k^{20},\,d/(M k^{180})).    \tag{22}
$$
Use this orbit for the construction. Necessarily $F^k\mid P_0$.
Otherwise remove the exact power $F^j$, $j<k$. The curve is smooth
at the orbit since a nonzero partial derivative has lower degree and
cannot vanish there. The quotient still vanishes there,
contradicting $2bD_0<d$ by the intersection bound. Use primitive
integral $F$. The quotient is integral by clearing content. Since
$F(z^q,t^q)\equiv F(z,t)^q\bmod qR$ in $R$, we get divisibility by
$q^{kd}$ for the norm.

For each such prime, $F$ divides $P_0(X^q,Y^q)$ by the same
intersection bound, since $2bqD_0\le 2d/k^{28}<d$. This inclusion
forces too many components. Factor $F$ over the algebraic closure into distinct
irreducible components, permuted transitively by conjugation
(normalize one coefficient). Neither coordinate is a factor. For an
irreducible component the differences of exponent vectors of its
terms span rank one or two.

* In rank two, exclude primes dividing one fixed nonzero two-row
  determinant of differences, of absolute value $O(b^2)$. All
  components have the same support, since conjugation does not
  change the exponents. Multiplication of the two coordinates by
  $q$-th roots of unity gives $q^2$ different translates per
  component, since a stabilizer must multiply all terms by the same
  scalar. Except for at most $\log b$ additional primes the
  translates from different components are disjoint as lists of
  curves. Indeed partition the components by equivalence under
  translations by roots of unity of orders dividing the product of
  the primes treated so far. The classes have equal size by
  conjugation. A new prime witnessing a translate between two
  components increases the class size by at least a factor two,
  unless the pair was already equivalent. In that event the two
  translating elements differ by a stabilizer, impossible since its
  order has no factor $q$ by the determinant test. There are
  $\gg k^8/\log k$ primes in the stated interval by the binomial
  estimate in Appendix B, before excluding $O(k)$ primes. For a
  remaining prime the pullback of $P_0$ is divisible by all $q^2$
  translates, hence $q D_0\ge q^2 b$, impossible.
* In rank one, after extracting a monomial the component on the
  nonzero torus is $X^uY^v=\gamma$ for a primitive signed direction
  $(u,v)$. This follows by factoring
  a polynomial in that Laurent monomial. Its constant $\gamma$
  cannot be torsion by independence at the orbit and transitivity.
  The image under the $q$-power map has constant $\gamma^q$, and is
  the full corresponding curve on the torus by completing the
  primitive direction to an integral basis. Thus $P_0$ contains
  these binomial factors, by substitution in that basis. The
  constants within each image are distinct outside at most $\log b$
  exceptional primes by the collision argument. Across different
  primes the sets are disjoint by the permutation argument. Each
  image contributes the original total degree after clearing
  monomials. More than $k^4$ such primes contradict the degree of
  $P_0$.

### Large minimal degree

We have excluded (22). Assume for contradiction $d>M^2 k^{600}$.
Then $\sqrt d/M>k^{300}$, so every minimal degree just considered
exceeds $\sqrt d/k^{20}$. Use the original orbit from now on. We
justify extrapolation at many primes without assuming anything about
ramification.

In the localized ring $R$ use the trace pairing
$(z,t)\mapsto\operatorname{Tr}(zt)$ in a module basis. Its nonzero
determinant has prime factors outside $a$ of total log mass with
multiplicity $O(dk)$. To see this, choose a field basis of monomials
of degree below $d$. Indeed their spans by increasing degree grow
strictly from dimension one until they contain the entire field,
since equality at successive degrees gives stability under
multiplication by $x,y$. The trace determinant in this field basis
is the square of the matrix determinant of their values under the
embeddings, which is nonzero since polynomials interpolate the
distinct pairs. It equals the module determinant times the square of
the determinant of the coordinate change with entries in
$\mathbb Z[1/a]$. The latter determinant has nonnegative valuations
outside $a$. Each conjugate of $y$ occurs $d/d_y$ times in the
embedding rows, so clearing the square costs at most $a^{2d^2/d_y}$.
Expanding the determinant and including the denominator cost gives
log modulus at most
$$
 2\log(d!)+2d M=O(dk).
$$
Hence outside $O(k)$ primes the trace pairing has rank greater than
$3d/4$ modulo $q$, since losing $j$ ranks forces divisibility by
$q^j$ by row elimination modulo $q$.

Over a finite splitting field of the reduced commuting
multiplication matrices for $x,y$, triangularize simultaneously by
taking a common eigenvector and passing to the quotient. The trace
form is a sum of rank-one forms at the diagonal pairs. Thus more
than $3d/4$ distinct pairs occur and more than $d/2$ occur singly,
because $t$ distinct pairs require at least $2t-d$ singletons. The
next lifting argument works at any precision, denoted temporarily by
$k$ in this paragraph and the next. Each single pair lifts to a free
rank-one summand modulo $q^k$ after extending scalars. Here are
details. Enlarge the finite field to separate pairs by $x+c y$, and
lift it to a ring $A$ by taking a monic integral lift of its
defining irreducible polynomial over $\mathbb Z/q^k$. These finite
fields are simple because the multiplicative group is cyclic. Indeed
multiply elements realizing the maximal prime-power order parts, and
use that a polynomial of that resulting degree has at most that many
roots. Arbitrarily large finite extensions here can be obtained by
taking the splitting fields of $Z^{q^n}-Z$, which has distinct
roots. Elements nonzero modulo $q$ are units by a finite geometric
series. Lift $c$ arbitrarily. Every simple root of the
characteristic polynomial lifts by adding $q^j t$ at stage $j$,
solving the linear congruence using the nonzero derivative. Split
off the corresponding linear factors. They and the residual
polynomial are pairwise comaximal by unit differences and
evaluation. The Chinese remainder projections, using
Cayley-Hamilton, give invariant summands for both matrices. Lift
bases of the projected images modulo $q$ by projecting lifts.
Together they form a basis by the unit determinant, so the simple
summands have rank one.

On each such summand both matrices act by scalars
$\tilde x,\tilde y$. The Taylor coefficients of $P_0$ below order
$k$ vanish there since they vanish as elements of $R$. The residue
Frobenius lifts to an endomorphism of $A$ by sending the defining
generator to the lifted root reducing to its $q$-th power (the
irreducible polynomial is separable, since finite-field Frobenius is
bijective). Thus the jets vanish also at the transformed scalars,
which agree modulo $q$ with $\tilde x^q,\tilde y^q$. Taylor
expansion gives zero at that latter pair modulo $q^k$. To deduce the
norm divisibility, take the same monic ring lift over
$\mathbb Z/q^{kd}$, lift the change of basis arbitrarily, and
compute the determinant in it. More than $d/2$ columns vanish modulo
$q^k$. Divisibility descends to the localized base and hence to
cleared integers since the extension is free with basis starting
with 1.

In this large-degree case use the construction with jet order $k^3$
and $D_0=b k^{10}$ instead. Indeed $r/n_0=O(k^{-7})$, so the log
minor bound divided by $n_0$ is
$O(k^{-7}(k^3\log(2D_0)+D_0 M/d))=o(1)$. Exclude primes dividing
$a$. Use good noncolliding primes $q\in[k^{94},k^{100}]$ and good
primes $l\in[k^{34},k^{36}]$, where good means the stated trace
rank. For a Taylor coefficient of total order $j<k$ of the auxiliary
polynomial, the preceding lifting argument gives norm divisibility
at $S^q$ by at least $q^{(k^3-j)d/2}$ since its vanishing order at
$S$ is at least $k^3-j$. In the lifting calculation use precision
$k^3-j$. The log cleared norm upper bound if nonzero is
$$
 d(\log n_0+k\log(2D_0))+D_0 q M=O(d k^2).
$$
Thus all these jets vanish at $S^q$. Apply the same lifting argument
at $l$, still in the original ring, to the pair $x^q,y^q$ on the
simple summands. Frobenius commutes with the $q$-th power there. The
norm divisibility at $S^{ql}$ is at least $l^{kd/2}$, whereas the
log upper bound is $d\log n_0+D_0 q l M=O(dk)$. We get vanishing for
every such product.

Every $S^q$ lies on a rational irreducible factor of $P_0$ of degree
at least $\sqrt d/k^{20}$. There are at most $2k^{30}$ such factors.
By the binomial estimate of Appendix B, the two prime intervals
supply respectively more than $k^{98}$ and more than $2k^{30}$
primes even after $O(k)$ exclusions, for all sufficiently large $k$.
More than $k^{98}$ good noncolliding choices of $q$ give one factor
containing more than $k^{66}$ disjoint orbits. It divides
$P_0(X^l,Y^l)$ for every indicated $l$, since
$2l D_0^2\le 8 d k^{56}$. Repeat the component argument above with
this factor. In rank two its degree times $l$ exceeds $D_0$ for a
prime outside the exclusions. In rank one more than $2k^{30}$
distinct images do the same. This proves (D).
