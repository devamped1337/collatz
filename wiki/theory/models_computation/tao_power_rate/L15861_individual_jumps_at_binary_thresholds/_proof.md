---
name: theory/models_computation/tao_power_rate/L15861_individual_jumps_at_binary_thresholds/_proof
desc: |
  Count both endpoints at one reduced phase. Split the
  inverse branches and truncate after grouping by an
  observed site and count. For a fixed source, repeated
  visits on a cycle have a uniform binomial bound.
tags: []
sources: []
created: 2026-12-27T02:29:53Z
updated: 2026-12-27T02:29:53Z
---

# theory/models_computation/tao_power_rate/L15861_individual_jumps_at_binary_thresholds/_proof

***

Use the notation of
[[theory/models_computation/tao_power_rate/L15861_individual_jumps_at_binary_thresholds/_index|L15861]].
We use the residue comparison of L13897 and the reciprocal
bound of L14150. Dates and counts are integers.

## 1. Crossings and atoms

The heights start at $x$ and increase weakly. At an even
site the height stays fixed. At an odd site $y=T^nx$ with
$j=J_n(x)$ the crossing interval is
$2^n3^{-j}[y,y+1/3)$. In particular
$$
 x\le Z_n(x)\le x+(2^n-1)/3,\qquad
               0\le W_n(x;s)\le 1/Z_n(x).
$$
The second bound holds since even the largest height
ratio is at most $4/3$.

For $l\ge0$ and $l\ge n-2$ we have
$$
 \sup_s\sum_{2^l\le x<2^{l+1}} W_n(x;s)
                       \ll(n+1)2^{-l}3^{n/2}.                   \tag{5}
$$
Indeed all heights through date $n+1$ lie between $2^l$
and $5\cdot2^l$, so only boundedly many boundaries occur
at any phase. Each boundary and count allow at most one
odd $y$. It has at most $2\cdot3^{\lfloor n/2\rfloor}$
ancestors at depth $n$. There are at most three choices
in two inverse steps, since a site with two predecessors
is two modulo three and its even predecessor is one
modulo three. Summing over counts proves (5). The tails
converge uniformly at each fixed date, so right continuity,
left limits, and Riemann integrability pass from finite sums.

Each start contributes a jump of $1/Z_n(x)$ at phase
$\log Z_n(x)$ and one of $-1/Z_{n+1}(x)$ at $\log Z_{n+1}(x)$.
They cancel at even steps. Each endpoint determines a
reduced pair because the first odd step produces a unit
modulo three and this property persists. Equal phases
force $y3^{-j}/(y'3^{-j'})$ to be a power of two, hence
one by oddness. Reduction then gives $j=j'$ and $y=y'$.
At fixed time and pair the sum over targets $2^dy$ with
$d\ge0$ converges absolutely by the ancestor bound and
the factor $2^{-d}$. Thus uniform convergence justifies
(1), including at phase zero. Without reduction the
pair $(j,y)=(1,3)$ would give a zero difference at date
zero, while $(0,1)$ gives the actual jump one.

## 2. Cost of one source

Let $b_i(k)=2^{-i}\binom ik$, zero unless $0\le k\le i$.
For every $z\ge1$, $n\ge0$, integer $j$, and odd $y\ge1$,
$$
 \sum_{0\le r<n} b_{n-1-r}(j-1-J_r(z))
                   \frac{[Y_r(z)=y]}{Z_r(z)}\ll\frac1z.        \tag{6}
$$
Partition the dates with $Y_r(z)=y$ into runs ending at
each visit to $y$. Each run consists of halvings through
that visit, including the date of the visit itself. Clip
each run to $0\le r<n$. On it $J_r$ is constant, and for
fixed $k$ we have $\sum_{i\ge0}b_i(k)\le2$ by the binomial
series. This bounds the first run by $2/z$.

