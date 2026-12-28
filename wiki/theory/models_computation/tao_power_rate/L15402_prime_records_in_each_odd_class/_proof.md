---
name: theory/models_computation/tao_power_rate/L15402_prime_records_in_each_odd_class/_proof
desc: |
  Compare each short run against a product of binary words.
  Three nested projections control gaps, coefficient heights,
  and the cost of the Fourier expansion. Squaring the projected
  coordinates keeps the error independent of the record size.
tags: []
sources: []
created: 2026-12-26T08:23:12Z
updated: 2026-12-26T08:23:12Z
---

# theory/models_computation/tao_power_rate/L15402_prime_records_in_each_odd_class/_proof

***

We prove the class comparison in
[[theory/models_computation/tao_power_rate/L15402_prime_records_in_each_odd_class/_index|L15402]].
The [phase bound](phases.md) uses the rational Subspace Theorem.
The [neighbor calculation](neighboring_lengths.md) uses the
comparison with its error relative to the selected prefixes.

## 1. Two comparison laws

Write $N=\log_2 X$, $c=1/200$, $\epsilon=1/100000$,
$Q=2^u\le X^\epsilon$, $R=2^{\lfloor8\epsilon N\rfloor}$,
$L=\lfloor X^{1-c}/R\rfloor$. Fix an odd class $a\bmod Q$.
On $(X,2X]$ in that class take the probability laws $I$ and
$P$ with weights $1$ and $\Lambda$, respectively.
Use the dyadic prime estimate (D) of the card. The respective
normalizing sums are asymptotic to $X/Q$ and $2X/Q$.
The weighted law differs from uniform primes by $o(1)$ in
total variation. Higher prime powers contribute at most
$O(\sqrt X\log^2 X)$, and on primes $\ln x=\ln X+O(1)$.

For $|F|\le1$ on $(X,3X]$ put
$$
 \mathcal A F(x)=\frac1L\sum_{0\le j<L} F(x+Rj).
$$
Then
$$
           (\mathbb E_P-\mathbb E_I)\mathcal A F=o(1).            \tag{1}
$$
For a site $z$ in the class with $X+RL\le z\le2X$, its
preimages are the integers in $(z-RL,z]$ in its class modulo
$R$. By (D), $P$ followed by the random shift puts mass
$(1+o(1))Q/X$ there, as does $I$ followed by the shift.
At the ends both probabilities per site are $O(Q/X)$ by
the same window bound and positivity. This proves (1) and
dominates both shifted laws by a constant times the uniform
law in the class on $(X,3X]$.

We shall approximate an arbitrary test of the record under
all four laws at once. Extend the last starting interval to
$3X$. Use the same list of shifts and dates throughout. Let
$$
 \theta=\log_2 3,\quad \gamma=1-\theta/2,\quad
 B=\lceil N^{2/3}\rceil,\qquad
 t_*=(1-c/6)N/\gamma+O(1)
$$
with $t_*$ rounded to even. Take times relative to $u$ from
now until the end of Section 6.

For each shift $d$ the row starts at $x+d\in[X/2,4X]$.
The count $j_0=J_u(x+d)$ is prescribed by the class, and
$$
 Y=T^u(x+d)=3^{j_0}(x+d)/Q+U_u,\qquad 0\le U_u\le(3/2)^u.
$$
Indeed a departure of parity $b$ updates the additive offset
to $(3^b U+b)/2$. Thus $Y\asymp 3^{j_0}X/Q$ and has odd
slope $3^{j_0}$ in $y=(x-a)/Q$. The same affine formula
shows that the first $l$ departure bits permute the classes
modulo $2^l$. Once the first $i$ bits are fixed, increasing
the start by $2^i$ changes the site by the odd number
$3^{J_i}$, toggling the next bit.

## 2. Sampling one run

For even $t>0$ bounded below by a fixed positive multiple of
$N$, through $t_*+cN/100$, put
$$
 \rho_t=3^{t/2-B}2^{-t},\qquad w+v=\rho_tY,\qquad
 w\in\mathbb Z,\quad 0\le v<1 .
