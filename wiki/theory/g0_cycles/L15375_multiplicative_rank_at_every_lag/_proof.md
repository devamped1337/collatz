---
name: theory/g0_cycles/L15375_multiplicative_rank_at_every_lag/_proof
desc: |
  Pack repeated prime powers at their full exponents. On a
  short interval, relations between changes of ratio give
  vanishing two by two determinants. Binary valuations then
  separate subset products. A window at the maximum gives a
  bound even at small denominator.
tags: []
sources: []
created: 2026-12-27T09:20:15Z
updated: 2026-12-27T09:20:15Z
---

# theory/g0_cycles/L15375_multiplicative_rank_at_every_lag/_proof

***

We prove [[theory/g0_cycles/L15375_multiplicative_rank_at_every_lag/_index|L15375]].
Only the last application to small excess needs the input
[[theory/g0_cycles/L15373_lag_excess_and_denominators/_index|L15373(b)]].
First we count the valuation vectors at selected primes without
using any height bound. We then count products on intervals
short compared with the logarithm of the denominator or of
the sites. All logarithms except $\ln$ are binary.

## 1. Labels and projections

Extend the gaps periodically. Put $A_0=0$, $A_{i+1}=A_i+g_i$,
and $d=2^S-3^p$. Iterating the affine rule for one period
gives the unique solution
$$
 x_i=N_i/d,\qquad
 N_i=\sum_{j=0}^{p-1}3^{p-1-j}2^{A_{i+j}-A_i}.
$$
Here $d\ne0$ is prime to six. The first and last terms show
that $N_i$ is odd and prime to three. Since
$2^{g_i}N_{i+1}=3N_i+d$, the gcd with $d$ is constant. Thus
$Q=|d|/\gcd(d,N_0)$ works at every date and the signed integers
$X_i=Qx_i$ are prime to $6Q$. Equality of two numerators would
give equal outgoing gaps by $g_i=v_2(3X_i+Q)$ and then equality
of the entire future. Primitivity excludes this.

The common sign gives $M\ge p$ by distinctness. Also
$M\le p3^p2^S$, so $H\le5p$. We have
$$
 Y<2p,\qquad Y\le H+1.                                      \tag{1}
$$
The first bound uses $Q\le|d|$. For the second it suffices
that $\max |x_i|\ge1$. If the labels are positive and all
below one, every $3+1/x_i$ exceeds four, but their product
is $2^S\le4^p$. At negative labels a smallest magnitude $u$
satisfies $3u-1\ge2u$.

For any finite set of values in the coset $\mathcal A$, their
valuation vectors can be distinguished on at most $r$ primes.
In fact, differences span a space of dimension at most $r$.
A basis matrix has a nonsingular minor of that dimension.
Projection to its prime coordinates is injective on the
difference space. For products in a subgroup we can use the
same argument on the linear span itself. Unique factorization
makes all these tests exact.

## 2. Counting site records without a height bound

Here we prove (d) and the bounds with $F$ in (a). On the lap
allow one row $(x_i)$ or two rows $x_i,y_i=x_{i+l}$. In (d)
take the given row or rows, with $Q=1$. On each row measure
distance by cumulative gaps. Use the circle of length $S$ on
a lap and the interval of total gap length at most $Cp$ on
a finite row. Constants in this section may depend on $C$ in
the finite setting.

If $r>L^2$ the bounds with $F$ follow from the count $p$. Otherwise
fix at most $r$ primes greater than three. Below we choose this
list by projection. At each date record the valuations of the
absolute numerator on the list. We show that outside
$O(p(r+1)/F)$ dates on each row, at most $2^{L/16}$ different
records occur.

### Repeated prime powers

Between successive odd sites insert the intervening even
departures. With signed numerators the shortcut rule is
$X\mapsto(3X+Q)/2$ at an odd input and $X\mapsto X/2$ at an
even input. A length-$t$ word with $k$ odd departures gives
$$
 2^t X_{\rm end}=3^k X_{\rm start}+Q C_t.
$$
The bits determine $C_t$. Start with $C_0=0$. A zero leaves
the correction unchanged and a one gives $3C_t+2^t$. Induction
gives $C_t\le3^t-2^t$, with $C_t>0$ on a nonempty word starting
at an odd site.

For a listed prime $q$ with $a=v_q(|X_i|)>0$, let $\tau_i(q)$
be the least distance to a different date with valuation at
least $a$, or infinity if none exists. At distance $t$ this
forces $q^a\mid C_t$ by taking the intervening word in its
forward direction and using $q\nmid Q$. For $1\le b=o(p)$,
$$
 \#\{i:q\mid X_i,\ \tau_i(q)>b\}\ll p/b.                    \tag{2}
