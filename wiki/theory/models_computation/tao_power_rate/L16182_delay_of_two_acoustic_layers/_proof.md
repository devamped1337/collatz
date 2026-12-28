---
name: theory/models_computation/tao_power_rate/L16182_delay_of_two_acoustic_layers/_proof
desc: |
  Differentiate the reflection map to recover the shortcut. Distinct
  future dates pay for the cost of disjoint rays and cycles. Sorting
  the delays forces a mechanical word at small contrast.
tags: []
sources: []
created: 2026-12-27T10:44:25Z
updated: 2026-12-27T10:45:41Z
---

# theory/models_computation/tao_power_rate/L16182_delay_of_two_acoustic_layers/_proof

***

Proof of [[theory/models_computation/tao_power_rate/L16182_delay_of_two_acoustic_layers/_index|L16182]].
Logarithms are natural unless a base is indicated.

A positive integer trajectory either repeats a site and becomes periodic or
leaves every finite set. We call the latter an escape. The native map is the
shortcut
$$
 b_i=x_i\bmod 2,\qquad m_i=3^{b_i}/2,\qquad
 x_{i+1}=m_i x_i+b_i/2 .
$$
Inserting or deleting the automatic halving after the ordinary odd step
preserves boundedness and the correspondence of cycles.

## 1. The transfer law and its calibration

For $m=1/2,3/2$ let $r_m=(m-1)/(m+1)$, respectively $-1/3,1/5$. Use the
lossless layer
$$
 M_m(z)=\frac{1}{\sqrt{1-r_m^2}}
 \begin{pmatrix}z&-zr_m\\-r_m&1\end{pmatrix},\qquad
 w\longmapsto z\frac{w-r_m}{1-r_mw}.
 \tag{1}
$$
The coordinate is the ratio of the first wave amplitude to the second. Apply
the phase on the outgoing side. In fact, writing $P=\mathrm{diag}(z,1)$ and
$C_m=M_m(1)$, we use $P C_m$. For $z\ne0$ this is $P(C_mP)P^{-1}$, a common
conjugation of the convention with propagation first. For $|z|=1$ the squared
moduli of the two outputs have difference $|A|^2-|B|^2$ on input $(A,B)$, by
expanding both squares. Thus $M^*JM=J$ for $J=\mathrm{diag}(1,-1)$. The
layer determinant is $z$. At $z=1$ the two lines $(1,1),(1,-1)$ have respective
factors $1/\sqrt m,\sqrt m$.

Take $z=e^{it}$, with the incoming reflection equal to 1 at $t=0$. Its phase
derivative there is $D$ if its expansion is $1+iDt+O(t^2)$. Substitution into
(1) gives
$$
 D'=1+\frac{1+r_m}{1-r_m}D=1+mD .
 \tag{2}
$$
Conversely unit propagation and the desired angular derivative $m$ force this
unique real $r_m$ in (1). To intertwine the two affine branches by $D=ax+c$,
the even branch forces $c=2$ and the odd branch forces $a=4$. The calibration
works for every date, starting for instance with incident reflection
$z^{4x_0+2}$. It also gives the exact error on a proposed edge $x\to y$ with
specified bit $b$,
$$
 (4y+2)-1-(3^b/2)(4x+2)=2(2y-3^b x-b).
 \tag{3}
$$
Parity, the positive integer grid, and one successor per source are part of the
native test.

**The marked ring test.** Let a binary word of length $S$ contain $p>0$ ones.
Set $d=2^S-3^p,\ R=3^p/2^S,\ s=\sqrt R$. Products and indices on the word are
cyclic. As $d\ne0$, (2) has a unique periodic solution
$$
 D_i=\frac{1}{1-R}\sum_{t=0}^{S-1}\prod_{k=1}^t m_{i-k}.
 \tag{4}
