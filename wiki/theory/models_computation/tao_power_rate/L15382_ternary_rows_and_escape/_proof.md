---
name: theory/models_computation/tao_power_rate/L15382_ternary_rows_and_escape/_proof
desc: |
  Transport the signed sources to their levels on escaping rays.
  Group the reciprocal sources into blocks to sample at any fixed
  stride. First visits identify the code law on finite sets.
tags: []
sources: []
created: 2026-12-26T10:14:22Z
updated: 2026-12-26T10:14:22Z
---

# theory/models_computation/tao_power_rate/L15382_ternary_rows_and_escape/_proof

***

We prove [[theory/models_computation/tao_power_rate/L15382_ternary_rows_and_escape/_index|the row, site, and sampling formulas of L15382]]
using two versions of transport on odd sites. One keeps the
product discount to remove cyclic terms. The other keeps
reciprocal mass to identify the law of a set of sampled sites.

## Reciprocal mass and first visits

The density law of
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778(a,b)]]
gives positive component densities with sum one. Indeed each
component contains a fertile head. Start at an odd site prime to
three, available after one odd return. Minimize $2^{j/128}T^j x$
from that start $x$, taking the earliest minimizing date.
The site is odd since an even step decreases the tilted value,
and it remains prime to three. Its own first
minimum is at date zero. The law on these heads assigns the
component positive mass. Component and visitor densities for
odd targets agree with the relative densities on odds.
Membership ignores initial halvings, so subtracting even starts
through $X$ subtracts the count through $X/2$. The same argument
works for means of marks unchanged by initial halvings.

Write $P(y)$ for the odd starts visiting $y$, including $y$,
and $d(y)$ for its density. For odd $y$ prime to three use
[[theory/models_computation/tao_power_rate/L14158_first_visit_at_an_exact_time/_index|the fixed-target law of L14158]].
It gives a measure $\mu_y$ of mass $d(y)$ for the first-visit
discount under natural averaging, with zero weight on misses.
If $3\mid y$, no odd return has image $y$, so $P(y)=\{y\}$
and we set $\mu_y=0$.

Put $h(x)=1/x$, $\alpha(x)=3x/(3x+1)$ and
$$
 \begin{aligned}
 p_n(x)&=\prod_{0\le j<n}\alpha(S^jx),\\
 (\mathcal L f)(y)&=\sum_{Sx=y} f(x),\qquad
 (Wf)(y)=\sum_{Sx=y}\alpha(x) f(x).
 \end{aligned}
$$
Both pushes contract the sum norm. Also $\mathcal L h\le6h$
by summing over possible parents $(2^g y-1)/3$.
The first-visit discount at odd depth $n$ is $p_n$ by
multiplication along the path.

Let $\beta_0=h$ and
$$
 \begin{aligned}
 \beta_i(x)&=[x>3^{i-1}]D_i(x)/x\quad(i\ge1),\\
 \psi_i&=\mathcal L\beta_i-\beta_{i+1}-[i=0]h,\\
 \phi_i&=W\beta_i-\beta_{i+1}-[i=0]h.
 \end{aligned}
$$
We use the proof of
[[theory/models_computation/tao_power_rate/L14170_norms_of_inverse_mass_differences/_index|L14170, equations (1) to (6) at zero frequency]],
including the site one, and the proof of
[[theory/models_computation/tao_power_rate/L15105_recovering_heights_from_adjacent_mellin_rows/_index|L15105, equations (1) and (2) for the discounted push]].
In this notation $0\le R_i\le2^i$, $W^ih=R_i h$, $\phi_0=0$ and
$$
 \begin{aligned}
 &\sum_{i\ge0}(\|\psi_i\|_1+\|\phi_i\|_1)<\infty,\\
 &\sum_{i\ge0}|\beta_i(x)|\ll x^{-1+\log_3 2},\\
 &U=\sum_{i\ge0}\beta_i,\qquad \Psi=\sum_{i\ge0}\psi_i,\qquad
   \sum_{x\in C}\Psi(x)=c d_C .                                \tag{7}
 \end{aligned}
$$
The last identity holds on every component. The pointwise bound gives
$U(y)\to0$ as $y\to\infty$. The $\beta_i$ need not be
summable over all sites. We keep them separate.

