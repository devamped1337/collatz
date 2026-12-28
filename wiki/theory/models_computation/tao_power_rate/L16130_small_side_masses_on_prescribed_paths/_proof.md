---
name: theory/models_computation/tao_power_rate/L16130_small_side_masses_on_prescribed_paths/_proof
desc: |
  Transfer simultaneous tests of predecessor densities from
  ternary digits. Force repeated finite tests in independent
  parity blocks and use disjoint strict arrivals to retain
  density. At a specified seed, compare cylinder means with
  pointwise counts of inverse words.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16130_small_side_masses_on_prescribed_paths/_proof

Use the [[theory/models_computation/tao_power_rate/L16130_small_side_masses_on_prescribed_paths/_index|notation and three sampling rules of the statement]].
We first prove the comparisons needed for the longer words
and the lifts. The last three sections construct the cuts.

## 1. Visitor densities and ternary cylinders

By [[theory/models_computation/tao_power_rate/L14132_predecessors_in_every_dyadic_interval/_index|L14132]],
$\lambda$ exists, $Q\gg1$ on units, and $\lambda=0$
on multiples of three. At a nonperiodic target the two
possible predecessor trees are disjoint, since visiting
both would require a return. They miss just the singleton
target. Thus the visitor densities add, proving the
interpretation of $S$ on the card.

We use [[theory/models_computation/tao_power_rate/L14315_ancestry_of_heavily_visited_integers/_proof|L14315, proof (12)–(17)]]
with the normalizations of the statement. For every
integer $J\ge1$ there are $0\le W_J\le W$ almost
everywhere and a nonnegative $G_J$ on at most $129J+1$
trits with
$$
 G_J=(1+O(1/J)) W_J,\qquad
                   \int(W-W_J)\,dm\ll2^{-\delta J}               \tag{6}
$$
for absolute $\delta>0$. On $Y<y\le2Y$ take
$J=\lfloor\epsilon_0\log Y\rfloor$ for a sufficiently
small fixed $\epsilon_0>0$. For some $\zeta>0$ we have
$$
 \begin{aligned}
 |Q(y)-G_J(y)|&\ll G_J(y)/J+Y^{-\zeta},\\
 |W(z)-G_J(z)|&\ll G_J(z)/J+Y^{-\zeta}
 \end{aligned}                                                    \tag{7}
$$
outside $O(Y^{1-\zeta})$ integer exceptions and a ternary
set of Haar probability $O(Y^{-\zeta})$, respectively.
We may include periodic sites among the integer exceptions
after reducing $\zeta$. To see this, let $l=\lceil\log(2Y+1)\rceil$.
A parity word fixes the starting residue modulo $2^l$
since adding $2^j$ preserves $j$ bits and changes the
image by the odd number $3^{J_j}$. More than $3l/5$ ones
thus cost $O(2^l e^{-c_1 l})$ sites by the binomial tail.
Otherwise the affine formula gives
$T^l y\le 3^{3l/5}(2^{-l}y+1)$ by summing the odd additions.
The map $T^l$ is injective on the periodic sites and
$3^{3/5}<2$.

Put
$$
 A(z)=W(2z)/2,\qquad
 D(z)=\tfrac32\mathbf1_{z\equiv2\bmod3}W((2z-1)/3)
$$
with omitted term zero. With $m$ denoting ternary Haar
probability, the same input and
[[theory/models_computation/tao_power_rate/L14028_joint_tails_of_parent_weights/_index|L14028, joint upper tail]]
give
$$
 \begin{gathered}
 \int W\,dm=1/c,\qquad
 \mathbb E_m(W\mid z\bmod3^j)=R_j(z)/c,\qquad W=A+D\quad(m\text{-a.e.}),\\
 m(W>u)\sim K u^{-2},\qquad
 m(\min(A,D)>u)\ll u^{-2-\xi}\quad (u\ge3)                       \tag{8}
 \end{gathered}
$$
for $K,\xi>0$. The sum over gap lists here equals the
finite density in L14315 since each list prescribes the
single class $\sum_{i=1}^j3^{i-1}2^{-H_i}\bmod3^j$
for partial gap sums $H_i$. Each inverse division selects
one trit and doubling permutes them.

## 2. Prescribing a logarithmic word

