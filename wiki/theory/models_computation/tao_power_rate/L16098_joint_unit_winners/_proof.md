---
name: theory/models_computation/tao_power_rate/L16098_joint_unit_winners/_proof
desc: |
  Count deviations from exact potential growth. Low ranks
  force a short tie pattern. A long interval at the remaining
  rate forces two shifted odd paths incompatible with that rate.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16098_joint_unit_winners/_proof

***

Use the escaping levels of
[[theory/models_computation/tao_power_rate/L16098_joint_unit_winners/_index|the joint winner estimate]].
We use binary logs throughout. The earlier inputs are the
transition and rank estimates in L15344 and a finite path
comparison from L15341.

## 1. Counting deviations

For a site $x$ of label $h$ at level $j$ put
$C(x)=P3^j2^{-h}-x$. Write
$F_j=2^{k_j}w_j$ and $R_j=P3^j-F_j=2^{k_j}Z_j$.
By [[theory/models_computation/tao_power_rate/L15344_label_records_and_direct_returns/_proof|L15344, Sections 1–3 and 5]]
the levels and extrema are well defined, $P$ exists and is
positive and finite, $C(x)\ge1$, and $3C(x)=1+2^{g(x)}C(Sx)$.
In fact $C(x)>1$, since equality would force every future gap
to be one and $2^t\mid x+1$ for all $t$. We also have
$\limsup (\log R_j)/j=\Lambda$.

Suppress subscripts and write primes at the next level. We
use the following transition rules from the same sections.
$$
 \ell=k'-k,\quad 0<c=2^\ell w'-3w\le1,\quad
 3Z=c+2^\ell Z',\qquad R'/R=3-c/Z.
$$
On a direct return $1\le\ell=g(w)\le4$, $c=1$, and
$w'\equiv2^\ell\pmod3$. If $\ell\ge3$ then $w\equiv1\pmod3$.
A change without a direct return is a switch
$\ell=-v<0$ with $c=b/2^v$ and $w'=3\cdot2^v w+b$ a unit,
$0<b<2^v$. No winner is $3\bmod16$.

Use the thresholds and potential of L15344, Section 6,
$$
 \begin{gathered}
 (A_0,\ldots,A_9)=(12,14,18,23,42,60,84,116,164,228),\qquad
 A_{i+2}=2A_i\quad(i\ge8),\\
 r=\max\{i:A_i\le12Z\},\qquad I=2k+r.
 \end{gathered}
$$
In particular $r=4$ means $7/2\le Z<5$. Checking the
endpoints and using doubling gives $|I-2\log R|\le2$.
Let $u_j$ indicate that level $j$ meets either test on the
card. The potential increases by at least two everywhere
and by at least three at failure of the first test. Thus
$I'-I\ge3-u$. Put $d_j=u_j+\max(0,I_{j+1}-I_j-3)$.
Then
$$
 D_n:=\sum_{j=0}^{n-1}d_j\le2U_n+I_n-I_0-3n.              \tag{1}
$$
Where $d=0$ both tests fail and $r'=r+3-2\ell$.

At a failure a different odd $x$ has label $k+a$, $a\ge0$.
The error
$$
 E=2^a(x+1)-w=Z-2^a(C(x)-1)
$$
is odd and $3\le E<Z$. Indeed if cheaper, $x$ is a
nonunit and comparison with the unit $4x+1$ at label $k+a-2$
gives $0<w-2^ax\le2^{a-2}$. This forces $a\ge2$ and
$E\ge3\cdot2^{a-2}$. If dearer use $2^a x-w\ge1$ and
oddness. In particular $a\ge3$ requires $E\ge7$. On following
an actual path with gap $g$ the relative label and error become
$$
 a'=a+g-\ell,\qquad
 E'=2^{-\ell}(3E-c+2^a(2^g-2)).                             \tag{2}
