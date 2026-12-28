---
name: theory/models_computation/tao_power_rate/L16001_arc_energies/_proof
desc: |
  Compress long prediction runs into rational vectors, then
  compare their valuations. Localize the parity series and
  count the prefixes sharing an endpoint. Select inverse
  rows to recover all cycle phases.
tags: []
sources:
  - "Evertse and Ferretti, A further improvement of the Quantitative Subspace Theorem, Annals of Mathematics 177 (2013), 513-590, Theorem 3.1"
created: 2026-12-27T06:32:15Z
updated: 2026-12-27T06:32:15Z
---

# theory/models_computation/tao_power_rate/L16001_arc_energies/_proof

***

## 1. Dates and losses

Starts are positive integers unless a different domain is specified. The
native shortcut is $Tx=x/2$ for even $x$, $Tx=(3x+1)/2$ otherwise. On the
odd sites $X$ put
$$
 g(x)=v_2(3x+1),\qquad Sx=(3x+1)/2^{g(x)},\qquad
 d(x)=3/2^{g(x)},\qquad \alpha_x=3x/(3x+1).
$$
A repetition means eventual periodicity. Otherwise each finite set is
eventually left forever, which we call escape. The two clocks give the same
alternatives since the halving strings end at their minima. L526 (only the
odd cycle at 1) and L529 (no escape) are both open.

Write $\log=\log_2$, use $\ln$ for natural logs and $dm=d\theta/(2\pi)$ on
the circle. For an odd pin $p\le R$ write $x_i=S^ip,\ G_i=\sum_{j<i}g(x_j),\ a_i=\prod_{j<i}\alpha_{x_j}$, and $\tau=\min\{i:x_i>R\}$, possibly infinite.
Define
$$
 F_{p,R}(z)=\sum_{i<\tau}a_i z^{G_i},\qquad J_E(F)=\int_E |F|^2\,dm .
$$
Write $F_p$ for the unrestricted series in the disk. On a bounded path it is
rational with eventual denominator $1-a_C z^{G_C}$ for the loss and duration
of one lap, with $0<a_C<1$. It then equals $F_{p,R}$ for all large cuts.

## 2. Law checks and edited examples

For any finite list of departures, including crossings, test positive odd
integer sources and targets, positive integral delays, exactly one departure
per prescribed source, and
$$
 \sum_{(x,y,g)} 2^{-g}(2^gy-3x-1)^2=0.
$$
Each summand must vanish. Oddness then forces the exact valuation and
target. For a rational control test the rational identity separately from the
integer lattice requirement. For comparison
keep the native loss at the source even when editing an edge. We first check
which information survives changes to the law. In a finite open matrix with
columns $w_x z^{g_x}e_y$ (crossings dropped), expansion of $\det(I-M)$
selects vertex-disjoint circuits, with one minus sign per circuit. Thus a
deterministic lap contributes $1-z^G\prod w_x$. This algebra tests pole
conventions without assuming the law.

| Control | Odd lengths and shortcut durations, or departure data | Consequence |
|---|---|---|
| $3x-1$ from $1,5,17$ | $(1,1),(2,3),(7,11)$ | residual $-2$, slope factors $3/2,9/8,2187/2048$ |
| $3x+5$ from 19 | $(3,5)$ | residual 4, slope $27/32$ |
| $3x+7$ from 5 | $(2,4)$ | residual 6 even with mod-six agreement, slope $9/16$ |
| rationals $1/17,19/5$ | $(2,7),(3,5)$ | rational law passes, numerator offsets 17 and 5, wrong lattice |
| $5x+1$ from $1,13,17$ | $(2,5),(3,7),(3,7)$ | residual $2x$, only 200 odd steps checked from 7 |
| 445 | native $167,3$, extra $83,4$ and $41,5$ | extra residuals $-8,-24$, branching |
| $T_M,\ M=10^{12}+3$ | native 77 odd steps and 162 shortcuts to 1 | trap at delay one gives residual $-M-1$ |

For the rational rows the denominators stay fixed by coprimality. With both
extra edges added at 445, follow each to its first return using the ordinary
rule elsewhere. The two relaxed laps have 17 departures and duration 27
each, share 445 and have union of size 19 with 20 edges. The slope
determinant there is $1-2(3^{17}/2^{27})z^{27}$. No old circuit uses $M$, so
the trap adds the factor $1-w_Mz$ at cuts containing $M$. Every deterministic bounded control has
the stable loss response above and therefore finite integrals for the
Carleson measure below. The two relaxed laps can be tested separately, while
the branching union has no single deterministic series. Neither a circuit
nor a finite prefix from 7 tests the existence of an infinite simple native
path.

For two edited families let $t=(3x+1)/2$ at high odd units ($3\nmid x$). The
signed ray takes the odd one of $t,t-1$. For $Q=2^s q>0$, $q$ odd divisible
by three, at $x=-1\bmod 2^{s+1}$ take the one of $t,t+Q$ restoring the
class. Indeed $t+1=3(x+1)/2$, so exactly one works. To enter the class from a unit take a preliminary link
$y=t+kQ$, $0\le k<2^{s+1}$, the first $s$ parities stay fixed and the value
after those steps changes by $3^j qk$ with $j$ odd departures. Exactly one
choice gives the ready class. An increment $b$ followed by ordinary halvings
has residual $2b$. Along ready rays native steps decrease $v_2(x+1)$ by one,
forcing repeated edits. Outputs remain units and growth is at least $4/3$
for $x\ge3$.

For a switch between two choices of successor use the common feed $313\to289\to217$ at delays two,
including an edit at 313. From $p_0=217$ set
$$
 q_i=(3p_i+1)/4+\Delta_i=11\bmod16,\quad
 \Delta_i\in\{6,12,\ldots,48\},\quad p_{i+1}=(3q_i+1)/2 .
$$
The choices cover the odd residues and reproduce $p_i=1\bmod8$. We have
$q_i<p_i$, $8p_{i+1}=9p_i+7+12\Delta_i$. The sequence $p_i$ increases
strictly, so $q_i=(2p_{i+1}-1)/3$ does too. Directly the first pairs are
$(217,187),(281,235),(353,283)$. Residues separate the lists and the feed
avoids later sites. Restoring just $217\to163$ gives the subsequent list
$163,245,23,35,53,5,1$. Neither route returns to 217. The residual at the
switch is 96 versus zero, the open determinants agree at every cut and
crossings agree from 217 up. The escaping delays repeat $2,1$.

For the paired laws launch the signed rays at all odd units $9<x\le K$,
$K\ge21$, keeping other edges native outside their union. In the second law
keep the same exterior but on the band $9<x\le K$ of odd units use the
even choice followed by halvings. Each such step decreases odd height, with units below the band
reaching 1 via $5\to1$ or $7\to11\to1$. The upward law never turns back.
Thus neither has a circuit through the band. All open determinants agree and
crossings coincide for $R\ge2K$. The same proof works with choices $t,t+3$ for odd and even outputs,
where 11 goes down to 5. For the signed pair all band pins $p>4K/5$ jump
above $K$, and their futures cannot intersect. The signed rule is injective
by spacing, and cancelling shared steps would otherwise identify pins or put
one above $K$. Keep a separate row for each exterior target. In a column for a
pin record the product of losses up to and including the crossing,
multiplied by $z$ to the cumulative duration, or zero if no exit.
The columns therefore have rank equal to the number selected on the
circle, versus zero for the second law at $R\ge2K$. Each nonzero
exit weight there has modulus exceeding $1-4/(3p)\ge29/33$ by
summing the losses along geometric growth. At $K=121$ the rank is nine.

These geometric tails have losses tending to a positive limit with
exponentially small errors (sum the reciprocal heights). Their parity series
is a periodic geometric sum times that limit plus a series analytic past the
circle, allowing a finite prefix. Both truncations and radial values stay
bounded on a small closed arc about $-1$, avoiding all third roots of unity.
In particular the radial Carleson test in §4 on such an arc would classify
these escapes with bounded paths without the law gate. They pass some
statistical and determinant tests and fail the native arc conclusion. They
violate the affine identity in §3 and the inverse-word hypothesis in Sections 7 to 9.
In fact two different sites of the same periodic tail phase have identical
future parities, ruling out the universal coding in §§4–6. A finite edit
leading into a native tail need not be detected by a tail test alone. All
theorems below on positive starts use the stated arithmetic law.

