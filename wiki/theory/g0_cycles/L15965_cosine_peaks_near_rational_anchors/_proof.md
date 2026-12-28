---
name: theory/g0_cycles/L15965_cosine_peaks_near_rational_anchors/_proof
desc: |
  Decode the word from sparse corrections at a translated
  target. Pack cuts by the numbers of ones and zeros since
  the chosen anchor. Bound signed sums by a prefix count.
tags: []
sources: []
created: 2026-12-27T09:20:15Z
updated: 2026-12-27T09:20:15Z
---

# theory/g0_cycles/L15965_cosine_peaks_near_rational_anchors/_proof

***

We prove [[theory/g0_cycles/L15965_cosine_peaks_near_rational_anchors/_index|L15965]].
Use the notation of the statement.

## 1. The translated cosine sum

For $w=uv$ with $|u|=i$ the definition of $N$,
using each word's own weight, gives
$$
 N(uv)=3^{p-j_i}N(u)+2^iN(v),\qquad
 2^iN(\sigma^i w)=3^{j_i}N(w)+DN(u).
 \tag{3}
$$
The second identity follows by eliminating $N(v)$.
Hence $2x_{i+1}=3^{w_i}x_i+w_i$, $w_i$ is the parity
of $x_i$ and $Q$ is invariant since $D$ is prime to six.
At fixed totals the first differing bit gives exactly
the binary valuation of a numerator difference.
In particular the integer numerator determines the word.

Multiplying the updates around the cycle gives
$$
 \frac{D}{2^S}
 =1-\prod_{w_i=1}\left(1-\frac1{3x_i+1}\right)
 \le\frac p{3\min_i x_i}.
 \tag{4}
$$
For a fixed target $r$, center
$u_i(N(w)-r)/D$ modulo one in $[-1/2,1/2)$, calling
the result $e_i$. Use cyclic indices since $u_S=1$
modulo $D$. The corrections
$$
 c_i=3^{w_i}e_i-2e_{i+1}
$$
are integers in $[-2,2]$. If both endpoint magnitudes
are below $1/5$, then $c_i=0$. Thus if $j$ dates
have magnitude at least $1/5$, there are at most
$\binom Sj25^j$ descriptions by these dates and the
corrections on their incident edges.

For fixed word each description gives at most one
target. Two solutions for the errors differ by a
cyclic homogeneous solution with multiplier $T/2^S\ne1$,
so agree, and $e_0$ recovers $r$. For fixed target
the description leaves at most $A$ words. Indeed let
$y_i=x_i-e_i$. Then
$$
 2y_{i+1}=3^{w_i}y_i+w_i+c_i .
$$
Knowing $y_i$ determines $w_i$ by reducing $y_i+c_i$
modulo two on the odd-denominator grid. Record a date
$t$ of minimum $x_t$, its count $j_t$ and the integer
part of $y_t$. By (3) its fractional part is that of
$u_t r/D$. From (4) the value $y_t$ lies between $-1/2$ and
$p2^S/(3D)+1/2$, so the record has at most $A$
possibilities. Iteration reconstructs the marked word.

When $j=0$ the homogeneous argument gives an exact
hit, contributing one. Otherwise the sine chord
$\sin(\pi s)\ge2s$ on $[0,1/2]$ bounds the factor
at each bad date by $(21/25)^\ell$. Put $z=25S(21/25)^\ell$. Since
$2\cdot21^4<25^4$, we have $z<1/(4A)$.
The extra sum for one target is at most
$Az/(1-z)<1/2$, and for one word summed over the
grid it is at most $z/(1-z)<1$. This proves (1).

## 2. Packing every rotation

Choose a single anchor and center per selected necklace.
For a hit in a specified bin record the counts $(j,z)$
of ones and zeros between the anchor and hit, traversing
fewer than $S$ steps. Two hits in one box
$(\lfloor j/a\rfloor,\lfloor z/b\rfloor)$ have
differences $s=j-j'$ and $t=z-z'$ with $|s|<a$,
$|t|<b$. Exchange them to make $s\ge0$. By (3) the
anchor numerators satisfy
$$
 U N\equiv V N'\pmod D,\qquad
 U=3^s2^{\max(0,-s-t)},\qquad V=2^{\max(0,s+t)} .
 \tag{5}
