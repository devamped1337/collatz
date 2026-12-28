---
name: theory/models_computation/tao_power_rate/L16010_tripling_witnesses_from_the_first_odd_run/_proof
desc: |
  Track the components of the endpoints of odd runs. Exchange
  the last step using the lift test, then count the resulting
  classes and the transfers from negative offsets.
tags: []
sources: []
created: 2026-12-27T07:27:23Z
updated: 2026-12-27T07:27:23Z
---

# theory/models_computation/tao_power_rate/L16010_tripling_witnesses_from_the_first_odd_run/_proof

***

Use the notation of [[theory/models_computation/tao_power_rate/L16010_tripling_witnesses_from_the_first_odd_run/_index|the statement]].
The proof assumes a least miss until the converse about
preservation. All meeting arguments allow different dates.

## Missing and hitting exponents

Put $F_i$ equal to the meeting component of $3^i u-1$ for $i\ge1$.
Following $t$ initial odd steps gives
$$
 T^t(2^t3^b u-1)=3^{t+b}u-1.
$$
In particular $F_i=H$ for $1\le i<k$ by minimality, and $F_k=M$.
The least miss is odd and $3\bmod4$ since $(3m+1)/4<m$ in
the odd class $1\bmod4$. Thus $k\ge2$.
In fact $3^k u\equiv3\bmod4$. Otherwise $r=3^{k-1}u-1$
is $2\bmod4$, and $r,3r+2$ both reach $(3r+2)/4$ after two
steps. This would give $F_{k-1}=F_k$. Applying the same identity
at $r=3^k u-1$ gives $F_{k+1}=M$.

If $m\equiv2\bmod3$ then $(2m-1)/3<m$ reaches $m$, impossible.
Hence $3\nmid u$ and either $p=m/3$ or $p=(2m+1)/3$ is integral,
odd and below $m$. Its triple belongs to $F_k$ or $F_{k+1}$,
respectively. In either case $p\equiv1\bmod4$ by reduction of $3p$
modulo four. The odd part of $3p+1$ is $u$.

## The return to the component of one

For $x=8v-1$ use
$$
 T^3(3x)=9v-1=T^2((x-1)/2).                                      \tag{R}
$$
In particular $3m$ hits one if $k\ge3$. When $k=2$ put
$y=T^3m=(9u-1)/2$. It is odd by the preceding congruence.
Here $u>1$, since $3$ reaches one. Indeed $m>7$ since
$7,11,17,26,13,20,10,5,8,4,2,1$ is a path and $3$ reaches $5$. If $y\equiv1\bmod4$,
then $T^2y=(27u-1)/8<4u-1=m$, impossible. Hence
$v=(y-1)/2$ is odd and $v<m$. Now
$$
 T^2(3m)=9u-2=4v+1,\qquad T^2(4v+1)=3v+1=2Tv.
$$
This proves $3m\in H$ in all cases. If $3p=2m+1$,
equation (R) gives $9p\in M$ instead.
In particular the two cases predict different labels for $9p$.

## Negative offsets

Extend the same arithmetic map to the integers temporarily.
For an odd $z>0$ with $-z$ eventually reaching $-1$, let $h_z$
be its first such date and $e_z$ the number of even departures
before then. Since $T(-1)=-1$ and that departure is odd, for every
$t\ge h_z$ the number of odd departures from $-z$ through $t$
steps is $t-e_z$. At a step before $t$, adding $2^t v$ initially
changes no parities and the current difference is multiplied by
$3/2$ or $1/2$ according to parity. Thus, with
$x=2^t3^b u-z$ and $b\ge0$,
$$
 T^t x=3^{t+b-e_z}u-1,\qquad
 T^t(3x)=3^{t+b+1-e_{3z}}u-1                                     \tag{1}
$$
as soon as $t\ge h=\max(h_z,h_{3z})$, if both dates exist.
We use only positive starts. The two exponents differ by
$g=1+e_z-e_{3z}$ independently of $t,b$.

