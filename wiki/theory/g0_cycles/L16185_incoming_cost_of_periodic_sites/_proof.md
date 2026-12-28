---
name: theory/g0_cycles/L16185_incoming_cost_of_periodic_sites/_proof
desc: |
  Unit descent, incoming odd paths, three forward clocks and explicit excess sums.
tags: []
sources: []
created: 2026-12-27T11:48:21Z
updated: 2026-12-27T11:48:21Z
---

# theory/g0_cycles/L16185_incoming_cost_of_periodic_sites/_proof

***

For [[theory/g0_cycles/L16185_incoming_cost_of_periodic_sites/_index|L16185]]
we work with complete laps.

On positive integers take $T(x)=x/2$ for even $x$ and $T(x)=(3x+1)/2$ for odd
$x$. Count primitive cycles once up to rotation. In all sums and in the set
$\mathcal P$ of periodic sites omit the cycle $1,2$. Include even sites in
$\mathcal P$. Write $S$ for a least period, $p$ for its odd count, $m,B$ for
the minimum and maximum odd labels, and put
$$
 \lg=\log_2,\qquad \theta=\lg3,\qquad \kappa=1/\theta,\qquad
 \eta_C=S-p\theta.
$$

We first show that every positive integer prime to three below
$$
 M=3^{13}2^{18}=417\,942\,208\,512
$$
reaches 1. Across all periods,
$$
                     \sum_C\eta_C<0.148681124878,\qquad \sum_C\eta_C^{49/50}<0.94 .
$$
The supplement derives the second bound from the same finite totals. Every
nontrivial cycle has $m>M$, $p\ge190537$, $S\ge301994$ and
$S=\lceil p\theta\rceil$.

The incoming odd path gives a weight modulo $3^{12}$. We subtract three
forward costs from this weight, then retain the cyclic order of the remaining
scores when bounding contributions from five additional binary steps.

## 1. Basic identities

A cycle contains an odd site and its least site is odd since even steps
decrease. All sites are units modulo three because an odd step produces a unit
and halving preserves units. Cycles are disjoint or identical, so each fixed
iterate is injective on their union. For consecutive odd labels $x,y$ at
distance $g$ in shortcut steps,
$$
 2^g y=3x+1,\qquad
 \eta_C=\sum_{x\text{ odd on }C}c(x),\qquad
 0<c(x)=\lg(1+1/(3x))<1/(3x\ln2).                      \tag{1}
$$
Multiply the ratios around the cycle and integrate $1/(1+u)<1$ for $u>0$.

Let $J_t(x)$ count the odd departures in the first $t$ steps. Every length-$t$
parity word specifies one residue modulo $2^t$, and
$$
 T^t(r+2^t a)=T^t r+3^{J_t(r)}a,\qquad 0\le r<2^t,\quad a\ge0.       \tag{2}
$$
Allow zero for tables. At length zero this holds. The two lifts of a residue
at the next level give opposite parities at time $t$ since the slope is odd.
Advancing each lift gives the claimed slope at the next level and proves
bijectivity.

### Seven controls and an edited chain

The seven controls illustrate which steps need the precise map. For a modified
shortcut $F$ write $2F(x)-3x-1$ for its error at an odd site. A string lists
consecutive gaps between odd sites, one digit per gap. The columns refer to
the high moment estimate, the present bounds, and the height and range
argument.

| Test and witnessed gaps | Growth | Finite descent and mass | Height and range |
|---|---|---|---|
| $3x-1$ at $1,5,17$ with $1,12,1112114$ | Error $-2$. The affine offset changes. Reflection shares the binary moment estimate, since on signed residues the minus map is conjugate by negation. | The positive correction and the unit descent conclusion fail. | The sign of the log form and of the phase error reverses. |
| $3x+5$ at $19,1$ with $113,3$ | Error $4$. Binary lifting survives. | The inverse numerator and the drift change. At 1 the ceiling identity fails. | The factor $1/(3x)$ changes to $5/(3x)$. |
| $3x+7$ at $5,7$ with $13,2$ | Error $6$ despite the match modulo six. | The predecessor, the octave boundary and the floor proof use the exact adder. | The height correction has a factor seven. The period threshold fails. |
| Rationals $1/17,19/5$ with $25,113$ | Zero odd error. On the separate numerator grids the adders are 17 and 5. There is no single integer count over all grids. | The unit induction and the fixed number of representatives of a binary word in a real interval require integers. | Equality from a short residue word uses integer spacing. |
| $5x+1$ at $1,13,17$ with $14,115,133$ | Error $2x$, changed slopes and tilt. | Even the image of 1 is divisible by three. | The logarithms in the integral and the phase rotation change. |
| Relaxed 445 relation | The native path is $445,668,334,167$. Branching to allow 83 and 41 loses the function property. | Each deterministic realization below breaks an exact step. | The unedited product and gap equations fail. |
| One-point edit $T_N$, $N=10^{12}+3$ | A fixed point added at $N$ need not affect a growth exponent. The global affine law fails. | Its odd error is $-N-1$. Agreement below the floor cannot justify the all-height recursion. | The new fixed point fails the positive log identity. |
| Edited chain below | An escaping chain has no periodic permutation. | Edits occur arbitrarily high and prevent the native inverse calculation. | There is no closed log form or cyclic averaging on the chain. |

