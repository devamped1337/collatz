---
name: theory/models_computation/tao_power_rate/L15463_exact_gauge_of_ternary_sections/_proof
desc: |
  Construct strict rows on a positive integer lift. Use a
  transition estimate and a sharp upper density to recover
  Hausdorff measure on every finite list of pieces. Sum over
  records, stop at the ones and separate first visits from laps.
tags: []
sources: []
created: 2026-12-26T08:28:47Z
updated: 2026-12-26T08:28:47Z
---

# theory/models_computation/tao_power_rate/L15463_exact_gauge_of_ternary_sections/_proof

***

Use the [[theory/models_computation/tao_power_rate/L15463_exact_gauge_of_ternary_sections/_index|statement]]'s notation.
The proof starts with a strict multiplier condition at an
arbitrary ternary address. The
[[theory/models_computation/tao_power_rate/L15463_exact_gauge_of_ternary_sections/transitions|transition estimate]]
uses the row bounds below and supplies the scale comparison
needed for the sharp upper density. We use
[[theory/models_computation/tao_power_rate/L14197_gauge_of_unrestricted_strict_sections/_index|L14197]]
for an upper bound and an exceptional set. The
[[theory/models_computation/tao_power_rate/L15463_exact_gauge_of_ternary_sections/scales|sampling laws]]
use the same transition estimate.

## 1. The strict row

Write $\beta=(1-\sigma)/\theta$, $\sigma=1/128$. For fixed
$v\in\mathbb Z_3$, let $D_n(k;v)$ put mass
$w_{nk}=3^k2^{-n}$ at each $Y_n$ of an admissible strict
word of length $n$ with $k$ ones. Other counts have zero row.
The strict section is compact. Its series converges uniformly
with offsets in $[0,B_0]$, $B_0=\sum_{t\ge1}2^{-\sigma t}/3$,
and every finite word extends by zeros.

Use a positive integer lift $y\equiv v\bmod3^{n+1}$ as large
as needed. The inverse states
$$
 x_t=(y-Y_t)/w_t,\qquad x_0=y,
$$
are integers precisely when the prefix congruences hold.
The inverse options are $2x_{t-1}$ and $(2x_{t-1}-1)/3$,
positive whenever integral. They fix the forward parities
and give $T^n x_n=y$. Thus at each count the offsets are
distinct on a lattice of spacing $w_{nk}$. In any $2^s$
consecutive sites the first $s$ parities run through all
words once. Adding $2^i$ preserves the first $i$ parities and
adds $3^{J_i}$ to the next site, where $J_i$ is the number
of odd departures. This proves the assertion inductively,
also on any progression of odd step modulo $2^s$.

We need an estimate on every interval $J$ with either endpoint
convention. Put $t=\lfloor n^{1/4}\rfloor$. Uniformly in
$v,k$ and $J$, for any $P>0$,
$$
 \begin{split}
 E_n(k)&=D_n(k;v)-\tfrac12D_{n-1}(k;v)
                     -\tfrac12D_{n-1}(k-1;v),\\
 |E_n(k)(J)|&\ll_P |J|n^{-P}+w_{nk}2^{2t}.                 \tag{1}
 \end{split}
$$
For $k>\beta n+1$ all terms vanish, and otherwise
$w_{nk}\le3\cdot2^{-\sigma n}$.

To prove (1) prepend a step in forward order. A zero halves
the weight and preserves strictness and offset. A one needs
the previous start $x$ to satisfy $x\equiv2\bmod3$. The
weight gains a factor $3/2$ and the offset gains
$w_{n-1,k-1}/2$. Moving the endpoints of $J$ back by this
last amount costs at most two lattice sites. Keep only the
strict tests through reverse date $n-1-t$ at first. These
tests, the lift endpoint and the count at $n-1$ depend only
on the site and count after the first $t$ forward steps
from $x$, and their future. The offset interval is imposed
at the start by $y-w_{n-1,k-1}x\in J$.