## 3. Quantitative incompressibility on geometric intervals

Let $b_t=T^tp\bmod 2$, and let a deterministic rule predict a bit from the
previous $m\ge1$ bits. Put $K=2^m$. Assume the integers through date $N$ are
distinct. Let $B_N$ count errors on $m\le t<N$. More generally take any
machine with $K\ge1$ states, one predicted bit per state and deterministic
update from the state and observed bit. Count errors from date zero for a
machine. The rule and initial state can be chosen separately on each
geometric interval below.

**Theorem 1.** For each integer $k\ge2$ put
$$
 B=4096k^2,\qquad r_0=(K+1+\lceil\log p\rceil)B^{k+3},\qquad
 M=\max(0,\lfloor\log_5(N/r_0)\rfloor).
$$
Then
$$
                 B_N\ \ge\ k(M-2^{1000k}).                    \tag{1}
$$
In particular, for fixed $m,p$ and all sufficiently large $N$,
$$
                 B_N\ge (\log N)(\log\log N)/100000 .         \tag{2}
$$
This holds uniformly also for $1+\lceil\log p\rceil\le\sqrt N$, for fixed $m$.

**External input.** We use
[[../library/evertse_ferretti_2013_quantitative_subspace/theorem_3_1|Evertse and Ferretti, Theorem 3.1]] (journal pages 523 to 524). Here is the precise
specialization. For $d\ge2$, use coordinate forms at $\infty,3$ and at 2
replace the last coordinate by the sum of all coordinates. Let
$|p|_p=p^{-1}$ at finite primes, $\|v\|_w=\max_i |v_i|_w$,
$H=\prod_w\|v\|_w$ over all places. This is the largest absolute primitive
integer coordinate after scaling. If fixed $a_{iw}\ge0$ have sum
$d+\epsilon,\ 0<\epsilon\le1$, then rational solutions of
$$
 |L_{iw}(v)|_w/\|v\|_w\le H^{-a_{iw}},\quad w=\infty,2,3,\qquad H\ge
d^{d/\epsilon}
$$
are in at most
$$
 10^9\,2^{2d} d^{14}\epsilon^{-3}
 \ln(3\epsilon^{-1}(d+1))\ln(\epsilon^{-1}\ln(3(d+1)))
$$
proper linear subspaces. Indeed the field is rational, form heights and
degrees are one, there are $d+1$ forms, and all local determinant moduli are
one. We use $\epsilon=1/32$, when the count is at most $2^{80d}$ (bound each
log by $2^{4d}$, and $d\le2^d$).

### 3.1. Compressing a predictable interval

Call $[r,5r)$, $r=5^i r_0,\ 0\le i<M$, sparse if it has fewer than $k$
errors. We build one vector per sparse interval. There are at most $k$ runs
of correct predictions. On a correct run the current state determines the
next state. Each run after at most $K$ initial bits is periodic with period
at most $K$ until it ends. This follows by repeating a state in the
deterministic state graph, extending the predictions hypothetically if
necessary. Retain only complete periods, leaving fewer than $3kK$ bits in
total outside at most $k$ periodic pieces, counting also the errors.

For one $j\in\{2,\ldots,k+2\}$ there is no piece with length in $[s,Bs)$,
$s=r/B^j$, by disjointness. Keep the pieces of length at least $Bs$. There
is at least one since the discarded length is at most $2ks$, using $s\ge B(K+1)$. Stop at the end of the last kept piece, at relative time
$T_*\ge4r-2ks$. From now on time is relative to $r$. Write $t_i$ for the end
of the preceding kept piece, with $t_1=0$, and $\ell_i$ for the spacer
length immediately before kept piece $i$. Thus $\sum_i\ell_i\le2ks$. There
are $h\le k$ kept pieces.