For $V=\mathcal L$ with $\xi_i=\psi_i$ or $V=W$ with
$\xi_i=\phi_i$, telescoping gives
$$
 V^nh=\sum_{i=0}^n\beta_i+
        \sum_{i,k\ge0,\ i+k<n}V^k\xi_i.                        \tag{8}
$$
Indeed $V^{n+1}h-V^nh$ equals $\beta_{n+1}$ plus
$\sum_{i=0}^n V^{n-i}\xi_i$ by induction from $n=0$.
For a site $y$ in an escaping component there is at most one
$k$ with $S^kx=y$ for each $x$. As $n\to\infty$, (8) with
$\mathcal L$ gives $U(y)+\sum_{x\in P(y)}\Psi(x)$ by (7).
All visits to $y$ are first visits. Thus
[[theory/models_computation/tao_power_rate/L14169_first_visit_mass_at_fixed_odd_depth/_index|L14169 at the fixed target $y$]]
gives
$$
 U(y)+\sum_{x\in P(y)}\Psi(x)=c d(y).                           \tag{9}
$$
For $3\mid y$ the left side is zero by (8). The sets
$P(z_{C,k})$ increase to $C$. By (7) and (9),
$d(z_{C,k})\to d_C$. This last inference uses the absolutely
summable source, since natural density alone does not give
continuity from below.

## The signed coefficients

Each escaping orbit visits distinct sites above one. By
[[theory/g0_cycles/L13889_distinct_odd_product/_index|the distinct product bound of L13889]]
we have $20/29\le p(x)\le1$ there. On a cyclic component
$p(x)=0$ by the strict loss on each lap.

If $S^jx=z_{C,k}$, determinism and nonrepetition make $k-j$
independent of the meeting. Also $L(Sx)=L(x)+1$.
First define
$$
 w_{C,q}=\sum_{i\ge0}
     \sum_{x\in C,\ L(x)-i=q}\phi_i(x)p(x).
$$
The sum over all labels is absolutely convergent by (7).
Subtracting $\beta_{n+1}$ from the discounted difference in
(8) gives exactly $a_n$. Keep finitely many pairs $(i,x)$ in
this difference with omitted absolute source mass below $\epsilon$.
An escaping pair eventually occupies $z_{C,n+L(x)-i}$ with
coefficient $\phi_i(x)p_{n-i}(x)$ tending to $\phi_i(x)p(x)$.
Each retained cyclic term tends to zero. The omitted sources
cost at most $\epsilon$ in each of the transported and limiting
arrays. This proves (2) with $w$ in place of $u$.

To identify each coefficient, fix $q$ and let $y=z_{C,n+q}$.
The starts with $S^nx=y$ increase with $n$ to the full level $q$.
Indeed every start on that level reaches the ray and thereafter
keeps the prescribed offset. Their reciprocal mass is bounded
uniformly in $n,y$ by (7) and (8) for $\mathcal L$, since
$y$ is escaping. Thus $v_{C,q}$ is finite. Moreover,
$$
 p(y)(W^nh)(y)=\sum_{S^nx=y}p(x)/x\to v_{C,q}.
$$
The term with $n+1$ at the same $y$ tends after multiplication
by $p(y)$ to $v_{C,q-1}$. The factor $p(y)$ tends to one as
the tail of a convergent product with positive limit. The site lies in
the box for large $n$ since $Sx+1\le3(x+1)/2$.
Equation (2) now identifies $w_{C,q}=u_{C,q}$.
Regroup $v_{C,q-1}$ over the parents of each site $x$ at
level $q$. Their total contribution is $p(x)R_1(x)/x$ by
$Wh=R_1 h$. Summing $3\cdot2^{-g}$ over the eligible gaps
gives $R_1(x)=x\bmod3$. This proves the first line of (1).

For the second line, fix an escaping $y$ and let $k(x,y)$
be the odd depth of the visit for $x\in P(y)$. By (8) for $W$,
$$
 \lim_{n\to\infty} (W^n h)(y)
  = U(y)+\sum_{i\ge0}\sum_{x\in P(y)}
                  \phi_i(x)p_{k(x,y)}(x).                       \tag{10}
