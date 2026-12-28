---
name: theory/models_computation/tao_power_rate/L15342_ties_between_shortest_sources/_proof
desc: |
  A near tie forces two long prescribed prefixes. A comparison at
  the last deficient count and a controlled pair of paths give
  ties at prescribed depths. Scaled integers and a second last
  violation argument certify the small-depth bounds and triples.
tags: []
sources: []
created: 2026-12-26T02:57:51Z
updated: 2026-12-26T05:02:01Z
---

# theory/models_computation/tao_power_rate/L15342_ties_between_shortest_sources/_proof

***

Proof of [[theory/models_computation/tao_power_rate/L15342_ties_between_shortest_sources/_index|the thresholds for tied shortest sources]].

## 1. Necessary prefixes

At any unit there is a unit predecessor of gap at most four.
Take the first integral inverse $(2^gy-1)/3$, of gap one or two,
and if necessary add two to that gap to remove divisibility
by three. Thus the $m_d$ are attained and at most $4d$.
At fixed $n$ the possible slopes form a finite set.

Take two shortest sources $v>w$. Write $D=m_n$. At every
$i$ each has $H_i\le D-m_{n-i}\le Ri$. If $R<2$ the first
gap is one, so both starts are $3\bmod4$. Expansion to the
common terminal gives
$$
 v-w=\sum_{i=0}^{n-1}\frac{2^{H_i(w)}-2^{H_i(v)}}{3^{i+1}}.
$$
For $R\le3/2$ this is strictly below
$\sum_{i\ge0}(2^{\lfloor3i/2\rfloor}-2^i)/3^{i+1}=5-1=4$,
impossible. The strictness comes from the omitted tail.

Set $R=3/2+\epsilon$, $0<\epsilon\le1/32$,
$M=1/(2\epsilon)$ and $b=2^{3/2}/3$. Extend the duration
lists after $n$ by identical unit increments. This preserves
the caps and the difference sum. Before $M$ the integer cap
is unchanged. The total possible increase over four is at most
$$
 \frac13\sum_{i\ge M}(b2^\epsilon)^i=O(b^M).
$$
Indeed $b2^{1/32}<1$ and $\epsilon M=1/2$. For sufficiently
small $\epsilon$ the difference is exactly four. A shortfall
$H_i(w)<\lfloor3i/2\rfloor$ at $i<M$ costs at least
$b^i/(6\sqrt2)$. Using $H_i(v)\ge i$, it follows that $w$
begins with the alternating gaps $1,2$ through
$i=\lfloor M-C\rfloor$ for an absolute $C$. Two more artificial
gaps one cannot follow this pattern, so increasing $C$ by two
if necessary gives a genuine prefix.

The shortcut cycle $-5,-7,-10$ has these bits $110$ repeated.
An integer parity word of length $h$ determines one residue
modulo $2^h$. Adding $2^h$ preserves its first $h$ bits and
changes the next site by $3^J$ for $J$ odd departures, toggling
its parity. This proves the assertion by induction, including
for negative inputs. The odd site at the end of the prefix
therefore gives $2^{H_i(w)+1}\mid w+5=v+1$. Hence $v$ follows
the fixed point $-1$ for at least $H_i(w)$ gap-one returns.
A tie cannot end there or earlier, since duration $n$ forces
all gaps one and the corresponding affine map is injective.
We obtain $n\ge3/(4\epsilon)-O(1)$.

## 2. Comparing a suffix at the last deficient count

For a shortcut word of length $L$ with bits $b_j$ define
$$
 C_L=1,\qquad C_j=(2C_{j+1}+b_j)/3^{b_j},\qquad X_j=C_j-1.
$$
Every $C_j\ge1$. Appending ones preserves all earlier costs.
Going forward, $X$ changes to $3X/2$ on a one and $(X-1)/2$
on a zero. If the path goes from $x$ to $y$ then
$$
 x+C_0=2^L(y+1)/3^{J_L},\qquad
 C_0=\tfrac12+\tfrac14\sum_{j\ge1}2^j3^{-J_j},
$$
where $J_j$ counts odd departures in the first $j$ steps,
with formal ones appended forever in the sum. The first
identity follows by substitution. The second follows by
checking the recursion and the value on the string of ones.
These $C$ are auxiliary suffix costs. In particular, at equal
duration, terminal and count, weakly more odd departures on
every prefix mean weakly smaller cost and weakly larger start.

Take a reference path from $w$ to an odd $y$ in $D$ steps
and $n$ odd departures. At shortcut date $h$ put
$w_h=T^hw$, $B_h=J_h(w)$. For any competing positive path
$z_h$ on $t\le h\le D$ ending at $y$ put
$A_h=n-J_{D-h}(z_h)$. Both counts increase by their parity
bits. If $h$ is the last date with $A_h<B_h$, the reference
bit there is zero, the competing bit one, and the counts agree
at $h+1$. Apply the comparison just proved to the remaining
suffixes. Then
$$
 z_{h+1}=w_{h+1}+d,\qquad
 0\le d\le C_{h+1}(w)-1,\qquad z_{h+1}\equiv2\pmod3.          \tag{1}
