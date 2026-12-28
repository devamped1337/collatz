---
name: theory/g0_cycles/L16193_phase_edits_and_rational_counts/_proof
desc: |
  Height bounds constrain edit and exchange costs and phase variation.
  Two endpoint estimates control the count across rational grids.
tags: []
sources: []
created: 2026-12-27T11:46:56Z
updated: 2026-12-27T11:49:13Z
---

# theory/g0_cycles/L16193_phase_edits_and_rational_counts/_proof

***

For [[theory/g0_cycles/L16193_phase_edits_and_rational_counts/_index|L16193]]
we use the notation and estimates (5) and (19) of
[[theory/g0_cycles/L16191_spread_from_eight_sums/_proof|L16191]]. Section
references outside this proof refer to that page. We count primitive
positive laps up to rotation.

**Words.** Against any mechanical word of the same totals let $d$ be unit
edit cost (one per insertion, deletion or substitution) and $K_e$ the cost
in cyclic adjacent exchanges, optimizing seams and phase if desired. On
primitive ceiling laps with $q$ at most polynomial in $S$, including the
integer case,
$$
 \liminf d/\sqrt S\ge 2/\sqrt\lambda,\qquad
 \liminf K_e/S^{2/3}\ge (3\sqrt3/(2\lambda))^{2/3}.                 \tag{3}
$$
For $m=1$ let $t$ be an inverse of $n$ modulo $a$ and $d_t$ the Hamming
distance from the shift by $t$. Put $c=4.47$. Still assuming polynomial
$q$, on upper principal or intermediate convergents to $\lambda$,
$$
 d_t\gg a^{1/(2c)}(\lg a)^{(1-1/c)/2}.
$$
On arbitrary single-copy ceiling directions we get
$d_t\gg a^{1/(2(c+1))}\sqrt{\lg a}$. Both bounds use (19) and a count of
mismatches during growth out of a minimum.

**Rational populations.** Set $\kappa=1/\lambda$,
$h=-\kappa\lg\kappa-(1-\kappa)\lg(1-\kappa)$, $A=1+\lg(1/\epsilon)$. Pool
*all* primitive positive rational laps with $\epsilon\le\eta<1$,
$0<\epsilon<1$. Then
$$
 \boxed{\begin{aligned}
 \sum q^{-2}&\le 2^{40}\epsilon^{-h} A^{-3/2},\\
 \sum q^{-1-h}&\le 2^{41}\epsilon^{-h} A^{-3/2},\\
 \sum q^{-2h}&\le 2^{37}\epsilon^{-h} A^{-1/2}.
 \end{aligned}}                                                     \tag{4}
$$
Here $2h=1+\gamma$ with $\gamma=2h-1<0.90<h$. On a single upper ray use
$\epsilon=a-n\lambda$, or $M(a-n\lambda)$ if $m\ge M$ and this is below
one. The saving in the weight comes from distinguishing fractions on
different reduced grids at the same time.

## 6. Edit cost, exchange cost and phase order

For primitive positive returns put $y=\max(0,\lceil\lg(qX)\rceil)$. All
windows of length $y+\lceil W\rceil$ are distinct by (5) and the prefix
difference law. Indeed two different starts have distinct positive integer
numerators at most $qX2^W\le 2^{y+\lceil W\rceil}$, so their nonzero
difference cannot be divisible by $2^{y+\lceil W\rceil}$. In fact for any
set of starts with $H_i\le H$ the length $y+\lceil H\rceil$ suffices. The
mechanical reference bits are successive differences of
$\lfloor ip/S+\phi\rfloor$ or the ceiling version. Their raw height
oscillates by less than $s$ since the floor errors have range less than
one. They have at most $b+1$ length-$b$ factors by varying phase through
the breakpoints of the $b+1$ floors, using a common side at ties. On the
ceiling with polynomial $q$, $y=O(\lg S)$ by §§2 and 9.

### Local heights in a cyclic alignment