$$
Two such dates within distance $b$ would give a witness to
the lesser or equal valuation. This proves the bound by
spacing. Always use the original row for witnesses.

Taking $b=L^3$ discards $O(rp/L^3)$ dates and leaves each
recorded valuation at most $L^3$. Indeed $q\ge5$ and an
available correction has size below $3^{L^3}$. No bound on
the sizes of the sites has entered.

### The cost of a record

For a fixed history of $b$ departure bits on either side of
an odd date, at most $2b$ positive corrections are possible
between the center and a witness at distance at most $b$.
Include all forward words to the center starting at a one,
and all nonempty prefixes to the right. This gives a list
of possible pairs $(q,a)$ with $q^a$ dividing a correction.
Even allowing all primes, its size is
$$
                         O(b^2/\log(2b)).                    \tag{3}
$$
For $q>b$ sum the logarithms of the corrections and divide by
$\log b$ when $b\ge2$. Each prime $q\le b$ has $O(b)$ possible
exponents. To see that there are $O(b/\log(2b))$ such primes,
the primes between $2^{j-1}$ and $2^j$, excluding the left
endpoint, divide $\binom{2^j}{2^{j-1}}\le2^{2^j}$. Thus for
$j\ge2$ there are at most $2^j/(j-1)$ in that interval.
Sum up to $\lceil\log b\rceil$, bounding the lower half of
the intervals trivially. This proves (3).

Fix a small absolute $c>0$. Put
$$
 h=\lfloor c\sqrt{L\log L}\rfloor,\quad
 s_*=\lceil2\log\log L\rceil,\quad W=2^{s_*}h.
$$
We have $W=o(L)$ and $Lh\asymp F$. On finite paths omit the
first and last $W+1$ odd sites, so the history of $2W$ bits
is available. These omissions cost $o(p/F)$ dates.

For each positive valuation with $\tau_i(q)\le W$ choose the
first list (3) at radius $2^s h$ reaching a witness, using
the least $0\le s\le s_*$ with $\tau_i(q)\le2^s h$. Charge
zero at $s=0$ and $4(s+1)$ at $s\ge1$. Use a separate list of
at most $rL^3\le L^5$ pairs for $\tau_i(q)>W$, charging
$40\lceil\log L\rceil$ per pair. This last list uses the
valuation cutoff already proved. Empty coordinates cost zero.
The selections recover the record. By (2) the sum of their
costs over retained dates is at most a constant times
$$
 rp\left(\sum_{s=1}^{s_*}\frac{s+1}{2^{s-1}h}
              +\frac{\log L}{W}\right)\ll rp/h.
$$
Omit costs greater than $L/64$, losing $O(rp/F)$ dates.

For a fixed history sum $2^{-w}$ over selections of total
cost $w$, allowing even inconsistent ones. Each candidate
of cost $u$ contributes a factor $1+2^{-u}$. By (3) and
$\log(1+t)\le2t$ for $t\ge0$, the logarithm of the total is
at most
$$
 C_0\frac{h^2}{\log(2h)}
 \left(1+\sum_{s\ge1}4^s2^{-4(s+1)}\right)+2L^{-35}
$$
for an absolute $C_0$. Choose $c$ so this is at most $L/64$
eventually, using $h^2/(L\log(2h))\to2c^2$.
Each retained selection contributes at least $2^{-L/64}$,
and $2W\le L/64$ eventually. Even including the history there
are at most $2^{L/16}$ records, as claimed.

### Recovering a date

Choose the prime list once for the family of observed coset
members, after trimming the finite boundaries and before any
other omissions. In the site problem these are $|x_i|$. In
the pair problem use every $z_i=y_i/x_i$ in the coset and
the same pivots for both rows. All these values are units at
two and three. On a finite path this uses the incoming odd
equation past the initial date. The primes in the projection
can therefore be chosen above three. Site valuations differ
from numerator valuations by a fixed vector. Ratio valuations
are obtained by subtraction.

A site record now determines the site on a hit, hence the
date. For an edge with both ratios in the coset use four
records to recover $z_i,z_{i+1}$. Discard edges incident to
any omitted site, and those with either gap greater than
$L^3$. The gap budget costs $O(p/L^3)$ further edges. With
$d_i=g_i-g'_i$ the difference of the two gaps, put
$$
 w=2^{-d_i}z_{i+1}=\frac{3z_i x_i+1}{3x_i+1}.
