---
name: theory/g2_divergence/L15353_odd_return_score_gap/_proof
desc: |
  Recover small halving differences by reversing the two words.
  The offset bounds the binary valuation in the third score branch.
  Removing steps that preserve the score gives the transfer bound.
tags: []
sources: []
created: 2026-12-26T04:57:33Z
updated: 2026-12-26T04:57:33Z
---

# theory/g2_divergence/L15353_odd_return_score_gap/_proof

***

For [[theory/g2_divergence/L15353_odd_return_score_gap/_index|L15353]] we use
only the odd return equations and a finite calculation given below.

## Reversing both paths

Stop at the first equal odd depth. At corresponding sites $u,v$,
write $v=2^h u+e$, where $h$ is the remaining halving total of the
rival minus that of the reference. Start at the meeting with
$h=e=0$. On reversing the reference gap $A$ and the rival gap $f$,
the new pair has shift $H$ and offset $E$ given by
$$
 H=h+f-A,\qquad 3E=2^f e+2^H-1.                              \tag{1}
$$
At the first reverse step, both gaps have the same parity by
reduction modulo three. They differ by choice of the meeting.
Since $A$ is 1 or 2, this gives $H\ge2$.

Throughout the changed part the shift stays positive, and
$$
 0<E<L_A2^H-1,\qquad E\text{ odd},\qquad L_1=5,\quad L_2=7. \tag{2}
$$
Indeed the first difference gives $E=(2^H-1)/3$. At a further
step with $H>0$ use (1) and the old bound with constant $L$.
The new numerator is less than
$(2^A L+1)2^H-2^f-1$. We have $2^A L+1\le3L_A$ since a two
can only follow a one in reverse order. Oddness follows from
the two odd sites.

The only possible first loss of positivity has $h=1,A=2,f=1$.
The preceding reverse step must have used a reference one.
It was not the first difference, so it had old shift one and
rival gap one. Thus $3e\equiv3\bmod4$ by oddness of its input
offset, and $0<e<9$. Neither 1 nor 5 permits integral $E=2e/3$.
This proves (2) without a bound on rival gaps.

## Small shifts

At a site with forward reference gap $A$, the possible offsets
are contained in the following sets.
$$
\begin{array}{c|cc}
 h&A=1&A=2\\ \hline
 1&1&1\\
 2&1&1\\
 3&5&5,\ 9
\end{array}                                                   \tag{3}
$$
Here is the complete finite calculation. A triple records the
last gap reversed on the reference side, the shift, and the
offset. Use 0 for the initial gap marker.

```text
Set R = {(0,0,0)} union {(1,6,e) for e = 1,3,...,317}.
Repeat until R stops growing:
    For each (a,h,e) in R and A in {1,2} with (a,A) different from (2,2):
        For each integer f from 1 through 6+A-h:
            If h = 0 and f-A is odd, skip.
            Set H = h+f-A and w = 2^f e + 2^H - 1.
            If 3 divides w, add (A,H,w/3) to R.
```

There are 343 triples, with the seven positive entries through
shift three shown in (3). The
[[theory/g2_divergence/L15353_odd_return_score_gap/evidence/_index|finite check]]
reconstructs these entries. The extra zero states allow common
steps. The added shift-six states cover all returns from above
the cutoff that can reach the table. Indeed the shift can drop
by at most one at each reverse step. A drop from six to five
requires $A=2,f=1$, hence the step just before it had reference
gap one. Its offset is odd and below $5\cdot64-1$ by (2).
Thus the last such drop suffices even if earlier shifts are
arbitrarily large.

## Comparing the scores

Take $u=x,v=y$ at the two sources, so $V(u)\le12u$. At $h=1$
the relation $v=2u+1$ and the unit condition force both sites
to be 2 modulo three. The ratio exceeds two. At $h\ge2$ the
two linear branches for $v$ give $V(v)>32u$. It remains to
consider $v\equiv1\bmod12$, with $J=v_2(v-1)$.

At shift two, $v-1=4u$ contradicts $3\nmid u$. At shift three
with offset five, $J=2$ and $V(v)=18u+9$. A reference gap two
implies $u\equiv1\bmod8$, so $V(u)\le8u$ then. A reference
gap one implies $u\equiv3\bmod4$, and $3\mid 8u+4$ forces
$u\equiv1\bmod3$. This is precisely the case $u\equiv7\bmod12$.
For offset nine the reference gap must be two. Here $J=4$
and $V(v)=27(u+1)/2$.