For a shortcut word of length $l$ and odd count $j'$, write $R=2^l3^{-j'}$,
so $R x_{\rm end}=x_{\rm in}+A$. The offset is the sum of $2^a3^{-J_a-1}$
over odd positions $0\le a<l$, with $J_a$ the number of earlier ones. Hence
$A$ has denominator dividing $3^{j'}$ and numerator in that representation
below $2^{3l}$ for $l>0$. Concatenation adds the next offset multiplied by
the previous $R$. Denote by $c_i$ the rational fixed point of the affine map
for one period of piece $i$. It equals $A/(R-1)$, with odd denominator,
numerator and denominator of modulus at most $2^{3K}$, since $2^l\ne3^{j'}$.
This also works for an even-only period. A whole number of periods has
offset $(R_{\rm piece}-1)c_i$.

Use $R_t=2^t3^{-J_t}$ for prefixes from time zero, $A_i',R_i'$ for the
spacers and $c_0=0$. Put
$$
 D_i=c_{i-1}+A_i'-R_i'c_i,\qquad Y_i=R_{t_i}D_i,\qquad X_0=T^r p .
$$
Telescoping yields
$$
 Z=X_0+\sum_iY_i=R_{T_*}(T^{r+T_*}p-c_h).                    \tag{3}
$$
The right side is nonzero. Otherwise invert the last period to obtain
identical integers a positive period apart. After deleting zero $Y_i$, order
the remaining ones chronologically and append $X_0$ as last coordinate to
form $v$.

Here are explicit size bounds. Each nonzero $D_i$ is a fraction with odd
denominator. Both numerator and denominator have modulus at most $2^{h_i}$,
$h_i=10(\ell_i+K)$, by taking common denominator $3^{J_{\ell_i}^{\rm spacer}}\operatorname{den}(c_{i-1})\operatorname{den}(c_i)$ in its three
terms. Thus
$$
 \sum_i h_i\le30ks,\qquad (k+2)30ks\le r/10 .
$$
The factor $B^2$ in $r/s$ suffices. Since each shortcut grows by at most
two, $1\le X_0\le2^{2r}$, $T^{r+T_*}p\le2^{6r}$. At 2 we have
$$
 t_i\le v_2(Y_i)\le t_i+h_i,\qquad
 T_*\le v_2(Z)\le 11r .
$$
Each successive valuation in the list of surviving $Y_i$ followed by $Z$
increases by at least $Bs/2$, since $h_i\le30ks$. There must be a surviving
$Y_i$, since $v_2(X_0)\le2r<T_*$. Thus $2\le d=\dim_{\rm ambient}v\le k+1$.

### 3.2. Product bound and the number of systems

Multiply by the product $D$ of the denominators of the surviving $D_i$. The
resulting vector has no denominators away from 3. Multiplying further by
$3^{4r}$ clears these too. The integer vector so obtained has maximum at
most $2^{14r}$, using $3^{4r}\le2^{8r}$, $R_{t_i}\le2^{4r}$ and the bounds
on $D,h_i$. For the lower bound on $H$, scale to primitive integer
coordinates. Their sum has valuation $v_2(Z)-\min_j v_2(v_j)$. The minimum
is at most $v_2(X_0)\le 3r/4$, since $T^r p+1\le(3/2)^r(p+1)$, $(3/2)^3<4$
and $r\ge B^{k+3}(1+\lceil\log p\rceil)$. Thus $dH\ge2^{T_*-3r/4}\ge d2^{3r}$, since the sum is nonzero. In particular $H\ge d^{32d}$.

For the raw product of all forms at the three places, $R_{t_i}$ costs
exactly one by cancellation of powers of 2 and 3. Each $D_i$ costs at most
$2^{h_i}$ by the rational product formula or direct factorization. The
remaining three factors cost at most $2^{2r-T_*}$, using (3) at 2. Scaling
to $Dv$ costs at most $D^d$. Since the product of the three norms of $Dv$ is
at least $H$, we obtain
$$
 \prod_{w=\infty,2,3}\prod_i
  \frac{|L_{iw}(v)|_w}{\|v\|_w}
 \le 2^{2r-T_*+(d+1)\sum h_i} H^{-d}
 \le 2^{-r}H^{-d}\le H^{-d-1/16}.                           \tag{4}
$$
All individual ratios are positive and at most one, using the ultrametric
inequality at 2.

The discretization matters for the gain in (2). Take minus logs of these
ratios divided by $\log H$. At each place the resulting list has maximum and
total variation each at most 20, leaving room for rounding. Indeed the logs
of the $R_{t_i}$ have variation at most $8r$ and absolute values at most
$8r$, by the single-step factors. The corrections add at most $2\sum h_i$ to
variation and at most $\sum h_i$ in modulus. The appended entry before
normalization has absolute log at most $11r$, and the log of the norm has
modulus at most $11r$. Use $\log H\ge3r$. Round down in multiples of
$1/(300d)$, losing at most $1/100$ in total. Then trim excess over $d+1/32$
in a predetermined order, allowing a fractional final trim. The number of
rounded lists per place is at most
$$
 (30000d+1)2^{d}\binom{30000d+d}{d}\le 2^{100d}.
$$
Indeed rounding adds at most one per increment in integer units. Record the
initial integer, signs and absolute increments with sum at most $30000d$.
The last bound follows from $\binom{a}{d}\le(ea/d)^d$, by the exponential
series. Trimming adds no choices. By (4) each dimension therefore costs at
most $2^{380d}$ proper subspaces.

### 3.3. Separation

Use index classes modulo $g_*=30(k+3)^2$. Two scales in a class have ratio
at least $5^{g_*}> 44B^{k+2}$, by $\log B=12+2\log k$. For fixed dimension,
any $d$ vectors in a class are independent. Replace their last coordinates
by their sums, a common invertible column operation on the matrix of rows.
Within each row the valuations now increase in gaps at least $r/B^{k+2}$.
All valuations are between 0 and $11r$. In the determinant, a permutation
assigning a larger column to a larger scale than to a smaller scale can
decrease its valuation strictly by exchanging those assignments, since the
larger row gap exceeds the whole smaller range. Hence the reverse assignment
uniquely minimizes valuation and cannot cancel. Each proper subspace
contains at most $d-1$ such rows per class. Thus the sparse count is at most
$$
 g_*\sum_{d=2}^{k+1}(d-1)2^{380d}\le 2^{1000k}.
$$
This proves (1). Take $k=\lfloor(\log\log N)/2000\rfloor$. Eventually
$k\ge(\log\log N)/4000$, $\log r_0\le(1/2+o(1))\log N$ in the uniform range,
and $2^{1000k}\le\sqrt{\log N}$. Hence $M-2^{1000k}\ge(\log N)/10$
eventually, proving (2). For varying machines let $D=N/(K+1+\lceil\log p\rceil)\to\infty$. With $k=\lfloor(\log\log D)/2000\rfloor$, the cost
$(k+3)\log B=o(\log D)$ gives $M=(1+o(1))\log_5 D$, while
$2^{1000k}\le\sqrt{\log D}$. Thus $B_N\ge(\log D)(\log\log D)/100000$
eventually. No height estimate for an exceptional subspace is needed.

## 4. Local energies and a finite Carleson measure

**Theorem 2.** Fix a nonempty open arc $I$. For exits let $N=G_\tau$ and
$F=F_{p,R}$. On an infinite escape let $N$ be any positive integer and
$F(z)=F_p(e^{-1/N}z)$. There are explicit $m,U,V$ below, depending only on
the arc, for which
$$
 UJ_I(F)+V\ge k(M-2^{1000k})                                  \tag{5}
$$
for every $k$ in Theorem 1, assuming its external input. In its uniform asymptotic range
$UJ_I(F)+V\ge (\log N)(\log\log N)/100000$.
The lower estimates for escapes and finite exits also hold with every weight
one. The bounded-orbit tests below use the actual losses. Prefixes before
exits have distinct shortcut sites through the exit, since a repetition
would prevent the first new odd value. For a fixed escaping pin $2^N p>R$,
yielding the claimed improvement in $R$. The radial estimate rules out
analytic continuation through any point by boundedness on a smaller closed
arc. Even meromorphic continuation across an arc would give a regular
subarc.

Here are details of the reduction to prediction. The parity string of length
$j$ is in bijection with residues modulo $2^j$. Adding $2^i$ preserves
earlier bits and changes the state at date $i$ by $3^{J_i}$, flipping that
bit, so induction suffices. On a simple shortcut path the number of sites in
$[2^j,2^{j+1})$ is at most $5(99/50)^j+j$. Omit the last $j$ sites. For odd
counts at most $3j/5$ the distinct $j$-step images are bounded by
$2\cdot3^{3j/5}+(3/2)^j$, using the maximum affine offset from iterating the
all-odd branch. For larger counts weight each odd bit by $3/2$ in the parity
bijection, obtaining $(5/2)^j(3/2)^{-3j/5}$. Both exponential comparisons
follow by fifth powers. Consequently the sum of $1/(3x)$ at odd sites is at
most $(500+2)/3<168$. Since $-\ln\alpha_x\le1/(3x)$, all prefix losses are
at least $e^{-168}$.

Write $F=\sum c_t z^t$, with $c_t=w_tb_t$ in the observed window $0\le t<N$.
Here $w_t$ is the product of losses strictly before $t$, optionally
multiplied by the radial factor. Thus $1\ge w_t\ge\eta=e^{-169}$ in the
window, nonincreasing, and all coefficients are bounded by one. For a
function on the circle let $\|f\|_A$ be its absolute Fourier coefficient
sum. Choose $f$ supported in $I$ and $P=1+\sum_{j=1}^m P_j z^j$ with
$\|f-P\|_A\le\eta/8$.

For explicit choices center a rotated kernel
$K_d=d^{-1}|1+\cdots+z^{d-1}|^2$ in $I$. Take a smaller closed concentric
arc of half-width $\beta>0$ inside $I$, and $d\ge 2/\sin^2(\beta/2)$. Off
this arc the kernel is at most $1/2$. Use a smooth cutoff $\chi$ equal to
one on it and supported inside $I$ (join by the step $s(t)/(s(t)+s(1-t))$,
$s(t)=e^{-1/t}$ for $t>0$, zero otherwise). Take the analytic polynomial $Q$
with real part $K_d-1$ and constant zero by doubling its positive Fourier
coefficients. For $h=(1-\chi)e^{LQ}$ take any positive integer $L$ with
$\|h\|_\infty+4\|h''\|_\infty\le\eta/16$, derivatives in angle. This bound
tends to zero by exponential decay times a quadratic and dominates $\|h\|_A$
by two integrations by parts. Set $f=\chi e^{LQ}$ and truncate the
exponential at any order with $\sum_{j>J}(L\|Q\|_A)^j/j!\le\eta/16$ to
obtain $P$, using convolution of absolutely summable coefficients. Pad to
positive memory if needed.

Predict the nearest bit to $-\sum_{j=1}^mP_j b_{t-j}$, choosing zero on
ties. Write $A=\sum_{j=1}^m|P_j|$. An error implies either
$$
 |\widehat{fF}(t)|\ge\eta/8,\qquad\text{or}\qquad A(w_{t-m}-w_t)\ge\eta/8.
$$
Otherwise replacing $f$ by $P$ and the preceding weights by $w_t$ gives
distance at most $3/8$ from the true bit after division by $w_t$. Orthogonal
projection onto the corresponding exponentials and telescoping the weight
differences give
$$
 B_N\le UJ_I(F)+V,\qquad U=64\|f\|_\infty^2/\eta^2,\quad V=8mA/\eta.
$$
This proves (5). No Subspace Theorem is needed for the upper
bound on mistakes in terms of energy alone. All Fourier norm identities here follow first for
polynomials by integrating monomials, then by uniform approximation for
absolutely summable series. For continuous test functions, convolution with
the unrotated $K_d$ converges uniformly by its unit mass and the off-center
estimate.

**A borderline radial test.** Put $N_j=2^{2^j}$, $r_j=e^{-1/N_j}$ for
$j\ge2$, and integrate over the circles $r_j I$ with angular measures $dm$
and weights $2^{-j}j^{-2}$. This is a finite Carleson measure $\mu_I$. In a
box over an arc of normalized length $s$, angular overlap alone bounds mass
by $s/8$, since $\sum_{j\ge2}2^{-j}/4=1/8$. For any analytic $H^2$ function
(square summable Taylor coefficients), orthogonality directly gives
$\int|F|^2d\mu_I\le\|F\|_{H^2}^2/8$. For **each** pin,
$$
                   F_p\in L^2(\mu_I)\quad\Longleftrightarrow\quad
                   p\text{ has bounded orbit}.                 \tag{6}
$$
Indeed a bounded orbit gives a bounded function on the closed disk, and (5)
gives a divergent harmonic lower sum on escape. The same predictor works at the
rational radii $1-1/(2N_j)$, by the same coefficient lower bound, since
these exceed $e^{-1/N_j}$ by $e^{1/N_j}\ge1+1/N_j$. A logarithmic time bound alone would give a convergent comparison sum. Truncated integrals
up to $j=J$ grow at least as $(\sum_{j=j_0}^J 1/j)/(200000U)$ on escape for
sufficiently large $j_0(p,I)$.

**Phase obstruction at fixed pins.** Define $L(R)=\log\log R\,\log\log\log R$ for $R\ge16$. For the native law the following are equivalent for any one
arc $I$.

1. L529 holds.
2. Every fixed odd pin has $\liminf_R J_I(F_{p,R})/L(R)=0$.
3. $\liminf_R\sum_{p\in X,\ p\le R}2^{-p}\min(1,J_I(F_{p,R})/L(R))=0$.

Stabilization, the summable tail and the fixed-pin lower bound prove both
implications. Condition 2 can even use boundedness of (6) instead of the
liminf test.

For clarity about measurable sets, take any $E$, and a positive integer $h$.
On an exit put $P_b=\sum_{t<N}b_t z^t$, extending bits by zero outside this
window. Let $d_t=b_t-b_{t-h}$, $D=\sum d_t^2$, and $q_t=c_t-c_{t-h}$ with
the same zero extension. At every bit mismatch $|q_t|\ge\eta$. Hence
$$
 \begin{aligned}
 4J_E(F)&\ge \int_E |(1-z^h)F|^2dm\\
 &=m(E)\sum q_t^2+
 2\operatorname{Re}\sum_{j>0}\widehat{1_E}(-j)\sum_t q_{t+j}q_t .
 \end{aligned} \tag{7}
$$
The exact formula for $J_E$ uses $c$ in place of $q$ on the right. Its
off-diagonal phases are precisely the differences $G_j-G_i$ of odd visit
dates, with weights $a_i a_j$. Thus extinction at the proposed scale
requires cancellation of the diagonal up to $o(L(R))$ along a subsequence,
and this cancellation for $c$ suffices. In (7), $D$ is at least the number
of errors of the lag $h$ rule, so (2) forces order at least $L(R)$ there as
well. Conversely for the arc predictor one can take $h=K!$. Apart from the
first $m$ dates, each correct run after $K+h$ dates has no such mismatch, by
periodicity. Thus $D\le m+(B_N+1)(K+h)+B_N+h$. This explains the role of a
potentially sparse set of transition dates. Odd visits themselves need not
form a Hadamard lacunary sequence.

Here is a sufficient positive-measure criterion with no interval
requirement. Along exits with $D\to\infty$, suppose
$$
 \sum_{j\in\mathbb Z}\left|\sum_t d_t d_{t+j}\right|^2\le C D^2,
 \qquad D^{-1}\sum_t d_t d_{t+j}\longrightarrow0\quad(j\ne0).
$$
Then for every fixed measurable $E$ of positive measure on a fixed escape,
$$
 \liminf \frac{4J_E(F_{p,R})}{D}\ge a_\infty^2 m(E),\qquad a_\infty=\lim_i a_i>0.
$$
Indeed the densities $|(1-z^h)P_b|^2/D$ have bounded $L^2$ norms and
converge weakly to one by their Fourier coefficients. Trigonometric
polynomials approximate indicators in $L^2$ by interval approximation,
smoothing endpoints and kernel convolution. The coefficients of
$(1-z^h)F-a_\infty(1-z^h)P_b$ have norm $o(\sqrt D)$. On mismatches use
convergence of the weights after any fixed initial segment, and on matched
ones sum the weight differences, at most $h$ by monotonicity. This proves
the claim. For instance a support whose positive differences have uniformly
bounded multiplicity satisfies both hypotheses by counting pairs. Merely
discarding large lags in (7) because individual Fourier coefficients tend to
zero gives no bound on their combined mass. We make no unconditional
arbitrary-set claim for each fixed pin.

## 5. An arbitrary measurable set at most starts

**Theorem 3.** Let $e=m(E)>0$ (in this section only, $e$ denotes measure and
exponentials use $\exp$), $n=\lfloor\log X\rfloor$, and take integers
$X/2<p\le X$, in particular the odd ones. For $R\ge X^3$ and all
sufficiently large $X$,
$$
 J_E(F_{p,R})> c_e n,\qquad c_e=2^{-24} 2^{-32/e},
                                                                    \tag{8}
$$
apart from at most $4(99/50)^n+6(199/100)^n+2^{n+1}\exp(-c_e n)$ starts.
From now on $X$ denotes a numerical cutoff.
For even starts in this proof use the shortcut parity series with loss only
on odd departures and the same first odd exit. The estimate holds also with
any continuation in $L^2(E)$ depending only on the date-$n$ integer, delayed
by $n$ and multiplied by the losses through the prefix.

We first give the analytic estimate used in the proof. There is an analytic
polynomial $P$ with constant one, $\sup_{\mathbb T}|P|\le 2\cdot 2^{16/e}$
and $\int_{E^c}|P|^2dm\le 2^{-30}$. Convolve $1_E$ with $K_d$ to get $0\le h_d\le1$ of mean $e$, tending to the indicator in $L^2$ by polynomial
approximation and contraction of averaging. Form the polynomial with real
part $16\ln 2\,(h_d/e-1)$ and zero constant. Its exponential has modulus at
most $2^{16/e}$, with squared integral off $E$ tending to $2^{-32}m(E^c)$ by
Lipschitz continuity on the bounded range. Take $d$ large then truncate
uniformly. This uses no boundary regularity of $E$.

Discard prefixes with more than $3n/5$ ones, at most $2(99/50)^n$ by the
parity count. By the same affine image bound as in §4 there are at most
$3(99/50)^n$ endpoints for the rest. Also discard prefixes falling below
$2^{n/4}$ at any date through $n$. For dates $t\le n$, a fall implies
$2^t/3^{J_t}>2^{3n/4-1}$ since $T^tp\ge p3^{J_t}/2^t$. For fair independent
bits the expectation of $2^t/3^{J_t}$ is $(4/3)^t$. A union bound over the
dates, with multiplicity at most two for parity words, costs at most
$4(n+1)2^{n/4}(4/3)^n\le 2(99/50)^n$ eventually. Such fair-bit estimates are
counts of residues, with no independence asserted after $n$.

All remaining prefixes are below $R$ through $n$, by growth at most two.
Divide the whole reading by the product of losses up to date $n$ (departures
before $n$). It is at least $1-n2^{-n/4}$, and in the divided prefix
replacing coefficients by bits costs at most $2n^{3/2}2^{-n/4}$ in $L^2$.
The divided tail is common at a fixed endpoint, even if $n$ falls inside a
halving string. Thus for two starts at this endpoint failing (8), the
difference $W$ of their bit polynomials satisfies $\|W\|_{L^2(E)}\le 5\sqrt{c_e n}$ eventually.

The integral off $E$ needs care since the multiplier may be large on tiny
holes. Before choosing a reference word at each endpoint, discard a word if
$$
 \int_{E^c}|P|^2\left|\sum_{t<n}(b_t-1/2)z^t\right|^2 dm>2^{-16}n .
$$
For fair bits the left side is $\xi^t A\xi/4$ for independent fair signs and
a real positive semidefinite Gram matrix $A$ (take real parts). Its trace is
at most $2^{-30}n$ and norm at most $D_0=4\cdot 2^{32/e}$ by orthogonality.
For $\lambda=1/(4D_0)$, integrate against a standard real Gaussian vector
$g$. Completing squares and $\cosh u\le\exp(u^2/2)$ give
$$
 \mathbb E\exp(\lambda\xi^t A\xi)
 =\mathbb E\exp(\sqrt{2\lambda}\langle g,A^{1/2}\xi\rangle)
 \le\mathbb E\exp(\lambda g^t A g)
 =\prod_i(1-2\lambda\lambda_i(A))^{-1/2}
 \le\exp(2\lambda\operatorname{tr} A).
$$
The last step uses $-\ln(1-u)\le2u$ on $[0,1/2]$. Exponential Markov bounds
the discarded count by $2^{n+1}\exp(-c_e n)$. The polynomial degree may
depend on $E$, but the exceptional count and onset can be uniform at a fixed
measure since no degree enters the estimate.

Now take one reference among the remaining failures per endpoint. At each
date the difference from the reference bit has two possible values differing
by one. For each difference, $\|PW\|_2^2\le(25D_0 c_e+4\cdot2^{-16})n$. The
nearer-coefficient predictor (break ties towards the smaller coefficient)
using the negative strict-past convolution of $P$ therefore makes at most
$4\|PW\|_2^2<n/2048$ mistakes, including predictions at the beginning with
zero padding. The reference and mistake positions recover the word
recursively. There are at most $2^{n/128}$ possibilities, since weighting
the error subset by $1/2048$ gives $(1+1/2048)^n2048^{n/2048}<2^{n/128}$.
For the endpoint count use the sharper bound $3(197/100)^n$ for all large
$n$, since $3^{3/5}<197/100$ and $3/2<197/100$. Multiplying by two for
parity multiplicity gives at most $6(199/100)^n$ failures as
$(197/100)2^{1/128}<199/100$. This proves (8). In particular one cannot
generally expect the raw energy, or even its quotient by $\log\log R$ at
polynomial cuts, to decay in a moving-start average. The estimate concerns
the energy of the entire reading with its chosen continuation. It allows
bounded futures at every pin. The exceptional set may depend on the
continuations.

## 6. What the moving means measure

Write $J_t$ for the number of odd departures before date $t$.
Use $\theta=\log 3,\ \gamma=1-\theta/2,\ b=1/8<\gamma$, $W_t=t-\theta J_t,\ R_t=2^{W_t}$. A record of length $t$ ending at $y$ requires $W_t-bt>W_i-bi$
for every $0\le i<t$, with the empty record admitted. Thus every nonempty
suffix of length $l$ has its own $W>bl$. For a word let $U=T^t x-x/R_t$. By
the affine identity,
$$
 R_t T^t x=x+\tfrac13\sum_{i<t:b_i=1} R_i,\qquad
 0\le U\le C_b=\frac1{3(2^b-1)}\quad\text{on records}.           \tag{9}
$$
The part of $U$ from positions outside the last $l$ dates is at most
$C_b2^{-bl}$.

### 6.1. Strict visits and a tight endpoint

By
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778(b)]]
every invariant set has natural density. A nonempty one contains a site
prime to three by taking an odd step after any initial halvings. By
[[theory/models_computation/tao_power_rate/L15327_strict_first_visits_for_every_offset/_index|L15327(a)]]
at offset one this site attracts a positive proportion of starts, all in
that set.