$$
Then
$$
                   x_i=\frac{1-w}{3(w-z_i)}.                 \tag{4}
$$
Indeed $z_i\ne1$ since corresponding sites differ. Thus
$w\ne z_i$. There are only $O(L^3)$ choices of $d_i$. This
bounds the surviving edges by $O(L^3 2^{L/4})=o(p/F)$, and
the count for sites is even smaller. Including all omitted
dates gives the two required bounds with $F$.

## 3. Products of changes in ratio

From now on use two rows on the same lap, the second obtained
from the first by the given shift. Start the indices again at
zero on a block of $n\ge1$ edges. Write $A_i,B_i$ for cumulative
gaps from its start, $x=x_0$, $y=y_0$, and $T=1+A_n+B_n$.
For $0\le i\le n$ put
$$
 \begin{aligned}
 a_i&=2^{A_i}/3^i,& u_i&=\sum_{t<i}a_t/3,\\
 b_i&=2^{B_i}/3^i,& v_i&=\sum_{t<i}b_t/3.
 \end{aligned}
$$
The sums begin at zero. Iteration gives
$$
 x_i=(x+u_i)/a_i,\qquad y_i=(y+v_i)/b_i.
$$
For $0\le i<n$ use the positive rational
$$
 w_i=\frac{1+1/(3x_i)}{1+1/(3y_i)}
     =2^{g_i-g'_i}\frac{z_i}{z_{i+1}}.                        \tag{5}
$$

**Block lemma.** Suppose
$$
              Q>2^{100T}\quad\text{or}\quad
              \min(|x|,|y|)>2^{100T}.                         \tag{6}
$$
For any set $J$ of edges in this block there is $J'\subseteq J$
with $|J'|\ge |J|/4$ on which all $2^{|J'|}$ subset products
of the $w_i$ are distinct.

A collision is a nonzero row $(e_i)$ with entries in
$\{0,1,-1\}$ such that $\prod w_i^{e_i}=1$. We first show
how two linear restrictions on collisions prove the lemma.
Then we derive these restrictions separately under each
hypothesis in (6).

### Two lines and the binary valuations

**First restriction.** All vectors
$$
               \left(\sum e_i a_i,\sum e_i b_i\right)         \tag{7}
$$
from collisions supported on $J$ lie on one line through
zero. Both entries are nonzero. In fact for the first
nonzero index $j$ their binary valuations are $A_j,B_j$,
respectively, since the least valuation is unique in each sum.
Thus, if there is a collision, the difference $d_0=A_j-B_j$
is the same for every such first index. Take
$$
 I=\{i\in J:A_i-B_i=d_0\},\qquad c=2^{d_0},\qquad
 E_i=c v_i-u_i .
$$
There is no collision supported on $J\setminus I$.

**Second restriction.** For collisions supported on $I$,
the vectors
$$
               \left(\sum e_i b_i,\sum e_i b_i E_i\right)     \tag{8}
$$
lie on one line through zero. If such a collision exists,
the first entry is nonzero. Thus for a fixed rational
$\lambda$ all of them satisfy
$$
                     \sum e_i b_i(E_i-\lambda)=0.            \tag{9}
$$
We will also show that there is no collision supported on
$\{i\in I:E_i=\lambda\}$.

If one of the two families of collisions is empty we have
already partitioned $J$ into at most two sets free of
collisions. Otherwise take $i<j$ in $I$. We have
$$
 E_i=E_j\quad\text{or}\quad
          A_i<v_2(E_j-E_i)<A_j.                              \tag{10}
$$
Indeed the difference sums $(c b_t-a_t)/3$ over $i\le t<j$.
The first term is zero. At the first $t$ with
$B_t+d_0\ne A_t$ the valuation is $\min(B_t+d_0,A_t)$.
All later terms have higher valuation since both lists
increase strictly. This proves (10).

For $E_i\ne\lambda$ write $k_i=v_2(E_i-\lambda)$.
If $k_i<A_i$ then at every later index in $I$ the same
finite valuation persists, by (10). On this suffix
$B_i+k_i$ increases strictly. At the other indices with
$E_i\ne\lambda$, the $k_i$ are nondecreasing. Indeed for
$i<j$ there with $E_i\ne E_j$ we have
$k_i=v_2(E_j-E_i)<A_j\le k_j$. Equal values of $E$ give
equal $k$. Thus $B_i+k_i$ again increases strictly. Neither
of these two lists admits a collision by the unique lowest
valuation in (9). Together with $J\setminus I$ and the set
$E_i=\lambda$ in $I$ this gives at most four classes. A
largest class proves the lemma.

