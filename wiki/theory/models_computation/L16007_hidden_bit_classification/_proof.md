---
name: theory/models_computation/L16007_hidden_bit_classification/_proof
desc: |
  Bound the number of shell increases by finite potentials.
  Lift rational walks using simultaneous doubling, then use
  parity prediction for a bit counted from the right.
tags: []
sources: []
created: 2026-12-27T06:32:50Z
updated: 2026-12-27T06:52:18Z
---

# theory/models_computation/L16007_hidden_bit_classification/_proof

***

Use the [claim](_index.md) conventions. The proof is elementary
with finite certificates in the [evidence](evidence/_index.md).
All logarithms are binary except $\ln$. We keep the endpoints
of each arrow even when other arrows have the same pair of cells.

## 1. What a return measures

A shortcut from a positive integer $x$ has parity $\epsilon$,
endpoint $y=(3^\epsilon x+\epsilon)/2$, duration one, and
slope $J=3^\epsilon/2$. On a closed walk of cells, choose
the next departure in the cell of $y$, including at the final
join. A switch changes its physical label. A locked walk makes
no switches, so it is an actual periodic trajectory.
A walk splits at repeated cells into simple circuits with the
same total length and sum of log slopes. Their length-weighted
mean is the original mean. Thus taking the supremum over simple
circuits gives the same answer. At minimum departure $X$, the
mean log height ratio differs from the mean log slope by between
zero and $\log(1+1/(3X))$. Only the high limits are identified
by this estimate. We use slopes for finite sign assertions.

In shell $h$ the scale $m=r2^b$ gives the bit in question as
the parity of $\lfloor x/m\rfloor$. Changing that bit adds
$(-1)^{\lfloor x/m\rfloor}m$, preserving $x\bmod r$ and
the shell because $b<h$. In particular the normalized coordinate
$z=x/m$ lies in $[N,2N)$ with $N=2^{k-1}$. For fixed $k$,
a halving lowers the shell by one and leaves $z$ unchanged
before any switch. An odd shortcut can raise the shell by
$w=0$ or $1$ only. A return above the cutoff therefore contains
an odd step and has as many halvings as shell increases.

## 2. Sharp upper bounds and integer witnesses

Use the counts and thresholds in part (a) of the claim.

### 2.1 Upper certificates

Set $B_0=2^t$, $n=NB_0$. The normalized coordinate is $z=x/m$. Index a
retained box by the integer
$$
 I(v)= B_0\left\lfloor\frac{v-n}{2B_0}\right\rfloor+(v\bmod B_0),
 \qquad v=\lfloor B_0z\rfloor .
$$
This identifies exactly the two boxes obtained by changing the missing
digit. Even steps decrease $b$ by one and preserve the coordinate. For
an odd step let $w$ be the increase of $b$, either 0 or 1. From box $v$
put arrows to $I(y)$ of cost $w$ for all integers
$$
 n\le y<2n,\qquad
 \left\lfloor\frac{3v}{2^{1+w}}\right\rfloor\le y\le
 \left\lfloor\frac{3v+2}{2^{1+w}}\right\rfloor .
$$
Use both boxes of each index. This includes the actual arrow even though
we used the homogeneous map to form the bounds. The source interval in
integers has length $L=m/B_0\ge1$ and last possible source $(v+1)L-1$.
Thus $3x+1<3(v+1)L$, and the lower bound follows from $3x+1\ge3vL$. No
estimate at a discontinuity is needed.

For a row with certified counts $(p,q)$ set $h_0=0$ on the boxes and
iterate simultaneously
$$
 h_{i+1}(u)=\min\left(h_i(u),\min_{u\to v}\{h_i(v)+pw-q\}\right).
$$
At a fixed point $h(u)-h(v)\le pw-q$. In the order $k=3,\ldots,12$ the
vertex counts and numbers of changing rounds are
$$
 (2,4,32,16,2048,64,128,256,2048,1024),\quad
 (1,1,8,6,32,18,11,11,165,64).
$$
These small finite inequalities are certificates. To reproduce them,
loop through $n\le v<2n$ with bit $B_0$ clear, insert the indicated
targets from $v,v+B_0$ for $w=0,1$, iterate the given number of rounds,
then check each inequality. Use the unreduced counts of the witness,
which only scale the potentials. On any return with $p'$ odd and $q'$
even steps, $\sum w=q'$ by shell balance. Summation gives $pq'\ge qp'$,
proving the upper bounds.

For example at $k=5,t=0$ the boxes beginning at 18 and 26 admit a
two-odd-step cycle with just one wrap. This graph alone cannot rule out
odd fraction $2/3$. The two extra retained fractional bits in the
certificate eliminate it.

### 2.2 Lifting a homogeneous walk to integers

Write $D=3^p-2^{p+q}>0$. Here O means odd and E means even, referring to
departure parities. The following table gives a normalized starting
point $A/D$. In the last column we list all possible values of
$g=\gcd(Ar,D)$ covered by that certificate. Products indexed by subsets
include the empty product. Write $\mathcal P(S)$ for the set of all
products of distinct members of $S$.

| $k$ | $p,q$ | $A$ | $g$ |
|---:|---:|---:|---|
| 3 | 6,3 | 896 | $7,217$ |
| 4 | 58,29 | 36559146417367582805245498184 | $1,D$ |
| 5 | 9,5 | 52816 | 1 |
| 5 | 18,10 | 2142556614 | 3299 |
| 6 | 7,4 | 4502 | $1,139$ |
| 7 | 33,19 | 71485114288323882 | $\mathcal P(\{47,8627\})$ |
| 8 | 57,33 | 43174925102641814982792027850 | $\mathcal P(\{193,349\})$ |
| 9 | 12,7 | 1835696 | $1,23,311$ |
| 9 | 24,14 | 1963502384512 | 7153 |
| 10 | 36,21 | 3145438306594147262 | $23\mathcal P(\{7,311\})$ |
| 11 | 166,97 | 1178360620024524484827885892909727282993697787954661204592290731413829365683804792 | 7 |
| 12 | 65,38 | 343054635256272411952301264958890 | $5,2045$ |

