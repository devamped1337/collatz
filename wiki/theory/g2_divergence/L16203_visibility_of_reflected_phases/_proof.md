---
name: theory/g2_divergence/L16203_visibility_of_reflected_phases/_proof
desc: |
  Reflect inverse words into the minus map. First-hit series isolate the
  poles, and a sliding height estimate separates further laps. On each
  radius, use the rational rank of the entrance masses and the real
  radicals in their ratio field to test phase loss.
tags: []
sources: []
created: 2026-12-27T11:47:27Z
updated: 2026-12-27T11:47:27Z
---

# theory/g2_divergence/L16203_visibility_of_reflected_phases/_proof

***

For [[theory/g2_divergence/L16203_visibility_of_reflected_phases/_index|L16203]]
we use parity coding, elementary complex analysis, linear algebra and finite
certificates. The field argument concerns the limiting entrance masses.

## 1. Maps and notation

Use $T(2x)=x,\ T(2x+1)=3x+2$ on positive integers. An orbit either repeats
and is eventually periodic, or eventually leaves every finite set. Call the
second alternative escape. Write $\log=\log_2$, reserve $\ln$ for base $e$,
and put

$$
\theta=\log 3,\quad \gamma=1-\theta/2,\quad \sigma=\theta/(2\gamma^{3/2}).
$$

On odd sites write $g(x)=v_2(3x+1)$, $Sx=(3x+1)2^{-g(x)}$,
$d(x)=3\,2^{-g(x)}$, $\alpha_x=3x/(3x+1)$. Odd and shortcut time give the
same escape decision. Between odd sites the intervening halving string ends
at its smallest site.

Write $T_s$ for the shortcut with odd branch $(3x+s)/2$, $s=\pm1$, and $S_s$
for its odd return. Without a sign we mean $s=1$.

## 2. Distinguishing the native map from edited rules

For native claims, at every departure, crossings included, require a single
edge with positive odd integer source and target and positive integer delay.
For every finite list require

$$
\sum_{x\to y}2^{-g}(2^gy-3x-1)^2=0.
$$

This forces each identity separately and oddness forces the exact valuation.
Lattice and uniqueness checks are essential. For comparisons retain the
source loss $\alpha_x$ even for edited edges. On a finite cut the matrix has
columns $w_x z^g e_y$, omitting crossings and summing alternatives for a
branch. In the determinant of identity minus this matrix only disjoint sets
of circuits contribute, with a minus sign per circuit, by permutation
expansion. A single lap thus gives $1-z^G\prod w_x$, where $G$ is its total
delay. Every deterministic eventual lap in the table has loss product below
one and finite total squared frequency energy. These are controls for the
signs, lattice and distinctions between recurrence, escape and poles.

| Comparison rule | Odd lengths and shortcut durations | Native identity |
|---|---|---|
| $3x-1$ from $1,5,17$ | $(1,1),(2,3),(7,11)$ | defect $-2$, reflected below |
| $3x+5$ from 19 | $(3,5)$ | defect 4 |
| $3x+7$ from 5 | $(2,4)$ | defect 6 even with congruence modulo six |
| $1/17,19/5$ | $(2,7),(3,5)$ | rational law, numerator offsets 17 and 5, wrong lattice |
| $5x+1$ from $1,13,17$ | $(2,5),(3,7),(3,7)$ | defect $2x$, only 200 odd steps tested from 7 |
| 445 | native $167,3$, extras $83,4$ and $41,5$ | extra defects $-8,-24$, branching |
| $T_M,\ M=10^{12}+3$ | 77 native odd steps, 162 shortcuts to 1 | loop defect $-M-1$ at delay one |

For the rational controls apply the shortcut to odd numerators with
offset equal to the odd denominator. The denominators remain fixed by
coprimality. At 445, take either extra edge, then follow native steps back
to 445. The native successor 167 lies outside this union. In the slope
determinant use $w_x=3/2^g$ on each edge. The two
relaxed laps through 445 have 17 steps and delay 27 each. Their union on 19
vertices has 20 edges, and its slope determinant is
$1-2(3^{17}/2^{27})z^{27}$ because they intersect. The map
$T_M$ replaces the departure at $M$ by a loop of delay one, leaving all
other departures native. This adds the
determinant factor $1-w_Mz$ as no old lap goes through $M$. A finite-horizon
decision below a tamper site cannot authenticate the law.

