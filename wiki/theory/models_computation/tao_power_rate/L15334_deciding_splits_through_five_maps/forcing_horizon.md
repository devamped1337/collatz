---
name: theory/models_computation/tao_power_rate/L15334_deciding_splits_through_five_maps/forcing_horizon
desc: |
  For each arity an effective bound on the next possible mixed
  merger at every uncrossed prefix of a failed split. The proof
  uses finite parity words and permits arbitrary rational group
  intercepts.
tags: []
sources: []
created: 2026-12-26T06:14:10Z
updated: 2026-12-26T06:14:10Z
---

# theory/models_computation/tao_power_rate/L15334_deciding_splits_through_five_maps/forcing_horizon

***

The reduction in
[[theory/models_computation/tao_power_rate/L15334_deciding_splits_through_five_maps/_index|L15334]]
uses the following fact at every list size up to its arity bound.

**Lemma.** For every integer $s\ge2$ there is a computable $N=N(s)\ge2$
with the following property. Take at most $s$ rows
$3^{a_i}u+b_i$ with $u\in\mathbb Z_2$, $a_i\in\mathbb Z$, $b_i\in\mathbb Z[1/3]$.
Prescribe a partition of their labels into nonempty blocks. If no
pair in different blocks can merge on any word of length at most
$N$, some finite word attains exactly the partition, with the
remaining counts in any prescribed block order. A mixed pair joins
two blocks, and a crossing is a merger of a mixed pair. Attainment
means that the classes of equal remaining maps are exactly the blocks.

For a split into two blocks, attainment is equivalent to reaching a
prefix at which every mixed pair has shortest merger time greater
than $N$. Thus for a failed split, at **each** uncrossed prefix
**some** continuation of length at most $N$ crosses. The continuation
can depend on the prefix.

## Words and pairs

Use the shortcut $T(x)=(3^e x+e)/2$ on $\mathbb Z_2$, with $e$
the parity of $x$. A word specifies successive low bits of $u$.
Writing $u=r+2^t v$ after $t$ bits, a row has remaining map
$T^t(3^{a_i}r+b_i)+3^{a_i+J_i}v$, where $J_i$ counts its odd
departures before $t$ and $a_i+J_i$ is its count. Equality of
remaining maps is a merger and persists. An odd slope in the
binary sense lets either next parity of any one row be prescribed.
Thus for each row the parity words permute the input words at every
length. Changing to any row as variable also permutes the cylinders.
On each cylinder this merely precomposes all remaining maps by
one affine bijection, preserving mergers and count differences.

For a parity word with $J$ odd dates $0\le t_1<\cdots<t_J<t$ write
$$
 T^t X=3^J X/2^t+U,\qquad
 2^t U=\sum_{j=1}^J3^{J-j}2^{t_j}.
$$
This follows by substitution. At fixed $J$ the numerator determines
the word by reading its valuation at two and removing that term
successively. For $Y=3^d X+I$, the new signed count difference
$h$ and relative intercept $B$ satisfy
$$
 h=d+J_Y-J_X,\qquad B=3^{J_Y}I/2^t+U_Y-3^h U_X. \tag{1}
$$
Write $\delta$ for the shortest merger time of the pair, zero at
identity. Concatenation shows that a step lowers it by at most
one, and $\delta\ge |d|$ because a gap moves by at most one.
The relations with $\delta\le t$ are listed by setting $h=B=0$
in (1) for the $4^t$ pairs of parity words, padding an earlier
merger to date $t$. One may check the resulting candidates by
forward iteration. In particular, at a distinct tie $d=0$,
$$
 \delta\le t\quad\Longrightarrow\quad 3^{-t}\le |I|\le 2^t, \tag{2}
$$
since $J_X=J_Y$ and $I$ is a difference of two sums of
$2^{t_j}/3^j$. Absolute values here are real.

With $X$ the lower row and gap $d>0$, agreement for $l$ steps
means $(3^d-1)X+I\equiv0\bmod 2^l$, by the parity bijection.
Hence disagreement can be reached within
$1+\nu_2(3^d-1)\le3+\nu_2(d)$ steps. The inequality follows by
factoring successive differences of squares. At the first
disagreement either direction of move is available by changing
that last bit. A positive gap can therefore be raised to at least
$k$ in at most $4k$ bits, since $\sum_{i<k,\,i\ge1}\nu_2(i)<k$.
At a distinct tie the parities agree for exactly $\nu_2(I)$
steps, then differ. Either order can be chosen on that next step.

