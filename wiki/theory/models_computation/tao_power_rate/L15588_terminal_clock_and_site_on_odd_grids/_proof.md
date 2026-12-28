---
name: theory/models_computation/tao_power_rate/L15588_terminal_clock_and_site_on_odd_grids/_proof
desc: |
  Keep the duration when comparing initial densities, sum
  over long gaps on one grid, then stop at the first width
  at most one and control the variation of the stopped clock.
tags: []
sources: []
created: 2026-12-27T07:43:02Z
updated: 2026-12-27T07:43:02Z
---

# theory/models_computation/tao_power_rate/L15588_terminal_clock_and_site_on_odd_grids/_proof

***

Use the notation of [[theory/models_computation/tao_power_rate/L15588_terminal_clock_and_site_on_odd_grids/_index|L15588]].
Extend densities by zero on the nonpositive line. Norms of
discrete measures sum absolute masses. Put $p_0={\bf1}_{\{0\}}$.
The independent gaps of mass $2^{-g}$ used below describe
real affine images. On the rational grids the gap at each
point is determined by that point.

## 1. Lifting whole words

Write $Q_{k,d}F$ for the grid measure giving $x\in\mathcal X_{k,d}$
mass $2\cdot3^{-k}F(x)$. The mesh is $2\cdot3^{-k}$ because
$B$ is odd. For $g\ge1$ use
$$
 L_{1,g}F(y)=\tfrac13 F((2^g y-1)/3).
$$
This is the push of a real density by $(3x+1)2^{-g}$ with
the probability $2^{-g}$ already included. Write $L_{m,h}$
for the sum of compositions in forward order over all words
of $m$ gaps of sum $h$, including the identity at $m=h=0$
and zero for impossible indices. Thus $L=\sum_g L_{1,g}$
is the real operator of
[[theory/models_computation/tao_power_rate/L13786_real_offset_density/_index|L13786]].

For $0\le m\le k$ the mass at $(h,y)$ under $(G_m,S^m)$ from
$Q_{k,d}F$ is
$$
            (Q_{k-m,d+h} L_{m,h}F)(y).                        \tag{1}
$$
For one step take $k\ge1$. With $u=B3^kx$ the output
numerator is $b=(u+B3^{k-1})/2^g$ because
$g=v_2(u+B3^{k-1})$. Thus $b=B3^{k-1}y$ is odd and
$b\equiv2^{-d-g}a\bmod B$. Conversely, for such a $b$ the sole possible
input numerator is $2^g b-B3^{k-1}$. It is odd, has the
required residue, and gives exact valuation $g$ since $b$
is odd. Positivity suffices. The mesh increases by three,
which cancels the factor $1/3$. This proves (1) by iteration,
also word by word, without reducing fractions. In particular
subsequent real transfers sampled in (1) contract the summed
first norm of signed grid masses with the duration retained.

## 2. Comparing initial densities at each total

For each $A>0$ there is an $\eta>0$ such that
$$
 \sup_{B,a,d}\sum_h
   \|Q_{0,d+h}L_{m,h}(F_0-F_1)\|_1\ll_A m^{-A}\qquad(m\ge1). \tag{2}
$$
Here $F_0,F_1$ are probability densities on the positive line.
For each require that both the pointwise variation of its
zero extension and the integral against $\sqrt x$ be at most
$2^{\eta m}$. Either input may instead be $2^u f(2^u x)$
with $0\le u\le\eta m$. The pointwise convention matters since
the operator samples at specific arguments. Constants for
bounded $m$ follow from (1) and the bounded grid masses, by
variation or $f(x)\ll(1+x)^{-2}$.

### The continuous comparison

First use the two variation bounds and take $n=\lfloor m/4\rfloor$
large. For $J$ the uniform density on $[0,2^{-n^{1/4}}]$
and either input $F$, we need
$$
 \sum_h\|L_{n,h}F-(L_{n,h}F)*J\|_{L^1(\mathbb R)}
                   \ll_A m^{-A}.                              \tag{3}
$$
This convolution is in the real variable. We give details to
account for growth of the allowed input norms and the sum of
errors over durations.

Let $\theta=\log 3$ and $\beta=2-\theta$. For $l$ fair
shortcut bits let $U_l$ be their affine image of zero, $N_l$
their number of ones, and
$$
 F_{l,j}(\xi)=\mathbb E\big[{\bf1}_{N_l=j}
                         \exp(2\pi i\xi U_l)\big].