A first strictness failure at a later reverse date $b$,
including the new date $n$, requires at least
$\beta(b-n+2t)$ ones from date $n-2t+1$ through $b$,
by the earlier strict inequality. These are prescribed
positions among at most $2t$ initial forward bits, with
at most one extra fixed bit for the new step. Since
$\beta>1/2$ and $b-n+2t\ge t$, the probability is
$O(e^{-ct})$ on complete periods of $2^{2t}$ sites, also
on the progression of step three. Sum over these $b$ and
charge one incomplete period by $O(w_{nk}2^{2t})$.

For an interval of at least $2^{2t}$ possible sites, use
`eng_residue_lemma` in
`paper/parts/p07_machinery/ternary_digits.tex` at time $t$
with exponent $4P+4$ and modulus three. It compares the
law of the site and odd count after $t$ steps under the class
restriction to the law on the full interval, with variation
$O_P(t^{-4P-4})$. The class itself occupies one third up to
a bounded counting error. For a shorter interval the entire
cost is absorbed by the incomplete period. Hence the odd
predecessor contributes half the old row up to (1). This
version of the argument allows every count, including those
close to the strictness boundary.

Summing (1) in $k$ gives summable errors even with any fixed
polynomial weight, for bounded $J$. The total row masses are
uniformly bounded by taking $J=[0,B_0]$. The summed rows
converge on intervals to a finite atomless measure $B_v$.
Indeed the lattice bound on an interval of length $r$ at
date $n$ is $(n+1)(r+2^{-\sigma n})$, up to an absolute
factor. The error thereafter is
$O_P(r n^{-P}+2^{-\sigma n/2})$ for large $n$, by (1).
These bounds give uniform convergence of distribution
functions and continuity of the limit. Taking
$n\asymp(4/\sigma)(1+\log_2(1/r))$ with a sufficiently
large constant gives
$$
 B_v(J)\ll r(1+\log_2(1/r)),\qquad 0<r\le1.                 \tag{2}
$$

At a nonunit the first one is impossible and $B_v=0$.
At a unit $B_v(\mathbb R)\gg1$ uniformly. In fact the
integer strict arrivals in `strict_bands_measure` and
`strict_bands_convolution` of
`paper/parts/p04_backward_tree/first_arrivals_uniform.tex`
to the lift $y$ have uniformly positive summed mass at all
large dates. That result uses $x_t>2^{t/16}y$ in reverse
order. Since $w_t x_t=y-Y_t\le y$ it implies the strict
multiplier test here. The positivity is uniform in the lift,
which can change with $n$.

Let
$$
             p_n(u)=\sqrt{2/(\pi n)}\,e^{-2u^2/n}.
$$
Convolve by the fair binomial law from date
$\lfloor n^{1/4}\rfloor$ using (1). The summed absolute
errors on bounded intervals are smaller than every inverse
power of $n$, since binomial convolution contracts the sum
of absolute errors over the count. The local normal
approximation has uniform absolute error $O(n^{-1})$ and
the derivative of $p_n$ is $O(n^{-1})$. Shifting the center
by $O(n^{1/4})$ and changing the variance parameter by this
amount therefore give
$$
 D_n(k;v)(J)= B_v(J)p_n(k-n/2)+O(n^{-3/4}).                 \tag{3}
$$
The stronger bounds before shifting the center are useful
for tails. The binomial atom bound by Stirling's formula
and the same convolution give
$$
 D_n(k;v)(\mathbb R)\ll_P n^{-1/2}
          e^{-c(k-n/2)^2/n}+n^{-P}                          \tag{4}
$$
for every $P$. In particular the mass beyond
$\sqrt n\ln n$ from the center is smaller than every
inverse power. All estimates are uniform in $v$.

## 2. Finite lists and two estimates for grids

