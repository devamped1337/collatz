---
name: theory/g2_divergence/L16204_frequency_gaps_and_observation_times/_proof
desc: |
  Move paired roots in a Fourier predictor to cover small gaps. Count
  tilted records by removing a ternary digit and summing a fair array
  with signed errors. Elementary logarithm separation gives a uniform
  clock estimate. Compare uniform and selected inputs.
tags: []
sources: []
created: 2026-12-27T11:47:27Z
updated: 2026-12-27T11:47:27Z
---

# theory/g2_divergence/L16204_frequency_gaps_and_observation_times/_proof

***

For [[theory/g2_divergence/L16204_frequency_gaps_and_observation_times/_index|L16204]]
we use the parity bijection and loss estimate (2) in the
[[theory/g2_divergence/L16203_visibility_of_reflected_phases/_proof|proof of L16203]].
Sections 5 to 9 continue that numbering. We derive the predictor, the
counting estimates and the separation of binary and ternary powers here. In
particular no quantitative input about inverse visits is needed.

Write $T$ for the shortcut with even branch $x/2$ and odd branch $(3x+1)/2$,
$b_i=T^i x\bmod 2$, $J_t=\sum_{i<t} b_i$, $\log=\log_2$ and $\ln$ for natural
logarithms. Set

$$
\theta=\log 3,\quad \gamma=1-\theta/2,\quad \sigma=\theta/(2\gamma^{3/2}).
$$

Thus $W_t=t-\theta J_t$, $R_t=2^{W_t}$ and $T^t x=x/R_t+U_t$ with
$R_t U_t=\sum_{i<t} b_i R_i/3$ by (1).

## 5. Frequency sets with small gaps

Use $dm$ for normalized length on $\mathbb T$ and $J_E(F)=\int_E|F|^2dm$.
From odd $p$, put $c_t=w_t b_t$, with $w_t$ the product of the plus losses at
odd departures strictly before $t$. Use either

$$
F=\sum_{t<N}c_t z^t,\quad\text{or}\quad F=\sum_{t\ge0}c_t e^{-t/N}z^t.
$$

The first includes the exit response with $N$ the first shortcut date of an
odd site above $R\ge p$. In this section assume a fixed escaping positive odd
start $p$. Inside the first $N$ dates either weight sequence (including any
radial damping) is decreasing in the weak sense and at least $\eta=e^{-169}$
by (2). All coefficients everywhere have modulus at most one.

**Window theorem.** Suppose $E$ contains, modulo null sets, a compact set $K$
of positive measure. Assume for every sufficiently large $N$ there is a union
of $o(\log N)$ arcs differing from $K$ by measure at most $1/N$. Then for
either reading and $0<\epsilon<1$,

$$
J_E(F)\gg_{K,p,\epsilon}(\log N)^{1-\epsilon}. \tag{6}
$$

The same applies to the conjugate union by reality of the coefficients, at
cost two. For exits $N>\log(R/p)$ by the elementary growth bound. The
improvement concerns the **number** of arcs. With all lengths available the
change of error from $N^{-2}$ to $N^{-1}$ by itself is just reindexing.

### 5.1. Two scales and paired roots

Put $n=\log N$, $d=\lfloor n/(10000\ln n)\rfloor$ and choose
$0<\delta<\epsilon/8$. At parameters $\lceil n^{12}\rceil$ and $N^2$ take
respectively the coarse and fine unions $U,W$. Thus $U$ has $o(d)$
components, $W$ has $o(n)$, and $U\setminus W$ has total length at most
$2n^{-12}$. Mark a center in each component of this last difference. Endpoint
choices are immaterial. The following weaker two-scale hypotheses suffice,
even along a subsequence.

* $U$ has $o(d)$ arcs and $m(K\setminus U)=o(1)$. The set $W$ is measurable with $m(W\setminus E)\le N^{-2}$.
* Outside $o(d)$ cells of the equal $d$-grid, $U\setminus W$ is covered up to null sets by intervals of length at most $4n^{-12}$ whose centers number at most $R=o(\ln n)$ per cell. We may take $R$ integral and at least one.

Indeed from the original hypotheses and $k=o(n)$ centers choose
$R=\lceil\sqrt{(1+k/d)\ln n}\rceil$. Cells with more than $R$ centers number
at most $k/R=o(d)$. Enlarge this exceptional list by both neighboring cells
to absorb protrusions. Delete all the exceptional cells from $U$ to form $U'$
and keep the remaining required centers. In the weaker formulation simply
delete the stated exceptional cells. Thus $U'$ still has $o(d)$ components
and misses $o(1)$ of $K$.

First construct a coarse filter. In the following construction the union
denoted by $U_N$ is $U'$. The degree here will be at most $n/8$.

We prove the needed one-sided bandlimited estimate directly, in the spirit of
Beurling and Selberg. Extremality is unnecessary. Use coordinate
$z=e^{2\pi i t}$, distance to the nearest integer $\|t\|$, and let $A$ denote
the absolute Fourier sum norm. For smooth $h$,