### Size bounds common to both arguments

The four quantities $a_i,b_i,u_i,v_i$ have modulus at most
$2^T$, using the geometric sum of $3^{-t-1}$ in the last
two. Their denominators divide $3^n$. As $|d_0|\le T$ we
have $|E_i|\le2^{2T+1}$. Each entry in (7) and (8) has
modulus at most $2^{5T}$ and denominator dividing
$2^T3^{2n}<2^{5T}$. Thus a nonzero determinant of two vectors
of the same type has modulus at least $2^{-10T}$. After
clearing the common denominator in each row its modulus
is less than $2^{22T}$.

### When the denominator is large

Let $X=Qx$ and $Z=Qy$. We reduce rationals modulo $Q$ only
when their denominators are prime to $Q$. In particular two
and three are units. We have the exact identities
$$
 \begin{aligned}
 w_i&=1+Q D_i/P_i,\\
 D_i&=a_i Z-b_i X+Q(a_i v_i-b_i u_i),\\
 P_i&=(X+Q u_i)(3(Z+Q v_i)+Q b_i)\\
    &\equiv 3XZ\pmod Q.
 \end{aligned}                                               \tag{11}
$$
The last residue is a unit. For a collision expand the
difference between the products over $e_i=1$ and $e_i=-1$.
After division by $Q$ all terms with at least two increments
vanish modulo $Q$. Multiplying by $3XZ$ shows that the
vectors (7) annihilate $(Z,-X)$ modulo $Q$. Hence the
determinant of any two such rows vanishes modulo $Q$. Its
cleared size is below $Q$ by (6), proving the first restriction.

On $I$ put $\Delta=cZ-X$. Then
$$
             D_i=b_i(\Delta+Q E_i).
$$
Take $g=\gcd(2^{|d_0|}\Delta,Q)$. Now $D_i/g$ has denominator
prime to $Q$. For a collision on $I$ divide the same expansion
by $Qg$ before reducing. A term of degree $k\ge2$ in either
product becomes $(Qg)^{k-1}\prod_i ((D_i/g)/P_i)$ over the
indices of that term. All denominators are prime to $Q$, so
this vanishes modulo $Q$. The linear terms give the scalar
product of (8) with
$$
                       (\Delta/g,Q/g)
$$
equal to zero modulo $Q$ after multiplication by $3XZ$.
For each prime power exactly dividing $Q$ at least one of
the two coordinates is a unit at its prime, also when
$\Delta=0$. Therefore the determinants vanish modulo every
such power and hence modulo $Q$. The size bound proves the
second restriction.

On the subset with $E_i=\lambda$, write $C=\Delta+Q\lambda$.
If this subset is nonempty, $C$ has denominator prime to $Q$
and is nonzero since $x_i\ne y_i$ makes $w_i\ne1$. A collision
on it would have $D_i=b_i C$ at all its indices. Divide the
expanded difference by the common factor $QC$ in the rationals
before reducing. All higher terms still carry a factor $Q$.
This gives $\sum e_i b_i=0\bmod Q$ without requiring $C$ to
be a unit. The sum is nonzero by its earliest index, and its
cleared size is below $Q$, a contradiction.

### When both real magnitudes are large

Set $m=\min(|x|,|y|)>2^{100T}$. We claim
$$
 \begin{aligned}
  3xy\ln w_i&=(a_i y-b_i x+a_i v_i-b_i u_i)(1+\theta_i),\\
  |\theta_i|&\le2^{6T}/m.
 \end{aligned}                                               \tag{12}
$$
Indeed $w_i-1$ has the first factor on the right as numerator
over $(x+u_i)(3(y+v_i)+b_i)$. After removing $x$ and $3y$
the two reciprocal factors differ from one by at most
$4\cdot2^T/m$ each. Also $|w_i-1|\le8\cdot2^T/m$. Use
$|\ln(1+t)/t-1|\le2|t|$ for $0<|t|\le1/2$ and multiply
the three factors. This gives (12) since $T\ge3$.

For a collision the sum against $e_i$ on the left is zero.
In (7) the scalar product with $(y,-x)$ is therefore bounded
in modulus by
$$
                  2^{12T}\max(|x|,|y|)/m.