Use any fixed finite list of admissible reverse prefixes
$\alpha$ at $v$. Require their families of extensions by
strict tails to be disjoint as words at every sufficiently
large common length. They may have overlapping real images.
Write
$$
 v_\alpha=(v-Y_\alpha)/w_\alpha,\qquad
 \Psi_\alpha(u)=Y_\alpha+w_\alpha u,\qquad
 \rho=\sum_\alpha w_\alpha(\Psi_\alpha)_*B_{v_\alpha}.        \tag{5}
$$
The empty prefix alone gives $B_v$. For lengths $a_\alpha$
and counts $k_\alpha$, the common row at $n,k$ is the sum
of $w_\alpha(\Psi_\alpha)_*D_{n-a_\alpha}(k-k_\alpha;v_\alpha)$.
Thus (3) and (4) apply with $B_v$ replaced by $\rho$ and
constants allowed to depend on the list. For (3) the Gaussian
change costs $O(n^{-1})$ per fixed prefix. Write $\rho_n$
for the summed row over all counts at date $n$.

Take nested half-open grids $\mathcal D_j$ of cell length
$q2^{-j}$ with fixed $q>0$ and common origin. Put
$$
 Q_j(u)=\frac{\rho(\mathcal D_j(u))}{q2^{-j}},\qquad
 n_j=\lfloor j/\gamma-j^{.6}\rfloor,\qquad h_s(x)=\min(x,s).
$$
Here $\mathcal D_j(u)$ is the cell containing $u$. Let $P_t$
be the semigroup of one-dimensional Brownian motion of
variance rate $1/2$ absorbed at zero, including its atom
there. The [[theory/models_computation/tao_power_rate/L15463_exact_gauge_of_ternary_sections/transitions|grid calculation]]
proves the following for some $c>0$. Uniformly for
$0\le s\le(\ln n)/4$ at $n=n_j$, on every fixed bounded
interval $I$ of positive length, and also on the full line,
$$
       \int_I (Q_j-s\sqrt n)_+\,du
            =\rho(I)\operatorname{erfc}(s)+O_I(n^{-c}).     \tag{6}
$$
For $j/i\to a>1$, put $p=n_i$, $l=\lfloor n^{.9}\rfloor$
and $t=(n-p-l)/n$. For every weight $0\le W\le1$ constant
on the cells of $\mathcal D_i$,
$$
 \int W\min(Q_j,s\sqrt n)\,du
   =\int W\sqrt n\,P_t h_s(Q_i/\sqrt n)\,du+O_a(n^{-c}).     \tag{7}
$$
The errors are absolute, uniform over these weights and the
grid origin. Also $Q_j$ is within $O(n^{-c})$ in $L^1(du)$
of the centered averages of $\rho$ at any fixed multiple of
$2^{-j}$, uniformly over multiples in a fixed compact positive
range. Only the row estimates of Section 1 and the finite
list description above are needed in that calculation.

## 3. The upper density

For every fixed grid, at $\rho$-almost every center,
$$
       \limsup_{j\to\infty}
       \frac{Q_j}{\sqrt{(j/\gamma)\ln\ln j}}=1.               \tag{8}
$$
The logarithms inside this normalization are natural.
For the upper bound take $j_k=\lfloor a^k\rfloor$ with
$a>1$ close to one. For $\xi>0$ put
$u_k=(1+\xi)\sqrt{(j_k/\gamma)\ln\ln j_k}$. Take the first
cells where $Q_j\ge u_k$ in $j_k\le j\le j_{k+1}$. On each
such cell $J$, for $0<b<1$,
$$
 \int_J(Q_{j_{k+1}}-bu_k)_+\,du
        \ge \rho(J)-bu_k|J|\ge(1-b)\rho(J).
$$
They are disjoint. The integral on the line is summable
over $k$ by (6) if $b^2(1+\xi)^2/a>1$, since the squared
argument of $\operatorname{erfc}$ there is
$(b^2(1+\xi)^2/a+o(1))\ln k$. The power errors are summable
along this sequence. Almost surely only finitely many of
these crossings occur.