For further comparisons an odd unit means an odd integer coprime to three.
Write $t=(3x+1)/2$ at a large odd unit modulo three. The signed ray takes the
odd one of $t,t-1$. For an integer $s\ge0$ put $Q=2^s q$ with $q$ odd
positive divisible by three. From $x=-1\bmod 2^{s+1}$ take the one of $t,t+Q$
restoring the congruence $-1$ modulo $2^{s+1}$. Exactly one works by
$t+1=3(x+1)/2$. For a link, start
with $t+kQ$ and apply $s$ native shortcuts. The first $s$ bits stay fixed and
the resulting value changes by $3^j qk$, $j$ the odd count, so exactly one
$0\le k<2^{s+1}$ restores this congruence. Any edit by $b$ before the
remaining halvings has
defect $2b$. The rays retain units and grow by at least $4/3$ above 3.
Unedited steps in that class decrease $v_2(x+1)$, forcing infinitely many edits.

For the switch use $313\to289\to217$ at delays two, editing 313. From
$p_0=217$ use

$$
q_i=(3p_i+1)/4+\Delta_i\equiv11\bmod16,\quad
\Delta_i\in\{6,12,\ldots,48\},\qquad p_{i+1}=(3q_i+1)/2 .
$$

The choices exhaust odd residues and restore $p_i\equiv1\bmod8$. We have
$q_i<p_i$, $8p_{i+1}=9p_i+7+12\Delta_i$. Both lists increase and are disjoint
by residues. The first pairs $(217,187),(281,235),(353,283)$ and $q_3>313$
keep the feed separate. Restoring only $217\to163$ gives
$163,245,23,35,53,5,1$. The defect at 217 changes from 96 to zero. Neither
continuation returns to 217, so open determinants agree at every cut, and
crossings agree from 217 up. The upper tail repeats delays $2,1$.

Finally launch signed rays at all odd units $9<x\le K$, $K\ge21$, keeping the
exterior native off their union. Compare with the same exterior and the even
choice in the band followed by halvings. Each lower step there decreases the
odd value, with the low units reaching 1 via 5 or $7\to11\to1$. No circuit
meets the band in either law. Thus the determinants agree and the crossings
agree for $R\ge2K$. With choices $t,t+3$ the same conclusions hold, with 11
falling to 5. The signed odd successor is injective on the union of launched
rays. The unadjusted images of distinct odd inputs differ by at least three,
while the adjustments differ by at most one. Off that union $1$ and $5$ both
map to $1$.

Starts $p>4K/5$ in the band jump above $K$, so their futures cannot meet by
cancellation of common steps. Unequal meeting times would put one start
strictly above $K$. For a start, place its product of losses through the
first crossing in the coordinate of its first exterior odd site, or use
the zero column if it never crosses. The upper columns for these starts
have distinct nonzero coordinates. Their rank equals the number of these
starts, nine at
$K=121$, whereas the lower law gives zero for $R\ge2K$. The loss to exit
exceeds $1-4/(3p)\ge29/33$ by summing a geometric bound on reciprocal
heights.

The pure edited tails have periodic bits of period dividing three and losses
tending to a positive limit exponentially fast. Geometric summation bounds
ordinary truncations on closed arcs avoiding third roots of unity. For
tapered observations the same geometric cancellation can be applied twice by
taking second differences. These examples break native parity coding by
giving identical future bits at distinct sites. They defeat any argument from
open determinants, finite verification alone or the size of the edited set.
Throughout, the inverse reflection requires the exact native inverse word,
the energy estimates require native coding and height control, and the
density argument requires the exact inverse residue and affine laws. The
minus law is used separately where indicated. None of the other controls is
substituted into these native implications.