$$
This is also the delay of the fixed branch of the lap reflection at 1. Indeed
the fixed point equation after clearing its linear denominator is quadratic,
with two distinct roots $1,-1$ at $z=1$ by the two multipliers. Its quadratic
coefficient is nonzero there since $s\ne1$ and the eigenlines are the displayed
lines. The quadratic formula with the local square root about its nonzero
discriminant gives differentiable branches (expand $\sqrt{1+u}$ near zero, or
differentiate the real and imaginary square root formulas). For $|z|=1$, the
lap map commutes with $w\mapsto1/\bar w$ by (1). The unique fixed point near 1
must therefore have modulus one. Differentiating the branch through 1 gives (2)
with periodic closure.

Put $X_i=(D_i-2)/4$. Iterating $X_{i+1}=m_i X_i+b_i/2$ gives
$$
 d X_i=\sum_{t=0}^{S-1} b_{i+t}2^t 3^{\sum_{u=t+1}^{S-1} b_{i+u}} .
 \tag{5}
$$
The numerator is positive, and its parity is $b_i$. The denominator $d$ is
prime to six, so parity is also valid after reduction, using numerator parity
on odd-denominator rationals. A prime power of the reduced denominator persists
at each step by the affine equation, since 2 and 3 are units there. Thus all
$D_i,X_i$ have the same reduced denominator $q$. For $d>0$ the word gives
positive rational sites. **One integral $D_i$ then suffices for an integer
cycle** by the odd denominator in (5). For $d<0$ the sites are negative and (4)
is negative. A primitive word gives a primitive orbit since repetition of a
site repeats the future. The all-even word only represents zero.

## 2. A finite joint budget for closed and open paths

For a primitive cycle counted once or a simple infinite forward ray $P$ write
$$
 \delta(P)=\sum_{i\in P,\ b_i=1}\log(1+1/(3x_i)).
$$
On a cycle this is $\log(1/R)=S\log2-p\log3$ by multiplying the step ratios. On
a ray the sum is initially allowed to be infinite.

Exclude the trivial cycle through 1. On any vertex-disjoint collection of
nontrivial primitive native cycles and native escaping rays starting at units
modulo three,
$$
 \sum_P\delta(P)\le 553946013891/10^{12}<14/25<\log2 .
 \tag{6}
$$
For any escaping start divisible by three, discard a finite prefix through the
first odd departure. Thus every escape has finite cost even before the discard.
The uniform constant applies after the discard. In particular all nontrivial
cycles are ceiling cycles, $S=\lceil p\log_2 3\rceil$, and their excesses tend
to zero along any sequence of distinct cycles.

**Floor and parity.** The
[[theory/models_computation/tao_power_rate/L16182_delay_of_two_acoustic_layers/evidence/_index|finite check]]
supplies the descent range and the rational estimates below. With
$N=9\cdot2^{19}=4718592$, the finite check takes every odd $3\le x<N$ and
applies the shortcut until strictly below $x$, failing at 1000 steps without
such a drop. All 2359295 tests pass. The maximum first drop time is 224, first
at 1126015. Even starts decrease and 1 goes to 2 and back. Strong induction
proves convergence to this lap below $N$. Thus every site considered in (6) is
at least $N$. The image of every odd site is a unit modulo three, and halving
preserves units. Every lap has an odd departure. Hence all counted sites are
units.

For a length $n$ parity word exactly one residue modulo $2^n$ realizes it, and
on such a residue adding $2^n u$ adds $3^j u$ after $n$ steps, where $j$ is the
number of ones. This starts at length zero. The two lifts for the next bit
differ at time $n$ by the odd slope $3^j$, and applying that step gives the
next slope. This proves both statements inductively.