For $x$ uniform in $E\cap(X,2X]$ we use the comparison in
[[theory/models_computation/tao_power_rate/L14315_ancestry_of_heavily_visited_integers/_proof|L14315, proof Section 5 through (19)]].
We specify precisely the effect of prescribing rare words.
For some absolute $\sigma,\beta>0$, the first
$\lfloor\sigma\log X\rfloor$ departure bits and a ternary
$z$ matching sufficiently many low trits of $x$ have
density $1+o_E(1)$ **uniformly relative** to fair bits
times Haar probability. At the empty inverse word and
both one-step predecessors, the quantities
$$
 Q(x),\qquad x\lambda(2x),\qquad
     x\lambda((2x-1)/3)
$$
match $W(z),A(z),D(z)$ respectively up to a factor
$1+O(1/\log X)$ and additive $O(X^{-\beta})$, off an
event of probability $O_E(X^{-\beta})$. Use zero when
the last predecessor is absent.

Indeed the argument there permits a fixed small positive
power of $X$ as auxiliary threshold, independently of
our later $t$. It matches enough trits for (7) at the
three sites, filling higher trits independently. The
uniform relative estimate uses
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814 (3)]]
on the odd part of each binary class, possible by
invariance. In the all-even class split by exact order of
two through $\lfloor(\log X)/2\rfloor$ and sum. The
remaining orders cost $O_E(X^{-1/2})$, negligible relative
to each joint cell for sufficiently small digit lengths.
The exceptions in (7) carry over because the integer
predecessor maps are injective and their ternary versions
send Haar on the admissible domain to Haar. This is why
we can use a relative estimate even for the first test
below.

For all integers, applying this comparison in an octave
and using (8) shows that at most
$$
             O(Yu^{-2-\xi}+Y^{1-\beta})                         \tag{9}
$$
targets there have both predecessor masses greater than
$u/y$, for $u\ge3$. Decrease $\beta$ as needed to include
periodic targets as well. Choose $0<\tau<\min(\beta/8,1/8)$
and then $\eta>0$ so small that
$$
 12\eta<\sigma,\quad 24\eta+2\tau<\beta,\quad13\eta<\tau,
 \qquad (24+13(2+\xi))\eta<\xi\tau .
$$
For any prescribed $L=12r$ bits, the condition
$t<Q(x)\le2t$ has, together with these bits, probability
$(3K/4+o_E(1))2^{-L}t^{-2}$. Indeed the uncertain strips
about $t,2t$ have Haar measure $o(t^{-2})$ by the tail
asymptotic, and the absolute exception $O_E(X^{-\beta})$
is smaller than the main term.

For each prescribed prefix the map $x\mapsto x_i$ is
injective and $X^{1-12\eta}\le x_i\le2X^{1+12\eta}$.
If a side mass is too large, both predecessor masses
at $x_i$ exceed $X^{\tau-13\eta}/(2x_i)$ by
$\lambda(x_{i-1})\ge\lambda(x)>t/(2X)$. Summing (9)
over dates and octaves costs
$$
 \ll (1+\log X)^2\left(X^{1+12\eta-(2+\xi)(\tau-13\eta)}
                        +X^{1+12\eta-\beta}\right)
                     =o(X^{1-12\eta-2\tau}),
$$
proving (3).

To copy a ball, take $E=P(1)$, invariant with positive
density. From the given unit $u$ go backwards through
$2r$ odd predecessors of gaps at most four, retaining
units. For each unit $v$, the two choices $1\le g\le4$
of the correct parity give $2^gv\equiv1\bmod3$, and
at most one gives equality modulo nine, since they differ
by a factor of four. Reading this path forwards supplies
a prefix of length $k\le8r$ with $2r$ ones. Append
the first $3r$ bits at $u$ and pad to $12r$. By (3)
choose a matching $x$. Its site $x_k$ agrees with $u$
modulo $3^{2r}$ by the affine slope on the prefix, and
modulo $2^{3r}$ by the next bits. Thus $x_{k+r}$ and
$u_r$ agree modulo $6^{2r}$.

