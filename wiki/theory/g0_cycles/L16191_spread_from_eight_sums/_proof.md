---
name: theory/g0_cycles/L16191_spread_from_eight_sums/_proof
desc: |
  Aligned odd labels distinguish all eight-term sums in a narrow band.
  Counting lift paths forces a positive proportion above height one.
tags: []
sources: []
created: 2026-12-27T11:46:56Z
updated: 2026-12-27T11:49:13Z
---

# theory/g0_cycles/L16191_spread_from_eight_sums/_proof

***

For [[theory/g0_cycles/L16191_spread_from_eight_sums/_index|L16191]] we
consider primitive positive laps up to rotation. Limits on nontrivial
integer laps refer to hypothetical sequences with $S\to\infty$.
Sections 8 and 9 below give the common arithmetic independently of the
spread and response estimates.

## 1. Conventions

Write $T$ for the shortcut given by $2x_{i+1}=3^{w_i}x_i+w_i$, with $w_i$
the parity, also defined by the reduced numerator for odd-denominator
rationals. The halving included in an odd shortcut is automatic after the
usual odd step. Put
$$
 \lg=\log_2,\quad \lambda=\lg3,\quad S=\text{lap length},\quad p=\sum_i w_i,\quad
 s=S/p=a/n,\quad (S,p)=m(a,n),\quad \gcd(a,n)=1,
$$
$$
 \eta=S-p\lambda,\qquad \Lambda=\eta\ln2,\qquad
 \delta=2^\eta-1,\qquad D=2^S-3^p.
$$
Here $(S,p)$ in the scaling identity denotes an ordered pair. A ceiling
lap has $0<\eta<1$. If $j_i$ counts odd departures before date $i$,
extended by $j_{i+S}=j_i+p$, let $H_i=sj_i-i$ minus its minimum over the
lap. Write $H^o_j=H_{A_j}$ at successive odd dates $A_j$. On a positive
lap $s>\lambda$ by (5) below. A zero decreases raw height by one and a one
increases it by $s-1$. A minimum precedes a one and a maximum follows a
one, so
$$
 W=\max H_i=\max H_j^o+s-1.
$$

**Spread.** Every positive integer lap other than $1,2$ is on the ceiling
and satisfies
$$
 \boxed{\max H_j^o>1.409,\quad
 \#\{j:H_j^o\ge1\}>p/18,\quad
 \lg(\max x_i/\min x_i)>1.9929,\quad \max x_i/\min x_i>3.98.}       \tag{1}
$$
Moreover $\max H_j^o\ge3-\lambda-O(n^{-253/800})$ and
$\max x_i/\min x_i\ge4-O(p^{-0.216})$. The key restriction is uniqueness
of sums of eight aligned labels, allowing repetitions. For rational
ceiling laps of reduced denominator $q$, any fixed bound
$\max H^o\le 3-\lambda-\rho$ with $\rho>0$ forces $q\gg_\rho n^{2.53}$ as
$n\to\infty$.

## 2. Local law and the controls

For odd labels $z_j/q$, let $g_j$ count shortcut steps to the next odd
label. Cut at an odd date. With $A_0=0$, $A_j=\sum_{k<j}g_k$, put
$$
 e_j=2^{g_j}z_{j+1}-3z_j-q,\qquad
 N_g(b)=\sum_{j<p}2^{A_j}3^{p-1-j} b_j .
$$
Successive substitutions give
$$
 2^S z_p-3^p z_0=qN_g(1)+N_g(e).
$$
We require each edge, its exact valuation, positivity, closure and the
specified grid. In particular $q=1$ for the integer exclusions. The
vanishing of a weighted sum of errors alone does not imply each error is
zero. At one shortcut $x\mapsto y$ with prescribed bit $w$ the delay error
is
$$
 (4y+2)-1-(3^w/2)(4x+2)=2(2y-3^w x-w).
$$
Thus even perfect information about the bit word alone cannot validate the
proposed labels. The examples below distinguish the hypotheses. A native
odd step compresses to the next odd value by dividing by the exact power
of two dividing $3x+1$. The entries for other affine rules use that same convention. Word
lemmas and algebraic identities retain their own hypotheses. For a foreign
word we can also compute its *formal* native return, to which the rational
claims apply if their conditions hold.

