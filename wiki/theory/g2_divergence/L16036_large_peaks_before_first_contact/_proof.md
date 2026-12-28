---
name: theory/g2_divergence/L16036_large_peaks_before_first_contact/_proof
desc: |
  Choose many high sites which merge after a short delay.
  A congruence excludes earlier visits between them. The
  least positive ancestors give the required peaks.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/g2_divergence/L16036_large_peaks_before_first_contact/_proof

***

For [[theory/g2_divergence/L16036_large_peaks_before_first_contact/_index|L16036]]
write $J_s(x)$ for the number of odd departures in the first
$s$ steps, starting with the departure from $x$. Extend $T$
to all integers by the same formulas. Changing $x$ by $2^s v$
preserves those parities and changes $T^s x$ by $3^{J_s(x)}v$,
by induction. In particular the first $s$ parities biject
residues modulo $2^s$ with binary words, as adding $2^j$
toggles the parity at date $j$ while fixing the earlier ones.

## 1. Short meetings and separated visits

For integers $g\ge0,I$ and $L\ge1$, put $y=3^g x+I$.
The upper bound of
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
on $2^L$ consecutive integers with $x,y$ positive is
$$
 \Pr\{(T^L x,J_L(x))\ne(T^L y,g+J_L(y))\}
 \ll \frac{1+g+\sqrt{\ln(2+|I|/(1+3^g))}}{\sqrt L}.       \tag{1}
$$
For $(g,I)=(0,0)$ this is immediate. The event is a test on
$x\bmod 2^L$ alone. Indeed unequal adjusted counts persist
under changing the representative, and with equal adjusted
counts the sites translate equally. Thus (1) applies also
when $x$ runs once over the residues in any order with
positive representatives making $y$ positive.

Write $Y_h=3^h u-1$ for odd $u>0$. From the two branches
in coordinate $x+1$ we get
$$
 2^s(T^s Y_h+1)=3^{h+J_s(Y_h)}u+B_s(h),\qquad
 0\le B_s(h)\le 3^s-2^s .                                  \tag{2}