**Short check of the geometry.** Start $a=A$. Repeat exactly $p$ times.

1. Require $ND<a<2ND$, $D\nmid a$ and $a$ even. Set $w=1_{3a\ge4ND}$.
2. Require $y=3a/2^{1+w}$ integral, $ND<y<2ND$ and $D\nmid y$.
3. For even $y$ set $\delta=0$. Otherwise set
   $\delta=(-1)^{\lfloor y/D\rfloor}$. Replace $a$ by $y+\delta D$.

The endpoint is $A$, the sum of $w$ is $q$, and the switch counts down
the table are
$$
 2,30,4,8,6,22,46,8,11,28,103,50.
$$
Each nonzero $\delta$ changes just the missing bit of the normalized
significand. Since $D$ is odd, exactly one of the two prospective
numerators is even, which is required to perform the next homogeneous
odd operation. The $k=4$ row has $A=8D+6\cdot8^{28}$.

Insert the $q$ even operations in any positions, taking the first odd
transition to be the one from $A/D$ and preserving their order. Set
$s=p+q$. At each odd operation use the prescribed change $\delta$ in
units of the arrival scale, and use no changes after even operations.
The ideal physical orbit starts at $mA/D$ with $m=r2^j$, uses slopes
$3/2,1/2$ and omits the odd additive half. Even operations leave the
normalized coordinate unchanged, and the scale returns to $m$ by the
wrap count. All ideal departures and arrivals are at least $1/D$ away
from integer walls in normalized units.

Let $I$ contain the zero-based dates of odd departures, and let
$p_i$ count such dates strictly before $i$. The native affine constant is
$$
 C=\sum_{i\in I}2^i3^{p-1-p_i}.
$$
The actual cyclic starting point must be
$$
 x_0=(mA-C)/D. \tag{1}
$$
Indeed the same prescribed physical switches give the same additive
terms in both recurrences, and the actual lap adds just $C/2^s$ to the
ideal affine map. Both maps have slope $3^p/2^s$, so the displacement
$e$ of the fixed point satisfies $(2^s-3^p)e=C$. Thus the necessary and
sufficient divisibility for an integral start is
$$
                     Ar2^j\equiv C\pmod D . \tag{2}
$$
A solution repeats at arbitrarily large $j$ since $D$ is odd. For large
$j$ the smallest scale is at least $r2^{j-q}$. The initial absolute
deviation is $C/D$ and subsequent deviations are bounded by
$(3/2)^s(C/D+1)$ by iterating $E\mapsto(3E+1)/2$. Choose the smallest
scale greater than $D\,2^s(C+1)$ and also large enough for the given
cutoff. All walls, wrap choices and changes are then correct, including
the two sides of each switch.

For integrality, first run the prescribed affine recurrences formally.
The last value equals the integral first one. Working backward, each
previous value has odd denominator since inverting a step divides only
by 1 or 3 after undoing an integral switch. Working forward from the
start every denominator is a power of two. Thus all values are integral
and the equations force their stated parities. This proves the lift,
including preservation of $v=x\bmod r$ at every switch.

### 2.3 Finite proof of the congruences

We give the full enumeration rules so no search history is needed.
Substituting $x+1$ for $x$ makes the odd rule homogeneous and adds a
half on even operations. Thus for even dates $e_0<\cdots<e_{q-1}$,
$$
 C=D+U,\qquad U=\sum_{i=0}^{q-1}2^{e_i}3^{p-e_i+i}. \tag{3}
$$
For fixed $g$ we require the candidate residues $C$ with $\gcd(C,D)=g$
to cover every orbit of simultaneous multiplication by 2 on these
residues. This proves (2) for every $r$ in the row. All $D$ in the table
are squarefree. Their prime lists, in the order used, are as follows.

| $p,q$ | Factors |
|---|---|
| 6,3 | 7, 31 |
| 58,29 | 4555386192335572300559213161 |
| 9,5 | 3299 |
| 18,10 | 3299, 36067 |
| 7,4 | 139 |
| 33,19 | 47, 8627, 2603061983 |
| 57,33 | 193, 349, 458651, 10749976990892077 |
| 12,7 | 23, 311 |
| 24,14 | 23, 311, 131, 8059 |
| 36,21 | 7, 23, 311, 119419368919 |
| 166,97 | 7, 525177884770506529, 300688231603755932434274811358471331371166108225793851196607 |
| 65,38 | 5, 409, 15217, 276191, 4871903, 3817447343 |

**Candidates.** For $p\le12$ enumerate all choices of the $q$ even
dates. For $p=58$ use 29 triples with constants $5,7,10$ corresponding
to OOE, OEO, EOO. Use 26 fives followed by one of
$(5,5,5),(5,5,7),(5,5,10),(7,5,10),(7,10,7)$. Evaluate
$C=\sum_{i=0}^{28}9^{28-i}8^i c_i$.

For $p=18,24,33$ use two successive blocks of length $l$, each with
exactly $e$ even dates, with $(l,e)=(14,5),(19,7),(21,6)$ respectively.
Append all unused even dates then all unused odd dates. Enumerate the
two subsets independently. The second block contributes its first-block
formula times $2^l/3^{l-e}$, an exact rescaling since every first-block
term contains at least $l-e$ threes. For the remaining rows take
$M=\min(30,p,q)$ pairs, each independently OE or EO, followed by unused
odd dates and then unused even dates. Starting with all OE, reversing
pair $i$ adds $2^{2i}3^{p-i-1}$ to $U$.