$$
By [[theory/models_computation/tao_power_rate/L13786_real_offset_density/_proof|L13786, Section 2, (4)]],
for each $P>0$ some $\delta_P>0$ gives, for large $R$,
$$
 \int_R^{2R}\Big(\sum_j|F_{l,j}(\xi)|\Big)^2d\xi
 \ll_P(\log R)^{-P}
 \quad\text{if } l\ge(1-\delta_P)2\log R/\beta .
$$
At fixed $j$ the values $2^l U_l$ are distinct integers.
Indeed they are sums of powers of two at the one positions
with multipliers $3^{j-1},\ldots,1$ in that order. Read
the lowest position by valuation, subtract and repeat.
Thus $F_{l,j}$ has squared integral at most one over a full
period of length $2^l$.

Keep $|h-2n|\le\epsilon n$ for small fixed $\epsilon>0$.
The omitted continuous mass is exponentially small by the
geometric exponential moment. Each retained word is an
initial one followed by $h-1$ bits with $n-1$ ones. The
initial one contributes a fixed translation to the deposit,
so the Fourier modulus of the subdensity at $h$ is
$$
       \tfrac12|\widehat F(3^n2^{-h}\xi)|\,|F_{h-1,n-1}(\xi)|.
$$
For $|\xi|\le 2^{n^{1/4}/2}$ the multiplier
$1-\widehat J(\xi)$ is $O(2^{-n^{1/4}}|\xi|)$. Its squared
integral on this range is exponentially small in $n^{1/4}$.
Up to $R_*=2^{(\beta+2\epsilon)n}$ use the preceding
dyadic estimate, with $P$ chosen large, then $\epsilon$
small enough for $h-1$ to qualify at $R_*$. There are
$O(n)$ intervals with $\log R\gg n^{1/4}$. Above $R_*$
the variation bound gives
$$
 |\widehat F(3^n2^{-h}\xi)|
       \ll 2^{\eta m-\epsilon n} R_*/|\xi|.
$$
Choose $\eta$ small enough for exponential decay. Use the
period integral on the first partial period and sum inverse
squares on the rest, since $R_*<2^{h-1}$. This gives any
prescribed inverse power in squared integral for the
difference at each retained $h$.

The expected square root of one slope is
$\alpha=\sqrt3/(2^{3/2}-1)<1$. By subadditivity the half
moment after $n$ returns is $O(1+\alpha^n2^{\eta m})=O(1)$
after decreasing $\eta$. The same holds after smoothing.
For (3) truncate at a polynomial height large enough for
the tails by this moment bound. Use Plancherel and
Cauchy-Schwarz on the remaining interval, summing over
$O(n)$ totals and choosing $P$ for this degree.

Now couple the starts with the same independent gaps.
Their totals coincide, and the expected square root of
the distance at the end is at most $2\alpha^n2^{\eta m}$.
Translating $J$ by $v$ costs at most
$2\sqrt{2^{n^{1/4}}|v|}$ in first norm. Thus (3) for both
inputs gives
$$
       \sum_h\|L_{n,h}(F_0-F_1)\|_{L^1(\mathbb R)}\ll_A m^{-A}.
$$

### Sampling before the last returns

Sample the preceding rows by $Q_{m-n,d+h}$. For $h\le4n$
the sum of the variations of $L_{n,h}F$ is bounded by
$2^{4n}3^{-n}2^{\eta m}$ for either input. Each word costs
$3^{-n}$ times the variation and there are at most $2^{4n}$
words by counting compositions. The error between mesh sum
and integral is at most mesh times variation, also for
absolute differences. Here it costs $O(2^{4n+\eta m}3^{-m})$,
exponentially small.

By (1) the sum of all sampled masses for each input equals
its initial grid mass $1+O(3^{-m}2^{\eta m})$. The continuous
mass through $4n$ is exponentially close to one, so by
subtraction and positivity the sampled tails are exponentially
small as well. Pushing through the remaining $m-n$ returns
proves (2) for the variation case.

### Dilations of the stationary density

Fix a continuous probability density $F_*$ of bounded
variation supported on $[1,2]$, and take
$t=\lfloor\sqrt m\rfloor$. By
[[theory/models_computation/tao_power_rate/L13786_real_offset_density/_proof|L13786, Sections 4 and 5]],
$f_t=L^t F_*$ differs from $f$ in supremum norm by less
than any fixed inverse power of $m$, and both have a common
quadratic upper bound $C/(1+x)^2$ on the positive line.
The initial sampling of the scaled density uses mesh
$2^{u+1}3^{-m}$ in the scaled variable. On this mesh use
the supremum bound up to a large polynomial height and
the envelope beyond. This allows replacement of $f$ by
$f_t$ in the scaled input at cost $O_A(m^{-A})$ in
sampled mass norm.

