---
name: theory/models_computation/tao_power_rate/L15338_component_tests_at_missed_sites/_proof
desc: |
  Replace the full vector of first visits by a ternary test.
  Count strict arrivals on simultaneous classes and show
  that their late paths are drawn in every graph of the
  window. Compare the disagreement probabilities with
  the mass of heads in intervals of peak heights.
tags: []
sources: []
created: 2026-12-26T06:49:01Z
updated: 2026-12-26T06:49:01Z
---

# theory/models_computation/tao_power_rate/L15338_component_tests_at_missed_sites/_proof

***

Use the two tests of the [claim](_index.md). First we count
the paths which the graphs have in common. Then we compare
the resulting probabilities over whole windows. The
[second part](changes.md) treats successive individual graphs.

## A shared path in the graphs at equality

We use binary logarithms. A site is a unit when it is positive and
prime to six. For the shortcut $T(2x)=x$, $T(2x+1)=3x+2$, let
$J_t$ count odd departures before date $t$. On odd sites let
$Sx=(3x+1)/2^{v_2(3x+1)}$.

Put
$$
 M=1458,\quad y_j=223+Mj,\quad X_j=(128y_j-5)/9,\quad
 L=\log N,\quad t=\lfloor L/4\rfloor .
$$
Thus $X_j=3171+20736j$. Write $K_j$ for the first number of
odd returns to $y_j$ from a unit in $[X_j,3X_j/2)$, or infinity
if no such return exists. For $m\ge1$ mark $j$ when $K_j\ge m$.
This is absence as an arrow tail in the first $m$ arrows, including
the departure at time zero. Use the same convention at infinity.

Let $G_i$ consist of the first nineteen arrows of $S$ from
each unit in $[X_i,3X_i/2)$, retaining all endpoints, identifying
repeated vertices and arrows, and allowing loops. For all
$N\le i<2N$ these graphs contain the arrow out of **every** unit
below $MN$. Indeed $128x<128y_i=9X_i+5$ there, so
[[theory/models_computation/tao_power_rate/L15336_sharp_band_coverage_in_eighteen_returns/_index|L15336]] gives arrival by return eighteen. Every shortcut site
on every drawn arrow is below $CMN$ with $C=2^{17}$. Each
odd return from $v$ has every intermediate and final site $w$
satisfying $w+1\le3(v+1)/2$. Use $X_i+1<32MN$ for large $N$ and
$32(3/2)^{20}<C$.

For each of our two tests let a graph give bit one to an odd
unit $w$ when it is absent or its weak component has, respectively,

* no directed cycle,
* no vertex one.

The loop at one is drawn. Every component of a finite partial
function has a common outcome, a sink or a directed cycle. The
outcome agrees across each arrow. Thus bit zero certifies a
fully drawn forward orbit to a cycle, respectively to one.
Use the word **clearing** for an actual orbit that is eventually
periodic in the first test, or reaches one in the second. An
orbit that does not clear has bit one in every graph.

For a clearing unit $z$ write $H(z)=\max_{k\ge0}T^k z$.
If $u_i(z)$ is its bit in $G_i$, then
$$
 H(z)<MN \ \Longrightarrow\ u_i(z)=0,\qquad
 H(z)>CMN \ \Longrightarrow\ u_i(z)=1
                 \quad (N\le i<2N).                          \tag{1}
$$
These implications do not require any inclusion between graphs.

### Selections

Take distinct integer shifts in a finite set $D$ containing zero.
Require $N\le j+h<2N$ for every $h\in D$. The ordinary selection
uses at most four fixed shifts and requires a mark at every $j+h$.
It allows any common depth $1\le m\le\infty$, varying with $N$.