In the 445 test take respective first images $668,664,656$ and set the image
of 167 to 250 when encountered. Follow the native law elsewhere. The odd
successors of 445 are respectively $167,83,41$. In each case there are 27
distinct shortcut sites, 17 odd and ten even, with a single error respectively
$-2,-8,-24$. The unedited $N$ reaches 1 in 162 steps. The first 513 shortcut
sites from 7 for $5x+1$ are distinct, a finite check only.

For the escape control let $Q_0=-1$ with $s=0$, or $Q_0=2^s w$ for $s\ge0$ and
positive odd $w$ divisible by three. Put $m_0=2^{s+1}$. Start at an
arbitrarily large odd unit with $x+1=m_0 u$ and use
$$
             F(x)=T(x)+Q_0\,1_{u\text{ odd}}
$$
on the resulting chain, leaving other sites native. Since $T(x)+1=3m_0u/2$,
the new quotient is $(F(x)+1)/m_0=(3u+w\,1_{u\text{ odd}})/2$, taking $w=-1$
when $Q_0=-1$. This is integral, so the same condition holds at the next site.
All outputs are units, including in the signed case where the two residues are
2 and 1. From $x\ge5$ the image is at least $4x/3$. There are infinitely many
edits since otherwise the 2-adic valuation of $x+1$ would decrease by one
forever. The errors at edits are $2Q_0$ even under agreement modulo positive
$Q_0$. For positive $Q_0$ the choices $T(x)+kQ_0$, $0\le k<m_0$, have the same
next $s$ parities. By (2) their endpoints after those steps vary with odd
slope $3^{J_s}w$ in $k$, giving exactly one endpoint congruent to $-1$ modulo
$m_0$. The code tests 216 links and 37 initial chain segments. The growth
inequality proves infinite escape for these edited rays.

## 2. Descent on units and separation of periods

Induct on positive starts prime to three. The case 1 is known and an even step
decreases. Every iterate of a unit stays a unit. The program checks a strict
drop for all odd $3\le x<2^{16}$ by single steps. For larger odd units below
$M$ we may omit any $x$ with an integral **unit** precursor $(2x-1)/3$ or
$(8x-5)/9$. Both are smaller positive odd starts. The latter maps successively
to $(4x-1)/3,2x,x$, with the first image odd. Their convergence by induction
implies convergence of $x$. The surviving residues modulo 27 are
$$
                    1,4,5,7,10,14,16,19,23,25 .
$$
The restriction to unit precursors is essential to this induction.

Through time 41 any prefix with $3^{J_t}<2^t$ forces a strict drop by that
time. Otherwise every step has source at least $2^{16}$ and multiplication
gives
$T^t x/x\le(3+2^{-16})^{J_t}/2^t<1$. The last strict inequality is checked at
every eligible $(t,J_t)$. Equality of the integer powers is impossible for
$t>0$. For the survivors the program computes the exact endpoint and tests
successive blocks of 14 more steps until a strict drop. All fuel limits cause
failure on exhaustion.

Here are the full indexing details for the sieve. Put $k=24$, $h=17$, $H=2^h$,
$U=\lceil M/2^k\rceil$. Generate each surviving prefix triple
$(a,b,v)=(3^{J_k(b)},b,T^k b)$ by (2), testing every prefix. With
$0\le b<2^k$, set
$$
 f=va^{-1}\bmod H,\qquad y=(v-af)/H,\qquad l=b-2^k f,\qquad
 x=l+2^k j,\quad f\le j<f+U.