**The open endpoint.** At date $i$ let $n_i=\lfloor\log_2(x_i/9)\rfloor$ and
$L_i=i+n_i$. On the octave $[9,18)2^n$ put $e_i=0$ on $[9,12)2^n$ and 1 on
$[12,18)2^n$. An even step keeps $L$ fixed. An odd step increases it by
$1+e_i$, since the threshold for $(3x+1)/2\ge18\cdot2^n$ on integers is
$12\cdot2^n$. Thus odd departures reserve distinct future dates $L_i$, also
$L_i+1$ if $e_i=1$. On cycles use periodic extension and reduce dates modulo
$S$, valid since $L_{i+S}=L_i+S$. On rays the intervals start at $L_0\ge0$ and
never overlap. Only injectivity is needed.

Put $a_i=1/x_i,\ K_0=4/3+1/N$. For $X\ge N$ let $Z_X$ sum $a_i$ over odd sites
at most $X$ in the collection, and $W_X$ over all sites at most $X$. All such
sums are finite by disjointness. In runs of sites at most $X$, an even step
increases $a$ by $a_i$, while an odd step decreases it by at most $(K_0-1)a_i$.
For each run ending by exit above $X$, the outgoing reciprocal is smaller than
at the beginning. Complete laps telescope to zero. On a run from $r$ through
$t$ ending by exit, $W_{\rm run}-K_0 Z_{\rm run}\le a_{t+1}-a_r<0$. This
applies also at the start of a ray. An infinite ray cannot have an infinite run
below a finite cutoff. Cut a partially included lap at any excluded site.
Summation gives $W_X\le K_0 Z_X$.

At odd sites set
$$
 F_i=[45-12x_i(a_{L_i}+e_i a_{L_i+1})]_+,\qquad [v]_+=\max(v,0).
$$
The total reserved reciprocal for sources at most $X$ is at most $W_X+2$, since
at most $2X$ reservations can lie above $X$, each costing at most $1/X$.
Therefore
$$
 (45-12K_0)Z_X\le \sum_{\rm odd}a_i F_i+24 .
$$
The sum on the right is finite by the count below. Hence the full $Z,W$ are
finite, $W\le K_0 Z$, and now all reservations together cost at most $W$.
Repeating the subtraction without a height cut removes the 24. Since
$45-12K_0>2899/100$ and $\log(1+v)\le v$ for $v\ge0$ by integration,
$$
 \sum_P\delta(P)\le Z/3\le \frac{100}{8697}\sum_{\rm odd}a_i F_i .
 \tag{7}
$$
This order of operations avoids subtracting divergent series.

**Counting the positive remainder.** For $19\le n\le400$, let $j$ count odd
departures over the next $n$ dates starting with this one. Then
$x_i/x_{i+n}\ge z_{nj}=1000\cdot2^n/(1001\cdot3^j)$ by multiplying step ratios
and using $(1+1/(3N))^{401}<1001/1000$. For the extra date the bound is
$2z_{nj}$ for an even next bit and $2z_{nj}/3$ for an odd one, using the same
401-step allowance. The two possible debits in the second subinterval are
therefore at least $12(1+2)z_{nj}$ and $12(1+2/3)z_{nj}$. In the first
subinterval a word has representatives in three consecutive blocks of length
$2^n$. At most two are units and the sum of their reciprocals is at most
$2^{-n}(1/9+1/10)$. For the second subinterval extend by one bit. Three blocks
of length $2^{n+1}$ give $2^{-n}(1/12+1/14)$ for each extension. These two
constants are $266/1260,195/1260$. The first bit is fixed. Thus the bound in
(7) is at most
$$
 \frac{100}{8697}\left(
 \sum_{n=19}^{400}2^{-n}\sum_{j=1}^n {n-1\choose j-1}
 \frac{266[45-12z_{nj}]_++195([45-36z_{nj}]_++[45-20z_{nj}]_+)}{1260}
 +\frac{90\rho^{401}}{1-\rho}\right),\quad \rho=966/1000 .