$$
The limit is also $c\int v\,d\mu_y(v)$ by L14169 on the
bounded discount interval $[0,1]$. For instance, integrate its
interval estimate over the lower endpoint of $[t,1]$.
Both evaluations apply trivially for $3\mid y$.
Multiply by $p(y)$. The left side becomes $c\,d(1_{P(y)}p)$
by the first-visit law and $p(x)=p_{k(x,y)}(x)p(y)$.
Now take $y=z_{C,k}$ and send $k$ to infinity. The mean on $C$
exists and is the limit of these means since the omitted sets
have densities $d_C-d(y)\to0$ and $0\le p\le1$. On the right
use (7) and the same product identity. The result is
$\sum_q u_{C,q}=c\,d(1_Cp)$, proving (1).

## From rows to sites

At each fixed site every finite truncation by labels of the
moving array on the right of (2) eventually vanishes. The
omitted labels cost arbitrarily little uniformly in $n$ by
absolute summability.
At large $n$ the supremum of the positive parts in (2) tends
to the supremum in (3), since every fixed label is eventually
present and distinct labels occupy different sites. Testing the
site one gives lower limit at least zero for the signed maximum.
This proves (3), with strict positivity on escape by (1).
A positive integer with a nonrepeating shortcut orbit tends to
infinity and its odd subsequence does too. Conversely an escaping
odd orbit gives an unbounded, hence nonrepeating, shortcut orbit.

For either $f$ in (b) the sequence $f(u_{C,q})$ tends to zero
as $|q|$ grows and has a positive maximum by (1). Summing these
maxima costs at most $\sum_{C,q}|u_{C,q}|$. The pointwise error
of the row approximation tends uniformly to zero. This holds
also without the cutoff since
$$
 \sup_{y>3^n}|D_{n+1}(y)|/y\le2^{n+1}/3^n .
$$
For a maximizing $q$ take $n=k-q$ to see that the lower limit
of $H(z_{C,k})$ is at least $m_C$. For the upper limit take all
sufficiently late rows with uniform error below $\epsilon$.
The finitely many earlier rows vanish as $y\to\infty$ even
without the cutoff. This gives the asserted limit.

Outside the finitely many rays with $m_C\ge e/2$, late rows
with error below $e/4$ give no value exceeding $e$. Earlier
rows contribute only finitely many sites. On each of those
finitely many rays the limit just proved gives (4), allowing
either outcome at equality.

## A stride of several returns

Put $B=S^b$, $\mathcal B=\mathcal L^b$ and group consecutive
terms of the undamped expansion,
$$
 \begin{aligned}
 \gamma_0&=h,\qquad
 \gamma_i=\sum_{j=b(i-1)+1}^{bi}\beta_j\quad(i\ge1),\\
 \theta_i&=\mathcal B\gamma_i-\gamma_{i+1}-[i=0]h.
 \end{aligned}
$$
Then $\sum_i\gamma_i=U$ pointwise, and
$$
 \sum_i\|\theta_i\|_1<\infty,\qquad
 \Theta:=\sum_i\theta_i=\sum_{r=0}^{b-1}\mathcal L^r\Psi.          \tag{11}
$$
Indeed at $i=0$ use (8) to obtain the terms $\mathcal L^r\psi_j$
for $0\le r<b$ and $0\le j<b-r$. For $i\ge1$ expand
$\mathcal L^b\beta_k-\beta_{k+b}$ with $b(i-1)<k\le bi$.
The terms with exponent $r$ have $j=k+b-1-r$. For fixed $r$
they cover every $j\ge b-r$ once. This proves (11) by contraction
and (7), without interchanging infinite sums of $|\beta_i|$ over
all sites.

Write $a(x)=3^{-x}$ and $s_m(x)=\sum_{k<m}a(B^kx)$ for $m\ge0$,
starting at $k=0$. First omit both cuts in (5).
A word is read in inverse order from $y$. The initial inverse
step $x_1=(2^{g_1}y-1)/3$ is a positive odd integer by the
congruence. The remaining congruence is that for the suffix
with target $x_1$, by multiplying by $2^{g_1}$ and subtracting
one before dividing by three. Induction gives exactly the sites
$x_i$ of the statement, with $Sx_i=x_{i-1}$. Each odd start
$x=x_N$ occurs once, and $t=s_n(x)$. Removing the cuts and the
factor $1/(bc)$ in (5) gives
$$
 J_n=\sum_x h(x) [s_n(x),s_{n+1}(x)).