$$
These are precisely the lifts with high coordinate $0\le j-f<U$. This includes
a possible excess above the required cutoff. We have $T^k x=Hy+aj$. With
$aj=Hq+z$, $0\le z<H$, tabulate $r=3^{J_h(z)}$, $s=T^h z$ and the flag
$a3^{J_i(z)}>2^{k+i}$ for all $1\le i\le h$. Then $T^{41}x=s+r(q+y)$ by (2).
For each $a$ generate the rows for $0\le j<H+U$ with this flag, storing them
for each $l\bmod27$ passing the class test for $x$. The buckets are sorted by
$j$, so two lower-bound searches select exactly the half-open range above. The
final block table again uses (2). There are 286581 prefix triples and
901450212 selected rows, of which 901450077 are at or above $2^{16}$. The
count includes 25450 padded starts at or above $M$ since $U=24912$ and
$U2^{24}>M$. This proves the induction, and $m>M$ since $M$ itself is
divisible by three.

For log bounds used throughout, for $0<z<1$ and odd $b\ge3$ use
$$
 0<\ln\frac{1+z}{1-z}-2\sum_{j=1,3,\ldots,b-2}\frac{z^j}{j}
       \le\frac{2z^b}{b(1-z^2)}.
$$
Integrate the finite geometric expansion of $2/(1-z^2)$. Use $b=81$ with
$z=1/3,1/2$ for $\ln 2,\ln 3$ respectively. In particular $\ln2>0.693147$,
$1.584<\theta<1.585$. By (1) and the verified comparisons,
$$
 \frac{176251}{111202}<\theta<\frac Sp
 <\frac{\ln3+1/(3M)}{\ln2}<\frac{125743}{79335}.
$$
The cross determinant of the two outer columns has absolute value one.
Inverting the two-column matrix expresses $(S,p)$ as a combination with
integer coefficients, both positive by the strict interior slope. The
coefficients in order of increasing slope are $125743p-79335S$ and
$111202S-176251p$. Adding the columns gives $p\ge190537$ and $S\ge301994$.

## 3. A potential from the incoming odd path

Let $Q=3^{12}=531441$, $W=10^7$, and work on any finite family of nontrivial
cycles. Put $Z=\sum_{x\ {\rm odd}}1/x$. Define $H_0$ on residues modulo 3 to
be the indicator of a unit. Recursively on residues modulo $3^{a+1}$ for
$1\le a\le11$, set $H_a=0$ at nonunits and otherwise
$$
 H_a(y)=1+\max_{\substack{1\le g\le12\\2^g y\equiv1\bmod3}}
          3\cdot 2^{-g}\,H_{a-1}((2^g y-1)/3).              \tag{3}
$$
The argument after division is well-defined modulo $3^a$. All these functions
increase weakly with depth at a fixed label by induction. They describe the
maximal sum of approximate reciprocal ratios for a path going backwards from
$y$, counting $y$ itself.

For $a\le10$ the value is bounded by $\sum_{j=0}^{10}(3/2)^j<200$. In every
maximization the first two eligible exponents are $1,3$ or $2,4$. Their
numerators $2^g y-1$ cannot both be divisible by nine since the powers differ
by a factor four. At least one contributes at least $3/16$. Every omitted
$g\ge13$ contributes at most $3\cdot200/2^{13}<3/16$. Thus all true unit
predecessors are covered, with no upper restriction on their gaps.

To make the path interpretation precise, a path with $a$ backward steps of
lengths $g_1,\ldots,g_a$ through units has weight
$1+\sum_{i=1}^a3^i2^{-g_1-\cdots-g_i}$. Equation (3) maximizes this quantity
by splitting off the first step. The successive congruences use one fewer
ternary digit each time, so truncation of any maximizing path is admissible in
the shorter recursion.

At units take the integer score
$$
             A(y)=1+\left\lceil W(H_{11}(y)-H_{10}(y))\right\rceil
$$
and use zero elsewhere. The calculation scales $H_a$ by $2^{12a}$ at each
depth. The resulting $A$ has 39 values including zero, with
$$
          \max A=864975587<87W,\qquad \sum_{y\bmod Q} A(y)=644704528736.
$$
For an actual odd edge $x\to y$ of duration $g$,
$$
 1+\frac{y}{x}H_{10}(x)-H_{10}(y)
 \le H_{11}(y)-H_{10}(y)+\frac{200}{2M}
 \le A(y)/W .