| Control | Local test and scope |
|---|---|
| $3x-1$ at $1,5,17$ | Errors $-2$. The gap strings $1,12,1112114$ give $D=-1,-1,-139$. Formal native labels are negative. |
| $3x+5$ at $1,19,23,187,347$ | Errors $4$. All five formal denominators are five. Dividing the labels by five supplies genuine rationals. |
| $3x+7$ at $5,7$ | Errors $6$ despite the mod-six match. Formal denominators $7,1$. At seven the word itself is native at label one. |
| $1/17,19/5$ | Zero errors on their own grids, denominators $17,5$. Only the second is a ceiling return. Neither passes the integer test. |
| $5x+1$ at $1,13,17$ and prefix at $7$ | Errors $2z_j$ on the integer grid, with formal denominators $23,101,101$ on the cycles. The 512 odd steps from seven establish neither escape nor boundedness. The multiplier changes the delay recurrence. |
| 445 | Native gap three leads to 167. For the three 17-gap loops of length 27 through $167,83,41$, change $167\to125$ at gap two in the first, and the departure from 445 at gap four or five in the others. Single errors $-2,-8,-24$ respectively, all formal denominators $5077565$. A branching relation also lacks the required single successor. |
| $T_M$ | The rule fixing $M=10^{12}+3$ and agreeing with $T$ elsewhere has gap one and error $-M-1$, with $D=-1$. Agreement below a cutoff leaves that error untouched. |
| Congruent and signed edits | Recurrent edits on an open chain invalidate the local law, closure and cyclic counting even when all prescribed congruences hold. |

More explicitly, for $Q=2^k w$ with positive odd $w$ divisible by three,
call an odd unit $x$ modulo three ready if $2^{k+1}\mid x+1$.
From a ready $x$ choose the ready member of $T(x),T(x)+Q$.
Exactly one works by $T(x)+1=3(x+1)/2$. Both are units modulo three and
growth is at least $3/2$. At an unready odd unit a link $T(x)+jQ$,
$0\le j<2^{k+1}$, followed by $k$ native steps has final values varying
with odd slope $3^J w$ by the parity identity below. Exactly one is ready.
The signed chain from five chooses the odd member of $T(x),T(x)-1$,
preserving units with growth at least $4/3$. All these tails require
infinitely many edits since otherwise the exponent of two in $x+1$ would
decrease forever. The open identity keeps the terminal label.

### Return formulas

Every cycle in question contains a one bit, since halvings alone decrease.
For a binary lap with $p>0$, substitution gives the unique native return
$$
 x_0=\frac{\sum_{w_i=1}2^i3^{p-1-j_i}}{D}.
$$
Here $D\ne0$ by prime factorization. Rotate for other cuts. Positivity is
equivalent to $D>0$, and $D$ is prime to six. Every prime power in a
reduced denominator persists by the step law, so $q$ is common. Reduction
modulo two gives the prescribed bit. All numerators $v_i=qx_i$ are units
modulo three by looking after a one and through subsequent halvings.
Determinism makes the sites of distinct primitive necklaces disjoint, and
equal states on one word force repetition.

For a common prefix of length $b$ with $J$ ones the difference of
endpoints is $3^J/2^b$ times the starting difference. Hence for two
reduced fractions the cross product of starting numerators with opposite
denominators differs by a multiple of $2^b$. On one grid, common incoming
lists of $k$ gaps give endpoint numerator differences divisible by $3^k$.
Also, adding $2^b u$ to an integer input preserves the $b$ bits and adds
$3^J u$ at the end by induction. Each word specifies one residue modulo
$2^b$, since the two lifts have opposite next parities. These statements
include zero as input for table generation.

Multiplication and rotation give
$$
 \Lambda=\sum_{w_i=1}\ln(1+1/(3x_i)),\qquad
 x_i=\frac{2^{H_i}}{3\delta}\sum_{\substack{0\le r<S\\w_{i+r}=1}}
  2^{-H_{i+r}}2^{(\eta/p)(j_{i+r}-j_i)},\qquad
 \frac1{3\delta}\le x_i\le X2^{H_i},\quad X=\frac{p2^S}{3D}.         \tag{5}
$$
Indeed $r-\lambda(j_{i+r}-j_i)=H_i-H_{i+r}+(\eta/p)(j_{i+r}-j_i)$, and the
sum includes an odd date of height zero. In particular
$x_i\ge 2^{H_i}/(3\delta)$, while each correction factor in the sum is at
most $2^\eta$. On the ceiling $X<p/\Lambda$ since $1+\delta<2$ and
$\delta\ge\Lambda$. On any forward arc of at most a lap the difference
between the change in $\lg x$ and the change in $H$ has absolute value at
most $\eta$, since it is the difference of the partial binary log
correction and $(\eta/p)(j_{i+r}-j_i)$, each in $[0,\eta]$.

## 3. An obstruction from eight sums

