---
name: theory/models_computation/tao_power_rate/L15556_ordered_series_of_signed_currents/_proof
desc: |
  Count strict arrivals using a specified edge. Their first tilted
  minimum gives a positive current with a bounded scaled moment.
  Approximate two such currents by one ternary table times
  different marks. Use residue, cube, and translate estimates
  on the marks.
tags: []
sources: []
created: 2026-12-26T11:48:49Z
updated: 2026-12-26T11:48:49Z
---

# theory/models_computation/tao_power_rate/L15556_ordered_series_of_signed_currents/_proof

***

We prove the diffuse assertions of [[theory/models_computation/tao_power_rate/L15556_ordered_series_of_signed_currents/_index|L15556]].
The [[theory/models_computation/tao_power_rate/L15556_ordered_series_of_signed_currents/sparse|sparse comparison]] has a separate proof.
Use $\sigma=1/16$, $\theta=\log_2 3$, and $\kappa=\tfrac12\ln(4/3)$.

## 1. Strict arrivals and the incoming current

Let $\mathcal A_z$ consist of all positive $x$ with $T^t x=z$
for some $t\ge0$ and
$$
                T^{t-i}x>2^{\sigma i}z\qquad(1\le i\le t).
$$
This includes $z$. The visit is the first, so no site repeats
through that time. Put $f_z=1_{\mathcal A_z}$,
$A_z(X)=\sum_{x\le X}f_z(x)$. We use
`paper/parts/p04_backward_tree/first_arrivals_uniform.tex`,
`strict_size_law` and `strict_bands_measure`, in the form
$$
 A_z(X)\ll X/z,\qquad
 d_z=\lim_{X\to\infty}A_z(X)/X
        =\int\frac{dB_z(U)}{\kappa(z-U)}.                         \tag{4}
$$
The count bound is uniform and the limit is for each fixed
target. The offset measure $B_z$ has bounded mass, support in
$[0,8]$ with $1-U/z\ge\exp(-8/z)$, mass bounded below by an
absolute positive constant for $3\nmid z$, and zero mass
otherwise. In particular $d_z\asymp 1/z$ for $3\nmid z$.

For an odd $z$ prime to three, send a unit from each strict
visitor through $X$ along its path to $z$. Divide all loads by
$A_z(X)$ and let $X$ tend to infinity. We show that the edge
loads converge to a nonnegative current $J_z$. It is zero off
$\mathcal A_z\setminus\{z\}$ since every suffix is strict.

For $y$ in that set let $t$ be its time to $z$. Define
$\mathcal W_j(y)$ by
$$
 T^j w=y,\qquad 2^{\sigma i}T^i w\ge w\ (1\le i\le j),\qquad
 w>2^{\sigma(j+t)}z .                                           \tag{5}
$$
For other $y$ take empty sets. The unnormalized load at $y$ is
exactly $\sum_{j\ge0}\sum_{w\in\mathcal W_j(y)} A_w(X)$.
Indeed take the **first** minimum of $2^{\sigma i}T^i x$
through the departure site $y$ inclusive. At that minimum $w$
the prefix is strict, and the weak inequalities allow later ties.
Conversely (5) and strictness from $y$ give strictness from $w$
to $z$. Prepending any strict arrival at $w$ restores the path
with this unique cut.

Let $U_j(y)=\sum_{w\in\mathcal W_j(y)}1/w$ and $I_Y=(Y,2Y]$.
For some absolute $\delta>0$,
$$
       yU_j(y)\ll3^j,\qquad
       \sum_{y\in I_Y}U_j(y)\ll (1+j)2^{-\delta j}.             \tag{6}
$$
There are at most $2^j$ predecessors and
$w+1\ge(2/3)^j(y+1)$ by $Tx+1\le3(x+1)/2$. This proves the
first bound. Since $w\le2^{\sigma j}y$, only $O(1+j)$ binary
octaves of $w$ occur, and each $w$ determines one $y$.
In $[2^b,2^{b+1})$ we have $b\ge\sigma j-1$ by (5). Take
$i=\min(j,b)$. If $h$ counts odd steps through $i$ departures,
the affine formula gives
$$
 T^i w\le3^h(2^{-i}w+1),\qquad \theta h\ge(1-\sigma)i-1 .