For these two families split the sum into two independent lists,
including fixed terms just once. In the pair case use
$\lfloor M/2\rfloor$ pairs in the first list and the rest in the second. In
particular $k=10$ uses 10 and 11 pairs. Bucket the first list by residue
modulo $g$ and for each second entry inspect the complementary bucket.
This skips only candidates with $g\nmid U$. Stop when all orbit labels
occur.

**Orbit labels and proof of the count.** Delete primes dividing $g$, for
which both sides of (2) vanish. At each remaining prime $l_i$ let $n_i$
be the order of 2 and $a_i$ a generator of the nonzero residues. An
empty list gives just one orbit. Otherwise the number to cover is
$$
                      \frac{\prod_i(l_i-1)}{\operatorname{lcm}_i n_i}.
$$
Indeed the orbit length is exactly the common period in the denominator,
and the coordinates are independent by the Chinese remainder theorem.
For completeness, congruences modulo $m,n$ combine precisely when their
residues agree modulo $\gcd(m,n)$, by solving one linear congruence
using Bézout's identity. Iterating gives the pairwise criterion, since
the gcd with an lcm is the lcm of the individual gcds.

Number the surviving primes from 0. For $i>0$ put $d_i=\gcd(n_i,n_0)$
and $d_0=\operatorname{lcm}_{i>0} d_i$, with empty lcm one. Directly
check $\gcd(n_i,n_j)\mid n_0$ for every distinct pair. For a candidate
$z$ prime to the surviving primes tabulate
$$
 z^{n_i/d_i}=(a_i^{u_i}2^{v_i})^{n_i/d_i}\pmod{l_i},
 \quad 0\le u_i<(l_i-1)/n_i,\quad 0\le v_i<d_i .
$$
This representation is unique. In a cyclic group the subgroup of order
$n_i$ consists of the powers of $a_i^{(l_i-1)/n_i}$, hence equals the
powers of 2. The exponentiation has kernel the subgroup generated by
$2^{d_i}$. Thus $u_i$ labels a local coset and $v_i$ records the
exponent modulo $d_i$ within it. A complete simultaneous label is
$$
 \left(u_0,\ \big(u_i,(v_i-v_0)\bmod d_i\big)_{i>0}\right).
$$
Equality is necessary under multiplication by a common power of 2.
Conversely the required local exponent differences agree with the zeroth
one modulo $d_i$, hence pairwise modulo every $\gcd(n_i,n_j)$ by the
checked divisibility. The congruences combine.

The resulting label counts, in increasing subset mask order on each
listed set of optional factors, are
$$
\begin{array}{c|lc|l}
p&\text{counts}&p&\text{counts}\\\hline
6&6,1&58&4,1\\
9&1&18&3\\
7&1,1&33&4,2,4,2\\
57&20160,840,1680,70&12&4,2,2\\
24&6&36&24,4,12,2\\
166&2376&65&65280,160 .
\end{array}
$$
Each is the full orbit count. The prime computations can be reproduced
by factoring $l-1$ recursively, using trial division at small nodes. The
verifier supplies the distinct prime divisors at large nodes and checks
complete division. Find $a$ between 2 and 399 with $a^{l-1}=1\bmod l$
and $a^{(l-1)/f}\ne1\bmod l$ for each prime divisor $f$. This proves
order $l-1$, which forces primality by counting units. Strip prime
factors from $l-1$ as long as the resulting exponent still gives 1 for
base 2. This proves the orders used above. In row order the values of
$\gcd(A,D)$ are
$7,1,1,1,1,1,1,1,1,23,7,5$.
For $k=5$ use the second row if $3299\mid r$ and
$36067\nmid r$, and for $k=9$ use the second row if $7153\mid r$
and $\gcd(r,131\cdot8059)=1$. In the other admitted cases
use the first row for the given $k$. The two tables and the coverage
computation complete the proof for $3\le k\le12$.

### 2.4 The second digit

Take $p\ge5$, $q=1$, $D=3^p-2^{p+1}$, $A=2D+2^p$. Start at $2+u$,
$u=2^p/D$. In the first $p-1$ odd steps stay in the shell and subtract
one normalized unit each time. The excess over 2 is multiplied by $3/2$.
Its value $v$ just before the last odd step satisfies $3v/4=1/2+u$.
Since $0<u<1/4$, we have $2/3<v<1$ and every earlier excess is below
$2/3$. The final odd operation wraps to $2+u$ without switching. Every
comparison is strict. With $r=3^a$ and $p\ge a$ place the even operation
at date $p-a$. Equation (3) gives $C\equiv2^{p-a}3^a\bmod D$, whereas
$Ar\equiv2^p3^a$. Choose $j+a$ divisible by the order of 2 modulo $D$.
The lifting proof applies and $p/(p+1)\to1$.

An all-odd return would never wrap, since the scale cannot decrease.
Every departure must be below $8m/3$ and every arrival is at least $3m$.
Thus a downward switch is compulsory. The excess $x-2m$ then becomes
$3(x-2m)/2+1/2$, strictly increasing. This excludes attainment for every
$r$ and finishes part (a).

## 3. General left positions and the decay bound

### 3.1 Exact arithmetic formula

For each fixed $k,r,B$ the following countable formula uses only a
finite calculation per length. It also distinguishes bounded-period
persistence from returns whose lengths must grow. It is not a finite
stopping rule for an arbitrary $k$.