We use three numerical conclusions established in §§8 and 9. On nontrivial
integer laps the minimum exceeds $2^{27}$, $n\ge15601$, and $0<\eta<1$.
For integers $n\ge15601$ and $n\le a\le 2n$,
$$
 \binom{\lceil0.006n\rceil+7}{8}>48n/|a\ln2-n\ln3|.                \tag{6}
$$

Rotate the odd heights to a minimum at zero. Write $h_j=H_j^o=sj-A_j$,
extended periodically, and $v_j^o=qx_{A_j}$. Fix $0<b<1$. Suppose
$$
 \max h_j+b\le 3-s,\qquad \lambda<s\le2 .
$$
For each distinct phase $e_r=\{-sr\}<b$ take one $0\le r<n$. There are
$N=\lceil bn\rceil$ choices since these phases form the $1/n$ grid. Use
the same $f_j=\{sj\}$ for every choice. Then
$$
 h_{j+r}+e_r=f_j+L_{r,j},\quad L_{r,j}\in\{0,1\},\quad
 Z_{r,j}=2^{1-L_{r,j}}v^o_{j+r},\quad d_j=\lfloor s(j+1)\rfloor-\lfloor sj\rfloor .
$$
Only sites with $f_j<2-s$ can have a positive lift. Such sites cannot be
consecutive, since adding $s-1$ there does not wrap and $s-1>2-s$. The
sign in $e_r$ aligns all the fractional parts. Taking differences gives
$g_{j+r}=d_j+L_{r,j}-L_{r,j+1}$, hence
$$
 2^{d_j} Z_{r,j+1}=3Z_{r,j}+q\,2^{1-L_{r,j}}.                      \tag{7}
$$

**Claim.** All unordered sums of eight of the $Z_{r,0}$, with repetitions,
are distinct.

Subtract two equal sums and let $c_r$ be the differences of
multiplicities. Set $U_j=\sum c_r Z_{r,j}$, $B_j=\sum c_r 2^{1-L_{r,j}}$.
We have $U_0=0$, $\sum c_r=0$, $|B_j|\le8$, and $B_j=0$ away from the
possible lift sites. If $U_{j+1}=0$ then $3U_j=-qB_j$. At a possible lift
site, $B_{j-1}=0$ yields $2^{d_{j-1}}U_j=3U_{j-1}$ and therefore
$3\mid U_j$. Thus $9\mid B_j$ as $3\nmid q$. In either case $B_j=U_j=0$.
Induct backwards through the lap starting from $U_p=U_0$.

Now multiply $U_j=0$ by $2^{-1-f_j}$ and sum in $j$. Periodicity leaves
$$
 0=\left(\sum_j2^{-h_j}v_j^o\right)\sum_r c_r2^{-e_r}.
$$
The first factor is positive. The powers in the second are independent
over the rationals because $X^n-2$ is irreducible. Indeed rational
factorization of a monic integer polynomial gives monic integer factors by
clearing contents, since products of primitive integer polynomials are
primitive by reduction modulo each prime. Modulo two the factors here
would be powers of $X$, forcing their constant terms both even,
impossible. Multiplication by $2^{(n-1)/n}$ now proves independence. This
averaging step works for every multiplicity $m$. Consecutive possible lift
sites would invalidate the argument for divisibility by nine.

Each sum is a positive integer below $48qp/\Lambda$ on the ceiling since
$2^{h_r}<3$ and (5) holds. Consequently
$$
 \binom{N+7}{8}<48 qn/(a\ln2-n\ln3).                                \tag{8}
$$
With $b=0.006$, a width at most $1.409$ suffices since $s<1.585$ by §8.
This contradicts (6) at $q=1$. Along unbounded ceiling periods
$n\to\infty$, because each bounded base admits only finitely many
multiples with $m(a-n\lambda)<1$. For a fixed margin $\rho$ in §1 one can
use any fixed $0<b<\min(1,\rho)$ eventually. The lower bound
$|a\ln2-n\ln3|>2^{-400}n^{-4.47}$ from §9 in (8) yields the asserted
denominator power and limiting height.

### Real contrast at every period

Let $R_o$ be the ratio of largest to smallest odd labels. Suppose
$\lg R_o\le1.408$. We first show $\eta<0.001$. For $p<2^{18}$ use (5) and
the floor. Otherwise take $2^t\le p<2^{t+1}$, $t\ge18$. If $\eta\ge0.001$
then (5) gives $\min x_i\le p/(3\Lambda)$, and hence
$\max_{\rm odd} x_i<1500p<3^{t+1}$ by $R_o<3$ and $\lambda>1.584$. Set
$k=t+1$. All $p$ incoming $k$-gap lists are distinct.

