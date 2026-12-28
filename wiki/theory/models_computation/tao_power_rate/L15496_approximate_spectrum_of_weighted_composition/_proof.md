---
name: theory/models_computation/tao_power_rate/L15496_approximate_spectrum_of_weighted_composition/_proof
desc: |
  A root with slowly growing inverse mass can be moved into any
  ternary unit class. Put a long odd path above it and lift into
  the basin of one. Two children of a power of two witness the
  range defect. An infinite product detects escape at a fixed site.
tags: []
sources: []
created: 2026-12-26T08:34:46Z
updated: 2026-12-26T08:34:46Z
---

# theory/models_computation/tao_power_rate/L15496_approximate_spectrum_of_weighted_composition/_proof

***

Use the notation of
[[theory/models_computation/tao_power_rate/L15496_approximate_spectrum_of_weighted_composition/_index|L15496]].
Only §6 uses the input on the minimum weighted level.

## 1. Mass at a fixed level

The predecessors of $y$ are $2y$ and, only when $y\equiv2\bmod3$,
$(2y-1)/3$. Both domains are closed under the map and under taking
all predecessors. Write $V_n(y)$ for the sum defining $W_n(y)$
without the unit restriction on $x$. In particular $V_0=1$.
The columns of $L^n$ have disjoint supports. Thus
$$
 \|L^n f\|_p^p=\sum_{y\in D}V_n(y)|f(y)|^p,\qquad
 \|L^n\|^p=\sup_{y\in D}V_n(y).
 \tag{1}
$$
The norm for one step is finite since each target has at most two
predecessors and both weights are bounded.

In the coordinate $x+1$ an odd inverse step multiplies by $2/3$,
and an even one doubles and subtracts one. After $h$ even and
$n-h$ odd inverse steps,
$$
 x+1=2^h(2/3)^{n-h}(y+1)-d,\qquad 0\le d\le 2^h-1.
$$
Indeed each subtraction contributes at most two to the power of
the number of subsequent doublings. Thus there are at most $2^h$
integer sources for fixed $h,n,y$. This gives
$$
 V_n(y)\le b^{pn}\sum_{h=0}^n(2/3^r)^h
           \le b^{pn}/(1-2/3^r).
 \tag{2}
$$
For $|\lambda|>b$ the geometric series in $L/\lambda$ therefore
converges in norm and gives the inverse of $I-L/\lambda$.

The inverse words and all their unit tests are determined by the
target modulo $3^{n+1}$, since an odd inverse step costs one trit.
At any depth both domains give the same set of unit rows. Indeed
arbitrarily large powers of two attain every unit residue modulo
$3^j$. Cubing successively from $4=1+3$ gives
$v_3(4^{3^i}-1)=i+1$, so $4$ has order $3^{j-1}$ and $2$ has order
$2\cdot3^{j-1}$ modulo $3^j$ for $j\ge1$.

The units are forward invariant. In inverse time, once a path leaves
the units only doublings are possible. Partition paths leaving the
units according to their first exit, after $i$ unit steps. Replace the
odd exit and all later steps by even steps. At fixed $i$ this gives
an injection into paths counted by $W_n$ and costs just the weight
ratio $(b/a)^p$. Consequently at every unit target
$$
 W_n(y)\le V_n(y)\le(1+n(b/a)^p) W_n(y).
 \tag{3}
$$

## 2. The least mass

Splitting the unit paths gives $W_{n+j}(y)\ge W_n(y)m_j$, hence
$m_{n+j}\ge m_n m_j$. In view of (2) and the all-even path,
$\ln m_n/n$ has finite upper and lower bounds. Its limit is its
supremum by writing $n$ as a multiple of any fixed positive integer
plus a remainder. Thus $\rho$ exists.

