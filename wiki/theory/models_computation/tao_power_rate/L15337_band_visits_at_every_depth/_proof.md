---
name: theory/models_computation/tao_power_rate/L15337_band_visits_at_every_depth/_proof
desc: |
  Count finite images by durations and terminal residues.
  Split the images after one block of shortcut steps by size,
  apply a second block to the small images, and shift along
  disjoint paths to bound all later visits together. Ten
  ternary digits and a first entry argument bound omissions.
tags: []
sources: []
created: 2026-12-26T05:12:59Z
updated: 2026-12-26T05:12:59Z
---

# theory/models_computation/tao_power_rate/L15337_band_visits_at_every_depth/_proof

***

The [claim](_index.md) uses elementary counting and the exact
finite checks in [the evidence](evidence/_index.md). Write $B$
for the band of starts, so $I_n=\bigcup_{0\le k<n}S^k B$.

## A common initial interval

Every unit $y\le c_0X$, $c_0=2^{-38}$, belongs to $I_4$. For
$s\ge40$ put $L=2^sy$. Choose $1\le b\le18$ with
$2^b\equiv L-21\pmod{27}$. This is possible since $2^9\equiv-1$
and $2^6\not\equiv1$ modulo 27. Put
$$
 u_s=(L-2^b-3)/9,\qquad v_s=(2u_s-1)/3.
$$
Here $u_s\equiv2\pmod3$. Replacing $b$ by $b+18$ changes
$u_s$ by $-3\cdot2^b$ modulo 9 since $2^{18}\equiv28\pmod{81}$.
The two choices therefore give different residues for $v_s$
modulo three. Choose one prime to three. Both $u_s$ and $v_s$
are positive odd. We have $Sv_s=u_s$ and $S^2u_s=y$ with gaps
$b,s-b$ from $u_s$, by $3u_s+1=2^b(2^{s-b}y-1)/3$.

As $b\le36$ and $9(2^{36}+3)<2^{40}$, we have
$8L/81<u_s<L/9$. Thus $u_{40}<4X/9<X$ and $u_s\to\infty$.
At the first $s$ with $u_s\ge X$ we have $4L/81<u_{s-1}<X$,
so $u_s<9X/4$ and $v_s<3X/2$. If $v_s<X$ then
$u_s=(3v_s+1)/2<3X/2$ by integrality. One of the two belongs
to $B$.

## Finite images

A list of $k$ positive gaps with sum $h$ gives
$$
 y=S^kx=3^k2^{-h}x+\epsilon,\qquad
 0\le\epsilon\le(3/2)^k-1,\qquad
 J_{k,h}=[3^k2^{-h},(3/2)3^k2^{-h}).
$$
The bound follows by iteration. Each step has $3z+1\le4z$,
so $2^h y\le4^kx$. A visit above $c_0X$ needs $h<2k+39$.

For finite $n\ge4$ and each unit residue modulo $P=2\cdot3^n$
take the union of
$[0,c_0]$ and all $J_{k,h}$ with $k<n$, $h<2k+39$ admitting
a list on this residue, including the empty list. Admission
means that the successive inverse steps $(2^g z-1)/3$ in reverse
order give integral units. A shift by $P$ shifts an ancestor
at distance $j\le k$ by $P2^w/3^j$, a multiple of six, where
$w$ is the sum of the last $j$ gaps. The inverse parents, when
integral, are positive odd and give the exact gaps. Thus admission
is constant on the positive members of the residue. Define
$d_n(c)$ by summing the union lengths through $c$ over these
residues and dividing by $P$. These lengths give the claimed
rational pieces, monotonicity, and constant final value.

The actual target intervals for one pair $(k,h)$ are
$XJ_{k,h}+\epsilon$. All shifts are less than $P$. Replacing
their union by $XJ_{k,h}$ can therefore affect lattice points only
within a length $P$ to the right of each endpoint. This costs
$O(1)$ per pair on this residue, however many lists there are.
Rounding the resulting union costs at most a constant per
interval. There are $O(n^2)$ pairs. Hence the visited count is
$Xd_n(c)+O(n^2 3^n)$, also without a height cutoff. Subtract
from $cX/3+O(1)$ for the missing count.