On a block starting at an odd date write $u=\lg(x_{\rm start}/\min x_i)$.
At odd offset $j\le k$ its log label relative to the minimum is
$u+\lambda j-A'_j+E_j$ where $A'_j$ counts elapsed steps. Each single-step
correction in this sum is at most $1/(3\ln2\min x_i)<4/p$, since
$\Lambda\ge p/(4\max_{\rm odd}x_i)$ by $\ln(1+z)\ge z/(1+z)$ and $\eta<1$.
Thus $0\le E_j<4(t+1)2^{-t}<0.001$. The values
$$
 u+0.001+\lambda j-A'_j
$$
lie in $[0,1.409]$. Their fractional parts follow the exact rotation by
$\lambda$. A binary lift is possible only on $[0,0.409]$, never
consecutively. As the initial phase varies, wraps and exits from that arc
give at most $2(k+1)$ joint patterns of floor differences and eligibility.
On a finite set of phases one can record the first phase at each wrap and
the first strictly past each exit in circular order, covering ties. The
differences of the lifted values determine the gaps. Consequently
$$
 p\le 2(k+1)2^{(k+2)/2}<2^t ,
$$
by the check at $18$ and the decreasing ratio thereafter. Indeed at most
$\lceil(k+1)/2\rceil$ of the $k+1$ slots can be eligible. This proves the
small excess claim. But (5) now gives $\max H^o\le\lg R_o+\eta<1.409$, a
contradiction.

A global minimum is odd and a maximum follows a one. Thus
$\max x_i=(3\max_{\rm odd}x_i+1)/2$. We obtain log contrast greater than
$1.408+\lambda-1>1.9929$. Its exponential exceeds $3.98$ (indeed
$2^{1.9929}>3.9802$). The same strict $3.98$ lower bound holds after
adding $1/2$ to both extrema because $(3.9802F+1/2)/(F+1/2)>3.98$ for
$F=2^{27}$.

### Rate of approach to four

For any continuous one-periodic function, averages along $u-t\alpha$ for
any irrational $\alpha$ converge to its integral uniformly in $u$. Indeed
the continued fractions proved in §9 give unbounded coprime denominators
$d$ with error at most $1/d^2$. On a block of $d$ dates we are within
$1/d$ of a translated full grid. Both the perturbation and the grid
integration error tend to zero by uniform continuity. Fix a good block,
take full blocks and a bounded remainder, then improve the block.

In (8) take $b=3-s-\max H^o$ if positive and less than one. If the
difference is at least one, use $b=1/2$ and obtain a contradiction for
large $n$. Since $\binom{N+7}{8}\ge (bn)^8/8!$, (19) gives
$b=O(n^{-253/800})$ at $q=1$, and $s-\lambda=\eta/p<1/n$. This proves the
rate for height.

Restrict to integer laps with full contrast at most four. Then
$\lg R_o\le3-\lambda$. We claim $\eta<p^{-2.75}$ eventually in this class.
Otherwise $\max_{\rm odd} x_i\le R_o p/(3\Lambda)=O(p^{3.75})$, so all
$k$-gap lists are distinct for $k=\lceil2.38\lg p\rceil$ since
$2.38\lambda>3.75$. As in the finite argument the total log correction on
such a block is at most $4k/p$. Adding that allowance to the initial phase
and dropping the correction gives binary lifts in a band of width at most
$3-\lambda+4k/p$. For large $p$ the eligible arc is contained in
$[0,0.416]$. Uniformly in the initial phase, at most $0.418(k+1)$
positions are eligible eventually. Indeed the uniform rotation argument
above applies with slope $\lambda$, majorizing the indicator of the arc by
a continuous periodic function equal to one on it and tapering linearly to
zero over length $0.001$ on either side. Its integral is $0.417$. As
before the number of patterns is at most $2(k+1)$ using the fixed enlarged
arc. This gives $p\le2(k+1)2^{0.418(k+1)}=o(p)$ since $2.38\cdot0.418<1$,
a contradiction.

By (19), $\eta\gg m n^{-4.47}=p n^{-5.47}$, so $n\gg p^{3.75/5.47}$ in
this class. Consequently
$$
 \lg(\max x_i/\min x_i)\ge \lambda-1+\max H^o-\eta
 \ge2-O(p^{-0.216}),
$$
since $(253/800)(3.75/5.47)>0.216$. Exponentiating by $e^{-u}\ge1-u$
proves the result. Larger contrasts satisfy the bound automatically.

## 4. How many odd ranks are lifted?