Here is a wider selection used in the proof. The small absolute
constant $b>0$ will be chosen below. Allow any $D\subset[-N^b,N^b]$
containing zero. First select by **any** specified subset of the
vectors $(K_{j+h})_{h\in D}$, with infinity retained. Require at
least $N^{1-b}$ bases at this step. Then use $q=\lfloor bL\rfloor$.
Take any nonempty set of residues of $j$ modulo $2^{q-1}$ on which
all the rows $y_{j+h}$ agree in both $T^q$ and $J_q$. Keep only
the bases in those classes. This will be called a selection by
residues. It works even with a single such residue.

For either selection write $Z$ for the number kept. Use all
$Z$ bases in denominators. At date $t$ require agreement in
$T^t$ and $J_t$, and take $w$ to be the odd part of the common
site, including that site itself if odd. On failure of agreement
count no event below. For the ordinary selection such failures
have proportion tending to zero. For the selection by residues
they are impossible.

### Replacing the whole vector of first visits

By [[theory/models_computation/tao_power_rate/L15337_band_visits_at_every_depth/_index|L15337]], in the proof of passage to infinite time on the
progression, among the targets through $Y$ at most
$$
             O(Y^{24/25}+Y\theta^a),\qquad
          \theta=\frac{\sqrt3}{2\sqrt2-1}<1                  \tag{2}
$$
have first hit finite and at least $a$ returns. This bound
allows the cutoff to vary with the target. The infinite miss
density on our progression is $\Delta>3/4$.

Truncate $K_j$ by keeping values below $a$ and replacing all
others by infinity. Uniformly for $1\le a\le L/64$ and large
$N$, this value on $[N,2N)$ is a test modulo $3^a$ independent
of $N$. To see this, a list of $k<a$ gaps of total duration
$r$ from $x$ to $y=y_j$ gives
$$
 2^r y=3^k x+A,\qquad A=\sum_{l=0}^{k-1}3^{k-1-l}2^{r_l}
$$
with $r_l$ the total of the first $l$ gaps. For an admitted
source, $2^r y\le4^k x$ and $x<64y/3$, so $r\le2k+4$. The two
band inequalities are
$$
 \begin{aligned}
 (9\cdot2^r-128\cdot3^k)y &\ge9A-5\cdot3^k,\\
 (18\cdot2^r-384\cdot3^k)y &<18A-15\cdot3^k.
 \end{aligned}                                                \tag{3}
$$
The right sides are $O(12^a)$ since $A\le3^k2^r$. The sign of
a nonzero integer coefficient of $y$ decides its test for large
$N$. At zero retain the constant comparison. Inverse admission
depends only on $y$ modulo $2\cdot3^{k+1}$, since changing the
target by this modulus changes each ancestor by a multiple of
six. Integral parents of positive odd sites are positive odd.
This proves the assertion, including the endpoint conventions.

With $\eta$ from [[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814]] (1) and $c_0$ the constant $c$ of
[[theory/models_computation/tao_power_rate/L14115_discovery_in_two_blocks_and_polynomial_peaks/_index|L14115]], proof §1 (2), choose
$$
 \begin{aligned}
 0<d&<\min(1/64,\eta/4),\qquad a=\lfloor dL\rfloor,\\
 \lambda&=\min(1/25,-d\log\theta,1-d\log3,c_0/(4\ln2)),\\
 0<b&<\min(d/2,\lambda/10).
 \end{aligned}
$$
Write $Y=2MN$. Replacing every entry in the vector by its
truncation changes membership for at most $O(N^{1+b-\lambda})$
bases, by (2) and injectivity in $j$ at each of $O(N^b)$ shifts.
The truncated test is ternary, of period $3^a$. Write $P$ for
the fraction of accepted classes. Removing the shift boundaries
costs $O(N^b)$.

In the selection by residues write $B$ for the fraction of
binary classes accepted. The date-one sites are $335+2187(j+h)$.
An increment $2^{q-1}v$ of $j$ preserves their next $q-1$
parities and translates the final site in each row by
$2187\cdot3^{J_q-1}v$ with the count of that row. Thus joint
agreement is indeed a binary test. Coprimality gives
$$
           Z=NPB+O(N^{1+b-\lambda}),\quad
           P\gg N^{-b},\quad B\ge2^{1-q}.                    \tag{4}
