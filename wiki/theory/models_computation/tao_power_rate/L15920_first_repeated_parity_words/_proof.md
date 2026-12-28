---
name: theory/models_computation/tao_power_rate/L15920_first_repeated_parity_words/_proof
desc: |
  Compare ordered words using full octaves. Reserve bits
  to absorb the total count constraint. On infinite tapes
  bound the cost of prescribing bits by stopping the walk.
tags: []
sources: []
created: 2026-12-27T09:59:25Z
updated: 2026-12-27T09:59:25Z
---

# theory/models_computation/tao_power_rate/L15920_first_repeated_parity_words/_proof

***

Use the notation of
[[theory/models_computation/tao_power_rate/L15920_first_repeated_parity_words/_index|L15920]].
Sharing persists. In the formal model append the same suffix
to both words. This preserves compatibility and strict order.
In particular on $S_n$ we have $h_i\ge0$ through $n$ by the
empty competitor. There is strict inequality at positive
dates since $3^j\ne2^i$ there.

## 1. The floor and the octave comparison

Write $P$ for independent bits of bias $p$. For a word of
length $n$ the $P$ mass is $2^{-an+\chi h_n}$ with
$\chi=p\log(p/(1-p))>0$. The fair mass divided by this is
$2^{-\eta n-\chi h_n}$. By
[[theory/g2_divergence/L14061_residue_coverage_in_height_intervals/_proof|L14061, the ballot estimate (2a)]],
under $P$ starting at $s\ge0$, the chance of staying nonnegative
through $t$ and ending at one specified $y\ge0$ is at most
$$
               C(1+s)(1+y)(1+t)^{-3/2}.                            \tag{4}
$$
Without specifying $y$ the bound is $C(1+s)/\sqrt{1+t}$.
Summing (4) against the fair discount on the grid of spacing
$\theta$ gives $O(2^n w_n)$ words with floor zero through $n$.
The same holds with floor $-1$ by translating heights by one.
On the zero floor the fair mass with $h_n>K\ge0$ is
$O((1+K)2^{-\chi K}w_n)$.

A prescribed word of length $t$ specifies one class modulo $2^t$.
Indeed adding $2^t$ preserves those bits and changes the site
at $t$ by the odd number $3^{J_t}$, proving the next step by
induction. Also
$$
 T^i x/x=2^{h_i}\prod_{j<i:\ {\rm bit}\ j=1}(1+1/(3T^j x)).       \tag{5}
$$
Thus the zero floor implies no descent. On no descent through
$n$ the product is at most $\exp(n/(3x))$, so $x>n^2$ gives
floor $-1$ for large $n$.

Set $X_*=2^n n^{512}$. We have $512\eta>1$, for instance
$\theta<8/5$ gives $p>5/8$ and $1-H_2(5/8)>1/512$ by
concavity with $H_2''\le-4$. At this cutoff replace no descent
by the zero floor up to $o(X_*w_n)$ errors. For $x\ge X_*/n$
the product differs from one by $o(2^{-n})$, less than any
nonzero loss of $3^{J_i}/2^i$ below one for $i\le n$.
Smaller starts above $n^2$ contribute at most $n^{511}+1$
lifts per floor-$-1$ word. The starts through $n^2$ cost
negligibly.

Given $\xi>0$, use
[[theory/g2_divergence/L14064_local_tests_and_the_excursion_before_first_contact/_index|L14064]]
to approximate $S_n$ at $X_*$ up to $\xi X_*w_n$ errors by a
test $T_n$ requiring this floor and a decision on $J_n$, bounded
initial and final bits and bounded initial trits. The widths
are fixed for this accuracy. Use this same test under $Q$.

For an initial union of full binary octaves starting at 2 with
total length $U$, the number of errors is
$$
 UQ(S_n\triangle T_n)+
 O_\xi(1+U^{1-\eta}/\sqrt{\log U}+2^n w_n).                        \tag{6}