Starting at any unit root $y$, the list $y,2y,4y,8y$ contains
a term congruent to $2$ or $8$ modulo nine, by cycling through
$1,2,4,8,7,5$. Exactly those two classes permit an odd unit
predecessor. Thus some four-step path takes one such predecessor
and otherwise even ones. Counting it and the all-even path
gives $m_4\ge 2^{-4r}(1+3^r)$ and $\rho>a$.

Fix $1<t<\min(r,2)$. Average $\sum_{T^nx=y} G_n(x)^t$ over all
positive target representatives $1\le y\le 3^n$, using all sources.
A fixed inverse word with $j$ odd steps is possible on exactly one
residue class modulo $3^j$. After $i$ odd steps on their prescribed
class, changing $y$ by $3^i$ changes the current site by a power
of two. Therefore each further odd step selects one new trit.
Every admitted inverse step preserves positivity. The mean is
$$
 \sum_{j=0}^n \binom nj 3^{-j} (3^j/2^n)^t
     = A(t)^n,\qquad A(t)=(1+3^{t-1})/2^t .
$$
For $n\ge1$ some unit target has sum at most $3A(t)^n/2$.
Taking the power $r/t$ of this bound also bounds $W_n$ there,
since $r/t>1$. The function $\ln A(t)$ is strictly convex and
vanishes at $1$ and $2$. Hence $\rho\le A(t)^{s/t}<1$.

## 3. Producing a large middle level

Let $\rho<|\lambda|<b$, and fix $\rho^p<R<|\lambda|^p$. As
$m_N/R^N\to0$, it takes infinitely many successive strict record
lows, including $m_0=1$ as the initial comparison. At each such
$N$ choose a unit minimizer $z_N$. For $0\le j\le N$,
$$
 W_j(z_N)m_{N-j}\le m_N\le R^j m_{N-j}.
$$
Along a subsequence, each fixed number of initial ternary digits
stabilizes by diagonal selection. Call the limiting unit $z$.
Evaluate rows at such units by their finite residue rules. Then
$W_j(z)\le R^j$ simultaneously for all $j$.