$$
The rounding error $2^{q-1}3^a$ is within the displayed error.
The lower bound for $P$ uses the required count before the
binary test. In particular $Z\gg N^{1-2b}$.

For the ordinary selection use $B=1$ in (4). Even the infinite
joint marks have lower density at least $1-|D|(1-\Delta)>0$
on these intervals by the union bound. For a fixed finite
depth the joint density exists by (3), and the error on
restoring the infinite marks tends to zero as that depth
increases, by (2). Thus if $m\to\infty$, including $m=\infty$,
then $Z/N$ tends to the positive infinite joint density.
For our lower bounds one can impose agreement already at $q$.
Apply [[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]] to the pairs of date-one sites for $q-1$ bits,
offset zero and intercept $2187h$. Uniform residues of $j$
give uniform starting residues for the first row, and one
can lift an entire period to positive sites. The extra
binary test has fraction $1-O_D(L^{-1/2})$. This also proves
the assertion about agreement at $t$.

### Strict arrivals in the common part of every graph

Let $\tau(x)$ be the earliest minimizer of $2^{r/128}T^r x$
over $r\ge0$, and $F(x)=T^{\tau(x)}x$. A strict arrival at
an odd $z$ means
$$
 T^\ell x=z,\qquad T^r x>2^{(\ell-r)/128}z
                                      \quad(0\le r<\ell).
$$
It occurs by $\tau(x)$ and is a first visit. For $F(z)=z$
it is equivalent to $F(x)=z$.

There exists an absolute $\delta>0$ such that, uniformly for
units $z\le N^\delta$, a fraction
$$
                          \frac{2b_z+o(1)}{z}                \tag{5}
$$
of the selected bases agree by $t$, have a strict arrival
at $z$ at the same date on every row, and have the path from
$w$ to $z$ drawn in every $G_i$, $N\le i<2N$. Here $b_z\asymp1$
is the coefficient of [[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814]].

First count a strict arrival on the base row alone, imposing
the truncated ternary test and the binary classes. Each pair
of classes gives one odd class for $y_j$ modulo $2^q3^{6+a}$
on $(MN,2MN]$. Apply [[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814]] (1) at the two endpoints with
precisions $q-1,6+a$ and $z\le N^{1/4}$. Since
$\log(MN/z)\ge3L/4$ the precisions are admissible. The count
in a class is
$$
 (b_z+o(1))\frac{MN}{2^{q-1}3^{6+a}z}
   =(2b_z+o(1))\frac{N}{2^{q-1}3^a z}.
$$
The errors sum uniformly. For ordinary selections use all
binary classes for an upper bound and the early agreement
classes for a lower bound. For selections by residues these
bounds use the very same classes.

By [[theory/models_computation/tao_power_rate/L14115_discovery_in_two_blocks_and_polynomial_peaks/_index|L14115]], proof §1 (2), discard at most
$O(Ye^{-c_0 t})$ base rows with some $t\le r\le\tau(y_j)$
having $T^r y_j>Y2^{-r/8}$. Together with boundary and
restoration costs the loss is $O(N^{1+b-\lambda})$.
Choose, for example, $\delta=\lambda/4$. By (4) all these
costs are $o(Z/z)$.

A strict arrival must occur after $t$ since all sites through
$t$ are at least $MN2^{-t}$. For the retained lower bound the
suffix is common from $q$ on. Every site from $t$ to the
arrival is below $MN$, and the first odd site at or after
$t$ occurs no later than the arrival. It is a unit since
the paths stay prime to three. Thus every $G_i$ contains
the path from that site $w$ to $z$. Finally
$$
   2^{\ell/128}z\le Y2^{-15\ell/128}<MN2^{-q}
$$
for all large $N$, since $b<1/64<15/512$. The last value
is a lower bound on every score before $q$ on every row,
which makes the arrival strict on all rows. This proves (5).

