---
name: theory/models_computation/tao_power_rate/L16134_recurrent_blocks_of_boolean_marks/_proof
desc: |
  Build many tests of a low bit using histories with
  different biases. A count deficit gives simultaneous
  disagreement on enough tests to withstand errors.
  Compare repeated substituted words at their length scales.
tags: []
sources: []
created: 2026-12-27T07:50:44Z
updated: 2026-12-27T07:50:44Z
---

# theory/models_computation/tao_power_rate/L16134_recurrent_blocks_of_boolean_marks/_proof

***

For [[theory/models_computation/tao_power_rate/L16134_recurrent_blocks_of_boolean_marks/_index|L16134]]
Sections 1–6 prove the dictionary bounds. Section 7 proves
the morphic comparison independently. Use binary logarithms
throughout. All integer mark comparisons below assume the
finite-place rational Subspace Theorem.

## 1. Two ways to read a word

For a binary word $w$ of length $H$ put $k_s=\sum_{i<s}w_i$,
$K=k_H$, indexing from zero. Write
$$
 C_w=\sum_{i:w_i=1}2^i3^{K-k_i-1},\qquad x_w=-C_w/3^K.
$$
Use the same shortcut on $\mathbb Z[1/3]$ with parity
given by the reduced numerator. The inverse branches
$z\mapsto 2z,(2z-1)/3$ give $x_w$ the parities $w$
and terminal zero. With these parities any start $x$
has $2^H T^H x=3^K x+C_w$. The parity word and the
residue modulo $2^H$ determine each other since adding
$2^i$ changes the site at date $i$ by an odd number
and preserves earlier parities.

Choose $1/2<q<p<p_*$. For bias $r=q,p$ let $\nu_r$ be
the law on the ternary integers of
$\sum_{j\ge1}3^{j-1}2^{-s_j}$, where $s_j$ are successive
positions of ones counting from one in a backwards sequence
of independent bits of mean $r$. It is stationary for
appending a chronological independent bit $e$ and applying
$z\mapsto(3^e z+e)/2$. It has a density with respect to
Haar probability, even conditionally on all successive
counts in blocks of a fixed sufficiently large length $t_0$
backwards from the terminal. Indeed for a binomial count
$k$ of parameters $t_0,r$, the entropy chain rule gives
$$
 \mathbb E\log\left(3^k/\binom{t_0}k\right)
 =t_0(r\theta-h(r))+H(k)<0
$$
since $H(k)\le\log(t_0+1)$. Given the counts the placements
are independent uniform, so
[[theory/models_computation/tao_power_rate/L15032_conditional_offset_given_block_counts/_index|L15032]]
applies. Averaging over the counts gives absolute continuity.

The unconditional measure is equivalent to Haar on the units.
It is supported there by its first term. By stationarity
the positive set of its density contains its image under
division by two up to null sets. The measures coincide,
so this set is invariant modulo null sets. Multiplication
by two permutes all unit classes at depth $j$ cyclically,
since $v_3(4^{3^i}-1)=i+1$ by successive cubing. The set
has equal relative measure in every unit class at every
depth, hence full relative measure by approximation by
cylinders. In particular positive uniform lower bounds
on the $\nu_q$ masses of sets give positive uniform lower
bounds on their $\nu_p$ masses by absolute continuity.

## 2. A comparison with a biased parity word

For $Y=3^d X+b$ in $\mathbb Z[1/3]$, $d$ integral, write
$D_i=d+J_i(Y)-J_i(X)$ with $J_i$ the count before date
$i$. At that date the line has slope $3^{D_i}$ and an
intercept determined by the past. Thus disagreement of
the next parities is determined before reading the next
left bit. For independent left letters of bias $r>1/2$,
$D$ changes only on disagreements, going down on a one
and up on a zero. On the moving dates this is a biased
walk, extended if necessary by unused bits. Starting at
$-a<0$, the probability of ever reaching zero is at most
$((1-r)/r)^a$ by stopping the martingale
$(r/(1-r))^{D_i}$.

