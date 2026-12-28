---
name: theory/models_computation/tao_power_rate/L16115_delayed_pair_restart/_proof
desc: |
  Use the entropy of one fresh parity word to average
  over trit positions. Delay the two-row comparison and
  project the label means before taking the last excursion
  of the count difference.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16115_delayed_pair_restart/_proof

***

Use the notation of [[theory/models_computation/tao_power_rate/L16115_delayed_pair_restart/_index|L16115]].
Sections 1–8 give the probability argument directly.
Section 9 uses the visitor bound and parts of the
single-product argument specified on the card.

## 1. Two affine rows

For $s$ parities with ones at $0\le i_1<\cdots<i_k<s$,
$$
 T^s y=2^{-s}3^k y+U,\qquad
 2^s U=\sum_{a=1}^k 2^{i_a}3^{k-a}.
$$
At fixed $k$ the numerator determines the word by stripping
off the term of lowest binary valuation. Each row has fair
independent parities when the input has fair low bits and
odd slope. Indeed after each step the next unread bit enters
with odd coefficient. We have $0\le U<3^k$ by the formula,
and $\mathbb EU=s/4$ by the update $U'=(3^e U+e)/2$.

Start two rows at $3^d y+I,y$ with credits $d,0$. The
adjusted counts $p_i$ are the credits plus the odd counts.
Keep row identities fixed, calling the one of larger
adjusted count upper, breaking ties by index. At any date
the sites in this order are $3^g z+q,z$, where $g$ is
the absolute count gap and $q$ integral. The two coefficients
of the unread quotient are odd and their ratio is $3^g$,
so $q$ depends only on the prefix. Given order, gap, and
intercept, collectively the state, the lower parity is fair
and the upper one differs by $q\bmod2$. Substitution gives
the next state. The signed gap $G=p_1-p_2$ takes a fair
step on odd $q$ and holds on even $q$. The choice of step
or hold is made before the next bit. Equal sites at a tie
give permanent agreement, called absorption.

