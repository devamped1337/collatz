---
name: theory/g0_cycles/L16089_pair_spread_of_integer_cycles/_proof
desc: |
  The ordered powers of three force the pair weights. Compare
  sums at common returns to weight two. Exclude a persistent
  tie by a recurrence on the ranks, then count binary
  orientations by equal prefixes.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g0_cycles/L16089_pair_spread_of_integer_cycles/_proof

***

For [[theory/g0_cycles/L16089_pair_spread_of_integer_cycles/_index|the pair spread bound]]
we use L14485 and L14701(c). We first deduce the floor rule
from small spread. The rest of the proof contradicts the floor
rule alone. Logs are binary except $\ln$.

## 1. Ordering the powers of three

Use the notation of the [statement](_index.md). Put
$X=\max_i z_i$, $m_2=\min_i z_i$, and let $m$ be the least
site of the entire shortcut cycle. Direct calculation gives
$$
 4z_{i+1}=3^{w_i}z_i+C_i,\qquad
 \begin{array}{c|rrrr}
 z_i\bmod4&0&1&2&3\\ \hline
 w_i&0&1&1&2\\
 C_i&0&1&2&5
 \end{array} .
 \tag{3}
$$
All sites are prime to three since there is an odd step and
subsequent steps preserve this property. Thus the numbers
$3^k z_i$ for $k\in\mathbb Z$, $0\le i<N$ are distinct.

Suppose $X\le3m_2$. Equality is impossible by the same unit
condition. The increasing order of the numbers $3^k z_i$
therefore consists of successive groups of $N$ at each $k$.
The permutation
$$
 3^k z_i\longmapsto 3^{k-w_i}z_{i+1}
       =3^k(z_i+C_i/3^{w_i})/4
$$
preserves this order. In one group this follows from
$0\le C_i/3^{w_i}<1$ and integrality. At the boundary one
uses $X+1\le3m_2$. On integer ranks this permutation is a
translation. Its $N$-th power multiplies by $3^{-K}$, moving
back $NK$ places, so it translates by $-K$. Writing $r_i$
for the increasing rank of $z_i$ within its group, starting
at zero, gives
$$
 r_{i+1}=r_i-K+Nw_i .
$$
Start at $r_0=N-1$. Summing and requiring $0\le r_i<N$ gives
(1), as required.

## 2. Consequences of the floor rule

Assume (1). Put $b=\log N$, $\theta=\log 3$, $d=K-N$.
The $2N$ shortcuts counted here comprise one least lap for
even shortcut period and two for odd period. Write $K_0$
for the odd count in a least lap, so $K=K_0$ or $2K_0$.
By [[theory/g0_cycles/unit_support/L14485_twenty_odd_primes/_index|L14485]],
$m\ge2^{40}$ and $2N\ge17\,087\,915$, so $b>23$.
Multiplying the step ratios over the $2N$ steps gives
$$
 0<\Delta=2N-\theta K
 =\sum_{u\ \mathrm{odd\ departure}}\log(1+1/(3u))
 < K/(3m\ln2).
$$
Here departures count with multiplicity. Since
$84/53<\theta<65/41$ by integer powers, this implies
$$
 0.261<d/N<0.263.                                             \tag{4}
$$
In (1) the weights are therefore one and two. The product
of the multipliers $3^{w_i}/4$ on any arc of pairs is less
than three, since (1) extends periodically in the increments
and on $l$ pairs the weight is less than $lK/N+1$.
The site preceding $m$ is $2m$, since the odd branch increases
positive integers. Thus $m_2\le2m$. From the least pair start
to any other, every additive term is at most $5/4$ and is
multiplied by less than three. We obtain
$$
 X\le6m+4N.                                                  \tag{5}
$$

If $g=\gcd(d,N)>1$, starts $N/g$ pairs apart always have the
same weight. A nonzero integer difference of these starts
retains its strict sign at the next pair by (3), since the
carries differ by at most one. Equality contradicts distinctness.
Summing all differences around the lap now gives a contradiction.
Thus $g=1$. Define $Z_j=z_i$ when $j=id\bmod N$ with
$0\le j<N$. The rank moves by $d$ modulo $N$ and the weight
is two exactly at $N-d\le j<N$.