## Two blocks of shortcut steps

Write $Tz=z/2$ at even $z$ and $Tz=(3z+1)/2$ at odd $z$.
A departure parity list of length $h$ fixes one residue modulo
$2^h$. Indeed a shift by $2^i$ preserves the first $i$
parities and shifts the next site by $3^j$ for some $j\ge0$,
so each extra bit chooses one lift. With $j$ odd departures,
expansion gives $T^hx\le3^j(2^{-h}x+1)$, since the additive
terms after division by $3^j$ sum to at most $\sum_{i=1}^h2^{-i}$.

Fix $D>0$, set $L=\lfloor\log_2X\rfloor$, and write
$R_D(h)=T^h([1,DX]\cap\mathbb Z)$. At length $L$ each parity
list has $O_D(1)$ representatives. By distinctness on the left,
the affine bound, and the binomial theorem,
$$
 |R_D(L)|^{7/5}\ll\sum_{z\in R_D(L)}z^{2/5}
 \ll_D (1+3^{2/5})^L \le X^p,\qquad
 p=\log_2(1+3^{2/5}).
$$
Here $p<811/600$ by $3^{2/5}<194/125$ and
$(319/125)^{600}<2^{811}$.

Set $Y=X^{47/48}$, $M=\lfloor\log_2Y\rfloor$, and $H=L+M$.
The images in $R_D(L)$ above $Y$ number
$O_D(X^pY^{-2/5})$. Those at most $Y$ give at most
$O(Y^{5p/7})$ distinct images after another $M$ steps, by
the same estimate at scale $Y$ with $D=1$. Both contributions
are bounded by strict powers below $X^{24/25}$, since
$$
 p-\frac{47}{120}<\frac{24}{25},\qquad
 \frac{47}{48}\frac{5p}{7}<\frac{38117}{40320}<\frac{24}{25}.
$$
In particular $(1+H)|R_D(H)|\ll_D X^{24/25}$.

We now count distinct targets in $[uX,CX]$ reached at **any**
time at least $L$ from starts through $DX$, for fixed $0<u<C$.
First consider time $L+t$ with $0\le t<M$. The images above
$Y$ at time $L$ contribute at most $O_D(X^pY^{-2/5})$ per
time. For the others, there are at most $2Y2^{-t}$ possible
inputs $z\le Y$ per parity list of length $t$. If $j$ of
the departures are odd and $T^t z\ge uX$, then
$2Y2^{-t}3^j/(uX)\ge1$. Multiply the list bound by this
factor and sum over all lists. The count for this $t$ is at most
$$
 \frac{4Y^2}{uX\,4^t}\sum_{j=0}^t\binom tj3^j
 =\frac{4Y^2}{uX}=\frac4u X^{23/24}.
$$
As $23/24<24/25$, summing both contributions over $t$ costs
$O_{D,u}(X^{24/25})$.

For all times at least $H$, process the seeds in $R_D(H)$
successively. Keep each forward segment until just before its
first repeat or entry into a previous segment. A seed already
present adds nothing. Infinite simple segments are allowed.
The segments are disjoint and after each seed their union is
forward invariant. Drop the last $H$ sites of each finite
segment, or all of it if shorter. On the remainder $T^H$ is
injective since it shifts within each original segment. Each
retained site through $CX$ maps into $R_C(H)$. Hence at these
times the number of distinct targets through $CX$ is at most
$$
 |R_C(H)|+H|R_D(H)|\ll_{C,D} X^{24/25}.
$$
Together this gives $O_{C,D,u}(X^{24/25})$ distinct targets
in $[uX,CX]$ over all times at least $L$.

## Uniformity in the number of returns