For each pure periodic bit tail, truncating and multiplying its weighted
polynomial by $1-z^3$ gives squared coefficient norm at most six. In each
residue class the nonzero values decrease from at most one. Their total
variation including zero extension at both ends is at most two, and each
difference has modulus at most one. For the auxiliary determinant
comparisons, factoring an invertible $B$ and using column multilinearity
gives $\det(B-uv^t)=\det B(1-v^tB^{-1}u)$. With two updates $UV^t$ the factor
becomes $\det(I_2-V^tB^{-1}U)$ by eliminating either diagonal block in the
matrix with rows of blocks $(B,U)$ and $(V^t,I_2)$.

## 3. Two elementary estimates and the reflected floor

Let $b_i=T^ix\bmod2$, $J_t=\sum_{i<t}b_i$, $W_t=t-\theta J_t,\ R_t=2^{W_t}$.
For either offset $s=1,-1$, with the matching shortcut and bits, we have

$$
T_s^t x=x/R_t+sU_t,\quad
U_t=2^{-t}\sum_{i<t:b_i=1}2^i3^{J_t-J_i-1},\quad
R_t U_t=\tfrac13\sum_{i<t:b_i=1}R_i .                 \tag{1}
$$

This follows by affine composition. Adding $2^i$ to a start preserves the
first $i$ bits and changes the site at $i$ by $3^{J_i}$. Thus each word of
length $t$ occupies one residue modulo $2^t$.

On a simple shortcut segment the number of sites in $[2^j,2^{j+1})$ is
bounded by $5(99/50)^j+j$. Drop the last $j$ sites. For odd count at most
$3j/5$, the distinct $j$-step images are at most $2\cdot3^{3j/5}+(3/2)^j$ in
height, using the all-odd upper offset. For higher counts the parity
bijection and weighting ones by $3/2$ bound the number by
$(5/2)^j(3/2)^{-3j/5}$. Both comparisons follow by taking fifth powers. Hence
the reciprocal sum is at most $5/(1-99/100)+2=502$. For distinct odd
departures one may stop at the last odd site, since repeating an intervening
even site forces repeated odd sites at the ends of the strings. In particular

$$
\prod\alpha_x\ge e^{-168}\quad(+),\qquad
1\le\Gamma=\prod\frac{3x}{3x-1}\le C=e^{252}\quad(-) .       \tag{2}
$$

Use $\ln(1+1/(3x))\le1/(3x)$ and $\ln(1+1/(3x-1))\le1/(2x)$.

**Reflected floor.** Every positive integer below
$M_0=3\cdot2^{33}=25769803776$ reaches $1,5$ or $17$ for the minus sign. Here
is the induction underlying the full
[[theory/g2_divergence/L16203_visibility_of_reflected_phases/evidence/_index|finite certificate]].
All positive odd starts below $2^{16}$ reach the markers directly. Even
starts decrease. Above this base an odd $x$ is covered already if $(2x+1)/3$
or $(8x+5)/9$ is integral. Each is smaller, the second goes via
$(4x+1)/3,2x,x$, and the first goes directly to $x$. The initial markers are
all below the base, so the smaller visitor has not used up the conclusion
before hitting $x$. This leaves classes $0,2,3,6,8$ modulo nine.

For the other inputs discard every prefix with $3^{J_i}<2^i$, which
guarantees descent by (1) with the negative offset. At $k=22$ enumerate the
93222 surviving triples $(a,b,v)$, where $x=b+2^k u$, $0\le b<2^k$,
$a=3^{J_k}$ and $T_-^kx=v+au$. Each new bit takes the next step from $v$ or
$v+a$, updating $a$ by the odd multiplier. At $h=15$, $B=2^h$, use

$$
f=va^{-1}\bmod B,\quad l=b-2^kf,\quad y=(v-af)/B,\quad m=u+f .
$$