$$
Indeed for larger $n$, positivity requires $2^n/(3+1/N)^j<45/12<9$, so the
indicator is at most $3((3+1/N)^j/2^n)^{1/2}$. Count all words with the
binomial theorem, each with at most six units in nine blocks and each
reciprocal at most $1/(9\cdot2^n)$. Using $F_i\le45$ gives $90\rho^n$ since
$(1+\sqrt{3+1/N})/(2\sqrt2)<\rho$, checked by squaring rational bounds. The
finite check rounds each scaled octave and the scaled tail upwards in
trillionths. The totals are 553917225206 and 28788685. Their sum in trillionths
proves the finiteness used above and then (6). The integral of $1/t$ on $[1,2]$
exceeds $2/3$ by its tangent at $3/2$. Thus $0<S-p\log_2 3<1$ on each counted
cycle. The cycles are disjoint by determinism, so only finitely many can have
cost above any given positive threshold. The trivial lap has $S=2,p=1$
directly. Irrationality of $\log_2 3$ follows from unique factorization.

## 3. Contrast on a least lap

On every nontrivial primitive positive integer cycle,
$$
 \max_i D_i>3\min_i D_i,\qquad \max_i x_i\ge3\min_i x_i+2.
$$
Here the extrema include the even shortcut sites.


Suppose instead that $l=\min D_i,\ u=\max D_i\le3l$, so the claimed strict
delay contrast fails. An odd departure has $D_i\le2(u-1)/3\le2l-2/3$. An even
departure has $D_i\ge2(l-1)$. Because distinct integer delays here are
separated by at least 4, every odd departure precedes every even departure in
increasing delay order. All even images have delay at most $1+u/2\le1+3l/2$,
and all odd images have delay at least $1+3l/2$. Equality between two such
images is impossible by injectivity on the cycle.

Each branch preserves internal order. Thus on ranks $0,\ldots,S-1$ the map is
subtraction of $p$ modulo $S$, as the first $p$ ranks go to the last $p$. There
are both bits since $0<R<1$ and $p>0$. Transitivity forces $\gcd(p,S)=1$.
Starting at rank $S-1$, the bit is 1 when $ip\bmod S\ge S-p$, so the word is
$$
 b_i=\lfloor(i+1)p/S\rfloor-\lfloor ip/S\rfloor .
 \tag{M}
$$

For **every** such coprime word with $d>0$, the marked denominator is exactly
$d$. Its rotations are distinct by coprimality. For a length $k=S-2$ prefix of
a rotation, all partial sums are $\lfloor f+tp/S\rfloor,\ 1\le t\le k$, with
$f\in[0,1)$ the initial fractional part. There are at most $k$ breakpoints,
with the value at each breakpoint taken from the right, hence at most $k+1<S$
prefixes. Two rotations have identical prefixes, and their last two bits must
be 01 and 10 in some order by the common weight. In (5) the prefix terms agree
and the numerator difference is exactly $2^{S-2}$ in absolute value. The
difference of the two labels therefore has reduced denominator $d$, since $d$
is odd. Their common denominator divides $d$ and must be a multiple of it. This
proves the claim.

For integer sites this would force $2^S=3^p+1$, impossible modulo eight for
$S\ge3$, since $3^p$ is 1 or 3 there. The remaining possibility $S=2,p=1$ is
the trivial lap by (5). Hence $u>3l$, which implies the displayed integer bound
via $D=4x+2$.

Coprimality is essential when using the raw denominator. If the totals in (M)
have common divisor $g>1$, the word repeats the reduced one $g$ times and its
delay denominator is $2^{S/g}-3^{p/g}$ by uniqueness of periodic closure. For
instance 0101 gives $d=7$ but $q=1$. Nor is coprimality alone enough for the
full denominator on an arbitrary word. Formula (5) gives $d=119$ and $q=17$ on
1000010. Integer spacing in the ordering argument is essential too. For 0011
the successive labels are $(20,10,5,11)/7$, with contrast $47/17$ in delay and
an even source smaller than an odd source.

These restrictions leave open both larger-contrast cycles and escapes.