Further visits require $y$ periodic. On the cycle through
one, each lap multiplies $Z$ by $4/3$. The bound per run
therefore sums geometrically, even though consecutive runs
have the same odd part. On any other cycle let $P$ be the
least period and $k_0$ its odd count. Every odd site is at
least three. Multiplication around the cycle gives
$$
 2^P\le(10/3)^{k_0},\qquad
 1\ge\delta=2k_0/P-1\ge 2/\log(10/3)-1>0.
$$
After the first visit there is one run of length at most
$P$ per period. The periodic odd count differs from its
linear mean, measured from that visit, by at most $P$.
Thus for $i=n-1-r$ there is a constant $C_0$ independent
of $r$ with
$$
       |i-2(j-1-J_r(z))-(C_0-\delta i)|\le 2P .
$$
The strip $|C_0-\delta i|\le4P$ meets only boundedly many
runs because its length is $O(P)$. Use the bound per run
there. Elsewhere use
$b_i(k)\ll(i+1)^{-1/2}\exp(-c(i-2k)^2/(i+1))$ for some
$c>0$. This follows from the central binomial estimate
and multiplication of adjacent binomial ratios away from
the center. The resulting sum, apart from the factor
$1/z$, is bounded by a constant times
$$
 \sum_{i\ge0}(i+1)^{-1/2}
             \exp\big(-c(C_0-\delta i)^2/(4(i+1))\big).