$$
Indeed $y/x=(3+1/x)2^{-g}$ and $200W<2M$. Divide by $y$ and sum. The two
potential terms cancel because the odd predecessor is a permutation on each
cycle. Hence
$$
                          WZ\le\sum_{y\ {\rm odd}} A(y)/y.     \tag{4}
$$
This is why a *difference* of two finite-depth maxima appears. Merely counting
all inverse paths would leave multiple charges for the same terminal label.

### 3.1. Three forward clocks

Use integer dates $i$ on periodically continued cycles and write $x_i$ for the
label. Set
$$
 n_i=\lfloor\lg(x_i/(3Q))\rfloor\ge18,\qquad
 b_d Q2^{n_i}\le x_i<(b_d+D_d)Q2^{n_i},\qquad
 (b_0,D_0)=(3,1),\quad(b_1,D_1)=(4,2).
$$
On even steps $n$ decreases by one. On odd steps it increases by $d$, since
$(3x+1)/2$ crosses $6Q2^n$ exactly for integers $x\ge4Q2^n$ in the octave. For
any function $f$ on the integer heights with increments zero or one the clock
$i+f(n_i)$ is nondecreasing and advances by $S$ each lap. The half-open
intervals from each reading to the next therefore partition the dates modulo
$S$. In particular the intervals starting at odd labels use each date at most
once.

Take the three functions and weights
$$
 f_0(n)=n-7,\qquad f_1(n)=n,\qquad f_2(n)=\max(n,\min(n+5,115)),
 \qquad (w_0,w_1,w_2)=(245000,480000,1530000).
$$
At an odd label there are $1+d$ dates in each interval except for the third
clock at $110\le n\le114$, which gives just the one date $i+115$. Put
$r_t=x_i/x_{i+t}$. Let $F_i$ be the positive part of $A(x_i)$ minus the sum,
over these odd-site intervals, of $w_j r_t$ at their offsets $t$. Telescoping
the reciprocals around the cycles gives
$$
 \sum_{\rm all} 1/x_i\le(2-2/(3+1/M))Z\le (400001/300000) Z .
$$
Indeed even steps double the weight, while an odd step retains at least
$2/(3+1/M)$ of it. It follows from (4) and the interval bounds that
$$
 q_0 Z\le\sum_{\rm odd} F_i/x_i,\qquad
 q_0=W-\left\lceil \frac{400001}{300000}\sum_j w_j\right\rceil=6993325 .
$$
Using (1), we obtain
$$
          \sum_C\eta_C\le \frac{10^6}{2079441 q_0}
                                   \sum_{\rm odd} F_i/x_i.     \tag{5}
$$
All these subtractions are made over entire laps.

For $0\le t\le501$ put $R_0=10^6$. Multiplication along a segment and
$(1+1/(3M))^{501}<(R_0+1)/R_0$ give
$$
         \frac{R_0\,2^t}{(R_0+1)3^{J_t}}\le r_t\le x_i/M .
$$
A necessary condition at such a prefix is
$$
          3R_0\,2^t\le(R_0+1)(b_d+D_d)3^{J_t}2^{n-18}.          \tag{6}
$$
For $1+d$ dates at offsets $t,\ldots,t+d$, with $j=J_{t+d}$ and
$u=J_{t+d}-J_t$, a lower debit is
$$
       L(t,j,d,u,w)=
       \left\lfloor\frac{wR_0\,2^t(3^u+2d)}{(R_0+1)3^j}\right\rfloor .  \tag{7}
$$
Use $d=u=0$ for a single date.

## 4. Evaluating the positive remainder

### 4.1. Cyclic translation and five additional bits

Fix $18\le n\le109$, $d=0,1$, $b=b_d$, $D=D_d$, $N=n+d$, $R=32$. A length-$N$
parity word gives one residue $r$ by (2). In the indicated subinterval of the
octave its representatives are exactly
$$
             x=bQ2^n+r+2^N j,\qquad 0\le j<Q                    \tag{8}
$$
since $D=2^d$ and $b$ is divisible by $D$. The scores at these indices are
those of $2^N t\bmod Q$ in cyclic order translated by the common quantity
$-2^{-N}r\bmod Q$ on the index. For each positive score $a$ keep the sorted
list of its points $t\in[0,Q)$ before translation. In addition $T^N x$ is
affine in $j$ with odd slope. As $j\bmod R$ varies the next five parity bits
run through all words in some order.