$$
Indeed count $S_n$ and $S_n\cap T_n$ by
[[theory/g2_divergence/L14450_unrestricted_first_contact_records/_index|L14450 (1),(2)]]
separately for each fixed trit class. A finite first contact
after $n$ records at least the first $n$ letters. Absence,
which records none, costs at most the comparison error since
it has zero formal probability by fair negative drift. The
octave errors sum geometrically to the middle bound. Rounding
class sizes costs $O_\xi(\log U)$, absorbed there. Count $T_n$
alone by the Chinese remainder theorem over the whole interval,
at cost $O_\xi(2^n w_n)$ by the floor count.

For $U$ comparable to either cutoff, the relative middle cost
after division by $Uw_n$ is $O(n(U/2^n)^{-\eta})=o(1)$.
Use contained octaves at $X_*$ with $U\ge X_*/2-O(1)$, then
covering octaves at $X$ with $U\le2X$. By nonnegativity the
formal error is at most $(2\xi+o(1))w_n$ and the integer
probability of error at most $(4\xi+o(1))w_n$, including the
possible start one. For $T_n$ jointly with $O$ the absolute
sum error is $O_{\xi,l,e}(2^n w_n/X)$ by the same rounding
after refining into words and trit classes. Let $\xi$ decrease.
This proves the comparison for $S_n$. Its mass assertion
follows at $X_*$ by the size bound of
[[theory/g2_divergence/L14061_residue_coverage_in_height_intervals/_index|L14061]].

For $E_n$ first work under $Q$ on $S_n$. The endpoint is
tight by the discounted bound. The continuation is independent
and fair, so with arbitrarily small relative loss there is an
odd drop by $n+B$ for sufficiently large fixed $B$, by negative
drift and infinitely many ones. Transfer this bounded test
using $S_n$ and $B+1$ extra bits. On $S_n$ the starts through
$2^n n^2$ cost $O(n^2+2^n n^2 w_n)$ in count by the lowered
floor. On larger starts the product error through $n+B$ is
$O_B(n/x)=o(2^{-n-B})$ since after $n$ the sites are at least
$2^{-B}x$. Thus the signs of drops agree.

The first odd drop $d$ is automatically shared, by itself as
a smaller start or by the empty word. Require $S_n$ and, if
there is a last odd date $i$ in $[n,d)$, also $S_i$.
Persistence makes these tests sufficient and necessary.
Replace each required $S_i$ by its test from (6) at that
deadline. The cutoff condition still holds for fixed shifts.
The resulting decision requires the floor through $n$ and
only bounded end bits, trits, future bits and $J_n$. Round
jointly with $O$ as before. Let $\xi$ decrease at fixed $B$
before increasing $B$. This proves (1) and L14061 gives the
second size assertion at $X_*$.

## 2. Prescribing bits inside the walk

For either event the conditional ordered word law thus has
vanishing total variation error from a law $\mathcal L$
proportional to
$$
 2^{-n}{\bf1}_{\min_{i\le n}h_i\ge0}
 A_n(J_n,\text{first and last }M\text{ bits}),\quad 0\le A_n\le1,  \tag{7}
$$
with normalizing mass $\gg w_n$. Average out the independent
trits and future letters and increase the accuracies by a
slow diagonal choice. All estimates below apply also to
fixed sufficiently accurate tests. The scaled walk interpolates
$h_i/\sqrt{(\theta-1)n}$. Its limit is standard excursion by
(1) comparing to $X_*$, (5) and L14064. Indeed on $S_n$ the
product changes scaled heights negligibly outside $x\le\sqrt X$,
of negligible conditional mass. For this marginal we use the
bridge and radial limits in L14064's proof, including
the arguments from Sections 5.2 and 5.3 of paper 89 cited there.

Write $N$ for the largest tested second start, with
$N\asymp q^{-m/2}$, $D=\lfloor\sqrt N\rfloor$, $L=m^8$.
Choose $M=o(D)$. For any event $U$ on $r=O(L)$ specified
positions and $K\ge0$,
$$
 \begin{aligned}
 \mathcal L(U)&\ll (1+r)^2P(U),\\
 \mathcal L(U,\min_{D\le i\le n-D} h_i\le K)
 &\ll P(U)(1+r)^2(1+r+K)^3D^{-1/2}.                              \tag{8}
 \end{aligned}