Set $D=\sqrt{|q|/(1+3^g)}$. Then
$$
 \mathbb E(D'\mid\text{prefix})\le\kappa D+1,\qquad
 \kappa=(1+\sqrt3)/(2\sqrt2)<1.                              \tag{4}
$$
In fixed row order the absolute value of
$(x_1-3^G x_2)/(1+3^G)$ for current sites $x_i$ is $D^2$.
Its signed update has additive part of magnitude at most
$1/2$. On a hold its two multipliers are $1/2,3/2$.
On a move they are $3/(2+4u),3/(6-4u)$ with
$u=3^G/(1+3^G)$. The average square root is at most
$\kappa$ by convexity, proving (4).

We use the following bound for no absorption by $s$:
$$
 \Pr(\text{survival at }s)
 \ll (1+d+\sqrt{\log(2+D_0)})/\sqrt s .                       \tag{5}
$$
Stop at absorption or a deterministic horizon, whichever
comes first, writing $\lambda$ for this time. Let $A_i,M_i$
be the expected numbers of dates and moves at signed gap
$i$ before stopping. The drift of $|G-i|$ gives
$$
 M_i=\mathbb E|G_\lambda-i|-|G_0-i|\le 2d+M_0.
$$
For $i\ne0$ a run of $j$ holds requires
$(3^{|i|}-1)z+q=0\bmod 2^j$ since both rows then have the
same parity word. Its conditional probability is at most
$\min(1,2^{2+v_2(|i|)-j})$ by repeated squaring. Each
entry thus costs at most $4+v_2(|i|)$ dates including the
move. The number of entries is at most one plus the number
of moves out.

Choose $\kappa<w<1$. Multiply (4) by $w^{g-1}$, using
$w^{g'}\le w^{g-1}$, and sum until the stop. Since
$\kappa/w<1$, the entry bound gives
$$
 \mathbb E\sum_{j<\lambda} w^{g_j}D_j
 \ll D_0+\sum_i w^{|i|} A_i\ll D_0+1+d+A_0 .
$$
At a live tie with $D\le K$ one can force absorption in
bounded time with probability bounded below in terms of
$K$. Order the difference $q>0$. If even, choose both
sites even. For odd $q>1$ choose residues $(2,1)$ or
$(1,2)$ modulo four according as $q$ is $1$ or $3$
modulo four. Two steps restore a tie with smaller positive
difference $(3q+1)/4$ or $(3q-1)/4$, respectively. At one
choose $(5,4)$ modulo eight for absorption in three steps.
Each choice costs only the indicated fresh bits. Starting
a bounded trial at the next eligible tie after each trial
interval yields $O_K(1)$ expected such dates by geometric
domination, allowing one final truncation. Larger ties
cost $O((D_0+1+d+A_0)/K)$ by the last display. Fix $K$
large to get $A_0\ll D_0+1+d$.

Reaching magnitude $H$ by the stop costs probability
$\le(d+M_0)/H$ by the submartingale inequality. The expected
time below $H$ costs $O(H(1+d+D_0))$, using
$\sum_{1\le i<H}v_2(i)\le H$. Use $H=\lceil\sqrt s\rceil$
and horizon $s$. To improve the dependence on $D_0$, first
run $a=\lceil C\log(2+D_0)\rceil$ steps. For large fixed
$C$, $\mathbb E D_a=O(1)$ and $\mathbb E|G_a|\le d+\sqrt a$
by (4) and the martingale second moment. Restart if
$a\le s/2$, otherwise use the trivial bound. This proves (5).
On integer intervals of length $2^b$ add $O(2^{s-b})$ for
the low bits. The same cost applies with odd slope in the
lower input. For neighbors the first move is forced, so
the drift identity and tie bound give
$$
 1\le L=\sum_{\ell\ge0}\Pr(E_\ell)<\infty,
 \qquad E_\ell=\{\text{move from zero at date }\ell\}.
                                                               \tag{6}
$$

## 2. The next trit

All residues of dyadic rationals modulo powers of three
use the inverse of two. At time $l$ write the sites as
$2^{-l}3^{p_i}y+C_i$. Fix a nonnegative integer $b$.
Retain as $\Xi_l$ the state, both adjusted counts, and the
first $p_A+b$ trits of $C_A$, units first, for upper row
$A$. Let $\zeta_l$ be its next trit. The analogous data
on the lower row are equivalent because
$C_A=3^g C_{3-A}+q$. The two next digits differ by a
known translation modulo three.

For $\omega=\exp(2\pi\mathrm i/3)$ set
$R_l=|\mathbb E(\omega^{\zeta_l}\mid\Xi_l)|^2$.
The expectation of $R_l$ cannot increase. Indeed the next
parity pair adds no information about the trit given these
data. On either row the update multiplies the unknown
trit by $2^{-1}$ modulo three and adds a known carry.
The updated retained data are determined, and forgetting
excess data contracts mean squared bias by Jensen.

We show that for any prescribed $P>0$, $\mathbb ER_s$
is $O_P(s^{-P})$ when $d+\log(2+|I|)\le s^{0.7}$
and $0\le b\le\epsilon_P s$ for a sufficiently small
$\epsilon_P>0$. For one contraction step relax the first
bound to $s^{0.75}$ and require $b\le s/200$.

### Entropy in the last block

Start a fresh block of $a=\lfloor s/2\rfloor$ steps in
state $S$ with gap $g\le4s^{0.75}$ and $D\le s^{1/16}$.
Write $j_i,U_i$ for its ordinary row counts and word
offsets, and $A',g',q'$ for the terminal state. Let
$F_i(S,k)$ be the expected squared conditional character
bias of trit $j_i+k+1$ of $U_i$, retaining both block
counts, the terminal state, and the preceding trits of
$U_i$. Weight this expectation by the indicator of $A'=i$.
Then
$$
 \sum_{0\le k\le a/10} F_i(S,k)\ll\log s .                    \tag{7}
$$
Indeed put $h=\lceil a/\theta\rceil$. The counts, $A'$,
and $\lfloor q'/3^{g'}\rfloor$ cost $O(\log s)$ entropy
in bits. The quotient $\lfloor2^a U_i/3^h\rfloor$ costs
as little. Both bounds follow from polynomially bounded
square-root moments by (4) and the word estimate, comparing
integer laws with masses proportional to $(1+|j|)^{-2}$
by Jensen's inequality. These data and the first $h$
trits recover $2^a U_i$, hence a fair word of entropy $a$.
Since $h\theta<a+\theta$, the chain rule bounds the sum
of the conditional digit deficits from uniform entropy by
$O(\log s)$ given the data and preceding digits. The
squared bias is bounded by a constant times this deficit,
by the lower bound for the second derivative of
$x\log x$ on $(0,1]$.

On $A'=i$, $j_{3-i}\ge g$ we have $g'\le j_i$ and
$q'\equiv U_i\bmod 3^{g'}$ by subtracting the affine
expressions. Thus the quotient and preceding digits
already recover the full state at each selected position.
The quotient of the numerator can be forgotten by Jensen.
When $j_i\le0.53a$ the selected positions are distinct
and at most $h$ since $0.63\theta<1$. Selection is known
from the data. The two discarded count tails have
exponentially small probability since $g=o(a)$. This
proves (7).

### Averaging over the middle length

Take a prefix of length $t=\lfloor s/100\rfloor$,
a middle length $u\in[t,2t]$, and then the fresh block.
Write $k_i=p_i(t+u)+b$. Monotonicity gives
$$
 \mathbb ER_s\le\mathbb ER_{t+u+a}
 \le\sum_i\mathbb E\big(R_t F_i(S_{t+u},k_i)\big).             \tag{8}
$$
Here define $F_i$ by the same conditional expectation for
all states and positions. To see the product, reveal
$\Xi_t$, the middle words, then the final data for $F_i$
on the event $A'=i$. These determine the retained end
data. In the terminal constant the prefix constant has
multiplier $3^{p_i(t+u+a)-p_i(t)}2^{-u-a}$. Thus the new
unknown trit is the old one multiplied by $2^{-u-a}$, plus
the selected trit of $U_i$ and a known carry. Given the
state, later words use fresh bits, independently of the
prefix digit. The character means multiply, and Jensen
then allows forgetting the excess data.

At the prefix end discard $g>2s^{0.75}$ or
$D>2^{s^{0.75}}$. The cost is smaller than every inverse
power of $s$ by fair marginal tails and (4), since
$D_0\le2^{s^{0.75}/2}$. Conditional on the remaining
prefix data, impose at the middle end the state bounds
for (7) and both middle counts at least $u/4$. Call
this event $G_u$. Failure costs $O(s^{-1/16})$
conditionally by (4) and binomial tails. In (8) this
error multiplies $R_t$.