$$
\|h\|_A\le C_2(\|h\|_\infty+\|h'\|_\infty)
$$

by Cauchy-Schwarz with weights $1+j^2$ and orthogonality for the derivative.
The Fourier series represents $h$ since convolution by
$K_d=d^{-1}|1+z+\cdots+z^{d-1}|^2$ converges uniformly for continuous
functions. Indeed this kernel has mass one and is at most $1/(4d\|t\|^2)$ by
the geometric sum and the chord bound on sine. In particular it places at
least $7/8$ of its mass within $4/d$.

With the same parameters we construct a smooth $f$ vanishing off $U_N$ and an
analytic polynomial $P$ with

$$
P(0)=1,\quad m_*= \deg P\le n/8,\quad
\|P-f\|_A=o(1),\qquad \|f\|_\infty\le d^\delta.                  \tag{7}
$$

The distinction between the many small holes and the fixed outer cutoff is
important for the arbitrarily small exponent.

Choose fixed nested neighborhoods of $K$ with positive distances between
successive boundaries,
$K\subset A_0\Subset A_1\Subset A_2\Subset A_3$, each a finite union of arcs,
with $m(A_3\setminus K)$ as small as needed. Indeed the decreasing metric
neighborhoods of a compact set have measures tending to its measure and each
fixed-radius one has finitely many components. For $K=\mathbb T$ take all
four neighborhoods equal to the circle and the fixed cutoffs one. Use the
following fixed smooth cutoffs. Let $0\le\chi,S_0\le1$, with $\chi=1$ near
$\overline{A_1}$ with support inside $A_2$, let $S_0=1$ near $\overline{A_2}$
with support inside $A_3$, and let $w$ be a smooth nonnegative bump supported
in $A_0$, of integral one and supremum at most $2/m(K)$. For the latter
normalize a cutoff equal to one on $K$. These cutoffs follow by smoothing
nested intervals with the step $s(v)/(s(v)+s(1-v))$, $s(v)=e^{-1/v}$ for
positive $v$ and zero otherwise.

Let $k_N$ count the components of $U_N$. Erode $U_N\cap A_0$ by distance
$4/d$ from its complement to obtain $V$. The lost mass is at most
$8(k_N+O_K(1))/d=o(1)$, counting endpoints. Define

$$
B=S_0-1_V,\qquad h=K_d*B,\qquad
g=(a+32\textstyle\int B\,dm) K_d*w-a-32h .
$$

Here $a>0$ is fixed sufficiently small. We have $0\le B,h\le1$, and
$\int B\le m(A_3\setminus K)+o(1)$. Choose the neighborhoods and $a$ so the
first positive term in $g$ is at most $\delta$ for large $N$. Thus $g$ has
mean zero, $-33\le g\le\delta$, and $h\ge7/8$ on
$\operatorname{supp}\chi\setminus U_N$ by the kernel bound. In particular
$8h/7$ majorizes the missing portion there. Off $A_1$, $g\le-a/2$ eventually
by separation from the support of $w$.

Let $Q$ be twice the strictly positive Fourier part of $g$, so
$\operatorname{Re}Q=g$. Put $P_\infty=\exp((\ln d)Q)$. Choose a smooth step
$\xi$ zero up to $1/4$ and one from $3/4$ onwards, in $[0,1]$, and set
$f=\chi(1-\xi(h))P_\infty$. It has the required support and size. On the
support of $\xi(h)$, $g\le\delta-8$, and both $Q'$ and $h'$ are $O(d^2)$ by
summing coefficients. Thus $\|\chi\xi(h)P_\infty\|_A=o(1)$.

On the support of $1-\chi$ the derivative $Q'$ is $O_K(1)$ with the fixed
cutoffs understood. For the smooth terms this follows by three integrations
by parts. For $1_V$, the analytic half-kernel including the constant is

$$
\sum_{j=0}^{d-1}(1-j/d)z^j=\frac1{1-z}-\frac{z(1-z^d)}{d(1-z)^2}.
$$

Its derivative is bounded uniformly off a fixed neighborhood of one. Convolve
with $1_V$ and use separation. Hence
$\|(1-\chi)P_\infty\|_A=O_K((1+\ln d)d^{-a/2})=o(1)$.

For the degree bound, extend the Laurent polynomial $g$ to radius $r=1+1/d$.
Multiplying by $z^{d-1}$ and applying the maximum modulus bound to the
reversed polynomial gives $|g(rz)|\le33r^{d-1}$ on the unit circle.
Equivalently the modulus bound for a polynomial on the disk follows by
averaging its values against the nonnegative Poisson kernel
$(1-s^2)/|1-se^{it}|^2$, whose Fourier coefficients are $s^{|j|}$ by two
geometric series. Since
$2\operatorname{Re}g(rz)=\operatorname{Re}Q(rz)+\operatorname{Re}Q(z/r)$, the
same averaging gives $\operatorname{Re}Q(rz)\le33(2e+1)<220$. By integrating
the power series at radius $r$, its exponential $P_\infty$ has coefficient
bound $d^{220}r^{-j}$. Truncate at $\lceil1000d\ln d\rceil\le n/8$ for large
$N$. The discarded absolute sum is $o(1)$ by $\ln r\ge1/(2d)$. This proves
(7).

We need centers only near $\operatorname{supp} f$, which lies inside $A_1$ at
positive distance from its complement for large $d$. In fact on
$\operatorname{supp}\chi$ at fixed distance from $A_0$, $h\to1$ uniformly.
Retain centers only in a fixed smaller neighborhood of $\overline{A_0}$
compactly contained in $A_1$, large enough to include every short interval
meeting $\operatorname{supp}f$. In the full circle case take all centers.

Place $2R$ roots at each grid midpoint $a=(j+1/2)/d$, giving the polynomial
$(1+z^d)^{2R}$ with constant one. For every retained center $a+s$ move one
pair of roots, one from $a$ to $a+s$ and its partner to $a-s$. Use factors
$1-e^{-2\pi i(a\pm s)}z$ so the constant stays one. Call the product $B_d$.
It has

$$
\deg B_d=2Rd=o(n),\qquad \|B_d\|_\infty\le \exp(O(R))=n^{o(1)}.
$$

Indeed at coordinate $v$ each moved pair multiplies the modulus by
$|1-\sin^2(\pi s)/\sin^2(\pi(v-a))|$. For the nearest midpoint let
$w=d\|v-a\|\le1/2$. Its denominator can be paid by the original factor
$|1+z^d|^{2R}\le(2\pi w)^{2R}$, since each ratio is at most $1+C/w^2$. For
other midpoints the log of the upper bound sums to $O(R\sum_{j\ge1} j^{-2})$,
by the chord inequality. Use continuity at roots. Away from $A_1$ the complex
ratio to $(1+z^d)^{2R}$, with unmoved factors canceled, is smooth with
modulus and derivative bounded uniformly. Each pair contributes $1+O(d^{-2})$
with derivative $O(d^{-2})$ by the same symmetric product identity, and there
are at most $Rd$ factors of this type.

Replace $P,f$ by $B_dP,B_df$. Their Wiener distance still tends to zero.
Indeed the coarse truncation costs $O(d^{221-500})$ before multiplication and
$\|B_d\|_A\le\sqrt{2Rd+1}\exp(O(R))$ by orthogonality. The term with
$\chi\xi(h)$ costs $O(d^{\delta-8}(1+d^2\ln d))$ before multiplication. For
$1-\chi$ first multiply by the smooth ratio on its support, extending the
product by zero where the cutoff vanishes near all displaced roots. The same
first derivative bound as before costs $O_K((1+\ln d)d^{-a/2})$. Only the
absolute coefficient sum $4^R=n^{o(1)}$ of the undisplaced power remains to
be paid. These products use the convolution triangle inequality.

Finally cut out the short intervals from $B_df$. Use a smooth function
$\kappa$ between zero and one, one within $4n^{-12}$ of the retained centers,
supported within $8n^{-12}$, with derivative $O(n^{12})$. Convolve the
indicator of the $6n^{-12}$ neighborhood with a unit mass smooth bump of
radius $n^{-12}$. On this support
$|B_d|\ll n^{-12}\|B'_d\|_\infty\le n^{-10+o(1)}$ by summing the
differentiated coefficients. The original $f$ has derivative
$O((1+d^2\ln d)d^\delta)$. Thus $\kappa B_df$ and its derivative are bounded
by $O(n^{2+\delta+o(1)})$ on a set of length $O(n^{-11})$. Their $L^2$ norms
tend to zero, which suffices in the weighted Cauchy-Schwarz proof of the
Wiener estimate. We have obtained, renaming the new pair $P,f$,

$$
P(0)=1,\quad \deg P\le n/4,\quad
\|P-f\|_A=o(1),\quad \|f\|_\infty\le n^{2\delta},
\qquad f=0\text{ a.e. off }W . \tag{7a}
$$

### 5.2. Errors and loss variation

Reset $m_*=\max(1,\deg P)$ for (7a). Predict the bit at date $t$ by the
nearest bit in complex distance to $-\sum_{j=1}^{m_*}P_j b_{t-j}$, breaking
ties towards zero. Write $v_t$ for the weights including damping when
present.
Cauchy-Schwarz gives $\|P\|_A\le2\sqrt{m_*+1}\,n^{2\delta}$. Split just
before each date in $[0,N)$ with height below $n^4$, also including the
initial and final boundaries. There are at most $1+n^4$ pieces by simplicity.
Take a longest piece, of length $L\ge N/(1+n^4)$. Its first height is at most
$n^4+p$. Relabel dates relative to this start for the next argument. For
$t>m_*$ within this piece,

$$
\|P\|_A(v_{t-m_*}-v_t)
\le \|P\|_A m_*(n^{-4}+N^{-1})=o(1).
$$

This choice of piece avoids assuming a last-visit rate for a fixed escape.

Put $B_*=2^{m_*}\le N^{1/4}$. On each interval $[r,4r)$ inside the piece with
$r\ge\lceil\sqrt N\rceil$ there is an error. Otherwise two memory states
between $r$ and $r+B_*$ coincide. At those two dates the future bits agree
for at least $3r-B_*$ steps, so the two distinct sites agree modulo
$2^{3r-B_*}$. Both are at most $(n^4+p)2^{r+B_*}$, a contradiction. Taking
successive factors of four produces $\gg\log N$ distinct errors.

At any such error, in the original date coordinates,
$|\widehat{fF}(t)|\ge\eta/8$. Otherwise replacing $f$ by $P$ costs at most
$\|P-f\|_A$ in that coefficient and replacing the preceding weights by $v_t$
costs $o(1)$ as above. After division by $v_t\ge\eta$ the predictor is then
within $1/2$ of the true bit. Orthogonal projection onto the error dates
gives

$$
n^{4\delta}J_W(F)\ \gg\ \log N .
$$

Also $\|F\|_\infty\le 2N$ by the geometric sum. By
$m(W\setminus E)\le N^{-2}$ the holes of $E$ inside $W$ cost at most four
units of energy. This proves (6). The proof works unchanged without losses.

### 5.3. Strict gain

In a closed interval of length $1/2$ remove a central open interval of
absolute length $a_j=2^{-(j+4)2^j}$ from each parent at generation $j\ge1$.
The sum of lengths removed is less than $1/4$ (successive total removals have
ratio less than $1/2$). At generation $j$ all $2^j$ pieces have equal length
between $2^{-j-2}$ and $2^{-j-1}$. The limit is compact, nowhere dense and of
positive measure. Truncate at the first $j$ with $2^{j+1} a_{j+1}\le1/N$. The
remaining gaps have total length at most this, and minimality gives
$\log N>(j+3)2^j$ for $j>0$. This proves (6).

Conversely take any measurable part of positive mass $b$ and $N_j=1/a_j$.
Every approximating arc union at error $N_j^{-2}$ must cover positive mass in
at least $(b-o(1))2^{j+1}$ different pieces. A connected arc meeting two such
pieces in positive measure covers an intervening gap of length at least $a_j$
or crosses the exterior gap. This exceeds the entire error allowance. Thus
$\gg_b 2^j$ arcs are necessary, and $\log N_j/\log\log N_j=O(2^j)$. This
excludes approximation for all large $N$ by $o(\log N/\log\log N)$ arcs with
error $N^{-2}$ on **any** positive part. One can place the initial interval
symmetrically about the real axis on the circle, so reflection does not help.

## 6. Uniform counts for a record

Fix

$$
\beta=2^{-14},\quad D_t=W_t-\beta t,\quad C_0=2^{14},\quad T_0=2^{128}.
$$

A record to $y$ at date $t$ requires $T^t x=y,\ D_t>D_i$ for all $0\le i<t$,
allowing $t=0$. Use all integer starts for the counting lemmas. Every
nonempty suffix of length $l$ has displacement $W>\beta l$. By (1), on
records

$$
0\le U_t\le 1/(3(2^\beta-1))< C_0,\qquad
0\le U_t-U_{\rm last\ l}\le C_0 2^{-\beta l}.                  \tag{12}
$$

Use $2^\beta>1+2^{-15}$, or the verified power comparison. Write
$P_t(j)=2^{-t}\binom tj$, zero off the row. Under fair bits, with
$p_*=94/149,\ \lambda=94/55$,

$$
\Pr(W_l\le\beta l)\le2^{-l/20},\qquad
\Pr(W_l\le 1)\le 2\cdot2^{-l/20}.                            \tag{13}
$$

Indeed $3^{9400}<2^{14899}$ and $14900<16384$ give $\theta p_*<1-\beta$.
Weight the odd count by $\lambda^j$ and use
$(94^{94}55^{55})^{20}2^{19\cdot149}>149^{20\cdot149}$.
For the second inequality allow one fewer odd bit. Since $2^{-1/20}<63/64$,
the fair array has total mass below 256 in any unit strip of $W=t-\theta j$.
After first arrival, a return after $l$ steps requires a displacement at most
one and subsequent bits are fresh. More generally a fixed deviation of the
mean bit from $1/2$ has exponentially small probability by Markov applied to
an exponential with small signed parameter, since the derivative of the log
moment at zero is $1/2$.

### 6.1. Quantitative removal of one trit

We give constants to make the later floor inequality effective. For a fair
block of $d$ bits put $J=J_d$, $P=2^d U_d$. For a dyadic rational take trits
by reducing modulo $3^l$ with two inverted. Denote the low $l$ trits by
$[U]_l$, the trit numbered $h$ from one by $u_h$, and set

$$
I(d,a)=\mathbb E\big|\mathbb E(\omega^{u_{J+a}}\mid J,[U]_{J+a-1})\big|^2,\qquad
\omega=e^{2\pi i/3},\ a\ge1 .
$$

For a probability triple $p$, its squared character is
$(3/2)\sum(p_i-1/3)^2\le3(\theta-H(p))$, where $H=-\sum p_i\log p_i$. This
follows by Taylor's inequality for $v\ln v$ whose second derivative is at
least one on $(0,1]$, with continuity at zero.

Take $l=\lceil d/\theta\rceil$. The count, low $l$ trits and
$\lfloor P/3^l\rfloor$ recover $P$, hence the word by (1) modulo $2^d$. The
latter quotient has mean at most $d/4$, since appending a fair bit sends $U$
to $(3^b U+b)/2$ and increases its mean by $1/4$. A nonnegative integer of
mean $m_1$ has entropy at most $\log(e(1+m_1))$ by comparison with a
geometric distribution of that mean. Indeed $\ln x\le x-1$ applied to the
probability ratio proves nonnegative relative entropy, and
$m_1\ln(1+1/m_1)\le1$, with the zero case immediate. Factoring joint
probabilities gives the entropy chain rule, with conditioning decreasing
entropy by the same relative entropy inequality. Consequently the sum of
conditional trit deficits through $l$ given count and earlier digits is at
most

$$
2+\log(d+1)+\log(3(1+d/4)).
$$

For $d=64v,\ l\ge40v$, except with probability at most $1/v$ by variance
$16v$, $J\le36v$. Then all positions $J+1,\ldots,J+2v+1$ lie in the range
counted. Sum first at fixed count, allowing $2v+1$ on the exception, to
obtain

$$
\sum_{a=1}^{2v+1}I(64v,a)\le 128\log(2v).
$$

Split a block of length $d\ge66v$ into lengths $v,i,64v,d-65v-i$, averaging
uniformly over $0\le i\le v$. For each part with count $j$, preceding count
$p$ and following length $l'$, the offset contributes
$3^{J-p-j}2^{-l'}U_{\rm part}$. Reveal all counts and the first $p+j$ trits
of each part. This reveals the low $J$ trits of the total. The next trit is a
known carry plus a sum of the next component trits multiplied by units modulo
three. Given counts the revelations are separate, so the refined squared
conditional character factors. Forgetting information can only decrease its
mean by convexity. Keep only the first and third factors. The second count
$h$ averaged over $i$ has each atom at most $2/(v+1)$ by
$\sum_{i\ge h}2^{-i}\binom ih=2$ (differentiate the geometric series). Given
the first part, the third factor therefore averages at most $256\log(2v)/v$,
as the indices are $1+j_{\rm first}+h$. This proves

$$
I(d,1)\le 256\log(2v)v^{-1} I(v,1).
$$

For $d\ge2^{112}$ repeat twelve times taking $v=\lfloor d/66\rfloor$ at each
stage. The $i$-th new length is at least $d2^{-7i}$, since the entering
length is always above 256. At $d=2^{112}$ the product bound is at most
$2^{\sum_{i=1}^{12}(16+7i-112)}=2^{-606}$. For general $d$, use
$256\log(2d)\le 2^{16}(d/2^{112})^{1/2}$ by differentiation. Thus

$$
I(d,1)^{1/2}\le 2^{-303}(2^{112}/d)^3 .                       \tag{14}
$$

Indeed each of the twelve factors costs at most
$2^{16+7i-112}(2^{112}/d)^{1/2}$ with the original $d$.

On any block of $2^d$ integers starting at $a$, predict $T^d x$ by the unique
integer congruent to $U_d\bmod3^J$ in $a/R_d+[0,3^J)$. The prediction fails
only in the rightmost $(5/6)^d$ fraction or if $U_d/3^J>(5/6)^d$. By (1) the
expectation of $U_d/3^J$ is
$\frac16\sum_{i<d}2^{i-d}(2/3)^i=\frac12((2/3)^d-2^{-d})$. Thus the total
failure fraction is at most $3(5/6)^d$, including rounding. Given the
prediction and the lower trits, $(2^d T^d x-P)/3^J$ with the predicted
endpoint substituted has residue modulo three an affine permutation of the
next trit. Since $3\,1_{x=c\bmod3}-1$ is the sum of two conjugate characters,
for every event determined by $(T^d x,J_d)$ the absolute discrepancy sum of
this expression on an interval of length $L$ is at most

$$
L\big(2\sqrt{I(d,1)}+12(5/6)^d\big)+2^{d+1}.                 \tag{15}
$$

Indeed the predicted event depends only on the count and the known low trits.
For each of the two conjugate characters its predicted contribution on a full
block is at most $\sqrt{I(d,1)}$ in normalized modulus by Cauchy-Schwarz. On
a failed prediction swapping back to the true indicator and residue costs at
most four. Each point of the incomplete block costs at most two.

### 6.2. The record array and its signed sources

Let $L_y(t,j)$ be the number of integer starts giving a record to $y$ with
$J_t=j$, divided by $R=2^{t-\theta j}$. For fixed $y$ one may impose a
condition on a fixed number of final bits, setting shorter rows to zero.
Unless noted, the explicit constants below are for unrestricted records. For
a nonempty cell $R\ge 2^{\beta t}$, and the starts lie in $R[y-C_0,y]$. Thus
$L_y(t,j)\le2^{15}$.

For $t\ge T_0$, the normalized absolute discrepancy modulo three in a cell is
at most

$$
2^{-280}(T_0/t)^3.                       \tag{16}
$$

Here discrepancy means the absolute sum of $3\,1_{x=c\bmod3}-1$ on that cell
divided by $R$, for any class $c$. Empty cells cost zero. Take
$d=\lfloor t/2^{16}\rfloor$. In the containing interval keep only comparisons
$D_t>D_i$ for $d\le i<t$, together with endpoint and count. The relaxed event
is determined by $(T^d x,J_d)$. A false inclusion requires
$D_i\ge D_t>D_{2d}$ for some $i<d$. Counting on full parity blocks of
$2^{2d}$ by (13) costs a fraction at most $d2^{-d/20}$, with one incomplete
block. Hence by (15) and $R\ge2^{4d}$ the discrepancy is at most

$$
2^{15}\big(2\sqrt{I(d,1)}+12(5/6)^d+2d2^{-d/20}\big)+4\cdot2^{-d}.
$$

Use $d\ge2^{112},\ 2^{112}/d\le2T_0/t$ and (14). For example
$12(5/6)^d+2d2^{-d/20}+4\cdot2^{-d}\le 2^{-303}(2^{112}/d)^3$ since
$d/20>400+5\log d$ throughout. This gives (16), also for fixed final
conditions once $t-d$ is long enough.

The normalized reverse recursion prepends an even letter of weight $1/2$, or
an odd one of weight $3/2$ on suffix starts congruent to 2 modulo three.
Indeed the two predecessors of $z$ are $2z$ and, if integral, $(2z-1)/3$.
Removing the first letter deletes just the comparison to date zero. Thus
beyond row $T_0$ the next row is fair convolution of the preceding row plus
an error bounded per cell by half (16) at the preceding date, killed where
$W_t\le\beta t$. The total absolute errors after $T_0$ are below $2^{-20}$
since
$\sum_{t\ge T_0}(t+2)t^{-3}<4/T_0$.
The same estimate for errors after $H\ge T_0$ is $2^{-20}T_0/H$.

Ignoring killing gives an envelope from the row at $T_0$ and absolute errors
propagated by the fair array. Those initial and injected masses total at most
$2^{145}$. Including earlier rows separately, we have the uniform strip bound

$$
\sup_a\sum_{a\le t-\theta j<a+1} L_y(t,j)<2^{154}.             \tag{17}
$$

Indeed the early contribution is at most $2^{15}T_0$ since $\theta>1$, and
the envelope costs $256\cdot2^{145}$. In particular for $y>2C_0$ the number
of records to $y$ with $1\le x\le X$, counting multiplicity, is at most
$2^{157}X/y$. Use $R\le X/(y-C_0)$, split into descending unit strips and sum
a geometric series.

Define the signed array $D_y(t,j)=L_y(t,j)-(L_y(t-1,j)+L_y(t-1,j-1))/2$ with
zero outside the triangle. Then

$$
L_y=P*D_y,\qquad \sum_{t,j}|D_y(t,j)|<\infty,\qquad
h_y=\sum D_y=\lim_{t\to\infty}\sum_j L_y(t,j)\ge0 .           \tag{18}
$$

Here convolution includes both coordinates. For summability it remains to
bound fair mass killed at $W_t\le\beta t$. Sources in the envelope at dates
$s\le t/2$ have $W_s\ge\beta s$ if restricted to surviving cells, which we
may do for the injected errors. Their descendants then require fair
displacement at most $\beta(t-s)$, with probability at most $2^{-(t-s)/20}$.
For a source at $s>t/2$ the same argument applies with its actual remaining
length, summable over all later dates. This proves the assertion by summing
over sources. More explicitly the tail of $\sum |D_y|$ at $t>H\ge2T_0$ is at
most

$$
2^{145}\cdot 128\,2^{-H/40}+2^8\,2^{-20}T_0/H .              \tag{19}
$$

For early sources sum the geometric tail after $H/2$, for later ones use the
error tail after $H/2$ including their initial error. The convolution and
limit follow by telescoping and the unit row mass of $P$. With any fixed
suffix test the same proof starts at a sufficiently late finite row, since
removal of a first letter then preserves the test. This yields (18) for that
test too.

## 7. The Gaussian clock and escape mass

### 7.1. A cutoff with a date mark

Write $\Phi$ for the standard normal distribution function, including
$\Phi(+\infty)=1$. For any fixed $c\in\mathbb R\cup\{+\infty\}$,

$$
\lim_{H\to\infty}
\sum_{\substack{W=t-\theta j\le H\\t\le H/\gamma+c\sigma\sqrt H}}
2^{W-H}P_t(j)=\frac{\Phi(c)}{\gamma\ln2}.                     \tag{20}
$$

The same limit for $L_y$ has the extra factor $h_y$, also for each suffix
test, using its own $h_y$.

Here are details of the joint limit. First use a test $\phi(H-W)$ with
compact support, piecewise continuous with finitely many jumps. In its
support $t=H+\theta j+O(1)$. Set $s=(j-H/(2\gamma))/\sqrt H$. On bounded $s$
intervals, uniformly,

$$
P_t(j)=H^{-1/2}\left(\sqrt{2\gamma/\pi}\exp(-2\gamma^3s^2)+o(1)\right),
\qquad (t-H/\gamma)/\sqrt H=\theta s+o(1).
$$

For the local estimate the central atom at $t=2l$ is
$\pi^{-1}\int_{-\pi/2}^{\pi/2}\cos^{2l}v\,dv$ by expansion. Rescale by
$\sqrt l$ and use $\cos v\le e^{-v^2/2}$ by differentiating $\ln\cos v$. The
limit gives $1/\sqrt{\pi l}$ asymptotically, using the Gaussian integral
obtained by squaring and polar coordinates. The odd central value follows by
the adjacent factorial ratio. Moving $k=O(\sqrt t)$ places from the center,
summing logs of the ratios $(t-j)/(j+1)$ gives
$-2k^2/t+O((k+1)/t+(k+1)^3/t^2)$ by $\ln(1+v)=v+O(v^2)$. The same ratios
bounded by $1-u\le e^{-u}$ give $C(1+t)^{-1/2}\exp(-c_0(j-t/2)^2/(1+t))$
everywhere by summing distances and reflecting. Substitution proves the
estimate and uniform tail control as the bounded $s$-range grows, with
Gaussian tails for $j=O(H)$ and exponential ones beyond a large multiple of
$H$.

For each nearby $j$ the sum in $t$ of the test is its periodization at
$H+\theta j$, except for the time cutoff. The latter restricts
$s\le c/(2\gamma^{3/2})$ up to a vanishing boundary strip. The periodization
averages to $\int\phi$ on any growing consecutive block of $j$, uniformly in
the initial phase. Indeed $\theta$ is irrational by prime factorization, so
geometric summation handles nonconstant integer characters. The kernels in
Section 5 then handle continuous functions, and continuous upper and lower
approximations handle the jumps. Partition a bounded $s$-range into small
fixed intervals and use continuity of the Gaussian factor, then let their
widths tend to zero. Its integral to the indicated cutoff is
$\Phi(c)/\gamma$. Finally use $\phi(v)=2^{-v}1_{v\ge0}$ by truncation and the
fair strip bound. This proves (20). For a fixed translated source in (18) the
shift of $H$ and the date are bounded, so continuity in $c$ gives the same
limit. The uniform geometric strip bound for the fair array dominates each
translated sum. Absolute summability proves the second assertion.

For fixed $y>2C_0$, count the records with $1\le x\le X$ and

$$
t\le (\log X)/\gamma+c\sigma\sqrt{\log X}.
$$

Dividing by $X$, this tends to $\Phi(c)$ times a mass $p_y$ satisfying

$$
\frac{h_y}{y\gamma\ln2}\le p_y\le
\frac{h_y}{(y-C_0)\gamma\ln2}.                               \tag{21}
$$

This applies to fixed suffix tests too. Indeed the two bounds follow from
(20) with $H=\log(X/y)$ or $\log(X/(y-C_0))$, since $x=2^W(y-U_t)$. For
existence, partition by the last $l$ bits refining any test, omitting
finitely many shorter rows. In each part bound $U_t$ between the suffix
offset and that plus $C_0 2^{-\beta l}$, capped at $C_0$. The resulting
limiting bounds differ by at most
$h_y C_0 2^{-\beta l}/((y-C_0)^2\gamma\ln2)$ because the refined $h_y$'s sum
to the original one. This proves the claim including the factorization.

### 7.2. A partition of starts

Put $A=2^{24}$. For $x>A$ stop comparisons at first entrance into $[1,A]$,
possibly never. Let $t_x$ be the date maximizing $D_t$ through that entrance
inclusive, and $y_x=T^{t_x}x$. There are no ties by irrationality and
$1-\beta>0$. A maximum exists even without entrance because while above the
floor

$$
W_s\le\log x+s/(3A\ln2),\qquad 1/(3A\ln2)<\beta/2,          \tag{22}
$$

by multiplying the shortcut slopes with the odd corrections and using final
height at least one. The record ends at $y_x>A/2$. Conversely at fixed
$y>A/2$ count records to $y$ with $x>A$ even at date zero and with all
earlier sites above $A$, and retain them exactly when the future from $y$
until entrance has no positive $D_s$ for $s>0$ (empty requirement for
$y\le A$). For earlier sites it suffices to impose a fixed suffix condition,
because $l$ dates before the end the height is at least
$2^{\beta l}(y-C_0)>A$ for all large $l$. The future condition is even
decidable by (22) after $2\log y/\beta+1$ steps. The final bits and endpoint
determine those finitely many preimages. Count shorter rows separately, since
they contain only finitely many starts for fixed $y$. These tests select
exactly the partition.

For $Y=2^j$ large enough, $Y/2^l>A$ for $l=j-25$. Thus if $y_x\in[Y,2Y)$,
$D_l(y_x)\le0$. By parity coding and (13) there are at most $Y2^{-l/20}$
possible sites in this octave. Each receives at most $2^{157}X/Y$ records by
(17). This is summable over octaves after division by $X$. Consequently the
$y_x$ are uniformly tight, that is, the portion above a fixed large bound can
be made uniformly small. Equations (20) and (21) and the partition now give a
probability $\pi$ on these sites, and for **every** set $B$ of sites,

$$
\lim_{X\to\infty}X^{-1}\#\{A<x\le X:\ y_x\in B,\quad
t_x\le (\log X)/\gamma+c\sigma\sqrt{\log X}\}
=\pi(B)\Phi(c).                              \tag{23}
$$

The same result holds replacing $\log X$ by $\log x$, since
$x\ge X2^{-(\log X)^{1/4}}$ outside a vanishing fraction. Bounded date shifts
and $o(\sqrt{\log X})$ changes also leave the limit invariant by squeezing.
Even starts $2x$ with $x>A$ have the same target and date shifted by one,
since $D_1>0$. Subtraction therefore gives the relative odd version. For the
version with $\log x$, partial summation gives the logarithmic versions too.
Explicitly a counting error $o(X)$ contributes $o(\ln X)$ by integrating it
against $dX/X^2$ and adding its endpoint divided by $X$.

Every set invariant in both directions has natural and logarithmic density
equal to its $\pi$-mass, including the escape set with density $\rho$. We
next check that a single escaping component cannot have zero mass.

**Positivity of escaping components.**

For unrestricted records the finite row mass at date $t$ is periodic in
$y\bmod3^t$. By (1) a word with count $j$ permits one terminal class modulo
$3^j$, since canonicity of the start modulo $2^t$ then gives the required
word. Its mean normalized weight over $y$ is $2^{-t}$. Except for the
all-even word the terminal is a unit modulo three by the last odd step. The
mean row mass including the unit indicator is thus at least the probability
of strictly positive reversed partial sums of $D$ minus $2^{-t}$.

This survival probability is at least $2^{-33}$. Force 32 initial even bits
in reverse, leaving reserve $32(1-\beta)>31$. Put $Z=1-\beta-\theta b$ for a
fair bit. Then $\mathbb E e^{-Z/4}<1$. Indeed $\cosh v\le e^{v^2/2}$ by
comparing series, and $-(\gamma-\beta)/4+\theta^2/128<0$ by $\theta<8/5$.
Starting at reserve $u$, the exponential of minus one quarter the current
position, frozen on first reaching a nonpositive value, has expectation at
most $e^{-u/4}$ at every finite time by conditioning one step at a time.
Hence the chance of ever reaching that boundary is at most $e^{-u/4}<1/2$.
Dates shorter than 32 admit the all-even lower bound.

Take $H_0=2^{160}$. By (19) the tail there is below $2^{-36}$. Thus in some
unit class modulo $3^{H_0}$ the finite row mass at date $H_0$ is at
least $2^{-33}-2^{-H_0}$. The uniform tail then gives $h_y\ge2^{-35}$
throughout the class. For every positive
unit $z$, arbitrarily large $y=2^g z$ lie in this class. The order of two
modulo $3^a$ is $2\cdot3^{a-1}$, as cubing increases $v_3(4^{3^i}-1)$ by one
from its initial value one, and raising to an exponent prime to three leaves
that valuation unchanged by binomial expansion. This exhausts the units. For
$g\ge32$ one has $2^\beta(y-C_0)>y$, since $2^\beta>1+2^{-15}$. Every earlier
site on a record to $y$ is therefore strictly higher by (12) on suffixes. The
records count distinct starts. They all reach $z$, so (21) gives positive
lower density of its basin of visitors. Each nonempty invariant set contains
a unit by stripping initial halvings and taking an odd shortcut. In
particular

$$
\rho=0\quad\Longleftrightarrow\quad\text{no positive orbit escapes}.
$$

## 8. Short fading tests

Use the unrestricted $c_i=w_i b_i$ from Section 5, taking the same definition
also for even starts. Fix an open nonempty arc $I$. For integer anchor $a$
and positive integer scale $h$ put

$$
H_{a,h}(z)=\sum_{i\ge0}\psi((i-a)/h)c_i z^i,\qquad
Z_{a,h}=\min(1,U_I J_I(H_{a,h})),
$$

where $\psi$ vanishes outside $[1,8]$, equals one on $[2,7]$, and
interpolates linearly on $[1,2]$ and $[7,8]$ with both outer endpoint values
zero. The scalar $U_I$ is fixed as follows. Choose a closed subarc
$K\subset I$ of positive length and use Section 5.1 with $U_N=K$ to obtain
once and for all $P,f$ with $\|P-f\|_A\le\eta/8,\ P(0)=1$, $f$ supported
inside $I$. Put $U_I=64\|f\|_\infty^2/\eta^2$. The notation $a,h,Z$ in this
section is local to the observation.

**Separation.** As $h\to\infty$, if $|a-t_x|\le h/4$ and $y_x$ belongs to any
fixed finite set, then uniformly there

$$
Z_{a,h}\longrightarrow 1_{\{x\ {\rm escapes}\}}.                 \tag{26}
$$

Indeed the bounded continuations from those sites have square summable loss
coefficients by eventual periodicity and strict lap loss. The start of the
taper is at least $3h/4$ dates beyond the record. Hence their full squared
norm vanishes. For the escaping continuations, on $[a+3h,a+7h)$ the last
$m_*=\max(1,\deg P)$ dates are on the plateau and the variation over them
tends uniformly to zero, since each of finitely many escapes eventually
leaves every finite set. There must be an error there. Otherwise two memory
states coincide within the first $2^{m_*}+1$ dates of that interval. The two
sites agree modulo $2^{4h-2^{m_*}}$ yet both are at most
$y_x 2^{13h/4+2^{m_*}}$, impossible for large $h$. At the error the
coefficient argument of Section 5.2 gives modulus at least $\eta/8$ for that
coefficient of $f H_{a,h}$. The tails outside the plateau only need the
global coefficient bound one. This proves (26).

**Fixed schedule.** For uniform averaging on starts through $X$, including
relative odd averaging, take $n=\log X,\ a=\lfloor n/\gamma\rfloor$ and any
integer scales with $\sqrt n=o(h),\ h=o(n)$. Then

$$
\mathbb E_X Z_{a,h}\longrightarrow\rho,\qquad
\mathbb E_X (Z_{a,h}-1_{\{x\ {\rm escapes}\}})^2\longrightarrow0.          \tag{27}
$$

Indeed (23) puts $|a-t_x|\le h/4$ outside a vanishing fraction. Restrict to a
large finite target set and apply (26), then use tightness. This gives
variance tending to $\rho(1-\rho)$. The largest date is $a+8h$, eventually
below $5\lceil\log X\rceil$ since $\theta<8/5$. To obtain the logarithmic
averages use $n=\log x$ in each reading, with $h=h(n)$ satisfying the same
growth conditions. This also works for uniform averages by (23). Values at
finitely many small starts may be set to zero. A polynomial height cut
$R\ge X^6$ suffices for large $X$ since the actual maximum date is
$(1/\gamma+o(1))\log X<5\log X$ and each step grows by at most two. A zero
limiting mean is equivalent to absence of escape by Section 7.

**At the Gaussian scale.** Fix any real $c$, take $n=\log X$ for uniform or
$n=\log x$ for either average, and use the deadline

$$
H=\lfloor n/\gamma+c\sigma\sqrt n\rfloor .
$$

Use any integer $h\to\infty,\ h=o(\sqrt n)$. For large $n$ inspect the first
date $s\le H$ with $T^s x\le n$. If none occurs output zero. Otherwise if an
entrance into $[1,A]$ has occurred the record date is known. If it has not,
continue comparisons to entrance or $s+\lceil2\log n/\beta\rceil+1$,
whichever comes first. Beyond that many steps from a site at most $n$, (22)
shows the current $D_s$ cannot be improved before entrance. If there is
insufficient time for this certification or for $t_x+8h\le H$, output zero.
Otherwise output $Z_{t_x,h}$. Call this bounded output $V_c$. All decisions
use only the observed prefix.

For a fixed finite set of targets $y_x$, the event
$t_x\le H-8h-\lceil2\log n/\beta\rceil-2$ ensures success of the observation
procedure, since then $s\le t_x$ for large $n$. Any successful certification
and reading has $t_x\le H$. The difference of these time cutoffs is
$o(\sqrt n)$. By (23), (26) and tightness,

$$
\mathbb E_X V_c\longrightarrow\rho\Phi(c),\qquad
\mathbb E_X V_c^2\longrightarrow\rho\Phi(c).                  \tag{28}
$$

Thus division of the mean by $\Phi(c)$ recovers the full density even for
fixed $c<0$. The individual normalized readings then have limiting variance
$\rho/\Phi(c)-\rho^2$. This is an average result with an explicit selection
rule. It does not provide a classification of each unobserved start.

**Frequency sets with holes in the adaptive test.** For the all-length
hypothesis of (6), the same two limits (28) hold with the following
replacement after the certification of $t_x$. Put $k=\lceil\sqrt h\rceil$.
Starting at $t_x$, use a window zero through relative date $k$, rising
linearly to one at $2k$, constant through $h-k$, falling linearly to zero at
$h$. Call the result $H'$ and read $\min(1,J_E(H'))$, retaining the same
deadline and availability rule. On bounded futures the full norm again
vanishes. On escaping futures from a fixed finite range of $y_x$, apply (7a)
with $N=h$. At relative dates between $3k$ and $h-k$ total variation over
memory is small except potentially around sites of height below $(\log h)^4$.
To see that many errors still contribute, split the whole relative segment
$[0,h-k)$ at every such small site, then choose a longest piece as in Section
5.2. Its start has bounded height or height at most $(\log h)^4$. In this
piece use successive intervals $[r,4r)$ **relative to its start** beginning
at $r=4k$. There are $\gg\log h$ such intervals, and the preceding memories
all lie on the plateau. The identical variation and repeated-state estimates
apply. The initial loss factor is included in (2), and the mask leakage is at
most one since $\|H'\|_\infty\le h$. Thus the capped reading saturates. Here
the fine union has excess at most $h^{-2}$ and the new supremum bound is
$(\log h)^{2\delta}$. Under the weaker two-scale test the same statement uses
the hypotheses at the window lengths.