$$
Both coefficients are at most $K$. For $s\le b$
use $3^s2^{b-s}$ for $U$, increasing up to the
smaller of $a,b$. For $s>b$ use $3^a$.

Write $c=e/f$, $c'=e'/f'$ in lowest terms. Equation
(5) gives
$$
 |Uef'-Ve'f|\le L,\qquad
 \|\omega(Uef'-Ve'f)\|\le (U+V)ff'\delta\le L\delta.
$$
Separation forces $Uc=Vc'$. The ratio restriction
gives $c=c'$, so $U=V$, whence $s=t=0$. The two
anchor states are equal modulo one and differ by at
most $2\delta<1$. Thus the words and the displacements
agree. This proves the count in (2). Also $Qx_0$
is integral at the anchor, so
$\|Qe\omega\|\le Qf\delta$. This excludes $Q\le K$.

## 3. Choosing the widths

We use [[theory/g1_tower/L591_linear_forms_import_row/_index|L591(A.1)]]
over the rationals. For a positive rational $b$ with
both reduced terms at most $2^H$, $H\ge1$, it gives
$$
 |2^S3^{-p}b-1|\ge2^{-C H\log S}
 \tag{6}
$$
when nonzero, with an effective absolute constant.
Use exponents $S,-p,1$ and integer height bounds
$1,2,2\lceil H\rceil$ for $2,3,b$. These dominate
the natural log heights, absolute logs and the fixed
height floor. Omit the last base if $b=1$. In that
case (6) applied to $D/T$ yields
$2^S/D=1+\omega\le S^{O(1)}$.

Take $a=b=n=\lfloor c_1\sqrt S(\log S)^2\rfloor$
in (2) for sufficiently small absolute $c_1>0$.
Thus $K=2^{2n}$, $\log L=2n+2h+1$. For an integer
$1\le v\le L$ let $k$ be nearest to $v\omega$.
If $k>0$, take the rational $k/(k+v)$ in (6).
Its bit height is at most $\log L+O(\log S)$.
Equality to zero in (6) would require $k+v\ge2^S$
by reduction of $2^S/T$, impossible eventually.
The absolute expression on the left is
$$
 \frac{|k-v\omega|}{\omega(k+v)},\qquad
 \omega(k+v)\ge1/2.