Each arrow in either direction loses at most one digit
in each base. Availability of each arrow and residues
modulo $6^r$ match throughout the radius, as do the
marked paths. All neighbors of a site have size at least
half its size, including $(2v-1)/3$ when present.
The copied ball therefore misses $1,2$, the only periodic
sites of that basin, since its sites are at least
$X^{1-13\eta}$. Both balls are trees, as an undirected
cycle in a functional graph would be directed. The local
matching therefore gives an isomorphism. Degree at most
three gives at most $3\cdot2^r$ sites, proving the reciprocal
bound. Every site off the segment leads to a side
predecessor of a segment vertex. At each inverse depth
behind it the masses sum to its mass. Counting at most
$r+1$ depths proves the other bound.

## 3. Pointwise limits and lifts

Use [[theory/models_computation/tao_power_rate/L16092_fixed_targets_of_the_inverse_gap_chain/_index|L16092(a), (1) and (3)]]
with constant test one. The pointwise version of $W$
is lower semicontinuous, bounded below by an absolute
positive constant on units, zero on nonunits, and finite
at positive integers. For a positive nonperiodic $v$,
$W(v)\le v\lambda(v)$ by the first-visit mark there,
which is at most one. The identity $W=A+D$ holds
pointwise by separating the term $g=1$ from the gap
equation in that result. The sum for $g>1$ is half the
full sum at $2z$.

We also need finiteness at a negative nonperiodic
rational $v$ of denominator $q_0$ prime to six. Clear
the denominator and use absolute numerators. On a path
reversed from $v$ they are positive, with forward updates
$u/2$ and $(3u-q_0)/2$ according to parity. They are
distinct, since a repeat would make $v$ periodic.
Their reciprocal sum is bounded by an absolute constant.
In octave $2^b\le u<2^{b+1}$ omit the last $b$ sites
of the path, costing at most $b2^{-b}$. Those with more
than $3b/5$ ones in the next $b$ bits have exponentially
small reciprocal mass by parity lifting, valid also with
odd constant $-q_0$. The other sites have distinct images
at most $2\cdot3^{3b/5}$ and also have exponentially small
mass. The same argument for the positive shortcut uses
$3\cdot3^{3b/5}$ and applies to an entire escaping orbit.

Thus the product of $1-q_0/(3u)$ over odd departures
on the negative path is bounded below by a positive
constant depending on $q_0$. For $u>q_0$ use the
reciprocal bound, and the remaining finitely many factors
are positive and occur at most once. A gap list of
weight $w$ starting in forward order at numerator $u$
therefore has $w\ll_v1/u$ by multiplying step ratios.
Different lists give different sources, since the path
from each source visits $v$ only once and the odd
departures fix the gaps. So the number of lists of
weight above $t$ is $O_v(1/t)$ as $t\downarrow0$.
The count limit in L16092 (1), including its infinite
case, gives $W(v)<\infty$.

For any $v$ with finite $W(v)$ and Haar $Z$,
$$
 \mathbb E|W(v+3^j Z)-W(v)|\to0,\qquad
             \mathbb E W(v+3^j Z)\ll W(v)\quad(j\ge1).           \tag{10}
$$
The cylinder mean is $R_j(v)/c$ by (8), so tends to
$W(v)$ and is $O(1+W(v))$ uniformly by L16092 (1).
On nonunits it vanishes and on units $W(v)\gg1$.
Lower semicontinuity makes the negative deviation tend
uniformly to zero, hence gives first mean convergence.

Now use the sampling rule for (4) and (5).
By L13814 (3) and subtraction at both ends the number
of choices is $(d+o(1))X/(2^N3^q)$ uniformly for small
$\epsilon$. Couple $x$ to $z=u+3^q Z$ by matching at
least $q+2+\max(129J+1)$ trits with probability $1-o(1)$.
The maximum is over the octaves possible at $x$, the
path, and its side predecessors. Indeed the additional
trit classes in the sample are uniformly relatively
equidistributed by the same estimate. Choose $\epsilon_0$
in (7) sufficiently small for this use first and then
$\epsilon$ sufficiently small. The bits agree with $u$
through $N$ steps. Apply those bits as affine maps to
$z$. At step $i$ let $s_i(z)$ be the corresponding
other predecessor of the image. If present this is
uniform on the ternary cylinder of $s_i$ of depth
$$
                       q+J_i-\mathbf1_{u_{i-1}\ {\rm even}} .
$$
Indeed the forced affine slope gains $J_i$ trits and
an odd inverse loses one. The availability test agrees,
and these depths are positive since the word begins
with one.