For the edited tails of Section 2 of the proof of L16203, the periodic part
is a linear combination of characters $\zeta^i,\ \zeta^3=1$ by finite Fourier
inversion. The second differences of the first taper have absolute sum $4/h$,
and of the second $4/k$, by the four slope changes. Multiplying the sum by
$(1-z\zeta)^2$ therefore shows uniform decay on closed arcs avoiding these
roots. The exponentially small coefficient errors vanish in absolute sum when
the window moves past the finite prefix. This concerns the frequency
measurement on such tails. The native law and clock argument are unavailable
for those edits.

## 9. Earlier observation

### 9.1. Arithmetic of the time coordinate

We show that the distance of $h\theta$ to the nearest integer is
$\gg h^{-62}$ for positive integers $h$.

Write $\mathcal L(n)=\operatorname{lcm}(1,\ldots,n)$. Then
$\mathcal L(n)\le4^n$. Indeed $\mathcal L(n)$ divides
$\mathcal L(\lceil n/2\rceil)\binom n{\lfloor n/2\rfloor}$. Each prime power
above $\lceil n/2\rceil$ through $n$ contributes at least one factor of its
prime to the binomial by counting multiples in factorials, and there is at
most one such power per prime. For even $n$ bound the binomial by $2^n$, for
odd $n$ by $2^{n-1}$ using the two equal middle terms. Induct from 1.