Fix the middle end state $(A,g,q)$ and $k_i=k$.
The middle count on row $A$ is now
$j=k-b+g\mathbf1_{\{i\ne A\}}-p_A(t)$ independently
of $u$. On $G_u$, $j\ge g$ for large $s$ and its middle
offset is $q$ modulo $3^g$. Let $\mu_g$ be the law
modulo $3^g$ of $\sum_{h=1}^g 3^{h-1}2^{-L_h}$ with
$L_h$ the partial sums of independent positive gaps of
masses $2^{-l}$ at $l\ge1$. Then
$$
 \sum_{u=t}^{2t}\Pr(G_u,\ k_i=k,\ S_{t+u}=(A,g,q)\mid\Xi_t)
 \le 2\mu_g(q\bmod3^g).
$$
Indeed read the $j$ ones backwards from the end, including
each one in its gap. Only the first $g$ reversed gaps
contribute modulo $3^g$. Summing the fair word masses over
all lengths at fixed $j$ allows all the remaining gaps
and any number of initial zeros, of total extra weight two.
This uses just the marginal word on row $A$.

For each residue there are $O(s^{1/8})$ possible lifts
of $q$ by the bound on $D$. There are $O(s^{0.75})$
gaps and $0\le k_i\le0.04s\le a/10$ for large $s$.
Sum over $k$ using (7), then over the lifts, residues,
orders, and gaps. Dividing by the number of lengths gives
$O(s^{-1/8}\log s)$ uniformly per retained prefix. Thus
for every $M>0$
$$
 \mathbb ER_s\ll s^{-1/16}\mathbb ER_t+O_M(s^{-M}).
$$
Iterate a fixed number of times greater than $16P$.
The original exponent $0.7$ satisfies each relaxed bound
eventually, and $\epsilon_P$ may be chosen so $b$ is at
most a two-hundredth of even the smallest scale.
This proves the asserted bias estimate.

## 3. Removing a progression and restarting

Suppose $y$ is uniform in an interval $\mathcal J$ of
length $2^w$, $w\ge2s$, with a prescription modulo $3^b$.
Compare with one more prescribed trit. In both experiments
the first $s$ bits are fair up to $O(2^{s-w}3^{b+1})$
in total variation by counting classes. This is exponentially
small for the permitted small $\epsilon_P$. At fixed bits
and $k=J_s(y)$ the identity row site is uniform in
$3^k2^{-s}\mathcal J+U$ in the residue
$$
 U+3^k2^{-s}a\bmod 3^{k+b},
$$
where $a$ is the prescription. For the additional trit use
the lifted prescription and one more power of three.
Dropping the shift $U$ in the interval costs
$O(2^{s-w}3^{b+1})$ since $0\le U<3^k$. The three lifted
classes have sizes differing by at most one. Conditional
on $\Xi_s$ the next digit of $U$ on this row is uniform
in mean total variation to every prescribed inverse power
by Section 2, Cauchy–Schwarz, and inversion of the two
conjugate characters. Thus the extra prescription fills
the three lifts with the required weights. The retained
state recovers the other site even if the identity row is
upper, by subtracting $q$ and dividing by $3^g$. Summing
over the trits, with two spare powers in the error,
proves the initial-class assertion. Duplication gives
the one-row version.

For later use draw the current lower integer uniformly
in an interval of length $2^w$ and generate the upper
by the state. Split by lower parity. Each child has mass
$1/2+O(2^{-w})$. If the smaller count increases by
$e\in\{0,1\}$, the new lower site is uniform on one class
modulo $3^e$ in the interval scaled by $3^e/2$ and shifted
by $O(1+|q|)$. This follows by substitution even on a
change of order. Replace it by a uniform integer on the
unshifted scaled interval with the new state. For any test
of absolute value at most one determined by the sites and
counts **at a delay of $s$ further steps or later**, the cost is
$$
 O_P(s^{-P})+O((1+|q|)2^{-w}),                              \tag{9}
$$
provided $2s\le w-1$ and the child values $g',q'$ satisfy
$g'+\log(2+|q'|)\le s^{0.7}$. The interval translation costs at most the
second term by counting the discarded endpoints, even on
one class modulo three. We can also sample by flooring a
uniform real point at this endpoint cost.

We compare expectations at successive nodes, incurring
the expected sum of the local errors with respect to the
generated fair histories. This follows by replacing each
node average by the weighted child averages, first on a
finite tree. Cut bad branches with a bound of twice their
fair mass. There is no assertion of a uniform site after
conditioning a true integer on a generated long history.
For one row the log height follows
$b_t=b-t+\theta J_t^*$ with $J_t^*$ a fair count.
Expected visits to each unit interval are bounded by an
absolute constant. After the first visit, return $l$ dates
later requires a centered count at least
$(\gamma l-1)/\theta$, of summable probability by the
binomial tail. Thus restarting until first height at most
$R$ with delay $\lfloor b_t/4\rfloor$ at the child costs
$O(R^{-3})$ for $P=4$, starting above large $R$.
The height stops in $(R-1,R]$ almost surely by negative
drift, justifying removal of a finite truncation.

### Bounded visits and high prefixes