The same proof gives a useful error bound. Apart from a
fraction $O(N^{-\gamma})$ for some $\gamma>0$, the base row
has $F(y_j)\le N^\delta$ and a path from the odd part of
$T^t y_j$ to this head drawn in every graph. For the late
route use the bound just proved. For the head size use
[[theory/models_computation/tao_power_rate/L14115_discovery_in_two_blocks_and_polynomial_peaks/_index|L14115]], proof §1 (1), with its ensuing count of
$O(YN^{-\delta\beta})$ inputs above this cutoff. If necessary
decrease $b$ once more so that $3b<\min(\delta\beta,c_0/(4\ln2))$.
The head is a unit. This error estimate does not require
agreement, since it concerns the base row alone.

### Disjoint arrivals and component tests

For a unit $z$ with $F(z)=z$, called a fertile head,
$2b_z/z=\pi(z)$ by [[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814]]. By [[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]] these masses sum
to one and give the natural density of each invariant set
by summing over its heads. Every orbit reaches a unit by
initial halvings and at most one odd return. Starting there,
$F$ selects a fertile head in the same component. Hence either
nonclearing property, if nonempty, has strictly positive
density. On the positive integers failure to escape is equivalent to
eventual periodicity, since a nonrepeating orbit leaves every
finite set.

We give the counting argument also for varying graph tests.
Let $\mathcal E_z$ denote the event in (5). For fertile heads the events
are disjoint. More precisely for **any** weights $0\le f(z)\le1$
on fertile heads through $N^\delta$, the mean over the $Z$ bases
of $\sum_z f(z)\mathbf1_{\mathcal E_z}$ equals
$$
 (1+o(1))\sum_z f(z)\pi(z)+O(N^{-\gamma}) .                   \tag{6}
$$
One may use the per-head relative error in (5). Alternatively
sum the progression estimates before removing the exceptional
bases. The removed bases cost only once by disjointness.
The same upper bound holds on requiring just that the base
row have head $z$, independently of synchronization. Thus for
any statistic in $[0,1]$ read from the graph bits at the common
site and vanishing on failure of agreement, one has (6) with
$f(z)$ the statistic of the bits at $z$, if the same rule is
used at every base. Indeed the paths to the head preserve
every bit. For the upper bound discard the exceptional base
rows at the end of the preceding argument. This gives a
relative $o(1)$ at the displayed mass and an absolute
$O(N^{-\gamma})$, without multiplying the latter by the
number of heads. Throughout we may decrease $\gamma>0$.

Let $V_N$ count agreement and bit one, as a fraction of the
$Z$ bases. One may use $G_j$, any $G_i$ with $N\le i<2N$
chosen even after seeing the base, the minimum over that
window or the maximum. For the last two rules (6) applies.
They bound all the others. Each fixed clearing head has all
bits zero eventually by (1), whereas a nonclearing head has
all bits one. Taking finite sets of heads of mass tending to
one proves
$$
 V_N\longrightarrow \rho,
$$
where $\rho$ is the natural density of nonclearing starts.
Thus $\liminf V_N=0$ exactly when every start clears.

A power bound $V_N=O(N^{-\epsilon})$ with $\epsilon>0$ forces
every unit $z\le N^\nu$ to clear with peak at most $CMN$
for all sufficiently large $N$, where
$0<\nu<\min(\delta,\epsilon)$. Otherwise (5), valid also
for nonheads, contributes $\gg1/z$ since every graph gives
bit one at $z$. Use $N=\lceil z^{1/\nu}\rceil$ for large
$z$ and one sufficiently large $N$ for all smaller units.
This gives a polynomial peak bound and universal clearing.
The reduction to units costs a factor of at most two in
height. Conversely, if all starts clear with a common
polynomial peak bound, then every unit through $N^\nu$
has bit zero in every graph for some fixed $\nu>0$, for
large $N$. Use (6) and
$\sum_{z>R}\pi(z)\ll R^{-\beta}$ from [[theory/models_computation/tao_power_rate/L14115_discovery_in_two_blocks_and_polynomial_peaks/_index|L14115]], proof §1
(1). This proves a power bound for every selection.