$$
Fix an assignment and delete those bits under $P$. The remaining
walk stays above $-r$ and ends within $r$ of the original $y$,
at a specified point once $y$ is fixed. Apply (4), sum on
$y\ge0$ with weight $2^{-\chi y}$ and normalize. For the
second bound split at each possible dip date $i$ with height
$z\in[0,K]$. Use (4) on each side, deleting separately so the
outer factors cost $O((1+r)(1+r+y))$ and the two middle ones
$O((1+r+z)^2)$. Sum over $z,y$ and use
$n^{3/2}\sum_{D\le i\le n-D}(i(n-i))^{-3/2}\ll D^{-1/2}$.
The deleted lengths are $o(D)$.

Reserve the positions $[D,D+L)$. For $r=O_k(m)$ other positions
in $[D,n-D)$ and any fixed bounded Lipschitz test $F$ of the
scaled walk we claim uniformly
$$
 E_{\mathcal L}[{\bf1}_U F]=P(U)E_{\mathcal L}F+o_k(P(U)).          \tag{9}
$$
Reveal all letters except these $r+L$ positions and reveal
$J_n$. If one admissible filling stays above $\theta(r+L)$
in the interior, all fillings of the required count survive.
Indeed no height changes by more, and the exterior is fixed.
Cells without such a path cost $o_k(P(U))$ with $U$ imposed
by (8) and $o_k(1)$ without it. A remaining count more than
$2L^{3/4}$ from $p(r+L)$ forces a deviation above $L^{3/4}$
on the reserve. This costs $O((1+r+L)^2P(U)e^{-2\sqrt L})$
by (8) and independence under $P$. Here the centered bit has
log moment generating function at most $t^2/8$, since the
second derivative is a tilted variance at most $1/4$. Apply
the exponential bound on both tails with $|t|=4L^{-1/4}$.

In every other cell all fillings are equally likely. Each
successive draw without replacement changes either bit
probability from its $P$ value by $O(L^{-1/4}+r/L)$. Both
probabilities under $P$ are bounded below, so assignment
probabilities have ratio $\exp(O_k(rL^{-1/4}+r^2/L))=1+o_k(1)$
to their independent values. The scaled paths differ by
$O((r+L)/\sqrt n)=o(1)$ in each cell. This proves (9).

## 3. Counting runs

For (3) use $N=\max_t N_t$. Assign each $1\le j\le N$
the shortest length $m+t$ with $j\le N_t$. For (2) take
only length $m$ through $N$. The required length is
nondecreasing in $j$. A match with equal predecessors can
shift left, preserving eligibility at the new length. Thus
absence of a run start is exactly the desired simultaneous
tail event. Each assigned window fits under its own deadline.

Discard pairs with distance below $4(m+d)$ or with any observed
position, including a predecessor, outside the region of (9).
Include $i=0$ among those discarded. The expected discarded
count under (7) is
$$
 O_d\big(m^2((D+L+m)Nq^m+mNp^m)\big)=o(1).
$$
Indeed disjoint copies cost at most $q^m$ under $P$. At
distance below $m$ the first stretch of that distance forces
the next $m$ letters at cost at most $p^m$. Apply (8).

Under $P$ a retained run start has probability $(1-q)q^{m+t}$.
Write $\Lambda$ for the sum. Each newly covered second start
$j$ has $j$ possible first starts before exclusions. Summing
$j$ from the previous largest threshold plus one to each new
maximum gives
$$
 \Lambda\longrightarrow
 \tfrac{1-q}{2}\sum_{t=0}^d q^t(R_t^2-R_{t-1}^2).                 \tag{10}
$$
For (2) the limit is $(1-q)u^2/2$.