$$
If the zero follows a one, $w_{h+1}\equiv1\bmod3$, so
$d\equiv1\bmod3$. Such a last deficit is impossible in
either of the following cases.

* The next bit is one and $C_{h+1}(w)<3$. Only $d=1$
  could work. Then $z_{h+1}$ is even and its cost is at
  least two, whereas $C_{h+1}(z)=C_{h+1}(w)-1<2$.
* The next two bits are ones and $C_{h+1}(w)<4$. Again
  $d=1$, now forcing $4\mid z_{h+1}$ and cost at least
  four, whereas $C_{h+1}(z)<3$.

If there is too little time for the forced halvings the competing
path cannot end odd. Thus an implicit final one is allowed.

## 3. Sufficient conditions for a tie

Let $P=10(110)^8$, a string of 26 bits containing 17 ones.
Use a word $W$ beginning with $P$, of length $L$ with $U$
ones and followed by an odd site. Require the following.

1. $5<C_0(W)<5.1$ and $C_{26}(W)<1.5$.
2. From the last zero of $P$ onwards all zeros are isolated
   and the cost just after each is less than three.
3. For some integer $a\ge0$, with $b$ a start having this word,
   $$
    T^L(3^a(b+5)-1)=T^L b,\qquad
    J_L(3^a(b+5)-1)=U-a.                                    \tag{2}
   $$

Whether (2) holds depends only on the residue of $b$ modulo
$2^L$, since the two terminal changes under a lift agree
when the counts agree after adjustment. Let $k$ be the least
such $a$ and $\delta=C_0(W)-5$. The cost identity in Section 2
gives the other path cost
$$
 C_0(\text{other})=1+3^a\delta .                              \tag{3}
$$
That path begins with 10 since $b+5\equiv2\bmod4$. Thus
$3^a\delta\ge2/3$ and $k>0$.

Choose arbitrarily large positive $u$ divisible by three
so that $b=3^{2k}u-5$ has the prescribed $L+1$ bits, including
the odd terminal. This fixes one residue modulo $2^{L+1}$
independently of the condition modulo three. Set
$$
 w=2^{3k}u-5,\quad v=w+4,\quad H=3k,\quad
 D=H+L,\quad n=2k+U.
$$
Both starts are units. Until $H$ their bits follow $-5$ and
$-1$. At $H$ they have reached $b$ and $3^k(b+5)-1$.
Equation (2) then gives a common odd terminal with count $n$
and duration $D$. Different lifts give different targets.

## 4. Why all competing paths are covered

Apply Section 2 to any path ending at this target. On $W$
each zero satisfies one of the two tests there. In fact
$X$ just after the initial 10 is $5/2+3\delta/4$, and each
110 sends it to $(9X-4)/8$, decreasing while $X<4$.
The first eight zeros are each followed by two ones and have
successor cost $C<4$. The others satisfy condition 2.

Hence a last deficit can occur only at $3l-1$ for
$1\le l\le k$. At $3l$,
$$
 B_{3l}=2l,\quad w_{3l}=2^{3(k-l)}3^{2l}u-5,\quad
 C_{3l}(w)=5+(8/9)^{k-l}\delta .
$$
The backward recursion through 110 fixes cost five. Thus (1)
allows just $d=4,1$.

For $d=4$ the competing site at $3l$ follows $-1$ through
date $H$. There its site is $3^{2k+s}u-1$ and its adjusted
count is $2k+s$ for $s=k-l$. This would give (2) with
$a=s<k$, impossible.

For $d=1$ and $l<k$ the translated site follows $-4$, which
reaches $-1$ after two halvings. The same formulas hold with
$s=k-l-2$. A negative $s$ contradicts $A_H\ge B_H$ after
the last deficit. A nonnegative $s$ contradicts minimality
again. Each translation uses just the first $3(k-l)$ bits
available from the congruence.

For $d=1$, $l=k$, the two sites at $H$ are $b,b+1$. Their
next two bits are 10 and 01 and $T^2(b+1)=T^2 b+1$. The
counts again agree. Since the next two reference bits are
ones, $4\mid T^2 b+1$. The competing cost must be at least
four, although it equals $C_{H+2}(w)-1<3$.

We have proved $A_h\ge B_h$ throughout. For an odd source
reaching the terminal in $n-i$ returns and duration $d\le D$,
take $t=D-d$. Then $i=A_t\ge B_t$. The last date with
$B_h=i$ is $H_i(w)$, so $d\ge D-H_i(w)$. The suffix of $w$
attains this bound and begins at a unit. Hence in both domains
$$
 m_{n-i}=D-H_i(w)\qquad(0\le i\le n).                         \tag{4}