For the lower bound fix $0<\xi<1$, take $a$ large enough that
$(1-\xi)^2/(1-1/a)<1$ and use the same $j_k$ with
$u_k=(1-\xi)\sqrt{(j_k/\gamma)\ln\ln j_k}$. The duality
proved on the transition page gives, for $Z_t$ the absorbed
motion,
$$
 P_t h_s(x)=\mathbb E_s\min(x,Z_t)
                    \le x\operatorname{erf}(s/\sqrt t).
$$
For any union $G$ of cells at $j_{k-1}$,
$\int_G Q_{j_k}\,du=\rho(G)$. Subtract (7) with
$s=u_k/\sqrt{n_{j_k}}$ and $W=\mathbf1_G$. Then
$$
 \rho(G\cap\{Q_{j_k}>u_k\})
       \ge \rho(G)\operatorname{erfc}(s/\sqrt t)
                     -O_a(n_{j_k}^{-c}).
$$
Here $t\to1-1/a$, so the tail factors have divergent sum
by the Gaussian lower bound. Use as $G$ the event of no
exceedance from any fixed starting index through $k-1$.
Its successive masses satisfy
$v_k\le(1-b_k)v_{k-1}+e_k$, $\sum b_k=\infty$,
$\sum e_k<\infty$, $0\le b_k\le1$, $e_k\ge0$.
Iteration from any large index leaves at most the error
tail in the upper limit. Thus $v_k\to0$. Taking a countable
sequence $\xi\downarrow0$ proves (8).

For any $\delta>0$ take a finite selection of spacings
$q\in[1,2]$ so that for every small interval $J$ some
$q2^{-j}$ lies between $(1+\delta/3)|J|$ and
$(1+\delta)|J|$. At each spacing use origins $qk/M$ for
$0\le k<M$ with $M$ sufficiently large and odd. Modulo
$q2^{-j}$ these are a uniform mesh since $2^j$ is invertible
modulo $M$. A cell contains $J$ strictly inside its endpoints.
Apply (8) on these grids for a sequence $\delta\downarrow0$.
The lower bound uses just one grid. Since
$$
 h(r)\sim r\sqrt{\log_2(1/r)\,\ln\ln\log_2(1/r)/\ln2},
$$
we have at $\rho$-almost every $u$
$$
 \limsup_{\substack{u\in J\\|J|\downarrow0}}
       \rho(J)/h(|J|)=C_0,\qquad C_0=\sqrt{\ln2/\gamma}.     \tag{9}
$$

## 4. The exceptional set on the strict section

Put $F_*=\bigcup_\alpha\Psi_\alpha(F_s(v_\alpha))$ for
the list in (5). We first show
$\mathcal H^h\!\restriction_{F_*}\ll\rho$ in the sense of
absolute continuity. Consider one strict section at a unit.
Use [[theory/models_computation/tao_power_rate/L14197_gauge_of_unrestricted_strict_sections/_proof|L14197, Sections 1 and 4]]
with the same $e_t$ and gauge. A cut is a strict future minimum
of $e_t$. Paths without infinitely many complete cuts have
zero gauge cost, and paths eventually all zero give only a
countable set. The remaining paths factor uniquely into
complete blocks. Appending a strict suffix preserves every
cut and noncut up to the join.