$$
The second bound uses $2^{-i}w\ge1$ and the weak test.
All $i$-bit parity words occur equally often on this octave.
Adding $2^r$ keeps the first $r$ bits and changes the next site
by $3^h$ for $h$ odd steps among them, giving both lifts. Since
$(1-\sigma)/\theta>1/2$, the fair binomial tail is exponentially
small in $i$, proving (6). The same proof at $i=b$ bounds by
$O(Z^{1-\xi})$ the number of $w\le Z$ passing the weak tests
through $\lfloor\log_2 w\rfloor$, for some absolute $0<\xi<1$.

By (4) and (6) dominated convergence at each $y$ gives
$$
           d_zJ_z(y)=\sum_{j\ge0}\sum_{w\in\mathcal W_j(y)}d_w .
                                                                    \tag{7}
$$
Finite degree passes the divergence to the limit, giving
$\partial J_z=-\delta_z$ as each individual starting atom
vanishes. For $p>1$ close enough to one, (6) yields
$$
 \frac1Y\sum_{y\in I_Y}(YU_j(y))^p
    \ll (1+j)(3^{p-1}2^{-\delta})^j,\qquad 3^{p-1}2^{-\delta}<1 .
$$
Summing the $p$th roots gives the octave bound in (2) for
$J_z$. Summing over octaves, choosing $p\le r$, also gives
$J_z\in\ell^r$ for every $r>1$.

## 2. One table for all roots

For integers $1\le L\le c_0\log_2 Y$ with a sufficiently small
absolute $c_0>0$ there is a nonnegative table $G_L$ of period
$3^{2L}$ and bounded mean, independent of $z$, satisfying
for every $P>0$
$$
 \sum_{y\in I_Y}\left|d_zJ_z(y)-f_z(y)G_L(y)/y\right|
                         \ll_{P,z} L^{-P}.                        \tag{8}
$$

Omit $j>L$ by (6). In (5) drop the last inequality for
$j\le L$. Every added $w$ satisfies $w\le2^{\sigma(j+t)}z$.
Its tilted values stay at least $w$ through $j+t$ by the
weak tests and strictness from $y$. For $w$ sufficiently large
in terms of $z$ this lasts through $\lfloor\log_2 w\rfloor$.
Since $w\le 2^{\sigma L}2Y$, the count in Section 1 gives at most
$O_z((L+1)(2^{\sigma L}2Y)^{1-\xi})$ affected sites $y$.
The first bound in (6) still holds after the drop, costing
$O(3^L/Y)$ per site summed over $j$. This saves a power of $Y$
if $(1+\sigma c_0)(1-\xi)+c_0\theta<1$.

Write $B(u)=3^h2^{-j}$ for the slope of a forward parity
word $u$ of length $j$ with $h$ ones. Denote its inverse
argument at $y$ by $I(u,y)$. The word requires one class of
$y$ modulo $3^h$. Indeed, on the starting class modulo $2^j$
the outputs form one progression of step $3^h$ over the
integers. Given that output class, uniform further trits leave
$I(u,y)$ uniform modulo any fixed power of three.

Let $D_L(w)$ sum $B(v)$ over length-$L$ words invertible at
$w$ that pass the following test. In forward order, every
nonempty suffix of length $i$ and count $b$ must satisfy
$3^b<2^{(1-\sigma)i}$.
For the arguments here, this is the strict row mass at length
$L$. Indeed all slopes, reciprocal slopes, and affine shifts of
length at most $L$ are at most $2^{O(L)}$ in absolute value,
and $w\gg Y2^{-L}$. Thus inverse sites are positive for large
$Y$ and the normalized height tests differ from the homogeneous
tests by $O(2^{O(L)}/Y)$. The gap in a homogeneous test is at
least $2^{-O(L)}$ since $|3^{16b}-2^{15i}|\ge1$ for $i>0$.
Reduce $c_0$ to make every comparison exact. This applies also
to the weak prefix tests in (5), now with the opposite strict
inequality. We have $y/w=B(u)(1+O(2^{O(L)}/Y))$.

By `strict_bands_convolution` in the same file, on $(-1,9)$
the strict row mass differs from the mass of $B_w$ by
$O_P(L^{-P})$ uniformly in $w$. Using (4) and bounded offsets,
$$
                  \kappa w d_w=D_L(w)+O_P(L^{-P})+O(1/w).
$$
Consequently take
$$
 G_L(y)=\frac1\kappa\sum_{j=0}^L
        \sum_{\substack{|u|=j\\\text{all prefixes pass}}}
             B(u)D_L(I(u,y)),                                    \tag{9}
$$
omitting inadmissible terms. Passing requires $3^b>2^{(1-\sigma)i}$
on every nonempty prefix. The weights $1/w$ summed over this
octave with the relaxed tests are bounded by (6) and the cost
of dropping the last inequality. Thus the substitution proves
(8), with $Y$ large enough to exclude $y=z$.

