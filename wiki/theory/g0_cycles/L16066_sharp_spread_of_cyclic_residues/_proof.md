---
name: theory/g0_cycles/L16066_sharp_spread_of_cyclic_residues/_proof
desc: |
  At a zero step two predecessors bound its starting value from below.
  Its next three values give a matching upper bound. Applying this at
  every zero forces a six-step return. Integer branch centers also give
  sharp bounds without a zero.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g0_cycles/L16066_sharp_spread_of_cyclic_residues/_proof

***

This proves [[theory/g0_cycles/L16066_sharp_spread_of_cyclic_residues/_index|the residue bounds and the carry criterion]]
by inequalities on real representatives. The finite graph in the
[evidence](evidence/_index.md) is a separate check.

## 1. Integer centers and arcs

Put $u_j=r_j/D$ and $s=\max_j u_j-\min_j u_j$. For a mixed path
(the two letters are allowed), write
$$
 u_{j+1}-\kappa_j=\frac{3^{w_j}}2(u_j-\kappa_j).
$$
The center $\kappa_j$ is the integer $2u_{j+1}-u_j$ at a zero
and $3u_j-2u_{j+1}$ at a one. Thus
$|u_j-\kappa_j|=2|u_{j+1}-u_j|\le2s$.
If the centers were constant, the displacement from their common
value would be multiplied by $3^K/2^N\ne1$ over a lap. Hence all
$u_j$ would equal the center, necessarily zero. On a nonzero path
two consecutive centers differ, giving
$$
 1\le |\kappa_{j+1}-u_{j+1}|+|u_{j+1}-\kappa_j|
 \le 2s+3s .
$$

For the constant multiplier $(b+1)/b$, take
$\kappa_j=(b+1)u_j-bu_{j+1}$. The same argument gives
$|u_j-\kappa_j|\le bs$ and $|u_{j+1}-\kappa_j|\le(b+1)s$.
The multiplier over a lap exceeds one, so a nonzero path gives
$1\le(2b+1)s$. Modulo $2b+1$ the two residues $b,b+1$ in that
order form a cycle, since $(b+1)^2-b^2=2b+1$. At $b=2$ this gives
sharpness also for mixed paths with no required zero.

An arc avoiding zero gives an ordinary interval for the $u_j$.
For an arc through zero lift them instead to $z_j\in[-a,c]$,
$a,c\ge0$, with $a+c$ the arc length. Then
$2z_{j+1}-3^{w_j}z_j$ is integral with absolute value at most
$3(a+c)$. If $a+c<1/3$ it vanishes, forcing $z_j=0$ by the lap
multiplier. For the constant multiplier the corresponding bound on
$|bz_{j+1}-(b+1)z_j|$ is $(b+1)(a+c)$. Thus such an arc is
impossible for a nonzero path of the respective type when its
length is at most $83/300$ or at most $1/(2b+1)$.
This proves the claimed transfers of the linear bounds to arcs.

## 2. A zero in a short interval

Suppose the path is nonzero, contains a zero letter, and
$s\le t=83/300$. Put
$$
 l=1-3t=17/100,\qquad h=2t=83/150 .
$$
No $u_j$ vanishes, since $D$ is odd and the congruence propagates
zero forward. Every center is 0 or 1 by $|u_j-\kappa_j|\le h$.
Both occur by Section 1. Reflecting the whole path by $u\mapsto1-u$
preserves the congruences and switches the two centers. We may
therefore assume that some zero has center 0. It ends at a value
at most $h/2=t$, so every value is at most $2t=h$. A site with
center 1 has value at least $1-h$, so every value is at least
$1-h-t=l$.

A zero with center 1 would end at $(u_j+1)/2\ge1-t>h$.
Consequently every step has one of the forms
$$
 A(u)=u/2,\qquad B(u)=3u/2,\qquad C(u)=(3u-1)/2 ,
$$
where precisely $A$ carries letter zero. The input to $A$ must be
at least $2l$ and the input to $C$ at least $1-h$.

Take any occurrence of $A$, at $u_0=x$ after rotation. Then
$x\ge2l$ and $u_1=x/2$.