For $k$ returns from $B$ taking $h\le L$ steps to $y>c_0X$ we have
$c_0X<y\le(5/2)X3^k2^{-h}$. The first $h$ parity bits give at
most $2X2^{-h}$ starts per list. Multiply by
$\sqrt{5/(2c_0)}\sqrt{3^k2^{-h}}\ge1$ and sum over all positive
gaps. The count is at most
$$
 2\sqrt{5/(2c_0)}X
 \left(\sqrt3\sum_{g\ge1}2^{-3g/2}\right)^k
 =2\sqrt{5/(2c_0)}X\rho^k.
$$
For fixed $k\ge4$ every new site in $I_{k+1}\setminus I_k$
lies above $c_0X$ and below $2(3/2)^{k+1}X$. Apply the late
bound with $u=c_0$, $D=3/2$, and this fixed upper multiple.
Divide by $X$ and take the limit. The late term vanishes and
the early bound has a constant independent of $k$. Thus
$$
 0\le d_{k+1}(c)-d_k(c)\le a_k\le2\sqrt{5/(2c_0)}\rho^k.
$$
Summing the geometric bound gives a computable uniform limit
$d_\infty$ with error $O(\rho^n)$ on the whole half-line.

Take $m=\lfloor3L/5\rfloor$, at least four for large $X$.
Use the finite estimate at $\min(m,n)$. For $n>m$, including
infinity, the early visits from $k=m$ onwards and the profile
tail cost $O(X\rho^m)$. The remaining new sites through $CX$
lie above $c_0X$ and cost $O_C(X^{24/25})$ by the late bound
(there are none if $C\le c_0$). Since $3^5<2^8$ and
$\rho^{13}<1/2$,
$$
 \frac35\log_2 3<\frac{24}{25},\qquad
 1+\frac35\log_2\rho<\frac{62}{65}<\frac{24}{25}.
$$
Thus $m^2 3^m+X\rho^m=O(X^{24/25})$, proving uniformity.

## Components

A finite graph with outdegree at most one has one sink or one
directed cycle per weak component, by following the unique
successors. At finite depth the vertices are $I_{n+1}$, and
the sinks are $I_{n+1}\setminus I_n$. This gives the exact
difference $M_n(X,c)-M_{n+1}(X,c)$ for sinks through $cX$.
The finite estimates without a cutoff give $a_nX+O(n^2 3^n)$
sinks in total.

Starts with all $n$ gaps one give distinct sinks.
Indeed $S^nx+1=(3/2)^n(x+1)$, whereas any shorter arrival
from $v\in B$ would force $v+1\ge(3/2)(x+1)$ since
$Sz+1\le(3/2)(z+1)$, impossible in the band. A gap of one
requires and suffices that $4$ divide $z+1$, and then the
valuation of $z+1$ drops by one at the return. Thus the starts
in question are exactly the units $x\equiv-1\pmod{2^{n+1}}$
in the band. They number $X/(6\cdot2^n)+O(1)$ by excluding
multiples of three. Taking the limit at fixed $n$ proves the
lower bound on $a_n$.

We count weak components at all heights, both for a finite
number of arrows per start and for the graph of entire paths.
Equal $T^H$ images imply a meeting of full paths at a later
odd site. Every start in a finite component containing a cycle
eventually runs on that cycle, and distinct cycles cannot meet.
Thus $|R_{3/2}(H)|$ bounds the cyclic components at finite
depth and all components at infinite depth. For $n\le m$ the
sink estimate and this cycle bound give the required total.
At depth $m$ it is $O(X^{24/25})$ since $a_m\ll\rho^m$.
The count cannot increase with depth, since all old edges
persist and every component contains a start. For $n>m$
also $a_n X=O(X^{24/25})$, proving the uniform error.

## A uniform bound on late inverse words

Write $F_n(t)=t/3-d_n(t)$, $F=F_\infty$, and $t_0=9/128$.

### Densities at a fixed ratio

