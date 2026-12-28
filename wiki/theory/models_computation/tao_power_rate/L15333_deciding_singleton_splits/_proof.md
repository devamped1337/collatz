---
name: theory/models_computation/tao_power_rate/L15333_deciding_singleton_splits/_proof
desc: |
  A test with a fixed number of odd steps leads to finite completion
  from one known map. Directing parity disagreements bounds the count
  gaps in a minimal obstruction. Balancing the other steps gives a
  linear bound on the depth of an attaining prefix.
tags: []
sources: []
created: 2026-12-26T05:34:08Z
updated: 2026-12-26T05:34:08Z
---

# theory/models_computation/tao_power_rate/L15333_deciding_singleton_splits/_proof

***

We prove the singleton assertions of
[[theory/models_computation/tao_power_rate/L15333_deciding_singleton_splits/_index|L15333]].
Only the last comparison with weights uses
[[theory/models_computation/tao_power_rate/L14563_a_measure_of_splits_on_the_affine_group/_index|L14563]].

## 1. Residual maps

Work on $R=\mathbb Z[1/3]$. For parity $p$ of the reduced numerator,
write $T(x)=(3^p x+p)/2$. The inverse branch $v\mapsto(2v-p)/3^p$
takes $R$ bijectively onto the class of parity $p$. Thus every word of
$t$ parities specifies one residue modulo $2^t$, with $T^t$ ranging
over $R$ there. Each map in $G=\{u\mapsto3^a u+b:a\in\mathbb Z,\ b\in R\}$
permutes these residues. We can use the designated map as variable
$y$ and prescribe its successive
parities instead of the low bits of the original input.

On a residue $u=r+2^t v$ the site of an initial map $3^a u+b$ at
date $t$ is affine in $v$, with slope $3^{a+J}$ where $J$ counts its
odd departures so far. Call $a+J$ its count. Equality of the remaining
maps is therefore equality of sites and counts. It persists and is
unchanged by using the current designated site as variable.

Write a neighbor as $A=(d,c)$, meaning $A(y)=(y-c)/3^d$. Its count
is $g=-d$ above the designated count. On a designated letter $p$,
substitute the inverse branch and advance $A$ by its parity $f$.
The new neighbor is
$$
 f=(p-c)\bmod 2,\qquad d'=d+p-f,\qquad
 2c'=3^p c+p-3^{d'}f.                                      \tag{1}
$$
For given $p,d',c'$ each $f=0,1$ gives one parent by solving (1).
Reduction modulo two verifies the required parity. Thus any one entry
has finitely many computable lifts through a fixed word.

Let $B_j$ be the points reaching zero with at most $j$ odd departures
and $B=\bigcup_j B_j$. A witness for a finite neighbor set $S$ is
$y\in B$ with $A(y)\notin B$ for all $A\in S$. Call $S$ positive if
it has a witness and zero otherwise. Write $D_j(S)$ if $B_j$ has no
witness. We keep just one copy of each repeated neighbor. Zero sets
are closed under adjoining neighbors. A set is zero exactly when
both children are zero, since membership in $B$ is preserved in both
directions by a step. A child witness lifts through a word at the
additional cost of its number of ones.

## 2. Testing a fixed cost

Membership in $B$ is decided at the first integer. A nonzero numerator
cannot halve forever, each odd step clears a factor three while one
remains in the denominator, and nonzero integers never reach zero.
Inverting the branches from zero gives exactly
$$
 B_j=\left\{-\sum_{i=1}^r 2^{t_i}/3^i:
    0\le r\le j,\quad 0\le t_1<\cdots<t_r\text{ integers}\right\}.
$$
For $r>0$ the last term forces reduced denominator $3^r$ and the
least magnitude at that denominator is $1-(2/3)^r$.