In $f_t$ discard words with total at least $m/4$. Their
continuous mass is exponentially small by the geometric
moment bound and $t=O(\sqrt m)$. For their sampled mass,
in reverse order write the successive gap sums as $H_i$.
The output from $x\in[1,2]$ equals
$$
       3^t2^{-H_t}x+\sum_{i=1}^t3^{i-1}2^{-H_i}.
$$
Keep the deposits only through $H_i<m/4$. There are at
most $(m+1)^t$ possible partial lists. The remaining terms,
including the initial contribution, total $O(3^{t+1}2^{-m/4})$.
The discarded density is bounded by $f_t$, so its sampled
mass is bounded by a constant times
$$
       (m+1)^t(3^{t+1}2^{-m/4}+2^{u+1}3^{-m}).
$$
This is exponentially small. The retained density after
normalization and scaling has variation $O(2^u(m+1)^t)$
and bounded half moment by the same envelope before scaling.
Taking the final $\eta$ strictly smaller than the one in
the variation case absorbs the subexponential factor.
By (1) the sampled replacement errors cannot grow, proving
(2) for both kinds of input.

## 3. Summing the differences in time

Use $\Delta b(h)=b(h)-b(h-1)$ and henceforth convolve in
integer time only. Put $W_m(h)=L_{m,h}f$ and for $m\ge1$
define
$$
 R_m=W_m-p_1*W_{m-1},\qquad
 D_m(h)=\sum_{j\le h}R_m(j).
$$
We claim
$$
 \sup_{B,a,d}\sum_h\|Q_{0,d+h}D_m(h)\|_1\ll_A m^{-A}
                  \qquad(A>0).                               \tag{4}
$$
This primitive allows a difference to fall on the long clock
without any moment assumption on a single actual gap.

By pointwise stationarity,
$\sum_{g>u}L_{1,g}f(y)=f(2^u y)$ for integers $u\ge0$.
Separate the first forward gap and sum through the remaining
time budget $u$ for that gap. The real density with this gap
applied has partial sum $f-f(2^u\cdot)$, whereas counting
the gap only in the time gives $(1-2^{-u})f$. Thus
$$
 D_m(h)=\sum_{u\ge0}L_{m-1,h-u}\big(2^{-u}f-f(2^u\cdot)\big).
                                                               \tag{5}
$$
The $u=0$ term is zero. Write $k=m-1$. For $1\le u\le\eta k$
apply (2) at depth $k$ and delay $d+u$. The cost in (4)
is $O_A(2^{-u}k^{-A})$ for each such $u$.

For $u\ge U=\lfloor\eta k\rfloor+1$ push absolute values by
(1), paying the norm at $Q_{k,d+u}$. The $2^{-u}f$ terms
sum to $O(2^{-U})$ by the quadratic bound. In the other
terms write $w=2^u y$ with $y\in\mathcal X_{k,d+u}$.
The integer $B3^k w$ has exact binary valuation $u$ and
residue $2^{-d}a\bmod B$. Across **all** these grids it
is counted at most once. Since $B$ is odd, the $w$ lie in
one progression of step $2^U3^{-k}$. Hence
$$
 \sum_{u\ge U}\sum_{y\in\mathcal X_{k,d+u}}
             2\cdot3^{-k} f(2^u y)\ll 3^{-k}+2^{-U}.
$$
This also covers $k=0$ and proves (4).

## 4. The joint estimate and its sharpness

Since $R_m=\Delta D_m$ and $W_0=p_0 f$, telescoping gives
$$
 W_q(h)-p_q(h)f=\sum_{m=1}^q(\Delta p_{q-m}*D_m)(h).          \tag{6}
$$
Unimodality and the central binomial bound give
$\|\Delta p_n\|_1\ll(1+n)^{-1/2}$, including $n=0$.
For each term of the convolution at shift $j$ use (4)
with delay $j$. Thus the first norm of (6) after sampling
at $Q_{0,h}$ and summing over $h$ is
$$
       \ll\sum_{m=1}^q(1+q-m)^{-1/2}m^{-3}\ll q^{-1/2}.
$$
Choose $0<\delta<\min(\eta,\log 3)$, with $\eta$ as
in (2) at $A=3$. The normalized interval density of (a)
has variation at most $2^{1+\delta q}$ and half moment at
most $2^{\delta q/2}$. Apply (2) and (1) to replace the
stationary start by this one. Normalizing the sampled mass
to probability costs $O(2^{\delta q}3^{-q})$. This proves (a).