Section 9 supplies $k$ with
$$
 3^k>4p/\Lambda,\qquad \lg(3(k+1))+0.284(k+1)<\lg p.              \tag{9}
$$
Let $L_j=h_j-\{sj\}$. It is nonnegative, and $L_{j+1}\le L_j+d_j-1$ since
gaps are positive. Suppose at most $p/18$ lifts are positive. Write $\tau$
for the fraction at least two. Keep all $k$-gap windows whose first and
last lifts are at most one. There are $M\ge (1-2\tau)p\ge8p/9$. Their
incoming lists are distinct since the endpoint is below $3^k$ by (5).

Let $b=61/50$, $D_0=34/25$, $z=1+b/15$. Give each path weight
$15^{-R}D_0^T$ where $R$ counts positive lifts and $T$ counts lifts at
least two, including both endpoints. There are at most $k+1$ patterns of
$d_j$ in a window, from the wrap points of the $k+1$ phases. For each
pattern the total weight of allowed paths is at most
$(1+b)z^{0.586(k+1)+1}$. Here are the row estimates. Drop the initial
site's weight factor, which is at most one. For each step $u\to v$
multiply the weight of the destination by $b^{v-u}$. This telescopes, and
recovering the original weight costs at most $b^u$ for initial lift $u$,
thus at most $1+b$ after summing over the two initial choices. From zero
the row sum is one if $d_j=1$ and $z$ if $d_j=2$. For $u\ge1$ the row sum
is at most
$$
 b^{-u}\left(1+\frac b{15}+\frac{D_0}{15}\sum_{v=2}^{u+1}b^v\right)\le1.
$$
Check $u=1$ and then use $D_0 b^2/15\le b-1$ for the extra term. On a
block starting with phase $f$, exactly
$\lfloor k(s-1)+f\rfloor\le0.586(k+1)+1$ steps have $d_j=2$. Multiplying
the maximal row sums proves the weight bound.

The code cost $R\lg15-T\lg D_0$ is nonnegative site by site. Summing
before restriction, then dividing by $M$, shows the retained average is at
most
$$
 (k+1)\frac{(\lg15)/18-\tau\lg D_0}{1-2\tau}
 \le(k+1)(\lg15)/18
$$
since $D_0^9>15$. This compensates for discarding the large endpoints. A
pattern and its lift path determine the gaps, so each code appears at most
once. Divide the weights by $(k+1)(1+b)z^{0.586(k+1)+1}$. Their total is
at most one, so the average negative binary logarithm is at least $\lg M$
by applying $\ln x\le x-1$ to $M$ times each normalized weight. Hence
$$
 \lg p\le\lg((9/8)(1+b)z(k+1))+(k+1)(0.586\lg z+(\lg15)/18)
 <\lg(3(k+1))+0.284(k+1),
$$
contrary to (9). The rate comparison follows by raising
$z^{0.586}15^{1/18}<2^{0.284}$ to the power $9000$. This argument does not
cap the intervening heights.

## 8. Descent, direction and a finite excess budget

### Floor

Use strong induction below $F=2^{27}$. Evens drop immediately and one is
known. Every odd $3\le x<2^{16}$ gives a strict drop in at most 1000 steps
by direct iteration. For larger $x<F$ use the following acceleration.
Through $1\le t\le20$, if $3^{J_t}<2^t$ there is a drop by time $t$.
Indeed, if there were no drop under this inequality, the ratio through time $t$
would be at most
$(3+2^{-16})^{J_t}2^{-t}<1$. The last strict inequality for the indicated
pairs is checked by integer powers.

Write $J_t(b)$ for the number of ones among the first $t$ bits from $b$.
Starting at $(a,b,v)=(1,0,0)$ representing $a=3^{J_{t-1}(b)}$,
$v=T^{t-1}b$, take both lifts $h=0,1$ at step $t$. Put $z=v+ha$,
$c=a3^{z\bmod2}$. Keep $(c,b+2^{t-1}h,Tz)$ if $c>2^t$. This is precisely
the parity lifting of §2. It leaves 27328 triples at 20. For each take
$0\le u<2^7$ with $x=b+2^{20}u\ge2^{16}$. Starting at $v+au$ advance in
14-step blocks until below $x$. Use the table generated by the same
lifting without discards through 14, so for $y=r+2^{14}h$ the next block
endpoint is $T^{14}r+3^{J_{14}(r)}h$. The 3496308 retained labels need at
most 26 such jumps. Thus the induction closes and every nontrivial integer
lap has minimum greater than $F$, which is itself even.

Using (5) and the logarithm enclosures in §9 gives
$$
 \frac{1054}{665}<\lambda<s<\frac{\ln3+1/(3F)}{\ln2}
 <\frac{23673}{14936}<1.585.