Call $A$ a cover if it becomes the identity $I$ on repeated designated
evens. This happens just when $A(0)$ reaches zero with exactly $d$
odd steps, by its site and count. For a cover other than $I$ we have
$d>0$. Immediately before its last odd step, at date $t_d$, it has
become $(1,1)$, since its value at zero is then $-1/3$. It sends
$-1/3$ to $-4/9$, too small in magnitude for $B$. Thus
$s_{t_d}=-2^{t_d}/3$ witnesses against the original cover alone.

Every noncover misses $B$ on $s_N=-2^N/3$ for all sufficiently large
$N$. Through $t\le N$ steps its parities are the same as on input
zero. After $r$ neighbor odds the change in site is
$$
 -2^{N-t}3^{r-d-1}.
$$
If $A(0)$ misses $B$, choose a fixed $t$ with nonzero integer site
and $r>d$. Such a site takes infinitely many odd steps. For large
$N$ the perturbed site is a nonzero integer. If $A(0)$ hits, take
$t$ at the hit. For $r>d$ the change itself is a nonzero integer.
For $r<d$ the site at date $N$ is $-3^{r-d-1}$ and its next step
is strictly positive. Equality would give a cover.

Hence $D_1(S)$ forces a cover. To test $D_0$ try zero. At positive
budget, stop on $I$, and if there is no cover find a witness by
increasing $N$. Otherwise try each possible first odd date strictly
before the earliest all-even merger with $I$, recurring on the
resulting list at one less budget. Zero and longer initial even runs
are blocked. This terminates and returns a witness on failure of
$D_j$. In particular the only minimal zero set of size one is
$\{I\}$, and one odd step suffices for every positive singleton set
of neighbors.

## 3. Balanced choices and directed disagreements

Use at most $m$ labeled neighbors. There are at most $M=2^m$
patterns of agreements with the designated parity, known before
choosing it by (1). Changing $p$ complements all parities. On a
stretch to be balanced, keep the sum of $2p-1$ separately for
each pattern in $[-1,1]$, starting at zero. At zero either choice
is free. At an endpoint the next occurrence must return the sum to
zero. On any prefix every pairwise count gap changes by at most $M$,
since each pattern contributes zero or a signed copy of its sum.
On a prefix of length $l$ each odd count differs from $l/2$ by
at most $M/2$. On a general interval of length $l$ this bound is
$M$, by subtraction.

**A finite set of possible entries.** Take initial height $H\ge1$,
that is $|d|\le H$, $3^H c\in\mathbb Z$, $|c|\le3^H$. By (1) height
can increase by at most one per step. If $|d|\le K$ throughout a
balanced stretch then, with $J$ designated odds up to time $t$,
$$
 \begin{aligned}
 |c_t|&\le 3^M\left((7/8)^t|c_0|+4(1+3^K)\right),\\
 v_3(c_t)&\ge\min\{v_3(c_0)+J,0,d_t\}.
 \end{aligned}                                               \tag{2}
$$
Indeed each product of linear coefficients over $l$ steps is at
most $3^M(\sqrt3/2)^l$, and each additive term has magnitude at most
$(1+3^K)/2$. Sum the geometric series. The valuation bound holds
even without balancing or a gap bound. It follows by induction in
(1) using $d'\le d+p$, with $v_3(0)=+\infty$.

At $t=10H+M$, $J\ge (t-M)/2\ge H$ and $(7/8)^t3^H\le1$. Thus $(d_t,c_t)$
belongs to the finite set $F_K$ defined by
$|d_t|\le K$, $|c_t|\le3^M(1+4(1+3^K))$, and
$v_3(c_t)\ge\min(0,d_t)$. In the coordinate of the row of lower
count, the higher row now has integral intercept. Indeed if
$d_t\ge0$ invert the neighbor map, and if $d_t<0$ use it directly.
These arguments work for any two rows with one used as variable.
The interval estimate holds for every row.

**Moving a pair.** For two distinct remaining maps prescribe which
row takes the odd step whenever their parities disagree. On agreement
steps only, use the preceding balancing rule, carrying its sums across
disagreements. A next disagreement can always be reached. In fact,
if the absolute count gap is $l>0$, it takes at most
$$
 M+1+v_2(3^l-1)