$$
This includes the sum of the terms $a_i v_i-b_i u_i$, each
of modulus at most $2^{2T+1}$. On $I$ the first factor on
the right of (12) is exactly $b_i(cy-x+E_i)$. Hence the
scalar product of (8) with $(cy-x,1)$ has modulus at most
$$
                     2^{12T}\max(|cy-x|,1)/m .
$$
Here we grouped the leading terms before estimating the
error, so the estimate also holds when $cy$ is close to $x$.

In either case divide the test vector by its largest absolute
coordinate. Eliminating the other coordinate with two rows
bounds the determinant by
$2\cdot2^{5T}2^{12T}/m\le2^{18T}/m$. This is below
$2^{-10T}$ and forces zero. Finally on $E_i=\lambda$ in
$I$ the common factor $cy-x+\lambda$ is nonzero since
$w_i\ne1$. Divide it out of (12) before summing against a
collision. This gives $|\sum e_i b_i|\le2^{12T}/m$, again
impossible by nonvanishing and the common denominator.
This finishes the proof of the block lemma.

## 4. Counting in terms of the common denominator

Suppose $z_i,z_{i+1}\in\mathcal A$ at each edge in $J$.
By (5), all the $w_i$ there belong to the group generated by
$\Gamma$ and 2, of rank at most $r+1$. Each prime valuation
of $w_i$ has modulus at most $2(H+1)+T$, using the numerator
ratios for $z_i$ and $z_{i+1}$. On a block satisfying (6)
the lemma and projection from Section 1 give
$$
 \frac{|J|}{4}
 \le (r+1)\log\big(1+2n(2(H+1)+T)\big).                       \tag{13}
$$
Indeed each projected valuation of a subset product is an
integer in the interval of radius $n(2(H+1)+T)$ about zero.

For the site count we need only the case $Q>2^{100T}$.
On any subset of the $n+1$ dates with $|x_i|\in\mathcal A$
record a subcollection by its cardinality and the product
of $a_i|x_i|$ on that subcollection. These records are
distinct. Otherwise the equality of cardinalities and the
common sign would give
$$
     \prod_{e_i=1}(X+Q u_i)=\prod_{e_i=-1}(X+Q u_i)
$$
for a nonzero row $e$ in $\{0,1,-1\}$ with zero sum, where
$X=Qx$. Expand, cancel constant terms, divide by $Q$, and
reduce modulo $Q$. Since $X$ is a unit, $\sum e_i u_i$
vanishes modulo $Q$. Its size after clearing $3^n$ is below
$Q$, so it is zero. Yet if $j$ is the first nonzero index,
$$
 \sum e_i u_i
 =\sum_{t=j}^{n-1}\frac{a_t}{3}\sum_{i>t}e_i
$$
has a unique term of least binary valuation at $t=j$,
with inner sum $-e_j$. This proves the assertion.

The products just counted use a group of rank at most $r+3$,
adjoining the coset representative and two and three.
Each factor has valuations bounded in modulus by
$H+1+Y+T$. If there are $k$ dates in the coset, projection
now gives
$$
 2^k\le(n+2)\big(1+2(n+1)(H+1+Y+T)\big)^{r+3}.             \tag{14}
$$

For large $Y$, partition the dates by the half-open intervals
of length $\lfloor Y/400\rfloor$ containing $A_i+B_i$, with
origin zero and indices $0\le i<p$. The total increase over
a lap is $2S\le4p$. Hence there are $O(1+p/Y)$ nonempty
intervals, with at most that many edges between intervals or
across the cut at zero. Each interval gives a block with
$T\le1+\lfloor Y/400\rfloor$ and $Q>2^{100T}$ eventually.
In a block with at least two sites, (13) and (14) bound both
counts by $O((r+1)\log(H+2))$ by (1) and $n<T$. Singletons
cost at most one. Since $Y<2p$, both total counts are
$$
                  O\big(p(r+1)\log(H+2)/Y\big).
$$
For bounded positive $Y$ use the trivial bound $p$, and for
$Y=0$ use Section 2 alone. Combining the two estimates proves
(a).

## 5. A block before the peak

Let $r$ now be the rank of all the ratios at a given nonzero
lag. Apply (a) to the subgroup they generate. All $p$ edges
are counted, so $r+1\gg R$. As $F$ tends to infinity, this
proves $r\gg R$. It remains to prove the term with $\sqrt H$
when $Y\le\sqrt H$.