At length $s$ enumerate parity strings, assigning an increment $-1$ at
each even step and 0 or 1 at each odd step. Require a zero sum. Rotate
to a minimum and write $l_i$ for the nonnegative partial sums, with
$l_0=l_s=0$. Enumerate $\delta_i\in\{-1,0,1\}$ at **every** arrival,
including even ones. At each arrival additionally choose an integer box
$n_i\in[N,2N)$ and require $\delta_i=0$ or $\delta_i=(-1)^{n_i}$. Put
$$
 D=3^p-2^s,\quad
 K=-\sum_{i=0}^{s-1}\delta_i2^{l_{i+1}+i+1}3^{p-p_{i+1}},
 \qquad X_0=(mK-C)/D ,
$$
with $C$ from Section 2.2. Here $D\ne0$ by parity. Propagate affine
forms in the variable $m$ by
$$
 Y_i=(3^{\epsilon_i}X_i+\epsilon_i)/2,\quad
 X_{i+1}=Y_i+\delta_i m2^{l_{i+1}}.
$$
Intersect $m>0$ with the half-lines
$$
 n_i m2^{l_{i+1}}\le Y_i<(n_i+1)m2^{l_{i+1}}.
$$
Keep the record if that interval contains $m=r2^j$ for an integer
$j\ge B$ with $Kr2^j\equiv C\bmod |D|$. This is finite to decide. The
allowable exponents form an integer interval before the congruence, and
one period suffices for the latter (period 1 modulo 1). For prescribed
$p$ use only words of that odd count. Let $R_s(B)$ be the largest $p/s$
among surviving records over all odd counts or $-\infty$ if there are
none. Then
$$
 \lambda_{k,r}(B)=(\log 3)\sup_{s\ge1}R_s(B)-1,\qquad
 \lambda_{k,r}=\inf_{B\ge0}\lambda_{k,r}(B).
$$
Indeed composition gives $2^s X_s=3^p X_0+C-mK$, so the closing equation
gives exactly $X_0$ above. Correct parities and integrality follow by
the two denominator arguments in Section 2.2, and every box condition is
exact on both sides of the switch. Conversely a walk supplies this
record at its minimum shell. A fixed record persists arbitrarily high
exactly when its interval is unbounded above and its congruence is
solvable. There are finitely many records per length. Interchanging the
infimum and the supremum without further proof could discard all
growing-period returns.

### 3.2 Uniform bounds

Write $L_k=\log(1+1/N)$ and $\eta=\log(1+1/(3Nr2^B))$. Every closed walk
above $B$ satisfies
$$
 -\rho(L_k+\eta)\le\lambda(C)\le\rho L_k,\qquad
 \lambda(C)\le\frac{L_k}{\log 3-L_k}. \tag{4}
$$
In particular the positive part goes to zero at least as fast as
$2^{-k}$, even with the empty convention. If arbitrarily high circuits
exist for the positions considered, the limit means themselves tend to
zero. More sharply along such positions
$$
              \limsup_{k\to\infty} N|\lambda_{k,r}|
                    \le \frac{1}{2\ln 2\,\ln 3}. \tag{5}
$$
The bounds are uniform in odd $r$. No matching lower rate for the whole
sequence is asserted.

A return contains an odd step. From the arrival after an odd departure
until the next odd departure, all intervening halvings preserve the
normalized coordinate and all switches toggle the same two possible
significands. There is at
most one net change per such stretch. This is a statement about actual
coordinates and does not require constructing a new walk. Each net log
change has magnitude at most $L_k$. Telescoping the actual height
factors, adding the odd corrections and the net switches proves the
first bounds. Substitute $\rho=(1+\lambda(C))/\log3$ for the last one.

For (5) take any sequence of such walks with $k,B\to\infty$. At odd
departures let $\theta=\log(x/(Nm))\in[0,1)$, using the scale at that
departure. Modulo one successive phases differ by $\log3$ up to error
$L_k+\eta$. For each fixed nonzero integer $l$, the empirical average
$M_l$ of $\exp(2\pi i l\theta)$ satisfies
$$
 |1-\exp(2\pi i l\log3)|\,|M_l|\le 2\pi |l|(L_k+\eta)
$$
by cyclic summation. The left coefficient is nonzero by unique prime
factorization. The phases therefore converge in averages to uniform
measure. Convolve a continuous periodic function with
$n^{-1}|\sum_{j=0}^{n-1}\exp(2\pi i jt)|^2$. This nonnegative
trigonometric polynomial has integral one by expansion and integral
tending to zero outside any neighborhood of 0 by the geometric sum.
Uniform continuity gives uniform approximation, proving the claim from
the Fourier averages. For $2^{-\theta}$ on $[0,1)$ bound above and below
by continuous periodic functions differing only on arbitrarily short end
intervals, by linear interpolation to bounding endpoint values using
continuous cutoffs. Thus its average tends to $1/(2\ln2)$.

Ending at significand $N2^\theta$, the smaller of the two possible
coordinates is at least $N2^\theta-1$. Hence $N$ times the absolute log
change is at most $N/((N2^\theta-1)\ln2)$. Also $N\eta\to0$ and
$\rho\to1/\log 3$ by (4). Multiplying the average bound by $\rho$ gives
(5). For finite limiting suprema choose cutoffs tending to infinity with
supremum within $N^{-2}$ of the limit and walks within another $N^{-2}$
of that supremum. This justifies the passage to the stated limits.

## 4. Moving positions and fixed right indices

If $k(h)\to\infty$, let $L_*=\sup_{h\ge h_0}L_{k(h)}$. The net-switch
simplification may fail when the position moves. Counting one possible
switch per step still gives
$$
 -L_*-\log(1+1/(3r2^{h_0}))\le\lambda(C)\le L_* . \tag{6}