For integers $1\le h\le a\le2h$, write $\Lambda=a\ln2-h\ln3\ne0$. Use

$$
f(t)=\frac{(t-2)^{30}(t-3)^{47}(t-4)^{32}(5t-12)^{12}(11t-24)^2}{t^{61}} .
$$

It is the product of $t-7+12/t$, $t^2-7t+16-12/t$, $5-12/t$, $11-24/t$ to
respective powers $32,15,12,2$ by expansion. For odd $m\ge1$ choose $g=f^m$
or $tf^m$. Both belong to $\mathbb Z[t,12/t]$ and hence are integral
combinations of $1,t^j,(12/t)^j$ with $1\le j\le62m+1$. For constant
coefficient $c_g$ put

$$
I_g=(a-2h)\int_2^3 g(t)\frac{dt}{t}+(a-h)\int_3^4 g(t)\frac{dt}{t}.
$$

The number $\mathcal L(62m+1)(I_g-c_g\Lambda)$ is integral. The constant
integrates to the stated logarithms and the other integrals are differences
of integer powers divided by $j$ because $2,3,4$ divide 12.

The sign of $g$ in the two interval interiors away from its isolated zeros is
that of $t-3$. Thus $I_g>0$. The degree-$123m$ numerator of $f^m$ has
strictly alternating coefficients with positive leading coefficient, by its
linear factors. Its coefficients at $61m,61m-1$ are respectively positive and
negative. Choose $g$ with $-c_g\Lambda>0$. The integer is then at least one.