On a uniform octave of log height $b$, with probability
arbitrarily close to one for sufficiently large $b$,
some visit to a bounded set has date and odd count
$b/\gamma+O(\sqrt b)$ and $b/(2\gamma)+O(\sqrt b)$.
The bounds can depend on the allowed error. Use the
preceding stop with large fixed $R$. The centered fair
counts up to $\lceil2b/\gamma\rceil$ have maximum
absolute value $O_{\Pr}(\sqrt b)$ by the second moment
maximal inequality. This gives the asserted tolerances at
the stop. There and after another quarter of the stopped
height in steps all sites are bounded in terms of $R$.
To transfer existence, at a node ask for a visit in the
tolerances at least its delay in the future. Child success
implies parent success since one plus the child delay
is at least the parent delay. Telescope the lower bound
with (9). For any fixed cutoff $K$ there is also, with
arbitrarily high probability, **no earlier** visit below
the lower tolerances in either clock. Use $R$ sufficiently
large in terms of $K$. At each node the entire delay is
above $K$ by $T^t y\ge 2^{-t}y$, so the early event itself
transfers and requires a stopped clock below tolerance.

We record a concentration consequence. For $t\le Cb$ and
$b-\gamma t\ge b^\alpha$ with fixed $\alpha>1/2$,
$$
 |J_t(y)-t/2|\le b^{1/2+\delta}
$$
simultaneously except with probability smaller than every
inverse power, for any fixed $\delta>0$. For each $t$ run
the comparison up to $t-\lfloor b^{1/3}\rfloor$ with delay
$\lfloor b^{1/3}\rfloor$, or use the trivial bound for
smaller $t$. On fair histories the absolute centered
counts are at most $\min(b^{1/2+\delta},b^\alpha)/10$
except on a smaller than polynomial tail. The last steps
can change a centered count by at most $b^{1/3}$.
Use (9) with sufficiently many powers and a union bound.
In particular in the original octave up to $m$ the
counts differ from half time by at most $B^{0.51}$ and
all sites exceed $2^{B^{0.90}/2}$, by the affine formula,
outside such errors. The same bounds apply to $x+1$ by
a shift of the endpoints.

## 4. Reading the move and hold walks

Use independent sequences of fair signs on moves and holds.
With $Q_j$ moves by date $j$, the signed gap has increment
$S_{Q_j}$ and the sum of adjusted counts minus its initial
value and $j$ equals $P_{j-Q_j}$, for two independent
simple walks $S,P$. We require a deterministic time
comparison on the scale $b\to\infty$.

For $d\le Cb^{0.54},D_0\le1$ and dates through $Cb$,
divide the path after $\lceil b^{0.7}\rceil$ into consecutive
blocks of $k=\lceil b^{0.25}\rceil$ steps. Except with
probability $O_C(b^{-8})$, every full block starting with
$g>b^{0.3}$ has move proportion within $b^{-0.05}$ of
$1/2$. To see this, at each such start $l$, discard
$g>b^{0.6}$, either ordinary count below $b^{0.6}$, or
$D,U_1,U_2>b^{10}$ in the sense that any one exceeds the
bound. The summed costs follow from binomial tails, (4),
and $\mathbb EU_i=l/4$. Fix the two counts, order $A$,
and $\lfloor q/3^g\rfloor$, polynomially many possibilities.
For a particular $q$ the upper numerator $2^l U_A$ is
congruent to $2^l q$ modulo $3^g$ because its ordinary
count is at least $g$. It is at most $2^l b^{10}$ and
determines its fair word. The joint mass is thus
$O(b^{10}3^{-g})$, using $3^g<2^l$. This bound need not
hold after conditioning on the tuple.

Average the next block over all $3^g$ consecutive
intercepts with this quotient. Their low $k$ bits are
uniform to $O(2^k/3^g)$, and the lower input has fresh
fair bits. Hence the two words are independent fair
words to that error, so the bad fraction is at most
$2\exp(-2kb^{-0.1})+O(2^k/3^g)$. This absorbs every
polynomial loss just incurred. The claimed bound follows.

Consequently $Q_j=j/2+O(b^{0.95})$ through the first
gap at most $b^{0.3}$. For neighbors it holds right up
to absorption outside probability $o(b^{-1/2})$.
Indeed full live blocks starting with smaller gap use
only dates with $|G|\le2b^{0.3}$. Their expected number
of dates is $O(b^{0.3})$ by Section 1. Use Markov's
inequality at $b^{0.95}$, charging any partial last
block trivially. In either walk increments on all
intervals of length $O(b^{0.95})$ through $Cb$ are
$O(b^{0.48})$ except on a smaller than polynomial tail,
by a binomial bound and a union bound.

## 5. Label means and short prefixes

Use any finite label of the statement. Put $H_p=\sigma^{-p}H$.
The adjusted reading $H_{p+J_t(y)}(T^t y)$ equals $H_p(y)$
if all departures are above the cutoff. For a fixed label
value $h$ use
$$
 F_{b,p}(z)=\mathbf1_{\{H_p(\lfloor2^b z\rfloor)=h\}},
 \qquad 1\le z<2 .