$$
Thus there are only two possibilities for the high limit, zero if
returns exist arbitrarily high and $-\infty$ otherwise. Every fixed
length bound eventually excludes returns since $3^p\ne2^s$. The next
result proves existence in a broad class.

### 4.1 Two adjacent shells

Suppose shells $h,h+1$ hide the same right index $b$. Set $A=r2^h$,
$m=r2^b$. If
$$
                       1000(b+1)m\le A, \tag{7}
$$
there is a closed walk contained in $[A,4A)$. Consequently the high
limit is exactly zero for every fixed right index and odd $r$, and for
$b(h)=\lfloor h/2\rfloor$ or $\lceil h/2\rceil$. More generally this
holds for any $k(h)\to\infty$ with infinitely many such pairs satisfying
(7).

Work temporarily with the fixed pair rule modulo $2m$ on all nonnegative
integers, with $T(0)=0$. The two representatives differ by $m$, so for
the first $b$ steps their native parities agree, and at date $b$ their
parities differ. Indeed after $i\le b$ steps their difference in
magnitude is $r2^{b-i}3^{p_i}$. This is the freedom to set a future
parity.

Here index the arrival before departure $i$ by $y_i$. Given that arrival
define $U_i=T^b(y_i)$. Choose the departure $x_i$ in the pair so that
$Z_i=T^b(x_i)$ is odd if $U_i<9A/4$, even otherwise. Set
$y_{i+1}=T(x_i)$. Then $U_{i+1}=T(Z_i)$. Whenever $y_i\ge A$ we have
$$
                  |Z_i/U_i-1|\le m/y_i\le 1/1000
$$
because both lifts have the same affine prefix with nonnegative intercept.
Write $I=[11A/10,7A/2]$. If $U_i\in I$ and $y_i\ge A$, the next $U$
stays in $I$. In the odd branch it lies between
$(3/2)(999/1000)(11/10)A$ and $(3/2)(1001/1000)(9/4)A+1/2$. In the even
branch it lies between $(999/1000)(9/8)A$ and $(1001/1000)(7/4)A$.

Initialize by starting a reference sequence at $2A$ and for $b$ steps
choosing O below $9A/4$, E otherwise. Multiply by the chosen slope and
round to the nearest integer with halves rounded up. These reference
values lie in $[9A/8,27A/8+1]$ by the two branches. Choose
$y_0\in[2A,2A+2^b)$ realizing the prescribed parities natively. Each
date $i$ can be set by adding $2^i$ if needed, using the prefix
difference calculation. The first $b$ native values and the endpoint
differ from the reference by small relative errors. Explicitly, with
$\alpha=m/A$, the initial ratio differs from 1 by at most $\alpha$. When
applying the same slope, rounding errors in the two recurrences are at
most $1/2$ each and the new reference value exceeds $A$. The absolute
deviation of the ratio from 1 is at most the old deviation plus $2/A$ as
long as the old deviation is below 1. Thus the deviation is at most
$(1+2b)\alpha\le 2/1000$. All these native values lie in $I$, including
$U_0$.

It remains to justify that actual arrivals stay inside the band.
Consider a segment of length $l\le b$ from $y_i$. All its departure
parities agree with the unmodified segment from $y_i$. In fact a switch
adds a multiple of $2^b$ and each step loses at most one power of two in
the difference. If earlier arrivals in the segment are at least $A$,
each switch changes its input by a ratio in $[1-\alpha,1+\alpha]$.
Applying the same positive affine map with nonnegative intercept moves
the ratio of two inputs towards 1. Induction therefore places
$y_{i+l}/T^l(y_i)$ in $[(1-\alpha)^l,(1+\alpha)^l]$, contained in
$[999/1000,1000/999]$ by Bernoulli's inequality and
$1+\alpha\le(1-\alpha)^{-1}$.

Apply this comparison from date 0 for dates below $b$, then over the
preceding $b$ dates using $U_{i-b}$ at date $i$. By induction the
arrivals lie between $(999/1000)(11/10)A$ and $(1000/999)(7/2)A$, and
the forecasts stay in $I$. For $b=0$ simply use $y_i=U_i$. The margin
exceeds $m$ at both ends, so both representatives stay in $[A,4A)$. An
infinite path there repeats a vertex. For the middle index use even $h$
for the floor and odd $h$ for the ceiling. In each case (7) eventually
holds. This gives the stated returns.

In particular for a fixed right index the absolute bound in (6) is
$O(2^{-h_0})$, while for either middle convention it is $O(2^{-h_0/2})$.
These are uniform upper estimates on the magnitude. They do not assert
the sign at a finite cutoff.

## 5. Opposite signs near the right end

Take $r=1$. At right index $b=0$, give the cell $\{2H,2H+1\}$
index $H$, using zero for the singleton at 1. The next index $H'$
is $\lfloor H/2\rfloor$ or $\lfloor(3H+2)/2\rfloor$ according
to the parity chosen. Both give $H'+1\ge J(H+1)$. Telescoping
on a lap gives $\prod J\le1$, strictly since $3^p\ne2^s$.
The two-shell construction and the moving-position estimate
give returns with means approaching zero in every high tail.

At $b=4$ write the departure as $32H+a$, $0\le a<32$.
The cell remembers $H$ and $a\bmod16$. Put $e=a\bmod2$ and
$z=T(a)$, extending $T$ by $T(0)=0$. The arrival is
$16\cdot3^eH+z$, so the next cell has coordinates
$$
 H'=\left\lfloor\frac{3^eH+\lfloor z/16\rfloor}{2}\right\rfloor,
 \qquad v'=z\bmod16 .