If a record ends at $z>128$, (9) on each suffix gives
$$
 T^{t-l}x>2^{bl}(z-C_b)>2^{l/16}z\quad(1\le l\le t),
$$
since $C_b<16/3$ and $(24/23)^{16}<2$. Thus each start produces this record
site at most once. By L15327(b) at offset one it receives $O(1+X/z)$ such
visits from starts through $X$. Since $z\le X+C_b$, this is $O(X/z)$.

Fix $m_0=256$ and consider starts above $m_0$. Stop at first entrance into
$[1,m_0]$, allowing infinity. Take the date of the maximum of $W_t-bt$ up to
and including that entrance. Ties are impossible since $b$ is rational and
$\theta$ irrational. On a path avoiding the floor the maximum exists, since
telescoping the slopes gives $W_t\le\log x+t/(3m_0\ln2)$. The chosen prefix
is a record to $y>m_0/2$, with all strictly earlier sites above $m_0$.

The partition is tight. For $Y=2^j$ sufficiently large and $y\in[Y,2Y)$, the
next $l=\lfloor j/2\rfloor$ dates remain above the floor by the halving
bound. Hence $W_l\le bl$, requiring at least $7l/(8\theta)>l/2$ ones after $y$, where $W_l$ is computed
from $y$. The
parity bijection on this octave gives at most $Y e^{-\delta l}$ such $y$,
with for instance $\delta=2(7/(8\theta)-1/2)^2$, by exponential Markov and
$\cosh u\le e^{u^2/2}$. Each receives $O(X/Y)$ records. Summing the octave
bounds gives a tail tending uniformly to zero after division by $X$. The
chosen site thus stays in a fixed finite set outside arbitrarily small upper
density. For an invariant set, if its density is $d$, even members through
$X$ count all members through $X/2$, so the relative odd density is also
$d$. Partial summation gives the same relative logarithmic density, using
weights $1/p$.