Here are two operations for integral $I$ in increasing count order.
Integrality persists by (1) since the intercept is in $\mathbb Z[1/3]$
and, when $h\ge0$, its denominator also divides $2^t$. To apply
this one step at a time, orient a tie in the next count order.

* To merge, decrease the gap to zero. At a distinct tie choose the
  orientation $Y=X+J$ with $J>0$. Halve even $J$ by a common even
  step. For odd $J$ make $X$ even, giving gap one with intercept
  $(3J+1)/2$. Halve this by common even steps until odd, say $A$.
  Making the lower row odd gives a tie of difference
  $(A-1)/2<J$. This proves termination.
* To reverse a positive gap, first decrease it to one. An odd
  intercept other than $1$ gives a distinct tie on a lower odd
  step. Halve nonzero even intercepts first. Zero becomes $-1$
  on a common odd step. From intercept $1$ the lower parities
  $0,1,1$ give successively $(d,I)=(2,2),(2,-1),(1,-2)$, so
  halving once gives $-1$. At the distinct tie wait for the
  disagreement and choose the reversed order. Raise the new gap
  as far as wanted.

## Balancing the rows

Put $R=2^{s-1}$. The next parity signs $\xi_i=2e_i-1$ form a vector
$\sigma a$, where $a_1=1$, the pattern $a$ is known before the bit
and $\sigma=\pm1$ is freely chosen. Alternate the choices separately
on successive occurrences of each pattern. Every coordinate sum
then has absolute value at most $R$, so every gap changes by at
most $R$ from its start. Every row has at least $(t-R)/2$ odd
departures, clearing any fixed powers of three in the denominators
of its coefficients by the remaining map formula. Thus the merger
operation above suffices for all pairs, proving finiteness of $\delta$.

On every suffix of length $l$ the linear multiplier is at most
$3^R(\sqrt3/2)^l$. Summing the contributions of size $1/2$ gives
$0\le U\le K=4\cdot3^R$. By (1) a sufficiently long balanced word
therefore gives an integral relative intercept with
$$
 |B|\le 1+K(1+3^h)
$$
for every pair retaining its order. Indeed its initial term tends
to zero, and the two integral remaining intercepts differ after
scaling the lower by the integer $3^h$.

## A finite estimate for one pair

We next show how to change several separated gaps at once. The
estimate adapts the averaging in
[“Moves before a small gap”](../../../../../paper/parts/p07_machinery/two_paths_common_bits.tex)
by bounding the width of the possible intercepts at fixed counts.

Fix $0<\eta\le1/4$, $\rho=\eta^2/16$ and an integer $g\ge1$.
Start a pair with gap in $[3g/4,5g/4]$. On $5g$ fair bits the
probability that its signed gap $h$ at $t=4g$ is in this same
interval and that
$$
 \left|g^{-1}\sum_{j=t}^{t+g-1}\xi_X(j)\xi_Y(j)\right|>\eta
$$
is at most $1000(g+1)^2 2^{-\rho g}$. This is a joint bound,
uniform in the initial intercept.

Use $X$ as variable and replace $I$ by an integer congruent to it
modulo $2^{5g}$, preserving all parities in question. Set
$A=2^{\rho g}$. Each offset $U$ at $t$ has mean $t/4$ since
its next value is $(3^e U+e)/2$ with $e$ fair given the past.
Discarding offsets above $A$ costs at most $2g/A$ in probability.
Fix both counts with $h$ in range. The first term of $B$ in (1)
is fixed. Thus the possible integers $B$ meet at most $5A$ bins
$[j3^h,(j+1)3^h)$, since the varying terms lie in $[-3^h A,A]$.

For each such $B$, (1) fixes $2^t U_Y$ modulo $3^h$. At the fixed
count there are at most $1+2^t A/3^h$ possible words on $Y$,
each of fair mass $2^{-t}$. The joint mass with the counts and
cuts is at most $2^{-t}+A/3^h\le 2A/3^h$, since $3^h<2^t$.
Given the past the next $g$ bits use a fresh uniform lower residue
and the upper residue given by $h,B$. Averaging their failure
probability over a **whole** bin of $B$ differs from the
independent experiment by at most $2^g/3^h\le2^{-g/8}$,
by counting residues modulo $2^g$ for each lower residue. Under
independence the parity products are independent fair signs.
Their two-sided tail is at most $2\exp(-\eta^2g/2)$ by applying
$\cosh z\le\exp(z^2/2)$ at $z=\eta$ to the exponential moments.
Multiplying the joint mass bound by the bin length and summing
over bins and counts gives at most
$$
 2g/A+10(4g+1)^2 A^2\big(2\exp(-\eta^2g/2)+2^{-g/8}\big),