Thus $x=l+2^km$ and the current image is $By+am$. For $am=Bq+z$ use the same
lifting table at $z$ to return $(r,s)=(3^{J_h(z)},T_-^h z)$ with a flag
requiring $a3^{J_i(z)}>2^{k+i}$ for $1\le i\le h$. The full image is
$s+r(q+y)$. For each $l\bmod9$, bucket the flagged $m$ by the
condition $l+2^km\bmod9\in\{0,2,3,6,8\}$. Take exactly
$f\le m<f+M_0/2^k$ by binary search. This retains 100770069 rows including
100769799 at least the base. If the resulting image has not decreased, blocks
of 14 further steps by (1) give strict descent before exhausting the guard of
128 blocks. The tables implement the induction without any size cutoff on
intermediate values. The sieve applies to the minus map only.

## 4. The unrestricted scalar

With $e_x$ the coordinate vector on the positive odd lattice, set
$D_+e_x=d(x)e_{Sx}$. At each fixed gap the map is injective, so the norm on
counting $\ell^2$ is at most $\sum_{g\ge1}3/2^g=3$. For $m>0$ odd use any
positive odd row $y\equiv-m\bmod 3^n$ and define

$$
A_n(m)=\sum_x |(D_+^n)_{yx}|^2,\qquad
{\cal A}(u)=\sum_{n\ge0}u^n\sum_{m>0\ {\rm odd}}m^{-16} A_n(m).
$$

This is independent of row representative. Indeed each integral inverse
$(2^gy-1)/3$ is odd positive and corresponds to $(2^gm+1)/3$ for the minus
law, consuming one trit and preserving opposite residues. The full inverse
words agree and are counted once by forward determinism. To realize the germ
from the positive resolvent, take $r>3$, average
$r^2\|e_y^*(re^{i\phi}-D_+)^{-1}\|_2^2$ in $\phi$ with row precision $3^N$,
and let $N\to\infty$. Geometric expansion and orthogonality agree through $N$
at $u=r^{-2}$, with tail bounded by the geometric majorant of ratio $9/r^2$.
This works after summation over labels too. Scalar continuation makes no
assertion about operator inversion there.

In this section let $x_n=S_-^n x$ use the odd minus law, $d_n(x)=3^n2^{-G_n}$
its slope with total delay $G_n$, and $\Gamma(x,n)$ the minus product in (2).
Then $d_n(x)=(x_n/x)\Gamma(x,n)$. In particular the coefficient of $u^n$ in
the scalar is $\sum_x x^{-2}x_n^{-14}\Gamma(x,n)^2$.

### 4.1. All candidates and a finite witness test

For each terminal $m$ form

$$
H_m(u)=\sum_{x:\ t_m(x)<\infty} d_{t_m(x)}(x)^2u^{t_m(x)},\qquad
t_m(x)=\min\{n\ge0:x_n=m\}.
$$

A first hit has distinct departures. Write $\|H\|_A$ for the sum of absolute
Fourier coefficients on the circle. We have $\|H_m\|_A\le 2C^2m^2$. For a
primitive minus cycle $B$ let $l_B,G_B$ be its length and duration,
$b_B=3^{l_B}2^{-G_B}>1$, and $r_B=b_B^{-2/l_B}$. The inequality follows by
multiplying the gains on the lap. Padding first hits by laps gives exactly

$$
{\cal A}(u)=
\sum_{m\ {\rm nonperiodic}}m^{-16}H_m(u)
+\sum_B\frac{\sum_{m\in B}m^{-16}H_m(u)}{1-b_B^2u^{l_B}}.    \tag{3}
$$

Here nonperiodic refers to the terminal itself, including preperiodic
terminals. For any fixed length, $2^{G_B}<3^{l_B}$, giving finitely many gap
words, and each has at most one fixed point by unequal powers. Also
$b_B\le C$ by (2), so the denominators tend uniformly to one on compact
subdisks as lengths grow. The numerators are summable in absolute norm since
$\sum_m m^{-14}<\infty$. This proves meromorphy throughout the disk and at
most simple poles. The only candidates are $u_0=r_B\zeta,\ \zeta^{l_B}=1$.
At a matched root the derivative of the denominator is $-l_B/u_0$.
The normalized residue is