$$
The outer rational columns before $1.585$ have determinant of magnitude
one. Inverting the matrix expresses $(a,n)$ as a positive integer
combination of the two, so $n\ge15601$.

### Budget

Work on a finite family of distinct nontrivial integer laps. Use the
weaker floor $N=9\cdot2^{15}$, $a_i=1/x_i$,
$n_i=\lfloor\lg(x_i/9)\rfloor$, and $d_i=1_{x_i\ge12\cdot2^{n_i}}$. The
date $i+n_i$ stays fixed at even departures and increases by $1+d_i$ at
odd ones. Indeed the next octave starts at $18\cdot2^{n_i}$ and the odd
branch reaches it precisely at the stated integer threshold. The date
intervals of these lengths cover each lap once. Thus
$$
 \sum_{\rm odd}(a_{i+n_i}+d_i a_{i+n_i+1})=\sum_{\rm all}a_i
 \le(4/3+1/N)\sum_{\rm odd}a_i .
$$
For the inequality telescope the changes of $a_i$ around a lap. An even
step adds $a_i$ and an odd step multiplies by at least $2/(3+1/N)$. Let
$r_t=x_i/x_{i+t}$ at each start. Subtraction now gives
$$
 28.99\sum_{\rm odd}a_i\le
 \sum_{\rm odd}a_i[45-12(r_{n_i}+d_i r_{n_i+1})]_+ .
$$
The sum of excesses is at most the odd reciprocal sum divided by $3\ln2$.

For $15\le n=n_i\le400$ with $j=J_n$ ones use
$z_{nj}=1000\cdot2^n/(1001\cdot3^j)$. Then $r_n\ge z_{nj}$ and
$r_{n+1}\ge 2z_{nj}$ or $2z_{nj}/3$ for the two next bits. This follows by
multiplication since $(1+1/(3N))^{401}<1001/1000$. In the subinterval
$d_i=0$ there are three consecutive blocks of length $2^n$ beginning at
$9\cdot2^n$. A word has one representative in each by §2 and at most two
are units modulo three. Their reciprocal sum is at most
$2^{-n}(1/9+1/10)$. When $d_i=1$ use three blocks of length $2^{n+1}$
starting at $12\cdot2^n$ and extended words. The corresponding bound is
$2^{-n}(1/12+1/14)$. There is no repetition of a label in the family.

For $n\ge401$ a positive remainder requires $2^n/(3+1/N)^j<45/12<9$. Its
indicator is bounded by $3((3+1/N)^j/2^n)^{1/2}$. Over all binary words
the sum is at most $3\cdot2^n(0.966)^n$ by the binomial theorem and
$\sqrt{3+1/N}<1.732052$, $\sqrt2>1.414213$. At most six unit
representatives per word in nine blocks each cost at most $2^{-n}/9$.
Multiply by 45.

With $C_1=10^8/(2079441\cdot2899)$ from $\ln2>0.693147$, the entire sum of
$\eta$ is bounded by
$$
 C_1\left(
 \sum_{n=15}^{400}2^{-n}\sum_{j=1}^n\binom{n-1}{j-1}
 \frac{266[45-12z_{nj}]_+
 +195([45-36z_{nj}]_++[45-20z_{nj}]_+)}{1260}
 +90\frac{(0.966)^{401}}{1-0.966}\right).
$$
The first bit is one. The two reciprocal coefficients are in units of
$1/1260$. Rounding up after multiplying by $C_1$ in units of $10^{-12}$
once per finite octave and once for the tail gives
$961919560568+41533303=961961093871$ units. This holds for any finite
family. Every excess is positive and below one. Along unbounded periods it
tends to zero because only finitely many laps can have excess above any
fixed positive cutoff.

## 9. Two-sided logarithm bound and the finite ranges

We prove for integers $p\ge1$, $p\le S\le2p$ that
$$
 |S\ln2-p\ln3|>2^{-400}p^{-4.47}.                                 \tag{19}
$$
We retain the exponential rate in a factorial bound for the symmetric
integral. We use continued fractions for the sharper finite estimates
needed in (6) and (9).

### Clearing