We have the reciprocal bound
$$
 \frac1x\le\frac{(b+D)Q-Dj}{b(b+D)Q^2 2^n}.
$$
Drop $r$ and use the secant line for $1/(b+Dv)$ on $0\le v\le1$, valid by its
positive second derivative. For each score list translated into $[0,Q)$ form
an $R$-bin histogram by index modulo $R$ with weights $(b+D)Q-Dj$. For
histogram $h$ put $T=\sum h_i$, $E=R\sum h_i^2-T^2$. We need upper bounds on
the reward against every nonnegative vector $f$ of $R$ continuation rewards,
in arbitrary order.

It suffices to consider translations placing a listed point at zero. From any
placement subtract the smallest occupied index from all its points. This
causes no wrap, permutes the bins, and increases the weight of each point
weakly. Permute the rewards too. The comparison is made **before** any
centering. Over these cuts record $T_*$, the maximum of $T$, and $E_*$, the
maximum of $E$. With $U=\sum f_i$, $V_f=R\sum f_i^2-U^2$, Cauchy-Schwarz on
the centered vectors gives
$$
 R\sum h_i f_i\le\min\left(R T_*\max f_i,\
             T_*U+\lceil\sqrt{E_*}\rceil\lceil\sqrt{V_f}\rceil\right).   \tag{9}
$$

To evaluate these maxima, keep the list on the line. At cut $t$ all earlier
points have been moved up by $Q$. For these unwrapped coordinates $v$ keep bin
counts $c_i$ and weight sums $p_i$ with weights $(b+D)Q-Dv$. Up to permuting
bins the histogram at this cut is $p_i+Dt c_i$. The running sums of
$p_i,c_i^2,p_i^2,p_i c_i$ give $T,E$ by expansion. On moving a point of weight
$a'$ out of a bin the decrement of $pc$ is $p_{\rm new}+a'(c_{\rm new}+1)$,
and the increment on insertion is $p_{\rm old}+a'(c_{\rm old}+1)$ using its
new weight. Squared sums use the corresponding square differences. The weight
drops by $DQ$ on moving up by $Q$. Every point induces one cut. For instance,
at $n=18$ and $a=108121950$ the pairs $(T_*,\lceil\sqrt{E_*}\rceil)$ for
$d=0,1$ are $(778888351,210770902)$ and $(1118919232,316235720)$.

### 4.2. Word counts

Begin with the odd first bit, one word, count one, zero debit. Branch into
both next bits at each length through $N$, retaining (6). At lengths $N-7$ and
$N$ add the debits (7) for clocks zero and one, using $u$ equal to $d$ times
the bit just read. Combine states with identical count and debit by adding
multiplicities. A debit above $87W$ cannot leave a positive reward. For a
final state with count $j$ and debit $v$, the continuation rewards at score
$a$ are
$$
 [a-v-L(n+5,j+i,d,u,w_2)]_+
         \quad\text{with multiplicity}\quad {5-d\choose i-u}
          \quad(0\le u\le d,\quad 0\le i-u\le5-d).
$$
Here $i$ is the number of ones among the five bits. There are $R$ continuation
words. Each length-$N$ word has its own translation and permutation, both
covered by (9). Sum the right side of (9) over scores and states with state
multiplicities. Divide by $Rb(b+D)Q^2 2^n$ for an upper bound on the sum of
$F_i/x_i$ for this subinterval. Dropping periodicity from the candidate list
only enlarges the bound. The distinctness of sites across primitive cycles is
used here.

### 4.3. Remaining lengths and infinite tail