$$

Through $H+26$ the maximum of $2h-3B_h$ is one, first
reached at $H+2$. On each prefix after $H+26$ there are at
least twice as many ones as zeros. Indeed $X$ starts there
below $1/2$. A one multiplies it by $3/2$, and a zero reduces
it to at most $2/5$ of its value because $X=2X'+1$ and
$X'<2$. Before a $j$th zero with at most $2j-1$ preceding
ones it would be below $(3/4)(9/10)^{j-1}<1$, impossible.
Thus $2h-3B_h$ never exceeds one. At $H+2$ the site is odd
and $B_{H+2}=2k+1$, giving by (4)
$$
 R=(3k+2)/(2k+1)=3/2+1/(4k+2).
$$
For any shortest source $x$ the comparison at zero gives
$0\le x-w\le C_0(w)-1<5$. Here
$C_0(w)=5+(8/9)^k\delta$. Since the first gap is one,
$4\mid x-w$. This leaves exactly $w,v$.

## 5. Producing the required word

First arrange (2) for a given large $a=K$. For the current
sites $V,Z$ on the other and reference paths let $p$ be $K$
plus the difference of their odd counts so far, and put
$$
 r=(V+1)-3^p(Z+1),\qquad x=r/3^p.
$$
Initially $p=K$, $r=4\cdot3^K$. Choose the reference bit $j$.
The other bit is $e=(r+j)\bmod2$. Direct substitution gives
$$
 p'=p+e-j,\quad
 2r'=3^e r+1-e-(1-j)3^{p'},\quad
 2x'=3^j x-(1-j)+(1-e)3^{-p'}.                              \tag{5}
$$
We keep $p\ge0$. Reaching $(0,0)$ in the variables $(p,r)$
is exactly (2). The parity bijection realizes each reference
word and (5) then determines the other bits.

Begin with $P$. Dropping the final term in the equation for
$2x'$ sends the initial four first to $5/2$ through 10, then
through eight applications of $(9x-4)/8$. The result is
$$
 x_*=4-\tfrac32(9/8)^8=(2^{27}-3^{17})/2^{25}.
$$
The true value exceeds or equals this and differs by at most
$26(3/2)^{26}3^{26-K}$. Thus for all sufficiently large $K$
we have $0.15\le x\le0.16$ and $p\ge K-26$.

### Lowering the count difference

At block boundaries keep $0.1\le x\le2.71$, with $x\le1.54$
if the last bit was zero. All decimals here are exact rationals.
While $p\ge7$ use the first applicable instruction.

1. If $x>1.8$, take 0 for even $r$, and 10 for odd $r$.
2. If $r$ is odd, the last bit was zero or $x<1.2$, take 1.
3. Otherwise $1.2\le x\le1.8$, $r$ is even and the last bit
   was one. For odd $p$ take 1 if $r\equiv2\bmod8$, and 0
   otherwise. For even $p$ put $s=v_2(3^p-1)$. Take 1 if
   $v_2(r)=s$, and 0 otherwise.

No two zeros are consecutive. A block leaves $p$ unchanged
or lowers it by one. For even $r$, 1 multiplies $x$ by $3/2$
and 0 gives $(x-1+3^{-p})/2$. For odd $r$, 1 lowers $p$
by one and gives $3x/2+3^{1-p}/2$. A following 0 can keep
or cancel this drop. Across 10 the result lies between
$3x/4-1/2$ and $3x/4-1/2+0.002$, since $p'\ge6$ throughout.
These formulas preserve the stated intervals. The intermediate
date in 10 can be above the interval and always uses 0 next.

To see termination, consider any stretch without a drop.

* Above $1.8$ an even $r$ takes $x$ below $0.856$, then the
  forced one takes it below $1.284$ if there is no drop.
  For odd $r$, the block 10 and forced one give at most
  $9x/8-3/4+0.003\le x-0.4$. Thus the high range cannot
  persist. Below $1.2$, repeated ones multiply $x$ by $3/2$
  until it reaches $[1.2,1.8]$ or a drop occurs. An initial
  forced one can enter the high range, but after a high block
  and its forced one we have either decreased as above or
  returned to the middle or low range with last bit one.
  Hence in bounded time there is a drop or rule 3 applies.
* In rule 3 with odd $p$, $3^p-1\equiv2\bmod8$. For $4\mid r$,
  zero makes $r$ odd with $x<0.401$. For $r\equiv6\bmod8$,
  zero gives $r\equiv2\bmod4$ there and the forced one
  makes it odd with $x<0.602$. The next one drops $p$.
  For $r\equiv2\bmod8$ the chosen one makes $r\equiv3\bmod4$.
  The next one drops $p$, and if rule 1 attaches a zero the
  drop persists because the new $(r+1)/2$ is even.