$$
Since every actual arrival is a unit, $2^{a'}\le E'<Z'$ even
for $a'<0$. The same rules apply to the true path from $w$.

## 2. Low ranks

We show that $r_i\ge5$ if every $d_j$ vanishes from $i-60$
through $i+60$. Throughout that interval $r\ge3$ since
$Z>3$. At a rank $q=3$ or $4$ with the next fourteen ranks
at least $q$, index from this level and put
$B_t=2^{k_t-k_0}$ and $M_t=2^{\lfloor3t/2\rfloor}$. Then
$$
 B_t=2^{(q+3t-r_t)/2}\le M_t,\qquad
 B_t Z_t<M_t\begin{cases}5&t\text{ even},\\7&t\text{ odd}.
 \end{cases}                                               \tag{3}
$$
Indeed $r_t-q$ has parity $t$. Check
$2^{(q+(t\bmod2)-r_t)/2}A_{r_t+1}/12$ through rank 11
and use doubling thereafter. The same calculation at $q=5$
gives $B_t\le M_t$ and $B_tZ_t<7M_t$ at even $t$ for as
long as the ranks stay at least five and deviations vanish.

Here we use precisely the local calculation of
[[theory/models_computation/tao_power_rate/L15341_shortest_paths_and_normalized_cost/_proof|L15341, Section 2, from “A short integer calculation” through “Shorter sources and ties”]].
To check the transfer take the actual path first from $w_0$
and then from any rival. The absolute label power, cost,
error, and winner increment there are respectively
$B_t2^{a_t},B_tw_t,B_t E_t,B_tc_t$, where the cost listed
is the winning cost. Multiplying (2) by $B_{t+1}$ gives
that proof's recurrence (2). The true label increases by
positive gaps and the parities give the same congruences.
The caps on $B_t$ and on the absolute error through row 14
are exactly (3). These suffice for the eleven backward
comparisons starting at the strict row 12 and the translated
comparisons starting two rows later. There is no terminal.
The gap cap, residue condition for a direct gap at least
three, and cheaper nonunit comparison are those of Section 1.

Consequently the first gap of $w_0$ is at most two and
there is no cheaper nonunit or higher odd label. The only
possible rival is $w_0+2$ at the same label. Its first
three gaps are $2,1,1$ against the winner's direct $1,1,2$.
In particular $w_0\equiv7\pmod{32}$. A failed direct one
has $Z\ge11/3$ by L15344, Section 6, impossible at rank
three. Dropping the last fourteen levels thus leaves ranks
at least four. Dropping fourteen more ensures that each
remaining four has the stated tie. Its next ranks are
$5,6,5$ and $27Z_0=19+16Z_3<131$.

## 3. Looking back from a four

Normalize the label of an ending rank four to zero. Look
back to the first previous four or for 18 steps, whichever
comes first, within the interval of Section 2 after its
right truncation. The last change must be two, three, or
four by the rank relation. The [finite calculation](evidence/main.py)
gives these necessities.

* The last two changes are $2,2$, or the last three are
  $-2,4,3$.
* In the latter case, if the search stops on a previous
  four, the changes between the two fours are
  $1(12)^m(-2,4,3)$. Here $m=0$ is incompatible with the
  direct $1,1,2$ already forced at the previous four.

The following describes the full enumeration. Begin with
rank four, winner $7\bmod32$, possible residues $1,2$
modulo three, and strict cap $131/27$ for $Z$. Each earlier
label $k$ at distance $t$ is negative, since
$2k=4-r-3t$. Retain the winner modulo $2^{5-k}$. Given
the next rank $r'$ try $-r'\le\ell\le4$ excluding zero
and requiring $r=r'-3+2\ell\ge4$. This includes all switches.
There $b$ is the residue of $w'$ modulo $2^v$ since
$k=k'+v<0$. Check the required arrival modulo three.
Propagate the next cap $V'$ by
$$
 V=\min(A_{r+1}/12,(c+2^\ell V')/3),\qquad
 w=(2^\ell w'-c)/3\pmod{2^{5-k}} .
$$
The latter formula clears the switch denominator before
inverting three. Reject $V\le A_r/12$, even $w$, the
residue $3\bmod16$, or a four failing $w\equiv7\pmod{32}$.

Lift the binary representative by one modulus and generate
the following winners using the prescribed changes. Check
the actual path from that lift. For each permitted initial
residue modulo three also require some rival. Try odd
$3\le E<V$ and $a\ge0$ with $3\cdot2^a\le4E$ and
$2^{a+1}\mid w+E$. This makes $x=(w+E)/2^a-1$ odd.
If $E<2^a$ require $a\ge2$ and $w+E-2^a\equiv0\pmod3$
using the chosen ternary residue. For both true paths check
$E<V$ on every row through the ending four and $E\ge2^a$
after each arrival, updating the relative label each time.

No true absolute label can exceed two, since labels increase
and at the ending four an actual arrival has $2^a\le E<5$.
A change in the starting binary lift by $2^{5-k}t$ changes
the competing source at absolute label $h$ by $2^{5-h}t$.
Under each step the same formula holds with an extra
factor three, for winners and actual paths alike. Thus
cost differences are unchanged. Each gap preserving a label
at most two, and any overflow above two, is distinguished
by the retained bits. Initial residues modulo three are tested
separately and all true arrivals are units. This justifies
one lift even if it has a different residue modulo three.

Stop on $2,2$ as soon as it is seen at the end. The numbers
still continuing at depths one through eighteen, grouped
by final changes two, three, and four, are
$$
 \begin{aligned}
 &1,2,4,14,47,157,541,182,148,40,47,19,23,8,9,1,0,0,\\
 &1,2,7,23,77,260,654,289,307,157,207,110,147,85,107,52,69,36,\\
 &1,2,7,24,82,283,280,38,21,0,0,0,0,0,0,0,0,0 .
 \end{aligned}
$$
The middle row has one first return at each even depth
from four through eighteen. There are no others. The code
checks each returned word and each suffix surviving depth 18.

## 4. The two endings

For $2,2$ the last two winners $q,y$ are both one modulo
three, so $y+2$ is a nonunit. The penultimate rank is five,
$q=(4y-1)/3\equiv9\pmod{32}$, and $E=3$ or 5 there.
At five the only possible rival is $q+4$ by parity. Its gap
is at least three, so $C(q+4)\ge3$ and $Z\ge7$, impossible.
At three the candidates are $q+2$ and $(q+1)/2$. The latter
has gap at least four, giving $C\ge17/3$ and again $Z>7$.
Thus only the nonunit $q+2$ remains. This gives exactly the
paired tie counted on the card, contradicting $d=0$.

For the other ending write $w$ at the start of $-2,4,3$ and
$y$ at its end. The starting rank is five. The switch has
$b=1$ since $b$ is odd, $b<4$, and $3\nmid b$.
Then $32y=27w+7$ and $w\equiv539\pmod{1024}$.
Again $E=3$ or 5.

* At three the only possibility is $w+2$. Its gaps $3,1,2$
  give errors $59,11,5$ by (2), contradicting $Z_y<5$.
* At five $a=1$ gives gaps $1,1,1$ ending at $2y+7$ with
  relative label $-1$ and error four. As $y\equiv7\pmod{32}$,
  its next gap is at least six. Against the direct one
  the new error is at least 21, impossible at rank five.
* At five with $a=2$ we have $x=(w+1)/4$. The site
  $4x+1=w+2$ reaches $Sx$ in two more shortcut steps than
  $x$, so it has the same label as $w$. This gives the
  excluded rival of error three.
* The remaining option is five with $a=0$. Three ones lead
  to $4y+15$ at relative label $-2$, error four. Its gaps
  $1,2,2$ against $1,1,2$ give relative label $-1$ and error
  six at the rank five three levels after $y$. Thus for
  the winner $z$ there, $2z+11$ occurs and $Z_z>6$.

Another four occurs within fourteen levels after $z$.
Otherwise (3) for initial rank five and the recurrence for
$Z$ give
$$
 Z_z<\sum_{t=0}^{13}M_t/3^{t+1}+7M_{14}/3^{14}
     =5+2(8/9)^7<6.
$$
So the preceding four is at distance at most 17 from the
new one. The ending $2,2$ is excluded as above. The return
word in Section 3 forces changes at $z$ beginning with
$1,2$ or $-2,4,3$. In either case $z\equiv3\pmod4$,
so $2z+11$ has gap two. In the first case the new error
is nine at relative label zero, giving the next winner
plus eight. That winner has gap two, so the site has gap
at least two and the following error is at least seven at
rank five. In the second case the new error is 75. The
next two errors are at least $14,41/8$ by (2), impossible
at rank four. This completes the local exclusion. It uses
at most 18 previous levels and $17+28$ subsequent levels,
within the specified radius 60.

## 5. A long alternating path

Suppose $D_n<\delta n$ for arbitrarily large $n$, where
$\delta=2\cdot10^{-7}$. At most $121D_n+120$ levels of
$0\le j<n$ have rank below five, by the local exclusion.
Let $N=\lfloor n/2\rfloor$. The gain of $\log R$ to level $N$
is at most $3N/2+D_n/2+2$, by the definition of $d$ and
the bound on $I-2\log R$. Each gain is at least one, and
at ranks at least six it is at least $\log(20/7)>1.51$.
Thus at least
$$
 (0.01N-D_n/2-2)/0.51-121D_n-120>0.005n
$$
levels before $N$ have rank five for large $n$.

Put $\epsilon=5\cdot10^{-5}$. We can choose a rank-five
level $i$ there with $i\ge60$, the preceding 60 deviations
zero, and
$$
 \sum_{j=i}^{i+t-1}d_j\le\epsilon t\qquad(1\le t\le n-i).
                                                               \tag{4}
$$
Indeed, take the first start violating (4), select a witnessing
interval, and repeat beyond its end. These disjoint intervals
cover all violating starts and have total length at most
$D_n/\epsilon$. The other restrictions remove at most
$60+60D_n$ more starts, and $\delta/\epsilon+60\delta<0.005$.

By integrality the deviations vanish from $i$ through
$i+15060$. Therefore all ranks through $i+15000$ are at
least five. Indexing from $i$, (3) gives $B_t\le M_t$
and $B_{15000}Z_{15000}<7M_{15000}$. Expanding the recurrence,
$$
 Z_0
   =\sum_{t=0}^{14999}\frac{B_tc_t}{3^{t+1}}
     +\frac{B_{15000}Z_{15000}}{3^{15000}} .
$$
Here every subscript is relative to $i$.
With $M_t$ and coefficients one, the infinite series sums
to five. The displayed tail can exceed the corresponding
infinite tail by at most $2(8/9)^{7500}$. Any $B_t<M_t$
through $t=10010$ loses at least $M_t/(2\cdot3^{t+1})$,
at least $(8/9)^{5005}/8$, larger than this surplus.
The smallest such term is at $t=10009$, since the even
and odd subsequences each decrease by a factor $8/9$
and the term at $10010$ is $(8/9)^{5005}/6$.
As the starting $Z$ is at least five, every such cap is
attained. Thus the first 10010 changes are direct alternating
gaps $1,2$.

Now take level $i+2$ as origin, with all subscripts relative
to it. The rank there is five. Put
$$
 D=v_2(w_0+5),\qquad L=2\lfloor(D-1)/3\rfloor,\qquad
 x_j=S^jw_0,\quad h_j=k_0+\lfloor3j/2\rfloor,\quad
 a_j^*=5+2(j\bmod2).
$$
Following $m$ pairs of gaps $1,2$ is equivalent to
$2^{3m+1}\mid w_0+5$. Indeed a pair sends $x+5$ to
$9(x+5)/8$, with odd endpoint. Conversely divisibility
by 16 of $x+5$ forces the pair, and induction applies.
Thus $L\ge10000$ and
$$
 Y_j:=3^j2^{k_0}(w_0+5)=2^{h_j}(x_j+a_j^*)\quad(0\le j\le L).
$$
Use the geometric definition of $Y_j$ also beyond $L$.

All levels through relative date $D$ fit before the cutoff
for large $n$. Indeed, at original date $s=i+2$ we have
$\log R_s\ge s-O(1)$ and rank five, giving $k_0\ge s-O(1)$.
Since $2^{k_0}w_0<P3^s$, this implies
$D\le(\log3-1)s+O(1)$ and $s\le n/2+2$.
From (4), $I_0=2k_0+5$, and $|I-2\log R|\le2$, we get
$$
 \log R_j\le k_0+4+(3/2+\epsilon)j\qquad(0\le j\le D).    \tag{5}
$$
Here (4) bounds the sum of deviations by $\epsilon(j+2)$
after the change of origin.

## 6. A companion and the first switch

At the origin there is an odd site $z$ of relative label
$0\le a\le2$ satisfying
$$
 2^a(z+1)=w_0+5,\qquad Z_0-5=2^a(C(z)-1)>0.                \tag{6}
$$
Indeed $w_0\equiv11\pmod{16}$ and failure at rank five
gives an odd rival with error three or five. Five works
directly. Three requires $a=0$ and $x=w_0+2$ by parity.
This $x$ has gap three, and its image has gap-one parent
$(w_0+1)/4$ with label $k_0+2$, giving (6).
In particular $R_j>Y_j-F_j$ because the difference equals
$3^j2^{k_0}(Z_0-5)$.

We claim that $w_j=x_j$ through $0.97L$. Otherwise let $s$
be the first different date, and $T=\lfloor0.995L\rfloor$.
At $s$ the winner is strictly cheaper than $x_s$. For
$1\le j\le T$, (5) gives $k_j\le\log R_j<k_0+D$, since
$D\ge3L/2+1$ and $L\ge10000$. Hence
$b_j=2^{-k_j}Y_j-w_j$ is an odd integer prime to three.
Whenever $F_j<2^{h_j}x_j$, we have
$$
 2^{k_j}b_j>2^{h_j}a_j^* .
$$

At such a date $b_j$ cannot be $1,5,7$. To see this, go
back an even number $t$ of steps from $j$ to date one or
two. These dates still have the known direct winners.
Starting at $-b_j$, reverse the fixed point $-1$ or the
negative cycle $-5,-7$ with gaps $1,2$. The total reversed
duration is $p=t$ or $3t/2$, respectively. Apply the same
reverse gaps to $w_j$. At each gap $g$, a shifted value
$w+b$ becomes $2^g(w+b)/3$ since the negative phase follows
the same inverse. Initially $3^j\mid w_j+b_j$, so every
inverse is integral, and even the last shifted value remains
divisible by three. The positive inverse $(2^gw-1)/3$
is then positive, odd, and prime to three since the negative
phase is a unit modulo three. Its final cost at date $j-t$
is $Y_{j-t}-2^{k_j-p}b_j$. This beats the known winner,
since $p\le3t/2$, $h_j-h_{j-t}=3t/2$, and
$a_j^*=a_{j-t}^*$, a contradiction.

We have $b_j\ge11$. Thus $Y_j-F_j$ grows by the factor
$3-c_j/b_j\ge32/11$, whereas $Y_j-2^{h_j}x_j$ grows
by $3-1/a_j^*<32/11$. Strict inequality persists through
$T$ by induction. At $s$ the larger difference already
exceeds $2^{k_0+3s/2}$. Since $\log(32/11)>1.54$ and
$0.04(T-s)>4+\epsilon T$ for $L\ge10000$, this contradicts
(5) at $T$.

## 7. Two companions

Choose an even $v=2m$ in $[0.963L,0.969L]$ where both
tests fail. There are at least $0.003L-1$ candidate dates
and at most $\epsilon(L+3)$ successes by (4). The winners
are direct through $v$, so
$$
 w_v+5=(9/8)^m(w_0+5),\qquad Z_v-5=(9/8)^m(Z_0-5).
$$
Thus $v_2(w_v+5)=D-3m\ge4$. If $Z_v<6$ then $5<Z_v<6$
and (6) applies at $v$. For an odd site $q$ with
$b=v_2(q+1)$ the first $b-1$ gaps are one, since a gap
one multiplies the shifted site by $3/2$. The next gap
is at least two. There $C\ge5/3$, so iterating back gives
$C(q)-1\ge(2/3)^b$. Applying this to the new companion
with $b=D-3m-a$ gives
$$
 Z_v-5\ge(2/3)^{D-3m}.
$$
This is automatic when $Z_v\ge6$.

The first companion in (6) follows gap one for at least
$3m\le D-a-1$ steps. At that time its cost plus its label
power equals $Y_{3m}$. It is then a unit, so $F_{3m}$
is at most its cost. Consequently
$$
 R_{3m}\ge 3^{3m}2^{k_0}(Z_0-5)
       =2^{k_0+3m}3^m(Z_v-5).
$$
Taking logs contradicts (5), because
$$
 (\log3-1.5)m-(\log3-1)(D-3m)>4+3\epsilon m .
$$
For the last inequality use $1.584<\log3<1.585$,
$m\ge0.4815L$, $D\le1.5L+3$, and $3m\le1.5L$.
The resulting linear bound holds already at $L=10000$
and improves with $L$.

Thus $D_n\ge2\cdot10^{-7}n$ for all sufficiently large $n$.
Apply (1) with $\limsup I_n/n=2\Lambda$ to obtain the stated
lower density.