Call pairs neighbors when they share any observed position.
Including a pair with itself, the sum of products of neighbor
probabilities is $O_d(mN^3 q^{2m})$. For distinct neighbors
the sum of joint probabilities is
$$
 O_d(mN^3 q_3^m+m^2 N^2p^{2m}),\qquad q_3=p^3+(1-p)^3.            \tag{11}
$$
One intersection of observed windows leaves, on keeping only
the first $m$ matching edges of each pair, some $l$ triples
and $2m-2l$ independent pairs. Their probability is at most
$q_3^m$ since $q^2\le q_3$ by the variance inequality.
Two intersections preserve the order of the windows by the
separation. Equal nonzero shifts of magnitude at most $m$
violate the later predecessor test. Larger equal shifts
leave disjoint reduced matches at cost $q^{2m}\le p^{2m}$.
For unequal shifts the $2m$ matching edges form a forest.
Each two alternating edges translate the position by the
same nonzero difference of shifts, so there is no cycle.
Reveal a root per component and each edge forces one new bit.
This gives the second term. Both neighbor bounds decay
exponentially since $p<\sqrt q$ and $q_3<q^{3/2}$ by strict
decrease of the two-coordinate power norms.

In any fixed factorial moment of order $k$, tuples with
disjoint observations give $\Lambda^k+o(1)$ by the product
bound. For the others start with a distinct neighboring pair.
Given all bits exposed so far, each additional pair costs
in summed conditional probability at most
$$
              O_{k,d}(N^2q^m+mNp^m+m^2).
$$
Two fresh windows match independently, one fresh window must
copy $m$ letters, and with neither fresh there are $O_{k,d}(m^2)$
choices. This polynomial cost preserves the saving in (11).
Apply (9) term by term to these bounded moment sums, including
bounded nonnegative Lipschitz path weights. Thus every weighted
factorial moment of the retained count tends to the corresponding
Poisson moment times the limiting path weight. To see this
determines the joint law, tightness follows from the first
moment and the path limit. At any subsequential limit higher
moments give uniform integrability at each lower order. Summing
the binomial expansion of $(1+t)^W$ for the limiting count at
$t>0$ then gives the Poisson generating function times the
path weight. Its coefficients determine the weighted masses.

Transfer bounded tests and the discarded-pair probability by
total variation, without transferring unbounded moments.
This proves (2) and the finite law (3) in the ordered range.
The longest-repeat assertion uses $nq^{m/2}\to q^{v/2}$.

## 4. Reconstructing the required orders at smaller cutoffs

Only here and for the corresponding empirical transfer do we
assume the rational Subspace Theorem at $\infty,2,3$. Use
[[theory/models_computation/tao_power_rate/L14526_first_contact_past_binary_length/_proof|L14526 Sections 1 to 5]]
with its sufficiently small $\epsilon>0$. For
$\log X\ge(1-\epsilon)n$ the event has mass comparable to $w_n$.
Up to arbitrarily small fixed error relative to $w_n$, Section 5
replaces either event by a test requiring the floor and reading
$J_n$, bounded initial and final bits, trits and further bits.
Fix this replacement before computing moments.

Split into its fixed trit classes. On each progression L14526
proof (7) gives absolute sum error $O_F(2^{-\eta n}n^{-F})$
in probability for every fixed $F>0$ against fair bits, on
the profile retaining all letters except the order within
disjoint pairs from $\lfloor n/3\rfloor$ to before
$\lfloor n/2\rfloor$. It allows arbitrary prescribed sets
of counts at each prefix, including inside the pairs, with
terminal height at least $-1$. The floor goes in these tests.
The remaining decision is read on the profile and the class.
Rounding the bounded class weights costs $O(1/X)$. Thus the
fair replacement has mass $\gg w_n$ and yields (7) here.

A tuple for order $k$ uses at most $2k$ intervals of length
at most $m+d+1=O(\log n)$. Merge intersections, enumerate
assignments and prescribe the count just before each interval
and at every step within it. This disjoint refinement has at
most $2^{2k(m+d+1)}(n+1)^{2k}$ alternatives per tuple. Impose
the floor simultaneously. Summing over at most $(N+1)^{2k}$
tuples still costs $o(w_n)$ by choosing $F$ large. This
transfers the retained moments and discarded first moment
between the two replacements. For a path weight choose any
order in each hidden pair. The uniform scaled path error is
$O(n^{-1/2})$, absorbed by the bounded unweighted moments.