For $g>0$ take $t+b=k-1+e_{3z}+s$, $s\in\{0,1\}$.
If $1\le k+s-g<k$, then $x$ hits and $3x$ is in $M$.
Each $t$ from $h$ through that sum gives one witness.
They are distinct since $v_2(x+z)=t$ and the odd part determines
$b$. For the reverse direction $z=1$ gives $(h_1,e_1)=(0,0)$
and $(h_3,e_3)=(3,2)$. Taking $t+b=k$, $3\le t\le k$ gives
the initial $k-2$ sites $x=T^b m$ in $M$, with $3x$ in $H$.
This also follows from $T^3(3x)=T^2((x-1)/2)$ at $x\equiv7\bmod8$.

Here are two positive-gap choices, verifiable by the two arithmetic
branches on magnitudes $w\mapsto w/2,(3w-1)/2$.

| $z$ | $(h_z,e_z)$ | $(h_{3z},e_{3z})$ | $g$ | $t+b$ |
| --- | --- | --- | --- | --- |
| 57 | $(20,11)$ | $(9,8)$ | 4 | $k+7+s$ |
| 409 | $(34,18)$ | $(15,12)$ | 7 | $k+11+s$ |

For $57$, the two counts are $(k-12)_+$ and $(k-11)_+$.
For $409$ they are $(k-22)_+$ and $(k-21)_+$, so the combined
count for this second row is $(2k-43)_+$. All these $x$ exceed
$m$ because $2^t3^b\ge2^{t+b}$. Their residue classes are
disjoint already modulo $64$. The two lists need not be
counted separately from $q$ to obtain the stated bounds.

## The second witness

For odd $z=2^h v-1$ with $v$ odd, put $G(z)=[3^h v\equiv3\bmod4]$.
Write $z\sim z'$ for meeting. If $G(z)$ then $z\sim2z+1$
by the identity for $r,3r+2$ above. Otherwise
$z\sim\operatorname{odd}(z-1)$, where odd removes powers of two.
Indeed if $h\ge2$, $(z-1)/2$ is odd and passes $G$.
If $h=1$, failure requires $z\equiv5\bmod8$, and $z=4v'+1$
with $v'$ odd gives $z\sim v'$ by the calculation above.
Also $m\not\equiv4\bmod9$, since otherwise the smaller odd
$(8m-5)/9$ reaches $(4m-1)/3$, then $2m$, then $m$.

Put $y=(3^k u-1)/2$, an odd site of $M$. If $G(y)$ holds then
$3^k u=2y+1\in M$. Since $3u<m$ (we may take $m>7$ by the
orbits of 3 and 7), choose $2\le j\le k$ first with $3^j u$
missing one, and set $q=3^{j-1}u$. The whole lower neighboring
row is known:
$$
 3^i u-1\in H\quad(1\le i<k),\qquad 3^k u-1\in M.
$$
In particular $q-1\in H$ since $j-1<k$, and $q\not\equiv7\bmod8$. Otherwise (R) makes $3q$
meet $(q-1)/2$, which hits. Furthermore
$$
 G(3q)=[j<k].                                                      \tag{2}
$$
If $j<k$ then $3q-1$ hits, so failure of $G(3q)$ is impossible.
If $j=k$ then $3q=2y+1$ and the lift test flips from true to
false. In either case $3q+1\in H$ since $q$ is odd and hits.
For $j<k$ the two neighbors both hit. For $j=k$ the left neighbor
and $3q$ belong to $M$.

If $G(y)$ fails then $a=v_2(y-1)\in\{1,2\}$, since
$y\equiv1\bmod8$ would pass. Put
$$
 q=\frac{3^{k-1}u-1}{2^{a+1}},\qquad 3q=\frac{y-1}{2^a}\in M .