### 6.2. Two cut sizes

Let $\rho$ be the common escape density. In particular $\rho=0$ **if and
only if** L529 holds. Denote by $\mathbb M_X$ either the uniform average on
odd $p\le X$ or the normalized $1/p$-weighted average there. For each fixed
$E$ of positive measure and arc $I$,
$$
\begin{aligned}
 \lim_{X\to\infty}\mathbb M_X\left[
 1_{\tau<\infty}\min(1,J_E(F_{p,R})/\sqrt{\log X})\right]&=\rho
       &&(R\ge X^{10}),\\
 \lim_{X\to\infty}\mathbb M_X\left[
 \min\left(1,\frac{J_I(F_{p,R})}{\log X\sqrt{\log\log X}}\right)\right]&=\rho
       &&(R\ge 2^X).
\end{aligned}                                                     \tag{10}
$$
These limits hold for any choices of the displayed cuts. In the first
formula (8) on dyadic intervals between $X^{1/2}$ and $X$ gives saturation
except on a negligible fraction for uniform weights. For logarithmic weights
use the range $2^{(\log X)^{3/4}}\le p\le X$, of relative logarithmic mass
tending to one. The exponential savings per dyadic interval sum to a
vanishing error there. Every escaping start exits. For the second formula an
escape has $N\ge X-\log X$. To see uniform saturation for all $p\le X$, use
(2) and (5) with $\log p\le\log X$, and increase $X$ beyond the fixed
predictor threshold.

For the bounded members discard cut targets $y>Y$ at uniformly small cost by
tightness, also for logarithmic averages by partial summation. The remaining
prefixes have length $t\le8\log X$ by (9) and the record test. Their heights
are at most $X^9$. Each of the finitely many bounded targets has fixed
bounded future, so all these pins have no exit at the displayed large cuts.
Their full circle energy is at most $8\log X+C(Y)$ by orthogonality, since
the prefix and the continued series occupy disjoint dates and the
continuation is multiplied by a loss at most one. The finitely many starts
below the floor do not affect the averages. Taking $Y$ large proves (10).
Thus the means vanish on the bounded portion unconditionally. Proving
extinction on the whole population still requires ruling out positive escape
density. No independence of the phases in (7) has been assumed.

### 6.3. The actual transient spectrum and a polynomial-cut test without an exit flag

We can identify the leading term which obstructs decay even on the bounded
members. Let $t$ be the maximizing date of §6.1 and $P_x$ the weighted
odd-visit polynomial on shortcut dates $[0,t)$ from $x>256$, including any
initial halvings. In natural density, and also in logarithmic density, the
following weak limit holds as $x\to\infty$.
$$
       \frac{|P_x|^2\,dm}{\log x}
         \ \longrightarrow\ \frac{dm+\delta_1}{4\gamma}.             \tag{11}