At finite depth $n$, test an odd unit target residue modulo
$2\cdot3^n$. A word of $k<n$ positive gaps with sum $h$
is admitted when the inverse steps $(2^g z-1)/3$, read from
the last gap back, give integral units. This is constant on the
class since an ancestor $j\le k$ steps back shifts by a multiple
of $2\cdot3^{n-j}$ under a shift by the modulus. Include the
empty word with $(k,h)=(0,0)$. At ratio $t>0$ an ideal visit
is an admitted word with
$$
 t\in J_{k,h}=[3^k2^{-h},3^{k+1}2^{-h-1}).
$$
Write $f_n(t)$ for the proportion of unit residues with no ideal
visit. Lifting the modulus shows $0\le f_{n+1}(t)\le f_n(t)$.

Each word has admitted proportion $3^{-k}$. Indeed, the exact
forward expression is $2^hy=3^kx+D$ with $D$ fixed by the word.
The source condition specifies the two lifts of
$2^hy\equiv D\pmod{3^k}$ modulo $3^{k+1}$ for which $x$ is
prime to three. The congruence modulo $3$ in the last step
forces $y$ to be a unit at three. Divisibility at each earlier
step follows by successive reduction, and the integral inverse
parents of positive odd targets are positive odd. Each intermediate
image is prime to three. Thus exactly two of the $2\cdot3^k$
unit classes modulo $2\cdot3^{k+1}$ qualify. The empty word
has proportion one.

For fixed $0<u<v$ only finitely many durations at each finite
depth can reach $[uX,vX]$, by $2^h y\le4^kx$. Translations
of the ideal intervals by the fixed forward offsets change
only $O(1)$ targets for each word. Counting the finite residue
classes first therefore gives
$$
 F_n(v)-F_n(u)=\frac13\int_u^v f_n(t)\,dt.
$$
The factor $1/3$ is the density of the units.

### Uniform slopes and their jumps

Each interval meeting $[u,\infty)$ satisfies $3^k2^{-h}>2u/3$.
For its word $(g_1,\ldots,g_k)$,
$$
 3^{-k}\le
 \left(\frac3{2u}\right)^{3/2}
 \prod_{i=1}^k\left(\sqrt3\,2^{-3g_i/2}\right).
$$
The sum of the products over all words of length $k$ is
$\rho^k$, where $\rho=\sqrt3/(2\sqrt2-1)<1$. Thus $f_n$
converges uniformly on $[u,\infty)$ to $f$ with error at most
$(3/(2u))^{3/2}\rho^n/(1-\rho)$. The finite functions are
right-continuous step functions with left limits on this range.
The uniform limit has the same one-sided continuity properties.
Passing to the limit in the integral gives
$$
 F(v)-F(u)=\frac13\int_u^v f(t)\,dt,\qquad
 F'_+(t)=f(t)/3,\qquad F'_-(t)=f(t-)/3.
$$

For a finite step function the jump at a point in $(u,\infty)$
has absolute value at most the sum of $3^{-k}$ for all words
with an endpoint there. Indeed, a residue can change its status
only when at least one such word is admitted. The sum of these
majorants over all endpoints and all lengths is at most
$2(3/(2u))^{3/2}/(1-\rho)$. The one-sided values of $f_n$
converge to those of $f$. Passing to the limit in the sum of
finite jumps using this summable majorant yields
$$
 f(v)-f(u)=\sum_{u<t\le v}\big(f(t)-f(t-)\big).
$$
The series converges absolutely. This also locates every
possible discontinuity at a word endpoint. The initial coverage
through $2^{-38}X$ gives $F_n=0$ there for $n\ge4$, hence
$f_n=0$ on $(0,2^{-38})$ by right continuity and the integral
identity. Thus one may take $u=2^{-39}$ to obtain a bound
on the total variation over the entire positive half-line.