Take successively finer accuracies along a diagonal slow enough
for the first $k$ moment comparisons at each stage $k$ and
$M=o(D)$. The profile comparison is in absolute sum, so no
choice depends on the path weight. The true integer marginal
has the excursion limit by L14526. On $S_n$ formula (5) allows
the scaled walk in its place outside $x\le\sqrt X$, negligible
since $\epsilon$ is small. Thus both replacements have this
marginal limit and the argument of Section 3 applies. Return
to the true law only for bounded tests. This gives no ordered
comparison of the entire word in this range.

## 5. Terminal words and infinite survival

Take $y$ with law $\nu$. At length $t$ the expected number of
compatible competitors of gain at least one is at most
$2^{at}2^{-t}$. Each has $P$ mass at least $2^{-at}$ and its
terminal class has mass $3^{-J}\le2^{-t}$. Thus only finitely
many occur almost surely, including the empty word. Equal gains
fix the length and count. Equal offsets then fix the starting
class modulo $2^t$ by integrality of the endpoint, hence the
word by parity lifting. This proves uniqueness.

Write $G$ for the winning gain. No shared date through $n$
is equivalent to the prefix winning at its terminal point, by
persistence. For each length-$n$ word $w$ the image of Haar
measure has density $3^{J(w)}$ on its terminal class. Multiplying
by $2^{-n}$ gives, for bounded measurable $\varphi$,
$$
 E_Q[{\bf1}_{S_n}\varphi(2^{h_n})]
       =\int_{R=n}G\varphi(G)\,d\nu .                              \tag{12}
$$
Use $\varphi(t)=1/\max(1,t)$. By (1) and the discounted tail
from Section 1, a fixed bounded range of $h_n$ carries mass
$\gg w_n$ on $S_n$. Hence $\nu(R=n)\asymp w_n$.

For a fixed prefix $w$ of length $j\le n/2$ and trit cylinder
$B$, (4) on the remainder starting at $h_j$ gives
$$
 Q(w,B\mid S_n)\ll \nu(B)P(w)
 {\bf1}_{\min_{i\le j}h_i\ge0}(1+h_j).                            \tag{13}
$$
Indeed drop the sharing tests but keep the floor, restore the
fair discount at the original endpoint and divide by (1).
The same bound holds given $E_n$.

Under $P$ start the height at $s\ge0$ and kill it at its
first negative value at time $\tau$. By the survival estimate
in Section 1 death occurs almost surely. Put
$V(s)=s-E_s h_\tau$, using the height started at $s$.
The overshoot is at most one and for $s\le1/2$ an initial zero
contributes at least $(1-p)/2$ to its expectation. Thus
$V(s)\asymp1+s$. The centered first step gives
$V(s)=E_s[{\bf1}_{\tau>1}V(h_1)]$. Starting from zero define
$P^\uparrow$ by the consistent densities at horizon $T$
$$
              D_T={\bf1}_{\tau>T}V(h_T)/V(0)                     \tag{14}
$$
relative to $P$.

Take a subsequential weak limit of the laws in (13) on the
compact product of tapes and trits. Every violation has a finite
open witness specifying a prefix and a trit cylinder. The
limit is supported on infinite survival. By (13) and (14) it
is dominated by a constant times $P^\uparrow\times\nu$ on all
cylinders, hence all measurable sets. Integrate its bounded
density over tapes. The resulting density of trit inputs is
positive on a set of positive Haar measure. For almost every
such $z$ divide the original density at $z$ by this marginal.
The resulting probability $\mu_z$ on tapes is supported on
survival and bounded by $C_z P^\uparrow$. We retain these
inputs. In contrast $Q$ itself has zero infinite survival
probability.

## 6. Heights, repetition rate and dimension