With probability tending to one, simultaneously at the
tested sites we have nonperiodicity on the integer path and
$$
 \begin{aligned}
 m_0&=(1+O(1/\log X))W(z)+O(X^{-\delta_1}),\\
 m_i&=(1+O(1/\log X))h_i W(s_i(z))/A_i+O(X^{-\delta_1})
                      \qquad(1\le i\le N) .                     \tag{11}
 \end{aligned}
$$
Here $m_i$ are the scaled integer increments also for (5).
All integer sites have sizes between constant multiples
of $X2^{-N}$ and $X2^N$. The side predecessor, if
present, has size $(A_i x/h_i)(1+O(2^{O(N)}/X))$
by the affine formula. For any one site its integer
exception count is bounded by summing (7) over these
octaves, by injectivity on the prescribed word. Dividing
by the sample size costs at most $O_E(2^N3^q/X)$ per
exceptional integer. Ternary exception probabilities
increase by at most $3^{q+N}$ from Haar. Union bounds
over dates and octaves still save a power of $X$ for
small enough $\epsilon$, in addition to the $o(1)$
coupling error. The matched trits suffice for all
$G_J$. Apply (7) and multiply by the ratio of $x$ to
the relevant integer. Since $1/A_i\le2^N$, we may
choose $\epsilon$ small enough that $\delta_1>\epsilon$.
This proves (11).

On a positive seed the pointwise identity $W=A+D$ gives
$b_i=h_iW(s_i)/A_i$, also on a cycle. On escape,
$$
 B_N\le u_N/A_N
        =u\prod_{i<N:\ u_i\ {\rm odd}}(1+1/(3u_i))=O_u(1)
$$
by the reciprocal bound. So $\sum b_i$ converges.
Each main term in (11) before the error factors tends
to $b_i$ in first mean by (10), and its expectation
is at most an absolute constant times $b_i$. Truncating
the summable series proves (4) and the padded convergence.
On capture the slope over a full period is less than
one by the positive affine corrections. As $W$ is finite
and positive on the finitely many sites, $B_N$ grows
exponentially. There are only finitely many sibling
types and depths in (10) are at least $q$. Thus the
expected absolute errors of the main terms are uniformly
$o(1)b_i$, with exact zeros on nonunits. Summing proves
(4) again. In both cases $B_N\ge B_0>0$, and (11)
only needs to hold with probability tending to one.
Since $\sum m_i=x\lambda(x_N)$, this gives the stated
distinction.

For (5) the affine composition has slope $A_l>1$ and
positive offset. Its fixed point is negative with
denominator dividing $3^{J_l}-2^l$, prime to six.
Triangular parity lifting applies over odd denominators
as well. More explicitly the final equality makes the
numerator of the composed map divisible by $2^l$ in
the 2-adics. Reducing successively modulo two forces
each prescribed parity. Every rotated point is also
negative by the same fixed point formula, and all are
units by the presence of odd steps. Each present sibling
is negative and nonperiodic, since a periodic site has
only one periodic predecessor. Thus (10) applies.