Allow any linear alignment after rotating either word, then repeat it
periodically. On each blank hold that word's raw height fixed. The
difference of heights changes by at most $s$ per nonmatch and is unchanged
on matches. Cut at its minimum immediately after a nonmatch, if $d>0$. In
the run of matches after $i$ nonmatches from this cut, $0\le i<d$, target
height is at most $s(1+\min(i,d-i))$. Indeed the difference has to return
to its minimum, and the reference oscillates by less than $s$. This also
handles empty runs.

Group the values $\min(i,d-i)$ in consecutive bins of
$b=\lceil\sqrt d\rceil$ integers starting at zero, shortening the last at
$\lfloor d/2\rfloor$. For a bin with largest value $r$ and $N_r$ runs put
$c_r=y+\lceil s(1+r)\rceil$. In that bin at most $c_r+1$ length-$c_r$
windows can lie wholly inside matched runs by local distinctness and the
reference count. Each run has at most $c_r-1$ other starts. Hence
$$
 S\le d+\sum_{\rm bins}\{N_r(c_r-1)+c_r+1\}.                     \tag{11}
$$
For $d=0$ use $S\le y+\lceil s\rceil+1$. Since
$\sum_{i=0}^{d-1}\min(i,d-i)=\lfloor d^2/4\rfloor$, (11) is at most
$sd^2/4+O((d+1)(y+1)+d^{3/2})$ for bounded $s$. Taking subsequences with
bounded $d/\sqrt S$ proves (3)'s first assertion.

### Exchanges and the cost of a deep minimum

At boundary $i$ write $e_i$ for the signed number of changes to raw height
in units of $s$ from swaps there. For a swap across the seam allow a
common additive adjustment to raw heights. Each swap changes just one
boundary in this convention. Thus $e_{i+1}-e_i=w_i-u_i$ for reference $u$,
and $\sum |e_i|\le K_e$. Subtract a median so zero occurs and the sum does
not increase, since moving away from a median increases at least as many
distances as it decreases. Let $l=-\min e_i$. Descent to $-l$ and return
with steps of size at most one imply $l^2\le K_e$ and
$$
 \sum_i (|e_i|-1)_+\ge (l-1)_+^2 .
$$
Indeed all intermediate magnitudes occur at least twice. Thus at most
$K_e$ boundaries are nonzero and at most $K_e-(l-1)_+^2$ runs of zeros
occur if there is a nonzero boundary. On zero boundaries target height is
at most $s(1+l)$. Put $b=y+\lceil s(1+l)\rceil$. In a run of zero
boundaries, a window needs **both** endpoint boundaries zero and all
intervening boundaries zero to certify a reference factor. Therefore at
most $b$ starts per run are unprotected. We obtain the safe bound
$$
 S\le K_e+(K_e-(l-1)_+^2)b+b+1.                                  \tag{12}
$$
If all boundaries vanish the same bound follows directly from factor
counting. The leading term is at most
$s\max_{0\le l\le\sqrt{K_e}} l(K_e-l^2)=2sK_e^{3/2}/(3\sqrt3)$ with
remainder $O((K_e+1)(y+1))$. This proves the second part of (3). The
estimate pays separately for depth and for the number of separated
changes.

Here are the first costs surviving (11) and (12) with $q=1$ and $y$
computed directly from (5). In (12) maximize over integers
$0\le l\le\lfloor\sqrt{K_e}\rfloor$. Scan costs from zero, without
assuming monotonicity. Each column gives a necessary condition
independently. The floor in §8 already excludes several rows.

| $S$ | $p$ | $y$ | Edits | Exchanges |
|---:|---:|---:|---:|---:|
|1539|971|19|36|60|
|13133|8286|23|141|384|
|23673|14936|27|196|591|
|24727|15601|29|199|592|
|74181|46803|29|373|1500|
|296724|187212|29|794|4514|
|125743|79335|33|496|2199|
|301994|190537|40|789|4150|