Put $D=144\cdot10^{37}$, $u=14/5$, and let $C$ be the expression for $f(u)$
with all numerator subtractions changed to additions. Evaluating the absolute
coefficient polynomial gives $|c_g|\le u C^m$. The verifier proves
$|f(t)|<1/D$ on $[2,4]$ by 20,000 cells $[j/b,(j+1)/b]$, $b=10000$. For each
linear factor use the larger absolute endpoint value and for the denominator
use the left endpoint, clearing powers of $b$. Hence $I_g<2hD^{-m}$ by
$t\le4$, $\ln(3/2)<1/2$ and the sum $h$ of the absolute coefficients. The log
bound follows by integrating $1/t$.

In this paragraph only, set $\rho=4^{62}/D<1$. The verifier checks
$4^{62} C\rho^{62}<1$. Take the least positive odd $m$ with $8h\rho^m\le1/2$.
Then $\mathcal L(62m+1)I_g<1/2$ and $\rho^{-m}\le16h\rho^{-2}$ by minimality,
including $m=1$. Thus

$$
|\Lambda|\ge(8u)^{-1}(4^{62}C)^{-m}
\ge(8u)^{-1}\rho^{62m}\gg h^{-62}.
$$

Take $a$ nearest to $h\theta$ and divide by $\ln2$ to conclude.