$$
Use the following three lists of successive choices of $a$.
In each list $v'$ agrees with the next choice modulo 16 and
the final $v'$ is 1, the common starting residue.
$$
\begin{array}{c|l|c}
 & a & \prod J\\ \hline
 D & 1,2 & 3/4\\
 U_6 & 1,18,9,14,7,11 & 81/64\\
 U_7 & 1,18,9,30,15,7,11 & 243/128
\end{array}
$$
For a list of length $s$ with $p$ odd entries the error
$E=2^sH_{\rm out}-3^pH_{\rm in}$ depends only on
$H_{\rm in}\bmod2^s$. Indeed increasing the input by $2^s$
increases the value after $i$ steps by $2^{s-i}3^{p_i}$,
where $p_i$ counts the odd entries among the first $i$. For $D$ both
carries vanish, so $E\le0$. For $U_6$ the positive errors occur
exactly at $11,32\bmod64$. For $U_7$ the errors at
$11,32,75,96\bmod128$ are $-113,-96,-177,-32$, respectively. These comparisons
follow by starting $H$ at each integer from 0 through 127,
applying the displayed update along each list, and comparing
$2^sH_{\rm out}$ with $3^pH_{\rm in}$.

Start at integer $H=L\ge512$. Use $D$ when $H\ge L$ and $U_6$
below $L$, replacing $U_6$ by $U_7$ at its two positive error
classes. Thus $E\le0$ throughout. Each step loses at most $1/2$
from $JH$, hence the loss across a list is at most
$(3/2)^7-1<17$. The boundary interval $[L/2,2L]$ is invariant.
Indeed $D$ gives at least $3L/4-17$ and at most $3L/2$.
Either upward list increases $H$ since $(17/64)L/2>17$,
and gives less than $2L$. Within a list, iteration of
$H'\ge(H-1)/2$ gives $H\ge L/256-1\ge L/512$.
Thus every lift is at least $L/16$, where the two choices
belong to the same shell.

Some boundary cell repeats. On the resulting lap telescoping
gives $\prod J\ge1$, necessarily strictly. Each list with
$E<0$ contributes a factor
$$
 (\prod_{\rm list}J)H_{\rm in}/H_{\rm out}
 \ge 1+1/(128\cdot2L).
$$
Consecutive lists with $E=0$ of total length $\ell$ require
$2^\ell\mid H_{\rm in}$ at their start. Group each strict list
cyclically with the exact lists that follow it. Each group has
length at most $7+\lfloor\log(2L)\rfloor$, proving
$$
 \lambda(C)\ge
 \frac{\log(1+1/(256L))}{7+\lfloor\log(2L)\rfloor}. \tag{8}
$$

## 6. Switching in arbitrary pairs

Let $C_i$ be the cell containing the arrival $y_i$ and next
departure $x_{i+1}$, with cyclic indexing. Put
$L_i=\log(\max C_i/\min C_i)$, $d_i=\log(y_i/x_{i+1})$,
and $a_i=\epsilon_i\log(1+1/(3x_i))$.
For native shortcuts, multiplying $y_i/x_i$ around the walk gives
$$
 s\lambda(C)=\sum_i d_i-\sum_i a_i,\qquad
 |d_i|\le L_i\,\mathbf1_{y_i\ne x_{i+1}} . \tag{9}
$$
If $\sum d_i\le0$ the mean is strictly negative, by the positive
correction at any odd departure or directly by $\lambda(C)=-1$
on an even-only walk. The same argument gives strict negativity
after charging $L_i$ at each switch.

With at most $B$ switches of width at most $L$,
$\lambda(C)\le BL/s$. For lengths $s\le S$ all means are
strictly negative if
$$
 BL\le\gamma_S=
 \min_{\substack{1\le p\le s\le S\\3^p>2^s}}\log(3^p/2^s).
$$
Indeed a positive walk would have $\gamma_S\le s\lambda(C)<BL$,
and equality to zero is impossible. For pair gaps at most
$\Delta$ and lifts at least $X$ take $L=\log(1+\Delta/X)$.

If only $u<v$ are merged, a positive simple quotient circuit
must meet that cell. Cut there. By (9) the physical path must
go from $u$ to $v$, without internal visits to the pair or
repeated vertices. Conversely such a path with $3^p>2^s$
suffices, and determinism leaves at most one. For any integer
$\Delta\ge1$, merging $2\Delta-1$ with its image $3\Delta-1$
attains the alphabet maximum $\log(3/2)$ in one step.
Merging $2\Delta$ with $3\Delta$ cannot attain it since the
smaller start must first halve.

### One switch at a prescribed left digit

A native path with $p=7$, $s=11$ closing at the fourth digit is
$$
927,1391,2087,3131,4697,7046,3523,5285,7928,3964,1982,991 .
$$
For high examples set $m=r2^j$ and $x=(2048m-C)/139$, now
using $C$ for the affine constant. Take odd dates $0$ through
$6$ with $C=2059$ if $139\nmid r$, and $0,1,2,3,5,6,7$
with $C=2363=17\cdot139$ otherwise. The order of 2 modulo
139 is 138 by testing exponents $138$ and $138/d$ for
$d=2,3,23$. Thus $x$ is integral for arbitrarily large $j$.
The word ends at $x+m$ and eventually $14m<x<15m$.

In general cut just after the unique switch of a positive walk.
By (9) the switch is downward, so $T^sx=x+m$. Write
$D=3^p-2^s>0$. Then $x/m=2^s/D-C/(mD)$. For a fixed parity
word and fixed odd $r$, arbitrarily high realizations at digit
$k$ are equivalent to
$$
 B=\left\lfloor\frac{2^s-1}{D}\right\rfloor
 \text{ even of bit length }k,\qquad
 2^sr2^j\equiv C\pmod D\ \text{for some }j\ge0 . \tag{10}