For fixed $a$ and tolerance $\eta>0$, uniformly in the
intercept, except with probability at most
$((1-r)/r)^a+\eta+o(1)$ we have $D_m\le-cm$ for some
$c=c(r,\eta)>0$. Indeed while $D\ne0$, $l$ agreements
force the two current inputs equal modulo $2^l$. If
$l>v=v_2(3^D-1)$ this fixes the left input modulo
$2^{l-v}$, if possible, with probability at most $r^{l-v}$.
Successive squaring gives $v\le2+v_2(|D|)$ also for
negative $D$. The conditional expected wait including
the next move is $O_r(1+v)$. Each negative level is visited
at most $1/(2r-1)$ times in expectation by the walk of
moves, since at a visit the probability to descend and
never return is at least $r(1-(1-r)/r)$. The expected
time to zero or $k$ moves is therefore
$$
 O_r\left(\sum_{i=1}^{a+k}(1+v_2(i))\right)=O_r(a+k).
$$
Take $k=\lfloor c' m\rfloor$ with $c'$ small, apply
Markov's inequality, and sum the exponential deviation
bounds for the biased walk over all lengths at least $k$.
The estimate is uniform for $a$ in any fixed finite range.

We need a finite list of pairs
$$
       y=3^d u+b,\qquad v=(y-1)/3,\qquad
       d\ge2,\quad b\in\mathbb Z,\quad b\equiv4\bmod9 .           \tag{3}
$$
For each desired failure tolerance, if $u$ has a length
$m$ parity word of bias $p$, then with at least the
desired success probability for large $m$, some pair
has the following properties. Within a bounded number
of steps $y$ joins $u$ in site and count, starting $y$
with count $d$. At the end $v$, started with count
$d-1$, has deficit at least $cm$ relative to $u$,
for some fixed $c>0$.

First take $A$ large so $((1-p)/p)^A$ is as small
as required. Fix $0<\delta<(p-q)/2$. Call a trial word
$w$ of length $L$ good if it begins with one, its count
$r$ satisfies $|r-qL|\le\delta L$, and the adjusted
gap of $(y-1)/3$ relative to $y$ after $L$ steps,
from $-1$ with $y$ following $w$, is at most $-A$.
The initial one takes the gap to $-2$. By the preceding
bound and binomial concentration a uniformly positive
fraction under bias $q$ are good for all large $L$.
Take the union $E_L$ of the classes
$$
           2^{-L}(3^r\cdot4+C_w)\pmod {3^{r+2}}
$$
over good words. An independent stationary $q$ input
in $4\bmod9$ followed by a good word puts the terminal
in this union. Hence $\nu_q(E_L)$ and then $\nu_p(E_L)$
are bounded below by positive constants.

Try finitely many lengths $L_1<\cdots<L_J$, starting at
$L_0=0$. Choose each so the fresh block of length
$L_i-L_{i-1}$ at bias $p$ contains at least
$(q+\delta)L_i+2$ ones except with probability below
half the last lower bound. Feed it an independent
stationary $p$ input. With probability bounded below
the count test holds and the terminal is in $E_{L_i}$.
On the count test the necessary trits depend only on
this fresh block, since every earlier contribution to
the terminal is multiplied by at least this many factors
of three. Thus each trial has a positive conditional
success probability bounded below after any preceding
history. Fix $J$ large enough that failure throughout
has suitably small probability.