$$
{\cal R}(u_0)=-\operatorname{Res}_{u_0}{\cal A}/u_0
=\sum_{B:\ b_B^2 u_0^{l_B}=1}\frac1{l_B}\sum_{m\in B}m^{-16}H_m(u_0).       \tag{4}
$$

Every positive real candidate occurs because $H_m(r_B)\ge1$. The
normalized residue there is positive and the ordinary residue negative.

Here is an effective description also at nonreal phases. Generate the finite
collision list by matching $G_B/l_B$ and requiring the order of
$\zeta$ to divide $l_B$. Indeed
$r_B=(2^{G_B/l_B}/3)^2$, and $l_B(1-r_B)\le2\ln C=504$, so rational lower
bounds on $1-r_B>0$ suffice for finite enumeration. In (4) retain only
$x\le L,\ t_m(x)\le L$, calling the resulting algebraic number $V_L$.
**Exactly** the following candidates are poles

$$
\exists L\ge1:\quad
|V_L|>
2^{756}(L^{-1}+2|u_0|^{L+1})
\sum_{B\ {\rm matching}}\frac1{l_B}\sum_{m\in B}m^{-14}.       \tag{5}
$$

Indeed $\sum_{x>L}x^{-2}\le1/L$, omitted later hits cost at most
$2|u_0|^{L+1}$ before the common factors, and $C^2<2^{756}$ by $e^2<8$ from
the exponential series. The error tends to zero. Strict inequalities can be
witnessed by rational approximations to the roots, for instance bisection for
the positive radius and convergent sine and cosine series with alternating
tail bounds after range reduction. There is no claimed finite stopping rule
in a cancellation case.

There is also an absolutely summable bilateral Fourier trace on $|u|=1$. In
(3) expand each cycle denominator as $-\sum_{k\ge1}b_B^{-2k}u^{-kl_B}$. The
norm cost is bounded by

$$
2C^2\sum_B\frac{\sum_{m\in B}m^{-14}}{b_B^2-1}
\le 6C^2\sum_{m\ {\rm odd}}m^{-13},
$$

since $b_B\ge1+1/(3\min B)$. The nonperiodic part has only nonnegative
frequencies. In particular each coefficient at a negative frequency is
nonpositive. If there are infinitely many cycles, their radii tend to one
along a subsequence, and the negative coefficients cannot decay
exponentially. Indeed for each $B$, at $-kl_B$ the term $x=m$ alone
contributes magnitude $m^{-16}b_B^{-2k}$ without cancellation. Conversely
finitely many cycles yield exponential decay there by the geometric
expansions, since a term at $-n$ requires $kl_B\ge n$. This trace is a
termwise circle value. No passage uniformly across accumulating poles is
involved.

### 4.2. Visibility of the ten phases

The known cycles, with equations $u^{l_B}=b_B^{-2}$, are

| Sites in order | $b_B$ |
|---|---|
| $1$ | $3/2$ |
| $5,7$ | $9/8$ |
| $17,25,37,55,41,61,91$ | $2187/2048$ |

We certify the two longer laps using their first-hit sums. For $m=5,17$, let
$a=r_B$. For a simple first-hit path to any site on this cycle,
$\Gamma(x,j)a^{j/2}<2$. It avoids 1, the product at odds 3 through 49 is
below two, and each height at least 51 has gain at most
$153/152<b_B^{1/l_B}$. Here the split is by height, independent of
chronological order. The verifier iterates odd $x\le20000$ to the first of
$1,5,17$ in at most 110 steps. Counts are $3258,3238,3504$. With $D=10^{12}$,
$s=\lfloor Da\rfloor$, accumulate $\lfloor Dd_j(x)^2(s/D)^j\rfloor$ by
$j\bmod l_B$ for hits to $m$. The two lists are

| $m$ | $s$ | sums |
|---|---:|---|
|5|888888888888|1345808621128, 685163796517|
|17|981412901043|1355523347700, 772852972117, 456399753232, 923062254663, 184334611330, 303414460999, 641671014178|

Dividing by $D$ gives a cyclic polynomial $c$. Solve $c*v=1_{\{0\}}$ by
rational elimination on the cyclic group. In both cases $\|v\|_1<3$ and