For the lower bound take $I=(0,1]$, $B>2^{3q}$ odd and
$a\equiv2^{2q}\bmod B$. At $h=2q$, $y=1/B$ lies on the
prescribed grid. The last deposit alone is at least
$2^{-2q}$, so this site is impossible. Its comparison mass
is $\gg q^{-1/2}$ by $f(y)\gg(1+y)^{-2}$ and Stirling.
The same example with $X=3^q$ has $w_{2q}<1$ in (b).

To see why the comparison weights need not sum to the
clock mass at a given $h\ge q$, take respectively
$a\equiv 2^h$ and $a\equiv-2^h$ modulo a large odd $B$.
The two grids start at $1/B$ and $2-1/B$ and have step
two. The first row total minus the second, divided by
$p_q(h)$, is
$$
 2f(1/B)+2\sum_{j\ge1}\big(f(2j+1/B)-f(2j-1/B)\big).
$$
The sum tends to zero by continuity at positive integers
and the quadratic envelope from L13786. The first term
stays bounded away from zero by the lower bound there.
Thus the two totals cannot both equal $p_q(h)$.

## 5. Stop at the first width at most one

For (b) take independent gaps $g_i$ of mass $2^{-g}$.
With $H_0=0$ and $H_t=\sum_{i=1}^t g_i$, put
$$
 W'_t=X2^{-H_t}3^{t-q},\qquad
 R'_0=0,\qquad R'_t=(3R'_{t-1}+1)2^{-g_t}.
$$
Here $W'_t$ and $R'_t$ describe the width and left endpoint
of the affine image of the initial interval. Let $\tau$ be
the first $0\le t\le q$ with $W'_t\le1$, or infinity if
there is none. Give each actual initial point mass $2/X$,
changing the probability law by $O(1/X)$ in first norm
by the mesh. For a word through date $t$ the actual mass
distribution at residual depth $k=q-t$ is its independent
probability $2^{-H_t}$ times
$$
      Q_{k,H_t}\left((W'_t)^{-1}
                  {\bf1}_{(R'_t,R'_t+W'_t]}\right).           \tag{7}
$$
This follows word by word from (1), including words with
no grid point in their image. Thus the independent law
can be split at the cut provided we retain the sampled
weights in (7).

Under the independent law the following bounds are uniform in $X,q$.
$$
 \begin{aligned}
 \sup_d\mathbb E[(1+\sqrt{R'_t}){\bf1}_{H_t=d}]
                 &\ll(1+t)^{-1/2},\\
 \Pr(\tau=t,W'_t\le 2^{-s})
                 &\ll 2^{-s}(1+t)^{-1/2}
                    \qquad(t\ge1,\ s\ge0).
 \end{aligned}                                                \tag{8}
$$
For the first, the deposit using the last $i$ gaps has
expected square root $3^{-1/2}\alpha^i$. Given these gaps
the independent total of the other $t-i$ has point masses
$O((1+t-i)^{-1/2})$. Sum the geometric bound, using
subadditivity. For the second, fix $g_t$. Crossing from
$W'_{t-1}>1$ to $W'_t\le1$ restricts $H_{t-1}$ to an
interval of length at most $g_t+1$. Averaging the point
bound gives the case $s=0$. Given the past and a crossing,
the excess of the last gap over the least required integer
has geometric tail. Rounding the threshold costs at most
a factor two, proving (8).

On $\tau=\infty$, $W'_q=w_{H_q}>1$. In (7) move the
interval to $(0,W'_q]$. The cost per unit of independent
probability is $O(\sqrt{(1+R'_q)/W'_q})$, by counting mesh
points on the symmetric difference and using the constant
bound for the whole mass. By (8) and
$\sum_{h<\log X} w_h^{-1/2}=O(1)$ this costs
$O(q^{-1/2})$ overall.

On $\tau=t<\infty$ we replace (7) by $Q_{k,H_t} f$ for
the **remaining joint duration and site law**. To prove
the total error $O(q^{-1/2})$, first keep those cuts with
$k$ sufficiently large and
$$
             W'_t\ge2^{-\delta k},\qquad
             R'_t+W'_t\le2^{\delta k}.
$$
A cut at zero qualifies by the assumption on $X$ for
large $q$. For each retained cut apply (2) with $A=3$
and delay $H_t$, since the two bounds control variation
and half moment as in Section 4. The total cost by (8) is
$$
       \ll \sum_{t=0}^q (1+t)^{-1/2}(1+q-t)^{-3}
         \ll q^{-1/2}.
$$

The independent probability of all discarded finite cuts
is $O(q^{-1/2})$. Bounded $k$ cost this by (8), and a
width failure has the extra factor $2^{-\delta k}$.
If the lower bound on the width holds, $W'_t\le1$ leaves
only $O(1+k)$ possible values of $H_t$. Thus for large
$k$ the upper endpoint failure costs at most
$O((1+k)2^{-\delta k/2}(1+t)^{-1/2})$ by the first part
of (8). Summing gives the assertion. The replacement
mass on these cuts obeys the same bound because $Q_{k,H_t}f$
has uniformly bounded mass.

One also needs the **actual** discarded mass. On retained
cuts (7) has total mass $1+O(3^{-k}2^{\delta k})$ per unit
of independent probability by the mesh. When $\tau=\infty$
the analogous error is $O(1/W'_q)$. These errors sum to
$O(q^{-1/2})$ by (8). Subtract both groups from the known
initial mass $1+O(1/X)$, comparing with independent total
one. This bounds the missing actual mass by $O(q^{-1/2})$
without averaging a reciprocal width across large overshoots.

## 6. Sum over cuts before taking the norm

Write $a_n(d)=\Pr(H_n=d,\ \tau\le n)$ under the independent
law for $0\le n\le q$. Then
$$
                    \|\Delta a_n\|_1\ll(1+n)^{-1/2}.           \tag{9}
$$
For $n>0$, given $H_n=d$ the word is a uniform positive
composition of $d$ into $n$ parts. Increase one part by
one, choosing it in proportion to its size. Every output
composition of $d+1$ has incoming weight proportional to
the sum of its parts less one per part, namely $d+1-n$.
Thus the output is uniform. Increasing a gap cannot
destroy a crossing by $n$, so $a_n(d)/p_n(d)$ is
nondecreasing on the support of $p_n$. The variation of
its product with $p_n$ is at most $3\sup p_n$, by
unimodality and the unit bound on the ratio. This gives
(9), with $n=0$ immediate.

Apply (6) at the remaining depth $q-t$ after each finite
cut with the replacement start. The main term summed over
cuts is $2a_q(h) f(y)$ on $y\in\mathcal X_{0,h}$. In the
term indexed by $m$ the independent prefixes through the
cut followed by $q-t-m$ free gaps give exactly $a_{q-m}$,
since their total law is that of $H_{q-m}$ restricted to a
crossing by $q-m$. The difference commutes with these
time shifts. The whole signed error is therefore
$$
            2\sum_{m=1}^q(\Delta a_{q-m}*D_m)(h)(y).
$$
At shift $j$ of the convolution, the terminal grid
$\mathcal X_{0,h}$ is the grid for time $h-j$ with
delay $j$. Thus (4) and (9) give total error $O(q^{-1/2})$
as in Section 4. Applying the bound in (a) to each residual
duration separately would lose the cancellation in (9).

The uncut contribution after shifting the interval is
$2(p_q(h)-a_q(h)){\bf1}_{0<y\le w_h}/w_h$.
At $w_h\le1$ all words have crossed. The independent
probability of a finite cut followed by $W'_q>1$ is
$O(q^{-1/2})$. Indeed, given the cut at $t$, the expected
square root of the remaining width multiplier is
$\alpha^{q-t}$. Multiply by the bound on $\Pr(\tau=t)$
in (8), including $t=0$ by the trivial bound, and sum.
At $w_h>1$ both comparison measures have bounded total
mass on the terminal grid after removing the clock factor.
This proves (b).

## 7. The law on components

Take $B=1$. The odd grid masses $2f(y)$ sum to one by
L13786. By
[[theory/models_computation/tao_power_rate/L14130_first_hits_and_masses_of_tilted_minima/_index|L14130]]
the natural densities of the components form a probability
$D$, obtained by assigning each tilted minimum to its
component. The densities on odd integers are the same by
subtracting the even starts, since $C(2x)=C(x)$. Convergence
holds in first norm because the components are countable
and the limits sum to one. Indeed truncate to finitely many
components of total limiting mass arbitrarily near one.

At $w_h>1$ replace $2{\bf1}_{0<y\le w_h}/w_h$ on the odds
by uniform probability through $w_h$. The change in mass
norm is $O(1/w_h)$ per unit clock probability and hence
$O(q^{-1/2})$ overall. For fixed $K>1$ dates with
$1<w_h\le K$ cost $O((1+\log K)/\sqrt q)$ by the point
bound on $p_q$. Above $K$ use the preceding first-norm
convergence and let $K$ grow after $q$. This proves the
joint estimate in (c). The independent gaps have mean
two and variance two, so the central limit theorem gives
$\Pr(H_q<\log X)=\Phi(\lambda)+o(1)$ uniformly in $X$
by continuity of the normal distribution function and
the point bound. Summing out the time gives the claimed
mixture.