### 9.2. A relative Gaussian estimate

For $n=\log X$ and $|c|\le(\ln n)/10$, the left side of (23) before taking
the limit equals

$$
\Phi(c)\big(\pi(B)+O(n^{-1/150})\big)                 \tag{29}
$$

uniformly over $B$. The absolute error is scaled by $\Phi(c)$ even for a set
with zero limiting mass. The estimate also holds without a date cutoff, with
factor one. Here and below the error is asymptotic with an absolute implied
constant. No practical numerical normal-approximation threshold is claimed.

For the central atom we need the inequalities

$$
\frac{1}{\sqrt{\pi(m+1/2)}}\le4^{-m}\binom{2m}m
\le\frac{1}{\sqrt{\pi m}}\qquad(m\ge1).
$$

Let $I_k$ be the integral of $\sin^k v$ on $[0,\pi/2]$.
By integration by parts
$I_k=(k-1)I_{k-2}/k$ for $k\ge2$, so with $C=4^{-m}\binom{2m}m$
the inequality $I_{2m+1}\le I_{2m}\le I_{2m-1}$ reads
$1/((2m+1)C)\le\pi C/2\le1/(2mC)$.

**Renewal estimate.** For the fair sum in (20) the corresponding estimate has
main factor $1/(\gamma\ln2)$ in place of $\pi(B)$ and relative error
$O(n^{-1/130})$. We allow $H=n+O(n^{.45})$, and the deadline
$n/\gamma+c\sigma\sqrt n+O(n^{.45})$. To see the necessary precision, for
$a\ge0$ the integral over $[a,a+1/(1+a)]$ gives
$\Phi(-a)\gg e^{-a^2/2}/(1+a)$. Thus shifts $O(n^{-.05})$ in standardized
time change the Gaussian mass by relative $O(n^{-.05}(1+\ln n))$ by the
density formula.