For comparison, a positive mechanical return with coprime totals has
reduced denominator $D$. Its $S$ distinct rotations yield at most $S-1$
different length-$(S-2)$ prefixes, so two agree up to the last two bits.
Those bits must be $01$ and $10$, by equal counts and distinctness. The
rotated numerators in §2 differ by $2^{S-2}$, since the last one moves one
place. Their common cancellation factor with the odd denominator $D$ is
therefore one. This also covers $S=2$.

### The initial growth interval in phase order

Here $m=1$, $a=S$, $\alpha=n/a$, $d=d_t$ and $nt\equiv1\bmod a$. The two
signs give the same distance. On the phase grid $\{i\alpha\}$ the one set
is a union of $d/2$ half-open arcs because the neighbor in this order is
shift $t$. Both bits occur. For the finite continued fraction
$\alpha=[0;c_1,\ldots,c_r]$ let $P_i/Q_i$ be its columns, $Q_0=1$,
$Q_r=a$, and $B=\sum_{i=1}^r c_i$. We use the elementary facts of §9,
including when the last digit is one.

On any $Q_i$ consecutive dates the phases differ from a translated full
grid of that size by less than $1/Q_{i+1}\le1/Q_i$ in one direction,
comparing slopes at offsets from zero to $Q_i-1$ (the final column is
exact). Thus any half-open arc of length $z$ receives within two of
$Q_i z$ visits by enlarging or shrinking one end by $1/Q_i$ and counting
grid points. The discrepancy for the one set is at most $d$. Decompose an
interval of length less than $a$ greedily into largest available
denominators, the finite Ostrowski decomposition. At most $c_{i+1}$ copies
of $Q_i$ are used because the remainder was below
$Q_{i+1}=c_{i+1}Q_i+Q_{i-1}$. Therefore $W\le sdB$ by a minimum-to-maximum
interval. Every length $y+\lceil W\rceil$ window sees a mismatch with
shift $t$ by distinctness. Counting the windows through each mismatch
gives
$$
 a\le d(y+1+sdB).                                                  \tag{13}
$$

We next prove a local refinement. Fix a nonfinal $Q=Q_i$, $N=Q_{i+1}$ with
$Q<a$. In any $N$ consecutive dates the number of disagreements with shift
$Q$ is at most $3d$. Indeed this shift moves phase at most $1/N$ in one
direction around the circle. A disagreement requires crossing one of the
$d$ boundaries. Each corresponding half-open arc receives at most three
visits by the $N$-grid bound. Cut at height zero. Dividing an initial
interval into blocks of length $Q$ and a remainder of length less than $Q$
gives, also on the periodic extension,
$$
 H_j\le s(dj/Q+Q),\qquad H_{j+Q}\le s(dj/Q+d+Q).
$$
If an agreement run starts at $j$ its length is at most $y+s(dj/Q+d+Q)$,
since the two distinct labels differ by a nonzero multiple of two to that
length in numerator units. Partition the first $N$ dates into agreement
runs followed by one mismatch each, with a possible last run, allowing
empties. With $U=y+1+s(d+Q)$, $V=sd/Q$, successive endpoints obey
$j'\le (1+V)j+U$. Starting at zero and summing the geometric progression
gives
$$
 \ln(1+NV/U)\le(3d+1)\ln(1+V)\le(3d+1)V.                          \tag{14}
$$

Here is the deduction of the exponents. The irrational slope
$\alpha_0=1/\lambda$ satisfies $|P-Q\alpha_0|\gg Q^{-c}$ for $Q\ge1$ by §9
applied to $Q\ln2-P\ln3$ when $P\le Q\le2P$. Outside this strip distance
from $\alpha_0$ gives the bound directly. For the principal or
intermediate directions, inversion prepends zero to the continued
fraction, so $Q_{i+1}\ll Q_i^c$ from the error formula for $\alpha_0$,
including a shortened last digit. Keep that digit even if it is one. The
preceding column then comes from the irrational continued fraction, and
shortening the digit can only decrease the next denominator. For an
arbitrary ceiling base $|\alpha-\alpha_0|<1/a$, so the same growth bound
holds whenever $Q_i\le c_1' a^{1/(c+1)}$ for a sufficiently small absolute
$c_1'>0$, by subtraction of $Q_i/a$ from the lower bound.