$$
Here $q$ hits by $F_{k-1}=H$. Since $3q\ge m$,
$(2^{k+a+1}-3^k)u\le2^{a+1}-3$. For $a=1$ this excludes
$k=2,3$, and for $a=2$ excludes $2\le k\le5$ by substitution.
For $a=1$, $G(3q)$ is true since $2(3q)+1=y$ fails.
If also $k=4$, then $3q\equiv3\bmod4$ or else
$T^2(3q)=(243u-5)/16<16u-1$.

In both cases $m\le3q\le3^k u\le(m+1)^{\log_2 3}$.
Writing $3p=\delta2^k u-1$, $\delta\in\{1,2\}$, equality in
the first branch would force $u=1$ and $3^j=\delta2^k-1$,
impossible modulo eight since the right side is 7 for $k\ge3$,
and at $k=2$ it is at most 7. In the second branch equality
requires $(3^k-\delta 2^{k+a+1})u=3-2^{a+1}$. At the allowed
$k$ the coefficient is positive except when $\delta=2$ and
$(a,k)=(1,4),(1,5),(2,6)$, with coefficients $-47,-13,-295$.
None works.

## The restricted set

In the table defining $E$, the first four rows separate by
$v_3(q)$ and, when it equals two, by $u\bmod4$. The last
two require different nonzero residues of $q$ modulo three.

To check coverage in the first branch, $3^j u\ge m$ implies
$k\le3$ for $j=2$ and $k\le4$ for $j=3$. At $j=2,k=3$ one
has $u\equiv1\bmod4$ and $u>1$, so
$T^2(9u)=(27u+1)/4<8u-1$, impossible. Thus $k=2$ and the
short-run argument gave $y\equiv3\bmod4$, i.e. $u\equiv7\bmod8$.
At $j=k=3$ one has $u\equiv1\bmod4$. At $j=3,k=4$ one has
$u\equiv3\bmod4$, and $T^2(27u)=(81u+1)/4$ must be odd since
$(81u+1)/8<m$. Thus $y=(81u-1)/2\equiv1\bmod4$ and passing
$G(y)$ requires $y\equiv1\bmod8$, giving $u\equiv3\bmod16$.
The three exclusions modulo nine come from $m\not\equiv4\bmod9$.
For $j\ge4$ use (R). In the second branch
$v_3(2^{a+1}q+1)=k-1$, giving the final rows.

For a uniform odd $z$, the test $G(z)$ passes half the time
at each $h=v_2(z+1)$, by the two odd cofactor classes modulo
four. This remains so on restricting to $z\equiv3\bmod4$
by keeping $h\ge2$. The valuation tail $h>H$ has relative
density $2^{-H}$. In the first row $y=(9u-1)/2$ distributes
uniformly over $3\bmod4$ at every fixed binary precision, and
in the second $y=(27u-1)/2$ distributes uniformly over odd
classes. Binary and ternary conditions are independent by the
Chinese remainder theorem and truncation of the valuation.
Thus the first row has density $(1/3)(1/4)(5/9)(1/2)$ and
the second $(1/9)(1/2)(5/9)(1/2)$. The fifth has density
$(2/81)(1/4)+(1/81)(1/2)$. The six rows sum to $22/243$.
The third and fourth contributions are
$(1/9)(1/8)(5/9)$ and $(1/27)(3/4)$, and the last
congruence selects one class modulo $243$. No optimality
is claimed.

If tripling preserves hits on $E$, the witness $q$ is
impossible. The same follows from preservation on the odd
class $1\bmod4$ by $p$. Conversely, convergence implies
both preservation properties.

## Where minimality stops

The same negative-offset construction cannot give a descent
merely by making $t$ large. Its leading term is
$2^{k-1+e_{3z}+s}(3/2)^b u$ and the offset $z$ is fixed.
In fact $3z\le2^{e_{3z}}$ because odd steps on negative
magnitudes never decrease them. Thus any such $x$ with
$e_{3z}\ge2$ is already larger than $m$. The reverse direction
$3m\in H$ is compatible with the miss of $m$ unless hits can
also be passed through division by three at that site.
The argument supplies no such implication. It gives neither
convergence nor a vanishing signed correlation.