$$
steps including the disagreement. Otherwise every allowed word of
this length $n$ would give agreements throughout. Two such words
could differ among their first $M+1$ letters, since each forced
agreement choice resets a pattern to zero. In the lower row's
coordinate the two sites start at $x,3^l x+z$. Agreement throughout
implies
$$
 (3^l-1)x+z\equiv0\pmod {2^n}.
$$
Subtracting for the two words forces the same $x$ modulo $2^{M+1}$,
contrary to the residue bijections. At gap zero the nonzero constant
difference itself prevents agreement past its 2-adic valuation.

In particular, making the higher row even and the lower odd at
each disagreement brings a gap $a>0$ to zero within $(M+4)a$
steps. Indeed $v_2(3^l-1)$ is 1 for $l$ odd and $2+v_2(l)$ for
$l$ even by successive squaring, and
$\sum_{l=1}^a v_2(l)\le a$. At every prefix the total change in
any gap due to the agreement steps alone is bounded by $M$.

## 4. Completing a partial obstruction

Induct on $m\ge2$, assuming the complete finite families of minimal
zero sets of sizes $k<m$ and nondecreasing upper bounds $b_k$ on
witness cost for positive sets of at most $k$ neighbors. Start with
$b_1=1$. Put
$$
 h_m=\max_{1\le k<m}(b_k+b_{m-k}).
$$
For each fixed $A$ we can compute a finite family $\mathcal C_m(A)$
of all $m$-sets containing $A$ that satisfy $D_{h_m}$ and have no
proper zero subset.

Start with $S=\{A\}$. At size $m$ apply the two tests just stated,
using Section 2 and the smaller families. At size $k<m$ discard a
zero $S$. Otherwise take a witness of cost at most $b_k$ and follow
its letters past its hit of zero, continuing with evens. Each member
of $S$ eventually has the form
$$
 v\mapsto z_i+3^{g_i}v,\qquad z_i\in\mathbb Z\setminus\{0\},
 \qquad g_i\ge b_{m-k},\qquad |z_i|3^{-g_i}<1/3 .
$$
Indeed after integrality the count above the designated one tends
to infinity. The ratio halves on evens and on odds falls by a factor
at least $3/2$, since $|Tz_i|\le2|z_i|$. The displayed maps take all
of $B_{b_{m-k}}$ to nonzero integers. At zero use $z_i\ne0$, and
elsewhere use the strict inequality and Section 2.

In every desired completion the remaining $m-k$ entries alone must
now satisfy $D_{b_{m-k}}$, since any witness there lifts at total
cost at most $h_m$. Even after coincidences their residuals therefore
contain a smaller minimal zero set. Try every lift of one of its
possible entries outside $S$, adjoin it to $S$, and restart at the
root. Each trial uses only the cost bound for that trial. Finite
branching and the decrease of the free slots prove the assertion.

## 5. Bounding and extracting all minimal obstructions

Start at a minimal zero $m$-set and call the first occurrence of a
smaller minimal zero subset an exit. Before exit the residuals are
again minimal zero $m$-sets. A coincidence or an identity forces
exit. Take every one-step parent $A$ of every entry of the smaller
minimal sets, through either letter. The set just before any exit
lies in the finite union of the families $\mathcal C_m(A)$ for
these parents. Over both children of every set in that union choose
integers $C,L\ge1$, $Q\ge0$ bounding respectively $|d|$, $|A(-1)|$,
and the denominator exponent of $A(0)$ for all entries. These bound
all exits, including entries outside the smaller obstruction.