Under $P^\uparrow$ a visit to $[0,r]$ at or after $N$ costs
$O((1+r)/\sqrt N)$. Use (14) at the first such visit and sum
over disjoint prefixes surviving through $N$ under $P$. With
$N=2^k$ and $r=\sqrt N/k^{1+\delta}$ these costs are summable.

Under $P$ the chance of an upward increment above $A\sqrt N$
from $N$ through $2N$ is at most $\exp(-2A^2/\theta^2)$.
Use the exponential bound of Section 2 scaled by $\theta$,
stopping the exponential supermartingale at the first crossing
or $2N$ and taking parameter $4A/(\theta^2\sqrt N)$.
For $P^\uparrow$ bound the weight at $2N$ by a constant times
$$
 {\bf1}_{\tau>N}(1+h_N+|h_{2N}-h_N|).
$$
Stopping the centered walk at $\min(N,\tau)$ bounds the
expectation of the first two terms with the indicator by two.
They are independent of the increment event. For the last term
use independence from survival to $N$, (4)'s survival bound,
and Cauchy-Schwarz with increment variance $(\theta-1)N$.
The resulting cost is $O(\exp(-A^2/\theta^2))$. Choose
$A=C\sqrt{\ln(k+1)}$ with $C$ large. Summing the eventual
dyadic increment bounds geometrically and using Borel-Cantelli
for both estimates gives the claimed envelope. A countable
sequence of $\delta$ tending to zero suffices. The lower bound
gives the stated summability.

If $r$ positions are prescribed, stop at death or a horizon
covering them. Under $P$ conditional on their values the total
expected stopped height is at most $r$, since each prescribed
step adds at most one and all others have zero conditional
drift. Dead overshoot costs at most one. By (14) any event $U$
on these positions satisfies
$$
                  P^\uparrow(U)\ll(2+r)P(U).                      \tag{15}
$$
Consequently $b(m)\le M$ costs
$O((1+m)(M^2q^m+Mm p^m))$, summable at $M=\lfloor2^{(c-\delta)m}\rfloor$
for small $\delta>0$. For the converse take batches of
$B=\lceil2^{(c+\delta/2)m}\rceil$ consecutive disjoint $m$-bit
blocks. Under $P$ the number of equal pairs in each batch
has mean $\binom B2 q^m$ and variance $O(B^2q^m+B^3 q_3^m)$
by counting pairs sharing a block. The variance divided by
the squared mean tends to zero since $q_3<q^{3/2}$. Each
batch collides with probability at least half eventually.
The failure probability for the first
$\lfloor2^{(c+\delta)m}/(mB)\rfloor$ independent batches
remains summable even after the full prefix cost in (15).
This proves the almost sure rate and transfers to $\mu_z$.

By (14) the prefix masses under $\mu_z$ are almost surely
at most $C_z(1+h_j)2^{-aj+\chi h_j}=2^{-aj+o(j)}$.
For each $s<a$ restrict to positive mass with the bound
$2^{-sj}$ for every $j$ beyond a common threshold, and with
all the asserted path properties. A cylinder cover at those
scales costs at least that mass in dimension $s$. Arbitrary
sets of diameter $2^{-j}$ lie in such cylinders, and points
have zero mass. This gives the lower bound. The floor cover
of Section 1 has $O(2^{aj}j^{-3/2})$ cylinders of length $j$.
It gives the upper bound and zero critical measure even
before the extra restrictions.

## 7. Adjacent lengths on infinite tapes

We show (3) under any fixed law absolutely continuous with
respect to $P^\uparrow$. First, for an event $U$ on $r$ positions
of indices at least $J\ge1$ and $0\le F\le1$ on finitely many
other positions,
$$
 \left|E^\uparrow[{\bf1}_U F]-P(U)E^\uparrow F\right|
         \ll (1+r)P(U)/\sqrt J .                                  \tag{16}