## 3. Common returns and carries

Fix an integer $1\le B\le N/32$. Take the integer interval
$I=\{j:N-d\le j<N-B\}$. At base rank $j\in I$, all offsets
$0\le a\le B$ have weight two. Compare two sums of $h$ terms
$Z_{j+a}$ each, with $1\le h\le4$ and repetitions allowed.
Write the difference as $4G_j$ with $G_j$ integral, since
(3) gives $Z_{j+a}\equiv3\bmod4$. After one pair the
difference is $9G_j$ and the base rank is
$k=j+d-N$, with $0\le k<d-B$.

From $k$, the first two weights are one for every offset.
If $k+2d\ge N-d$ we are back in $I$. Otherwise
$N-d\le k+3d<N$. When $k+3d<N-B$ we return there with three
common weights one. For either return after $q=2,3$ pairs
from $k$, at the new base $j'$ we have
$$
 4^{q+1}G_{j'}=9\cdot3^qG_j+R,\qquad
 |R|\le h(4^q-3^q)<9\cdot3^q.                               \tag{6}
$$
The width per term is the sum of $3^{q-1-l}4^l$ over
$0\le l<q$, since each carry is one or two.

In the remaining case put $c=N-k-3d$, so $1\le c\le B$.
The base skips $I$ at $N-c$ and returns six pairs from $k$
at $3d-c\in I$. For $a<c$ and $a\ge c$ the respective six
weights are
$$
 H=(1,1,1,2,1,1),\qquad L=(1,1,2,1,1,1).
$$
Indeed the third rank from $k$, counting $k$ as first, is
$N-d-c$ and the fourth is $N-c$. The next two base ranks
are $d-c,2d-c$. Adding the offsets modulo $N$ gives exactly
the two patterns. All interval inclusions above follow from
$4d-N>B$ and $3d+2B<N$ by (4). Moreover **every** cut $c$
occurs, since $k=N-3d-c$ lies in $0\le k<d-B$.

Each six-pair pattern has total weight seven. By (3), the
six-pair carry is a base plus a subset sum of the five
entries shown, corresponding in order to choosing the
larger carry at weight-one steps.
$$
 \begin{array}{c|r|rrrrr}
 &\text{base}& 1&2&3&4&5\\ \hline
 H&7669&729&972&1296&768&1024\\
 L&6229&729&972&576&768&1024
 \end{array}
$$
To compute an entry at position $l$ starting at zero,
multiply $4^l$ by three to the power of the remaining weight
after that position. Sum these coefficients times the
minimum carries, including the fixed five, to get the base.
Thus
$$
 4^7 G_{j'}=3^9 G_j+R,\qquad |R|\le6229h<2\cdot3^9,          \tag{7}
$$
where $R$ is the signed sum of the carries, each between
$6229$ and $12458$.

We need two facts about (7). Let $D$ be the signed count of
$H$ patterns. We have
$$
 R=1440D+729u+972v+1296w+576t+768s+1024z,
 \tag{8}
$$
where each variable has magnitude at most $h$. Here $w,t$
count choices in the third variable position for $H,L$
respectively with signs.

**Two terms.** If $h=2$ and $R=0$, then $D=0$. Indeed
modulo four and sixteen in turn give $u=v=0$, and modulo
three and nine give $z=s=0$. Thus $10D+9w+4t=0$. Reverse
signs to arrange $D\ge0$. For $D=2$ one would need $w=0$,
$t=-5$. For $D=1$ one would need $w=-2,t=2$, yet at most
one negative term is of type $H$.

**Four terms.** If $h=4$ and $R=3^9$, then $D=4$. Suppose
$D\le3$. Reduction modulo sixteen gives
$(u,v)\in\{(3,2),(3,-2),(-1,1),(-1,-3)\}$. Also
$48s+64z$ is divisible by nine, hence $z=0,\pm3$.
The maximum of $48s+64z$ is $288$ at $(2,3)$, and every
smaller value is at most $144$. Substituting the bounds
$D\le3$, $w,t\le4$ and this maximum in (8) rules out all
but $(u,v)=(3,2)$. Then
$$
 972=90D+81w+36t+48s+64z.
$$
The last two terms contribute at least $234$, hence $288$.
This leaves $76=10D+9w+4t$, forcing $w=4$. But
$40=10D+4t$ would require $D$ even, hence $D\le2$,
which is impossible. This proves the fact. Reversing signs
gives the corresponding result at $R=-3^9$.

## 4. Propagation of a tie

The return map to $I$ is a single cycle, by coprimality of
$d,N$. With one term per side, (6) and (7) preserve the
strict sign of any difference at returns. In particular,
for each $0\le a<B$, $Z_{j+a}-Z_{j+a+1}$ has constant
nonzero sign on $I$. These intervals of adjacent comparisons
overlap as $a$ increases, so $Z$ is strictly monotone on all
ranks from $N-d$ through $N-1$.

For two terms, a tie at one visit to $I$ forces a tie at the
previous visit, by (6) and $2\cdot6229<3^9$ in (7).
Consequently the tie holds on all of $I$. In every six-pair
return $R=0$ and hence $D=0$. At the cut $c$ this is equality
of the number of offsets below $c$ on the two sides. All cuts
occur, so the two multisets are identical.

For four terms a tie also propagates backwards. The only
possible nonzero jump in (7) would have $|R|=3^9$. By Section
3 this requires all offsets on one side strictly below all
those on the other. Strict monotonicity precludes a tie for
such fixed offsets anywhere in $I$. Thus a tie between
different multisets for four terms implies a relation
$$
 \sum_{a=0}^B u_a Z_{j+a}=0\quad(j\in I),                      \tag{9}
$$
with at most eight nonzero integer coefficients and at least
one. We exclude (9) for large $N$ in Sections 6 to 8.

## 5. Coding the pair orientations

Take $h=2$ or $4$ and $t=\lceil\log_4(hX+1)\rceil$.
The next $t$ weights are constant as a word on intervals
cut at ranks $-ld\bmod N$ for $0\le l\le t$. Indeed the
weight at time $l$ changes at the preimages of $0,N-d$.
In $I$ there is an interval with one word containing at
least $N/(5(t+2))$ consecutive ranks, since $|I|>N/5$.

Use $M$ consecutive ranks there with span at most $B$ and
write $L=\log M$. Record the choices at the weight-one
positions by a binary word of length
$$
 n\le (1-d/N)t+1<0.739t+1.                                  \tag{10}
$$
The first inequality follows by summing the floor increments.
Equal coordinate sums of $h$ words give equal sums of the
pair carries at every step. By iterating (3), the sums of
starting sites agree modulo $4^t$, since the common multiplier
in the numerator is odd. As $hX<4^t$, the sums agree exactly.
Thus when the sums of $h$ sites determine their multisets,
the coordinate sums determine the word multisets, and all
$M$ words are distinct. The latter also follows by applying
the congruence to one term.

**The finite range.** Take $h=2$, $B=\lfloor N/32\rfloor$.
Twofold uniqueness holds by Section 4. We can take
$M=\lceil N/(5(t+2))\rceil$ because $t\ge21$ by $m\ge2^{40}$,
so $M-1\le B$. Use the first $s=\lfloor L\rfloor-1$ bits,
where $L>15$ in the ranges below and $n\ge L$ by distinctness.
At least $M^2/2^s-M\ge M^2/2^{s+1}$ ordered pairs of distinct
words have equal prefixes by Cauchy–Schwarz. The signed
difference of each such pair identifies the pair, by exchanging
the negative terms in any equality and using twofold uniqueness.
There are at most $3^{n-s}$ differences. Thus
$$
 n\ge s+\frac{2L-s-1}{\theta}>
 \frac{13}{8}L-\frac{11}{8},                                  \tag{11}
$$
using $1/\theta>5/8$ and $s>L-2$.

By [[theory/g0_cycles/L14701_rational_cycles_of_either_sign/_index|L14701(c)]]
at $K_0\le K$ we have
$$
 \begin{array}{lll}
 K\le2^{48}:&m<28K^2,&t\le b+6,\\
 2^{48}<K\le2^{8192}:&m<4000K^2,&t\le b+10.
 \end{array}
$$
Indeed $57/(3\ln2)<28$ and $8230/(3\ln2)<4000$ using
$\ln2>0.69$ from the first two terms of
$2\sum_{j\ge0}3^{-2j-1}/(2j+1)$. Substitute in (5) with
$K<1.263N$ to get $2X+1<2^{10}N^2$ and $2X+1<2^{18}N^2$
respectively. The lower bounds on $b$ are $23$ and $47$.
At $(b,t)=(23,29)$ or $(47,57)$,
$b-\log(5(t+2))$ exceeds $15$ or $38$, respectively.
Substituting these lower bounds for $L$ in (11) contradicts
(10). The gap only increases along $t=b+6$ and $t=b+10$,
since the derivative of
$(13/8)(b-\log(5(t+2)))-11/8-0.739t-1$ is positive there.
Smaller $t$ improves the contradiction.

## 6. Large periods and integer recurrences

It remains to take $K>2^{8192}$, hence $b>8191$. Use
$h=4$, $B=\lfloor N^{24/25}\rfloor$. For the estimates below
note that
$$
 N^{1/25}>2^{150}b^8,                                       \tag{12}
$$
by taking logs at $b=8191$ and comparing derivatives.
By L14701(c), $3m<2^{53}K^{31/6}$. Thus (4) and (5) give
$$
 X<2^{57}N^{31/6}<N^6,\qquad t\le31b/12+31 .
$$
Over all ranks there are at most $t+1$ words of pair weights
by the cuts of Section 5. For each, at most $2^t$ orientations
are possible and they identify the starting site by (3).
Thus $N\le(t+1)2^t$, whence
$X>N^2/(180 b^2)$ using $t+1<3b$ and $4^t<20X$.
In particular $4N<X/2$, so (5) gives $m>X/12$.
It follows that $\Delta<2N/m<2^{-200}$.
At rank $j=id\bmod N$ the accumulated correction to the log
of the multiplier is between zero and $\Delta$. Since the
pure log multiplier is $-\theta j/N-i\Delta/N$ by (1),
$$
 Z_j=z_0\,3^{-j/N}(1+e_j),\qquad |e_j|<2^{-190}.             \tag{13}
$$

Suppose (9) holds. Trim any zero endpoint coefficients and
take the interval of data from the first term used to the
last. Its length exceeds $N/4$ by (4), (12), and the size of
$I$. Denote the sequence there by $Y_0,Y_1,\ldots$, and
continue it forward over the rationals by the recurrence (9).
Its polynomial has degree at most $B$ and nonzero constant.
The monic polynomial $F$ of least degree annihilating the
extended sequence by the forward shift divides that polynomial
by division with remainder. Put $D=\deg F$, so $1\le D\le B$.

Write $v_i=(Y_i,\ldots,Y_{i+D-1})^\top$, and let $P$ be
the companion matrix giving $Pv_i=v_{i+1}$. Its characteristic
polynomial is $F$. The matrix $H=(v_0,\ldots,v_{D-1})$ is
invertible, since any dependence among the columns propagates
under $P$ and gives a shorter recurrence on first entries.
For $l=\lfloor N/8\rfloor$, every entry through the shifted
matrix $H_l=P^l H$ is still an original integer at most $X$,
since $l+2D<N/4$.

The lattices generated over $\mathbb Z$ by
$v_0,\ldots,v_{D-1+i}$ for $0\le i\le l$ increase inside
$\mathbb Z^D$. The initial index $|\det H|\le(DX)^D$ has
log at most $7bD<l$ by (12). Each strict increase at least
halves the index. Two consecutive lattices are equal, so
$P$ preserves that lattice in the sense of mapping it into
itself. In a lattice basis $P$ has integer entries. Thus
$F$ is monic integral.

For a monic polynomial $G$ write
$\mathcal M(G)=\prod_\alpha\max(1,|\alpha|)$ over its roots
with multiplicity. If $r$ roots of $F$ have modulus greater
than one, the spectral radius of the $r$-th exterior power
of $P^l$ is $\mathcal M(F)^l$, by triangularizing over the
complex numbers. As $P^l=H_l H^{-1}$, bound the row sum norms
of the two corresponding exterior matrices. Their entries are
minors, bounded respectively by $(DX)^r$ and $(DX)^{D-r}$,
the latter by complementary minors of $H$ divided by $\det H$.
Each dimension is at most $2^D$. Thus
$$
 l\log\mathcal M(F)\le D\log(DX)+2D,\qquad
 \log\mathcal M(F)<100 b N^{-1/25}.                          \tag{14}
$$
The same bound is immediate at $r=0$.

## 7. A determinant bound for noncyclotomic roots

We use Dobrowolski's idea of comparing conjugates with their
prime powers and give the determinant argument for the needed
weak bound in full. Put $m'=2\lceil4b\rceil$, so $8b\le m'\le9b$.
If a root $\alpha$ of $F$ is not a root of unity, let $G$
be its monic minimal polynomial of degree $a\le D$, with
conjugates $\alpha_1,\ldots,\alpha_a$. It is integral by
Gauss's lemma and $\alpha\ne0$. The maximum conjugate modulus
is greater than one. Otherwise all the polynomials
$\prod_i(x-\alpha_i^k)$ for positive integers $k$ have bounded
integer coefficients by symmetry, so the powers of $\alpha$
lie in a finite set.

At most $\log a$ primes $p$ can give $\alpha^p$ degree
less than $a$. For each such prime two distinct conjugates
have equal $p$-th powers. Their powers of any order $u$
prime to $p$ are still different. Therefore
$\mathbb Q(\alpha^{up})$ is a proper subfield of
$\mathbb Q(\alpha^u)$ by restricting the corresponding
embeddings. Taking $u$ to be the product of the preceding
exceptional primes, the degree drops by a factor at least
two at each step.

Choose $(m')^2$ distinct other primes $p\le (m')^4$.
Indeed for the even number $R=(m')^4$ the central binomial
coefficient is at least $2^R/(R+1)$. Each prime contributes
a power at most $R$, since at each prime power through $R$
the difference of factorial floors is at most one. Thus
there are at least $R/(2\log R)>(m')^2+b$ primes through
$R$. The polynomials
$$
 G_p(x)=\prod_i(x-\alpha_i^p)
$$
are monic irreducible of degree $a$ and integral. Together
with $G$ they have pairwise disjoint roots, since their
maximum root moduli are distinct. Also $G_p\equiv G\bmod p$
by taking the elementary symmetric functions to the $p$-th
power modulo $p$. Indeed the congruence holds for algebraic
integers and the coefficients are rational integers.
Consequently
$$
 \left|\prod_i G_p(\alpha_i)\right|\ge p^a .
$$
To see the full power, replace $G_p$ by $G_p-G$ at each
$\alpha_i$, then divide each factor by $p$. The remaining
product is a nonzero integer by symmetry.

Use nodes $\alpha_i$ with multiplicity $m'$ and all
$\alpha_i^p$ with multiplicity one. Their total multiplicity
is $A=a(m'+(m')^2)$. At a node $\xi$ of multiplicity $v$
take rows
$$
 \left(\binom{k}{j}\xi^{k-j}\right)_{0\le k<A},
 \qquad 0\le j<v ,
$$
with zero entries for $k<j$. The absolute determinant is the
product of $|\xi-\xi'|^{vv'}$ over unordered pairs of
distinct nodes with multiplicities $v,v'$. Indeed replace
the monomial columns by successive monic products of
$x-\xi$ over the preceding rows, associating rows in order
of node and then increasing $j$. The matrix is triangular
since each row reads a Taylor coefficient, and its diagonal
gives the product.

Within each polynomial the squared product of differences
of its roots is a nonzero integer up to sign. Between
polynomials the product is also integral up to sign by
symmetry. The preceding bound for $G,G_p$ thus makes the
log of the absolute determinant at least
$a m'\sum_p\log p\ge a(m')^3$.
Each row norm is at most
$A^{j+1/2}\max(1,|\xi|)^A$. By Hadamard's inequality
the log is at most
$$
 \begin{aligned}
 \left(A/2+a m'(m'-1)/2\right)\log A
 {}+ A\left(m'+\sum_p p\right)\log\mathcal M(G)
 &\le 2ba(m')^2+4a(m')^8\log\mathcal M(G),
 \end{aligned}
$$
since $\log A\le 2b$ and $\sum_p p\le(m')^6$.
Hence $\log\mathcal M(F)\ge\log\mathcal M(G)
\ge3/(16(m')^5)$, contradicting (12) and (14).
Every root of $F$ is a root of unity.

## 8. Removing the roots of unity

Write $F=\prod_j\Phi_j^{e_j}$, where $\Phi_j$ is the
cyclotomic polynomial of order $j$, of degree $\varphi(j)$.
For completeness, the primitive roots of a given order $j$
are conjugate. If raising one to the power of a
prime $p\nmid j$ took it to another irreducible factor
$V$ of $x^j-1$, its own factor would divide $V(x^p)$.
Modulo $p$ this becomes $V(x)^p$, impossible since $x^j-1$
is squarefree there. Products of such primes give all
exponents prime to $j$.

The multiplicity $e_1$ is at most seven. The polynomial in
(9), after trimming, has at most eight nonzero terms and is
divisible by $F$. If it had $r$ terms and vanished at one
with multiplicity at least $r$, applying $(x\,d/dx)^i$ for
$0\le i<r$ and evaluating at one would give a Vandermonde
system on the distinct exponents, forcing all coefficients
to vanish.

For the forward shift $S$ form the polynomial
$$
 Q(x)=\prod_{j>1}(1+x+\cdots+x^{j-1})^{e_j}.
$$
It has nonnegative coefficients. The $i$-th distinct prime
factor of $j$, in increasing order, is at least $i+1$.
Multiplying $p/(p-1)$ gives $j/\varphi(j)\le1+\log j$.
For $e_j>0$ we have $\varphi(j)\le D\le N$, implying
$j\le N^2$ by monotonicity of $j/(1+\log j)$ for $j\ge2$.
Thus
$$
 \deg Q\le(1+2b)D<2^{-110}N
$$
by (12). The sequence $Q(S)Y/Q(1)$ is annihilated by
$(S-1)^7$, hence by $(S^u-1)^7$ for $u=\lfloor N/64\rfloor$.
Yet its first $7u+1$ values have the form
$C3^{-i/N}(1+e'_i)$ with $C>0$ and $|e'_i|<2^{-190}$.
Indeed the filter stays in the original interval, and
positivity preserves the relative error of (13) after
absorbing the common average of the exponential into $C$.
The seventh difference at zero divided by $C$ has main
term $(3^{-u/N}-1)^7$ of magnitude greater than $2^{-56}$
since $u/N>1/128$ and $1-3^{-1/128}>1/256$.
The error is at most $2^7 2^{-190}$. This contradiction
excludes (9).

## 9. The fourfold count

We now have uniqueness of fourfold sums at each $j\in I$.
In Section 5 take $M=B+1$, possible since
$5(t+2)(B+1)<N$ by (12). Thus $L=\log M>(24/25)b$.
Select four words $U,V,W,Y$ independently and uniformly
from the $M$ binary words of length $n$. Let $s=\lfloor L\rfloor$
and condition on equal coordinate sums $U+V=W+Y$ on the
first $s$ coordinates. The probability $e$ of this event
is at least $3^{-s}$ by Cauchy–Schwarz on the sum law.

If two random prefixes agree with probability $c$, then
$e\ge c^2$ by matching $U,W$ and $V,Y$. The probability
that $U=W$ as full words and the event holds is $c/M$.
Thus conditional on the event, a shared word across sides
has probability at most
$$
 4/(M\sqrt e)\le4\cdot3^{s/2}/M<1/2
$$
since $\theta<8/5$ and $L>(24/25)b$. Without a shared word,
$U+V-W-Y$ specifies the two multisets. Indeed a second
representation gives equal fourfold sums by exchanging
negative terms. Uniqueness then gives equal signed word
multiplicities, which recover both multisets by disjointness.
There are at most four orderings and $5^{n-s}$ possible
suffixes of the difference. Therefore
$$
 \frac{M^4}{2\cdot3^s}\le4\cdot5^{n-s},\qquad
 n\ge s+\frac{4L-\theta s-3}{\log5}
 >\frac{71}{35}L-2>2L .
$$
The penultimate inequality uses $\log5<7/3$, $\theta<8/5$,
and $s>L-1$. But (10) gives
$$
 n<0.739(31b/12+31)+1<(48/25)b<2L
$$
for $b>8191$. This excludes the last range of (1), completing
the proof of (2).