$$
We first establish natural means. A change by one or two
in the start changes the label on a vanishing fraction of
an octave by (5), using half the height in steps so the
cutoff is avoided. The same follows on initial intervals
by summing octaves. Group by pairs using $H(2y)=H(y)$
and by triples using $H(3y+2)=\sigma H(2y+1)$ for large
$y$. Thus the label frequency vector up to $Y$ changes by
$o(1)$ under doubling and by application of $\sigma$ up
to $o(1)$ under tripling. For $q$ the order of $\sigma$,
take fixed $2^u3^{1+qv}$ arbitrarily close to one, using
irrationality of $q\theta$. Boundedness gives asymptotic
invariance under $\sigma$, then under every fixed positive
dilation by approximation. This shows the same means up
to $o(1)$ on fixed subintervals of the octave, and $o(1)$
oscillation over any bounded range of high log heights by
a finite mesh. For each permutation orbit its indicator
is invariant at large sites. Run the stopped comparison
of Section 3 down to $R$, above the cutoff throughout
each delay. All means above $R$ are within $O(R^{-3})$
of the range on $(R-1,R]$, up to rounding. Hence they
converge. Within each orbit the labels have equal limiting
mass, proving the claim.

Let $\mathcal P_j$ average over dyadic cells of length
$2^{-j}$ in $[1,2)$. Norms use uniform $z$. We have
$$
 \begin{aligned}
 \|F_{b+\theta l,p+l}-F_{b,p}\|_1
     &\ll (1+|l|)/\sqrt{\min(b,b+\theta l)},\\
 \|F_{j+a,p}-\mathcal P_jF_{j+a,p}\|_2^2
     &\ll \sqrt{(1+a)/j}.
 \end{aligned}                                                 \tag{10}
$$
Here the heights are at least two, $l,p$ integral,
$j\ge4$ integral and $a\ge1$. Constants can depend on
the fixed cutoff. The larger floor is $3^{|l|}$ times
the smaller plus a uniform integer from zero through
$3^{|l|}-1$, independent apart from two partial end
cells. Apply (5) through half the smaller height.
The change in credit is essential. For the second bound
draw two points independently conditional on a common
uniform cell. Each pair of floors has probability at
most $2^{1-j-2a}$ since at most two cells contribute.
Its difference has magnitude at most $2^a+1$. Bound
each shift over the full octave by (5) through
$\lfloor j/4\rfloor$ steps and sum over shifts. The
mean square difference equals twice the left side.

For $V_{b,p}(j)=\operatorname{Var}(\mathcal P_j F_{b,p})$
we claim
$$
 V_{b,p}(2j)-V_{b,p}(j)\ll \sqrt{j/b}+j^{-0.005},
 \qquad 1\le j\le b/4.                                      \tag{11}
$$
Suppose first $j\ge b^{0.99}$. For each $k=j,2j$
compare two independent points in a common rank $k$
cell. The probability of different indicator values
is $2(\operatorname{Var}(F_{b,p})-V_{b,p}(k))$.
Put $n=2\lfloor(b-b^{0.98})/(2\gamma)\rfloor$ and
$v=b-\gamma n$. Let $t$ be the nearest even integer
to $(b-k-b^{0.65})/\gamma$. Then $t\asymp b$ and
$0<n-t\ll j$.

Through $t$ restart the two rows independently inside
the cell, with delay $\lfloor b^{0.65}/10\rfloor$.
Outside negligible histories centered counts through
$n$ remain within $b^{0.54}$, including after pairing,
by their fair marginal laws. The log cell lengths
through $t$ exceed $b^{0.65}/2$ and at $t$ are at
most $2b^{0.65}$. All delays are above the cutoff and
(9) sums to $O(b^{-2})$ or less. At $t$ identify the
two points by replacing the second by the first. After
averaging over the cell the cost is
$O(\sqrt{b^{0.65}/k})$ by (10), since the generated
counts are independent of the cell.

Now observe a common point at heights $b-t+\theta j_i$
and credits $p+j_i$ for the two counts $j_i$ at $t$.
As in (10) take a uniform lower integer and a uniform
intercept. Restart jointly through $n$ with delay
$\lfloor b^{0.85}\rfloor$. Heights exceed $v/2$.
Outside probability $O(b^{-9})$, $D\le b^{10}$
throughout by (4), so gaps and log intercepts are
$O(b^{0.54}+\log b)$. Since $0.85\cdot0.7>0.54$,
(9) applies, with summed cost $O(b^{-2})$. At the end
redraw $q$ uniformly among $0,\ldots,3^g-1$.
The two upper sites have equal odd slopes, and the
log of two plus their separation is $O(b^{0.54})$.
By (5) their failure to agree by $\lfloor v/5\rfloor$
costs $O(b^{0.27}/\sqrt v)$, with negligible endpoint
errors. Both sites stay above the cutoff in this test.
Thus the terminal readings use one fresh common point
with the respective heights and credits.

The chance of a gap at most $b^{0.3}$ in the joint
portion is $O(\sqrt{j/b})$. At $t$ the difference of
independent binomials has atoms $O(1/\sqrt b)$ by the
central binomial bound. Its displacement is bounded by
the maximum of an independent fresh walk over $O(j)$
moves, of expected magnitude $O(\sqrt j)$. Discard
these small-gap paths. On the rest Section 4 allows
replacing the move count by $(n-t)/2$ in both walks
with count errors $O(b^{0.48})$. Instead select the
walk to use by an independent fair coin at every step.
The move number is again within $O(b^{0.95})$ of
$(n-t)/2$ except on a negligible tail. Using the same
walks therefore costs another $O(b^{0.48})$ in the
counts. This makes the two parity streams independent,
with no conditioning on avoidance since its error was
already paid. Changing the terminal counts changes
both heights and credits as in (10), at cost
$O(b^{0.48}/\sqrt v)$. The resulting experiment uses
two independent length $n$ binomials and no longer
depends on $k$. Subtract to get (11).