Discard $H-W>(\ln n)^3$ by the strip bound. Use $s=(j-H/(2\gamma))/\sqrt H$
as in Section 7.1 and first restrict to $|s|\le(\ln n)^2$. The discarded part
is $O(\exp(-c_1(\ln n)^4))$ for some $c_1>0$ by the binomial bounds there,
since $t=H+\theta j+O((\ln n)^3)$ and the error in the centered count is only
$O((\ln n)^3)$. For $j$ larger than a sufficiently large constant times $H$
the bound is exponential in $j$. These errors, including the strip tail, are
smaller than $\Phi(c)n^{-10}$ eventually. Uniformly in the retained range use
the local formula with multiplicative error $O(n^{-1/2}(1+\ln n)^{10})$.
Indeed the central atom has relative error $O(1/t)$ by the preceding
elementary integral bounds and the adjacent factorial ratio for odd dates,
and the factorial ratio error in Section 7.1 is $O((1+\ln n)^6/\sqrt n)$.
Replacing $t$ in the Gaussian exponent using the strip relation changes it by
at most $O((1+\ln n)^{10}/\sqrt n)$ by expanding the square. The deadline on
the remaining strip is squeezed between two cutoffs on $s$ differing from
$c/(2\gamma^{3/2})$ by $O(n^{-.05})$. With no deadline the entire retained
range is used.

Sum in $t$ for each such cutoff. The factor multiplying the local Gaussian is
now $2^{1-\{H+\theta j\}}$, with integral $1/\ln2$, up to the discarded
geometric tail. Here $\{v\}=v-\lfloor v\rfloor$. For
$Q=\lfloor n^{.49}\rfloor$, two of the $Q+1$ fractional parts of $j\theta$,
$0\le j\le Q$, lie in a common cell of length $1/Q$. Reduce the resulting
approximation to $a/q$, so $q\le Q$ and $|q\theta-a|\le1/Q$. Section 9.1
gives $q\gg Q^{1/62}$. On any $q$ consecutive indices the phases differ from
a translated full $q$-grid by at most $1/Q$. The function is Lipschitz
between jumps, with at most a bounded number of points crossing the jump.
Thus the average error on a block is $O(1/q)$. On each full block the
Gaussian weight varies by a relative $O(n^{-.01}(1+\ln n)^2)$ using its
logarithmic derivative. The two partial blocks cost $O(n^{-.01}(1+\ln n))$
relative to the integral up to the cutoff, by the lower tail bound and the
maximum of the Gaussian on the truncated range. The ordinary integral
comparison uses the same variation bound. Since $.49/62>1/130$, this proves
the renewal estimate, including the normalization computed in (20).