$$
Here $\delta_1$ is unit point mass at frequency 1. Convergence in density
means that for each fixed continuous test and each fixed tolerance, the
exceptional set has density zero. The same conclusion holds for relative odd
densities. For the full $F_{p,R}$ on bounded odd starts, $R\ge X^{10},\ p\le X$, it holds with exceptional count $o(X)$ and exceptional harmonic weight
$o(\log X)$. The bound is uniform in the indicated cuts.

**Proof.** Fix a lag $a\ge1$ and a small tolerance $\epsilon>0$. In a fair
word of length $k$, except with probability
$O_{\epsilon,a}(\exp(-c_{\epsilon,a} k))$, all prefixes of lengths $k/2\le j\le k$ have both their one count and their count of pairs of ones a
distance $a$ apart within $\epsilon j$ of $j/2$ and $j/4$, respectively. For
the pairs split starting indices into classes modulo $2a$, so that each
class uses disjoint bit pairs. Exponential Markov for independent fair signs
or bounded Bernoulli sums gives an exponential tail for each class
(use the moment generating function at a small fixed tilt). Sum over
the prefixes and allow $O(a)$ end effects. Also, with exponentially small failure probability, the maximum of
$W_i-bi,\ 0\le i\le k$, occurs after $k/2$. Indeed $W_k-bk$ beats every
earlier value with $i\le k/2$ except on the union of fixed negative
deviations from positive drift on suffixes of length at least $k/2$.

Take $k=\lfloor\sqrt{\log X}\rfloor$. A record site $z$ along the prefix to
$y$ is the endpoint of any record from the original start, including
intermediate records. If it has $s\ge16k$ steps left to $y$, (9) on this
suffix gives $z\ge2^{bs}(y-C_b)\ge 2^{2k}$. Also $z\le X+C_b$ by (9) on the
incoming record. In each octave $[Y,2Y)$ above this lower bound, the number
of $z$ with a failing next word is $O_{\epsilon,a}(Y\exp(-c_{\epsilon,a} k))$ by parity coding. Each receives $O(X/Y)$ records by §6.1. Summing over
$O(\log X)$ octaves gives $o(X)$ bad starts.

From date zero, while at least $16k$ dates remain, advance to the maximum in
the next $k$ steps, including the current date in the comparison. This is
another running record by the strict improvement over the current record. On
the good starts the advance is in $(k/2,k]$. Thus the entire word except
fewer than $16k$ final dates is partitioned into good prefixes. At most $a$
pairs per join are lost. By tightness we may first restrict $y$ to a fixed
finite range with arbitrarily small exceptional upper density. For
$x\ge\sqrt X$ there $t\gg\log X$ by $W_t=\log x-\log(y-U)\le t$. Letting
$\epsilon$ tend to zero proves in density that $J_t/t\to1/2$, the lag-$a$
pair count divided by $t$ tends to $1/4$, and $t/\log x\to1/\gamma$ by the
same formula for $W_t$.

Weights change these counts by only $O(1)$. At date $i<t$ the site is at
least $2^{b(t-i)}(y-C_b)$, so the sum over all prefix dates of the
differences of the accumulated weights from one is bounded by
$$
         \frac1{3(y-C_b)}\sum_{s\ge1}s2^{-bs}<\infty.
$$
The computed moments are exactly the Fourier coefficients of (11).
Trigonometric approximation proves weak convergence in density, using also
$t\le8\log x$. Partial summation transfers the exceptional counts to
logarithmic density. On bounded starts with $y$ in a fixed finite range the
continued tail has bounded full norm independently of $p,X$ for the stated
cuts by §6.2. Cauchy-Schwarz shows that it does not affect (11). The
discarded upper density tends to zero, proving the assertions.

In particular for any open arc $I$ with $1$ in its interior or outside its
closure, write
$$
                 B_I=\frac{m(I)+1_{1\in I}}{4\gamma}.
$$
Continuous upper and lower approximations give $J_I/\log p\to B_I$ on the
bounded portion in the stated sense. For an endpoint at 1 use half the atom,
by reflection symmetry of the real coefficients and the same approximation
at all other endpoints (for a circle minus one point take the full mass).

For any fixed open arc containing 1 in its interior, a test at
**polynomial** cuts, using the reading alone, is
$$
 \lim_{X\to\infty}\mathbb M_X
 \left[1_{\{J_I(F_{p,R})>(B_I+e^{-336}/4)\log p\}}\right]=\rho,
 \qquad R\ge X^{10}.                                               \tag{12}
$$
To see the lower separation on escaping starts restrict again to $y$ in a
fixed finite range. The prefix never exits at this cut. Let $L$ be the
remaining shortcut length from $y$ through first exit, with tail polynomial
$H=\sum_{i<L}h_i z^i$ including all prior losses, so $F=P_p+z^t H$. Then
$L\ge 10\log X-\log y$ and at least $L/2$ tail dates are odd for large $X$.
Indeed for their count $j$, $2^L T^L y=3^j y$ times the reciprocal tail
loss, at most $3^j y e^{168}$, and $\theta<2$. Hence $\sum h_i\ge e^{-168} L/2$.

Choose a smooth $0\le f\le1$ supported inside $I$, equal to one near 1, with
$(\int f^2dm+1)/(4\gamma)>B_I-e^{-336}/8$. Such cutoffs follow by shrinking
the endpoint strips. For any smooth function $g$ used here $\sum_j |j||\widehat g(j)|<\infty$ by three integrations by parts. Summing
coefficients of $fH$ at indices $0,\ldots,L-1$ gives $\sum h_i+O_f(1)$,
since $\sum\widehat f(j)=f(1)=1$ and a shift by $j$ misses at most $|j|$
entries. Orthogonality and Cauchy-Schwarz give $\|fH\|_2^2\ge e^{-336}L/8$
for sufficiently large $L$. Across the join the cross integral between
$fP_p$ and $fz^t H$ is $O_f(1)$, since each separation $j>0$ occurs at most
$j$ times and the coefficients are bounded by one. Therefore
$$
 J_I(F)\ge\|fP_p\|_2^2+e^{-336}L/8-O_f(1).
$$
Use (11), $L\ge9\log p$ for large $X$, and then tightness. Every escaping
member except a set of vanishing relative mass exceeds the threshold in
(12). The bounded members have vanishing mass above it by (11). This proves
(12). The separation uses the contribution at frequency 1. The much smaller
fixed-pin estimate on arcs disjoint from 1 remains useful precisely where
this argument has no such contribution.

### 6.4. Every open arc with only logarithmic observation time in the mean

There is also a way to remove the initial energy directly and still
distinguish the edited periodic patterns. Put $n=\lceil\log X\rceil$, and
use the continuous piecewise linear taper $\psi$ which is zero outside
$[9,41]$, one on $[10,40]$, and linear in between. With $c_i$ the
unrestricted loss coefficients at shortcut dates, measure
$$
 H_{p,X}(z)=\sum_i\psi(i/n)c_i z^i,\qquad
 \lim_{X\to\infty}\mathbb M_X\min(1,U J_I(H_{p,X}))=\rho              \tag{13}
$$
for every open arc $I$, with $U$ from §4. This measurement uses just the
first $41n$ shortcuts and is unchanged by taking $R\ge X^{43}$ for large
$X$. Indeed all observed heights are at most $X2^{41n}$. In particular a
liminf of zero in (13) is another equivalent of L529, requiring neither an
exit flag nor a doubly iterated limit over boxes and starts.

For bounded members whose cut target $y$ is in a fixed finite range, the
energy tends uniformly to zero. At least $n$ dates of the continued fixed
path have elapsed by the start of the taper, and the finitely many bounded
continuations have square summable tails. For escaping members in the same
finite range, on the plateau the weights remain at least $\eta$. On
$[11n,40n)$ the changes of the weights over $m$ preceding dates tend
uniformly to zero. Indeed $t\le8n$ and each of the finitely many escaping
futures leaves every finite set, so each length-$m$ loss tends to one.