At the first success choose a witnessing $w$ by a fixed
rule. With $w'$ the true prefix of length $L_i$ and
$k$ its count, put $d=k-r$ and $b=(C_{w'}-C_w)/3^r$.
These satisfy (3). Inversion shows $y$ follows $w$ and
joins $u$ with matching adjusted count at $L_i$. Its
companion now has gap at most $-A$ relative to that
common site. All these choices used only the prefix.
Apply the negative gap estimate to the remaining
independent letters and the finitely many resulting
gaps. This proves the assertion by making each of the
three losses smaller than a third of the tolerance.
The list consists of all pairs obtained this way.

## 3. Many copies of each test

Choose small $\beta,\epsilon>0$ with $4\beta<1/2$,
$2\epsilon<\beta/10$,
$$
  \rho(g+\epsilon)<R,\qquad
  (1/g-\xi)(g+\epsilon)+h(4\beta)<1 .                            \tag{4}
$$
Take $H\to\infty$ in multiples of $t_0$ and
$N=\lceil2^{(g+\epsilon)H}\rceil$. Draw $w$ with bias $p$
and $I$ independently uniform among $0,\ldots,N-1$.
Use rational origin $z=x_w-N-I$ so the center $x_w$
has index $N+I$ in a block of length $3N$. With probability
$1-o(1)$ all $|k_s-ps|\le H^{2/3}$ by binomial tails.
We impose this condition throughout, so $|x_w|\le N$ and
$|z|\le3N$ by the formula for $C_w$.

At any interior date $\epsilon H\le t\le(1-\epsilon)H$
set $k=k_t$, $u=T^t x_w$, and $C=C_{w_{<t}}$. Each
form in (3), including the companion, is $3^j u+c$
with $j\ge1$ fixed and $3\nmid c$. Put
$D=3^j C+2^t c$ and choose an odd positive target prime
to three congruent to $2^{-t}D$ modulo $3^{k+j}$.
By [[theory/models_computation/tao_power_rate/L14148_prescribing_the_odd_departure_profile/_index|L14148]]
there are at least $2^{Rt-o(H)}$ distinct length-$t$
words $a$ with count $k+j$ reaching this target in
strict arrivals. Use the constant profile $(k+j)/t$,
uniformly in a compact subinterval of $(0,p_*)$.
Each word comes from one starting site by inversion.
Each satisfies $C_a\equiv D\bmod 3^{k+j}$ and gives
a different integer shift
$$
          i=(D-C_a)/3^{k+j},\qquad T^t(x_w+i)=3^j u+c.          \tag{5}
$$
Indeed a prescribed terminal and parity word have a
unique inverse with exactly those parities. Every proper
nonempty suffix, and the whole word, has multiplier
less than one by strict arrival. Thus
$C_a/3^{k+j}\le t2^t/3^{k+j}$ by bounding the individual
summands. Also $C/3^k\le2^{gt+O(H^{2/3})}$ by the prefix
count bounds. Hence $|i|\le N$. The shifts can be chosen
using the prefix alone, for instance by taking all such
strict arrivals at the least permissible target.

Use Section 2 for the remaining $H-t$ letters. Except
with arbitrarily small probability the designated pair
of forms at $t$ supplies at $H$ a first terminal zero
with count $K$ and a companion terminal with count
$K-d_t$, where $d_t\ge\lambda H$ for some fixed
$\lambda>0$. The counts include the $t$ steps in (5).
This is uniform over interior dates.

Require also, at a date used, that the class $C\bmod 3^k$
contain at most
$$
                      2^{\sqrt H}\binom tk/3^k                 \tag{6}
$$
length-$t$ words of count $k$. For any one $t$, by counting
words the union of exceptional classes, scaled by $2^{-t}$
and taken over $k$, has Haar measure at most
$(H+1)2^{-\sqrt H}$. A stationary $p$ input driven by the
prefix has terminal congruent to $2^{-t}C$ modulo $3^k$.
Absolute continuity gives failure probability $o(1)$
uniformly per date. There is no need to condition on $k$.
Take the tolerance in Section 2 small compared with
$\beta$. By the expectation of the number of bad dates
and Markov's inequality we retain with probability at
least $9/10$ a pair $(w,I)$ with all prefix bounds and
at least $(1-\beta)H$ successful interior dates including
(6).

## 4. Many origin residues

Group retained pairs by $(K,z)$. There are at most
$2^{(p\theta+g+\epsilon)H+o(H)}$ groups by the bound
on $|z|$ and denominator $3^K$. Each pair has probability
at most $2^{-(h(p)+g+\epsilon)H+o(H)}$. Fix $\delta'>0$
with $R-\delta'>\rho(g+\epsilon)$. Deleting groups
of fewer than $2^{(R-\delta')H}$ retained pairs costs
$o(1)$ by multiplication. Center indices in one group
are distinct since $z,I$ determine $x_w$ and then $w$.

There remain $\gg 2^H$ distinct residues $r=z\bmod 2^H$.
To prove this extend the true letters backwards before
date zero to obtain a stationary ternary terminal $U$ at
$H$. Give all successive $t_0$-block counts backwards
from $H$ so that $K$ is fixed. By Section 1 the conditional
density exists. Discard the event this density at $U$
exceeds a large fixed $D_0$, at cost below $1/10$.
Indeed the joint law of terminal and counts is independent
of $H$ and the conditional density is finite almost surely.
Let $l$ be the representative of $U\bmod3^K$ in $[0,3^K)$.
Then $2^H l\equiv C_w\bmod3^K$. The integer
$2^H l/3^K+z$ represents $r$ modulo $2^H$, so for fixed
$r$ there are $O(1+3^K N/2^H)$ possible $l$ because
$|z|\le3N$. Each has retained conditional mass at most
$D_0/3^K$. For given letters at most one $I$ gives $r$
since $N<2^H$, costing another factor $1/N$ by independence.
As $3^K N\ge2^H$ on the retained count range, the mass
per residue is $O(D_0 2^{-H})$, also after averaging.
This proves the count.

## 5. Translating to actual starts

Fix one surviving group per residue and write $m$ for
its size. Put $B=\log X\ge C_0 H^2$ with $C_0$ a large
constant to be chosen. Sample an integer $a$ uniformly
through $X$ in this residue. We have
$$
              a=z+2^H Z/3^K
$$
for an integer $Z$ varying in a class modulo $3^K$.
Discard $a\le2^{3H}$ at cost $2^{-B+O(H)}$. Each site
in the block then avoids every fixed defect through
date $H$ by halving. The rational and integer blocks
share all first $H$ parities coordinatewise. For each
successful comparison the first terminal now equals $Z$.
The second equals
$$
                      Y=3^{-d}Z+b',
$$
where $d=d_t\in[\lambda H,K]$ and $|b'|\le2^{O(H)}$
by iterating the rational sites. This holds for all
centers in the group with the same $Z$.

Take two terminals, allowing $Z$ with deficit zero, and
let $\Delta$ be the absolute difference of deficits.
The terminal of greater deficit $d$ varies in a class
modulo $3^{K-d}$ through a height of log $B+O(H)$,
up to $2^{O(H)}$ terms at the lower end. The other is
$3^\Delta$ times it plus an intercept of magnitude at
most $2^{O(H)}$, integral by evaluation at one such
integer origin. By
[[theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_index|L14401]]
the mark disagreement probability of the two terminals is
$$
 \frac{4V\sqrt{(1-\theta/2)/\pi}}{\sqrt B}
       \left(\Delta+O(\sqrt H+H/C_0)+o(H)\right),               \tag{7}
$$
where $V$ is the natural variance. Indeed its fixed-set
labels determine $f$ on taking all defects. Independent
draws differ with probability $2V$. The fair constant is
$\Delta+O(\sqrt H)$ by Section 1 of that proof. Expanding
the error function costs $O(H^3/B)$ inside the parentheses,
since the modulus exponent and log intercept are $O(H)$
and $\Delta\le H$. The bound is uniform by the parameter
ranges of L14401, with constants bounded for $C_0\ge1$.
Identical forms satisfy (7) directly.

Choose $Y_0$ of least deficit over all successful dates
and centers. The event $E$ that $f(Z)\ne f(Y_0)$ has
probability $\gg H/\sqrt B$ for large $C_0$. Write $P$
for disagreement probability. For each $Y$ the probability
of $E$ and $f(Z)=f(Y)$ equals
$$
              (P(Z,Y_0)+P(Y_0,Y)-P(Z,Y))/2 .
$$
The leading terms of (7) cancel in this order by the
choice of $Y_0$. Take $C_0$ sufficiently large, then $H$
large, to bound each conditional failure probability by
$\beta/2$. With conditional probability at least $1/2$
there are at most $\beta mH$ such failures. Including
initially unsuccessful dates leaves at most $2\beta mH$
absent comparisons, hence at least $(1-4\beta)H$ dates
with disagreement at $m/2$ or more centers.

## 6. Recovering bits despite errors

Given a candidate word and the true low $t$ bits of the
origin, test every center indexed by $N+I$ passing the
prefix bounds through $t$ and (6). At interior dates
try each pair (3) by taking separate majorities over its
two sets of shifts (5), breaking ties deterministically.
If they differ, cast one vote. For the uncorrupted block
each majority is the true mark of the form at date $t$,
as all earlier sites are beyond the defects. A difference
certifies that $y$ is odd. Otherwise $v$ is odd and
$Tv=y/2=Ty$, giving equal marks since both sites are
also beyond the defects. The two choices of the next
origin bit change the parity of $u$ and hence of $y$,
so the vote selects the correct bit. This applies even
at centers outside the group. Predict the bit of most
votes, with a fixed default on ties or unused dates.

At a fixed date an altered coordinate participates in
at most $2^{Rt+o(H)}$ majorities. For each form $3^j u+c$
its site at date $t$ determines the center's site $u$.
For fixed $k$ all such center prefixes then have the same
$C\bmod3^k$ by the affine formula. Bound (6) gives at
most $2^{Rt+o(H)}$ prefixes by the binomial entropy
bound and $k=pt+O(H^{2/3})$. A prefix and terminal
determine the center uniquely. There are only $O(H)$
choices of $k$ and a fixed number of forms. Each changed
majority costs at least $2^{Rt-o(H)}$ altered positions.
Thus for any fixed multiple of $N^\rho$ errors the number
of affected votes is at most
$2^{\rho(g+\epsilon)H+o(H)}=o(m)$. At the dates with
at least $m/2$ correct comparisons, the prediction remains
correct.

Consequently for $\gg H/\sqrt B$ of the origins of each
selected residue, any such approximation predicts their
first $H$ bits with at most $4\beta H$ errors when given
the preceding true bits. One approximating word can do so
on at most $2^{h(4\beta)H}$ residues, since the error set
reconstructs the bits in order. For general $n$ choose
the largest permitted $H$ with $3N\le n$, so
$\log n=(g+\epsilon)H+O(1)$. Restrict dictionary words
to their first $3N$ letters. The allowed errors are a
bounded multiple of $N^\rho$. By (4) the whole dictionary
accounts for only $o(2^H)$ residues on successful decoding.
Each remaining selected residue contains $\asymp X/2^H$
origins. This proves (1) after adjusting the height constant.

For fixed large $n$, add the two constant words to the
dictionary and use (1) with $\xi/2$. Every remaining word
has a finite scaled limit by
[[theory/models_computation/tao_power_rate/L14561_the_last_two_groups_of_affine_starts/_index|L14561]]
on the translates $x+i$ with test the indicator of that
nonconstant word. There are only finitely many for this
$n$, so at least one limit is positive. This gives (2).
Take $\rho=0$, then $\xi\downarrow0$ and $p\uparrow p_*$
for the recurrence assertion.

## 7. A fixed substitution

Let $F$ now denote a scalar mark minus its natural mean
and let $b$ be any real coding, absorbing the final
letter map. Normalize both to be bounded by one. We prove
$$
                      \sum_{x\le X}F(x)b(u_x)=o(X).             \tag{8}
$$
The natural vector law exists in total variation by
[[theory/models_computation/tao_power_rate/L14137_marks_at_macroscopic_translates/_index|L14137]].
For any one vector value its indicator is a mark.
Applying (8) to the indicators and restricting to a
finite set carrying arbitrarily nearly full limiting mass
gives the assertion in total variation. The binary error
bound follows by averaging the two conditional costs of
the constant predictions.

Replace the substitution by a fixed power so each
irreducible component of its incidence matrix is primitive
or a single zero, taking a common multiple of the periods.
This preserves the limiting word. Each entry of the $k$th
matrix power is eventually zero or asymptotic to
$c k^d\Lambda^k$ with $c>0$, $d\ge0$ integral and
$\Lambda\ge1$. Indeed decompose walks along chains of
components with specified connecting edges. By the
Perron–Frobenius theorem the internal counts in a primitive
component divided by its spectral radius to the walk
length tend to positive constants. A zero component
allows only length zero. Divide by the largest radius
on the chain to the total length. Smaller components
then contribute summable sequences, and convolving $r$
sequences tending to positive constants gives a positive
constant times $k^{r-1}$ by counting weak compositions.
Finitely many chains give the asserted form. Thus these
asymptotics also hold for nonvanishing letter lengths,
and the mean coding on each nonvanishing iterated word
has a limit.

Take $k$ least with $|\sigma^k(a)|\ge X$. This length
is $O(X)$ by the maximum one-step length. Write
$c k^d\Lambda^k$ for its asymptotic.

If $\Lambda>1$, fix $m$ and split the word according to
$\sigma^m(a)$, each letter expanded $k-m$ times. No
reachable letter grows faster than the initial one since
it occurs in some fixed iterate. The slower types have
total size $o_m(X)$. Each block of a leading type has
length $l\asymp\Lambda^{-m}X$ with comparison constants
independent of fixed $m$ for large $k$. Discard the
possible partial block at the end. For $q$ full copies
of a type starting at $s_i$, Cauchy–Schwarz bounds their
contribution by
$$
   \sqrt l\left(\sum_{j<l,\ j\ge0}\left|\sum_i F(s_i+j)\right|^2
                 \right)^{1/2}\le l\sqrt q+o_m(X).
$$
Indeed the distances between copies lie between $l$
and $X$, so L14137 makes each cross term $o_m(X)$.
Its octave result extends to subintervals by subtracting
prefixes and halving them down to an arbitrarily small
fixed fraction of $X$. For fixed $m$ there are boundedly
many terms. Since $ql\le X$, summing over the fixed
alphabet costs $O(\Lambda^{-m/2}X)+o_m(X)$, including
the partial block. Let $X$ grow, then $m$.

If $\Lambda=1$, then $d\ge1$ and $X\asymp k^d$. On
the reachable alphabet every primitive component is a
single loop of weight one, since a strictly positive
integer matrix of size at least two has spectral radius
at least two. Other letters are transient. Degrees of
polynomial length growth cannot increase down an edge,
taking eventually empty words to have degree $-\infty$.
For a loop letter $v$ of degree $j\ge1$ write
$\sigma(v)=u v w$. Then
$$
     \sigma^i(v)=\sigma^{i-1}(u)\cdots u\,v\,w\cdots\sigma^{i-1}(w)
$$
where the list ends at the initial word on each side.
Each side word has degree at most $j-1$ by summing lengths.

Put the coded prefix on the cyclic grid of size $N$,
the least power of two strictly above $X$, zero elsewhere.
Write $G$ for this vector and $A_s$ for the average of
$s$ consecutive positions starting at each site. In
normalized square norm, for $1\le j\le d$ and
$(j-1)/d<u<v<j/d$,
$$
            \|A_{\lfloor X^u\rfloor}G{}-{}
                   A_{\lfloor X^v\rfloor}G\|_2=o(1).             \tag{9}
$$
Expand the initial word down to loop letters of degree
$j$, letters of lower degree, or final single letters.
Keep whole remaining iterates at the cut. A letter of
degree $e\ge j$ gives $O((k+1)^{e-j})$ pieces. For a
transient letter sum over its children by induction down
the component graph. For a loop of degree $e>j$ sum
$O((i+1)^{e-1-j})$ over its successive side iterates and
add the central letter. The base cases use one piece.
The lower degrees and single letters occupy
$O((k+1)^{d-1})=o(X)$ positions. Split each degree-$j$
loop piece into its two side lists and central letter.
All boundaries including truncation and padding affect
$O((k+1)^{d-j} X^v)=o(X)$ positions. In one list either
averaging length cuts at most two partial iterates of
total length $O((k+1)^{j-1})=o(X^u)$. All but finitely
many whole iterates have means within any fixed tolerance
of the limiting side mean. Eventually empty lists have
bounded length. These observations prove (9).

At grid frequency $t=r/N$ represented in $[-1/2,1/2)$,
the multiplier of $A_s$ differs from one by $O(s|t|)$
and has modulus at most $1/(2s|t|)$ for $t\ne0$ by the
geometric sum. By Parseval, (9) gives vanishing Fourier
energy of $G$ on $X^{-v'}\le |t|\le X^{-u'}$ whenever
$u<u'<v'<v$. Thus outside any fixed small neighborhoods
of the scales $j/d$, $0\le j\le d$, in $-\log|t|/\log X$,
the energy vanishes. Include frequency zero with the
last neighborhood. For the centered mark on the full
grid, the proof of
[[theory/models_computation/tao_power_rate/L14560_coalescence_at_a_typical_shift/_proof|L14560, From leading digits to frequency bands]]
gives the atomless arcsine energy law on
$\log|r|/\log N$ for $r\ne0$. Replacing its grid mean
by the natural mean costs $o(1)$ in norm, and the zero
frequency is negligible. Since $\log N/\log X\to1$,
the limiting upper bound on the mark energy inside these
neighborhoods tends to zero as they shrink. Cauchy–Schwarz
on the two regions and Parseval prove (8), since $N\le2X$.