$$
\|v\|_1\left(4m^2/20000+\#\mathrm{hits}/D+110\cdot8m^2/s\right)<1/5.
$$

The three errors bound the square tail, rounding, and the change of radius by
$1-(s/(Da))^j\le j/s$. At every phase $|c(\zeta)|\ge1/\|v\|_1$, so
$H_m(a\zeta)\ne0$. For $y=S_-^i m$ on this lap, paths ending at $y$ that
visit $m$ have a visit precisely $i$ steps before the end, for $0\le i<l_B$.
The rest have distinct departures and hence a regular series. The
contribution involving $m$ to the generating series for $y$ therefore equals
the full series for $m$ multiplied by $u^i d_i(m)^2$. Including the terminal
weights gives a relative factor of modulus
$(m/y)^{16} a^i d_i(m)^2 < 4(m/y)^{14}$. Thus the relative residue moduli
from other terminals total at most $4\sum_{y\ne m}(m/y)^{14}<1$ by the same
gain bound. The one-site pole is on the positive axis by (4). Radii are
distinct by the displayed gains, and Section 4.3 separates all other cycles.

### 4.3. A sliding height estimate and the sharp radius as a limit

Let $B$ be any further cycle. All its sites exceed or equal $M_0$ by Section 3.
Put $r_{\rm cert}=(1-722/(1000(3M_0-1)))^2$. In a sliding block of $k=665$
odd sites, allowing wraparound, pick a minimum $x_*$ at index $i$ numbered
from zero. For each relative index $j\in[-i,k-1-i]$ put

$$
v_j=3^j 2^{-\lfloor j\theta\rfloor},\qquad
L=\frac{3M_0-1}{3M_0-1-k}.
$$

The ratio $x_{i+j}/x_*$ is $v_j$ times an integral power of two times a
factor in $[1/L,1]$ for $j>0$, in $[1,L]$ for $j<0$. Indeed the log loss in
absolute value is at most $k/(3M_0-1)$ in natural units and $e^t\le1/(1-t)$
for $0\le t<1$. The exact checks give $v_j>L$ for $0<j<k$ and $v_j L<2$ for
$-k<j<0$. Thus before the power of two the ratio is in $[1,2)$, and that
power cannot decrease it. Define $u_j=L/v_j$ if $j>0$, $u_j=1/v_j$ otherwise.
Then

$$
\frac1k\sum_{h=0}^{k-1}\frac{M_0}{x_h}
\le \max_{0\le i<k}\frac1k\sum_{j=-i}^{k-1-i}u_j <722/1000 .
$$

The maximum average times $10^6$ has floor 721739. All comparisons use
rational dyadic reduction of $3^j$. Average the inequality over all starting
positions of the lap. As $1/(3x-1)\le(M_0/x)/(3M_0-1)$, this gives

$$
\frac{\ln b_B}{l_B}<\frac{722}{1000(3M_0-1)},\qquad
r_B=\exp(-2\ln b_B/l_B)>r_{\rm cert}.
$$

Since $r_{\rm cert}>1-187/10^{13}$ by cross multiplication, the known ten
phases lie strictly inside. This is an exact count of ten simple poles even
on the closed disk of that radius.

Define $R_{10}$ as the supremal radius at most 1 giving exactly ten poles in
the open disk. For $K\ge M_0$, iterate every odd start through $K$ for $K$
odd steps, recording the first positive return if any, and take the smallest
radius of a further lap found by a return to its starting point, using 1 for
an empty list. Denote this finite number by $r(K)$. Then

$$
\max\{r_{\rm cert},\min(r(K),1-504/K)\}\le R_{10}\le r(K).
$$

An omitted cycle has length greater than $K$, or minimum greater than $K$. In
the latter case $\ln b_B/l_B\le1/(3K-1)$, in the former use (2). This proves
the bracket with width at most $504/K$. Every further lap gives a genuine
positive pole. Thus $R_{10}$ is a computable real, and $R_{10}=1$ exactly
when the three listed cycles exhaust the minus law. Infinite cycles force a
pole accumulation at $+1$. We do not infer accumulation on every arc or
survival of every nonreal phase.

### 4.4. Arithmetic obstruction to losing phases

Fix a radius with at least one cycle. Use $L$ for the least common multiple
of all matching lengths, $\lambda=G_B/l_B$, $\alpha=2^{2\lambda}$ and
$\xi=\exp(2\pi i/L)$. Thus $9u=\alpha\xi^k$ at the candidate grid. Let $d$ be
the reduced denominator of $2\lambda$. The following result uses a subgroup
of order $D'$ equal to $d$ or, only for even $d$, possibly $d/2$.

For each matching cycle choose a marker $m$ and successive terminals
$m_i=S_-^i m$, $0\le i<l=l_B$. Form the rational polynomial and real
coefficient list

$$
A_B(z)=\sum_{i<l} m_i^{-16}4^{-G_i(m)}z^i,\qquad
C_{B,j}=\sum_{x:\ t_m(x)=j+vl,\ v\ge0}4^{vG_B-G_{t_m(x)}(x)},\quad 0\le j<l .
$$

All entries are positive by the cycle itself. Their convergence follows by
multiplying by $\alpha^j$ and using the first-hit estimate. Set
$C_B(z)=\sum_{j<l}C_{B,j}z^j$. In the ring with relation $z^L=\alpha^L$
reduce

$$
P(z)=\frac1L\sum_B A_B(z) C_B(z)
\sum_{v=0}^{L/l_B-1}(z^{l_B}/4^{G_B})^v
=\sum_{j<L}P_j z^j .
$$

Then $P(\alpha\xi^k)$ is exactly (4), assigning zero also to grid points that
were never candidates. The geometric sum enforces the phase test. At an
allowed phase $C_B(9u)=H_m(u)$, and paths to $m_i$ through $m$ give precisely
the corresponding multiplier in $A_B$, by the argument of Section 4.2. The
remaining first segment without a visit to $m$ gives an analytic term since
it has no repeated departures. Reduction uses only rational operations.

Here and below $D'=[\mathbb Q(\xi,\alpha):\mathbb Q(\xi)]$.

Let $r$ be the dimension over the rationals of the span of **all** $C_{B,j}$
at this radius. In every orbit of the shift $k\mapsto k+L/D'$ containing a
visible pole there are at least $\lceil D'/r\rceil$ visible poles, and no run
of $r$ successive missing positions. The run assertion holds for any
generator of this shift group. In particular use the orbit through zero. For
a single cycle with $\gcd(2G_B,l)=1$ this is the whole grid. In that case the
terminal polynomial cannot erase a single phase. A missing phase requires
$r\ge2$, and a block of $b$ missing consecutive phases requires $r>b$. If
only the real positive pole survives then the $l$ entrance masses must be
rationally independent with the specific ratios
$C_{B,j}/C_{B,0}=\alpha^{-j}$.

Here are the algebraic details. The field $K=\mathbb Q(\xi)$ contains all
$d$-th roots of unity. The roots of the minimal polynomial of $\alpha$ over
$K$ are distinct and among $\alpha\xi^{aL/d}$, since the polynomial divides
$z^d-\alpha^d$. Each such root gives an automorphism of $K(\alpha)$ over $K$
by evaluating polynomial expressions there, using division by the minimal
polynomial for well-definedness and the presence of the root of unity for
surjectivity. Their multipliers form a subgroup, of order $D'$ dividing $d$.
The constant coefficient gives $\alpha^{D'}\in K$. Every real element of $K$
has only real rational conjugates. Indeed an embedding of a subfield into the
complex numbers extends on adjoining $\xi$ by choosing a root of its
transported minimal polynomial. Existence of a complex root follows by
minimizing the polynomial modulus on a sufficiently large disk. At a nonzero
minimum value one can choose the direction of a small displacement to make
the lowest nonconstant Taylor term opposite to that value and strictly lower
the modulus. The new image of $\xi$ is a power of $\xi$ of the same order, so
the extension commutes with conjugation on $K$. Now $2^{a/b}$ in lowest terms
has degree $b$ over the rationals. The product of its conjugates has absolute
value $2^{a e/b}$ for degree $e$, rational only if $b\mid e$ by prime
factorization. As the polynomial has at most two real roots, $d/D'\le2$. This
also proves the terminal assertion when $d=l$, by the degree of every root of
$z^l-4^{G_B}$. In that case $l$ is odd and $D'=l$.

To prove the rank assertion express $P_j$ in the chosen rational basis of the
entrance span. The vector of grid values belongs to the complex span of at
most $r$ columns obtained by evaluating rational polynomials, with entries in
$K(\alpha)$. There is a column in their span **with algebraic coordinates**
and precisely the same support. In fact impose all the given zero rows by
elimination over $K(\alpha)$. The complex solution space is generated by the
resulting field basis. No surviving row vanishes on the whole space. Combine
the basis with successive powers of one integer avoiding the finitely many
roots of the surviving rows. Applying the automorphisms to this column shifts
its support cyclically along the indicated orbits and keeps it in the same
span. On a nonempty orbit the supports of a spanning subfamily of at most $r$
shifts must cover the orbit. A nonzero entry followed by $b$ zeros gives
$b+1$ independent shifts by a triangular minor on those positions. Finally in
the single reduced case with only one surviving phase, the entrance
polynomial vanishes at all other phases. Discrete Fourier inversion by a
geometric sum gives the stated ratios.

**A field obstruction from a single missing pole.** Suppose there is a single
cycle at this radius and $\gcd(2G_B,l)=1$. Write

$$
F=\mathbb Q(C_{B,j}/C_{B,0}:1\le j<l)\subset\mathbb R .
$$

If a single phase of order $s$ is missing, then for at least one prime $p\mid s$,

$$
2^{1/p}\in F .                    \tag{5a}
$$

In particular a missing phase of prime order forces the specific radical for
that prime. This is an obstruction in the field of the actual ratios, with no
cyclotomic adjunction in the conclusion. It applies even when these numbers
are transcendental.

To prove it let $h$ be the degree of $\alpha$ over $F(\xi)$, now with $L=l$.
The subgroup argument above gives $h\mid l$ and $\alpha^h\in F(\xi)$. Its
$(l/h)$-th power is rational. Every conjugate over $F$ of a real element of
$F(\xi)$ is real, by the same extension argument since $F$ is real and fixed.
An odd power has a unique real inverse. Therefore $\alpha^h\in F$. With
$m=l/h$ this implies $2^{1/m}\in F$ by Bézout applied to $2G_B,m$. Conversely
$h$ divides any integer $v$ for which $\alpha^v\in F$, by invariance under
all $h$ multipliers.

At $\zeta=\xi^k$ the terminal factor is nonzero. Split
$C_B(\alpha\zeta)/C_{B,0}$ in the basis $1,\alpha,\ldots,\alpha^{h-1}$ over
$F(\xi)$. The phase is missing exactly when **all** $h$ sums

$$
\sum_{a=0}^{m-1}\frac{C_{B,i+ah}}{C_{B,0}}(\alpha^h)^a(\zeta^h)^a,
\qquad 0\le i<h ,
$$

vanish, since the additional factors $\zeta^i$ are units. In particular every
phase of order dividing $h$ survives by positivity. Thus $s\nmid h$ for a
missing phase. As $s\mid hm$, some prime $p$ divides both $s$ and $m$, which
gives (5a). Consequently all phases survive if the field contains none of
these radicals. One sufficient condition is that every element of $F$
algebraic over the rationals has only real conjugates, since $2^{1/p}$ has
degree $p$ and nonreal conjugates for odd $p$. Equivalently as a necessary
arithmetic test for loss, some quotient of two integer polynomials in the
ratios, with nonzero denominator, must equal the indicated positive radical.

These obstructions concern the actual, unrestricted series. A rank or field
argument on rational truncations alone would be invalid. No bound on the
rational rank or exclusion of radicals for the limiting masses is assumed or
proved.