For large $j<b^{0.99}$ stop the single-row comparison
of cell means at first height $a\le j^{1/0.99}$.
It lies within one of that level. Log cell lengths
are at least $j^{1/0.99}-1-2j$ through the stop, so
the comparison at a quarter of the current log cell
length sums to $O(j^{-2})$ or less by occupation.
Use the common stopping law of height and credit for
both ranks. Applying $\mathcal P_{2j}-\mathcal P_j$
to the means and Jensen to the squared norm bounds
the increment by its expected stopped counterpart
plus $O(j^{-2})$. There $a^{0.99}\le j\le a/4$ and
$\sqrt{j/a}\ll j^{-1/198}$. This proves (11),
enlarging the constant for bounded $j$. Summing over
doublings from fixed $j_0$ up to $j=o(b)$ costs
$O(\sqrt{j/b}+j_0^{-0.005})$. Fixed-rank variances
vanish by the mean result. Letting $j_0$ grow gives
$$
 V_{b,p}(j)=o(1)\qquad(j=o(b))
                                                               \tag{12}
$$
uniformly over the finitely many credits modulo the order.

## 6. Reading a remaining octave

Take
$$
 n=2\left\lfloor\frac{B-B^{0.98}}{2\gamma}\right\rfloor,\quad
 v=B-\gamma n,\quad p_l=n/2+l,\quad b_l=v+\theta l,\quad
 Y_l(z)=\lfloor2^{b_l}z\rfloor.
$$
Write $Z$ for a centered fair binomial of length $n$,
using $Z_t(y)$ only for a site and count. Give invalid
arguments any fixed defaults. For integral $l=O(\sqrt n)$,
$$
 \mathbb E_Z F_{b_{l+Z},p_{l+Z}}(z)\longrightarrow\nu(h)
 \quad\text{in }L^2(dz).                                      \tag{13}
$$
Start at log height $B+\theta l$ and credit $l$.
Project onto rank $j=\lfloor v-B^{0.7}\rfloor=o(B)$.
The projected means converge by (12). Restart inside
each cell through $n$ with delay $\lfloor B^{0.7}/10\rfloor$.
The log lengths are at least $B^{0.7}/2$, and at $n$
at most $2B^{0.7}$, except on negligible fair histories,
by the same centered count bound. Thus (9) sums to
$o(1)$ uniformly over the cells. At $n$ we have the
projection of the left side of (13). Removing the
projection costs $o(1)$ in $L^2$ by (10) and Jensen.

For independent copies $Z_1,Z_2$ of $Z$ and a common
uniform $z\in[1,2)$ independent of the counts, consider
$$
 (Z_1/\sqrt n,Z_2/\sqrt n,z,
       H_{p_{Z_1}}(Y_{Z_1}(z)),H_{p_{Z_2}}(Y_{Z_2}(z))).
$$
The limit is two independent normals of variance $1/4$,
uniform $z$, and two independent labels of law $\nu$,
all independent. Indeed, tilt the counts independently
by $\exp(tZ/\sqrt n)$ for fixed real parameters.
The success probability becomes
$e^{t/\sqrt n}/(1+e^{t/\sqrt n})$. The tilted count law
is within $o(1)$ total variation of the ordinary count
shifted by the nearest integer to $t\sqrt n/4$. Stirling's
formula gives the same normal approximation in each fixed
number of standard deviations, with relative error $o(1)$,
and the omitted tails can be made arbitrarily small.
For each pair of label values and any interval of $z$,
(13) and Cauchy–Schwarz therefore give convergence of the
tilted probability to the product mass. Multiplying back
the normalizers gives the claimed Laplace transforms.
Tightness and uniform exponential moments at each fixed
parameter follow from the binomial bounds, so uniqueness
of the normal Laplace transform identifies every subsequential
limit. Weighting this law by
$|Z_1-Z_2|/\sqrt n$ is legitimate by the second moments.
In particular the weighted total tends to $1/\sqrt\pi$.

## 7. The last departure

Let $a=\lfloor v/5\rfloor$ and take any fixed nonempty
interval $I\subset[1,2)$ of positive length. Let $f_B$
be any function bounded by one on the two ordered records
$Z_{n+a}(y_i)$ which vanishes on equal records. Define
$$
 \begin{aligned}
 W_l(z)&=(T^a Y_l(z),p_l+J_a(Y_l(z))),\\
 G_B(l,h)&=\int_I f_B(W_l(z),W_h(z))\,dz .
 \end{aligned}
$$
We claim, uniformly over those tests, that
$$
 \sqrt N\,\mathbb E\big[
 \mathbf1_{\{x/X\in I\}} f_B(Z_{n+a}(x),Z_{n+a}(x+1))\big]
 =2L\,\mathbb E\left[\frac{|Z_1-Z_2|}{\sqrt n}
                         G_B(Z_1,Z_2)\right]+o(1).            \tag{14}
$$
This concerns tests of the delayed records. The point $z$
on the right need not equal the original $x/X$.