$$
which implies the estimate since the parenthesis is at most
$3\cdot 2^{-8\rho g}$.

## Adjusting separated counts

Take $\eta=1/(1024s^4)$ and $Q=1/\rho=2^{24}s^8$. Set
$$
 b=Q^2,\qquad D=R(b+2),\qquad L=32D,\qquad G_0=8Q^3R.
$$
Then $G_0\ge8(s^2L+D)$, $(2(b+1))^{10}\le2^{\rho b}$ and
$$
 1000(g+1)^2 2^{2bR-\rho g/2}\le\eta
 \qquad(g\ge G_0). \tag{3}
$$
Indeed $\log_2 x\le\sqrt x$ for $x\ge16$, so
$10\log_2(2(b+1))\le20+20\sqrt Q\le Q$. For $g\ge G_0$,
$2bR\le g/(4Q)$ and
$\log_2(1000(g+1)^2/\eta)\le12+3\sqrt g\le g/(4Q)$,
using $g\ge16Q^3$.

Suppose we have at least two rows and all initial gaps are at
least $G_0$. Given integers
$|w_i|\le sL$, we can make $J_i-n/2$ differ from $w_i$ by
at most $L/8$ on all rows at the end of one word of length $n$.
Every gap stays within a quarter of its initial value throughout.
Take $n\ge 2bs^2L$ with $5\max g\le\eta n$, where $g$ runs over
the initial pair gaps.

To see this, assign each pattern $a$ a sequence of signs of its own,
in groups of $b$ occurrences. Write
$\beta_a=2\langle a,w\rangle/n$, so $|\beta_a|\le1/b$.
At each group end round the desired cumulative sum $\beta_a kb$
after $kb$ occurrences to a nearest even integer. Each group then
needs sum $0$ or $\pm2$. Choose its order uniformly among words
of that sum, independently across groups and patterns. Reveal only
the next sign for the pattern actually encountered. Even within
a group the cumulative discrepancy per pattern is at most $b+2$.
Consequently, at each $l\le n$,
$$
 \left|J_i(l)-l/2-n^{-1}\sum_{j<l}a_i(j)\langle a(j),w\rangle\right|\le D. \tag{4}
$$
In particular each centered count is bounded by $s^2L+D$,
as required for the gap control.

Conditional on any revealed history of positive probability,
each prescribed next word of $m$ bits has probability at most
$$
 2^{-m}\,2^{2bR}\,(2(b+1))^{m/b}. \tag{5}
$$
The proposed word itself determines the interleaving of the
patterns. For each pattern ignore at most two boundary groups.
Each full fresh group has at least $2^b/(2(b+1))$ possible
orders by the central binomial coefficient and its neighbor.
All such groups are still independent because the history reveals
only prefixes of the sequences. This proves (5).

For a pair of initial gap $g$, discard the first $4g$ steps and
divide the rest into windows of length $g$, discarding a final
fragment. For each full window condition on the history **four
window lengths before its start**. Both the gap then and the gap
at the window start are in the required range under our sampling
rule. Apply (5) on the next $5g$ bits to the joint event of the
pair estimate. The factor above fair mass is at most
$2^{2bR+\rho g/2}$, so by (3) the probability of a bad average
in that window is at most $\eta$. The discarded fraction is at most
$\eta$. Hence the expectation of
$$
 |C_{ij}|=\left|n^{-1}\sum_{t<n} a_i(t)a_j(t)\right|
$$
is at most $3\eta$ for every pair, since $a_i a_j=\xi_i\xi_j$.
Some word has $\sum_{i<j}|C_{ij}|\le3\binom{s}{2}\eta$.
In (4) at $l=n$ the diagonal term is $w_i$ and the total error
is at most $D+3\binom{s}{2}\eta sL<L/8$.

### Adjacent operations

Start with all gaps at least $2G_0$ and put the rows in increasing
count order. Prescribe targets at least $3G_0$ for consecutive gaps.
Use $w_1=0$ and $w_{i+1}-w_i$ equal to $L$ or $-L$ toward the
corresponding target, or zero at equality. Each actual change has
error at most $L/4$. Thus a target distance above $2L$ decreases
by at least $3L/4$, and a distance at most $2L$ stays so.
All endpoints retain gaps at least $2G_0$. Repeat to reach every
target within $2L$.