There is at least one incorrect prediction there for all large $X$.
Otherwise among the memory states at dates $11n$ through $11n+K$ two
coincide. Their future bits agree for at least $29n-K$ dates by
deterministic prediction. The two distinct positive integers at those dates
must then agree modulo $2^{29n-K}$, impossible since both are at most
$2^{11n+K}X$. At such an error the coefficient estimate in §4 applies
because the preceding $m$ dates are on the plateau and all coefficients
everywhere are bounded by one. Thus $|\widehat{fH_{p,X}}(i)|\ge\eta/8$ at the
error date $i$, implying $UJ_I(H_{p,X})\ge1$. Tightness of the targets and partial
summation prove (13).

For a fixed edited ray of §2 the tapered energy instead tends to zero on
every closed arc avoiding the third roots of unity. The exponentially small
part contributes $o(1)$ in absolute sum. For each of the at most three
characters of the periodic part, the geometric sum with taper is bounded by
$4/(n|1-z\zeta|^2)$, $\zeta^3=1$, by multiplying twice by $1-z\zeta$. The
second differences of the sampled taper have absolute sum $4/n$. This is why
one can remove the edges of the observation window without losing the native
obstruction. It is a fixed-ray comparison, with no transfer of the native
density argument to edited laws.

## 7. Reflected rows and their poles

Use odd time here and below. On counting $\ell^2$ of the positive odds put
$D_+e_x=(3/2^{g(x)})e_{Sx}$. Each fixed gap gives a partial injection,
so $\|D_+\|\le\sum_{g\ge1}3/2^g=3$. For each positive odd $m$ choose
any positive odd $y\equiv-m\bmod 3^n$ and put
$$
 A_n(m)=\sum_x |(D_+^n)_{yx}|^2,\qquad
 \mathcal A(u)=\sum_{n\ge0}u^n\sum_{m>0\ {\rm odd}}m^{-16}A_n(m).
$$
The inverse step $(2^gy-1)/3$ with $g\ge1$ is allowed exactly when
integral, and then gives a positive odd integer. The reflected step
$(2^gm+1)/3$ has the same test, with the two outputs still negatives
of each other modulo $3^{n-1}$. Iteration identifies all gap lists with
those ending at $m$ under $S_-$, the odd return for $3x-1$. Each list
counts once since the forward map determines the gaps. In particular
the row sum is independent of the representative. Compare
[[theory/models_computation/tao_power_rate/L15547_reflected_series_for_a_dyadic_ray/_index|L15547 on first visits to one under the reflected shortcut]].
Here all positive odd labels are used with squared slopes.

For $r>3$ average $r^2\|e_y^*(re^{i\theta}-D_+)^{-1}\|_2^2$ over
the circle with $y\equiv-m\bmod 3^N$. The Neumann series and
orthogonality give the stated row coefficients through order $N$ in
$u=r^{-2}$. The bound $9^n$ on every squared row norm permits the
limit and weighted sum over $m$. Only this scalar germ is continued.

On $x_i=S_-^ix$ write $d_-(x,n)=3^n2^{-G_n}$ with $G_n$ the
total reflected delay. Then
$$
 d_-(x,n)=(x_n/x)\Gamma(x,n),\qquad
 \Gamma(x,n)=\prod_{i<n}\frac{3x_i}{3x_i-1},\qquad
 [u^n]\mathcal A=\sum_x x^{-2}x_n^{-14}\Gamma(x,n)^2 . \tag{14}
$$
For distinct odd departures $\Gamma(x,n)\le C_0=e^{252}$. Indeed
the shortcut path through the last such departure is simple, since
repeated even sites would lead to repeated odd sites. In the octave
$[2^j,2^{j+1})$ allow $j$ final sites. For the others with at most
$3j/5$ odd steps in the next $j$ bits, the distinct images are at most
$2\cdot3^{3j/5}$ by the nonpositive offset. The other words cost at
most $(5/2)^j(3/2)^{-3j/5}$ by weighting ones by $3/2$ and using the
parity bijection, unchanged by the sign since the slopes are unchanged.
Thus there are at most $5(99/50)^j+j$ sites by fifth powers. Sum
$\ln(3x/(3x-1))\le1/(2x)$ to get at most $(500+2)/2<252$.

For a primitive reflected cycle $C$ write $l$ for its length, $G$ for
its total delay, $b_C=3^l2^{-G}=\Gamma(m,l)>1$ for $m\in C$ and
$\lambda_C=b_C^{2/l}$. If $x$ first enters $C$ at date $t$, set
$f_x(n)$ equal to its summand in (14) from $t$ onward and extend
backwards by $f_x(n+l)=b_C^2 f_x(n)$. Define
$$
 q_C(n)=\sum_{x\ {\rm entering}\ C}\lambda_C^{-n}f_x(n),\qquad
 Q_{C,\zeta}=l^{-1}\sum_{j=0}^{l-1}q_C(j)\zeta^j,\quad \zeta^l=1.
$$
The first sum is periodic in $n$. For each start, summing its normalized
terms on $[t,t+l)$ costs at most $C_0^4x^{-2}\sum_{m\in C}m^{-14}$
by the bounds on the approach and the partial lap. This also bounds
its contribution to the sum of absolute Fourier amplitudes.

In (14) collect the actual terms strictly before entry, or all terms
if there is no entry, and subtract the backward extensions strictly
before entry. Call the resulting series $W$. For each start the actual
terms cost at most $2C_0^2x^{-2}$ by distinctness, and the subtracted
terms cost at most
$$
 C_0^4x^{-2}\frac{\sum_{m\in C}m^{-14}}{b_C^2-1}
 \le 6C_0^4x^{-2},
$$
since $b_C\ge1+1/(3\min C)$ and $(\min C)\sum_{m\in C}m^{-14}\le2$.
Thus finite Fourier inversion and geometric summation near zero give
$$
 \mathcal A(u)=W(u)+\sum_C\sum_{\zeta^l=1}
   \frac{Q_{C,\zeta}}{1-\lambda_C u/\zeta},\qquad
 \sum_n|[u^n]W|+\sum_{C,\zeta}|Q_{C,\zeta}|<\infty . \tag{15}
$$
There are finitely many cycles per length, since
$2^G=\prod_{m\in C}(3-1/m)<3^l$ bounds the gap lists and each affine
list has slope other than one. As $\lambda_C\le C_0^{2/l}$, the
fractions converge normally off locally finite candidate poles in the
open disk. The residue is $-u_0$ times the sum of coincident amplitudes.
Every positive real candidate survives by positivity. On $|u|=1$ group
by cycle. The numerator $\sum_{j<l}\lambda_C^jq_C(j)u^j$ is bounded
by $C_0^2\sum_{j<l}q_C(j)$ in modulus, and $|1-b_C^2u^l|\ge b_C^2-1$.
The preceding minimum estimate gives absolute uniform convergence of
these groups on the circle itself, without passage through any poles.

### The ten inner poles

In the disk
$$
 |u|<(60002/60003)^2 \tag{16}
$$
the equations are $u=4/9$, $u^2=(8/9)^2$ and
$u^7=(2048/2187)^2$. Here are the finite bounds used to check all
phases in the [[theory/models_computation/tao_power_rate/L16001_arc_energies/evidence/_index|first-hit and cyclic inverse calculations]].
Iterate every positive odd $x\le N_0=20000$ until the first of
$1,5,17$. The counts are $3258,3238,3504$, with maximum time $110$.
Their laps are $(1)$, $(5,7)$ and $(17,25,37,55,41,61,91)$ with
delays $1,3,11$. All other cycles have minimum at least $20001$,
so every gain is at most $60003/60002$. The three displayed radii
are distinct and interior by taking powers.

Let $H_m(u)$ sum $d_-(x,j)^2u^j$ over first hits at $m$, including
time zero. It has absolutely summable coefficients by (14) and
simplicity. The full terminal series for $m\in C$ equals
$H_m(u)/(1-b_C^2u^l)$ by padding with laps. For $m=5,17$ put
$a=b_C^{-2/l}$. On a simple path to either terminal,
$\Gamma(x,j)a^{j/2}<2$. Indeed 1 cannot occur, the product of gains
over all odds from 3 through 49 is below two and all later gains
are at most $153/152<b_C^{1/l}$.