For an open set $O$ take on each such path with offset in
$O$ the first cut prefix $\alpha$ whose whole strict
continuation $\Psi_\alpha(F_s(v_\alpha))$ lies in $O$.
The diameters tend to zero, so it exists. Only unit addresses
need be retained since a nonunit allows only zeros.
The gauge of this continuation is at most $Cw_\alpha$ by
the upper bound of L14197 and
$h(br)/h(r)\to b$ for fixed $b>0$. Its limiting row
submeasure $w_\alpha(\Psi_\alpha)_*B_{v_\alpha}$ has mass
at least $c w_\alpha$ by Section 1 and is supported inside
$O$. These submeasures sum to at most $B_v$. Indeed every
finite subcollection is disjoint at the word level at all
large common dates by preservation of the earlier cuts and
the first-choice rule. Take weak limits of the resulting
measure inequalities and increase the subcollection.
This proves
$\mathcal H^h(O\cap F_s(v))\le C' B_v(O)$. Outer regularity
gives the null-set assertion. For a nonunit it is immediate,
and affine changes and finite unions give it on $F_*$.

For a Borel set $E$, restrict $E\cap F_*$ to points where
the interval upper bound $C_0+\delta$ of (9) holds at every
diameter below a prescribed cutoff. These sets exhaust full
$\rho$-mass in $E$ as the cutoff decreases. Closed interval
hulls preserve cover diameters, and singletons have zero
mass. Sum the inequalities to get
$\mathcal H^h(E\cap F_*)\ge\rho(E)/(C_0+\delta)$.
For the other direction take an open set containing
$E\cap F_*$ of mass at most $\rho(E)+\delta$. In one grid
take the first cells $J$ inside it below the prescribed
maximum diameter with $\rho(J)\ge(C_0-\delta)h(|J|)$.
They are disjoint and cover almost every relevant center
by (8). The remaining set has zero gauge cost by the
absolute continuity just proved. The cover costs at most
$(\rho(E)+\delta)/(C_0-\delta)$. Let the maximum diameter
and then $\delta$ decrease to zero. We have proved
$$
              \mathcal H^h\!\restriction_{F_*}=\rho/C_0.    \tag{10}
$$
In particular the affine pieces of a disjoint word list
have pairwise gauge-null intersections by additivity of
their row masses and (10) applied also to each piece.

## 5. Records and closure

Let $\mathcal A(v)$ consist of the empty word and the
admissible prefixes $\alpha$ whose final height $e_a$ is
strictly below every preceding height including $e_0$.
Heights at distinct dates differ by irrationality of $\theta$.
Every finite word has a unique minimum and hence a unique
factorization as a record in $\mathcal A(v)$ and a strict
tail. Conversely each such concatenation has that minimum.
Every finite sublist therefore meets the condition of (5).

First suppose
$$
              \sum_{\alpha\in\mathcal A(v)} w_\alpha^s<\infty
                  \quad\text{for some }0<s<1.              \tag{11}
$$
Then $\sum w_\alpha<\infty$. The unrestricted date rows
converge weakly to the sum in (5) over all records, denoted
by $\rho_v$, by the uniform row mass bound. For the gauge
we must include any extra points of the closure. Between
successive records the offset increment excluding the next
record step is at most $B_0$ times the weight at the first
record. The next record step costs at most a third of its
own weight. Thus beyond date $n$ the part up to, but
excluding, the next record is bounded by
$$
 C\max_{\alpha\in\mathcal A(v),\ |\alpha|\le n}
        w_\alpha 2^{-\sigma(n-|\alpha|)} .
$$
This tends to zero by first separating finitely many records
and then using the summable tail. All later increments cost
at most a constant times the tail of $\sum w_\alpha$ past
$n$. Hence offsets converge uniformly on the compact space
of infinite admissible paths. By padding finite words by
zeros its image is exactly $F(v)$.