$$
In (14) subtract the average of $D_T$ over the selected bits
for each fixed complement. It suffices to bound the expected
oscillation over assignments. When both extreme assignments
survive, the numerator range is at most $\theta r+1$.
When the upper one dies all weights vanish. Otherwise stop
when the lower one first dies. At that date the upper height
is at most $\theta r$ if still alive. Without conditioning
on future survival, the stopping calculation of (15) bounds
the expected surviving upper height plus survival probability
at $T$ by $\theta r+r+2$. This bounds the maximum numerator
in expectation since all surviving heights are below or equal
to the upper one. All contributions require survival through
$J$ at cost $O(1/\sqrt J)$. This proves (16).

Keep the lengths from Section 3. For $\sqrt N\le J<N$ keep
only pairs with $J<i<j\le N$ and $j-i\ge4(m+d)$. The cost
under $P^\uparrow$ of a discarded match is
$O(J/N+e^{-\kappa m})$ for some $\kappa>0$. Close pairs cost
$O_d(m^2Np^m)$ by (15). Among disjoint pairs starting at
$i\le J$ use (15) through $m^2$ for cost $O_d(m^3Nq^m)$,
then (16) with lower index $m^2$ for cost $O_d(JNq^m)$.

Write $W'$ for the retained count, $I_b$ for its indicators,
$p_b=P(I_b=1)$, $\Lambda=\sum_b p_b$ and $W_b$ for the sum
omitting $b$ and all its neighbors. For any $0\le F\le1$
on the first $J$ bits set $G(t)=E^\uparrow[F(1-t)^{W'}]$.
On $[0,1]$ differentiate termwise. In each nonzero term
$E^\uparrow[F I_b(1-t)^{W'-1}]$ replace $W'-1$ by $W_b$.
This costs at most the sum of distinct neighbor joint
probabilities, exponentially small by (15) and (11).
Apply (16) to replace $I_b$ by $p_b$ against $F(1-t)^{W_b}$
at summed cost $O_d(m\Lambda/\sqrt J)$. Restore $W'$ in
place of $W_b$ at cost bounded by (15) times the product sum
of Section 3, again exponentially small. Thus
$|G'(t)+\Lambda G(t)|\ll e^{-\kappa' m}$ for some $\kappa'>0$.
Integrate with factor $e^{\Lambda t}$ from zero to one.
The independent retained mean differs from the right side of
(10) by $O(J/N+e^{-\kappa' m})$ after decreasing $\kappa'$,
by the same exclusions and integer rounding. For the joint
tail event $B_m$ of (3) and its proposed probability $b_*$,
$$
 |E^\uparrow[F{\bf1}_{B_m}]-b_*E^\uparrow F|
                 \ll J/N+e^{-\kappa' m}.                           \tag{17}
$$
Taking $J=\lceil\sqrt N\rceil$ and approximating a fixed
density in first mean by finite cylinder functions gives (3).

For $l<m$ take $J$ large enough also to contain the entire
tested prefix for $B_l$. Its length is $O(q^{-l/2})$ at the
fixed thresholds. Apply (17) with $F={\bf1}_{B_l}$ and with
$F=1$, using the trivial bound if $J\ge N$. The covariance
under $P^\uparrow$ is $O(q^{(m-l)/2}+e^{-\kappa''m})$ with
some $\kappa''>0$. Thus the variance of the sum through $M$
is $O(M)$. Chebyshev and Borel-Cantelli along squares, then
interpolation, give almost sure empirical convergence to $b_*$
by convergence of the means. Rational thresholds suffice
by monotonicity and continuity. Absolute continuity gives
the same almost sure assertion for each $\mu_z$.

Finally retain only the first $\lfloor(1-\delta)M\rfloor$
lengths for any fixed $0<\delta<1$. The events require
$o(n)$ initial bits. By (13) and (14) their formal conditional
law comes from a prefix law bounded by a constant times
$P^\uparrow$ through $n/2$. Thus the empirical conclusion
holds in probability for those lengths. Use (1) to transfer
to the integers, or in the extended range use L14526 (1),
which retains these initial bits literally. The discarded
fraction is at most $\delta+o(1)$. Letting $\delta$ decrease
proves the last assertion.
