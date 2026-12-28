---
name: theory/models_computation/tao_power_rate/L16183_green_profiles_on_cycles/_proof
desc: |
  Factor the cyclic Green matrix into arc products. Compute the effect
  of reversal on marked denominators and compare delay profiles using
  separate parity blocks on integer cycles.
tags: []
sources: []
created: 2026-12-27T10:44:53Z
updated: 2026-12-27T10:45:41Z
---

# theory/models_computation/tao_power_rate/L16183_green_profiles_on_cycles/_proof

***

Proof of [[theory/models_computation/tao_power_rate/L16183_green_profiles_on_cycles/_index|L16183]].
Logarithms are natural unless a base is indicated.

## 1. Green response on a ring

Take a cyclic binary word $b_i$ of length $S$, with $p$ ones. Put
$m_i=3^{b_i}/2$, $R=3^p/2^S$, $s=\sqrt R$ and $d=2^S-3^p$. For $R<1$ write
$\delta=-\log R$. A native cycle has positive integer labels under the shortcut
$x\mapsto (3^b x+b)/2$, where $b$ is the parity of $x$. A primitive cycle is
taken for one least lap. For rational labels with odd denominator use numerator
parity in lowest terms.

Use the layer law (1), periodic delay $D_i$ in (4), marked labels
$X_i=(D_i-2)/4$ in (5), and joint budget (6) of
[[theory/models_computation/tao_power_rate/L16182_delay_of_two_acoustic_layers/_proof|L16182]].
We retain those equation numbers. In particular $D_{i+1}=1+m_iD_i$. On the
all-even word the delay is 2 everywhere and the label is zero.

At $z=1$ drive the $(1,-1)$ line with additive unit ports at the sites. The
equation and its inverse are
$$
 (B u)_i=u_i-\sqrt{m_{i-1}}u_{i-1},\qquad K=B^{-1}.
$$
This is a restriction of the flux transfer, with the two line coordinates taken
in the same normalization everywhere. Define $v_{ij}$ as the product of $m$'s
on the forward arc from $j$ to $i$ of length in $[0,S-1]$. Since $I-B$ to the
power $S$ is $s I$, the finite geometric sum gives
$$
 K_{ij}=\frac{\sqrt{v_{ij}}}{1-s},\qquad
 \|\mathrm{row}_i K\|^2=\frac{1+s}{1-s}D_i,\qquad
 \|\mathrm{col}_i K\|^2=\frac{1+s}{1-s}E_i,\qquad
 E_i=1+m_i E_{i+1}.
 \tag{8}
$$
The row formula is (4), and summing forward products gives the reversed formula
for the column. Thus $E_i$ is the marked delay of the reversed word in the
corresponding indexing. In particular $\sum E_i=\sum D_i$. For $0<R<1$, the row
energy contrast equals $\max D_i/\min D_i$. Section 3 of
[[theory/models_computation/tao_power_rate/L16182_delay_of_two_acoustic_layers/_proof|L16182]]
makes this strictly greater than three on any nontrivial primitive native
cycle.

### 1.1. Exactly what reversal conceals

Reversing the edges and relabeling the sites transposes $B$, exchanging the two
profiles. Even the entire lap determinant
$\det(I-u M_{m_{S-1}}(z)\cdots M_{m_0}(z))$ is unchanged. Indeed each layer is
a common diagonal matrix $\mathrm{diag}(z,1)$ times a symmetric matrix.
Transpose the product and move one diagonal factor cyclically through the
trace, using $\mathrm{tr}(AB)=\mathrm{tr}(BA)$ by entry summation. The
determinant of the product is $z^S$. For two dimensions these two coefficients
suffice.

Let $q,q'$ denote the forward and reverse reduced delay denominators. Then
$$
 \mathrm{den}\left(\sum_i D_i\right)=\frac{q q'}{\gcd(|d|,q q')}.
 \tag{9}
$$
To see this, $dD_i=2^S\sum_k v_{ik}$, $d E_j=2^S\sum_l v_{lj}$. Work modulo
$|d|$, where denominators that are powers of two are invertible. The case
$|d|=1$ is immediate. Products around the lap equal 1 modulo $|d|$, so
$v_{ik}v_{lj}=v_{ij}v_{lk}$ there, by writing each arc as the quotient of
products from a common base. Thus
$$
 (dD_i)(dE_j)\equiv 2^S v_{ij}\,d\sum_k D_k \pmod{|d|}.