Multiply (11) for steps after $jl$ by $x_{jl}/x=
(1+o(1))A_l^j$. The additive errors still vanish in sum,
since $A_l^j\le 2^N$. The coefficient at step
$(j+d')l+i$, $1\le i\le l$, apart from the common
relative error, is $A_l^{-d'}h_i/A_i$. For each fixed
$d'$ and $i$ the cylinder depths tend to infinity,
and (10) bounds the remainder in first mean by a
geometric tail over the finitely many types. Summing
proves (5). The first sibling $2u_1$ is a unit, giving
strict positivity.

## 4. Simultaneous trit tests in a date window

For (1) and (2) sample a uniform integer in $(X,2X]$.
Couple its first $2n+2$ bits and its first
$M=\lfloor(\log_3 X)/3\rfloor$ trits to independent
fair bits and an independent Haar $z$. The failure
probability is $O(2^{2n+2}3^M/X)$ by parity lifting
and the Chinese remainder theorem. Apply the bits to
$z$ by $F_0(z)=z/2$, $F_1(z)=(3z+1)/2$. At least
$M$ trits still match at every date and $M-1$ at
each side predecessor.

Fix $D_0>0$ and set $J_0=\lceil C\log n\rceil$ for
sufficiently large $C=C(D_0)$. For actual sites $y$
and their side predecessors from dates $n$ through
$2n$, with corresponding ternary arguments $v'$,
we have simultaneously off probability $O(n^{-D_0})$
$$
 \begin{aligned}
 Q(y)&=(1+O(1/\log X))W(v')+O(X^{-\delta_2}),\\
 G_{J_0}(v')&=(1+O(1/J_0))W(v')+O(n^{-2})
 \end{aligned}                                                     \tag{12}
$$
for some $\delta_2>0$, and the integer sites are
nonperiodic. Indeed all sizes are in $[X2^{-3n},X2^{3n}]$
for large $X$. For each date and prefix the map to
each integer tested is injective. Summing (7) over
octaves, dates, and $2^{O(n)}=X^{o(1)}$ prefixes
therefore costs only $X^{-\zeta+o(1)}$ in probability
for the integer exceptions. Take $\epsilon_0$ small
enough that the long tests need at most $M-1$ trits.

By (8) the probability $cWm$ is stationary for the two
affine maps chosen fairly, by change of variables.
After the first one in the bit stream the law is Haar
on the class $2\bmod3$, dominated by a constant times
$cWm$ by unit positivity. This domination persists under
later fair steps. Consequently a Haar event of mass $p$
at a tested date costs $O(p^{1/3}+2^{1-n})$ by
$W\in L^{3/2}(m)$ from (8), allowing for an initial
all-zero run. For side predecessors apply the same
estimate to the two possible inverse images, each of
Haar measure at most $p$. This argument does not
condition on the full bit stream. Use (7) for the long
tests and (6) with Markov's inequality at tolerance
$n^{-2}$ for the short tests. A union bound over dates
and octaves proves (12).

A test using $q'=O(\log n)$ current trits and $l=O(\log n)$
future bits may be tried independently on disjoint blocks
of length $4q'+l$ within this window. First require at
least $q'$ ones among the first $4q'$ bits, failing at
cost $O(e^{-c_2 q'})$ by the binomial bound. On success
the current $q'$ trits depend only on this block since
its slope contains $3^{q'}$. Count reset failures as
failed trials. Each trial then has probability at least
the stationary test probability minus the reset error,
by starting the block at stationarity. One may increase
$q'$ by a fixed factor to make that error smaller than
any prescribed inverse power of $n$.

## 5. The two tests

For an arbitrary word let $t=n^{1/3}$. Choose
$0<\gamma<1/4$ with $(1-\gamma)(2+\xi)>2$, then
$0<d'<\gamma/2$ with
$(1-\gamma)(2+\xi)>2+d'\log 3$. Take $L\le d'\log t$.
From a ternary $z$ follow the word and denote the
other predecessor at step $i$ by $s_i(z)$ if present.
Ask that the next bits be the word followed by one,
and test
$$
             t<G_{J_0}(z)<4t,\qquad
             G_{J_0}(s_i(z))\le t^{1-\gamma}\quad(1\le i\le L).
$$
Use $q'\ge129J_0+2$. On the strip $2t<W(z)<3t$
of Haar mass $\gg t^{-2}$, the first test fails at
cost $o(t^{-2})$ by (6) with large $C$. The contribution
of the path predecessor to (8) at step $i$ is at least
$2^{-L}W(z)$ by iteration. All forced images are
absolutely continuous under Haar. Failure of a sibling
test would make both contributions greater than
$t^{1-\gamma}/4$ by (6). Since the forced image has
density at most $3^L$, the total Haar cost of these
failures is
$$
         O(L3^L t^{-(1-\gamma)(2+\xi)})=o(t^{-2}).
$$
Weight by $cW$ and include the future bits to get
stationary probability $\gg2^{-L}/t$. Among order
$n/\log n$ independent trials the failure probability
is smaller than every fixed inverse power of $n$.

By (12) the actual segment starting at $x$ has
$t/2<Q(x)<5t$ and side predecessors of scaled mass
at most $2t^{1-\gamma}$. Their sizes are at least
$2^{-L}x/3$. Thus
$$
             S(x,L)/\lambda(x)\ll L2^L t^{-\gamma}.
$$
This gives (1)'s individual tests with $a=d'/3$ and
$b=(\gamma-d')/4$, including the upper bound on the
terminal mass since $x\ge X2^{-3n}$.

For (2) put $B=3/2$. Choose $b/\log B<s<1-\alpha$,
$h=\lfloor s\log n\rfloor$, and $0<e<s\log B-b$.
Ask for $h+L+1$ consecutive ones, keeping the length
$L$ segment after $h$ steps. With $z$ at the beginning
of the run, the sibling at step $i$ is
$$
                  2F_1^i z=-2+2B^i(z+1).
$$
Under Haar this is uniform on the cylinder of $-2$
at depth $i$. The site $-2$ is nonperiodic since it
maps to the fixed point $-1$. By (10) the sibling
means of $W$ are bounded uniformly. Require $z$ a
unit and $G_{J_0}\le n^e$ at $z$ and all these
siblings through $h+L$. By (6) and Markov the Haar
proportion passing is at least $2/3-o(1)$, hence the
stationary probability of the entire test is
$\gg2^{-(h+L)}$. This suffices since $s+\alpha<1$.

At the actual start $x'$ of the run we have
$\lambda(x')\gg1/x'$ by unit positivity. Every sibling
at date $i$ has size at least $B^i x'$, with $Q\ll n^e$
by (12), as also at $x'$. Summing from date one bounds
the terminal density by $O(n^e/x')$. Summing only from
$h+1$ and using $\lambda(T^hx')\ge\lambda(x')$ gives
relative side mass $O(n^e B^{-h})\le n^{-b}$ for
large $n$. This proves the occurrence estimates. The
upper bound on longer all-one runs on the card follows
by summing the fair probability over the possible
starting dates with the same coupling.

## 6. From occurrences to disjoint visitor sets

Keep the successful starts $u\in(X,2X]\cap P(v)$.
Require some odd departure in the first $\lfloor n/10\rfloor$
steps and at most $13n/25$ in the first $n$ steps.
This discards $o(X)$ further starts by the fair-bit law.
All tested segments precede the visit to $v$, since
$T^i u\ge X2^{-2n}$ through the window.

From the successful terminal sites keep just those having
no other such terminal later on their way to $v$. Call
this finite set $Y$. Its predecessor trees are disjoint,
and each kept start visits some $y\in Y$ at a date
at least $n$, possibly after the window. The retained
terminal itself has a successful segment in the prescribed
size range, with unique initial site by inversion of
the word.

To pass to densities, for each kept $u$ take the first
minimum of $2^{i/128}T^i u$ through its visit to $y$.
Its site $z$ is odd because $y$ is odd. It satisfies
$$
 z\le2^{n/128}T^n u
 \le 2^{n/128}3^{13n/25}(2^{-n}u+1)\le X2^{-n/8}
$$
for large $X$, since $(13/25)\log 3+1/128<7/8$.
It occurs later than $\lfloor n/10\rfloor$ and is a
unit since some previous departure was odd. The prefix
is a strict arrival at $z$ with tilt $1/128$. Conversely
any strict arrival at that $z$ continues to the same
$y$ with that same first minimum site. An earlier visit
to $y$ would force a return. Therefore the strict sets
for the distinct selected pairs $(y,z)$ are disjoint,
lie in the union of the $P(y)$, and cover the kept starts.

Each strict set has density $2b_z/z$ in the notation
of L13814 (1), and its count in the octave divided by
$X$ is $(1+o(1))2b_z/z$ **uniformly** because
$X/z\ge2^{n/8}$ and $b_z\gg1$. Indeed the odd-start
estimate holds by subtraction. Strip initial powers
of two for even starts, preserving strictness. The
geometric tail is bounded uniformly using $O(U/z)$
odd starts through $U$, from the same estimate at
large ratios and the bounded inverse length
$128\log(U/z)$ at bounded ratios $U/z\ge1$.

Summing these comparisons on the finite disjoint family
gives
$$
       \lambda(v)-o(1)\le(1+o(1))\sum_{y\in Y}\lambda(y)
                         \le(1+o(1))\lambda(v).
$$
Subtracting the side mass proves (1). Finally the chance
of passing through any $x\in P(v)$ on the inverse ray
is $\lambda(x)/\lambda(v)$ by telescoping. Zero-mass
branches are omitted. Thus the probability of seeing a
qualifying segment beyond any fixed depth, for any
fixed word and positive tolerance, is one by (1),
since the minimum site size tends to infinity and
bounded depths are finite. Intersect the countably many
events for finite words, integer depths, and reciprocal
integer tolerances. This proves the assertion for
almost every ray, including successive choices with
summable tolerances.