Use $F=a^{1/c}$ in the first case and $F=a^{1/(c+1)}$ in the second. It
suffices to consider $d^2\le F\lg a$ for large $a$. By (13) and
$y=O(\lg a)$ we have $B\gg a/d^2$. Every two columns at least double the
denominator, so some digit is $\gg a/(F(\lg a)^2)$, in particular at least
$a^{0.6}$ eventually in both cases. Let $Q,N$ be its neighboring
denominators as above. Then $Q\le a^{0.4}$, $N/Q\ge a^{0.6}$,
$U=O(a^{0.4})$, and $NV\ge a^{0.6}$. Equation (14) forces $d^2\gg Q\lg a$
for **every** digit at least $a^{0.6}$.

For principal and intermediate directions put $X_0=F/(\lg a)^{1/c}$. If
such a large digit occurs with $Q\ge X_0$, (14) suffices. Otherwise the
sum of digits at smaller $Q$ is $O(X_0^{c-1})$ by
$c_{i+1}\le Q_{i+1}/Q_i\ll Q_i^{c-1}$ and doubling every two indices. The
rest contribute $O(a^{0.6}\lg a)=o(X_0^{c-1})$. Thus (13) gives
$d^2\gg a/X_0^{c-1}=F(\lg a)^{1-1/c}$. In the general case take
$X_0=c_1' F$. The same alternative yields $d^2\gg F\lg a$ directly or
$d^2\gg a/F^{c-1}=F^2$. Taking square roots proves both phase bounds. The
proof of (14) requires a single copy.

## 7. Pooling denominators before counting words

In this section $r$ denotes a nonnegative integer and $n$ a local window
length. Fix $Q=2^r$ and keep $Q/2<q\le Q$ with $\epsilon\le\eta<1$. We
prove that their count is at most
$$
 2^{34}\frac{(Q^2/\epsilon)^h}{(1+\lg(Q^2/\epsilon))^{3/2}} .       \tag{15}
$$
Use any finite family of such laps. At a site put $a_i=1/x_i$ and
$$
 n_i=\lfloor\lg(Q^2 x_i)\rfloor\ge0,\qquad
 E_i=\left[a_i-\frac1{16}\sum_{k=0}^{n_i}
       \frac{a_{i+k}+a_{i+n_i-k}}{(1+k)^2}\right]_+ .
$$
Nonnegativity of the length follows from $x_i\ge1/q$. On one lap put
$P=\sum_{\rm odd}a_i$. The evens immediately preceding an odd label
contribute less than that label's reciprocal, by geometric summation. Thus
$\sum_{\rm all}a_i\le2P$. Dates $i+n_i$ are constant across an even step
and strictly increase at an odd step, with total increment $S$. Hence for
fixed $k$ the maps $i\mapsto i+k$ and $i\mapsto i+n_i-k$ are each
injective modulo $S$ on odd sources. Since $\sum_{k\ge0}(1+k)^{-2}\le2$ by
integration, $\sum_{\rm odd}E_i\ge P/2\ge(3\ln2/2)\eta>\eta$ by (5).

Thus it suffices to sum $E_i/\eta$ over odd sources. By (5),
$\eta\ge\delta\ge1/(3x_i)$, the first inequality from convexity of $2^u$
on $[0,1]$. With $R=Q^2/\epsilon$ and $n=n_i$ each summand is at most
$$
 \min(3,R2^{-n}).                                                 \tag{16}
$$
At each fixed $n$ a length-$n$ parity word occurs at most once across
these starts. Two such starts would lie in the half-open interval
$[2^n/Q^2,2^{n+1}/Q^2)$. Their cross product difference would have
magnitude strictly less than $2^n$ and be divisible by $2^n$ by §2.
Equality of fractions identifies the same site. This joint distinctness
pays for the weight below $1+h$.