Start on the interval $XI$, keeping its weight.
Apply (9) through $n$ with delay $\lfloor B^{0.85}\rfloor$.
Cut branches on first absolute centered count above
$B^{0.54}$ or $D>B^{10}$, at cost $O(B^{-9})$ by
fair tails and (4). Before cutting, both child gaps and
log intercepts are $O(B^{0.54}+\log B)$ and lower log
lengths exceed $v/2$, so the total cost is $o(N^{-1/2})$.
At ties we may favor $x$ initially. Absorbed paths give
zero. On surviving paths, of total mass $O(n^{-1/2})$
by (5), redraw the intercept as in Section 5, using
agreement through $a$ further steps at cost $o(1)$ per
path. The two floors give the integral $G_B$ at centered
counts of the surviving fair walk, with negligible endpoint
error. Moreover changing either centered count by an
integer $u$ costs
$$
 O_I((1+|u|)/\sqrt v)
$$
on the range $O(B^{0.54})$, by (5) with credit change
$u$ as in (10). Agreement by $a$ makes the two versions
of the delayed record identical.

Fix a move from zero $E_\ell$ of (6). Use fresh move
and hold walks $S,P$ starting with the departure sign,
which is fair conditional on $E_\ell$. Put $h=n/2$.
For fixed $\ell$, absence of a return to zero through
$n$ may be replaced by strict avoidance in $S$ through
$h$ steps, at probability cost $o(n^{-1/2})$.
Indeed Section 4 applies until the first return, even
when it absorbs. A discrepancy then requires the first
return of $S$ in $h\pm O(n^{0.95}+\ell)$, apart from
the clock exception. The mass at each possible date
there is $O(n^{-3/2})$ by reflection, since first
return at $2k$ has probability
$2^{1-2k}\binom{2k-2}{k-1}/k$. On the retained paths
the centered counts differ from
$$
 U=(P_h+S_h)/2,\qquad V=(P_h-S_h)/2
$$
by $O(n^{0.48}+\ell)$ outside the same order of
exception. The integrated test thus changes by $o(1)$
on the $O(n^{-1/2})$ avoiding mass. Endpoints outside
$O(B^{0.54})$ cost a negligible binomial tail.

To justify the cutoff in $\ell$, take $0<\eta<1/4$.
A survivor to $n$ with a tie between $n/4$ and
$(1-\eta)n$ has probability $o(n^{-1/2})$. Survival
to the first such tie costs $O(n^{-1/2})$. Discarding
$D>B^{10}$ costs $O(B^{-9})$, and survival from there
costs $O(\sqrt{\log B}/\sqrt{\eta n})$ by (5).
Without such a tie there is a departure before $n/4$
avoiding return through $(1-\eta)n$. For departure dates
above a fixed $l_0$, this costs at most
$$
 O\left(n^{-1/2}\sum_{\ell>l_0}\Pr(E_\ell)\right)+o(n^{-1/2}),
$$
since at least $n/5$ moves must avoid return outside the
single global clock exception. For $\ell\le l_0$ a return
after $(1-\eta)n$ but by $n$ costs a total
$O((\eta+o(1))L/\sqrt n)$ by the first return bound in
the corresponding move interval, allowing
$O(n^{0.95}+l_0)$ at both ends. Send $\eta$ to zero,
then $l_0$ to infinity. This includes live ties at the
endpoint.

Strict avoidance given $S_h=d$ has probability $|d|/h$:
for $d>0$ start with a positive sign and reflect at zero
to subtract paths with a return, obtaining
$\binom{h-1}{(h+d)/2-1}-\binom{h-1}{(h+d)/2}$ paths.
The other sign is symmetric. Thus each fixed departure
contributes to the scaled expectation
$$
 2\Pr(E_\ell)\,\mathbb E\left[
     |U-V|G_B(U,V)/\sqrt n\right]+o(1).
$$
For $|u|,|w|\le C\sqrt n$ the mass at $(u,w)$ is zero
unless $u+w\equiv h\bmod2$, and otherwise is
$(2+o(1))\Pr(Z_1=u)\Pr(Z_2=w)$. Apply Stirling to
$P_h=u+w,S_h=u-w$, using
$(u+w)^2+(u-w)^2=2u^2+2w^2$.
Pair adjacent $w$ values. Their binomial masses have ratio
$1+o(1)$ and the weighted test changes by $o(1)$ by the
credit comparison. Boundary strips cost $o(1)$ and weighted
tails vanish as $C$ grows by second moments. This removes
the parity restriction. Sum (6), using $n/N\to1$, to
prove (14).

## 8. Permanent disagreement and the two clocks

Use (14) for survival past $m'$ and for permanent
disagreement. Both events are read from the delayed records
since $m'>n+a$ for large $B$ and agreement persists.
Work in the right-hand experiment of (14), using the
weights there. We can truncate to $|Z_i|\le C\sqrt n$
with arbitrarily small tail cost. In that range each
terminal row is a uniform octave up to endpoints, of log
height $b_i=v+\theta Z_i$, initial date $n$, and initial
count $p_i=n/2+Z_i$. It suffices for error bounds to
integrate over the full octave, since $I$ is a subset.
All one-row bounds below are uniform for these heights
and require no independence of the two sites.