For a selected adjacent pair take target $3G_0$. After adjustment
and long balancing its gap $h$ lies between $2G_0$ and $4G_0$,
with integral intercept of modulus at most $1+K(1+3^h)$.
On this finite family take a common upper bound $M$ for the
lengths needed to merge or to reverse to gap at least $2G_0$,
using the pair operations. This defines $M$ before setting the
other targets. Set all of them to $4G_0+2L+R+M$. During balancing
and the local operation each outside gap loses at most $R+M$,
so the other rows stay separated from one another and from both
selected rows. Adjacent exchanges can now arrange the prescribed
blocks in any order. Adjacent mergers within blocks finish the
task, retaining gaps at least $2G_0$ between representatives.

## Reaching separated counts

Write $p=\binom{s}{2}$ and $F_0=2G_0$. For $1\le j\le p$ put
$$
 k=F_{j-1},\qquad h=5k+1,\qquad m=(2^j-1)(2h+1),\qquad
 F_j=R+m+h. \tag{6}
$$
Leave $j$ pairs unmarked and mark all the others. Suppose every
unmarked pair has $\delta>F_j$ and every marked pair has gap at
least $F_j$. We can reach gaps at least $F_0$ without a merger.
Induct on $j$, the case $j=0$ being immediate.

If any unmarked pair has positive gap, raise it to at least $k$
within $4k$ bits and mark it. Every other gap or shortest merger
time loses at most one per bit, so induction applies. Otherwise
all unmarked pairs are distinct ties. Let $t$ be the smallest
valuation at two of their differences. They remain distinct ties
through date $t$. At date $t$ we want every unmarked $\delta>h$
and all marked gaps at least $h$. For $t\le m$ any word works.

For $t>m$ balance for $t-m$ bits. The marked gaps lose at
most $R+m$ through date $t$, whatever the last $m$ bits.
Every unmarked pair stays tied throughout. If its difference
at the start of those $m$ steps is $I$, then at date $t$ it
is $3^r I/2^m$, where $r$ is the common odd count in the $m$
steps. By (2) the values of $r$ for which $\delta\le h$ at
date $t$ lie in an interval of width at most $2h$, since
$2^h3^h\le 3^{2h}$.

Order the $j$ ties arbitrarily. Give tie $i$, for $1\le i\le j$,
a segment of $2^{j-i}(2h+1)$ consecutive steps, in that order.
The lengths sum to $m$. On entering this segment let $c$ count
the earlier odd departures of this pair in the $m$ steps, and
let $v$ be the number of steps after the segment. Its length
is $v+2h+1$. Prescribing its common parity throughout as even
or as odd confines the final $r$ respectively to
$$
 [c,c+v]\quad\text{or}\quad[c+v+2h+1,c+2v+2h+1].
$$
The forbidden interval cannot meet both. Choose the safe
parity, which is possible by prescribing the first row of this
pair. The choice works regardless of all later bits, so it
preserves every earlier guarantee, including for pairs sharing
a row. At date $t$ every unmarked time thus exceeds $h$.

One more bit opens a shortest tie. Raise its gap to at least $k$
and mark it. These last operations cost at most $1+4k=h-k$
bits, leaving the induction hypotheses with $j-1$ pairs unmarked.
This proves the claim, including simultaneous releases.

Take $F=F_p$ and $N(s)=sF$. Assume all mixed times exceed $N(s)$.
While any pair in a common block has
$\delta\le F$, merge it by a shortest word and collapse duplicates
in each block. This costs at most $(s-1)F$ bits, keeping every
mixed time greater than $F$. All remaining pairs now have
$\delta>F$, so the induction applies with all of them unmarked
since their number is at most $p$ and $F_j$ is increasing. The
adjacent operations attain the partition in the requested order.

For two blocks the converse follows by opening the gap of the two
distinct representatives beyond $N$ after attainment, waiting out
a distinct tie if necessary. In particular, if attainment fails,
the fraction of continuations from any uncrossed prefix remaining
uncrossed for $n$ more bits is at most
$(1-2^{-N})^{\lfloor n/N\rfloor}$, by applying the lemma anew
every $N$ bits. This conclusion gives no deadline for a crossing
on a specified path or for reaching a prefix with all mixed times
above $N$ when the split is attainable.