* In rule 3 with even $p$ we have $s\ge3$. The zero choice
  sends $r$ to $(r-(3^p-1))/2$, the one choice to $3r/2$.
  Either has valuation below $s$. If the one choice enters
  the high range, its valuation $s-1$ is at least two, so
  the following zero brings $x$ below $0.856$. While $r$
  remains even with valuation below $s$, either bit lowers
  that valuation by one, and every later rule 3 takes zero.
  A one from below $1.2$ or immediately after a rule-3 zero
  stays below $1.8$. Thus the first odd $r$ is met at
  $x\le1.8$ and the next one drops $p$.

One drop therefore takes $O(1+v_2(3^p-1))$ steps. The
valuation is one at odd $p$ and $2+v_2(p)$ at even $p$,
by factoring differences of squares from $3^2-1=8$.
Since $\sum_{p\le K}v_2(p)\le K$, the total length until
$p=6$ is $O(K)$.

### Closing at count difference six

For every permitted integer $r$ at $p=6$ and indicated
previous bit there is a word of length at most 24 reaching
$(0,0)$ with $p$ never negative. Its zeros are isolated,
including against the preceding bit. Every cost after a zero
is less than three. Its initial cost is at most
$(23/20)(1+r/3^6)$.

This is the finite lemma in the construction. The
[[theory/models_computation/tao_power_rate/L15342_ties_between_shortest_sources/evidence/_index|checker]]
finds the words backwards from $(0,0)$ using
$p=p'+j-e$ and $3^e r=2r'-1+e+(1-j)3^{p'}$. For **each**
input it separately decodes a positive start $Z$ with those
bits and an odd terminal. It runs the actual two forward
paths from $Z$ and $3^6(Z+1)+r-1$ and checks the cost,
isolation, nonnegative differences and final meeting with
equal adjusted counts. Equation (5) makes the outcome
independent of the chosen lift. There are 1050 cases after
zero and 1903 after one, with maximum returned lengths 22
and 24. The proof uses the verified words. No completeness
of the backwards search is needed.

## 6. Controlling the cost and prescribing the depth

Use the word just constructed, optionally followed by any
number of ones. From the end of $P$ through entry to the
closing word put $E=C/(1+x)-1$ for the reference suffix cost.
For paths ending in a counted meeting,
$C=1+x+(C_{\rm other}-1)/3^p$ by Section 2, so $E\ge0$.
From (5) and the cost recursion,
$$
 E=\left(1-\frac{j}{3^j(1+x)}\right)E'
      +\frac{(1-e)(1+E')}{3^{p'+j}(1+x)}.                   \tag{6}
$$
If $E'\le0.16$, the additive term is below $0.0016$ since
$p'\ge6$. On a one the multiplier is at most $0.92$ because
$x\le2.71$ before that bit. At entry to the closing word
$E\le0.15$. Inducting backwards gives $E\le0.16$ throughout.
Indeed a one gives $E<0.15$ and zeros are isolated.

After each controlled zero $C\le1.16(1+1.54)<3$, and after
$P$ we have $C_{26}\le1.16(1+0.16)<1.5$. To see the stronger
initial estimate take the first $m=\lfloor K/2\rfloor$ steps
after $P$. These precede the closing word for large $K$,
since a step lowers the count by at most one. At least
$\lfloor m/2\rfloor$ bits are ones and $p'\ge K-26-m$.
Thus
$$
 E_{26}\le0.16(0.92)^{\lfloor m/2\rfloor}
              +1.16m\,3^{26+m-K}.
$$
The forward equation for $X$ on $P$ now gives, for some $c>0$,
$$
 \delta=C_0(W)-5
     =\frac{2^{26}}{3^{17}}(C_{26}(W)-1-x_*)=O(e^{-cK}).
$$
It is positive by (3) at the designed value $K$ and the
initial 10 of the other path. This proves all requirements
of Section 3. At the least successful separation $k$,
$3^k\delta\ge2/3$ implies $k\ge c'K$ for some absolute
$c'>0$ and all large $K$.

Append $t$ ones and keep the terminal odd. Every successful
separation stays successful by the lift observation after (2)
and the common extension. Thus the least separation $k(t)$
cannot increase. The cost bound stays the same, so
$c'K\le k(t)\le K$. If the unextended word has $U$ ones,
$$
 n(t)=2k(t)+U+t
$$
tends to infinity and its upward jumps are at most one.
It therefore takes every integer at least $n(0)$. There is
an absolute integer $B$ with $n(0)\le BK$ for all large $K$.
Given large $n$, use $K=\lfloor n/B\rfloor$ and the appropriate
$t$. This gives $k(t)$ of order $n$, proving the asymptotic
upper bound and the simultaneous construction. Section 1 gives
the lower limit.

## 7. Excluding earlier ties and larger multiplicities

Fix an upper bound $N$ on depth, or take $N=\infty$ to test
all depths. For strict slope $a/b$ put $c_0=0$ and
$c_i=\lfloor((a-b)i-1)/b\rfloor$ for $i\ge1$. For strict
$\theta$ use $c_i=\lfloor\log_2(3^i)\rfloor-i$. Suppose a
shortest path of depth $n\le N$ has duration $D$.
A site $z$ at date $i$ with remaining duration $h$ has
excess $e=D-i-h\le c_i$. A shortest path starts at excess
zero. Each return increases excess by $g-1$.

Write $X=2^e z$ for a nonnegative excess and $l(X)=2^{v_2(X)}$.
The step on scaled integers is $X\mapsto(3X+l(X))/2$.
For each pair $X,Y$ from shortest paths at date $i$,
$$
 X-Y+W_i l(X)\le B_i,\qquad
 B_i=\sum_{j=0}^{N-i-1}\frac{2^{j+c_{i+j}}}{3^{j+1}},
 \qquad W_i=1-(2/3)^{N-i}.                                   \tag{7}
$$
Indeed the final coordinates agree. Subtract the recurrences
and expand backwards, using the nondecrease of $l(X)$ and
the cap on the other path. Each additional bounding term beyond
the actual terminal is nonnegative. For the infinite horizon
$W_i=1$ and the tail at $i>0$ sums with ratio $2^a/3^b<1$.
The critical slope is used only with a finite horizon.

Here is the full exclusion procedure.

1. Enumerate the offsets from the smallest start. Each is a
   multiple of four between zero and $B_0-W_0$ by (7) and
   the first gap one. Enumerate the smallest start modulo
   12 among $3,7,11$, testing every start for the unit
   restriction when required.
2. At date $i>0$ keep representatives up to a **common**
   multiple of $2^{1+c_i}3^{i+1}$. At date zero the period
   is 12. This fixes every low bit $l(X)$ for admissible
   coordinates and their odd parts modulo $3^{i+1}$.
   The scaled step multiplies the unknown translation by
   $3/2$. Thus from date $i-1$ try shifts by
   $j2^q3^{i+1}$ for $0\le j<2^{1+c_i-q}$, where
   $q=c_{i-1}$ for $i>1$ and $q=1$ at $i=1$. This covers
   all lifts. Reject excess above $c_i$ and violations of
   (7) with $Y$ the least coordinate. When just two sites
   of a triple agree keep the remaining distinct sites.
3. At a scaled site $2^e z$ test up to $\min(4,i)$ reverse
   edges. A legal parent $(2^g z-1)/3$ has excess $e+1-g$.
   If **any** parent exceeds the earlier cap, reject the
   whole tuple, because that parent can use the actual
   remaining path. Test the source convention at each parent.
   A multiple of three has no predecessor. With $k$ edges
   left to test we may stop if $e\le c_{i-k}$, since excess
   cannot increase backwards. Otherwise only gaps
   $g\le e-c_{i-k}$ can still matter. The stored trits
   suffice since each edge consumes one.
4. At full contact, where all coordinates agree, repeat this
   reverse test through all $i$ edges and report any contact
   surviving it. This is required even if the search would
   later die out. A tie at the terminal must give a full
   contact surviving the tests.

The program finds no surviving contact and no remaining tuples
in these calculations.

* For pairs through 21 take the critical cap. For each range
  in the table use its last depth as $N$ and the strict cap
  at its displayed slope.
* For all depths use strict $31/20$ with pair distance at
  least eight, strict $39/25$ with distance at least twelve,
  and strict $25/16$ with triples. The rows empty by dates
  33, 59 and 31 respectively in both domains.
* For triples with the critical cap use $N=64$ on units
  and $N=66$ on all odds. The rows empty at 64 and 59
  respectively. The earlier extinction in the second test is
  for this horizon only.

## 8. Certifying prescribed examples without a large inverse tree

Fix $n,D,y$ and $1\le\rho\le\theta$ with
$n\le D\le\lfloor\rho n\rfloor$. To prove $D=m_n$ and
$R\le\rho$, assume a path of duration $D$ is exhibited.
At date $i$ give a site $z$ with remaining depth $n-i$ and
duration $h$ the label $a=D-h$. Require every such site to obey
$$
 a\le F_i=\min(\lfloor\rho i\rfloor,D-n+i).
$$
At zero this excludes all shorter paths. At positive dates
it is exactly the required slope comparison, since
$h\ge n-i$. Label increments along a path are its gaps.

A last violation must have $i<n$, $a=F_i+1$ and
$F_{i+1}=F_i+2$ because the cap increases by one or two
and the actual label by at least one. Put
$$
 M=2^D y,\quad
 B=\sum_{j=i}^{n-1}3^{n-1-j}2^{F_j},\quad
 Q=3^{n-i}2^{F_i+1}.
$$
Expansion from that last violating site gives
$$
 M-B-3^{n-i-1}2^{F_i}\le Qz\le M.                           \tag{8}
$$
The extra term pays for the first label being one above cap.
Enumerate the odd integers here, respecting the source
convention, and check forward to depth $n-i$ for endpoint
$y$ and duration $D-F_i-1$. If none succeeds the cap holds
throughout. Now enumerate equality at any date by using
$Q=3^{n-i}2^{F_i}$ and dropping the extra term in (8).
At zero this lists the shortest sources. Equality at a
positive index with $F_i=\rho i$ certifies the exact slope.
This includes $i=n$ when $D=\rho n$, provided that a source
of duration $D$ exists.
These tests cover $O(n^2)$ candidate starts in total, since
$F_{i+j}-F_i\le\theta j+1$ makes each interval length $O(n-i)$.

The first depth of each table row has a pair $x,x+4$ with
the indicated slope, in both domains. The first triple in
each domain has the following data.

| Domain | $n$ | $D$ | $x$ | $y$ |
|---|---:|---:|---|---|
| Units | 65 | 102 | $1602058511774096398131405775003$ | $3254620628537281638783509886317$ |
| All odds | 67 | 105 | $24936727723879069800135145888923$ | $56992011430680722653953187772555$ |

The
[[theory/models_computation/tao_power_rate/L15342_ties_between_shortest_sources/evidence/_index|witness checks]]
use (8) and direct iteration on these data and the 17 pair
seeds. For the triples the list is exactly $x,x+4,x+12$
at slope $84/53$.

## 9. Padding every seed

Write $e=D-n$. For $t\ge0$ choose arbitrarily large $a\ge0$
so $Y=y+2\cdot3^{n+1}a$ has $2^{t+1}\mid Y+1$. This is
possible since $3^{n+1}$ is odd. Append $t$ gaps one,
with target $Y_t=3^t(Y+1)/2^t-1$. Each original shortest
source increases by $2^{D+1}3a$. Its duration becomes $D+t$.
For fixed $t$, targets agree modulo $3^{n+t+1}$ across
all these lifts. Thus the same reverse gap lists work
through depth $n+t$, with the same unit status. Each
integral predecessor of a positive odd integer is positive
odd and uses one trit in the reverse recursion. The trit
retained at the end fixes the unit test. A base suffix
attaining the slope extends with the added ones.

The checker verifies the seed at $t=0$ and $t=3e$. For
$t<3e$ any shorter path, extra shortest source or violating
suffix could continue to the latter case. Choose the same
lift meeting the stronger binary requirement and append the
remaining ones.

For $t>3e$ the target agrees with $-1$ modulo $3^t$.
A reverse word from $-1$ starting with gap greater than
one has first gap at least three. In magnitudes its inverse
step is $z\mapsto(2^gz+1)/3$. After the first edge the
magnitude stays at least three by integrality and oddness.
The ratio of successive magnitudes is at most
$2^{g-1}(7/9)$, since $2^gz\ge6$ at each step.
As $(9/7)^3>2$, no such word with excess at most $e$ has
length $3e$. Any reverse word from $Y_t$ of at least that
length in budget must therefore begin with gap one.
A possible shorter or additional shortest path has this
length. A slope violation at $i$ needs $i<e/(\rho-1)\le n$
and hence has it too, with excess at most $e$. Removing
the last forward gap reduces each possibility to $t-1$.
This proves the required persistence, including existence
of a tie at every depth from 22 onwards.

## 10. Closing the triple search under a periodic cap

We strengthen Section 7 for triples. Use a cap $f_i$ on
the label $a=D-h$ of Section 8, with $f_0=0$ and successive
increments one or two. For a candidate put
$$
 X=2^{a-f_i}z,\qquad l(X)=2^{v_2(X)},\qquad
 X'=(3X+l(X))/2^{f_{i+1}-f_i}.
$$
Now the coordinates are dyadic and being under the cap means
$l(X)\le1$. Equal coordinates at the same date imply equal
sites and labels. For two paths staying under this cap
from the current date through a common end at $n\le N$,
(7) in these coordinates gives
$$
 X-Y+\omega_i l(X)\le\beta_i,\quad
 \beta_i=\sum_{h=0}^{N-i-1}2^{f_{i+h}-f_i}3^{-h-1},\quad
 \omega_i=1-(2/3)^{N-i}.                                    \tag{9}
$$
Use both orders. This follows also by subtracting the two
recursions before normalization, since the labels grow by
at least one. Infinite horizons use $\omega_i=1$. The cases
below all have finite width sums.

### Detecting a violation

At a last violation the next cap step is two, the current
label $f_i+1$ and the actual gap one. Its image has label
$f_{i+1}$, so in normalized coordinates it is an odd integer
$u\equiv5\bmod6$. The parent is $(2u-1)/3$. For unit tests
require also $u\not\equiv5\bmod9$, exactly the condition that
the parent is a unit.

Call such images marks. Forward the existing marks by the same
rule as the winners. Discard any that go above the cap or
violate (9) against a winner. At each cap step of two insert
every new mark in the allowed width. If a mark meets any
winner, reject the row. Indeed the marked ancestor can use
that winner's continuation, contradicting the cap. Both
old and fresh meetings are tested. Even if signed coordinates
are used for a residue calculation, an actual path running
backwards from a positive odd site stays positive.

Conversely, on a specified path with a capped terminal, a
violation of the cap on any suffix would have a last one.
Its mark stays under the cap and within the widths until the
terminal, where it meets the path. Thus retaining **all**
possible marks tests sufficiency. For exclusions one can
discard extra marks, since each rejection still needs only one
actual violation.

### The finite rows

In every run initialized at date zero $f_1=1$. When testing
for a last violation we assume $D\le f_n$. These conditions
hold in the applications below.

Retain a sorted list of distinct winner coordinates, keeping
a partial meeting just once, and a set of marks. Write $m=3$
for units and $m=1$ for all odds. Use the following procedure.

1. Start with all triples of increasing offsets from zero
   divisible by four within $\beta_0-\omega_0$. The first
   gap is one. Take the smallest start modulo $4m$, equal
   to three modulo four, and require each start prime to three
   in the unit test. Begin with no marks.
2. Later store a row up to common translation by multiples of
   $2m$. Write $\epsilon=f_{i+1}-f_i-1$. On forwarding, the
   possible translations are multiples of $3m/2^\epsilon$,
   twice that on the very first step. Try each modulo $6m$
   **before inserting** fresh marks. This suffices for the
   residue of the new parent even in the unit test. A common
   translation by $2m$ in the old row preserves its low bits
   and translates every image by the indicated amount. Along
   an actual lifted path the translations thus preserve the
   histories of the marks already present. The reduction
   after insertion forgets no needed parent test.
3. Check the cap and (9) on the winners, testing the least
   as $Y$. For each mark use both comparisons with the
   winners. Keep the row only if it passes and has no marked
   meeting. Test every full triple meeting before going on.
   Reduce by subtracting the same multiple of $2m$ from
   every coordinate, placing the least winner in $[0,2m)$.

All dyadics in a run are multiplied by a fixed power of two.
The program fails if a division is inexact. A length-one
winner list surviving the tests is also a failure. The
[[theory/models_computation/tao_power_rate/L15342_ties_between_shortest_sources/evidence/_index|computations]]
below reached no such contact.

For units take $F_i=\lfloor25i/16\rfloor$, $f=F$ and infinite
horizon. At positive dates the transition depends only on
the reduced row and phase modulo 16. The graph of all
reachable rows closes with 43092 vertices including initial
rows, using scale $2^{34}$. This excludes $R\le25/16$.

For all odds use scale $2^{42}$ and the following two runs,
combining equal rows at each date. In the strict case use
$f_i=\lfloor(261i-1)/167\rfloor$ at positive dates and
infinite horizon. In the weak case use $\lfloor261i/167\rfloor$
and $N=521$.

| Test | Row expansions | Largest row set | First empty date |
|---|---:|---:|---:|
| Strict | 28267 | 1592 | 347 |
| Weak | 135732 | 1653 | 521 |

Thus every all-odd triple has $R\ge261/167$, strictly through
521. For attainment the gap list $O$ in the evidence has
length 522 and duration 815. Choose the least positive start
$x\equiv1\bmod3$ with these gaps and odd endpoint, as in
Section 11. At its endpoint the Section 8 check finds just
$x,x+4,x+12$ at duration 815 and exact slope $261/167$.
The same check passes with $3(815-522)=879$ extra ones.
Section 9 proves attainment for every $n\ge522$.

## 11. Repeating a unit triple

Use gap lists $P,B,W$ given in the evidence. Any prescribed
list of duration $d$ ending odd determines one odd start class
modulo $2^{d+1}$. Begin at the odd class modulo two and reverse
each gap $g$ by $z\mapsto(2^g z-1)/3$ modulo the enlarged
power of two. A starting trit can be imposed independently.
For a reference start $u$ and end $v$ the following are direct
checks. The last column is the duration on the other path
minus the reference duration.

| Word | Length | Duration | Other start | Other end | Difference |
|---|---:|---:|---|---|---:|
| $P$ | 92 | 143 | $u+4$ | $v$ | 0 |
| $P$ | 92 | 143 | $u+12$ | $32v+831$ | $-5$ |
| $B$ | 16 | 25 | $32u+831$ | $32v+831$ | 0 |
| $W$ | 222 | 347 | $32u+831$ | $v$ | 5 |

One lift suffices in each check. If the duration difference
is $e$, the initial linear coefficient is the final one
times $2^e$. A change of reference start by $2^{d+1}a$
therefore preserves both sets of gaps and the affine
relation at the end.

For $r\ge0$, $0\le s<16$ integral use the word
$$
 P B^r W 1^s,\qquad p=92+16r,\quad j=p+27,\quad n=p+222+s .
$$
Choose a start $x\equiv1\bmod3$. The table gives three
unit starts $x,x+4,x+12$ meeting at the same duration.
Set $G_i=\lfloor(25i+1)/16\rfloor$. We certify the cap
$f_i=F_i$ before $j$, $f_i=G_i$ from $j$ onwards.

First take $s=15$. Use Section 10 with the given reference
path, retaining all marks within absolute distance 40.
This suffices by (9), since
$$
 \max_{0\le i<16}\sum_{h\ge0}2^{G_{i+h}-F_i}/3^{h+1}
     =303081610/9492289<40,
 \qquad 9492289=3^{16}-2^{25}.
$$
Direct calculation with $r=0,1$ at scale $2^{50}$ gives
the following facts. The reference stays under the cap,
attaining $16H_j(x)-25j=1$, and no mark meets it. At the
end of $P$ and again after $B$, the reference duration equals
$F_i$ and the reference site is five modulo six. At each
of these cuts the offsets of all retained marks from the
reference, multiplied by 16, are
$$
 -544,-538,-480,-376,-288,71,72,96,320,384 .
$$

To transfer this check, consider $P$ or one $B$ block.
Its initial reference trit is fixed. Two choices of its
reference start differ by a multiple of $3\cdot2^{d+1}$.
If the block ends at date $b$, the normalized translation
at date $i$ in the block is then a multiple of
$2^{F_b-f_i+1}$, and is divisible by nine after at least
one step. This follows by multiplying the initial difference
by three at each step and dividing by the cap powers. It
preserves the low bits, the fresh mark tests modulo 18,
and all offsets. After another repeat the absolute caps shift
by 25 with no change to their increments. The ten offsets
therefore return after each block, with no contact inside.

At the start of the closing piece $W1^{15}$ choose a lift
congruent to the tested representative modulo $2^{f_n-f_p+1}$.
This preserves the closing gaps and the same translation
argument applies even if the final reference is below cap.
The preceding word with its prescribed starting trit fixes
one odd class there modulo $2\cdot3^{p+1}$, since changing
the original start by $3\cdot2^{F_p+1}$ changes that site by
$2\cdot3^{p+1}$. The two congruences are compatible, since
both prescribe oddness, and the trit there is fixed by the
last gap one of the preceding word. There are infinitely
many positive lifts. Thus the mark test excludes every
violation for these lifts. For smaller $s$, a violation at
the earlier endpoint could append the remaining ones and
contradict the same check. The equality at $j$ persists.

The cap implies minimality at zero and $R=25/16+1/(16j)$,
using equality at $j$. There are exactly three winners.
Indeed the displayed width sum at zero is $158259269/9492289<17$,
so (9) bounds their span strictly below 16. Four winners
spaced by multiples of four would be consecutive in that
spacing, forcing a multiple of three.

## 12. Why the delay is at least 195

Let $n\ge394$, $s=(n-394)\bmod16$ in $[0,15]$ and
$j=n-195-s$. Thus $j\ge199$ and $j\equiv7\bmod16$.
Section 11 supplies the upper bound by taking
$r=(j-119)/16$. Suppose a unit triple has
$$
 R<25/16+1/(16j).
$$
Write $K_i=m_n-m_{n-i}$ and $J=j+16$. If $16K_i-25i=1$
then $i>j$ and $i\equiv7\bmod16$, hence $i\ge J$.
A defect two would require $i>2j$ and $i\equiv14\bmod16$,
so $i\ge2j+16>j+210\ge n$. Larger defects require $i>3j$.
Thus we may use cap $F$ before $J$, then $G$, with horizon
$N=J+194\ge n$.

Up to $J-1$ the infinite $F$ graph still covers all
possible prefixes. Indeed at $J-1$ its $\beta$ exceeds the
new finite $\beta+1-\omega$ by more than $1/100$. This is
one rational comparison with representative dates 6 through
201. It propagates backwards by
$$
 3\beta_i=1+2^{f_{i+1}-f_i}\beta_{i+1},\qquad
 3(1-\omega_i)=2(1-\omega_{i+1}).
$$
Since $l(X)\le1$ the earlier graph thus has room for every
actual winner, and a marked meeting still contradicts the
cap. No triple can have met by that cut.

Delete vertices of indegree zero in simultaneous rounds
from the graph of Section 10. After 76 rounds 12819 remain.
A walk of length at least 76 must end there, by induction
on the rounds. Of these vertices 956 have phase six,
the phase at $J-1$. Starting with all those rows and using
the finite widths and cap increments from $J$ onward takes
108649 row expansions. The largest row set has size 3262.
There is no contact and the set is empty at $J+191$.
This contradicts the proposed triple and proves the lower
bound.