$$
Hence the distance is at least
$2^{-C'(\log L+\log S)\log S}$. In particular for $v=1$ and $k>0$, taking $L=1$
in this calculation gives
$\|\omega\|\ge2^{-O((\log S)^2)}$.
For the stated box sizes the exponent of loss is at most $(2C'c_1+o(1))d$ and $\log L=o(d)$.
Choose $2C'c_1<1/2$. This gives the required strict
separation for all these $v$. If $k=0$ and
$\omega>2^{-4n}$ the same separation follows directly
from $v\omega\ge\omega$.

If $\omega\le2^{-4n}$, shift each chosen anchor through
its initial zeros to its first one. The new states are
positive and at most $2^h\omega+\delta<1/K$ eventually.
This alone gives $Q>K$. Recount from the new cuts.
In (5) the scaled states are now equal in $(0,1)$,
since they agree modulo one. Both numerators are odd
by the initial one and prime to three by the final
one term in $N$. Taking valuations at two and three
forces $U=V$ and the same conclusion as before.

There are $O(S^2/n^2)$ boxes, giving both peak bounds
by (1). The denominator conclusion follows with, for
example, $c_0=c_1$. For each $Q$, the integer
$Q\min_i x_i$ determines the necklace. Iterate the
cleared update with odd offset $Q$, using parity to
choose the branch. By (4) there are at most
$QS^{O(1)}$ choices. Sum $S^{O(1)}Q^{-631}$ for
$Q>2^{2n}$ and over $O(p)$ lengths, all comparable
to $p$. This gives (b) with no computed threshold.

## 4. Counting anchors

Suppose $\omega\ge S^{-R}$ for some fixed $R>0$.
With a suitable choice of $R$ this includes
$0<S\ln2-p\ln3\le(1+\ln p)/9$. It also includes
the pairs with
$$
 3^p<2^S\le\prod_{i=0}^{p-1}
 \left(3+\frac1{3i+5-(i\bmod 2)}\right).
$$
Indeed each factor is at most $16/5$ with
$(16/5)^4<2^7$, and the log of the product divided
by $3^p$ is $O(\log p)$ by harmonic summation.
An initial one encodes the successive positive
distances between ones, including the wrap. A proper
period in either encoding gives a proper period in
the other. The gaps exceeding one count the cyclic
one-runs.

For pads of $a$ ones and $b$ zeros let $P=p-a$,
$Z=q-b$ be positive. In each core necklace of these
totals take a rotation $v$ whose prefix counts are
at least length times $P/(P+Z)$. Cut at a minimum
of the prefix count minus its linear trend. This
works also for repeated cores. It gives first bit
one and last bit zero. The one numbered $j$ from
zero occurs by position $\lfloor j(P+Z)/P\rfloor$.
Bounding each numerator term by the larger endpoint
of the resulting geometric progression gives
$$
\begin{aligned}
 N(v)&\le P\max(3^P,2^{P+Z}),\\
 N(1^av0^b)&=T+2^a(N(v)-3^P),\\
 |N(1^av0^b)-T|&\le(p+1)\max(2^a3^P,2^{S-b}).
 \tag{7}
\end{aligned}
$$
For $a=b=5d$ the last bound divided by $D$ is
below $\delta$ eventually. Indeed $1+\omega$ is
polynomial and $\log(3/2)>1/2$. Dividing the core
contribution $2^aN(v)$ by $T$ likewise gives less
than $1/3$ since $1/\omega$ is polynomial.

A proper period $l$ dividing $S$ with $l\le a$
would force all ones. For $l>a$ the next copy of
the initial bit lies in the core since $l\le S/2$.
Its contribution divided by $T$ is
$2^l3^{-pl/S}/3>1/3$, impossible. Even two eligible
starts on one necklace are impossible. Each follows
zero and thus lies in the other's core. With $j$
ones in the displacement of length $l$, their
contributions imply $2^l3^{-j}<1$ and
$2^{S-l}3^{-(p-j)}<1$, contradicting $2^S>T$.

Pointing a one-run start gives the total count
of marks with $m$ runs, including powers,
$$
 A_m=\frac S m\binom{p-1}{m-1}\binom{q-1}{m-1}.
$$
Indeed specify the marked position and two ordered
compositions. For a repetition factor $k\ge2$
dividing $p,q,m$, concatenating $k$ arbitrary pairs
of shorter compositions bounds the shorter product
of binomials by $(m A_m/S)^{1/k}$. Thus at most
$S\sqrt{A_m}$ marked words are powers, summing over
at most $m$ factors. In the range of (c) this gives
$B\sim A_m$ and
$\log B=2m\log(S/m)+O(m+\log S)$ by binomial bounds.

The outside ones merge with the first run. Dividing
the core count by $P+Z$ therefore gives at least
$$
 \left\lceil\frac1m\binom{P-1}{m-1}
                   \binom{Z-1}{m-1}\right\rceil
 \tag{8}
$$
anchors. Each binomial decrement costs $O(m/S)$ in
logarithm. The total loss $O(md/S+\log S)$ is
$o(m\log B/S)$ since $m>S^{3/5}$ and $m=o(S)$.
For the pooled count use $\binom{P+Z}P/(P+Z)$
and remove the one-run core necklace. Each removed
letter costs $O(1)$ bits since both proportions
stay bounded away from zero. This proves both counts.

For simultaneous centers let $l=\lfloor h/4\rfloor$
and $f=\lfloor l/2\rfloor$. Use every length $l$
prefix $u$ of weight $f$ starting in one and ending
in $10$. Put $c_u=(N(u)+2^l)/3^f$. Its numerator
is odd and congruent to $5\cdot2^{l-2}$ modulo three.
It is greater than one and at most $3^l+2^l$ by
putting the ones last. Injectivity and the fixed
denominator give $2^{\Omega(h)}$ centers satisfying
the height and ratio tests also with center one.

Use $u1^av0^b$ with the remaining totals in the
core. By (3) and (7) the numerator error from
$Tc_u$ is at most
$(p+1)\max(2^{l+a}3^{p-f-a},2^{S-b})$.
The extra $O(h)$ bits are absorbed by $d$, giving
an anchor and again core contribution below $T/3$.
A period at most $a$ is impossible by the long run.
One in $(a,l+a]$ would put its terminal zero at
position one less than the period, inside the run
since $l<a$. A longer proper dividing period is
excluded by the repeated first bit as above.

## 5. The finite rectangle

Use the exact integer computations in the
[[theory/g0_cycles/L15965_cosine_peaks_near_rational_anchors/evidence/_index|certificate]].
Here $T>15000000D>0$, $\gcd(S,p)=1$ and $\ell=404$.
A reduced fraction $v/u$ satisfies
$$
 2^{39800}\le u<2^{39801},\qquad
 2^{39800}|uT-vD|<D.
$$
To obtain it, truncate $\omega$ down to a multiple
of $2^{-79648}$, take the first continued fraction
denominator at least $2^{39800}$ and round $u\omega$
to get $v$. Only the checked inequalities and gcd
are needed.

For $1\le t\le2^{39799}$ and nearest integer $k$
to $t\omega$, the integer $ku-tv$ cannot vanish
since $u\nmid t$. Thus
$$
 1\le u\|t\omega\|+t|u\omega-v|,
 \qquad \|t\omega\|>2^{-39802}.
$$
With widths $17325,13935$ we have
$3^{17325}<2^{31260}$, so $K=2^{31260}$ and
$L=2^{39261}$. Since $39261+39802<79750$, (2)
gives $11\cdot8=88$ and (1) gives the cosine bound.
For $Q\le2^{35799}$ both $Qe$ and $Qf$ from Section 2
would be at most $2^{39799}$, still with
$39799+39802<79750$. This contradicts the same
distance bound. Even counting $2^S$ necklaces gives
a sum of $Q^{-632}$ below $2^{-22322974}$ at this
length on this family.

Finally use the pads in (d). The last bound in
(7) is below $2^{-79750}D$. Formula (8) with
$(P,Z,m)=(54037,31657,1941)$ exceeds $2^{22561}$.
All the padded words are primitive by coprimality.

## 6. Prescribed signed sums

Write the signs as $\epsilon_j$ and the centers as
$c_j$. The signed sum divided by $D$ lies within
$t\delta$ of $\omega\sum_j\epsilon_j c_j$. Thus a
residue fixes at most one integer sum. Work with
this lift and expose the words in columns. At each
viable prefix subtract the signed contributions
already known and divide the remainder by $2^i$
before exposing position $i$. This is integral.
A one there contributes an odd coefficient to this
quotient and later positions contribute even terms.
The parity of the column is prescribed, also with
unequal numbers of the two signs.

Start each word with a fictitious preceding zero.
Its raw change count for $m'$ cyclic one-runs is
$2m'-\mathbf1_{w_0\ne w_{S-1}}+w_0$. In particular
charging all changes can overcount. At length eight
the words $11101001,10100111,11011001,10011011$
each have two cyclic runs but five raw changes.
Their numerators satisfy $347+797=383+761$.

Give one change per word weight one and all others
weight $x$, leaving unchanged letters at weight one.
As soon as either bit reaches its quota, the next bit
must change and starts the final constant run. Waive
just this change. Both quotas are positive, so this
occurs once, even if just one bit remains. The prefix
already determines which waivers are due. Each word
pays for at most $2m'$ changes.

If $r$ waivers are due in the column, the $t-r$
other change flags have prescribed parity by the
known previous bits and the $r$ forced flips. Each
flag pattern gives at most one child. For $k=t-r$,
either parity class has weight at most
$$
 Z_k=\sum_{j\ {\rm even}}\binom kj x^j
     =\frac{(1+x)^k+(1-x)^k}2\le Z_t
$$
by coefficient comparison, since even minus odd
weight is $(1-x)^k\ge0$. For $k=0$ these weights
are one and zero. Further restrictions only remove
children. Total leaf weight is at most $Z_t^S$
and each retained tuple weighs at least
$x^{2\sum_i m_i}$. This proves (e).