Let $A(b)=\operatorname{lcm}(1,\ldots,b)$ with $A(0)=1$. Take $H=1806$,
$E=\{2,3,7,43,H\}$ with reciprocal sum one. In
$V=b!/\prod_{d\in E}\lfloor b/d\rfloor!$ the contribution to the prime
exponent from a prime power $l^j$ is $z-\sum_d\lfloor z/d\rfloor$,
$z=\lfloor b/l^j\rfloor$, by counting multiples. It is nonnegative and at
least one if $1\le z<H$ by the final fractional part. Hence
$A(b)\mid V A(\lfloor b/H\rfloor)$. The denominator factorial arguments
sum to $b-e$ with $0\le e\le4$. Their multinomial term in
$(\sum 1/d)^{b-e}$ is at most one, giving $V\le b^4\prod d^{b/d}$ for
$b\ge1$.

Write $C_0=3\prod d^{H/d}$. Inductively using
$A(\lfloor b/H\rfloor)\le3^{\lfloor b/H\rfloor}$ gives
$A(b)\le b^4 C_0^{b/H}$. This closes the induction $A(b)<3^b$ at positive
indices by $C_0\,101^H<300^H$, $10000^4<(101/100)^{10000}$, decrease of
$x^4(100/101)^x$ beyond 10000 by differentiation, and direct lcm recursion
through 10000. Retain the bound before rounding to three. Since
$C_0^{1000}<2^{1563H}$ and $b^4\le2^{50+0.002b}$ (through 4096 by size,
thereafter by logarithmic derivative),
$$
 A(b)\le2^{50+1.565b}.
$$

### Integral

Outside $3p/2<S<2p$ in the indicated strip the absolute form is at least
$p\min(\ln(9/8)/2,\ln(4/3))>p/18$ by integration. Inside it write
$$
 L_1=\ln(4/3),\quad L_2=\ln(9/8),\quad
 \Lambda=(2S-3p)L_1+(S-2p)L_2 .
$$
Use an odd positive $r$, $j=1$ if $\Lambda>0$ and $j=0$ otherwise. Set
$$
 t=(x-35)^2,\quad Z=x(70-x)=1225-t,\quad
 f=t(t-25)(t-49)/Z^2,\qquad R=Z^{j-1}f^r .
$$
Integrate $R\,dx$ on $[35,40]$ and $[40,42]$ to obtain $J_1>0,J_2<0$.
Subtracting the principal parts at zero and 70 leaves an integer
polynomial by long division with unit leading coefficient in the
denominator. Its degree is at most $2r$, and the principal parts by
symmetry are
$$
 \sum_{l=1}^{M} A_l (x^{-l}+(70-x)^{-l}),\qquad M=2r+1-j .
$$
The simple pair gives $A_1 L_i$ on interval $i$ by evaluating
$\ln(x/(70-x))$.

For every $l$ the number $70\cdot 2^r A_l/840^{l-1}$ is integral. To see
this, at primes $P=2,3,5,7$ substitute $x=P^h u$ with $h=3,1,1,1$
respectively. The numerator over $Z^M$ has roots $35,35,30,40,28,42$ each
repeated $r$ times in this list. Summing their prime exponents truncated
at $h$ gives content at least $V_P=7r,2r,4r,4r$ respectively in the
substituted polynomial. The expansion of $(70-P^h u)^{-M}$ after
extracting $70^{-M}$ has integral coefficients at $P$ by the geometric
series. Comparing the coefficient of $u^{M-l}$ in $x^M R$ gives
$$
 v_P(A_l)\ge V_P-(h+v_P(70))M+hl
 \ge h(l-1)-v_P(70)-r1_{P=2}.
$$
Only primes dividing 70 can occur in denominators before division by
powers of 840. All endpoint distances from either pole divide 840. Higher
pole integration also divides by $l-1$ and polynomial integration uses
divisors at most $2r+1$. Consequently
$$
 Q=70\cdot2^r A(2r+3),\qquad QA_1,\ Q(J_i-A_1 L_i)\in\mathbb Z,
 \qquad Q<2^{62+4.13r}.
$$

For the sign of $A_1$ substitute $x/(70-x)=-v$ formally. Then
$$
 t=1225(1+v)^2/(1-v)^2,\quad Z=-4900v/(1-v)^2,\quad dx/Z=dv/(70v).
$$
The residue is unchanged since $dx/x=dv/v$ plus regular terms and other
monomial differentials are derivatives with zero residue. Thus $A_1$ is
the constant coefficient of $Z^j f^r/70$. For $b=0,25,49$ the polynomial
$1225(1+v)^2-b(1-v)^2$ has strictly positive coefficients. Removing the
signed monomial $(-1)^j v^{j-2r}$ leaves their powers times a positive
scalar and $(1-v)^{-2(r+j)}$. The ordinary coefficient at $2r-j$ is
positive. Thus $A_1$ has sign opposite to $\Lambda$. At $v=2591/10000$,
$1225<t<3700$ and $|f|<2^{13}$. Bounding the constant term by the absolute
Laurent series there gives $|A_1|<2^{6+13r}$.