The table uses at most $L$ trits for each inversion and $L$
more for $D_L$. A word $u$ contributes with probability $3^{-h}$
under uniform trits, so its mean weight is $2^{-j}$. Hence
$D_L$ has mean at most one. The mean of (9) is bounded by
$1/\kappa$ times the sum over $j$ of the fair probabilities of
passing the prefix tests, finite by the same binomial tail.

## 3. Smooth sampling despite defects

Every failure of $f_z(n)=f_z(Tn)$ away from $z$ has
$f_z(Tn)=1$, $f_z(n)=0$. The failed initial strict inequality
then keeps the entire tilted path through $z$ at least $n$.
As above this lasts to binary length for all sufficiently large
$n$. Hence the defects through $Y$ number $O_z(Y^{1-\xi})$.

Let $g$ be any fixed bounded function of mean zero in natural
averages with $O_g(Y^{1-\xi})$ such defects. For any $P>0$
some $\eta>0$ depending on $P,\xi$ gives, for every fixed smooth
compactly supported $W$ on $(0,\infty)$,
$$
 \frac QY\left|\sum_{n\equiv a\bmod Q} g(n)W(n/Y)\right|
                \ll_{P,W,g}(\ln Y)^{-P}\qquad(Q\le Y^\eta).      \tag{10}
$$

First take odd $Q$. Put $t=\lfloor c\log_2 Y\rfloor$ for
$c>0$ small in terms of $\xi$. Replacing $g(n)$ by $g(T^t n)$
through $Y$ changes $O_g(t2^t(2^tY)^{1-\xi})=O_g(Y^{1-\xi/2})$
terms by the image and preimage bounds. Apply
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897 (1)]]
to the endpoint at time $t$ on $1\le n\le\lfloor Y\rfloor$,
with progression step one and time coefficient $c/2$.
Shrinking $\eta$ absorbs the defect error multiplied by $Q/Y$
and the $O(Q/Y)$ rounding error in class sizes. We obtain
$$
 \frac QY\sum_{\substack{n\le Y\\n\equiv a\bmod Q}}g(n)
     =\frac1Y\sum_{n\le Y}g(n)+O_{P,g}((\ln Y)^{-P}).             \tag{11}
$$

To estimate the unrestricted smooth mean, let $G(s)=\sum g(n)n^{-s}$
for $\Re s>1$ and $E(n)=g(n)-g(Tn)$. Reindexing on both parities
gives
$$
 \begin{aligned}
 (2^s-1-3^{s-1})G(s)
  ={}&3^{s-1}\sum_n(3[\,n\equiv2\bmod3\,]-1)g(n)n^{-s}\\
     &+3^s\sum_{n\equiv2\bmod3}g(n)((n-1/2)^{-s}-n^{-s})\\
     &+2^s\sum_n E(n)n^{-s}.
 \end{aligned}                                                  \tag{12}
$$
All derivatives on the right extend continuously to
$1\le\Re s\le5/4$ with polynomial growth in $|\Im s|$.
Use partial summation and (11) at three with arbitrarily large
$P$ in the first term. Integrate the derivative in the base over
$[n-1/2,n]$ in the second and use the defect count in the third.
Mean zero implies $(s-1)G(s)\to0$ along the real axis by partial
summation. Thus the numerator vanishes at the simple zero at one
of the multiplier, whose derivative there is $\ln(4/3)$.

For $s=u+it$, $1\le u\le5/4$, divide the multiplier by $2^s$. Its real part is
bounded below by a positive constant times
$$
 u-1+\|t\ln2/(2\pi)\|^2+\|t\ln(3/2)/(2\pi)\|^2
$$
where $\|\cdot\|$ denotes distance to the nearest integer.
Indeed $2^{-u}+(3/2)^u/3$ is strictly convex with value one at
one and two. At large $|t|$ let $j$ and $h-j$ be the two
nearest integers in this display. Then $|h|\asymp |t|$ and the
sum of the distances dominates $|j-h\log_3 2|$ up to a constant.
Use $|j-h\log_3 2|\gg |h|^{-103/25}$ from
`paper/parts/p05_non_reaching_orbits/rising_blocks.tex`,
`lem_irrationality_log3_2`. The distances vanish simultaneously
only at zero. Near $s=1$ divide the numerator by $s-1$ by
integrating its derivative along the segment from one. These
bounds give smooth boundary values of $G$ with polynomial
growth of each derivative.