For $h\ge4$ we claim $J\le2h-2$. If $J>h$, write $e=1+l2^h$.
The integer $l$ is odd since $u+l$ is even. By (2) it is
1, 3, or 5. The value 3 contradicts $3\mid u+l$. The value
5 requires reference gap two, so $v_2(u+5)=1$.
At $l=1$ each reference one gives, in forward order,
$$
 2^f e'=3e-2^h+1=2^{h+1}+4.
$$
This cannot be the meeting. The next offset is odd, so $f=2$,
$h'=h-1$, and $e'=1+2^{h-1}$. By (3) shift three with offset
nine requires a two. Hence a two occurs after at most $h-3$
initial ones. Each one removes one factor of two from $u+1$.
At the input $t$ to the two we have $t\equiv1\bmod8$, hence
$v_2(t+1)=1$. Thus $v_2(u+1)\le h-2$, proving the claim.

Consequently
$$
 V(v)=3(v-1)(\sqrt3/2)^J
 >4(3/2)^h u\ge(27/16)V(u).
$$
Equality in the first bound would require $e=1$ and $J=2h-2$,
whereas $e=1$ gives $J=h$. This leaves only $u\equiv7\bmod12$,
$v=8u+5$ below $27/16$. Its ratio is $3/2+3/(4u)$, strictly
below $27/16$ since $u\ge7$.

## The two limiting families

In that exceptional case the first reference gap is one.
The rival takes gap three and the next pair has the relation
$v'=2u'+1$. While this relation holds, the rival gap is one.
A reference one preserves the relation. A reference two
changes it to $v'=4u'+1$. A two must occur before meeting,
and the next reference gap must be one by the gap restriction.
Since $3(4u'+1)+1=4(3u'+1)$, the rival takes gap three and
they meet. This gives the two words in the statement and
also shows sufficiency for a reference beginning $1^m21$.

For $x=91+96k$ with $k\ge0$, $x\equiv7\bmod12$ and the next
three sites are $137+144k,103+108k,155+162k$ with gaps $1,2,1$.
Thus $y=8x+5$ realizes ratios approaching $3/2$.
For $x=377+384k$ take $y=8x+9$. Both first gaps are two,
with $Sx=283+288k$ and $Sy=8Sx+5$. This is the preceding
family. Here $V(x)=8x$ and $V(y)=27(x+1)/2$, proving sharpness
of the second threshold.

## Transfer over arbitrary earlier gaps

For every unit $w$,
$$
 Sw+1\le(3/2)(w+1),\qquad
 V(Sw)\le8((3/2)(w+1)-1).
$$
A gap one gives an output 2 modulo three. Otherwise use
$V(Sw)\le12Sw\le3(3w+1)$. Hence for every $b\ge1$ the final
score is at most $8((3/2)^b(w+1)-1)$. On either linear input
branch this gives a factor at most $6/5$ times $(3/2)^b$
since $w\ge5$.

On the third branch each step with $J=v_2(w-1)\ge4$ gives
$Sw-1=3(w-1)/4$, reducing $J$ by two and preserving $V$.
Remove such steps up to the given deadline. This only reduces
the multiplier needed. The sink and an exhausted deadline are
immediate. Count $b\ge1$ from the remaining input $w$ and write
$z=Sw>1$. The final score is at most $12z(3/2)^{b-1}$, directly
for $b=1$ and by $8(z+1)\le12z$ otherwise. For $J=2$ we have
$w\ge13$ and $z\le(3w+1)/8$. For $J=3$ we have $w\ge25$ and
$z=(3w+1)/4$. Thus
$$
 \frac{12z}{(3/2)V(w)}\le
 \begin{cases}
 4(3w+1)/(9(w-1)) & J=2,\\
 16(3w+1)/(9\sqrt3(w-1)) & J=3.
 \end{cases}
$$
Each decreases with $w$. The upper bounds at the two left
endpoints are $160/108$ and $152/(27\sqrt3)$. The second
is attained for $25\to19$ at $b=1$. Combining this transfer
with the strict gap at $y=S^b w$ proves the last assertion.