$$
Here and below an interval in a function sum denotes its indicator.
This sum is integrable for each $n$, since its integral is
$\sum_y (\mathcal L^{bn}h)(y)a(y)\le6^{bn}\sum_y h(y)a(y)$.

Let $I(v)=[0,v)$. Then
$$
 \begin{aligned}
 J_n={}&\sum_{i=0}^n\sum_x\theta_i(x)I(s_{n-i}(x))\\
   &+\sum_{i=0}^n\sum_x\gamma_i(x)
       [s_{n-i}(Bx),s_{n-i}(Bx)+a(x)).                          \tag{12}
 \end{aligned}
$$
To verify this, write the last interval as
$I(s_{n-i+1}(x))-I(s_{n-i}(Bx))$. The subtracted term cancels
the push in $\theta_i$. The contributions of consecutive
$\gamma_i$ then cancel, leaving the difference for $h$.
For fixed indices all these operations are legitimate in
$L^1$ by $|\gamma_i|\ll_{i,b} h$ and the preceding integral
bound applied at finitely many dates.

Put $s_\infty=\lim_m s_m$. On every bounded interval (12)
converges in first norm with $s_{n-i}$ replaced by $s_\infty$
and both sums extended over $i\ge0$. For $s_\infty=\infty$ use the whole
half-line for $I(\infty)$ and an empty translated finite interval.
This follows termwise by convergence of the endpoints. Domination
uses (11) in the first line and $\sum_{i,x}|\gamma_i(x)|a(x)<\infty$
in the second by (7). For any continuous compactly supported
test $w$ let $G(v)=\int_0^v w(s)\,ds$, including $v=\infty$.
Testing the limit gives $\mathcal M(G\circ s_\infty)$ where
$$
 \mathcal M(f)=\sum_x\Theta(x)f(x)
                 +\sum_x U(x)(f(x)-f(Bx)).                     \tag{13}
$$
The difference here is bounded by $\|w\|_\infty a(x)$ even
when the sum of costs diverges.

## A probability law from visits

On a cyclic component $s_\infty=\infty$. Its contribution to
(13) is $bc\,d_C G(\infty)$ by (7) and (11).
Fix an escaping component $C$. From an odd start through $X$
give weight $1$ divided by the number of odd starts through
$X$ if it belongs to $C$, zero otherwise. Choose a uniform
$i$ from $0,\ldots,b-1$ and keep the set
$$
                         \{S^{i+bk}x:k\ge0\}.
$$
These finite measures on sets of sites have mass tending to
$d_C$. For a nonempty finite set $F$ to be included, its sites
must lie in order on one $B$ path in $C$. If so, the order is
unique. Let its first member be $y$. Each start that visits
$y$ has exactly one successful phase $i$. Thus the inclusion
mass tends to $d(y)/b$. For all other $F$ it is zero.
These probabilities and the total prescribe every finite-coordinate
mass by inclusion and exclusion. They determine a limiting
measure $\nu_{b,C}$ on the compact space of bit sequences
indexed by odd sites. Equivalently, take the consistent limits
on successive finite sets of coordinates.

This construction computes (13) directly. Use the indicator
$f$ that $x\in C$ and the unshifted set $\{B^kx:k\ge0\}$
contains $F$. In the possible nonempty case,
$$
 \sum_{r=0}^{b-1}f(S^r x)=[x\in P(y)],\qquad
 f(x)-f(Bx)=[x=y].
$$
By (9) and (11), $\mathcal M(f)=c d(y)$.
The impossible case has $f=0$. For $F$ empty use
$\mathcal M(1_C)=bc\,d_C$. Hence $\mathcal M$ equals integration
against $bc\,\nu_{b,C}$ on every such finite-coordinate test
restricted to $C$.