$$
At zero use $\rho_0=1$, $w=Y$, $v=0$ and omit $B$ from
exponents involving the buffer. A run of length $l\le cN/100$
observes $w\bmod 2^l$ and one of $2^{o(N)}$ interval cells
of $v$, possibly depending on this word.

Under uniform integers in the class on either interval the
law has total variation error $o(1)$ from a uniform word and
an independent uniform fraction, keeping $v=0$ at zero.
For each of the four laws of Section 1, a nonnegative test
has expectation at most a fixed constant times its mean in
this model plus $o(1)$ times its supremum. The constant is
independent of the subdivisions. These statements concern
one run at a time.

For $t\le N/2$ expose $y\bmod 2^{t+l}$. The integer law is
uniform to error $O(Q2^{t+l}/X)$. The prime weights, apart
from higher powers of negligible total mass, are dominated
by a constant times that law on the residues. Indeed use
the elementary sieve bound in
[[theory/models_computation/tao_power_rate/L15400_prime_orbit_records/_proof|the proof of L15400]]
at modulus $Q2^{t+l}$, where the number of terms in the
progression exceeds $X^{2/5}$. No short-interval hypothesis
of that result is needed for the upper bound. The numerator
of $\rho_t Y$ has odd slope for large $X$, so the uniform
residue gives a uniform word and an independent fraction on
the mesh $2^{-t}$. Passing to continuous cells at positive
$t$ costs $2^{-t+o(N)}$.

For $t>N/2$ the increment $s=\rho_t3^{j_0}$ in $y$ is at most
$X^{-9/100}$ and the length traversed is at least $X^{c/7}$.
Indeed $1/5<\gamma<1/4$ and
$$
 \log_2(sX/Q)\ge
   (c/6-\gamma c/100-\epsilon)N-O(B)>cN/7 .
$$
For uniform integers add an independent uniform displacement
in $[0,1)$ to $y$. Complete periods give error
$O(2^l/(sX/Q))$. Undoing the displacement crosses a boundary
with probability at most this error plus $O(s2^{o(N)})$.
For primes take the preimages in $y$ of all the cuts within
each integer part. Extend each resulting interval of length
below $X^{1/25}$ to that length. The sieve bound, now at
modulus $Q$, bounds the probability by a constant times
the enlarged length times $Q/X$, with higher prime powers
again omitted once in total. The total enlargement costs
$O((sX/Q+1)2^{o(N)}X^{1/25}Q/X)=o(1)$. For the original
lengths the continuous comparison applies. This proves
the assertions, including the shifted laws by Section 1.

## 3. Reading from rounded counts

Use a node at relative date $t$ with integer parameter
$j=O(\sqrt N)$, site and cumulative count
$$
 Z(t,j)=\lfloor 3^{t/2+j}2^{-t}Y\rfloor,\qquad
                       j_0+t/2+j.
$$
At zero take $j=0$. Take an even run length $l$ proportional
to $N$ with $t+l\le t_*$, and an even delay
$h=\lambda N+O(1)$ for a sufficiently small fixed $\lambda>0$,
with $l+h\le cN/100$. Use the update
$$
           y'=j+J_l(3^{j+B}w)-l/2                               \tag{2}
$$
at positive $t$, using $Y$ at zero. Only the low $l$ bits of
$w$ enter (2). In the single-run model this has the law of
$j$ plus a centered binomial.