### How often finite graphs disagree

Use $U_N$ for the fraction agreeing by $t$ and having
different bits in **some** two graphs in the window.
Use $W_N$ for the probability that agreement holds and
the bit in $G_j$ differs from that in $G_i$ for an additional
independent uniform index $N\le i<2N$. Define $A_N$ in
the same way using only $G_N$ and $G_{N+1}$, for $N\ge2$.
For a head $z$ write
$$
                  p_N(z)=\frac1N\sum_{i=N}^{2N-1}u_i(z).
$$
The conditional probability of disagreement with a uniform
index lies between $\min(p_N,1-p_N)$ and the indicator
of $0<p_N<1$. This holds for either bit at $j$, even when
the reference index is chosen after seeing the base and
before the independent sample.

By (1) and (6),
$$
 W_N,\ A_N\ \le U_N
  \ll N^{-\gamma}+
      \sum_{\substack{z\ {\rm fertile,\ clearing}\\
                      MN\le H(z)\le CMN}}\pi(z).              \tag{7}
$$
For a fixed clearing $z$ of sufficiently large peak $H$, all
bits are one when $N<H/(CM)$ and all zero when $N>H/M$.
Suppressing the argument $z$, one has
$$
 p_{N+1}-p_N=\frac{u_{2N}+u_{2N+1}-u_N-p_N}{N+1}.
$$
The absolute difference is at most $2/(N+1)$. Consequently there are $\gg H$ integers
$N\asymp H$ with $1/3\le p_N(z)\le2/3$, with absolute
constants. Indeed take the first average below $1/3$ and the
last earlier average above $2/3$. These bounds
apply to any clearing unit. From (5) and disjointness,
$$
 W_N\gg
 \sum_{\substack{z\ {\rm fertile,\ clearing},\ z\le N^\delta\\
                 1/3\le p_N(z)\le2/3}}\pi(z).                \tag{8}
$$

For all sufficiently small fixed $p\ge0$,
$$
 \sum_{N\ge2} N^{p-1} W_N<\infty
 \ \iff\ \sum_{N\ge2} N^{p-1} U_N<\infty
 \ \iff\ \sum_{z\ {\rm fertile,\ clearing}}\pi(z)H(z)^p
                        <\infty .                            \tag{9}
$$
Set a statistic to zero at the finitely many small scales
where it is undefined. The upper comparison follows by
summing (7) first over $N$ for each head, with $p<\gamma$.
For the lower one sum (8) on the balanced windows for each
head. If $z\le c_1 H(z)^\delta$ with a sufficiently small
fixed $c_1>0$, each such window permits that head. The
omitted heads have finite contribution for $p<\beta\delta$
by the head tail bound and dyadic summation. Bounded peaks
contribute a finite amount since the masses sum to one.
This proves (9), including the unconditional summability
at $p=0$. In fact (7) gives
$\sum_{k\ge1}\sup_{2^k\le N<2^{k+1}} U_N<\infty$,
since each peak occurs in only boundedly many enlarged
dyadic ranges.

The existence of a positive moment on the right of (9)
is equivalent to a polynomial bound on the peaks of all
clearing starts, with **no requirement** on other starts.
A polynomial bound implies a small positive moment by
the head tail estimate. Conversely an individual fertile
clearing head has mass $\gg1/z$, so a finite positive
moment bounds its peak polynomially in $z$. On starting
at a unit $x$, the peak through $\tau(x)$ is at most
$x^{129}$ because $\tau(x)\le128\log x$ and $Tv\le2v$.
Thereafter the head bound applies. Initial reduction to
a unit again costs at most a factor two.