$$
Start at zero, triple the error on an odd step, and add
$2^s$ on an even step from date $s$. The bound follows by
induction. In particular, if $h,h'\ge H$ and $j+t<H$ with
$t>0$, then
$$
                 T^{j+t}Y_h\ne T^j Y_{h'} .                 \tag{3}
$$
Otherwise the errors $B_{j+t}(h)$ and $2^t B_j(h')$, both
below $3^H$, are equal modulo $3^H$ and hence equal. The
remaining leading terms have different parities.

If distinct targets agree after $L$ steps and no target
reaches another in steps 1 through $L$, at most two occur
on one orbit. Indeed, suppose a second target occurs $t>L$
steps after the first. Their common image at delay $L$
repeats after $t$ steps, so the second target and all later
ones on the orbit are on that cycle. On the cycle $T^L$ is
injective.

For $s\ge3$ the order of three modulo $2^s$ is $2^{s-2}$.
For odd exponents $b$, $v_2(3^b-1)=1$ and
$v_2(3^b+1)=2$. Repeated squaring gives
$v_2(3^b-1)=2+v_2(b)$ for even $b>0$. Thus the powers run
through precisely the units congruent to 1 or 3 modulo 8,
by counting those residues. In (a) take $L=\lfloor\log N\rfloor$,
absorbing bounded $N$ in the constant. Each residue of $Y_h$
occurs at most eight times since $u$ is odd. Consecutive
values obey $Y_{h+1}=3Y_h+2$. By (1) all but
$O(N/\sqrt L)$ consecutive pairs agree at delay $L$.
Cut the interval at these exceptions. In each piece all
the targets agree at that delay and (3) applies with $j=0$.
The bound of two per piece proves (a).

For the peak estimates put
$$
 b(z)=\min\{a\ge1:T^t a=z\text{ for some }t\ge0\}.
$$
This minimum exists since $z$ itself qualifies. If $m=b(z)$,
every date when $m$ reaches $z$ precedes $\tau(m)$, since
any smaller visitor at or before that date could reach $z$.
If $m<z$ then $m$ is odd, since otherwise $m/2$ qualifies.
Thus $mP(m)\ge z$. In particular for $u=1$ the identity
$T^h(2^h-1)=3^h-1$ follows by $h$ odd steps. We can use
the same initial bound $b(z)\le2^h-1$ for any later target
$z$ on that orbit.

An undirected chain of shortcut edges in $[1,B]$ between
two starts gives a common visit with both paths in $[1,B]$.
This holds for an edge. To concatenate two such meetings,
order their two dates on the intermediate orbit and extend
the earlier path to the later meeting. This proves the
chain consequence on the card by induction.

## 2. Many distinct signed paths

Use $V(x)=-T(-x)$ for positive $x$, with odd step $(3x-1)/2$.
On any finite segment without repeats there are at most
$$
                 O(X^d/\sqrt{\log X})                        \tag{4}
$$
sites up to $X\ge2$. Indeed set $s=\lfloor\log X\rfloor$.
For an $s$-step path with $q$ odd departures the output
is at most $3^q2^{-s}$ times the input. Among starts up to
$X$, the multiplier exceeds $1/2$ for at most
$$
 2\sum_{q>(s-1)/\theta}\binom{s}{q}\ll 2^{ds}/\sqrt s .
$$
The parity bijection applies by negation and each residue
occurs at most twice. The first term has the indicated bound
by Stirling's formula since its index is $s/\theta+O(1)$.
The successive ratios are uniformly below one for large $s$.
Apart from these exceptions and the last $s$ dates, every
visit up to $X$ injects by moving $s$ dates forward into the
visits up to $X/2$. Iterate down to bounded $X$. The errors
sum to (4), since the bound shrinks by a factor uniformly
below one at each halving for large $X$.

It follows that the product of $1-1/(3x)$ over odd sites on
such a segment is bounded below by an absolute positive
constant. It tends uniformly to one when the least site
tends to infinity. Indeed the negative logs are $O(1/x)$
and (4) sums these over dyadic intervals since $d<1$.

Fix $a=5$. For integers $i\ge0$ write
$$
 b_i=a3^i+1,\quad w_i(t)=V^t b_i,\quad
 q_i(t)=J_t(-b_i),\quad F_i(t)=3^{q_i(t)}2^{-t}.
$$
Call indices equivalent if their pairs $(w_i(t),i+q_i(t))$
agree at some common date. Equality persists, giving
transitivity. Each class is finite.

To see this, suppose infinitely many indices $i$ are
equivalent to fixed $k$, with first agreement at $t_i$.
Then $t_i\ge i-k$. Let $D_i(t)$ be the above product
through the departures before date $t$. Equality of the
sites and adjusted counts gives
$$
 (a+3^{-i})D_i(t_i)=(a+3^{-k})D_k(t_i).                      \tag{5}
$$
If the orbit of $b_k$ becomes periodic, its product tends
to zero since every cycle contains an odd site. For large
$i$ there can be no repeat on the $i$ path before $t_i$.
Otherwise at $t_i-1$ both paths would already be on the
same cycle. Its permutation would force equality there,
including equality of adjusted counts by subtracting the
same last parity. This contradicts first agreement. Hence
the left side of (5) stays bounded away from zero by (4).

Otherwise both paths escape, as a positive path without
repeats visits each bounded interval only finitely often.
The minimum over the entire $i$ path tends to infinity
along the class. If some fixed site occurred infinitely
often across these paths, its date would have to be the
same on them all. Two different dates would give a repeat
on the path from that site once both paths agree with $k$.
At any fixed date $t$, however, $w_i(t)\ge b_i/2^t$.
Thus the left side of (5) tends to $a$. On path $k$, with
odd departure dates $s_1,\ldots,s_p$ before time $t$, unroll
the negative corrections to obtain
$$
 (a+3^{-k})D_k(t)
   =3^{-k}\left(b_k-\sum_{r=1}^p 2^{s_r}3^{-r}\right)
   \le a+3^{-k}\left(1-\sum_{r=1}^p (2/3)^r\right).
$$
Here $s_r\ge r$ since $b_k$ is even. There are infinitely
many odd departures. The upper limit is at most $a-3^{-k}$,
contradicting (5).

## 3. Lifting a fixed family

Allow any fixed positive $a\equiv5\bmod8$ and use the same
definitions of $b_i,w_i,q_i,F_i$. Fix a finite set of indices.
At date $j\ge3$ select $K$ of them whose pairs
$(w_i(j),r_i)$ are distinct, where $r_i=i+q_i(j)$. Put
$$
 D=\max_{i,k}|r_i-r_k|,\qquad W=\max_i w_i(j)
$$
over the selection. Choose an integer
$$
 L=\left\lceil C_K(1+D^2+\ln(2+W))\right\rceil
$$
for a sufficiently large constant $C_K$. For all sufficiently
large $j$ we can find an integer $2^{j+L}\le h<2^{j+L+1}$
with $2^j\mid3^h+a$ for which the $K$ sites
$$
 z_i=T^j(3^{h+i}-1)=3^{r_i}v-w_i(j),\qquad v=(3^h+a)/2^j      \tag{6}
$$
agree after $L$ further steps. Indeed the starting site in
(6) is $-b_i+2^j3^i v$, giving the formula by translation.
The order calculation in Section 1 realizes every residue
of $v$ modulo $2^L$ because $-a+2^j v$ is 3 modulo 8 and
the interval for $h$ covers a full period modulo $2^{j+L}$.

Take one such representative per residue, uniformly. For
$r_i\ge r_k$, the relation between $z_i$ and $z_k$ has
$g=r_i-r_k$ and $I=3^g w_k(j)-w_i(j)$ in (1). The lower
exponent site runs once over the residues since its slope
is odd. Also $|I|/(1+3^g)\le W$. Thus the sum of failure
probabilities over all pairs is less than one by the choice
of $C_K$. This proves existence without an independence
assumption.

The sites are distinct for large $j$ since $W\ll (3/2)^j$
for the fixed family and $v>2W$. By (3) no one reaches any
other in the intervening $L$ steps since $j+L<h$. Hence
any one orbit contains at most two of the $z_i$. At least
$K/2$ distinct minima $m=b(z_i)$ result. Each satisfies
$$
 m\le2^{h+i}-1,\qquad
 mP(m)\ge z_i\ge F_i(j)(3^{h+i}-1)\ge F_i(j)m^\theta.          \tag{7}
$$
The last inequality uses $(A-1)^\theta+1\le A^\theta$
for $A\ge1$. Also $z_i\ge2^{-j}(3^{h+i}-1)>2^{h+i}$ for
large $j$, so all the minima are odd.

## 4. Choosing the date for (b)

Take $2K$ indices from distinct classes in Section 2 and fix
$d/2<\beta<1/2$. For a set of dates $j$ of density one,
simultaneously for all these indices,
$$
 F_i(j)\ge\big(j(\log j)^\beta\big)^{1/d}.                    \tag{8}
$$
Indeed a periodic tail makes $F_i(j)$ grow exponentially,
since the product of the corrections on its cycle is below
one while the actual multiplier around the cycle is one.
For an escape $w_i(j)\le b_i F_i(j)$. By (4) through date
$J$, the number of failures is
$O_i(J(\log J)^{\beta-1/2})=o(J)$.

Keep $K$ indices with $F_i(j)\ge j^4$, or $K$ with
$F_i(j)\le j^4$, whichever is available. In the first case
$D=O_K(j)$, hence $L=O_K(j^2)$. In the second, (8) and
$\log F_i(j)=\theta q_i(j)-j$ give $D=O_K(\log j)$ and
$L=O_K(j)$. These constants may depend on the original
fixed family.

Use (7) for the largest minimum, at least $K/2$. For $K$
large enough all iterated logs in (b) are positive. We have
$\log\log m\le j+L+O_K(1)$. In the first case the ratio in
(b) is at least a constant times
$j^{4-2/d}/\sqrt{\log j}$, which diverges since $d>1/2$
by $1/2<1/\theta<2/3$ and concavity of binary entropy.
In the second case it is at least a constant times
$(\log j)^{\beta/d-1/2}$, also divergent. For each $K$
take a good date large enough for the ratio to exceed $K$.
Letting $K$ increase proves (b).

## 5. A common family reaching the signed fixed point

For (c) we replace Section 2 by a count of first arrivals
at one for $V$. We need many indices $i$ with one common
$a\equiv5\bmod8$, for which $b_i=a3^i+1$ reaches one with
distinct shifts $i+n-H$. Here $H$ is the first arrival
time and $n=q_i(H)$.

Let $B$ be a large integer and $R=\log B$. For any
$1\le i\le R^{5/6}$ use
[[theory/models_computation/tao_power_rate/L14213_signed_arrivals_in_prescribed_residues/_index|L14213, the sum of (7) over (3)]]
at $c=-1$, $z=1$, $X=2B3^i$, in the class
$$
 x\equiv 1+5\cdot3^i\pmod{8\cdot3^i}.
$$
In that count take $d=3$, $e=i$, $L=1$, and $u=1$.
Its parameter $m$ is $R+i\theta$, so the digit and width
conditions hold for large $B$. The compatibility modulus
is one and the factor $P$ of that count is bounded below.
Thus there are $\gg B$ centers $X/2<x<3X/4$ in the class
with first visits at $H=h+g$, odd count $n=k+1$, where
the final gap $g$ is bounded, the last odd predecessor $A$
is bounded above and below by positive constants, and
$$
 \frac9{16}\le\frac{2^h3^{-k}A}X\le\frac{11}{16},\qquad
 k=\frac{\log(X/A)}{2-\theta}+O(\sqrt R).
$$
The first visit determines both clocks, so the sum for the
chosen last predecessor counts different centers. The
constants here are uniform in $i$.

Each center gives $x=a3^i+1$ with $1\le a\le2B$ and
$a\equiv5\bmod8$. Since $h=\log(X/A)+\theta k+O(1)$,
$$
 i+n-H=i-\frac{R+i\theta}{2-\theta}+O(\sqrt R).
$$
The coefficient of $i$ is strictly negative. Use just the
positive multiples of $\lceil R^{2/3}\rceil$ up to $R^{5/6}$.
Their possible shifts lie in disjoint intervals for large
$B$. The number of indices tends to infinity and each has
$\gg B$ different choices of $a$. Averaging over $a\le2B$
therefore supplies one common $a$ with at least $K$ of these
indices, for any prescribed $K$.

Fix this family and take $j$ beyond all the arrivals.
Since $V(1)=1$, we have $w_i(j)=1$, $r_i=j+i+n-H$, and
$$
 F_i(j)=3^{n-H}(3/2)^j .
$$
The $r_i$ are distinct with bounded differences, so $L$
in Section 3 is fixed as $j$ increases. Now $\log m\ll_K 2^j$
for the largest minimum in (7), with constants allowed to
depend on the family. The ratio in (c) is therefore
$\gg_K 2^{\epsilon j}$ since $\log(3/2)=\theta-1$. Again
choose $j$ large at fixed $K$, then let $K$ tend to infinity.