$$
Indeed $C>0$, so $B$ is the eventual integer part of $x/m$
even at an integral limit. An even $B$ of that length means that
adding $m$ flips only the required bit. The congruence repeats
periodically since $D$ is odd. Given integral endpoints, the
prescribed affine steps have intermediate denominators dividing
powers of two forward and powers of three backward. Thus each
value is integral and each parity forced. All intermediate
values grow at least as fast as $x/2^s$. In particular $(p,s)$
selects at most one persistent left digit even if the word
varies, since there are only finitely many words of that length.

To treat a finite list of digits, start with any prescribed
congruence admitting odd integers and impose oddness. Let $M$
be the current period of the common class. Choose $\ell$ a
common multiple of the orders of 2 modulo all odd prime factors
of $M$ and of 3 modulo those other than 3, using 1 for an
empty list. For the next digit put $N=2^{k-1}$. Choose
$p=\ell t$, $s=1+\ell n$, $s>p>0$, with
$$
 \log(1+1/(N+1))<p\log3-s<\log(1+1/N).
$$
Such choices exist arbitrarily far out since $t\log3$ is
dense modulo one. Indeed pigeonholing multiples of the
irrational $\log3$ gives a positive step number with nonzero
rotation arbitrarily close to zero in either direction.
Repeating that step from any late start gives an arbitrarily
fine net. Apply this to the displayed interval translated by 1
and divided by $\ell$, choosing $n$ for the integer translate.

Now $N<2^s/D<N+1$. Also $D\equiv-1$ modulo every odd prime
factor of $M$ other than 3 and $D$ is prime to 6. Take the
$p$ odd steps first, so $C=3^p-2^p$, and impose
$2^sr\equiv C\bmod D$. The Chinese remainder theorem gives
a new class of period $MD$. Iterate over the list. For every
positive $r$ in the final progression, arbitrarily large
common multiples $j$ of the orders of 2 modulo the nontrivial
$D$'s work simultaneously, each digit hidden separately.

For digits 2 through 15 in order, a concrete list of $(p,s)$ is
$$
\begin{array}{rrrr}
(6,9)&(9,14)&(7,11)&(89,141)\\
(24,38)&(624,989)&(465,737)&(53,84)\\
(1024,1623)&(25576,40537)&(21586,34213)&(18261,28943)\\
(16931,26835)&(665,1054).
\end{array}
$$
For each row entry compute $D$, check (10)'s bit test by
integer division, and check $\gcd(D,M)=1$ starting at $M=2$.
Combine the stated congruences starting with oddness and add
the final period to the least nonnegative solution. This gives
a 135117-bit $r$ congruent to $251694748$ modulo $1000000007$.
For each entry the choice $j=0$ works by direct division of
$2^sr-C$ by $D$ and checking the bit of the resulting $x$.

## 7. Finite witness supports

### Splitting the cells

For a finite directed multigraph with $v$ vertices, $e$ arrows,
and $c$ undirected components, subdivide each arrow once,
including loops. Keep parallel edges distinct. A Forman
matching pairs vertices to incident edges, each cell used at
most once. A gradient step crosses the paired edge from the
paired vertex. Choose a rooted spanning tree per component
after subdivision and pair every nonroot vertex to its parent
edge. Depth decreases along gradient steps, proving acyclicity.
Giving vertices their depths, matched edges their child's depth
minus $1/2$, and other edges one plus the maximum depth reverses
exactly the paired incidences. The critical vertex and edge
counts are
$$
 (c,e-v+c). \tag{11}
$$
Indeed there are $v+e$ vertices and $2e$ edges after subdivision.
Any acyclic matching leaves at least one unpaired vertex per
component, so both counts are minimal. For a partial functional
graph the gradient can follow the arrows. Adjacent vertices
lead to the same sink or eventual cycle. Root at the sink, or
cut the first half of one cycle arrow and root at its source.
The subdivision vertex of that arrow still pairs forward.

Split each incident quotient vertex into its distinct physical
labels, keeping all arrows. If this adds $d$ vertices and changes
$c$ to $c'$, (11) gives a drop of $d-(c'-c)\ge0$ critical edges.
Each binary split adds at most one component since every piece
of the old component meets one of the new vertices. On a simple
quotient circuit, $b_0>0$ unequal joins yield $b_0$ disjoint
paths, so the critical edge count drops from one to zero.
Every positive simple circuit with native witnesses has such
a join by (9). For repeated visits this path count applies on
the abstract cycle of occurrences. On the actual support use
(11).

For the 11-step path above, hiding the fourth digit gives
$(1,1)$ and splitting gives $(1,0)$. In the 87-step fourth-digit
lift take 28 OOE triples and one OEO, $j=180$, and
$r=4015773656707937979295590391$. Starting from $x=(r2^jA-C)/D$, apply the
prescribed arrows and changes. Comparing each arrival with the
next departure gives 30 switches. Counting vertices by clearing
the omitted bit of the quotient by $r$ while retaining the
remainder, then counting physical labels instead, gives
$(1,1)$ and $(30,0)$ respectively by (11).

### Penalties and phases

Make each witnessed arrow a vertex of a transition graph,
allowing $e\to f$ when the arrival of $e$ and departure of $f$
share a cell. This includes self-transitions. On a simple
directed circuit $C$ let $s_C$ be total duration, $G_C$ the
product of positive slope factors, and $b_C$ the number of
unequal joins. For the Laurent polynomial
$$
 P(z,w)=\prod_C(1-G_Cz^{-s_C}w^{b_C})