When $n>2S$ count words with a marked start directly by summing $2^S$ over
$S<n/2$, giving less than $2^{1+n/2}$. Otherwise for $0\le t\le n$ put
$Y_t=\lambda J_t-t$ for the initial $t$ bits. The correction to $Y_t$ in
$\lg(x_{i+t}/x_i)$ is at most $2\eta<2$ since at most two laps are used.
If $E_i>0$ the individual debits imply
$$
 Y_t\ge-6-2\lg(1+\min(t,n-t)).                                    \tag{17}
$$

### Two elementary probability estimates

Take independent bits with probability $\kappa$ of one. Then $Y$ has
mean-zero increments of magnitude at most one and variance
$\lambda-1>1/2$. For $V=Y$ or $-Y$, $b\ge0$, $m\ge1$, we will use
$$
 \Pr(V_j\ge-b-2\lg(1+j),\ 1\le j\le m)\le10(b+25)/\sqrt m.          \tag{18}
$$
First use the constant lower boundary $-b$, stopping at the first strict
lower crossing, the first value at least $\sqrt m$, or time $m$, whichever
comes first. For either boundary the resulting $T$ satisfies
$\mathbb E V_T=0$, $\mathbb E V_T^2=(\lambda-1)\mathbb E T$. Expand the
stopped sum using indicators of reaching a step, which depend only on
earlier increments. The linear and cross terms vanish by independence and
centering, and the square terms give the formula. With constant boundary
the positive and negative parts have equal expectation at most $b+1$. For
$b\le\sqrt m$ both have maximum at most $2\sqrt m$, so
$\mathbb E T\le8\sqrt m(b+1)$. Survival requires upper exit or $T=m$,
hence has probability at most $9(b+1)/\sqrt m$ by the two expectation
bounds. This holds trivially for larger $b$.

For the moving boundary, reaching $2^l$, $l\ge1$, requires surviving
$2^l-1$ steps with constant boundary $-b-2l$. Therefore
$\Pr(T\ge 2^l)\le13(b+1+2l)2^{-l/2}$. Use
$\lg(1+T)\le\sum_{l\ge0}1_{T\ge2^l}$. The expected negative part is at
most
$$
 b+1+2\left(16+\frac{13}{256}\sum_{r\ge0}(b+33+2r)(3/4)^r\right)
 \le2b+50 .
$$
For $m<4096$ or $b>\sqrt m/8$ the bound (18) exceeds one. Otherwise the
negative part is bounded by $0.55\sqrt m$ since $2\lg(4097)<26$ and
$\lg(1+x)/\sqrt x$ decreases thereafter by differentiation. The positive
part is at most $1.02\sqrt m$. Thus $\mathbb E T\le2(1.57)\sqrt m(2b+50)$.
Bounding the upper exit probability by $(2b+50)/\sqrt m$ and adding
$\mathbb E T/m$ gives (18).

The maximum probability of any sum of $m$ bits is at most $2/\sqrt m$.
Generate each bit using a fair bit with probability $p_0=2(1-\kappa)>2/3$,
forcing a one otherwise. Given the number $N$ of fair bits the maximum is
at most $\sqrt{2/(N+1)}$. For $N=2l$ the central probability is
$\prod_{j=1}^l(1-1/(2j))\le(l+1)^{-1/2}$ by summing logarithms and
integrating the harmonic sum, and one more fair bit cannot increase the
maximum. Use the mean-square bound for the average and
$\mathbb E(1/(N+1))\le1/((m+1)p_0)$ by integrating $(1-p_0+p_0 x)^m$ from
zero to one.

### Applying the two ends and summing

The log bounds of §9 give $0.63092<\kappa<0.6310$, $0.94<h<0.95$,
$2/5<\tau=\lg(\kappa/(1-\kappa))/\lambda<1/2$. For entropy use its
negative derivative above $1/2$ and compare integer powers at the rational
endpoints. For the odds compare with $3^{2/5},3^{1/2}$.