At dates $t=m,m'$ we have $b_i-\gamma(t-n)\ge B^{0.90}/2$.
By the high prefix bound of Section 3 with $\alpha=0.8$
and $\delta=0.005$ the cumulative counts are
$t/2+Z_i+o_{\Pr}(\sqrt N)$, since
$0.98(1/2+0.005)<1/2$. Thus the two counts at $m'$
differ with probability tending to one under the normalized
weight, by Section 6. The same section gives the proposed
limit for $r_i$ by replacing them with $2Z_i/\sqrt n$.
For any fixed label, the value on the terminal row is
$H_{p_i}(Y_{Z_i})$, recoverable from $W_{Z_i}$ because
the first $a$ steps stay above the cutoff. The original
label is also recoverable from the delayed record outside
negligible error by the high prefix bound through $m$.
Thus we may include any fixed label in the comparison.

The bounded visit and early visit estimates of Section 3
give, taking $X$ then $K$ to infinity, first visits
through $K$ at
$$
 n+b_i/\gamma+o_{\Pr}(\sqrt N)
       =N+\theta Z_i/\gamma+o_{\Pr}(\sqrt N),\quad
 p_i+b_i/(2\gamma)+o_{\Pr}(\sqrt N)
       =N/2+Z_i/\gamma+o_{\Pr}(\sqrt N).
$$
Here $\sqrt{b_i}=o(\sqrt N)$, and for each fixed $K$
the visit cannot precede the delay on a terminal row.
The original row also avoids $K$ to the delay outside
negligible error. At fixed $K$ a periodic continuation
from a site through $K$ enters its cycle in bounded time.
If entry precedes that first visit, the entry and visit
are at most one lap apart since the visit is then cyclic.
Only finitely many cycles can contain a site through $K$.
This proves the corresponding cycle entry estimates.

We show that a later counted meeting has vanishing
probability in the weighted experiment. Fix $K$ large,
retaining successful visits with the stated tolerances.
Write $t_i,k_i$ for their absolute dates and counts.
Then
$$
 (t_1-t_2,k_1-k_2)
 =\frac{Z_1-Z_2}{\gamma}(\theta,1)+o_{\Pr}(\sqrt N)
$$
in the specified order of limits. For escaping continuations
from fixed sites a common future meeting, if possible,
determines a unique difference vector of the two clocks,
since the paths never repeat. A counted meeting anywhere
would force that same difference by persistence. For a
common cycle of shortcut period $p$ and odd count $q$,
a counted meeting forces
$q(t_1-t_2)-p(k_1-k_2)$ to be a fixed constant for
each pair of visit sites. Indeed continue both to a
common reference on the cycle and subtract whole laps.
Here $q\theta-p\ne0$.

For precision in taking limits, first retain visits to
a fixed $K_0$ with arbitrarily small probability loss,
using the existence bound. This fixes a finite set of
possible components and hence of coefficients $q\theta-p$.
Then choose a small error tolerance and if needed a
larger fixed $K\ge K_0$ for the clock estimates. The
possible difference vectors or constants at this $K$
are finite in number. Dividing by $\sqrt N$ and using
the continuous limiting gap of Section 6 rules out the
meeting up to arbitrarily small mass. This order avoids
any uniform lower bound over cycle periods.

Thus both tests in (14) retain the full weighted mass.
For joint tests multiply by the permanent disagreement
indicator to ensure vanishing on the diagonal. The
unweighted normal pair from Section 6, changed to variables
$2Z_i/\sqrt n$ and weighted by $|Z_1-Z_2|/\sqrt n$,
has limiting mass $1/\sqrt\pi$. Normalization gives
exactly (2), including location by taking fixed intervals
$I$ and then approximating continuous weights. The
preceding bounds on errors can themselves be tested after
the delay. This proves (1)–(3).

## 9. Components and the moving product

A component indicator is invariant. The bounded visit
result on unrestricted octaves makes the component laws
tight, since finitely many components meet a bounded set.
Thus their natural masses sum to one. Each contains an
odd site prime to three, by taking the odd part after
an odd departure. Apply
[[theory/models_computation/tao_power_rate/L13795_explicit_first_visit_bound/_index|L13795]]
with ternary exponent zero to that fixed target. Its
Syracuse visitors belong to the component, so its natural
mass is positive. With the indicator of visiting one,
different labels imply permanent disagreement. The
stated mismatch coefficient follows from (1)–(2).

To apply [[theory/models_computation/tao_power_rate/L16025_single_products_at_moving_odd_counts/_proof|the proof of L16025]],
in Section 1 take the invariant component labels and
the first-entry labels through a fixed cutoff, with a
separate value for no entry. These are finite after
restricting components to a finite list and pooling the
rest. In Section 2 use (1), with the high prefix bound
of Section 3 here for the early dates. This gives both
the scaled survival mass and negligible scaled probability
of $m'<\tau<\infty$. In Section 3 there use (2). On
each retained cycle of odd period $q$, label by the
count to a reference odd site modulo $q$, which transforms
by subtracting one at each odd departure. Its permutation
orbit is uniform by invariance of the limiting law.
On escape use the entry label through the cutoff, with
trivial permutation. Only these phases and marks are
needed, and (2) includes equal labels. In Section 4 there
use (3) for the first visits and cycle entries. Hence the
floor comparisons, normal integrals, and sign estimates
of Sections 4–5 there apply unchanged. These replacements
supply all probability inputs of the moving product and
late tag assertions without invoking the arithmetic
hypothesis.