$$
For $C_0\le1$ the tail is uniformly exponential. Otherwise
the range $C_0/(2\delta)\le i\le 2C_0/\delta$ costs $O(1)$
by a Gaussian sum of width $O(\sqrt{C_0})$. Below it the
exponential factor is $O(e^{-c'C_0})$ and above it is
$O(e^{-c'i})$ for an absolute $c'>0$. This proves (6).

## 3. The grouped tail

With $\chi(z)=3[z\equiv2\bmod3]-1$ we have
$$
 \begin{aligned}
 B_{n,j}(y)&=\frac2y b_n(j)\\
 &\quad+\frac12\sum_{0\le r<n}\sum_{z\ge1}
  \frac{\chi(z)}{Z_r(z)}[Y_r(z)=y]\,
                      b_{n-1-r}(j-1-J_r(z)).                  \tag{7}
 \end{aligned}
$$
The initial row is $(2/y)[j=0]$. The even predecessor
$2z$ contributes half the old weight at the same count.
The odd predecessor $(2z-1)/3$ exists on class two
modulo three and contributes $3/2$ times the old weight
at count increased by one. Splitting that coefficient
as $(1+\chi(z))/2$ and iterating proves (7). If the
left side uses $T^nx=y$ in place of $Y_n(x)=y$, the
same formula uses $1/y$ in place of $2/y$ and $T^rz=y$
on the right, for any positive integer $y$.

Truncation of (7) to $z<2^h$ costs $O_A((1+h)^{-A})$
for every $A>0$, uniformly in $n,j,y$ and integers $h\ge0$.
Indeed on $2^l\le z<2^{l+1}$ group by $(T^lz,J_l(z))$.
For $r\ge l$ the kernel multiplying $\chi$ is common
within each group $G$. Its sum over these dates is
$O(2^{-l})$ by (6), and
$$
             \sum_G\left|\sum_{z\in G}\chi(z)\right|
                    \ll_A 2^l(1+l)^{-A-2}                     \tag{8}
$$
by [[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897 (2)]]
at interval length $2^l$, step one, time $l$, and modulus
three, enlarging constants at small $l$.

For $r<l$ there are $O(l+1)$ possible exponents in
$T^rz=2^dy$ since $T^rz+1\le(3/2)^r(z+1)$. Bound each
weight by $2^{-l}$ and use the ancestor bound of Section 1.
The absolute cost over $r<l$ is $O((l+1)(\sqrt3/2)^l)$.
Sum both estimates in $l\ge h$. The exact endpoint version
has the same bound by majorizing its nonnegative kernel
with that for the odd part.

If there is no escape, each start is eventually periodic.
Indeed a repeat forces periodicity, and an orbit with
distinct sites leaves every bounded set. Every lap
increases the height by a fixed factor greater than one.
Thus $\sum_r1/Z_r(z)$ converges for each retained $z$.
As $\max_k b_i(k)\to0$ with $i$, dominated convergence
gives uniform decay of the truncated expression in $j,y$.
Let $h$ grow, then use (1).

## 4. A window forced by escape

If $x$ escapes then the elementary reciprocal bound of
[[theory/g2_divergence/L14150_occupation_of_distinct_orbit_segments/_index|L14150]]
gives $\sum_{r\ge0}1/T^rx\le200$. At each odd site $v$
the height increases by the factor $1+1/(3v)$, so
$x\le Q(x)\le e^{200/3}x$.

For an odd departure $r$ let $y=T^rx$ and $j=J_r(x)$.
We have $B_{r,j}(y)\ge1/Q(x)$. Choose $h$ making the tail
of (7) smaller than $1/(8Q(x))$. Any retained $z$ with
$Y_t(z)=y$ for some $t$ reaches $y$ by halvings from that
date. Thus its orbit meets that of $x$. For each retained
$z$ whose orbit meets it, fix $a_z,b_z\ge0$ with
$T^{a_z}z=T^{b_z}x$. For $r\ge b_z$ the sole visit by $z$
to $y$ has date $t_*=r+a_z-b_z$, since $z$ also escapes.
Every relevant $t$ satisfies
$$
 t\le t_*,\qquad J_t(z)=J_{t_*}(z)
                    =j+J_{a_z}(z)-J_{b_z}(x).
$$
Hence $k_z=j-1-J_t(z)$ is fixed independently of $r,t$.
At date $r+D$ the cost of this source in (7) is at most
$$
   \frac{|\chi(z)|}{2z}\sum_{i\ge D-1-a_z+b_z}b_i(k_z).
$$
This tends to zero as $D$ grows. Take a fixed $D_x\ge1$
making the sum over the finite list less than $1/(8Q(x))$.
The initial term of (7) tends to zero uniformly in $j,y$
as $r\to\infty$. Thus $B_{r+D_x,j}(y)<1/(2Q(x))$ for all
sufficiently late odd departures.

The pair $(j,y)$ is reduced. Telescoping (1) at its phase
shows that the sum of jumps from $r$ through $r+D_x-1$
is at least $1/(2Q(x))$. This proves (2). Moreover
$$
     1\le T^M x=3^{J_M(x)}2^{-M}Z_M(x),\qquad
     J_M(x)\ge(M-\log Q(x))/\theta.
$$
Thus at least $M/\theta-O_x(1)$ such windows lie in
$[0,M)$. On each, the sum of $H_n$ is at least $1/(2Q(x))$.
Each date belongs to at most $D_x$ windows, and $H_n\ge0$
since some phases have zero jump. This proves (3).

## 5. Rational grids

For $x<2^{n-2}$,
$$
                Z_{n+1}(x)\le x+(2^{n+1}-1)/3<2^n.
$$
Normalize each endpoint to $[1,2)$ by dividing by its
largest lower or equal power of two. The exponent used
is less than $n$, so the normalized value is an integral
multiple of $3^{-n-1}$. Assign phase zero to the point
two. For $n\ge4$, $2^{-2n}<3^{-n-1}$. Thus on either grid
every cell open on the left and closed on the right contains
at most one distinct endpoint. The second grid need not
contain that point as a grid node.

Between jumps $F_n$ is a constant times $2^{-s}$ and
$\|F_n\|_\infty\ll n$ by summing $1/x$. Thus the total
smooth change in a cell is $O(n/m)$. Every jump is read
in one cell and some cells are empty since there are at
most two endpoints per retained start. So the maximum
difference, signed or absolute, reads the largest jump
of the corresponding kind to this accuracy, counting
zero as an option. By (5) the omitted tail has supremum
$O(n(\sqrt3/2)^n)$ and changes jumps by at most twice
that bound. This proves (4).