Take $D=10^{12}$ and $s=\lfloor Da\rfloor$, respectively
$888888888888$ and $981412901043$, checked by powers. For each
$k\bmod l$ sum $\lfloor Dd_-(x,j)^2(s/D)^j\rfloor$ over the above
hits at $m$ with $j\equiv k\bmod l$, then divide by $D$ to get $c_k$.
Exact elimination in $\sum_i c_{k-i}v_i=1_{k=0}$ with cyclic indices
gives the following certificate. In order starting with residue zero,
the two lists of integers $D c_k$ are

~~~text
1345808621128 685163796517
1355523347700 772852972117 456399753232 923062254663 184334611330 303414460999 641671014178
~~~

The two solutions satisfy $\|v\|_1<3$ and
$$
 \|v\|_1\left(4m^2/N_0+\#\mathrm{hits}/D+110\cdot8m^2/s\right)<1/5 .
$$
The parentheses bound $|H_m(a\zeta)-\sum_k c_k\zeta^k|$ by the
reciprocal-square tail, floor loss and $1-(s/(Da))^j\le j/s$.
The cyclic polynomials of $c,v$ multiply to one at $\zeta^l=1$,
so no numerator vanishes. For $y=S_-^im$ with $0<i<l$, paths
visiting $m$ and ending at $y$ have a visit to $m$ exactly $i$
steps before the end. Paths avoiding $m$ are simple and give a
regular term. Hence the other weighted residues relative to the one
at $m$ have total modulus at most $4\sum_{y\in C,\ y\ne m}(m/y)^{14}<1$
on either lap, using the same partial gain bound. Positivity handles
the fixed point.

## 8. A fixed input congruence for each row

Let $M_m$ be the least power of three above $2^{800}m^2$. In
$\mathcal A$ choose $y\equiv-m\bmod 3^n M_m$ and retain only input
columns $x\equiv-m\bmod M_m$, giving $\mathcal B$. Reflection leaves
the input class $m\bmod M_m$ in the minus map. Restrict $H_m$ to
that class, calling it $H_m^*$. Lap padding preserves the input.
For noncycle terminals only first hits occur. In either case the
constant is one and
$$
 \sum_{j\ge1}|[u^j]H_m^*|
 \le C_0^2m^2\sum_{x>M_m}x^{-2}\le C_0^2m^2/M_m<1/4
$$
by $e^2<8$. This also gives compact convergence of the weighted
terminal sums off the candidate poles. At any candidate $u_0$ the
normalized residue $-\operatorname{Res}_{u_0}\mathcal B/u_0$ differs
from $\sum_{C:\ b_C^2u_0^l=1}l^{-1}\sum_{m\in C}m^{-16}$ by at most
a quarter of that number. All phases survive even in collisions.
Infinitely many cycles force unbounded lengths, giving increasingly
fine root grids with radii tending to one. No arc then admits
meromorphic extension. Also $(1-s)\mathcal A+s\mathcal B$ has every
phase for $0<s\le1$ outside a countable set, since each candidate
excludes at most one parameter. This gives no such assertion at zero.

## 9. Entire errors and reciprocal measurements

Fix $c\in\{-1,1,5,7,17\}$. Use all positive odd labels $m$,
optionally restricting to $\gcd(m,c)=1$, or omitting 1 when $c=1$.
For $n\ge1$ put $M_n'=3^{n^2+10n}$ and choose a positive odd native
row $y$ with $cy\equiv m\bmod 3^nM_n'$. Retain columns with
$cx\equiv m\bmod M_n'$ and total delay $G\le5n$. For
$\sigma\in\{-1,0,1\}$ multiply each nonzero squared entry of $D_+^n$
by $(3^n2^{-G})^{2\sigma-2}$, then sum with row weights $m^{-16}$
to get $[u^n]\mathcal T_{c,\sigma}$. Set the constant to zero.
The entry determines $G$. The reciprocal case reweights each entry.

Starting at $m$ apply the auxiliary inverse $v\mapsto(2^gv-c)/3$
along the same list of gaps. Integrality agrees at each step by
the congruence to $c$ times the native value, losing one trit per
division. Allow signed odd auxiliary values, as a positive label can
have a negative predecessor. No odd site has $3v+c=0$. The last
auxiliary value $v$ satisfies $v\equiv m\bmod M_n'$ exactly for the
selected inputs. The diagonal $v=m$ means a positive cycle through
$m$ of length dividing $n$ under the odd return for $3x+c$, since
the positive odds are forward invariant. Conversely every such lap
survives, as its duration satisfies $2^G=\prod_{x\in C}(3+c/x) \le20^l<2^{5l}$. Also $\gcd(x,c)$ is preserved since $c$ is odd and
prime to three.

For each primitive cycle put $s_C=3^l2^{-G}$ and
$w_C=\sum_{m\in C\ {\rm selected}}m^{-16}$. Summing repetitions gives
$$
 \mathcal T_{c,\sigma}(u)=E_{c,\sigma}(u)
 +\sum_C w_C\frac{s_C^{2\sigma}u^l}{1-s_C^{2\sigma}u^l}. \tag{17}
$$
For the off-diagonal error, backwards iteration gives
$|v|\le2^G(m+17)$ since after factoring out $2^G$ the additive terms
cost at most $17\sum_{i\ge1}2^{-i}$. Thus
$M_n'\le|v-m|\le2^{5n+1}(m+17)$ and
$m\ge H_n=M_n'2^{-5n-2}\ge17$. There are at most
$\binom{5n}n\le2^{5n}$ gap lists by marking partial sums. Each term
before row weighting is at most $2^{10n}$. Integral comparison gives
$0\le[u^n]E_{c,\sigma}\le2^{15n+1}H_n^{-15}$, proving entireness.
For $c=-1,\sigma=1$ the cutoff may even be omitted. For $m<M_n'/2$ each
off-diagonal reflected input exceeds $M_n'$ and contributes at
most $(3/2)^{2n}(m/v)^2$ before weighting by $m^{-16}$, by (14).
For larger $m$ use the same individual bound but sum over all
$v\ge1$, with $\sum_v v^{-2}\le2$. After summing in $m$ the two
ranges cost $O((3/2)^{2n}(1/M_n'+(M_n')^{-13}))$, again sufficient.

Choose $\sigma=1$ for $c=-1$ and $\sigma=-1$ for $c>0$. Then
$s_C^{2\sigma}>1$ by the lap identity, and
$\ln s_C^{2\sigma}\le12(1+\ln l)$ by distinctness and the bounds
$\ln(1+c/(3x))\le c/(3x)$ for $c>0$ and
$\ln(3x/(3x-1))\le1/(2x)$. There are finitely many cycles per length
by the duration bound and uniqueness of each affine fixed point.
Long-cycle radii tend uniformly to one. Since $\sum_C w_C\le2$,
(17) converges normally in the disk away from locally finite poles.
At any selected root $u_0$ differentiation gives
$$
 \operatorname{Res}_{u_0}\mathcal T_{c,\sigma}
 =-u_0\sum_{C:\ s_C^{2\sigma}u_0^l=1}w_C/l . \tag{18}
$$
Finitely many selected cycles give global meromorphy. Infinitely
many give a meromorphic natural boundary by the root grids in
Section 8. For $\sigma=0$ the same dichotomy follows from
$$
 \lim_{r\uparrow1}(1-r)\mathcal T_{c,0}(r\zeta)
 =\sum_{C:\ \zeta^l=1}w_C/l,\qquad |\zeta|=1 . \tag{19}
$$
Indeed $(1-r)r^l/(1-r^l)\le1$ gives domination, and unbounded
lengths give dense boundary singularities.

For $c=1$ omit 1 and take $\sigma=-1$. Absence of an additional
positive cycle is equivalent to entireness, to absence of a pole on
$(0,1)$ and to superexponential coefficient decay. The different
offsets measure different lattices. For instance the laps at 19 for
$c=5$, at 5 for $c=7$ and at 1 for $c=17$ give respectively
$u^3=(27/32)^2$, $u^2=(9/16)^2$ and $u^2=(9/128)^2$.
These measurements leave L526 and L529 open.