**Two steps back.** The predecessor cannot use $A$ or $C$, since
$2x\ge4l>h$ and $(2x+1)/3\ge(4l+1)/3>h$.
Hence $u_{-1}=2x/3$. To reach this value by $A$ or $C$ would
require $u_{-2}=4x/3$ or $4x/9+1/3$. Subtract $u_1=x/2$.
The first difference is $5x/6\ge5l/3>t$, the second
$1/3-x/18\ge1/3-h/18>t$. So $u_{-2}=4x/9$ and $x\ge9l/4$.

**Two more steps forward.** Since $u_1\le t<2l<1-h$, it uses $B$,
giving $u_2=3x/4\le3h/4<1-h$. If $u_2$ used $A$ we would have
$3x/8\ge l$ and hence $x-3x/8\ge5l/3>t$. Thus $u_2$ also uses
$B$, giving $u_3=9x/8$. Now $u_3-u_{-2}=49x/72\le t$.
We have proved for **every** input to $A$ that
$$
 m:=9l/4=153/400\le x\le 72t/49=498/1225=:M .
 \tag{1}
$$

## 3. The six steps

At $u_3$ we cannot use $A$ by $9m/8>M$, or $B$ by $27m/16>h$.
Thus $u_4=C(u_3)=27x/16-1/2$ satisfies
$$
 l\le u_4\le Y:=27M/16-1/2=1823/9800 .
$$
Because $3Y/2<2l<1-h$, the next two steps are both $B$.
At $u_6=9u_4/4$ we have $u_6\le9Y/4<1-h$ and
$3u_6/2\ge27l/8>h$. Hence $u_6$ uses $A$.

The branch sequence from any zero therefore repeats $ABBCBB$.
This puts the zeros exactly six steps apart, so $6\mid N$.
The map between successive zero inputs is
$x\mapsto243x/64-9/8$. Its only periodic point is its fixed point
$72/179$, since each iterate multiplies the displacement from it
by a power of $243/64>1$. Direct substitution gives the six sites
$$
 (72,36,54,81,32,48)/179 .
$$
The starting fraction is reduced, so $179\mid D$. Conversely
these sites and their reflection give paths whenever $179\mid D$.
Their spread is $49/179<83/300$. The arc assertion from Section 1
applies since an arc this short through zero is impossible.

## 4. Cycles and carries

For an odd integer $q\ne0$ reduce
$2a_{j+1}=3^{w_j}a_j+w_j q$, $w_j=a_j\bmod2$, modulo $D=|q|$.
If the residues vanish, the quotients $a_j/q$ are integers with
the same parity and follow the shortcut map. If every letter is
one then $a_{j+1}+q=3(a_j+q)/2$ forces $a_j=-q$, already in
that case. Otherwise the nonzero residue bound applies.

For a word $w$ in the carry assertion, composition of the formal
branches $x\mapsto(3^e x+e)/2$ gives
$(3^Kx+c_w)/2^N$ by expansion. Its unique fixed point is
$c_w/\Delta$. Applying the first branch to this point gives a fixed
point of the rotated composition, so
$$
 2c_{\sigma w}=3^{w_0}c_w+w_0\Delta .
$$
Consequently the carry residues form a path for the odd modulus
$\Delta$. There is at least one zero because $3^K<2^N$. The
exceptional six-step path has $3^5>2^6$, also after repetition
and rotation. Thus the spread divided by $\Delta$ is either zero
or strictly greater than $83/300$. The zero case is equivalent
to $\Delta\mid c_w$ by forward propagation, including $\Delta=1$.

In the zero case every $c_{\sigma^j w}/\Delta$ is a **positive**
integer since $K\ge1$. The displayed identity forces its parity
to be $w_j$, so these are actual shortcut cycle sites. Conversely
a positive shortcut cycle has a one in its parity word, since pure
halving cannot return. The fixed point equation gives
$\Delta x=c_w>0$, proving subcriticality and divisibility.
The cycle on $1,2$ has precisely the rotations of powers of $10$
as lap words, and uniqueness of the fixed point recovers that cycle
for each such word. This proves the equivalence for every stated
positive threshold without assuming cycle exclusion.