$$
At a prime of exponent $a$ in $|d|$, let $u,v$ be the exponents in $q,q'$. The
factors on the left have valuations truncated at $a$ equal to $a-u,a-v$. The
multiplier on the right is a unit. The trace denominator therefore has exponent
$\max(0,u+v-a)$, as claimed.

For the primitive word $10111001000$, $d=1805$, the pair is $95,19$ and the
trace of the delays is 82. The word $10011101000$ has the pair interchanged and
the same total. Both fail the integer test. On the cycle through 17 for the odd
rule $(3x-1)/2$ one direction even has denominator 1 and the other 139,
although the orientation is negative for both. Thus an integral sum need not
give an integer cycle. Reversal conceals which traversal carries a particular
denominator. It preserves the sign of $d$. Indeed at $z=1$ the trace is
$s+1/s$, and two words with equal length and reciprocal $s$ would require
$3^{p+p'}=2^{2S}$, impossible.

### 1.2. One dominant input direction

Suppose $0<R<1$. Define $\delta=-\log R,\ T=\delta/2$ in this section. Around
the circle use lengths
$$
 \ell_i=-\tfrac12\log(1-1/D_{i+1})>0 .
$$
They sum to $T$, since $m_i=(D_{i+1}-1)/D_i$. If $t$ is the forward length from
$j$ to $i$, then
$$
 v_{ij}=(D_i/D_j)e^{-2t}.
 \tag{10}
$$
For $G=KK^*$, dividing each entry by the square root of the two diagonal
entries gives
$$
 \frac{G_{ij}}{\sqrt{G_{ii}G_{jj}}}
 =\frac{e^{-t}+e^{-(T-t)}}{1+e^{-T}}.
 \tag{11}
$$
For a proof, call $v=v_{ij}, w=R/v$. Let $U$ sum the products arriving at $i$
with lengths from zero through one less than the number of steps on the arc
$j\to i$, and $V$ the corresponding sum for the complementary arc arriving at
$j$. Then $U+vV=(1-R)D_i,\ V+wU=(1-R)D_j$. Pairing the paths from each source
gives $(1-s)^2G_{ij}=\sqrt w U+\sqrt v V$, since one of the paired paths
traverses the corresponding arc after the other ends. Add the first equality
times $\sqrt w$ and the second times $\sqrt v$, then use (8) and (10). This
also handles the empty arc with $U=0$.

The greatest fraction of total squared response produced by one unit input is
at least
$$
 \frac{\max_{\|f\|=1}\|K f\|^2}{\sum_{ij}|K_{ij}|^2}
 \ \ge\ \frac{\tanh(\delta/4)}{\delta/4}.
 \tag{12}
$$
In particular it exceeds $9934/10000$ on every nontrivial native ring counted
in (6).

Indeed the right side of (11) is the normalized autocorrelation at shift $t$ of
$g(u)=e^{-u}$ on $[0,T)$ continued periodically. Integrate $g(u)g(u+t)$
separately before and after wraparound to get
$(1-e^{-T})(e^{-t}+e^{-(T-t)})/2$, and $\int g^2=(1-e^{-2T})/2$. Take
$P_i=G_{ii}/\mathrm{tr}(G)$, $\xi_i=\sqrt{P_i}$. Then
$\|K^*\xi\|^2/\mathrm{tr}(G)$ is the integral of the square of the
$P_i$-weighted average of the translates at the site positions, divided by
$\int g^2$. The integral is at least $(\int g)^2/T$ by nonnegative variance.
This gives (12), using the unit input $K^*\xi/\|K^*\xi\|$ and projecting its
output onto $\xi$. Finally $\tanh u\le u$ for $u\ge0$ and hence
$(\tanh u)'=1-\tanh^2 u\ge1-u^2$. Integrate and use $\delta/4<7/50$.

### 1.3. A second observable

For $0<R<1$ compare the profiles using the normalized overlap
$$
 \mathcal B=\frac{\sum_i\|\operatorname{row}_i K\|_2\,\|\operatorname{col}_i K\|_2}
 {\sum_{ij}|K_{ij}|^2}.
$$
Define the spread
$$
 A=\frac{\sqrt{(\sum_i D_i)(\sum_i 1/D_i)}}{S},\qquad
 c=\tfrac12\log\frac{\sum D_i}{\sum 1/D_i}.
$$
Then $A=S^{-1}\sum_i\cosh(\log D_i-c)$. From (8) the normalized row energies
are $D_i/\sum D_j$. By (10) the normalized column energies are within factors
$e^{-\delta},e^\delta$ of $(1/D_i)/\sum_j(1/D_j)$, by bounding numerator and
denominator separately. Consequently
$$
 e^{-\delta/2}/A\le\mathcal B\le e^{\delta/2}/A.
 \tag{13}
$$
For $p>0$ and $R<1$, the two normalized profiles cannot coincide. Equality
would imply $D_i=E_i$ at all sites. Then $D_{i+1}=1+m_iD_i$ and
$D_i=1+m_iD_{i+1}$ give equal adjacent delays. At an odd step their common
value would be negative. The concentration in (12) concerns one driving vector.
Formula (13) concerns how differently input and output energy are distributed
over the *same* sites.

## 2. An elementary lower bound on small positive excesses

The
[[theory/models_computation/tao_power_rate/L16183_green_profiles_on_cycles/evidence/_index|finite check]]
verifies the elementary rational comparisons in this section. We need the
exponent for the block count below. For all sufficiently large $S$ and integers
$p$ with $0<\delta=S\log2-p\log3<1$,
$$
 \delta>S^{-87}.
 \tag{14}
$$
No effective onset for our asymptotic statements is claimed.

Let $L(n)$ be the least common multiple of $1,\ldots,n$, with $L(0)=1$. We
first show $L(3n+3)\le28^n$ eventually. Put $F(n)=\log(n!)$ and form
$$
 B(n)=F(n)-F(\lfloor n/2\rfloor)-F(\lfloor n/3\rfloor)
       -F(\lfloor n/5\rfloor)+F(\lfloor n/30\rfloor).
$$
Counting multiples of each prime power $q=l^a$ gives its weight $\log l$ times
$t-\lfloor t/2\rfloor-\lfloor t/3\rfloor-\lfloor t/5\rfloor+\lfloor t/30\rfloor$,
$t=\lfloor n/q\rfloor$. This expression has period 30, takes only 0 and 1 by
the 30 residue check and equals 1 for $1\le t<6$. Each prime contributes
$\log l$ to $\log L(n)$ once per power at most $n$. Thus
$\log L(n)-\log L(\lfloor n/6\rfloor)\le B(n)$.
Bounding the sum of logs above and below by its integral with error at most
$\log n$ gives $F(n)=n\log n-n+O(\log(n+2))$. Replacing a real argument by its
floor costs the same order in the leading expression. Hence
$$
 B(n)=c_0 n+O(\log(n+2)),\qquad c_0=(14\log2+9\log3+5\log5)/30.
$$
Sum at successive divisions by six to obtain
$\log L(n)\le(6/5)c_0 n+O(\log^2(n+2))$. The check $(18/5)c_0<\log28$ proves
the estimate.

Use
$$
 P(x)=(x-1)(3x-4)(2x-3),\qquad
 I(a,b)=\int_a^b P(x)^{2n+1}x^{-3n}\,\frac{dx}{x}.
$$
On $[1,3/2]$, $P(x)^2/x^3<1/400$. The finite check partitions into 6000
intervals of length $1/12000$, bounds each absolute linear factor by its larger
endpoint value and divides by the cube of the left endpoint. The resulting
maximum rounded up in millionths is 2431. In particular each integral on a
subinterval is $O(400^{-n})$.

Let $a_k=[x^k]P^{2n+1}$, $C=a_{3n}$, and take endpoints from $1,4/3,3/2$. Then
$$
 I(a,b)=C\log(b/a)+r(a,b),\quad
 Q r(a,b)\in\mathbb Z,\quad Q=36\cdot12^n L(3n+3).
$$
Indeed all nonlogarithmic integrations divide by a nonzero integer of absolute
value at most $3n+3$. For $k<3n$, $a_k$ contains factors $4^{(2n+1-k)_+}$ and
$3^{(2n+1-k)_+}$ from the constant terms of the last two factors. They cover
the negative endpoint powers except for at most $4^n$ and $3^n$ in the
respective denominators. For $k>3n$, the leading terms of the same two factors
supply $3^{(k-4n-2)_+}$ and $2^{(k-4n-2)_+}$, leaving at most $3^{n+2}$ and
$2^{n+2}$. The stated multiplier covers both cases. Here $t_+=\max(t,0)$.

Choose $n$ the least even integer at least $6\log S$. Then $C<0$, since every
term at degree $3n$ has sign $(-1)^{6n+3-3n}$ and there is a term. Also
$|C|\le70^{2n+1}$ by multiplying the absolute coefficient sums. For large $S$,
$2S-3p>0$ and $S-2p<0$, since $1/2<\log2/\log3<2/3$ by $3<4,\ 8<9$. Form
$$
 I_*=(2S-3p) I(1,4/3)+(S-2p) I(4/3,3/2).
$$
It is positive by the signs of $P$ on the two open intervals. Its log term is
$C\delta<0$, by expanding the two endpoint ratios. Thus $Q(I_*-C\delta)$ is a
positive integer. But $QI_*=O(S(21/25)^n)=o(1)$, as $12\cdot28/400=21/25$ and
$6\log(25/21)>1$. Also $Q|C|=O(1646400^n)=O(S^{86})$ since $6\log1646400<86$.
It follows that $Q|C|\delta>1/2$ eventually, giving (14).

For these logarithm checks the program uses $t=(x-1)/(x+1)$ and the sum
$2\sum_{j=0}^{149}t^{2j+1}/(2j+1)$ for $x=2,3,5,7$. Integrating the finite
geometric expansion of $2/(1-u^2)$ from 0 to $t$ shows that the error lies
between 0 and $2t^{301}/(301(1-t^2))$.

## 3. A strict lower bound for the spread on integer cycles

Put $C_*=2/(\sqrt3\log3)$. Along primitive native cycles with $S\to\infty$,
$$
 \liminf A\ \ge\ C_*+\frac{\log2}{90\cdot800}
                     -\frac{3}{800^2(\log3)^2}
 \ >\ C_*+1/200000 .
 \tag{15}
$$
By (6) and (13) this implies $\limsup\mathcal B\le (C_*+1/200000)^{-1}$. The
same lower bound on the liminf holds for $\sqrt{\delta\sum_i D_i}/S$, since
$-\log(1-1/D_i)\ge1/D_i$. Thus it constrains the delay sum itself, or
equivalently the trace in (8) after removal of its known factor.

**Phase averaging.** Write $L=\log3,\ a=\log2/L$. For continuous one-periodic
$f$,
$$
 \frac1k\sum_{t=0}^{k-1} f(u-ta)\ \longrightarrow\ \int_0^1 f(v)\,dv
 \quad\text{uniformly in }u .
 \tag{16}
$$
Here are details sufficient also for the one-sided approximations used below.
Partition $[0,1)$ into $n$ equal parts. Two of the $n+1$ fractional parts of
$ja,\ 0\le j\le n$, lie in one part. Subtraction gives
$1\le q\le n,\ |qa-h|\le1/n$ for some integer $h$. Reduce $h/q$ to lowest
terms. The reduced denominators tend to infinity by irrationality, and the
error times the reduced denominator tends to zero. On a block of that length
the rational rotation visits a full translated grid. Its average differs from
the integral by at most the oscillation on intervals of one grid length.
Replacing the rotation by the irrational one costs at most the oscillation on
intervals of length $1/n$. Both tend to zero by uniform continuity. Fix a good
block, split the long sum into full blocks and a bounded remainder, and then
improve the block. This proves (16).

**How many different blocks must be present?** Work on any subsequence with
bounded $A$, which suffices for a lower bound on the liminf. By (6),
$\delta\to0$, since distinct primitive cycles are disjoint and their total
excess is finite. By (4) and the identity for $\ell_i$,
$$
 \delta=\sum_i-\log(1-1/D_i)\le 2\sum_i 1/D_i
$$
because $D_i\ge2$ and integrating $1/(1-v)$ gives the inequality. Thus by (14),
$$
 \sum D_i\le 2 A^2 S^2/\delta=O(S^{89}).
$$
Put $k=\lceil90\log_2 S\rceil$. Eventually every $x_i<2^k$, so the $S$
length-$k$ words starting at the different sites are **all distinct** by the
parity residue proof. No assertion about independence of sliding blocks is
used.

**Counting with the actual wave profile.** Put $y_i=(\log D_i-c)/L$ and
$J_{it}=\sum_{l=0}^{t-1}b_{i+l}$. From (2),
$$
 y_{i+t}=y_i-ta+J_{it}+e_{it},\qquad
 0\le e_{it}\le\delta/L\quad(0\le t\le k<S).
 \tag{17}
$$
Indeed the errors are sums of $-\log(1-1/D_{i+l+1})/L$. Round the fractional
part of $y_i$ down to $u\in\{0,1/k,\ldots,(k-1)/k\}$, and put
$j_t=\lfloor y_i\rfloor+J_{it}$. The tuple $(u,j_0,\ldots,j_k)$ identifies the
word by successive differences. With
$$
 V_i=\sum_{t=0}^k\cosh(L(u-ta+j_t))
$$
we have $\sum_i V_i/S\le e^{L/k+\delta}(k+1) A$, by (17),
$\cosh(v+w)\le e^{|w|}\cosh v$, and cyclic counting.

For fixed $\lambda>0$, define
$$
 Z_\lambda(v)=\sum_{j\in\mathbb Z}\exp(-\lambda\cosh(L(v+j))).
$$
It is positive, continuous and one-periodic. On $[0,1]$ its tails are uniformly
bounded by convergent geometric tails since $\cosh t\ge1+t^2/2$. Summing the
weights of all integer tuples, dropping all restrictions on their steps, gives
$$
 S\exp(-\lambda e^{L/k+\delta}(k+1) A)
 \ \le\ \sum_i e^{-\lambda V_i}
 \ \le\ k\max_u\prod_{t=0}^k Z_\lambda(u-ta).
 \tag{18}
$$
The first inequality follows by averaging $e^v\ge1+v$ for the centered
exponents. The second uses distinctness exactly once. Taking logs, dividing by
$k+1$, and applying (16) to $\log Z_\lambda$ gives
$$
 \lambda\liminf A\ge(\log2)/90-\int_{-1/2}^{1/2}\log Z_\lambda(v)\,dv .
$$

On that interval the $j=0$ term alone contributes $-\lambda C_*$ to the
integral of its log, since $2\sinh(L/2)/L=C_*$. For the correction, factor it
out and use $\log(1+u)\le u$. For $j\ne0$,
$$
 \cosh(L(v+j))-\cosh(Lv)\ge (L^2/2)(j^2+2jv)
$$
by the even power series and $|v+j|\ge|v|$. Integrating the exponential of the
negative of this lower bound times $\lambda$ gives a total correction at most
$$
 \frac{2}{\lambda L^2}
 \sum_{j\ge1}\frac{\exp[-\lambda L^2 j(j-1)/2]}{j}
 \le\frac{3}{\lambda L^2}\quad(\lambda=800).
$$
For the last inequality the $j=1$ term is 1 and the rest are bounded by a
geometric series of ratio $e^{-800 L^2}<1/3$ starting with that ratio. This
proves (15), using $\log2>69/100,\ \log3>109/100$ for its numerical comparison.
The power 87, block constant 90, and choice 800 are sufficient, with no
optimization claim.

## 4. Rational ceiling cycles attain the lower baseline

There are coprime $p,S$ with $S\to\infty$ and $0<Sa-p\to0$. Indeed (16) with a
nonnegative continuous triangular function supported inside $(0,\epsilon)$
gives infinitely many such positive fractional parts of $Sa$ for each
$\epsilon$ (reflect the test function for the sign). Reduce
$\lfloor Sa\rfloor/S$ and use irrationality to get unbounded reduced
denominators. The positive error only decreases. For these pairs
$0<\delta=L(Sa-p)\to0$, so they are ceiling totals eventually.

Use the word $b_i=\lfloor(i+1)p/S\rfloor-\lfloor ip/S\rfloor$ of (M) in
[[theory/models_computation/tao_power_rate/L16182_delay_of_two_acoustic_layers/_proof|L16182]]
and $f_i=\{ip/S\}$. Coprimality forces primitivity since a repetition count
would divide both totals. For $0\le t<S$ the product ending at $i$ is
$$
 e^{-\delta t/S}3^{f_{i-t}-f_i}.
$$
This follows by subtracting the two floors. At each fixed $t$ the exponents
counting ones differ by at most one across sites, so the products differ by a
factor of at most three. At $t=0$ they are equal and positive. Summing in (4)
gives $\max D_i<3\min D_i$ at every such period. The $f_i$ are a full regular
grid. Hence by (4), $D_i$ lies between $e^{-\delta}C\,3^{-f_i}$ and
$C\,3^{-f_i}$, with $C=(\sum_j3^{f_j})/(1-R)$ independent of $i$. The grid sums
then give
$$
 A\longrightarrow
 \left(\int_0^1 3^v\,dv\int_0^1 3^{-v}\,dv\right)^{1/2}= C_* .
$$
Formula (13) gives $\mathcal B\to C_*^{-1}$. These are positive rational orbits
by (5), and eventually all sites exceed 1 since $D_i\ge e^{-\delta}S/(3(1-R))$.
The marked denominator calculation for (M) gives $q=d>1$ for every $S\ge3$
here. This is an infinite family of strict separations inside the ceiling
regime. The constant $C_*$ is also a universal lower bound on the liminf for
positive rational rings with $\delta\to0,\ S\to\infty$. Indeed by (17) with
$t<S$, $\cosh(Ly_t)$ dominates the continuous periodic function
$\cosh(L\,\mathrm{dist}(y_t,\mathbb Z))$, whose average tends to $C_*$ by
uniform continuity and (16). No optimal integer gap is claimed.

## 5. Controls for marked labels

Each listed polynomial gives the numerator on the odd branch. Divide
it by two, and halve even sites as usual. For these laps the table gives starts, the successive gaps from odd to
odd in single digits, the periodic reading of the native layers at that start,
and both denominators. Every bit is retained between odd sites.

| Law | Start | Gaps | $D_0$ | $q,q'$ |
|---|---:|---:|---:|---:|
| native | 1 | 2 | 6 | 1, 1 |
| $3x-1$ | 1 | 1 | $-2$ | 1, 1 |
| $3x-1$ | 5 | 12 | $-18$ | 1, 1 |
| $3x-1$ | 17 | 1112114 | $-66$ | 1, 139 |
| $3x+5$ | 19 | 113 | $86/5$ | 5, 5 |
| $3x+7$ | 5 | 13 | $34/7$ | 7, 7 |
| rational native | $1/17$ | 25 | $38/17$ | 17, 17 |
| rational native | $19/5$ | 113 | $86/5$ | 5, 5 |
| $5x+1$ | 1 | 14 | $66/23$ | 23, 23 |
| $5x+1$ | 13 | 115 | $278/101$ | 101, 101 |
| $5x+1$ | 17 | 133 | $326/101$ | 101, 101 |

For $3x+c$ the odd error in (3) is $2(c-1)$, and $2+4x/c$ follows (2). For
$c=-1$ the sign of the lap excess reverses. The growing multiplier on a minus
lap can even make the sum of inverse prefix products finite on a bounded path.
The plus-five and plus-seven readings fail the integer grid at the listed
starts. The latter law agrees modulo six in the numerator. A multiple-of-$c$
rescaling of a genuine native path can share its exact word, so the label
comparison is essential.

Both rational examples pass (3) in rational units. They fail the integral
marked delay test. On the numerator grid their odd errors are 32 and 8. The
first rational example has $1/17<1$. The second rational lap is
indistinguishable from the plus-five lap by **every** word-only measurement.
Both positivity and a ceiling test alone fail, as the $19/5$ example has
$2^5/3^3=32/27$. Section 4 supplies arbitrarily long rational ceiling tests.

For $5x+1$ the odd error is $4x$ and the physical slope would be $5/2$. Even
the estimate behind the geometric tail of (6) fails with 5 in place of 3 since
$1+\sqrt5>2\sqrt2$. The finite check observes 513 distinct shortcut sites from
7. No claim about its infinite future is needed or made.

For the **445 relation**, the three prescribed odd successors are 167, 83, and 41. Only
$445\to668\to334\to167$ is the actual shortcut route from 445. To specify full
test paths beyond the odd successor list, use first images 668, 664, and 656
respectively, send 167 to 250 if encountered, and use the native rule
elsewhere. Each closes with 17 odd and 10 even departures. The sole nonzero
delay errors are $-4,-16,-48$, respectively. Each has $q=5077565$, with reverse
denominators $5077565,5077565,1015513$ respectively. The first branch is
corrupted at 167. These are word tests of three explicit realizations. The
whole branching relation has no single assigned layer sequence. A
high-concentration ring or a positive excess cannot certify an unedited path.
The asymptotic separation permits larger spreads on integer cycles. It does not
exclude all such cycles.