At the right endpoint of any ideal interval the word is absent
from the right test and present in the left test. At its left
endpoint it is present in the right test and absent from the
left test. All other words have the same test on both sides.
Different words can have the same $(k,h)$. Unique factorization
gives at most one pair $(k,h)$ with a given upper endpoint and
at most one with that lower endpoint. When the upper pair exists,
the lower pair is $(k+1,h+1)$, if available at the depth in
question. At a simultaneous endpoint first discard all residues
hit in the interior by any word. Among the remaining residues
let $A$ be the set hit by at least one upper-endpoint word and
$B$ the set hit by at least one lower-endpoint word. Then
$f_n(t)-f_n(t-)$ is the difference of the proportions of
$A\setminus B$ and $B\setminus A$, in that order, relative to
all residues. This takes account of every overlap.

For actual moving cutoffs with $y/X\to t$, write
$\Delta=y-tX$. If a word of forward offset $\epsilon$ has
lower endpoint $t$, its exact band test eventually requires
and suffices that $\Delta\ge\epsilon$. If it has upper endpoint
$t$, the test is $\Delta<\epsilon$. These rules apply separately
to each admitted word, including when $\Delta=\epsilon$.

## Conditioning on the last ten gaps

Fix $e=10$, $q=3^e$ and $U=2q/3$. A unit class modulo $2q$
is indexed by its invertible residue $a$ modulo $q$. Call a
word a short hit at $t$ on $a$ if it has fewer than $e$ gaps,
is admitted on that class, and its ideal interval contains $t$.
By the finite image argument, admission for such a word holds
on the whole class or nowhere on it.

For $k\ge e$ a word of $k$ gaps, of duration $h$, fixes its
terminal $a$, since the forward formula erases the input
modulo $q$. Its admitted proportion conditional on that $a$
is $U3^{-k}$ by the count for a word in the slope argument.
In particular, prepending $d$ gaps to a fixed suffix of $e$
gaps preserves its terminal $a$. The cost in conditional
proportion of the whole word is $U3^{-e-d}$. This counts all
initial units for the whole word afresh.

For a suffix of duration $s$, the initial inverse ratio is
$z=2^s t/3^e$. Read further gaps backwards. Each gap $g$
multiplies the ratio by $2^g/3$. Stop upon first reaching
$[1,3/2)$, including at the root. At a fixed finite return
depth it suffices to count words stopping in this way. If
a longer word is admitted, all its suffixes are admitted,
so an earlier stop already gives an ideal hit.