By Mellin inversion the unrestricted sum divided by $Y$ is
the integral of $G(s)\widehat W(s)Y^{s-1}$ against $ds/(2\pi i)$
on any line $1<\Re s\le5/4$, where
$\widehat W(s)=\int_0^\infty W(u)u^{s-1}\,du$. Rapid vertical
decay with all derivatives permits passage to $\Re s=1$ and
$\lceil P\rceil$ integrations by parts. This proves (10) for
$Q=1$. Partial summation in (11) proves it for odd $Q$, with a
smaller exponent to allow all scales on the support of $W$.

For $Q=2^k d$, $d$ odd, the prescribed binary class fixes
$k$ parities, so $T^k n=y=Mn/2^k+u$, $M=3^h$ for the odd
count $h$, $0\le u\le M$. The progression maps to a class
modulo $Md$. Replacing $g(n)$ by $g(y)$ costs $O_{W,g}(QY^{-\xi/2})$
in (10) by the same defect count for small $\eta$.
At $Y'=MY/2^k$ change $W((y-u)/Y')$ to $W(y/Y')$ at cost
$O_W(2^k/Y)$ times a bound for $g$. Only positive preimages
occur on these supports for large $Y$. Since $Md/Y'=Q/Y$,
$Md\le Y^{\theta\eta}$, and $Y'\ge Y^{1-\eta}$, a sufficiently
small exponent brings this into the odd case.

## 4. Periodic tests and the ordered sums

For odd roots $m,v$ prime to three put
$$
        j=J_v-J_m,\qquad g=f_v/d_v-f_m/d_m .
$$
Then $\partial j=\delta_m-\delta_v$ and $g$ has mean zero.
For general starts, strip powers of two, take one odd step
if divisible by three, and strip powers of two again.
Apply the construction at the resulting odd units, adding the
path from $m$ to its unit and subtracting the path from $v$ to
its unit. These finite changes have no effect at large heights.

For a smooth $W$ use (8) with $L=\lfloor c_1\log_2 Y\rfloor$
on the boundedly many octaves in its support. In the sum of
$j(x)W(x/Y)a(x\bmod Q)$ replace $j(x)$ by $g(x)G_L(x)/x$
at cost $O_{P,W,m,v}((\ln Y)^{-P})$. The combined period divides
$Q3^{2L}$. Take $P=A$ and $c_1,\eta_A$ small enough to use
(10) on this period with $W(t)/t$. Summing the class errors
against $G_L a$ costs only its bounded mean absolute value.
This proves the smooth test for $j$.

By (2) for $j$, on any fixed compact height band, $O(\delta Y+1)$
sites cost $O((\delta+1/Y)^{1-1/p})$ in absolute mass.
Consequently the smooth estimate at $A=2$ gives (3) for the
table test by smooth approximation, even with an interval
restriction. The bound is uniform over interval endpoints,
since a finite mesh leaves only strips of width $O(\delta)$
in scaled height and we can let $\delta$ decrease after $Y$
tends to infinity. The period exponent is independent of these
fixed approximations.

For a fixed periodic $f$, successive sums with smooth cutoffs
$\chi(x/2^k)$ differ by $O_f(k^{-2})$ as $k\to\infty$, since
$\chi(t/2)-\chi(t)$ is a smooth band test. For
$2^k\le X\le2^{k+1}$ the difference between the sharp sum
through $X$ and the smooth sum is $o(1)$ by the same approximation
on $[1,2]$. This proves ordinary convergence.

## 5. Oscillatory tests

Fix $L$ first. By (8) the upper limit of the first-norm
replacement error is $O_{P,W,m,v}(L^{-P})$ on a fixed band.
We can then approximate $g$ in mean by a centered mark with
only finitely many defects.

Indeed, for $R>z$, read $f_z$ at first entry to $[1,R]$, using
zero if there is no entry. This mark $f_{z,R}$ changes only at
departures at most $R$. It dominates $f_z$ by strictness of
suffixes. At a discrepancy the suffix from entry to $z$ is
strict, but an earlier tilted value is at most the final one.
Thus the first tilted minimum through $z$ occurs before entry,
even for a tie. Its site $w>R$ receives a strict arrival and
stays tilted at least at its starting value through $z$. As
in Section 2 this lasts to binary length for sufficiently large
$R$. By (4) and the count in Section 1 the discrepancy through
$X$ is bounded by
$$
          O\left(X\sum_{w>R\ \mathrm{as\ above}}1/w\right)
             =O_z(X R^{-\xi}),
$$
summing in octaves. The approximating marks have natural means
by [[theory/models_computation/tao_power_rate/L13806_sharp_threshold_for_defects/_index|L13806]]
with zero defect allowance beyond finitely many octaves.
Centering the normalized difference therefore at most doubles
its mean absolute error. Take $R$ large after $L$, since the
fixed table $G_L$ has finite supremum.

It remains to treat a bounded real centered mark $h$ with
finite defects. The height weight, including the factor $Y/x$,
can be approximated by steps on the band.

For the polynomial test the fixed table can be expanded into
finitely many linear phases. Choose $s\ge2$ greater than the
degree bound. Extend $h1_{[1,N]}$ by zero to a cyclic group of
order $M=\lceil(s+3)N\rceil$. Its normalized cube average of
order $s$ tends to zero by
[[theory/models_computation/tao_power_rate/L14164_cube_averages_of_marks/_index|L14164]].
Indeed every supported cube lifts uniquely to an integer cube.
Take differences of the representatives of each neighbor and
the base. Every vertex sum differs from its representative
by less than $M$, hence agrees. There are $O_s(N^{s+1})$
integer cubes and the cyclic normalization is $M^{s+1}$.
Multiplication by $e(P)$ does not change the cube average
with alternate vertices conjugated, since the $s$th difference
of $P$ vanishes. Repeated Cauchy–Schwarz bounds the absolute
mean to power $2^s$ by this average. Thus
$\sum_{x\le N}h(x)e(P(x))=o(N)$ uniformly. Take interval
differences to conclude.

For the linear phase with a table, the fixed extra period
still gives a common period $Q=o(Y)$. Divide the combined
table by $1+\|G_L\|_\infty$ to bound it by one. On a fixed band
$I=[aY,bY]$, $0<a<b$, grouping by residue and applying
Cauchy–Schwarz bounds the squared modulus of the unnormalized
sum by
$$
 Q\sum_{\substack{t\in Q\mathbb Z\\|t|\le (b-a)Y}}
        \left|\sum_{x\in I\cap(I-t)}h(x)h(x+t)\right| .
$$
The phase on each difference is constant. Terms with
$|t|\le\delta Y$ cost $O(QY+\delta Y^2)$. At larger positive
shifts each inner sum is $o_\delta(Y)$ uniformly by
[[theory/models_computation/tao_power_rate/L14137_marks_at_macroscopic_translates/_index|L14137]]
under its finite-place rational Subspace Theorem hypothesis.
Indeed its product law has zero centered correlation. For each
endpoint $uY$ with $a\le u\le b$, divide the initial sum into
a fixed number of octaves ending there and a tail of arbitrarily
small relative length. Each retained octave has shift comparable
to its scale uniformly in $u$. Subtract the initial sums and
exchange the two sites for negative shifts. The large shifts
cost $o_\delta(Y^2)$ in total. Let $\delta$ decrease to zero.

## 6. Residuals and the deletion

For $u(t)=1_{t\le1}$ or $u=\chi$ and large $Y$,
$$
 \partial(j\,u(x/Y))(y)-b(y)=
       \sum_{Tx=y}j(x)\big(u(y/Y)-u(x/Y)\big).                  \tag{13}
$$
For the sharp cutoff the contributing tails lie in $[Y/2,2Y]$,
their images in $[Y/3,3Y]$. Since each site has at most two
parents, (2) follows from the octave estimate. To test (13)
split by parity. The height arguments use $Tx=x/2$ or
$Tx=3x/2+1/2$. Dropping $1/2$ only in height arguments costs
$O(1/Y)$ for smooth tests with smooth cutoff and $o(1)$ in
(3) by continuity and (2) at the finitely many endpoints.
All terms stay on a fixed compact height band. A table at $Tx$
has period $2Q$ in $x$, and the polynomial on each parity has
the same degree bound. Include the parity indicator in the table
or expand it into two linear phases, increasing a degree bound
of zero to one. Shrinking the period exponent absorbs the factor
two. This proves the residual estimates. Since $f\circ T$ is
periodic, testing the sharp residual against $f$ and passing
to the ordered limits proves (1).

For the deletion take $J_{85}-J_5$ plus the finite path
$$
                 85,128,64,32,16,8,4,2,1 .
$$
Here $J_5(5)=0$ and the path from five goes through eight to
the cycle of one, never reaching $85$. Thus $J_{85}(5)=0$
also. The resulting divergence is $\delta_5-\delta_1$, and
finite changes preserve every large-scale test.