$$
a zero with nonzero coordinates of log moduli $X,Y$ and
arguments $\theta,\phi$ means exactly that some $C$ satisfies
$$
 s_C X=\log G_C+b_C Y,\qquad
 s_C\theta\equiv b_C\phi\pmod{2\pi}. \tag{12}
$$
Every real line in (12) occurs in full by taking zero phases.
Thus the logarithmic image of the zero set (the amoeba) has
upper envelope $\max_C(\log G_C+b_C Y)/s_C$. Splitting walks
at repeated transition vertices proves this is the maximum
mean with additive weight $Y$ per switch. At zero it is the
quotient maximum. As $Y\to-\infty$, finiteness leaves just the
maximum over locked circuits, with empty maximum $-\infty$
and empty product 1. For native shortcuts (9) already gives
strict negativity on nonempty circuit sets at
$Y=-\max_i L_i$.

To prevent phase cancellation between visits, give the physical
labels at join $i$ injective integer codes $a_i,b_i$ and take
$m_i\ge2$ integral with $m_i>|a_i-b_i|$. Set
$\zeta_i=\exp(2\pi\mathrm i(a_i-b_i)/m_i)$.
For $n$ joins consider $Q(Z)=n-\sum_{i=1}^n Z_i$ on the unit
torus. The phase image of the zero set (coamoeba) restricted to these radii
contains the prescribed arguments exactly when all joins agree.
Indeed
$$
 2\operatorname{Re}Q(\zeta)=\sum_i|1-\zeta_i|^2
$$
vanishes exactly when every phase is one, forcing equality by
the modulus bound. Coding the two lifts by 0 and 1 modulo 2
gives four times the switch count. Equivalently applying the
normalized Hadamard matrix to $(1,0)$, phasing the second
coordinate by $\zeta_i$, and applying the same matrix again
gives second-coordinate intensity $|1-\zeta_i|^2/4$.
These tests detect unequal labels. A locked lap on an edited
map still passes them, and a finite path has no circuit factor.
Neither test establishes the native law or settles L526 or L529.

## 8. Control maps and the scope of the tests

Check the integer domain and arrow law separately from the
equality of the physical labels. To use the odd-to-odd clock,
combine an odd shortcut with all halvings through the next odd
value. With multiplier $a$ and offset $c$, such an edge has
$2^g y=ax+c$, odd $x,y$, and duration $g\ge1$. Its slope
factor is $a/2^g$. On a reduced fraction with fixed odd
denominator, odd means odd numerator. Find the gap by dividing
the numerator of $ax+c$ by two until odd.

Here are locked laps with their gaps concatenated. Substitution
checks each return, distinct departures within it, the fixed
reduced denominators in the rational cases, and the product
of the slope factors.

| Odd rule before division | Start and gaps | Product |
|---|---|---|
| $3x+1$ | 1, 2 | $3/4$ |
| $3x-1$ | 1, 1 and 5, 12 and 17, 1112114 | $3/2$, $9/8$, $2187/2048$ |
| $3x+5$ | 19, 113 | $27/32$ |
| $3x+7$ | 5, 13 and 7, 2 | $9/16$, $3/4$ |
| Rational $3x+1$ | $1/17$, 25 and $19/5$, 113 | $9/128$, $27/32$ |
| $5x+1$ | 1, 14 and 13, 115 and 17, 133 | $25/32$, $125/128$, $125/128$ |

Only the first row passes the native integer test. Even an
offset agreeing modulo six can leave locked laps above one.
For $3x+7$ the odd successor of 1 is 5. For $5x+1$ the
first 512 odd departures from 7 and their final endpoint
are distinct, with a 161-bit endpoint. This is a finite path.

The true odd successor of 445 is 167 with gap 3. Replace
it by 83 with gap 4 or 41 with gap 5, giving offsets $-7$
and $-23$, respectively. Continue by native odd steps
through 125 or 31, respectively, then
$$
 47,71,107,161,121,91,137,103,155,233,175,263,395,593,445 .
$$
Each lap has 17 odd departures in 27 shortcuts, hence
nominal product $3^{17}/2^{27}<1$. They exhaust the simple
circuits in this union since only 445 branches. Its 20 edges
on 19 vertices give two critical edges by (11). Adding the
exit to 167 as a leaf leaves that count unchanged. Keeping
the exit and deleting the edited arrows leaves a tree.

At $M=10^{12}+3$ iteration to 1 gives 77 odd departures in
162 shortcuts. Replacing the first shortcut by the loop at $M$
with nominal slope $3/2$ produces a locked trap with $2M\ne3M+1$.
Any escaping orbit after a finite edit has a native escaping
tail because it eventually avoids all edited inputs.

For comparison take $Q_0=-1$ or any positive multiple of 3,
and $d=2^{1+\nu_2(|Q_0|)}$. Start at $9d-1$ and, only on
the resulting chain, choose the unique member of
$\{T(x),T(x)+Q_0\}$ congruent to $-1\bmod d$. Indeed
$T(x)+1=3(x+1)/2$ is divisible by $d/2$ and the increment
toggles the remaining bit. Outputs are odd units modulo 3,
since $T(x)\equiv2\bmod3$ here. Each step grows by at least
$4/3$ since $x\ge17$. Thus the edits define a deterministic
map, with only $O(1+\log X)$ affected inputs through $X$.
There are infinitely many edits since each native odd step
reduces $\nu_2(x+1)$ by one. When $Q_0>0$, every output agrees
with the native output modulo $Q_0$. The resulting escaping
ray has nominal log slope $\log(3/2)$ and all finite prefixes
on physical labels have critical counts $(1,0)$.
This control explains why the tests for finite laps alone
cannot rule out escape.