Give an edge of gap $g$ weight $3/4^g$. The weights out of
a vertex sum to one. No stopped word properly extends another,
so the sum of their product weights is at most one, first
at any finite depth and then in the limit. For $d$ further
gaps of duration $w$ stopping at $z'=2^w z/3^d$,
$$
 3^{-d}=(z'/z)^2\,3^d4^{-w}\le\frac9{4z^2}\,3^d4^{-w}.
$$
Thus the sum of the conditional costs for this suffix is at
most $U3^{-e}\cdot9/(4z^2)$.

Let $D_s(a)$ be the number of suffixes of $e$ gaps of duration
$s$ ending at $a$. Since $D_s(a)\le2^{s-1}$, the tail of
$\sum_s D_s(a)4^{-s}$ after $s=48$ is at most $2^{-49}$.
Summing the preceding estimate over suffixes bounds their
conditional union by $C_a/t^2$ where
$$
 C_a=\frac{9qU}{4}\left(\sum_{s=e}^{48}D_s(a)4^{-s}+2^{-49}\right).
$$
Set $G_a(t)=0$ if there is a short hit on $a$ at $t$, and
$G_a(t)=(1-C_a/t^2)_+$ otherwise, where $x_+=\max(x,0)$.
The argument gives
$$
 f_n(t)\ \ge\ G(t)=U^{-1}\sum_aG_a(t)
$$
at each finite depth, and on passing to the limit $f(t)\ge G(t)$.
The bounds also hold before averaging on any fixed class, using
$G_a$. They apply pointwise to the ideal tests.

### The forty cells

For $0\le k\le e$ use $m_k=\min(3^{k+1},q)$. Count words of
$k$ gaps of duration $h$ and a choice of initial digit one
or two modulo three, grouped by terminal residue modulo $m_k$.
Start with both digits at $(k,h)=(0,0)$. Each longer word
either extends its last gap by one, halving the former terminal,
or appends a new gap one, sending the former terminal $a$ to
$(3a+1)/2$. The first operation uses the row at $(k,h-1)$,
the second at $(k-1,h-1)$. This suffices since $m_k$ divides
$3m_{k-1}$. For $k<e$ the support gives exactly the admitted
classes modulo $m_k$. At $k=e$ the two digits give the same
output, so divide that row by two to obtain $D_h$.

Only $h\le48$ is needed for short hits in $[t_0,1)$ since
$24\cdot3^9<2^{48}$. Cut this range at the short interval
endpoints and at the lower edges of the table in the statement.
There are forty half-open cells. Within $[v,w)$ the short hits
are constant and each other contribution is nondecreasing.
Thus $G(v)$ bounds the local fractions from below. To integrate,
for every class with no short hit on this cell use
$$
 \int_v^w (1-C_a/t^2)_+\,dt
 \ \ge\ \left(\int_v^w(1-C_a/t^2)\,dt\right)_+
 =(w-v)(1-C_a/(vw))_+.
$$
The [calculation](evidence/main.py) checks for each lower edge
$b$ that the minimum of $G(v)$ over $v\ge b$ exceeds $r$ and
that the integrated lower bound, summed over those cells and
divided by $3U$, exceeds $s$. The fixed positive margin on the
minimum passes to the right derivatives on $[b,1)$ and the left
derivatives on $(b,1]$. On an interval $J$ as in the statement
the counting error $O(X^{24/25})$ is $o(X|J|)$, and the number
of units is $X|J|/3+O(1)$. This proves both omission bounds.

## The cutoff at equality

For an odd target $y$, $X=(128y-5)/9$ is integral precisely on
$y\equiv7\pmod{18}$. At $t_0$ the upper endpoint pair is $(1,6)$
and the lower one is $(2,7)$. In the right test the former
is absent and the latter is present wherever admitted. The
actual source for $(1,6)$ would be $(64y-1)/3=3X/2+1/2$,
outside the band. For $(2,7)$ with first gap $g$ it is
$X+(2-2^g)/9$. Two has order six modulo nine, so the only
integral possibility among $1\le g\le6$ is $g=1$. This gives
$x=X$, a unit exactly off $7\bmod54$ in this progression.
In that case the intermediate site $(64y-1)/3$ is an odd unit
and the two gaps are $1,6$. Thus on this progression both
endpoint tests agree with the right tests.

For $1\le k\le9$ we have $h\le2k+4$ by $2^h y\le4^k x$
and $x<64y/3$. If $h_i$ is the duration of the first $i$ gaps,
then $h_0=0$ and $i\le h_i\le h-k+i$. Thus in
$2^h y=3^k x+D$ we have
$$
 3^k-2^k\le D=\sum_{i=0}^{k-1}3^{k-1-i}2^{h_i}
 \le3^{k-1}+2^{h-k+1}(3^{k-1}-2^{k-1}).
$$
For $y\ge223$ compare the resulting affine bounds for $x$
with the band by their slopes and their values at 223.
Apart from the two endpoint pairs the checker finds only
$(3,9),(5,12),(7,15),(8,17)$ can meet the band. For each of
these pairs the full range of possible $x$ lies in the band.
The four targets $7,61,115,169$ in $7\bmod54$ below 223 are
reached from $131,1025,2179,3203$ respectively in at most
five returns.

For $I_7$, testing the admission of $(3,9)$ and $(5,12)$ on
the 27 classes of $7\bmod54$ modulo 1458 leaves exactly the
five rows of the table. For $I_9$, adding $(7,15)$ and $(8,17)$
on the 27 lifts of each row modulo $2\cdot3^9$ gives the
stated numbers $j$. This proves the exact counts. Moreover,
among all $13122$ unit classes modulo $2\cdot3^9$ the ideal
right test leaves only 97 classes, all in $7\bmod18$. The
left test includes $(1,6)$ and omits $(2,7)$. It leaves the
odd lifts of $7061,7790$ modulo $3^9$. Lifting each survivor
three ways at each new depth and checking the words with
lower endpoint strictly below $t_0$ and upper endpoint at
least $t_0$ leaves $6,2,6,2,0$ survivors respectively at
$k=9,10,11,12,13$. This gives $F'_-(t_0)=0$.

### Passing to infinite time on the progression

For fixed finite depth all nonendpoint comparisons are
eventually their ideal tests. Indeed the possible durations
are bounded, and the affine inequalities at every other pair
have strict leading comparisons. Thus the missed proportion
$\delta_n$ on the progression exists and is its conditional
proportion in the right test. For $n\ge9$ the restriction
of all right survivors to this progression persists, whence
$f_n(t_0)=\delta_n/6$.

On a dyadic block $W\le y<2W$ pool the starts through $43W$.
The two-block bound at scale $W$ counts $O(W^{24/25})$
distinct targets in this block at times at least
$\lfloor\log_2 W\rfloor$. For shorter times $h$ a list of $k$
returns has at most $44W2^{-h}$ starts and can contribute
only if $3^k2^{-h}\ge1/44$, by the parity formula.
Multiplying by $\sqrt{44}\sqrt{3^k2^{-h}}\ge1$ and summing
as in the early-visit estimate over $k\ge n$ bounds the
remaining late targets by $O(W\rho^n)$. Summing dyadically
through $Z$ gives discrepancy $O(Z^{24/25}+Z\rho^n)$.
Restrict to the progression or to any of its five indicated
classes. Divide by the size of the fixed progression, let $Z$
tend to infinity, then let $n$ grow. This gives the respective
natural densities and
$$
 \delta=\lim_n\delta_n,\qquad F'_+(t_0)=\delta/18 .
$$

No ideal interval for $k=9$ contains $t_0$. Each exceptional
class modulo 1458 has 81 lifts modulo $2q$, with exactly $3j$
short hits in the right test. The checker verifies that the
average of $G_a(t_0)$ on these 81 lifts exceeds the stated
lower bound on that class. The sum of the five unrounded
averages divided by 81 exceeds $1/31$. These lower bounds
hold at all finite depths in the ideal test and hence in the
limit on the equality line. The $97$ survivors out of $2187$
classes on $7\bmod18$ at $I_9$ give the upper bound.

### Short intervals at a rational slope

The same estimate gives a rate at every fixed positive rational
$c=a/b$. Put $\sigma=-\log(\rho)/\log 3>0$. If an endpoint
$3^k/2^h$ or $3^{k+1}/2^{h+1}$ is in $[c/2,2c]$ and differs from
$c$, it differs by at least $c/(6b3^k)$. This follows by clearing
the denominators and using the lower bound $c/2$ on the endpoint.
Hence at distance at most $\epsilon$ from $c$ only words with
$k\ge\log_3(c/(6b\epsilon))$ can have an endpoint other than $c$.
The bound on the sum of their contributions gives
$$
 F(c\pm\epsilon)=F(c)\pm\epsilon F'_\pm(c)
                    +O_c(\epsilon^{1+\sigma}).
$$
Here the upper sign uses the right derivative and the lower sign
the left derivative. In particular let $H=H(X)>0$ with $H=o(X)$.
The number of units in $(9X/128,9X/128+H]$ missed at all dates is
$$
 \frac{\delta}{18} H+O\bigl(H(H/X)^\sigma+X^{24/25}\bigr).
$$
This gives an asymptotic equivalent whenever $H/X^{24/25}$ tends
to infinity.