Here and below we use
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]].
For sites $z,3^g z+I'$ with respective count offsets $0,g$,
$g\ge0$, and $z$ uniform modulo $2^h$, the chance of failing
to agree in both site and cumulative count by $h$ is
$$
       \ll\frac{1+g+\sqrt{\ln(2+|I'|/(1+3^g))}}{\sqrt h}.        \tag{3}
$$
The identical pair has no failure. Arbitrary positive lifts
work, since increasing $z$ by $2^h$ adds the same final
quantity whenever adjusted counts agree. Thus any odd slope
in the unread uniform bits works as well.

Fix $v$ in the model of length $l+h$. At positive $t$ the
site $z=Z(t,j)$ differs from $3^{j+B}w$ by
$\lfloor3^{j+B}v\rfloor$. By (3), (2) agrees with
$j+J_l(z)-l/2$ except with probability
$O(\sqrt{(1+B)/l})=o(1)$. At zero the agreement is exact.

On the range covered by a grid, round $y'$ to $j'$ with
error at most $b\sqrt N+1$. For an initial run we may instead
hold $j'=0$. Put $z'=Z(t+l,j')$, $k=J_l(z)-l/2+j-j'$,
and $P'=3^{l/2+j'-j}2^{-l}<1$ for large $X$. With floor
fractions $v_1,v_2$,
$$
 T^l z=3^{J_l(z)}2^{-l}z+U_l,\quad
 z'=P'(z+v_1)-v_2,\quad
 \frac{|T^l z-3^k z'|}{1+3^k}\le U_l+1 .
$$
After fixing $v$ and the first $l$ bits of $w$ the sites
$T^l z,z'$ have slopes $3^{J_l(z)+j+B}$ and
$3^{l/2+j'+B}$ in the unread quotient, omitting $B$ at
zero. Their exponent difference is $k$. In increasing order
of adjusted count this is a pair of gap $|k|$ and integral
intercept, whose normalized size is bounded by the displayed
ratio. The offset has bounded square-root moment under fair
bits. Indeed the conditional expectation of $\sqrt{U_{i+1}}$
is at most
$(1+\sqrt3)\sqrt{U_i}/(2\sqrt2)+1/\sqrt2$, with coefficient
less than one.

Average (3) over the exposed data. On the covered range
the probability of failure of either equality
$$
 T^{l+h} z=T^h z',\qquad
 j+J_{l+h}(z)=l/2+j'+J_h(z')                                   \tag{4}
$$
is $O(b/\sqrt\lambda)+o(1)$. For the hold the bound is
$O(\sqrt{l/h})+o(1)$ by the mean absolute binomial deviation.
These are unconditional error bounds. They transfer by
Section 2. For fixed word the first floor uses at most
$1+3^{2B}$ cuts of $v$, and within each such part the second
uses at most one since $P'<1$. A lift by $2^{l+h}$ leaves the
tested counts unchanged and adds the same amount to both
sites in (4) when the counts agree.

For a fixed number of positive even endpoints through $t_*$
bounded below by a fixed multiple of $N$, use separate
histories to each. First hold through $\tau_0 N+O(1)$ steps
with $\tau_0$ sufficiently small relative to $\lambda$.
Divide the rest into a fixed number of even runs of lengths
proportional to $N$ and at most $cN/400$. Choose each grid
after the finite input list at that stage is fixed. Binomial
tails make the uncovered error arbitrarily small by taking
the range large in units of $\sqrt N$. Then take $b$ small
for the covered error, summing over the entire input list.
Use fixed defaults outside the grid. The number of nodes at
each stage is bounded independently of $X$. This makes the
probability of any error as small as desired simultaneously
under the four laws. No run is conditioned on prior success.
The delays check agreement at the indicated future dates
without advancing the next node. By persistence and transitivity
the last node agrees with the actual path by its date plus $h$.

## 4. Exact observations on panels

Through $t_*$ every node lies between $X^{c/6-2\epsilon}$
and $X^{1+2\epsilon}$ for large $X$. At $t_*$ it is at most
$X^{c/6+2\epsilon}$. These follow from the bounds on $Y$
and $j=O(\sqrt N)$. Since $T^i z\ge2^{-i}z$, no path in
(4) can visit $[1,K]$ before its comparison ends, nor can
the prescribed prefix. In particular the original and
terminal paths give the same first entrance on success,
including nonentrance.

Split relative dates at an integer in
$$
       [t_*+cN/800,\ t_*+cN/500].
$$
Choose it a distance at least a fixed positive multiple of
$N$ from each deterministic interval endpoint and probe date,
by deleting sufficiently small neighborhoods. This is before
$n-u$. Take $\lambda$ small enough that the split follows
$t_*+h$. From the split onward use the terminal node. The
same size bound excludes a visit through the split on success.

We give two facts about fair scores, which are simple symmetric
walks. For a strip of width $a_N=o(\sqrt N)$ at the maximum
or minimum on an interval of length $\gg N$ and $O(N)$,
the probability of a strip date in a fixed subinterval of
length $w$ with at least one remaining side of length
$\gg N$ is
$$
               O((1+a_N+\sqrt w)/\sqrt N).                       \tag{5}
$$
Indeed the maximum of a walk of length $m$ is at most $z\ge0$
with probability $O((1+z)/\sqrt m)$ by reflection and the
largest binomial atom. More explicitly, reflection after
hitting $\lfloor z\rfloor+1$ leaves a central interval of
at most $2\lfloor z\rfloor+2$ endpoint values for that
probability. The expected maximum is $O(\sqrt m)$ by the
same reflection bound on the upper tail and the second
moment of the endpoint. Start at the shared end of the
subinterval and the longer side, reversing time or sign as
needed. The long maximum must be at most $a_N$ plus the
independent short maximum. This gives (5).

Also each strip has diameter $o(N)$ in probability. For
any fixed $\delta>0$ split into finitely many blocks of
length at most $\delta N/4$. Two dates separated by
$\delta N$ require two blocks separated by at least
$\delta N/2$ whose corresponding extrema differ by at most
$a_N$. Given their internal increments the difference is
a translate of a sum of fair signs across the gap. Its
probability of lying in this range is $O_\delta((1+a_N)/\sqrt N)$.
Sum over the blocks. These estimates are uniform for moving
endpoints with the stated length bounds.

If an interval starts before $d_0N$, omit dates before
$d_0 N$ in reading its strips. The cost tends to zero as
$d_0\downarrow0$ after $X\to\infty$. Indeed bound this event
on the shorter interval from its left endpoint to $b_0N$
where $b_0$ is fixed below $c/200$ and below half the
minimum relative length. The corresponding initial segment
of the actual path has the domination of Section 2 at zero,
so (5) applies. Keep the prescribed prefix separately.

Divide each remaining early interval into a fixed number of
panels with lengths proportional to $N$ and at most $cN/500$.
For an early panel or probe beginning at $s$, take a history
ending at the largest even $t\le\min(t_*,s-2h)$. Take
$\lambda$ small relative to the earliest dates and panel
bounds. Then $t\gg N$, and the entire read from $t$ through
the last requested departure fits in one even run of length
$l\le cN/100$. This includes every probe word since it is
$o(N)$. The run has length $\gg N$. Starting with the
node's cumulative count, follow $3^{j+B}w$ for this run.
Its agreement with the node by $h$ follows from (3) and
Section 2, uniformly over the finite list of possible nodes.
The requested read starts later than that agreement. Use a
positive lift for any formal zero residue. Counts and bits
read this way are independent of the lift.

For maxima take the largest panel maximum, including the
exact late path when present, and trim each recorded strip
to the requested width below it. A discarded date cannot
enter the joint strip. Minima work in the same way. The
prescribed prefix can be added. For visitor strips read
early panels through the split and trim the exact future at
the hit. Use the cemetery symbol on misses. The argument
also reads the first entrance to any allowed cutoff.

Expand the resulting approximation over all tuples of
rounded histories. A summand tests transitions (2), plus
a joint readout of panels and probes. Each of these factors
is an output of one positive-time run. At any fixed values
of the outputs the remaining bounded function depends only
on the terminal sites, their fixed count offsets, and the
starting interval. Extend it by a step function of $x$ off
the class. The sites are monotone for fixed counts, so the
numbers of changes add across rows. The bound is
$$
        X^{c/5}+O(X^{c/6+2\epsilon})\le X^{c/3}
$$
for large $X$. Invalid records may be given bounded defaults
using only these data.

## 5. Compressing a run with many possible outputs

A run outputs either the truth of a transition, the requested
count and word, or the panel's two strips with their dates,
scores, and outgoing bits. Encode output $z$ by its real unit
vector $\mathbf e_z$. The finite alphabet can grow with $X$.

Split the run into $M$ cells of comparable even lengths with
$M$ fixed. At relative offset $b$ inside the run a cell of
length $f$ uses the word
$$
            U_b=\lfloor 3^{b/2}2^{-b}(w+v)\rfloor\bmod 2^f .
                                                                    \tag{6}
$$
Given $v$, these are independent uniform words in the model.
Indeed once the first $b$ bits are chosen the next word is
the next block of bits times an odd number plus a fixed
offset. Each interior boundary needs at most one cut of
$v$ per whole word, since $3^{b/2}2^{-b}\le1$.

Compose the updates (2) on these words. At current centered
count $j'$ use the $f$ parity bits from $3^{j'+B}U_b$ and
add their count minus $f/2$ to $j'$. For $|j'|>B$ use an
alternating word leaving the count unchanged. Before this
exception the generated parities are fair since each word
is fresh. The centered counts form a martingale at boundaries
with conditional increment variance at most $f$. Starting at
$O(\sqrt N)$ the probability of leaving $[-B/4,B/4]$ is
$O(N/B^2)=o(1)$ by the maximal inequality.

We check the agreement of the composed output with the
whole-word output in Section 4. Even for initial $|j|\le B/4$,
at each interior boundary $b$ the path from $3^{j+B}w$ has centered
count $j_b=j+J_b-b/2$ in $[-B/2,B/2]$ and offset at most
$N^4$, except with probability $o(1)$ at fixed $M$. Use
the binomial tail and the moment bound of Section 3.
Conditional on $v$ and the first $b$ bits of $w$, compare
the site there with
$$
       3^{j_b+B}\lfloor3^{b/2}2^{-b}(w+v)\rfloor .
$$
Both have slope $3^{j+B+J_b}$ in the unread quotient.
Their difference is bounded by $N^4+3^{2B}$ on the stated
event. By (3) the counts and sites agree within
$\lceil N^{5/6}\rceil$ further steps except with probability
$o(1)$. This is shorter than a cell for large $N$ at fixed
$M$. Sum the unconditional errors over the boundaries and
induct, using the agreement of counts to determine the
next composed input.

Thus the final counts agree. For a probe put the starting
date away from the preceding boundary by a fixed positive
fraction of a cell. If needed move an interior boundary
back by a quarter cell, rounding to even. The probe starts
a macroscopic distance after the run start and its subsequent
word has length $o(N)$, so no boundary neighborhood need
meet it. For a panel use (5) on both paths. Except with
probability $o(1)$ neither has a strip date in any of the
boundary neighborhoods. They agree outside them in scores
and bits, hence have identical strips. All these estimates
hold at fixed $M$ as $X$ grows.

The same final-count argument on any consecutive group of
cells of total length $l'\gg N$ gives a useful comparison.
For two deterministic input counts $|j_1|,|j_2|\le B/4$
use the same fresh cell words. Their final centered counts
differ with probability at most
$$
            O((1+|j_1-j_2|)/\sqrt{l'})+o_M(1).                   \tag{7}
$$
Indeed generate the words from one fresh whole word by (6)
starting the offset at zero, with fraction zero. Compare the
two whole-word inputs by (3) with gap $|j_1-j_2|$ and zero
intercept. Here and below $o_M(1)$ denotes a quantity tending
to zero with $X$ for fixed $M$.

Write $F$ for the unit vector of the composed output. Group
the $M$ cells into $m$ consecutive groups of comparable
lengths $\asymp l/m$, and let $F^{(i)}$ denote the output
after independent resampling of group $i$. Then
$$
        \sum_{i=1}^m \mathbb E\|F-F^{(i)}\|_2^2
                         \ll m^{2/3}+o_M(1).                     \tag{8}
$$
To see this, the expected count gap after the resampled
group is $O(\sqrt{l/m})$ by conditional variance. Outside
events of probability $o_M(1)$ the counts lie in $[-B/4,B/4]$.
Allow $s=\lceil m^{2/3}\rceil$ further groups. Except for
the last $s$ choices of $i$, (7) and independence of the
future give probability $O(1/\sqrt s)+o_M(1)$ of failing
to recover the same count by then. The two generated paths
then agree from that boundary, while the earlier unchanged
groups agree as well.

A probe and its $o(N)$ word can meet only $O(s)$ of the
possibly changed windows of $s+1$ groups, for large $X$
at fixed $M$. Each strip in a fair path has diameter
smaller than a group with probability $1-o_M(1)$ by
Section 4, so it too meets only $O(s)$ such windows on
that event. For the resampled copies sum their intersection
probabilities using the common marginal law. A change in
the strips requires an intersection in at least one copy.
The squared distance is at most two. This proves (8) with
leading constant independent of finer subdivision.

Let $E_i$ average over fine word $i$ alone. Write
$$
 F=\sum_S F_S,\qquad
 F_S=\prod_{i\in S}(1-E_i)\prod_{i\notin S}E_i F .
$$
These summands are orthogonal in vector-valued $L^2$.
If $n_m(S)$ counts the groups meeting $S$, the left side
of (8) equals $2\sum_S n_m(S)\|F_S\|_{L^2}^2$ by conditional
variance. Keep only $n_m(S)\le m^{5/6}$. The discarded
$L^2$ norm is $O(m^{-1/12})+o_M(1)$.

Use nested groupings $m_1\mid m_2\mid M$, ending with $M$
individual cells. The three restrictions on the same
orthogonal decomposition commute, and each additional error
is at most the corresponding bound just obtained. After a
stage of $m$ groups one can decompose directly over these
groups. A grouped component is the sum of exactly the fine
components with that group support, so earlier restrictions
are read from this support. Expanding its $1-E$ factors
gives at most $3^m$ signed averages of unit vectors over
all retained supports together. Each average has norm at
most one and uses only selected groups.

For a projected vector $P'$ use the masses $((P'_z)^2)_z$ in
the joint test. For two successive vectors $P',P''$,
including the initial unit vector,
$$
 \sum_z|(P'_z)^2-(P''_z)^2|
   \le\|P'-P''\|_2(\|P'\|_2+\|P''\|_2).
$$
The mean is $O(m^{-1/12})+o_M(1)$ by Cauchy–Schwarz and
$L^2$ contraction under the product law. This avoids a
factor depending on the number of outputs. Section 2
transfers the mean error up to a fixed factor and $o_M(1)$,
since only the fine words and their cuts occur, and all
suprema at fixed $M$ are bounded. The same transfer applies
to the initial substitution of the composed output.

For the joint readout replace one vector of point masses
at a time in their tensor product. First make all initial
substitutions, then all first projections, then all second
projections, then all final projections. At each stage choose
group counts successively so the sum of errors is arbitrarily
small after multiplication by the other current mass bounds
$9^m$ and summation over the fixed histories. This order is
possible because the leading error bounds are independent
of later subdivisions. The $o_M(1)$ errors are taken after
all choices. The even cells can initially be divided as
equally as possible and grouped in equal numbers, with the
single probe adjustment above. All groups retain comparable
lengths with absolute constants.

Expand the squares. Each term uses the union of two allowed
supports per run, meeting at most $2m^{5/6}$ groups at
each stage. At a fixed assignment of these words the
coefficient vector from a pair of signed averages has
absolute mass at most one by Cauchy–Schwarz. The term is
therefore bounded by one and its dependence on $x$ at
fixed assignment has the jump bound of Section 4. The
number of terms before assigning the words is fixed.

## 6. The three length bounds

In addition to the error requirements impose the following
restrictions when choosing the group counts. At any stage
the total selected length in a run, even after squaring,
is $O(lm^{-1/6})$.

First make the sum of the selected first lengths at most
$\epsilon N/10$ across all the runs of any one term.
Bound the number of these first groups by a fixed $D$.
In the relative-time interval $[u+\epsilon N,u+2\epsilon N]$
there is a gap of length at least $\epsilon N/(2(D+1))$
free of these groups. Fix $0<\eta<\epsilon/(10(D+1))$.
There is an integer $v_0\in[\epsilon N,3\epsilon N]$ such
that each selected first group ends by $u+v_0$ or begins
at or after $u+v_0+\eta N$. The gap may vary with the term.

Next make the sum of selected second lengths at most
$\eta N/1000$ and bound their number by $D'$. Choose
$0<\sigma<\eta/(20(D'+1))$ and take $\nu=\sigma/3$ in
[the phase estimate (6)](phases.md). Finally make the
total selected fine length at most $\nu N/4$.

A selected fine cell of length $f$ beginning at $s=t+b$
reads the atom of the $2^f$ equal intervals of the circle
containing
$$
                 3^{s/2-B}Y/2^{s+f}\pmod 1.                     \tag{9}
$$
This follows by substitution in (6). All these exponents
of three are nonnegative for large $X$ since retained runs
start at positive multiples of $N$.

Choose $\zeta>0$ with $(D'+1)\zeta<\eta/1000$. Smooth the
atom indicators by the normalized Fejér kernel of order
$\lceil2^f X^\zeta\rceil$ before expanding assignments.
The mass of displacements larger than
$2^{-f}X^{-\zeta/2}$ is $O(X^{-\zeta/2})$ by integrating
the bound $1/(4\lceil2^f X^\zeta\rceil\|z\|^2)$ for the
kernel. Smaller displacements can change the atom only
when the fraction of $3^{s/2-B}Y/2^s$ is within
$X^{-\zeta/2}$ of an endpoint. Section 2 at date $s$
bounds that probability by $o(1)$. Smoothing preserves
nonnegativity and total mass one. Sum over the fixed list
of selected cells to get $o(1)$ error for the bounded term.

The absolute Fourier coefficient sum of a smoothed indicator
is $O(1+N)$ by the bound $1/(\pi|k|)$ at nonzero frequency
$k$ and the truncation. The number of assignments in a term
is at most $X^{\nu/4}$, so the total absolute coefficient
sum is at most $X^{\nu/4+o(1)}$. Substitution of $Y$ in
(9) gives phases, absorbing constant factors of modulus one,
$$
        Q^2\xi=\sum_{s,f} k_{s,f}\,3^{j_0+s/2-B}2^{u-s-f},
                \qquad |k_{s,f}|\le 2^{f+1}X^\zeta.              \tag{10}
$$
The sum runs over cell occurrences, including repetitions.
Here $j_0$ is the initial count in the particular row.
Terms left of the gap have denominator dividing $2^{v_0}$.
In each selected second group to the right with start $s_0$
and length $l_0$ factor out
$3^{j_0+s_0/2-B}2^{u-s_0-l_0}$. The remaining integer has
absolute value at most a fixed constant times
$2^{2l_0}X^\zeta$ since $s+f\le s_0+l_0$.
The product of their heights, counting each zero as one,
is at most $X^{\eta/20}$. The exponents satisfy (4) of
[the phase calculation](phases.md), with $v=v_0$ there.
That calculation applies term by term, with an overall
saving since $\nu/4<\nu$.

## 7. Passing to the probability laws

Apply (1) to the original bounded test. In the difference
of expectations of $(1-\mathcal A)$ applied to the test,
use the approximation of Sections 2–6. Its errors under
both laws and both shifted laws have arbitrarily small
upper limit, and (6) of the phase calculation makes the
polynomial contribution $o(1)$ after normalization by
Section 1. All choices can be made for the stated fixed
bounds on rows, observations, lengths, and little-oh
envelopes. Taking the supremum over tests gives the class
comparison, also for uniform primes.

On all odd starts, (D) and elementary counting give prime
and odd-integer probabilities $(1+o(1))\,2/Q$ in each
odd class, uniformly. For a union $E$ of classes, sum
the class comparison multiplied by these probabilities,
allowing a different test in each class. The total error
is $o(\Pr_{\rm odd}(E))$ for every nonempty union.
This keeps the prefix itself in the comparison and gives
conditional total variation by division.