Place $Y_n$ in $[-6+l,-6+l+1)$, $l\ge0$ an integer. For $n\ge9$ put
$m=\lfloor n/3\rfloor\ge(n+1)/4$. The first $m$ steps must pass (18) with
$b=6$. The reversed last $m$ with negated increments, $Y_{n-j}-Y_n$, must
pass with $b=l+1$ by (17). They use disjoint bits. Given both pieces,
possible middle sums are spaced by $\lambda>1$, so the chance to land in
this interval is at most $4/\sqrt{n+1}$. Hence the interval and (17) have
joint probability at most
$$
 400\cdot4\cdot31(l+26)(n+1)^{-3/2}.
$$
Each word has probability $2^{-hn}2^{\tau Y_n}$ by multiplication, so
inversion costs at most $2^{hn}8(4/5)^l$. Now
$\sum_{l\ge0}(l+26)(4/5)^l=150$ by the geometric series and
differentiation. The count at $n$ including short laps is at most
$$
 2^{26}2^{hn}(n+1)^{-3/2}.
$$
Indeed $400\cdot4\cdot31\cdot8\cdot150+2^{12}<2^{26}$ and
$2^{1+n/2}(n+1)^{3/2}\le2^{12+hn}$ (through 16 use $2(17)^{3/2}<2^{12}$,
thereafter the ratio decreases). For $n<9$ the bound holds by counting all
$2^n$ words once.

Put $L=\lfloor\lg R\rfloor$. For $n\le L$ the ratio $(1+\lg R)/(1+n)$ is
bounded by $2+L-n$, and for $n>L$ it is at most one. Summing (16) against
the count and dividing by $2^{26}R^h/(1+\lg R)^{3/2}$ costs at most
$$
 3\sum_{j\ge0}(2+j)^2(11/20)^j+\sum_{j\ge0}(30/31)^j
 <2^8.
$$
Here $j=L-n$ or $j=n-L-1$ respectively, $2^{-h}<11/20$, $2^{h-1}<30/31$.
This proves (15) by taking suprema over finite families.

For weights $q^{-v}$ with $v=2,1+h,2h$ use $q^{-v}\le4Q^{-v}$. For the
first two use $(A+2r)^{-3/2}\le A^{-3/2}$ and sum the respective geometric
factors with ratios less than $15/16,30/31$. For $v=2h$ use
$$
 \sum_{r\ge0}(A+2r)^{-3/2}\le A^{-3/2}+A^{-1/2}\le2 A^{-1/2}
$$
by integration. This gives (4).

### Phase variation with several copies

Here we return to the notation of §6, allowing $m\ge1$, with $B$ formed
from $n/a$ as there. For a shift by $t$ or $a-t$ with $nt\equiv1\bmod a$,
put $T$ equal to the smaller mismatch count and $d_a$ equal to the
mismatch count at $a$ (zero for $m=1$). Then $W\le s(BT/m+md_a/8)$. Indeed
the counts $C_r$ of ones in the fibers $ni\bmod a=r$ have total cyclic
variation at most $T$, since either shift pairs adjacent fibers. In a time
interval of length $0\le v\le S$, write $k_r$ for the counts in those fibers. By the
arc discrepancy proof of §6, sums of $k_r-v/a$ over phase intervals are
bounded by $2B$ in magnitude, removing complete blocks of $a$ first. Their
partial sums thus have range at most $2B$. Center these partial sums at
the midpoint of the range and telescope against the differences of $C_r$
to bound $|\sum_r(k_r-v/a)C_r/m|\le BT/m$. Within a fiber the actual one
count differs from $k_r C_r/m$ by at most $k_r(m-k_r)/m\le m/4$, by
bounding the count by $\min(k_r,C_r)$ and applying the same bound to
zeros. Only mixed fibers contribute and each gives at least two mismatches
at shift $a$. Multiply the total discrepancy by $s$ on the
minimum-to-maximum interval.