**Gaps.** Consecutive evens lead to exit by the cover test, and
$d$ never increases there. Thus $d\ge-C$ at every minimal zero
$m$-set. Suppose some $d_i>C+M$. Choose any other neighbor $j$.
Use Section 3 on the two, prescribing $i$ even and $j$ odd on
disagreements. Each such step increases $d_i-d_j$ by one, never
decreases $d_i$, and never increases $d_j$. The agreement steps
change either gap by at most $M$ in total. Thus $d_i>C$ throughout,
so exit is impossible. The rows stay distinct, hence we can keep
reaching disagreements. Since $d_j\ge-C$, $d_i$ grows without bound
while $d_j$ stays between $-C$ and $d_j(0)+M$.

From arbitrarily late prefixes take separate fresh balanced stretches.
The first gap stays above $C$ and the second stays bounded by a
fixed $K$ depending only on the starting list and $m$. By (2) we
can bring the second entry into $F_K$ while retaining arbitrarily
large first gaps. Every resulting set lies in the finite union of
$\mathcal C_m(A)$ for $A\in F_K$, a contradiction. Thus
$|d|\le D=C+M$.

**Intercepts.** On the even path up to exit each neighbor takes at
most $2D$ odd steps. Inverting them gives $3^{Q+2D}A(0)\in\mathbb Z$.
On the odd path the designated site is $-1$ and each neighbor takes
at most $2D$ even steps up to exit, or forever if there is no exit.
In the latter case it is eventually always odd, hence eventually
$-1$, since otherwise each odd step decreases $v_2(x+1)$ by one.
An odd inverse cannot increase $\max(1,|x|)$ and an even inverse at
most doubles it. Thus
$$
 |A(-1)|\le2^{2D}L,\qquad |A(0)|\le2^{2D}L+3^D .
$$
Together with the gap bound these give a computable finite universe.

**Deletion.** Take all $m$-sets in this universe without a smaller
zero subset. Delete a set when either child neither contains a
smaller obstruction nor remains in the collection. Repeat until
stable. No minimal zero set is lost. A witness for a survivor would
keep its residuals in the surviving collection, since every prefix
would still have a witness. Past its hit of zero, each neighbor
would take infinitely many odd steps, forcing $d$ to minus infinity.
This proves exactness. The maximum wait to a merger on consecutive
evens over the families through size $m$ bounds that wait from
every prefix of every zero list of at most $m$ neighbors.

**Cost.** Now take the families $\mathcal C_m(A)$ for the even
parents of entries of minimal zero sets through size $m$. Discard
zero sets using the completed families. Find the least witness
cost of each remaining set by increasing the budget in Section 2.
Take $b_m$ to be the maximum of $h_m$ and those costs. Indeed if a
positive $m$-set satisfies $D_{h_m}$, follow evens to the first
zero node, which exists by coverage. Its predecessor is positive,
still satisfies $D_{h_m}$, and still has $m$ distinct neighbors
since $h_m>b_{m-1}$. It belongs to a tested family. Lift its
witness through evens at no additional cost. This closes the
induction.

For a lower bound take $q=2/3$ and the $m$ neighbors
$$
 A_i(y)=(3^i(y+1)-2^{i+1})/3,\qquad 0\le i<m .
$$
The first even of any point in $B_{m-1}$ occurs at some $i<m$.
After $i$ initial odd steps $y+1=q^i(T^iy+1)$, so $A_i$ has
halved $i$ times to $(T^iy-1)/3$ and merges on this even.
At $y=-1+q^m$ there are $m$ odds and then zero. At date $i$ the
neighbor has denominator $3^{m-i+1}$ and magnitude
$(2-q^{m-i})/3$, below the minimum by $(1-q^{m-i})/3$.
The least cost is exactly $m$.

## 6. A short prefix for a positive set

We first show how to merge neighbors once their counts are sufficiently
far above the designated count. All constants here are computable from
$m$. A height bound $H$ applies to every current neighbor.

**Merging two rows.** Suppose at least two neighbors remain. Choose
the two with the lowest counts, writing their gaps above the
designated count as $g_1\le g_2$. Use Section 3 to tie them. At
each forced disagreement the first takes an odd step, so its gap
cannot fall. Every other gap starts at least at $g_2$ and can lose
at most one on each of the $g_2-g_1$ disagreements. Thus at every
prefix all gaps are at least $g_1-M$, allowing for the agreements.
Length and resulting height are $O_m(H)$.