Take $m=\lfloor H/8\rfloor$ consecutive edges ending at a
peak of $|X_i|$ in the first row. They fit in a lap by
$H\le5p$. Every site in that row on the interval has
$|x_i|\ge2^{4H/5}$ for large $H$. Indeed the terminal
magnitude is at least $2^{H-Y}$ and every step satisfies
$|x_{i+1}|+1\le2(|x_i|+1)$.

For a site $t$ put $P(t)=\log\max(1,|t|)$. Count the gap on
an edge from $t$ to $t'$ if both magnitudes are at least one.
Otherwise assign cost zero. In both cases the cost is at most
$$
                       2+P(t)-P(t').
$$
In the first case use $|3t+1|\le4|t|$. In the second use
$|t'|\le2\max(1,|t|)$. The combined cost over the two rows
is at most $4m+2(H+1)$.

Put $n=\lfloor\sqrt H/10^6\rfloor$. Partition into full
blocks of $2n$ edges and a remainder. Some full block costs
at most $128n$ since
$$
       \frac{4m+2(H+1)}{\lfloor m/(2n)\rfloor}
       =(40+o(1))n.
$$
Every first-row gap counts. The second row can pass through
very small magnitudes. We treat that possibility separately.

**Large second row.** If the second-row magnitude at each of
the first $n$ starting dates of the block exceeds $2^{10^5 n}$,
use its first $n-1$ edges. On these edges every gap counts.
Then $T\le1+128n$ and both initial magnitudes exceed $2^{100T}$
for large $H$. Use (13) for all $n-1$ edges, with $n-1$ in
place of $n$. This gives $r+1\gg n/\log(H+2)$.

**Small second row.** Otherwise start at one of those $n$
dates with $|y_i|\le2^{10^5 n}$. Take the next $n$ edges,
which are still in the chosen block. Restart all indices
and cumulative gaps at zero there. We have $A_n\le128n$
and throughout this shorter block
$$
                       |y_i|\le2^{10^5 n+n+2}.
$$
The latter follows by the same bound on growth as in the
first row. Suppose a collision of the $w_i$ exists. By (5),
$$
 \prod_{i<n}(1+1/(3x_i))^{e_i}
 =\prod_{i<n}(1+1/(3y_i))^{e_i}.                              \tag{15}
$$
The left side differs from one by at most $2^{-7H/10}$
eventually, since the logarithm has modulus $O(n2^{-4H/5})$.
Writing $Z_i=Qy_i$ gives factors $(3Z_i+Q)/(3Z_i)$ or their
reciprocals on the right. Thus its denominator is at most
$$
             2^{n(Y+10^5 n+n+6)}<2^{H/10}
$$
for large $H$ by the choices of $n$ and $Y\le\sqrt H$.
The only such rational within $2^{-7H/10}$ of one is one.

In the first row $|a_i|,|u_i|\le2^{128n}$, so
$$
 3x\ln(1+1/(3x_i))
     =a_i\left(1+O(2^{130n}/|x|)\right).
$$
This follows from $x_i=(x+u_i)/a_i$ by the logarithm estimate
used in (12). Since the first product in (15) is one,
$$
             \left|\sum e_i a_i\right|
             \ll n2^{260n-4H/5}.
$$
But the sum is nonzero by the earliest index and has
denominator dividing $3^n$. Its modulus is at least $3^{-n}$,
a contradiction.

Thus in this case all $2^n$ subset products are distinct.
Each gap in either row is at most $H+4$ since
$2^{g_i}|X_{i+1}|\le3M+Q$ and $Q\le M$. Therefore each prime
valuation in (5) has modulus at most $3H+6$ even for edges
whose second gap was uncounted. Projection as in (13) gives
$$
                n\le(r+1)\log(1+2n(3H+6)).
$$
Both cases give $r+1\gg\sqrt H/\log(H+2)$. As $H$ grows
with $p$, this proves (b).

## 6. Small excess

Under the strict gap strip and the excess bound of (c),
[[theory/g0_cycles/L15373_lag_excess_and_denominators/_index|L15373(b)]]
gives $Y\gg_B p^{33/100}$ for the common denominator used
here. This is the full denominator of the sites, before any
cancellation in a difference or ratio. Take $\Gamma$ generated
by the ratios at the endpoints of all the specified edges
and use $\mathcal A=\Gamma$ in (a). Their number gives
$$
 \delta p\ll p(r+1)/R,\qquad
 R\gg_B p^{33/100}/\log p
$$
since $H\le5p$. This proves (c) uniformly in the lag.