This polynomial bound on clearing starts gives a power saving
in (7) by (1) and the head tail. A power saving for $W_N$ or
$U_N$ implies the polynomial bound by (9). Even a power saving
for $A_N$ suffices. Indeed for a clearing unit $z$ of large
peak $H$, let $i_0$ be the first positive index at which its
bit is zero. Such an index exists by (1), and $i_0\asymp H$.
At $N=i_0-1$ the adjacent bits differ. If $z\le N^\delta$,
(5) gives $A_N\gg1/z$, forcing $N$ polynomially bounded in
$z$. Otherwise $N<z^{1/\delta}$ already. No monotonicity
of the individual bits was used.

### A polynomial number of shifts

We supply nonempty selections by residues at growing sizes.
For a small constant $u>0$ let $r=\lfloor uL\rfloor$. Use
$$
       D=\{i3^r:0\le i<\lfloor N^\kappa\rfloor\},
$$
where $0<\kappa<-u\log\theta$. First choose $u$, then
$\kappa$, sufficiently small in terms of $b$ and the
constant in [[theory/models_computation/tao_power_rate/L13804_simultaneous_first_visits/_index|L13804]] (2).

The truncated visit times below $r$ agree across the rows
by (3). A difference at a later date requires some row to
have a finite first hit at least $r$. By (2), this costs
a proportion $O(N^\kappa(N^{-1/25}+\theta^r))=o(1)$ if
$\kappa<1/25$. Hence the infinite joint mark density on
these intervals is $\Delta+o(1)$, and the same holds at
any $m\to\infty$. Removing the boundaries costs $o(N)$.
This supplies the required first selection also for shorter
deadlines.

The date-one displacement of row $h$ is $2187h$. Choose
$u,\kappa$ so that the largest shift is at most $N^b$ and
$\lceil\log(2+2187\max D)\rceil$ is below the allowed
constant times $q-1$ in [[theory/models_computation/tao_power_rate/L13804_simultaneous_first_visits/_index|L13804]] (2). That result gives
positive probability of agreement at date $q-1$ for the
date-one sites, by restricting its affine family to the
translations here. Since $2187$ is odd this gives at least
one binary class of $j$, as required. No independence of
visits at different shifts has been assumed.

### Two limits on the selection

At $j=14,23$ there are respective unit sources
$412231,674375$ in the band. Their forward gaps to the
target are
$$
                1,1,2,2,1,4,2,4 .
$$
Adding $27k$ to the index adds $6\cdot2^{17}k$ to the
source. The same eight gaps still work because each
intermediate addition after a total of $r$ steps and
$l$ returns is $6\cdot2^{17-r}3^l k$. At the endpoint
this is $27Mk$. Both band conditions persist since
$$
 20736\cdot27<6\cdot2^{17}<3\cdot20736\cdot27/2 .
$$
The two forbidden classes for marks of depth at least nine
have successive gaps nine and eighteen. Thus no eighteen
consecutive shifts all pass.

The later observation time $t$ is useful even for a single
row. With $m=1$ every base passes. At date $q$ use the class
$$
        j\equiv -112(M/2)^{-1}\pmod{2^{q-1}} .
$$
Then $2^q$ divides $y_j+1$, so every departure through date
$q-1$ is odd and $T^q y_j+1=(3/2)^q(y_j+1)$. The two lifts
modulo $2^q$ give opposite parities at the endpoint by the
odd translation increment. Half the lifts give an odd site.
In fact the fraction whose **odd part** exceeds $CMN$ tends
to one. The endpoints have odd increment $3^{6+q}$ and
size at least $MN(3/2)^q-1$. To have odd part at most $CMN$,
an endpoint must be divisible by a power of two of size
$\gg(3/2)^q$. Counting a single class modulo the least
such power gives an exceptional fraction
$O((2/3)^q+2^q/N)$. This rules out using the earlier readout
in the argument drawing a path to every small head.

The [second part of the proof](changes.md) proves the
single-graph change bound, summability for adjacent graphs
and the estimate near the base index.