**Records.** The proof of (14) also gives

$$
\sqrt{I(d,1)}\le\exp\left[-\left(\frac1{4\ln66}-o(1)\right)(\ln d)^2\right].
$$

Iterate down to length $(\ln d)^3$, using $\lfloor d/66^i\rfloor$ at stage
$i$. In the log of the product subtract $\sum_i(\ln d-i\ln66)$ up to
$i=(\ln d-O(\ln\ln d))/\ln66$, with $O(\ln d\ln\ln d)$ total error from the
floors, constants and logs, then take the square root. It follows from (15)
and the proof of (16) that for all large $t$ the normalized discrepancy in a
cell is at most $\exp(-.057(\ln t)^2)$. This is uniform in **any** suffix
test of length at most $t/2$, because the relaxed event still uses only
$(T^d x,J_d)$ there.

Let $H_*=\lfloor n^{.45}\rfloor$ and refine a fixed label by the last
$l=\lceil 4\log n/\beta\rceil$ bits. Include the no-earlier-entrance test,
determined by a fixed suffix uniformly for $y>A/2$ by (12). For each
individual refinement the signed-source tail past $H_*$ is at most
$\exp(-.010(\ln n)^2)$ eventually. Indeed the unrestricted mass of each row
is bounded by an absolute constant by (18), and dominates every refinement.
Begin fair propagation at $\lfloor H_*/2\rfloor$ with that bounded mass.
Killing after $H_*$ from this row costs $O(2^{-H_*/41})$ by (13). Subsequent
discrepancy sources including their possible killed descendants cost at most
a constant times
$\sum_{t\ge H_*/2-1}(t+2)\exp(-.057(\ln t)^2)$ by the geometric survival
estimate used in (19). Grouping dyadically gives the assertion since
$.057(.45)^2>.010$. The number $2^l$ is polynomial in $n$, so summing these
errors still costs at most $\exp(-.009(\ln n)^2)$ for large $n$.

Restrict to $y\le\exp(.2(\ln n)^2)$. Larger labels in the finite count and
limit have combined mass $O(\exp(-.010(\ln n)^2))$ by Section 7.2. In the
retained range no record of length at most $H_*$ covers an input above
$2^{H_*}y$, hence these rows cost exponentially little even after counting
multiplicities. For later rows use the nonnegative row at $H_*$ propagated by
the fair law, plus the signed tail just bounded. The total weights of the
nonnegative row over all refinements are bounded uniformly for each $y$. In
each refined class the two approximations to $y-U_t$ from (12) differ by
$O(n^{-4})$, and both are at least $y/2$. For either approximation $a$ and a
translated source of coordinates $(v,j)$, use (20) with $H=n-\log a-W_v$
where $W_v=v-\theta j$, and subtract $v$ from the deadline. The prefactor is
$1/a$. For row $H_*$ these shifts are $O(n^{.45})$. The fair sum from an
arbitrary later source is bounded absolutely by a constant via the strip
bound. The initial row of the fair propagation may be included at negligible
cost by the same height bound. Replacing each refined row mass by its limit
costs at most the signed tail again.

Consequently the error relative to $\Phi(c)$ for a retained label is
$O(n^{-1/130}/y)$, apart from the exponentially small short rows. Indeed
$\Phi(c)\gg\exp(-.005(\ln n)^2)/(1+\ln n)$, and (21) with the refined offsets
brackets the limiting label mass by the very same main terms with width
$O(n^{-4}/y^2)$. Summing the harmonic factor costs $O((1+\ln n)^2)$, proving
(29). The estimate is unchanged for an additional $O(n^{.45})$ shift of the
deadline, since the renewal comparison already allows this shift. Relative
odd averages follow by subtraction as in (23), since the change of date is
bounded. This proof does not need an effective last-visit rate for any
escape.

**Earlier uniform reading.** In (28) take $c=-(\ln n)/10$,
$h=\lfloor n^{1/4}\rfloor$. For any fixed finite label set the two success
bounds in Section 8 have a difference $o(\Phi(c))$ by (29) and the Gaussian
shift estimate. Divide the contribution from its complement by $\Phi(c)$ and
use (29) again to bound the upper limit by the complementary $\pi$-mass. Thus
both moments in (28), each divided by $\Phi(c)$, tend to $\rho$. This
includes the new windows in Section 5. The normalized first moment recovers
the density, with no bounded variance assertion for the normalized readings.
For any fixed $a<1/\gamma$ the proportion reaching the record by $an$ tends
to zero by (23), by comparison with every fixed negative standardized cutoff.
Consequently a bounded output required to vanish without certification by
that time cannot recover positive $\rho$ on the uniform ensemble.

### 9.3. Changing the sampling while keeping native trajectories

Let $L\ge6$ be a fixed integer and $j=\lfloor(n-\sqrt n)/L\rfloor$, $k=Lj$.
Choose length-$k$ parity words with exactly one odd departure in each block
of $L$ positions counted **from the right**, at any of the first six
positions in that block. Average uniformly over the starts $1\le x\le X$ with
these words. All $6^j$ words are equiprobable up to total variation
$O(2^k/X)$ by (1). There are $(1+o(1))X2^{-k}6^j$ such starts.

For a uniform such word, with reverse positions $b_i$, the terminal residue
modulo $3^j$ is

$$
U_k=\sum_{i=1}^j 3^{i-1}2^{-b_i}\pmod {3^j}.
$$

It is uniform among units. To see this fix all the parities of the $b_i$. The
first trit is fixed by $b_1$. At trit $i+1$ the choices of $b_i$ with
prescribed parity cover the three lifts of its unit digit modulo nine,
without changing any lower digit. This alone is a triangular construction
when the choices are made in increasing order of $i$ through $j-1$, since
$b_{i+1}$ contributes only its fixed parity there. Removing the conditioning
makes the first trit uniform on the two units.

Set $Y=X3^j/2^k$. At each word the actual terminal values run at spacing
$3^j$ over $(U_k,Y+U_k]$ in the given class. Here $U_k$ in real coordinates
is at most $(3/2)^j$ by $b_i\ge i$. Replacing the interval by $(0,Y]$ costs
at most two points per class for that word. Since $Y/3^j\ge 2^{\sqrt n}$, the
terminal law is within $O(2^{-\sqrt n})$ in total variation of uniform on all
positive integers through $Y$ coprime to three, including even ones. No
inverse edge is being edited.

Any invariant set has the same density on units by (15) with
$d=\lfloor(\log Y)/2\rfloor$, since membership is determined by $T^d$ and the
error divided by $Y$ vanishes. Use the fixed schedule (27) starting at date
$k$ with losses restarted there and parameter $\log Y$, for example with
$h=\lceil(\log Y)^{2/3}\rceil$. The vanishing mean square error passes to
units by positivity and their positive fraction, then to our selected starts
by total variation and invariance of escape. The capped mean tends to $\rho$.
The largest date is

$$
k+\gamma^{-1}\log Y+o(\log Y)
=\left(1+\frac{\theta}{L\gamma}+o(1)\right)n .
$$

For $L=6$ this is less than $2.274n$ eventually. The same proof allows
$L=L(n)\to\infty$ with $L=o(n)$, giving $(1+o(1))n$ on a set of size
$X^{o(1)}$. Both the averaging change and the loss reset are explicit.
Uniformity in the original starts is essential to the obstruction in Section
9.2.

The frequency argument leaves the case of arbitrary measurable sets of
positive measure open. The observation limits do not force the escape
density to vanish.