For $110\le n\le500$, keep the word of length $N=n+d$ and use price
$1/(bQ2^n)$. Each word still sees the full multiset of scores. The first
$t=N-7$ bits with count $j$, first bit one and last bit times $d$ equal to $u$
have multiplicity $\binom{t-1-d}{j-1-u}$, taking impossible coefficients as
zero. The seven further bits have $i+v$ ones with last bit times $d$ equal to
$v$, of multiplicity $\binom{7-d}i$. Put $a'=j+i+v$. Take debits
$$
  L(n-7,j,d,u,w_0),\qquad L(n,a',d,v,w_1)
$$
and $L(n,a',d,v,w_2)$ if $n\ge115$. Otherwise take $L(115,a'+115-N,0,0,w_2)$,
allowing every missing bit to be a one. Sum the positive score remainders with
both multiplicities and the score frequencies.

For $n\ge501$ a positive reward requires $r_n<87W/w_1<45^2$. As
$r_n\ge2^n/(3+1/M)^{J_n}$, the indicator is bounded by
$45((3+1/M)^{J_n}/2^n)^{1/2}$. By the binomial theorem the sum of this
majorant over all length-$n$ words is at most $45\cdot2^n\rho_0^n$, with
$$
      \rho_0=966/1000>(1+\sqrt{3+1/M})/(2\sqrt2).
$$
The verifier checks $\sqrt{3+1/M}<1.732052$ and $\sqrt2>1.414213$. A full
octave contains three representatives of each residue modulo $Q$ for each such
word. Indeed its length is $3Q2^n$ and $2^n$ is invertible modulo $Q$. Each
label is at least $3Q2^n$. Thus the sum of $F_i/x_i$ in this tail is bounded
by
$$
                 \frac{45\sum A}{Q}\frac{\rho_0^{501}}{1-\rho_0}.
$$
Using the actual mass of the incoming scores here avoids charging the largest
score everywhere.

The code rounds each subinterval bound on the reciprocal sum up in units of
$10^{-18}$, and does the same once for the tail. For each of the following
groups divide those integer totals by $2079441q_0$ and round up, implementing
(5) in units of $10^{-12}$.

| $n$ | Upper units |
|---|---:|
| 18 through 37 | 78231442594 |
| 38 through 109 | 64756022787 |
| 110 through 500 | 5690374391 |
| 501 onwards | 3285106 |
| Total | **148681124878** |

All bounds hold simultaneously for every finite family. Strictness survives
taking the supremum since the constant 45 in the unrounded tail can uniformly
be reduced to $\sqrt{87W/w_1}$ and the tail majorant is positive. This proves
the ordinary excess bound and the ceiling identity by (1) and the bound below
one.

## Supplement. An explicit power sum from the same certificate

The same finite calculation controls a fractional power of the excess. More
precisely,
$$
                          \sum_C\eta_C^{49/50}<0.94.            \tag{10}
$$
We give the additional arithmetic explicitly here. It uses the four totals
from Section 4 without another descent computation.

Set $s=49/50$, $\delta=1/50$, $h(x)=H_{10}(x)$, $a(x)=A(x)/W$,
$\lambda_i=w_i/W$ and $Z_s=\sum_{\rm odd}x^{-s}$. At the incoming odd edge
write $r=y/x$. Section 3 gives $1+r h(x)\le h(y)+a(y)$, with $h(y)\ge1$ and
$1+r h(x)<260$. For the latter use $h(x)\le 2((3/2)^{11}-1)$ and
$r\le(3+1/M)/2$. Integrating the decreasing derivative of the power function
gives
$$
 s\,260^{-\delta}+(r h(x))^s
       \le (1+r h(x))^s
       \le (h(y)+a(y))^s
       \le h(y)^s+s a(y).
$$
Divide by $y^s$ and sum, cancelling the powered potential terms. Thus
$\sum a(y)y^{-s}\ge260^{-\delta}Z_s$.

The all-site sum of $x^{-s}$ is at most $K_s Z_s$, by telescoping as in
Section 3, where
$$
 K_s=1+\frac{1-(2/(3+1/M))^s}{2^s-1}<1.338.
$$
For clarity, $2^s>1.972$ and $(2/(3+1/M))^s>0.672$, by raising to the power 50
and using $M>2^{38}$. For an individual forward debit,
$\min(87,\lambda r_t)\le\lambda(87/\lambda)^\delta r_t^s$ by splitting at
$\lambda r_t=87$. Capping each debit at 87 leaves $F_i/W$ unchanged as a
positive remainder. The same clock partitions therefore give
$$
 \sum_{\rm odd} (F_i/W)x_i^{-s}
  \ge \left(260^{-\delta}-K_s\sum_{j=0}^2 \lambda_j(87/\lambda_j)^\delta\right)Z_s
  >0.548 Z_s
$$
for a nonempty family. Indeed $260\cdot894^{50}<1000^{50}$ and
$87W\cdot1000^{50}<w_j b_j^{50}$ for $b_j=1178,1162,1136$ respectively.
Substitution gives the lower bound $0.54820059$.

Let $B_n$ be the actual contribution of octave $n$ to the right side of (5).
For nonnegative $u_i$, $(\sum u_i)^s\le\sum u_i^s$ by dividing through by the
left side when positive. Apply this to the terms in (1) to get
$$
 \sum_C\eta_C^s \le \frac{0.7}{0.548}\sum_{n\ge18} B_n\,2^{(n+23)/50}.    \tag{11}
$$
In fact $q_0/W<0.7$ and $(2079441/10^6)x_i<2^{n+23}$, so the conversion
follows directly from $(3\ln 2)^{-s}\le(2079441/10^6)^{-s}$.

We need a better tail estimate for this weighted sum. The average of $a^{3/2}$
over residues modulo $Q$ is below $0.236$. To prove this, the average of $a$
is below $0.122$ by the score sum. For a unit choose a maximizing path in (3)
of eleven gaps with total duration $g$. It can be taken entirely in units
since a unit choice is always positive. Its truncation after ten gaps has
weight at most $H_{10}$. Thus
$$
                   a\le u_g=3^{11}2^{-g}+2/W .
$$
For a fixed list of gaps there are at most two possible final residues modulo
$3^{12}$, since iterating the affine equations expresses $2^g y$ as $3^{11}$
times an initial unit plus a fixed integer. The initial unit modulo three
suffices. There are at most $\binom{g-1}{10}$ lists, by dropping the gap cap
and choosing the ten cuts. For $g\ge18$, $u_g<1$. The table gives upper bounds
for $\sqrt{u_g}$ in hundredths and for the excess contribution to the mean in
ten-thousandths. The entries can be checked using just
$$
 k^2>10^4 u_g,\qquad
       200\binom{g-1}{10}u_g(k-100)\le Q b .
$$

| $g$ | 11 | 12 | 13 | 14 | 15 | 16 | 17 |
|---|---:|---:|---:|---:|---:|---:|---:|
| $k$ | 931 | 658 | 466 | 329 | 233 | 165 | 117 |
| $b$ | 28 | 100 | 197 | 267 | 271 | 199 | 70 |

Indeed bound $a(\sqrt a-1)_+$ by $u_g(k/100-1)$ in each group. Adding these
upper units to $0.122$ gives $0.2352$.

For $n\ge115$ the last two clocks both include date $i+n$. Therefore
$$
           F_i/W\le [a(x_i)-0.201r_n]_+
                  \le 0.86\,a(x_i)^{3/2}r_n^{-1/2}.
$$
For the second inequality maximize $(1-v)\sqrt v$ over $[0,1]$, getting
$2/(3\sqrt3)$, and use $0.86^2\cdot27\cdot0.201>4$. As in the geometric tail
of Section 4, sum over length-$n$ words, now requiring the first bit one. The
fraction of the binomial weight retained is
$\sqrt{3+1/M}/(1+\sqrt{3+1/M})<0.635$. Each word still has three
representatives per residue. Consequently
$$
 B_n\le\frac{0.86\cdot0.236\cdot0.635}{2.079441(q_0/W)}
                   \rho_0^n<0.089\,\rho_0^n .
$$

The group sums for $18\le n\le37$, $38\le n\le109$ and $n\ge110$ are less than
$0.078232,0.064757,0.005694$ by Section 4. For the third group charge the
weight at 177 on the entire group, then add only the increments above 177.
With $f=1.014>2^{1/50}$, the additional cost divided by the weight at 177 is
bounded by
$$
 0.089\sum_{n>177}\rho_0^n(f^{n-177}-1)
 =\frac{0.089\,\rho_0^{178}(f-1)}{(1-\rho_0)(1-\rho_0 f)}
 <0.003791 .
$$
The last comparison uses $\rho_0=966/1000$ directly. The weights at 37, 109
and 177 are bounded by $2.298,6.234,16$ respectively by taking 50th powers.
Thus (11) is bounded above by
$$
 \frac{700}{548}\big(0.078232\cdot2.298+0.064757\cdot6.234
               +16(0.005694+0.003791)\big)
       =\frac{2573312959}{2740000000}<0.94 .
$$
This uniform margin proves (10) on taking the supremum. The same calculation
bounds $\sum_{x\in\mathcal P,\ x\ {\rm odd}} c(x)^{49/50}$. It uses the native
incoming inequalities and complete lap partitions of Section 3.1. In particular
neither the altered traps nor the open chains meet those hypotheses.