To cover paths with infinitely many records take the first
record $\beta'$ after date $N$ on each such path. The record
subtrees so selected are disjoint in words. The entire
remaining diameter in each is at most
$C\sum_{\alpha\text{ extending }\beta'} w_\alpha$ over its
records, including $\beta'$. These diameters tend uniformly
to zero. Since $h(r)\ll_s r^s$ and the power is subadditive,
the total cost is bounded by a constant times the tail of
(11), which tends to zero. Every other path has a last record
followed by a strict tail. Increasing the finite lists in
(10) proves
$$
               \mathcal H^h\!\restriction_{F(v)}=\rho_v/C_0. \tag{12}
$$

We verify (11) in the two regimes of the statement.
Write $a_0=H_2(\beta)$ for binary entropy. We have
$\beta>.62$ since $\theta<1.6$, and
$H_2(x)\le1-2(x-1/2)^2/\ln2$ by the second derivative.
In particular $a_0<1-\sigma$.

* Under ternary Haar probability, a prescribed word of
  length $a$ and count $k$ has admissibility probability
  $3^{-k}$ since the terminal congruence implies all earlier
  ones. A nonempty record needs $k>\beta a$. Its expected
  count at date $a$ is at most
  $(a+1)2^{(a_0-1+\sigma)a}$. Thus almost surely there are
  only finitely many records. The set with infinitely many
  has ternary Hausdorff dimension at most $a_0/(1-\sigma)$,
  since the same cylinder sum with $3^{-dk}$ converges for
  every larger dimension $d$.
* At a positive integer $y$ take the actual lift $y$.
  The final inverse site $z=(y-Y_\alpha)/w_\alpha$ is a
  positive integer with $T^a z=y$, and $w_\alpha\le y/z$.
  The record comparison at $a-i$ gives
  $$
           3^{J_i(z)}2^{-i}=w_\alpha/w_{a-i}
                         \ge2^{-\sigma i}\quad(0\le i\le a).
  $$
  If $2^j\le z<2^{j+1}$, then $y\ge2^{-\sigma a}z$,
  so $a\ge j$ for large $j$ at fixed $y$. Its first $j$
  forward parities have at least $\beta j$ ones. By the
  parity bijection and the binomial bound there are at most
  $2^{j a_0}$ such sites in this octave. A given site has
  just one path to its first visit. Further visits require
  a periodic target and multiply the weight by a fixed
  factor $b<1$ per lap, since the lap has positive additive
  offset. Thus (11) holds for every $a_0<s<1$.

## 6. Stopping and disintegration

Let $G_j$ be the position of the $j$th one. For the
restriction through $G_j$ to strict words the measure
at that stopping date is exactly
$$
                  \mathcal R_j^s(v)=\tfrac12\sum_{n\ge0}D_n(j;v).
$$
Indeed each word ending at the $j$th one has weight
$3^j2^{-G_j}$. Appending zeros preserves the offset and
strictness and sums the weights with factor two.
By (4) the terms with $|n-2j|>\sqrt j\ln j$ have vanishing
total as $j\to\infty$. For $n>4j$ use the exponential
bound in $n$ and the summable polynomial error. In the
central range (3) has total error $O(j^{-1/4}\ln j)$ and
$\sum_n p_n(j-n/2)$ there tends to two. Indeed with
$\varphi$ the standard normal density the summand is
$2\varphi((2j-n)/\sqrt n)/\sqrt n$, with effective mesh
$1/\sqrt{2j}$ in the normal variable. Thus the stopped
measures converge weakly to $B_v$ and have uniformly bounded
mass for all $v,j$. For $j=0$ the same half-sum is the
unit atom at zero.

The zero-extension identity also holds before factoring
unrestricted words. A record $\alpha$ contributes its
weighted affine image of $\mathcal R_{j-k_\alpha}^s(v_\alpha)$
if $j\ge k_\alpha$, and zero otherwise. This includes
$j=k_\alpha$. By (11) we may sum the limits.
Replacing $Y_{G_j}$ by $Y$ adds $w_{G_j}Y'$ with $Y'$ an
independent real tail of the same law. At any fixed record
the remaining strict suffix has weight at most
$2^{-\sigma(j-k_\alpha)}$ when $j>k_\alpha$. The record
of the stopped word is unchanged by trailing zeros, so the
same summable bound controls the masses outside a finite
list. The shift therefore vanishes in probability for
these finite measures. The strict case needs only the empty
record. Both versions of the pointwise limits follow.

For the joint law, the series converges almost surely at
both places since $k_t/t\to1/2$ and $\gamma>0$.
The congruence at $G_j$ is equivalent to $V\equiv v\bmod3^j$.
By [[theory/models_computation/tao_power_rate/L13779_sharp_ternary_density_tails_and_collision_growth/_index|L13779]]
the total masses $R_j$ converge in $L^1(m_3)$ to the ternary
density. Its independent positive gaps of mass $2^{-g}$
are the successive waits for ones here. Thus the masses
are uniformly integrable. For any ternary cylinder $C$ and
$j$ at least its depth, integrating the version with $Y$
against $m_3$ over $C$ gives the joint law restricted to $C$
on every bounded continuous real test. Pass to the limit
by uniform integrability, then extend from the generating
classes to Borel sets. Measurable kernels are obtained by
taking weak limits on the convergence set and zero elsewhere.

## 7. Integer first visits

At $v=y$ the unrestricted offsets are those of all paths
to $y$. For first visits write $u=D_y(x)=1-Y_n/y$. Let
$\rho_y^{\rm first}$ be the limit in the offset coordinate
of the date rows restricted to first visits. It exists by
`first_arrivals_uniform_mass` in
`paper/parts/p04_backward_tree/first_arrivals_uniform.tex`.
Indeed the weight $w_n$ equals $yu/x$, so testing the
reciprocal row there with $G(u)=yu\,\phi(y(1-u))$ gives
$$
 \rho_y^{\rm first}
    =y(u\mapsto y(1-u))_*\lambda_y,\qquad
                \lambda_y(du)=\kappa u\,\mu_y(du).          \tag{13}
$$
It suffices to test Lipschitz $\phi$ on the compact range.
The same result with constant test bounds the row masses
uniformly in the date for fixed $y$.

If $y$ is nonperiodic every visit is first. Otherwise let
$P$ be its least period. Partition all reverse paths of
length at least $P$ by their length-$P$ prefix $\alpha$.
There are finitely many possible prefixes, with positive
integer remaining sites $z_\alpha$. Their affine images
$\Psi_\alpha(F(z_\alpha))$ cover $F(y)$ up to finitely
many shorter offsets. The unrestricted row identity gives
$$
          \rho_y=\sum_{|\alpha|=P}
                 w_\alpha(\Psi_\alpha)_*\rho_{z_\alpha}.
$$
By (12) on each piece and on the whole, and the linear
scaling of the gauge, the masses of the closed pieces add
exactly. Their intersections therefore have gauge measure
zero. An earlier visit occurs precisely for the prefix
which traverses one returning lap backwards. Indeed any
earlier visit leaves a positive multiple of $P$ steps to
the end. Delete that one prefix. The remaining row limit
is (13), and the remaining union is the closed first-visit
offset set up to finitely many points. Its restricted gauge
measure is $\rho_y^{\rm first}/C_0$.

The map to marks has absolute slope $1/y$, giving
$\mathcal H^h\!\restriction_{K_y}=\lambda_y/C_0$.
The same holds on $K'_y$ by support. At $3\mid y$ there
is only the mark one and both measures vanish. Finally,
splitting each visit at its first arrival and summing over
extra laps gives
$$
     \rho_y=y\sum_{l\ge0} b^l
             (u\mapsto y(1-b^lu))_*\lambda_y,\qquad
             b=3^{J_P(y)}2^{-P}<1.
$$
Use only $l=0$ at a nonperiodic target. A lap acts on the
offset by $r\mapsto y(1-b)+br$, so this follows first on
finite rows and then by bounded row mass and the geometric
tail.

The [[theory/models_computation/tao_power_rate/L15463_exact_gauge_of_ternary_sections/scales|remaining arguments]]
give the power and Fourier laws, the joint sampling laws
and the projected gauge identities.