On $0\le t\le49$, $|f|<2^{-7.97}$. Bisect $[0,49]$ until every cell
$[l,u]$ passes the integer comparison
$$
 2^{797}\left(\frac{u\max(|l-25|,|u-25|)(49-l)}{(1225-u)^2}\right)^{100}<1.
$$
There are 114 final cells, maximum depth 11. Since $Z\ge1176$,
$|J_i|<2^{3-7.97r}$. Now $I=(2S-3p)J_1+(S-2p)J_2>0$ and $Q(I-A_1\Lambda)$
is a positive integer. The absolute coefficients sum to at most $p$. Take
the first positive odd $r\ge(\lg p+66)/3.84$. Then $QI<1/2$, whence
$|\Lambda|>2^{-69-17.13r}$. Since $17.13/3.84<4.47$ and
$69+34.26+66(17.13/3.84)<400$, (19) follows.

### Continued fractions and integer enclosures

Take integer part and invert the nonzero remainder repeatedly. Starting at
columns $(0,1),(1,0)$ form each next column by adding the preceding column
to the last multiplied by the digit. Consecutive determinants have
magnitude one. Substitution gives the value
$\theta=(xP_i+P_{i-1})/(xQ_i+Q_{i-1})$ at a complete quotient $x$ after
$P_i/Q_i$. The preceding signed error is $-x$ times the current one and
$$
 |P_i-\theta Q_i|=1/(xQ_i+Q_{i-1})\le1/Q_{i+1}
$$
before the final column. The final error for a finite expansion is zero.
This proves alternation, and the recurrence gives $Q_{i+2}\ge2Q_i$
starting at the integer part. For irrational $\theta$, $0<b<Q_{i+1}$
implies
$$
 |u-b\theta|\ge |P_i-Q_i\theta|,\qquad u\in\mathbb Z.
$$
Expand $(u,b)$ in the integral basis of columns $i,i+1$. The first
coefficient is nonzero and when both are nonzero their signs are opposite
by the denominator condition. Thus the errors reinforce. Intermediate
convergents shorten a digit to a positive smaller value and stop, with a
terminal one allowed. Irrationality of $\lambda$ follows from prime
factorization.

Set $U=2^{12288}$. For $q=3,2$ bound $U\ln2,U\ln3$ respectively from below
by the sum of $\lfloor2U/(j q^j)\rfloor$ over odd $1\le j<12288$, and from
above by adding 6145. Integrating $2/(1-z^2)$ to $1/q$ gives this odd
series with scaled tail bounded by $2U/(12289q^{12289}(1-q^{-2}))<1$. In
particular $0.693147<\ln2<0.693148$, $\ln3>1.0986$,
$1.58496<\lambda<1.58497$. Take the quotient interval for $\lambda$. At
each step check identical integer parts at the ends, subtract and invert
with reversed endpoints. Through the first denominator at least $2^{6000}$
there are 3520 certified columns. For each column $(u,b)$ obtain a
positive lower integer bound $g$ for $U|u\ln2-b\ln3|$ by interval
subtraction.

For $13\le t<6000$ use the last column with denominator $<2^{t+1}$. Its
$g/U$ bounds every absolute form with positive second index below
$2^{t+1}$ from below by the basis argument. Check
$$
 \binom{\lceil0.006\max(15601,2^t)\rceil+7}{8}g>48U\,2^{t+1}.
$$
For (9) increase a running $k$ from one until $3^k g>U2^{t+3}$ and check
$$
 (3(k+1))^{250}<2^{250t-71(k+1)} .
$$
These two loops prove (6) and (9) in the finite dyadic ranges for $n$ and
$p$ respectively. The smallest integer quotient of the first comparison is
one at $t=14$. The smallest right exponent minus the left bit length in
the second is 176 at $t=13,k=21$.

For $n\ge2^{4096}$ the binomial is at least $(n/167)^8/8!$, sufficient by
(19), $48\cdot167^8\cdot8!<2^{80}$ and $2.53\cdot4096>480$. For
$2^t\le p<2^{t+1}$, $t\ge6000$, take $k=\lceil(5.47t+407.47)/1.584\rceil$.
Then $\lambda k>2+400+5.47(t+1)$, so $3^k>4p/\Lambda$. Also
$k+1<3.46t+261$. The binary log of three times this affine bound is below
16 at 6000 and has derivative below $0.001$ thereafter. Adding
$0.284(3.46t+261)$ stays strictly below $t$ by the value at 6000 and the
slope bound. This completes the infinite ranges.
