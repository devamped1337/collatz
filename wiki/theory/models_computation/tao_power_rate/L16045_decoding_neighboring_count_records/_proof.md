---
name: theory/models_computation/tao_power_rate/L16045_decoding_neighboring_count_records/_proof
desc: |
  Average the digit deficit over possible changes of the
  gap. Remove residues before the next observation. Decode
  parity blocks from two records and count preimages at
  record lows for the last two observations.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16045_decoding_neighboring_count_records/_proof

***

Use the [notation of L16045](_index.md). The first four
sections use only fair pair inputs. The final section uses
the arithmetic hypothesis.

## 1. Removing a residue

For a word of length $l$ with ones at $a_1<\cdots<a_j$
numbered from zero, the map on its cylinder is
$$
 T^l u=3^j2^{-l}u+U,\qquad
 2^lU=\sum_{i=1}^j3^{j-i}2^{a_i}.
 \tag{1}
$$
Thus $0\le U<3^j$, and $2^lU\le3^l-2^l$ by taking
every step odd. At fixed $j$ the numerator determines the
word by successively removing the term of least binary valuation.
Each word fixes one input modulo $2^l$, since changing the
next bit changes the next parity by the odd slope.

Take $3^dz+I,z$ on common fair bits with counts $p_i$ starting
at $d,0$. Write the sites after $l$ steps as
$3^{p_i}2^{-l}z+C_i$. The state $s=(A,g,J)$ gives the upper
index in count order, gap, and integral intercept. It is known
from the prefix by slope cancellation. Each site is affine in
the unread quotient with odd slope. Hence either row has
fresh fair parities, and the joint word law from a prefix
depends only on $s$. Use
$$
 Z=\sqrt{|J|/(1+3^g)},\qquad
 \mathbb E(Z'\mid s)\le\kappa Z+1,\quad\kappa<1,
 \tag{2}
$$
from [[theory/models_computation/tao_power_rate/L15406_growth_of_the_affine_coalescence_metric/_proof|L15406, part 1]].
The signed count gap is a martingale with steps bounded by one.

Fix $0\le e<b$. At length $l$ retain $\Xi_l$ consisting of
both counts, the state, and $C_A\bmod 3^{p_A+e}$.
All reductions of dyadics use the inverse of two. Let $R_l$
be the squared absolute conditional mean given $\Xi_l$ of
$\omega$ raised to the next trit, where $\omega=\exp(2\pi i/3)$.
The other row gives equivalent data and the same squared
bias. Indeed $C_A=3^gC_{3-A}+J$, so the residues determine
each other, and the next digits differ by a known translation.
The mean of $R_l$ cannot increase. Reveal one more parity
pair. Its conditional law only uses the state. Updating a
constant to $(3^a C+a)/2$ for parity $a$ determines the known
digits at their new length and acts on the unknown digit
by multiplication by $2^{-1}$ plus a known carry. Conditional
averaging after forgetting the extra data cannot increase
the mean square.

We strengthen the range of `lem_two_track_digit_round` in
`paper/parts/p07_machinery/two_paths_common_bits.tex`.
Write $t=\lfloor n/100\rfloor$, $r=\lfloor n/2\rfloor$.
For a sufficiently small absolute $\eta>0$, whenever
$d+b+\log(2+|I|)\le\eta n$, we claim, for every fixed $P_0>0$,
$$
 \mathbb E R_n\ll_{P_0} n^{-1/16}\mathbb E R_t+n^{-P_0}.
 \tag{3}
$$

**Last block.** Take $r$ fresh steps from state $s$.
Let $q_i,U_i$ be the additional counts and word offsets
in (1) and $s'=(A',g',J')$ the new state. Let $F_i(s,k)$
be the expected squared bias of the trit of $U_i$ of place
value $3^{q_i+k}$ given both counts, $s'$, and the lower
$q_i+k$ digits, weighted inside the expectation by
$\mathbf1_{\{A'=i\}}$. For $g\le t/4$, $Z\le n^{1/16}$,
$$
                  \sum_{0\le k\le r/10}F_i(s,k)\ll\log n .
 \tag{4}
$$
To see this, put $a=\lceil r/\theta\rceil$ and retain
$D=(q_1,q_2,A',\lfloor J'/3^{g'}\rfloor)$.
These data and $\lfloor2^r U_i/3^a\rfloor$ have entropy
$O(\log n)$ in bits. Indeed the former quotient has absolute
value at most $1+2(Z')^2$, with $\mathbb E Z'\ll1$ by (2)
after $r$ steps. The latter lies between zero and $U_i$,
of mean $r/4$ by the offset recursion. An integer $V$ with
polynomial square-root moment has logarithmic entropy by
comparison with probabilities proportional to $(1+|V|)^{-2}$
and Jensen's inequality.

The low $a$ trits of $U_i$, this last quotient, and $D$
determine its word by (1), of entropy $r$. Thus the sum
of the entropy deficits of these trits relative to $\theta$,
each given $D$ and all previous trits, is $O(\log n)$ by
the chain rule. On $A'=i$, $q_{3-i}\ge g$, $q_i\le0.53r$,
we have $g'\le q_i$ and $J'\equiv U_i\bmod 3^{g'}$
by using integral starting sites. The retained digits and
$D$ therefore give the full state. The distinct positions
$q_i+k+1$ are at most $a$ since $0.63<1/\theta$. They can
be selected separately for each $D$, as all deficits are
nonnegative. For trit probabilities $p_j$ the squared bias
is $\frac32\sum_j(p_j-1/3)^2$, bounded by $3\ln 2$ times
the deficit by Taylor's inequality for $x\ln x$ on $[0,1]$.
The omitted count tails cost $O(r\exp(-c r))$ by the
marginal fair laws. This proves (4).

**Middle length.** Insert $u$ steps between the first $t$
and last $r$, with $t\le u\le2t$. Then
$$
 \mathbb E R_n\le
 \sum_i\mathbb E\big[R_t F_i(s_{t+u},p_i(t+u)+e)\big].
 \tag{5}
$$
Indeed reveal $\Xi_t$, the middle words, and the conditioning
data of the last block for its final upper row $i$. With
middle count $j_i$ and offset $U_i^*$ the full constant is
$$
 3^{q_i+j_i}2^{-r-u}C_i(t)+3^{q_i}2^{-r}U_i^*+U_i.
$$
These data determine the low digits and carry. The two
remaining trits add, the first multiplied by a unit, and
are conditionally independent by the state restart. Thus
the squared biases multiply. Forget the extra data and
use monotonicity from $t+u+r$ to $n$.

Choose $\eta<10^{-4}$ so small that $\kappa^t 2^{\eta n}\ll1$.
At $t$ discard $Z>2^{n^{3/4}}$ and deviations of the signed
gap from its starting value by more than $n^{3/4}$. By (2)
and binomial tails this costs $O_{P_0}(n^{-P_0})$.
Given retained $\Xi_t$, at $t+u$ require $Z\le n^{1/16}$,
signed gap change since $t$ at most $n^{3/4}$ in magnitude,
and both middle counts at least $u/4$. Conditional failure
costs $O(n^{-1/16})$ by (2) and the same tails. In (5)
this cost multiplies $R_t$.

There are now $O(n^{3/4})$ possible absolute gaps $g$,
even for $d$ linear in $n$, and $g\le d+2n^{3/4}<t/4$
eventually. Also $k=p_i(t+u)+e\le d+b+3t\le r/10$.
Fix $i,k$ and a state $(A,g,J)$ at $t+u$. The middle count
of $A$ is fixed independently of $u$, namely
$$
                  j_A=k-e+g\mathbf1_{\{A\ne i\}}-p_A(t).
$$
Since $j_A\ge g$, the middle offset on $A$ is congruent to
$J$ modulo $3^g$. Summing probabilities over $u$ costs at
most twice the mass of this residue for the random sum
$$
 \sum_{\ell=1}^{g} 3^{\ell-1}2^{-H_1-\cdots-H_\ell},
 \qquad \Pr(H_i=h)=2^{-h}\quad(h\ge1)
$$
with independent gaps, including the empty sum at $g=0$.
In fact read the $j_A$ ones backwards, including trailing
zeros in the first gap. Only the first $g$ gaps occur
modulo $3^g$. Summing the remaining gaps costs one and the
leading zeros cost $\sum_{j\ge0}2^{-j}=2$. The residue
mass is independent of $k$. Each residue has $O(n^{1/8})$
possible lifts $J$ by the bound on $Z$. Average (5) over
$u$, summing (4) over $k$ before the lifts and gaps. The
factor is $O(n^{-1+3/4+1/8}\log n)=O(n^{-1/16})$, giving (3).

Iterate (3) a fixed $a>32(p+2)$ times with $P_0>2(p+2)$
and $c_p\le\eta\,200^{-a}$. All round hypotheses hold
eventually and $\mathbb E R_n\ll_p n^{-2(p+2)}$.
For $z$ prescribed modulo $3^e$ the low $n$ bits are fair
up to $O(3^b2^{-n})$ in variation. On each word the second
site is uniform on its scaled interval in one class modulo
$3^{p_2(n)+e}$, with residue
$C_2(n)+3^{p_2(n)}2^{-n}z$ there. Dropping the translation
$C_2(n)$ of the interval costs the same error by (1).
Specifying another initial trit selects one of three lifts
by the next trit of $C_2(n)$ plus a known shift. Uniform
lifts recover the old law to the same endpoint error since
the class sizes differ by at most one. The mean variation
from uniform is $O(\sqrt{\mathbb E R_n})$ by the trit formula
and Cauchy–Schwarz. The state gives the first site from
the second even when division by $3^g$ is needed, since
the lower digits ensure divisibility. Sum over $e<b$.
This proves the residue estimate.

## 2. A comparison on the whole list

The [[theory/models_computation/tao_power_rate/L15410_oriented_splits_and_lifetimes/_proof|fair pair result of L15410]]
gives the survival asymptotic and, on survival through $m$,
convergence of the signed gap divided by $\sqrt{N/2}$ in
time units $N$ to a randomly signed Brownian meander of
duration one. Use linear interpolation and constant extension
to one. The survival bound at any earlier $t$ is
$O((1+t)^{-1/2})$.

Let $q\ge\sqrt B$ be the least spacing,
$Q=\min(\lfloor q/3\rfloor,\lfloor B^{3/4}\rfloor)$, and
$u=\lfloor c_{10}Q/10\rfloor$ with $c_{10}<1$ from §1.
We may sample on $XJ$ for any fixed nondegenerate interval
$J\subset[1,2)$. At each fair prefix use a new experiment.
Draw the site of smaller count uniformly on the integers of
its exact image interval (1), taking the original shift
zero or one into account, and obtain the other site by the
intercept. At ties use the prescribed ordering. Earlier
records are fixed. This comparison of experiments does not
assert uniformity conditional on a true integer prefix.

Stop on the fair tree if a centered count exceeds $B^{0.54}$
in absolute value, if $Z>B^6$, or if the gap exceeds
$\delta Q$, with $\delta>0$ small enough below. Until $m$
the first two stops cost $o(B^{-1/2})$ by binomial tails
and (2). The last costs
$$
             O(B^{-1/2}\exp(-cQ^2/B)).
 \tag{6}
$$
Indeed divide the time interval at $\lfloor m/2^j\rfloor$
down to zero. To reach that gap one block must have a maximal
displacement from its beginning exceeding
$\delta Q(1-2^{-1/4})2^{-j/4}$. Absorption is permanent, so
multiply the chance $O(2^{j/2}/\sqrt B)$ of survival at the
left endpoint by the conditional bounded-step martingale tail
$2\exp(-cQ^2 2^{j/2}/B)$. Sum using $Q\gg\sqrt B$.

On retained nodes both image intervals have log lengths
$B-t+\theta J_t+\log |J|\ge B^{0.98}/2$, and their left
endpoints are at least their lengths. If more than $u$
dates remain to the next observation, read one bit. Otherwise
read through the observation. For a block of length $l\le u$
the low bits of the current lower integer match the fair
ones with variation error $O(2^{l-B^{0.98}/2})$. They
specify a unique fair continuation of the common bits by
the odd slope. They determine both new counts and the
intercept. The new lower site runs on its image interval
in one class modulo $3^a$, where $a$ is the increase in
the minimum count, since the progression step $2^l$ maps
to $3^a$. This holds also at a change of order.

If the block ends short of the observation, $a\le1$ and
there are at least $u$ dates left. Erase this residue by
§1 with delay $u$. At an observation save its record first,
then use delay $Q$ for $a\le u$. On retained children
$g+\log(2+|I|)\le(1+\theta)\delta Q+O(\log B)$, so a fixed
sufficiently small $\delta$ works for both choices. Discard
children violating a stop along the block at their fair cost.
Each erasure preserves the law of any later requested test
determined by sites and counts at the delay, up to the stated
error. In particular all later observations qualify. At $m$
we may keep just the records or also labels and visits after
$m+Q$ with the elapsed clocks. Fixed exceptional sites for
labels cannot be reached during a delay by $Tz\ge z/2$.
At any intermediate comparison past labels are transported
by the recorded count on that row.

Telescoping these changes along the fair tree for arbitrary
tests bounded by one gives error (6) plus $o_J(B^{-1/2})$,
since $Bu^{-10}=o(B^{-1/2})$. With just $0,m$ this gives
the integer survival probability, including on each $XJ$.
After conditioning, (6) proves the upper grid estimate.
For later use, errors due to cuts can be paid once across
a fixed partition into intervals $J$, since their fair law
is common and each error has weight $|J|+O(1/X)$.

## 3. Recovering parity blocks and sites

For records $l$ steps apart with the same upper row and
final gap $g'\ge l$, let $g,I,I'$ be the initial gap and
the two intercepts. With counts gained $k,j$ on the upper
and lower rows, write $P_U,P_L$ for the respective numerators
in (1). Then
$$
 2^l I'=3^k I+P_U-3^{g'}P_L.
$$
Thus $P_U$ is the least nonnegative residue of $2^l I'-3^k I$
modulo $3^l$. The starting sites satisfy
$$
 Y\equiv-3^{-k}P_U\bmod 2^l,\qquad
 y\equiv3^{-g}(Y-I)\bmod 2^l .
 \tag{7}
$$
These residues determine the two words. Consecutive recovered
blocks concatenate, and (1) converts each concatenated word
to the initial site modulo two raised to its length.

For a grid with maximum spacing $q'\le D\sqrt B$ let $t_0,t_1$
be the first and last dates in $[N/4,3N/4]$. Take the grid
event $G$ that the upper row stays the same on these dates
and all grid dates between, with all those gaps at least $q'$.
Then $t_1-t_0>2B$ eventually. Both sites at $t_0$ are below
$2^{1.8B}$ by $Tz+1\le3(z+1)/2$ and $t_0=N/4+O_D(\sqrt B)$.
Hence (7) determines both sites exactly. On fair bits each
such record list has probability at most $2^{-(t_1-t_0)}$,
since it specifies that many consecutive parities on the
first row. Only $X+2$ lists at most can occur on integers.
Even after conditioning on fair survival the mass on $G$
of these realizable lists tends to zero.

To transfer the signed meander to the integer paths use §2
on an auxiliary grid of spacings comparable to $B^{0.6}$.
On either experiment the maximal centered count increment
inside any grid interval is at most $B^{0.4}$ outside
$o(B^{-1/2})$ probability. For the integer assertion, on
a single row apply §2 with identical rows, cutting only
at count deviations. To compare counts at $a,a+l$ where
$l=O(B^{0.6})$, pass one bit at a time until within
$\lceil B^{0.6}\rceil$ of $a$ and read straight through
$a+l$. Use delay $\lfloor B^{0.6}\rfloor$ with $p$ as
large as desired for the preceding one-bit erasures.
The last block needs no erasure and fits inside the
available length. Thus the two-count law has error smaller
than any fixed inverse power, giving the assertion by a
binomial bound and union over dates. This also gives
$|J_t-t/2|\le B^{0.54}$ through $m$ on both integer rows
outside a negligible event.

The meander has positive minimum on $[1/4,3/4]$ almost
surely. Its chance of minimum greater than $2D+1$ there
is at least $c\exp(-CD^2)$. In the reciprocal terminal
radius representation in L15410, “The conditional Brownian
path”, put the first Brownian coordinate between $2D+3$
and $2D+4$ at $1/4$ and the others within one of zero.
Require all subsequent increments from that date to stay
within one in each coordinate. The Gaussian and fixed
interval probabilities give this order even after the
weight, which costs at most a factor $O(1+D)$. These
open events force $G$ for large $B$. For $q'=o(\sqrt B)$
let the minimum threshold decrease to zero. Taking the
event of realizable lists on $G$ proves both lower bounds.

## 4. Near the first descent to a small height

Write $w_i(t)=B-t+\theta J_t(x+i)$ for $i=0,1$. Given $A$,
both heights at $m$ are $B^{0.98}+O(B^{0.54})$ with high
probability, and $g_m\ge B^{0.495}$ with high probability
by the meander endpoint law. We verify that up to the
first crossing in the statement the centered count increments
from $m$ are $O(B^{0.49}\sqrt{\ln B})$ on both rows.

For one row consider any new minimum $w=w_i(t)$ through
$2N$ with $h/3<w\le2B^{0.98}$. At that date the additive
offset in (1) is
$$
 \frac13\sum_{j<t,\ T^j(x+i)\ {\rm odd}} 2^{w_i(t)-w_i(j)}
 \le t/3 .
$$
At fixed $t,J_t$ the site therefore ranges over an interval
of length $O(2^w)$, and any given site permits at most
$1+O(BX2^{-w})$ original integers by the same formula.
Thus a proportion $p$ of residues modulo $2^l$ for
$l=\lfloor w/3\rfloor$ costs $O(Bp)$ unconditionally at
this date and count. Apply the fair binomial tails to all
prefixes through $l$ to bound their centered increments
by $C\sqrt{w\ln B}$. A union over both rows, dates, counts,
and lengths costs $O(B^{-4})$ for a large enough $C$.
This argument avoids any uniformity assumption at a
random minimum.

Start at the first crossing of $2B^{0.98}$, before $m$
and within $O(B^{0.98})$ of $N$ on the good event of §3.
Within the next $l$ steps the height reaches
$\max(h/3,(1-\gamma/4)w)$ or below because
$\sqrt{w\ln B}=o(w)$ uniformly here. Restart at its first
such crossing. These blocks have total length $O(B^{0.98})$
and hence stay within $2N$. Their error bounds sum by
geometric decay to $O(B^{0.49}\sqrt{\ln B})$, also for
partial blocks. Subtract the increment through $m$.
This proves the asserted bound and $s/N\to1$.

The gap at $s$ still exceeds $B^{0.495}/2$ with high
probability, so its sign persists for $h$ more steps and
the final gap exceeds $h$. The smaller-count row at $s$
has a new minimum, since through $m$ all heights exceed
$B^{0.98}/2$. Its site is below $3\cdot2^{h/3}+s/3<2^{h/2}$.
Recover it by (7) and then recover the upper site by $I_s$.
Extending the relation instead with $h$ fresh fair low bits
would give a uniform residue for the smaller site by (7).
Its chance of lying below $2^{h/2}$ is at most
$2^{-h/2}+2^{-h}$.

The identity $R^{J_t(y)}(y)=2^tT^t y$ follows one parity
at a time. Also $R(2^l z)=2^l R(z)$. Thus from the two
sites and counts one can read every later $b_j$ at or after
the respective count. At $t_0$ both counts are below $N-3$,
and at $s$ they are $N/2+o(N)$ with high probability.
This proves the decoding claims for $P$.

## 5. Labels and prediction

Use the stated Subspace Theorem hypothesis here. In §2
condition first on a fixed real interval $J$ for $x/X$.
On fair survival discard $g_m$ outside
$[B^{0.495},B^{0.51}]$ or $Z_m>B^6$ at relative cost $o(1)$.
This follows from the meander law and (2). The smaller
log scale $v=B-m+\theta\min J_m$ satisfies $v\sim B^{0.98}$.
Dropping the displacement of its real image interval from
$2^v J$ has negligible cost. Indeed the displacement is the
word offset plus at most $2^{v-B}$ and the mean word offset
is $m/4$, so we may impose offset $\le B^6$ on each row.
Redraw $I_m$ uniformly on the integers in $[0,3^{g_m})$.
For a fixed redraw the two upper sites differ by an integer
of log size $O(B^{0.51})$ and the old upper site has odd
slope in the lower integer. Its first $\lfloor v/4\rfloor$
bits are uniform to exponentially small error. By L14135
with initial gap zero the upper records then agree except
at cost $O(\sqrt{B^{0.51}/v})=o(1)$, uniformly. No bounded
site is reached through this delay. Thus the labels with
their elapsed counts are preserved at that cost.

The new sites have the law of
$\lfloor2^v z\rfloor,\lfloor2^{v+\theta g_m}z\rfloor$
for uniform real $z\in J$, up to negligible endpoint error.
Apply [[theory/models_computation/tao_power_rate/L15409_permanent_disagreement_at_all_shifts/phases|L15409, Two phases]]
with displacement zero. Indeed $g_m/\sqrt v\to\infty$
and $g_m\le3v^{0.61}$. Expand indicators on each permutation
orbit in finite characters, functions satisfying
$f(y)=\beta^{y\bmod2} f(Ty)$ above a cutoff for a root of
unity $\beta$. Their natural means exist and vanish for
nontrivial phase. Thus $\nu$ exists and is permutation
invariant. The centered product estimate gives
$\nu\otimes\nu+o(1)$ uniformly over these histories, also
after applying the inverse permutations for the known
counts. This proves the label comparison. It holds jointly
with any fixed interval partition of $x/X$, the comparison
variable being independent uniform on $[1,2)$ before
partitioning. The cut cost was counted once in §2.

We give details for passing from finitely many labels to
$P$. Under $A$ with arbitrarily high fixed probability both
rows visit a fixed $[1,K]$ before odd count $3N/4$.
Use §2 with just $0,m$ and test for visits after
$m+\lfloor B^{0.98}/3\rfloor$, later than both delays.
Apply the redraw above and
[[theory/models_computation/tao_power_rate/L15409_permanent_disagreement_at_all_shifts/restart|L15409, Offsets and bounded visits]]
on each marginal with $J=[1,2)$. The visit times from
restart are asymptotic to $v/\gamma$ within the prescribed
exception probability, and $J_m=m/2+O(B^{0.54})$.
This gives the assertion, since $v=o(N)$.

Fix this $K$. Among the finitely many futures of sites
through $K$, periodic ones enter a cycle after bounded
time. For each such cycle keep the index of the first
cyclic odd site minus the number of odd departures to it,
modulo the number of odd sites on the cycle, indexed in
orbit order. At large odd date $j$ the cyclic bit is then
known by adding $j$ to this index. This follows from the
lift identity since powers of two do not change the bit.
For escaping paths keep the first site in $[1,K]$ or a miss
symbol. Use a separate symbol for all other cycles. These
are jointly finite labels of the specified permutation form.

On escape the accumulated correction to $\log y+j\theta$
in $\log R^j(y)$ sums $\log(1+1/(3u))$ over the first $j$
odd sites $u$. The total contribution of sites above $K$
is $O(K^{-\eta})$ for some absolute $\eta>0$. In a dyadic
band $[2^l,2^{l+1})$ the sites with more than $0.6l$ odd
departures in the next $l$ steps number $O(2^{(1-\eta)l})$
by parity coding. The rest have distinct images after $l$
steps, all $O(3^{0.6l})$ by (1), and $0.6\theta<1$.
Sum after division by $2^l$. Hence the whole correction can
be replaced by that from the first bounded visit onward,
with this error. At dates $N-3$ through $N$ the unaccumulated
tail there tends to zero uniformly for the finite list of
escaping futures with a timely visit.

Use these corrections and $\log x=B+\log(x/X)$ for both
rows, losing another $O(1/X)$ in the second argument.
For each label and each of the four floors, the forbidden
angle intervals within the correction error of an integer
have length $O(K^{-\eta})+o(1)$. On the grid $0,m$ the
label comparison with the angle partition shows the same
order for the total probability, after summing with the
label masses. Moving intervals are allowed by first taking
a fixed fine partition, then decreasing its mesh at fixed
$K$. For the larger grid use this same approximation
error in the actual sample. Apply the joint label comparison
there to the resulting function of labels and angle cells,
refining for fixed $K$ before increasing $K$. This compares
the joint law with fair records times the model product law
at cost in upper limit $O(\exp(-cD^2))$. Taking the marginal
and using the triangle inequality gives the stated comparison
with the actual product law. Since $|P|\le1$ by $3y<R(y)\le4y$,
testing with $P$ times the centered conditional mean proves
the variance upper bound.

Finally write $\rho$ for the density reaching one. If any
start misses, $0<\rho<1$ by L13795 at one and at an odd
miss prime to three, obtained from any miss by removing
twos and taking one further odd step if necessary. In the
limiting independent label comparison on $0,m$, two hits
give $P=0$ with limiting probability at least $\rho^2$.
A hit against a miss gives $P=1$ with probability bounded
below by an absolute constant on that choice of types.
Indeed the hit bits vanish. On escape the two miss bits
are both one on an angle arc of length
$3(2-\theta)-1>0$, since the bit tests fractional part
below $2-\theta$ and the shift is $2\theta\bmod1$.
The angle density is at least $\ln2$. On another cycle
the mean bit is at least $2-\log(3+1/7)>1/3$, by telescoping
real and rounded increments around the odd lap and since
$1,3,5$ reach one. No two successive ones occur because
two real increments total more than three. Thus on uniform
phase the chance of ones two apart is at least three times
this mean minus one, by counting ones in a triple. All
bounds survive the finite-label truncation. If every start
hits, timely visits instead give $P\to0$ in probability.

Along any subsequence of convergence of the conditional
law of $P$, the auxiliary grid of §3 and the product upper
bound make the scaled gap path jointly converge with $P$
to independent limits. Use the same open minimum test as
in §3 together with $P=1$. This gives lower probability
$\gg \rho(1-\rho)\exp(-CD^2)$ on $G$ with $P=1$.
There the conditional mean given the grid equals one,
while the overall mean is at most $1-\rho^2+o(1)$.
This proves the lower variance bound.