For any $M\ge1$, choose $k\ge0$ so $z'=2^k z\equiv-1\bmod 3^M$
using the order of two. Prepending $k$ even inverse steps gives
$$
 2^{-rk}W_j(z')\le W_{j+k}(z)\le R^{j+k}.
$$
By (3), $V_j(z')\le(1+j(b/a)^p)(2^rR)^k R^j$. The prescribed
class also admits $M$ consecutive odd predecessors, since each
one multiplies the shifted coordinate by $2/3$. Thus
$V_M(z')\ge b^{pM}$. With $M,k$ fixed, choose $N\ge M$ so large
that $V_{N+1}(z')\le |\lambda|^{pN}$. This last choice need not
be uniform in the desired size of the middle level.

Choose a power of two $y>2$ in the class of $z'$ modulo $3^{N+2}$.
This preserves the specified row values. For the coordinate vector
$e_y$ put
$$
 f=\sum_{j=0}^N\lambda^{-j}L^j e_y,\qquad
 (L-\lambda I)f=\lambda^{-N}L^{N+1}e_y-\lambda e_y .
 \tag{4}
$$
These levels are disjoint because $y$ is nonperiodic. Therefore
$$
 \|f\|_p\ge (b/|\lambda|)^M,\qquad
 \|(L-\lambda I)f\|_p\le1+|\lambda|.
$$
All levels have finite support inside the basin of one. Make $y$
arbitrarily large in its class to avoid any given initial segment,
using $T^j x+1\le (3/2)^j(x+1)$. Normalize and let $M$ increase,
placing each support strictly above the last. For each boundary
circle take interior $\lambda_j\to\lambda$ and choose one such
unit vector at $\lambda_j$ with residual below $1/j$, again above
all earlier supports. The residual at $\lambda$ is at most
$1/j+|\lambda_j-\lambda|$.

For $|\lambda|=a$, take $y=3\cdot2^k$ with $k$ large in (4).
The point $3$ reaches one via $5,8,4,2$. Only even predecessors
occur, so $\|f\|_p=(N+1)^{1/p}$ and the residual is at most $2a$.
Let $N$ increase and separate the supports by the choice of $k$.
For positive $\lambda$ all these constructions have nonnegative
entries, choosing positive approximants at the annulus boundaries.

## 4. Lower bounds and missing range

For $|\lambda|<a$ the terms at the even predecessors alone give
$\|L f\|_p\ge a\|f\|_p$, hence a lower bound $a-|\lambda|$ for
$L-\lambda I$. Split coordinates into units and multiples of three
in that order. Then
$$
 L=\begin{pmatrix}J&0\\ C&H\end{pmatrix},\qquad
 \|J^n u\|_p^p\ge m_n\|u\|_p^p,\qquad \|H v\|_p=a\|v\|_p .
$$
Here the unit block uses just the unit paths, and every multiple
of three has only its doubled predecessor. For $a<|\lambda|<\rho$
take $n$ with $m_n^{1/p}>|\lambda|^n$. Then
$J^n-\lambda^n I$ is bounded below. Factoring out $J-\lambda I$
on the right proves the same for that factor. Thus the first
output of $(L-\lambda I)(u,v)$ controls $\|u\|_p$. The second
output and $\|C\|\|u\|_p$ together control $\|(H-\lambda I)v\|_p$,
which is at least $(|\lambda|-a)\|v\|_p$. This proves all remaining
exclusions from the approximate spectrum.

For $|\lambda|<\rho$ the range of $L-\lambda I$ has infinite codimension.
Consider the images in the algebraic quotient by that range of
all $e_{2y}$ with $y=2^k$, $k\ge7$, $k\equiv1\bmod6$. Suppose a
nonzero finite combination $h$ equals $(L-\lambda I)f$. Take the
largest selected $y$. As $y\equiv2\bmod9$, both $v=2y$ and
$w=(2y-1)/3$ are unit predecessors. No point in the support of
$h$ reaches either at positive time. Indeed all start at powers
of two at most $v$, then decrease to the cycle of one, and
$w$ is odd and greater than one.

If $\lambda\ne0$, for either child $u\in\{v,w\}$ the equation
therefore gives $f(x)=\lambda^{-n}G_n(x)^s f(u)$ at every
$n$-step predecessor $x$ of $u$, $n\ge1$. Thus
$$
 \|f\|_p^p\ge|\lambda|^{-pn}m_n|f(u)|^p,
$$
forcing $f(v)=f(w)=0$. Hence $h(v)=a f(y)$ and $h(w)=b f(y)$.
The same two identities hold immediately at $\lambda=0$. They
contradict $h(v)\ne0$ and $h(w)=0$. This proves the asserted
linear independence.

At each approximate eigenvalue, Fredholmness would give a closed
range and a finite-dimensional kernel. This bounds distance to the
kernel by a constant times the residual norm. Indeed write $A=L-\lambda I$
and let $B$ be the unit ball. The complete range is covered by the
closures of $A(jB)$, $j=1,2,\ldots$. One closure contains a relative
ball, since otherwise successive closed balls in the range of radii
decreasing to zero could be nested to miss each closure in turn,
contradicting completeness. Subtracting two points and rescaling
shows that $\overline{A(B)}$ contains a relative ball of radius $c>0$
at zero. Approximate an output $g$ up to half its norm with input
norm at most $2\|g\|_p/c$, then repeat on the remainder. Summing the
inputs gives an exact preimage of norm at most $4\|g\|_p/c$, proving
the distance bound.

The disjoint unit vectors of §3 would then have a convergent
subsequence by compactness of bounded closed sets in the kernel.
Their pairwise distances are $2^{1/p}$, a contradiction. Together with (2)
this proves the claims about the spectrum and Fredholm essential
spectrum.

## 5. Exact fixed vectors

On any positive cycle the product of the slopes on one lap is
strictly below one. The ratios $Tx/x$ multiply to one, each ratio
dominates its slope, and there is at least one odd step giving
strict inequality. Thus $Lf=f$ forces $f$ to vanish on this
cycle and all its visitors. Every positive path either reaches
a cycle or tends to infinity, since repetition implies eventual
periodicity and a path of distinct integers leaves each finite set.

We recall the estimate in the
[[theory/models_computation/tao_power_rate/L13865_a_floor_test_on_two_values_of_one_series/_proof|proof of L13865, (7)]],
giving the argument for shortcut sites. Fix an escaping path and
let $N_h$ count its sites in $[2^h,2^{h+1})$. Each length-$h$
parity word occurs once on the whole interval. Adding $2^j$
preserves the first $j$ parities and changes the state after $j$
steps by $3^i$ where $i$ counts the odd departures. This change
is odd. Thus the next input bit selects the next parity.
For each $x$ in the interval with $i$ odd steps up to time $h$,
$T^h x<3\cdot3^i$. Indeed dividing the state by three to the
current odd count gives a value which at each step is halved
and increased by at most $1/2$.
The images of sites on the path remain distinct at time $h$, so
$$
 \tfrac23 N_h^{3/2}\le\sum_{j=1}^{N_h}\sqrt j
 \le\sum_{2^h\le x<2^{h+1}}\sqrt{T^h x}
 \le\sqrt3(1+\sqrt3)^h .
$$
As $(1+\sqrt3)^2<8$, the sum of $2^{-h}N_h$ converges. In
particular the reciprocals of all sites on the path are summable.

On escaping sites set
$$
 q(x)=\prod_{i\ge0:\,T^i x\ \mathrm{odd}}
        \frac{3T^i x}{3T^i x+1},\qquad f(x)=(q(x)/x)^s.
$$
The product is positive by the reciprocal estimate and
$\ln(1+u)\le u$ for $u\ge0$. Put $f=0$ on all other sites.
Escape is invariant, and on it $q(x)/x=\omega(x)q(Tx)/(Tx)$,
giving $Lf=f$. Also $\sum_x |f(x)|^p\le\sum_{x\ge1}x^{-r}<\infty$.
If a specified site escapes, normalizing this one vector gives
a constant approximating sequence nonzero there.

Conversely, from any approximating sequence at one with positive
limsup of the absolute value at a fixed site, take a subsequence
bounded away from zero there. Every coordinate is bounded by one.
Extract a further subsequence converging at every coordinate by
diagonal selection. The limit has norm at most one by restricting
to finite sums and taking the supremum. The equation passes to
each coordinate, so this gives a fixed vector nonzero at the
specified site. That site must escape.

## 6. Identifying the inner radius

Apply the minimum over unit targets in
[[theory/models_computation/tao_power_rate/L14177_weighted_levels_of_the_inverse_tree/_index|L14177]]
to the full row with odd weight $t=3^r$. It is $2^{rn} V_n$.
The minima have the same range of targets in either domain by §1.
The factor on the right of (3) has $n$th root tending to one,
so $\rho^p=2^{-r}R(t)$ with the function $R$ on the card.
No restriction to first visits is needed.

At the entropy root $u$ on the card, the weighted arithmetic and
geometric means give
$$
 1+t/3\ \ge\
 (1-u)^{-(1-u)}(t/(3u))^u=t^u .
$$
Thus $R(3^r)\ge 3^{ru}>3^{r/2}$ and
$\rho>(\sqrt3/2)^s>a$. A nonzero eigenvalue on the basin of one
requires an eigenvector nonzero on the two-cycle, by iteration.
The eigenvalue squared must then be $ab$, putting its modulus
$(\sqrt3/2)^s$ in the excluded gap. Zero is already excluded by
the even predecessors. This proves the empty point spectrum on
that basin.