For $x\in C$ there are no repeats. Approximate $G(s_\infty(x))$
by applying $G$ to the code using sites at most $H$. This is
a finite-coordinate test. The approximation is uniform since
$\sum_{x>H}3^{-x}\to0$. In the second sum of (13) the difference
of the truncated tests at $x,Bx$ is still bounded by
$\|w\|_\infty a(x)$ since only the first site can be removed.
Thus dominated convergence applies to both sums. Summing over
components is justified by the same bounds and $\sum_C d_C=1$.
With $\nu_b=\sum_{C\ {\rm escaping}}\nu_{b,C}$, the limit tested
in (12) is exactly
$$
 bc\left((1-d_E)G(\infty)
           +\int G\left(\sum_{x\in K}3^{-x}\right)d\nu_b(K)\right).
$$
Integration in the opposite order gives the survival function in
(c) after division by $bc$. Continuous tests identify the local
first-norm limit almost everywhere. Right continuity and total
mass then determine the law. The code is continuous and injective,
since the entire tail after site $x$ is at most $3^{-x}/2$.
Its inverse on the image is continuous by compactness.

## The finite cuts

For an inverse word of length $N$ the corresponding start
$x=x_N$ satisfies
$$
 \frac1x=\frac{A_N}{y-Y_N},\qquad
 \frac{y-Y_N}y=p_N(x)\ge(3/4)^N.
$$
In summing over words the factor $A_N$ is $3^N$ times their
probability. The length of each interval in (5) is $3^{-y}$.
Dropping terms with $y>3^N$ therefore costs at most
$4^N\sum_{y>3^N}3^{-y}/y$ before normalization. Dropping
$h_N>8N$ costs at most
$$
 4^N\Pr(h_N>8N)\sum_y3^{-y}/y
       \ll (12(2/3)^8)^N=o(1),
$$
since $\mathbb E(3/2)^{g_1}=3$. Both errors are in first norm
on the whole half-line. This proves the convergence for (5).

## What the large sites select

Under $\nu_{b,C}$ the set $K$ is contained in $C$, closed under
$B$, and any two of its sites lie in order on one $B$ path,
almost surely. These properties follow by excluding countably
many forbidden finite bit patterns. For a fixed class $i$ modulo
$b$ the events $z_{C,i+bk}\in K$ increase up to null sets, by
forward closure. Their masses tend to $d_C/b$ by (9) and the
one-site law. Different classes cannot occur together by
comparability and nonrepetition. Their union exhausts the mass.
Thus almost every set contains exactly one of the $b$ ray tails
sampled at stride $b$, with possible additional sites off the ray.

For each fixed $C$ and $0<e<m_C$, (4) implies that $P_e$ inside
$C$ agrees with its chosen ray up to finitely many sites. All
additional points of $K$ off the ray then have only finite
intersection with $P_e$. Thus the event in (6) has mass
$d_C r_C/b$ on $C$ for every such $e$. It is measurable by
countable unions and intersections of bit conditions.
Sum over components by domination by $d_C$. This proves (6)
without testing an infinite event before taking the limit in (5).

For $b=2$ the consecutive odd gaps $(2,1)$ and $(1,2)$ occur
exactly on $x=9,11\bmod16$, respectively. This follows by
requiring the next two odd numerators to have the indicated
valuations. The corresponding updates are
$$
                     8S^2x=9x+7,\qquad 8S^2x=9x+5 .
$$
Writing $x=2M-7$ gives $M=0,1\bmod8$ and $8M'=9M-d$
with $d=0,1$, respectively. Every legal integer start $M\ge2$
is at least eight and each legal step increases it. Thus an
infinite legal path gives an escaping component with a qualifying
phase. The phase may shift on joining its chosen ray. Conversely
take a late member of a qualifying phase to obtain a legal path.

If both phases qualified, every consecutive pair of gaps on
the tail would sum to three. The gaps would alternate, giving
a constant digit $d$ on taking pairs from one fixed phase.
Then $M_j-d=(9/8)^j(M_0-d)$ for every $j$ on this tail.
Integrality forces $M_0=d$, impossible. Hence $r_C\le1$.
Positivity of every component density now gives the equivalence.