At the tie the relative map is a translation. Its displacement
$(c_1-c_2)/3^d$ at common $d$ gives it height $O_m(H)$.
Balance all rows afresh, paying at most another
$M$ in each gap. The internal gap of the pair stays within $M$.
By (2), in $O_m(H)$ steps the pair in lower-count coordinates
belongs to a finite family $x,3^l x+z$, $l\ge0$, $z\in\mathbb Z$.

Each such pair can be merged. First tie it by Section 3. Integrality
of its intercept persists since the initially higher row stays at
least as high until the tie. Indeed in lower-row coordinates
$d_0=-l$, $v_3(c_0)\ge-l$, and $d_t\le-l+J$, so (2) gives
$v_3(c_t)\ge d_t$ while $d_t\le0$. At a
tie order the rows as $x,x+J$ with $J\ge0$ integral. Stop at zero.
For even $J>0$ take both even to halve it. For odd $J$ make $x$
even. The other row becomes $3x'+(3J+1)/2$ over the new first
row $x'$. While the intercept is even take both even, reaching a
positive odd intercept $z'$. Make the lower-count row odd and the
other even. The new tied difference is
$(z'-1)/2\le(3J-1)/4<J$. This proves termination. Every prescribed
parity of a row is available by (1). Let $K_m$ bound these final
word lengths over the finite family. To compute $K_m$, run this
last construction on each pair in isolation. Pulling a chosen
parity back through the current affine bijection selects a bit of
the common input without changing the length.

Consequently an initial minimum gap of
$$
 L_* = 1+(m-1)(2M+K_m)
$$
suffices. Repeat at most $m-1$ times, collapsing repeated neighbors
after each merger. All gaps stay positive and the final neighbors
are one map distinct from $I$. Length and height are $O_m(H)$
because each round increases the height by at most a fixed factor.

**Moving a specified entry.** For any finite set of possible marked
entries and target $L$, a positive list containing such an entry
has a bounded length prefix keeping the list positive and bringing
its marked gap $g$ to at least $L$. The bound depends only on this
finite set, $m$, and $L$. To compute it, fix the marked entry alone.
For each positive partial set of fixed entries follow a witness
past its hit of zero until the marked gap is at least $L$. The
fixed residuals are positive. If the whole list there is zero, a
minimal zero subset contains some entry outside the fixed residuals.
Try all lifts of such entries from the computed families, adding one
to the fixed set at the root and restarting. Discard zero partial
sets. Each branch fixes at most $m$ entries and at full size the
chosen prefix works. The maximum length tried suffices. Positivity
at the end implies positivity at every earlier prefix.

**Raising all counts.** Let $P$ consist of the one-step parents of
entries of all minimal zero sets through size $m$. If the current
list misses $P$, either letter preserves positivity, since a zero
child would contain an obstruction.

Keep all $n\le m$ labels even when some coincide. At stage $s$ we
have selected $s$ labels with gaps at least $L_s$. Define thresholds
backwards from $L_n=L_*$. For $L=L_{s+1}$ let $R_s$ be the bound
for moving a marked entry in $P\cup F_{L+M}$ to gap at least $L$.
Take
$$
 L_s=L+2M+R_s+1+\max_{A\in P}|d(A)|.
$$
If an unselected label already has gap at least $L$, select it.
Otherwise choose any unselected label. If its gap is negative, tie
it with the designated row by Section 3. Each forced disagreement
then has $p=0$, so no gap falls there. Balance afresh until the
chosen entry belongs to $F_{L+M}$, using (2) since it starts this
stretch at gap in $[0,L)$. Interrupt either procedure as soon as
the list meets $P$. Up to this point the loss of any gap is at most
$2M$, and positivity persists. No selected entry can have met $P$.
Thus an unselected label is available in $P\cup F_{L+M}$. Move it
by the marked-entry construction and select it. All old selections
retain gaps at least $L$.

The first stage has no prior selections. Each stage costs $O_m(H)$
in its starting height by Section 3 and the fixed bound $R_s$.
Thus at the end all gaps are at least $L_*$, with total length and
height $O_m(h)$ in the original height $h$. The merger construction
now gives an attaining prefix of length at most $C_m h$ for some
computable integer $C_m$.

## 7. Attainment, depth, and weight

Conversely at an attaining prefix there is one common neighbor
different from $I$. Section 2 gives a witness against it, which
lifts to the original list. In fact at **any** two-class prefix
one can take either remaining map as designated. The other is
a single nonidentity neighbor and Section 2 gives a separating
witness with at most one further odd departure on the chosen
side. Pull it back through the designated map and the prefix.
Thus for any attainable split, with either size of the two parts,
each side separately occurs as the set of rows reaching zero.
The cost bound and the depth bound for singleton splits may use
different choices.

For $m\ge2$ take $A_i(y)=y+i2^h$ for $1\le i\le m$, with $h$ large
enough that $m2^h\le3^h$. Zero is a witness. Through $h$ steps all
parities agree on every prefix, and the site differences at time
$t\le h$ are the initial differences times $3^{J_t}/2^t$, where
$J_t$ is the common odd count. Thus depth greater than $h$ can be
necessary.

Finally L14563 identifies attainable splits with those of positive
fair weight. By its proof on consistency, a prefix of length $t$
attaining the split contributes $2^{-t}$ times the remaining pair
distance to its weight. Indeed on every continuation the partition
persists or the distance becomes zero, and the conditional mean
distance is the current distance. Distinct remaining maps have
distance at least one by the count gap, or at equal count by the
first parity disagreement, as in that proof. Hence the positive
weight is at least $2^{-C_m h}$.

## 8. Nine rows and every sublist

For $i\ge0$ put $R_i(v)=3^{\lfloor i/2\rfloor}v+2-(i\bmod2)$,
with initial count $\lfloor i/2\rfloor$. Consider a finite list
of these distinct maps. To isolate a row $3^a v+c$, take
$v=-c/3^a$. Every row of smaller exponent is then positive,
since $c\le2$ and the constant of the other row is at least
one. Every other row of exponent at least $a$ is a nonzero
integer. Neither a positive rational nor a nonzero integer
can hit zero. This proves the singleton assertion for the
whole family.

Restrict now to the first nine rows, numbered from zero.
Encode a subset $A$ by the mask $\sum_{i\in A}2^i$. An
unordered full split is specified by the mask of the side
containing row zero. This gives the odd masks below 511.
For 253 of these the [prefixes](evidence/assets/two-class-prefixes.txt)
give a date $n$ and a residue $r$ modulo $2^n$. The
[finite check](evidence/main.py) verifies by iteration at $r$
that there are exactly two counted classes, the stated side and
its complement. At $r+2^n u$ a site at date $n$ with adjusted
count $h$ increases by $3^h u$. This preserves the partition.

The only missing full masks are $73$ and $201$. Each split on
$q$ retained rows extends in $2^{9-q}$ ways by choosing a side for
each omitted row. Every attained full split restricts to an
attained split whenever both sides remain. Thus only a sublist
of size at least eight could have a missing split. At size eight
the two missing full splits have the same restriction only on
omitting row 7, since that is the only place where their
indicators differ and the restrictions cannot be complements.
The one remaining test there is
$$
 A=\{0,3,6\},\qquad B=\{1,2,4,5,8\}.
$$

### No prefix attains this split

Call a counted merger across $A,B$ a crossing. It suffices to
prove that any input in $\mathbb Z_2$ avoiding crossings forever
has at least seven counted classes at every date. Indeed, after
a prefix with two classes one can avoid merger forever. When
counts differ, choose the bit that makes the row of higher
count odd. Its slope is a unit modulo two. At tied counts,
different parities separate the counts, and the common branch
at equal parity is injective.

For $v=0$ the rows at any date are distinct as counted sites.
For $v\ne0$, write $v_2(v)=2m+s$, with $s=0$ or $1$. When
$v$ is even, one step takes $R_i(v)$ to $R_{i+1}(v/2)$ with
the corresponding count. Two such steps restore the list at
$3v/4$ with all counts increased by one. Hence at the first
odd argument the rows are $R_{i+s}(y)$ at
$y=3^m v/2^{2m+s}$ with common count adjustment $m$.

After three more steps the following table applies. A pair is
a crossing. A triple gives sites $x,3x+2,9x+8$ with consecutive
increasing counts. Its middle row is on the opposite side
from the other two. Row labels refer to the original sublist.

| $s$ | $y\bmod8$ | Pair or ordered triple | $y$ giving $x=-1$ |
|---|---|---|---|
| 0 | 1 | $2,3$ | |
| 0 | 3 | $0,1$ | |
| 0 | 5 | $3,1,0$ | $-3$ |
| 0 | 7 | $5,3,2$ | $-1$ |
| 1 | 1 | $5,6$ | |
| 1 | 3 | $3,4$ | |
| 1 | 5 | $6,4,3$ | $-1/3$ |
| 1 | 7 | $8,6,5$ | $-1/9$ |

The table follows by substitution at one representative per
residue, then the prefix identity above. The first site in a
triple has nonzero slope, so its indicated exceptional argument
is unique. While $x$ is odd all three sites are odd and the
same form persists. Unless $x=-1$, the valuation of $x+1$
decreases by one per odd step until $x$ is even. The next
sites are $b,3b+1,9b+4$ with $b=x/2$. One further step
merges the middle row with the first if $b$ is odd, and with
the last if $b$ is even, in both site and count.

At each of the four exceptional arguments, direct iteration
through date 13 from the odd argument gives at least seven
counted classes, no crossing and at most one zero site. Each
site is on one of the cycles through $0,1,-1,-5,-17$,
whose edges the program verifies. On the union of these
cycles the map is a permutation. At equal sites distinct counts
retain their difference. Thus the bound of seven persists at
all later dates and holds at all earlier dates by persistence
of mergers. This proves the nonattainment for eight rows,
and therefore for both full extensions.

The same calculation gives the **exact set** of inputs avoiding
a crossing forever for the eight-row split. It is
$$
 \{0\}\ \cup\ \bigcup_{m\ge0}(4/3)^m\{-3,-1,-2/3,-2/9\}.
$$
Indeed the four entries are $2^s y$ in the exceptional rows of
the table. The initial even steps preserve the pairwise count
differences after each two steps. The checked absence of crossings
at the exceptional arguments, followed by the permutation of the
cycles, therefore suffices as well. This set is countably infinite
and consists of rational points.

### Counting the two orientations

The total number of unordered splits over all sublists is
$$
 \sum_{q=2}^9\binom9q(2^{q-1}-1)=9330.
$$
Exactly three fail. To see which orientations occur as the
set of rows reaching zero, the [rational witnesses](evidence/assets/nine-split-examples.tsv)
give all 512 full masks except $73,201,310,438$. For each
input iterate each row to its first integer. Every nonintegral
odd step reduces the denominator exponent by one, and a
nonzero numerator cannot halve forever. Membership in the
basin is equivalent to getting zero there.

Both orientations therefore occur for every attainable
restriction, since each has a full witness on either side.
Neither orientation of an exceptional split can occur. It
would avoid crossings, while the exceptional inputs above
give at most one zero on the eight rows and $v=0$ gives none.
The empty and full patterns on each sublist are restrictions
of their full witnesses. Over all sublists, including the
empty one, each row can be omitted, retained outside the
pattern, or retained inside it. Exactly $3^9-6=19677$ of
these choices occur.
