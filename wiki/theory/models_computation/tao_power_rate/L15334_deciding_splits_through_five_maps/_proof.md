---
name: theory/models_computation/tao_power_rate/L15334_deciding_splits_through_five_maps/_proof
desc: |
  Search normalized states and discard certain obstructions. For
  termination, a long branch of a failed split would have only
  three pairs left to monitor. A finite calculation and a parity
  argument exclude such a branch.
tags: []
sources: []
created: 2026-12-26T06:14:10Z
updated: 2026-12-26T06:14:10Z
---

# theory/models_computation/tao_power_rate/L15334_deciding_splits_through_five_maps/_proof

***

For [[theory/models_computation/tao_power_rate/L15334_deciding_splits_through_five_maps/_index|L15334]]
use the [uniform horizon](forcing_horizon.md) for (a). We prove
(b) by induction on the number of rows. At two the empty
word already attains the split. The same argument for all
larger sizes through five includes singleton splits. The
support assertion follows from
[[theory/models_computation/tao_power_rate/L14563_a_measure_of_splits_on_the_affine_group/_index|L14563]].

For (c) see the [partition criterion](partition_support.md).

## States and the stopping rules

Give the rows the two colors of the split. At a prefix use the
remaining maps as rows, with their exponents as counts. Compare
states by normalizing the labeled list by right composition with
the inverse of its first row. This preserves existence of a
continuation of each length giving any chosen partition. Indeed
the change of variable permutes cylinders of each depth, and on
a cylinder gives one common invertible change of tail variable.

An edge joins two rows. Call it mixed if their colors differ.
Write $\delta$ for its shortest merger time over all words, zero
at equality. A step lowers $\delta$ by at most one. The absolute
count gap is a lower bound. For fixed $m$ the relations with
$\delta\le m$ are effectively finite by the two-word inversion
in the horizon proof. Hence the lists connected by such edges range over a
finite family after normalization. The relations along a labeled
spanning tree suffice.

Fix $N=N(5)\ge2$ as in (a). Say that some edges are *open* if
all their $\delta$ exceed $N$. A split is attainable if and only
if some prefix opens all mixed edges. This uses (a) at the
remaining rows in one direction. In the other, after attainment
increase the gap of the two distinct remaining rows past $N$ as
in the horizon proof.

Order each pair by increasing count as $x,3^g x+b$, taking
$b\ge0$ at a tie. Call a list integral when all these relative
intercepts $b$ are integers. This property persists and occurs
eventually on every infinite path. Indeed let $j,k$ count the
subsequent odd departures of the original lower and upper rows
through $t$ steps. By the word expansion, the new intercept
times $2^t$ differs by an integer from $3^k b$ if $g+k\ge j$,
and from $-3^{j-g}b$ otherwise, up to sign at a tie. The
intercept belongs to $\mathbb Z[1/3]$, so it is integral as soon
as $\max(k,j-g)$ clears the ternary denominator of $b$. If both
counts stop, both sites along the given binary input eventually
vanish, since the only all-even tail in $\mathbb Z_2$ starts at
zero. Their relative intercept is then zero as well. There are
only finitely many pairs.

For integral pairs use the names
$$
 X=(0,0),\quad F=(1,1),\quad H=(1,2),\quad
 U=(2,2),\quad P=(1,3),\quad V=(2,5).
$$
The two bits select different lower parities $p$. The upper
parity is $q=(p+b)\bmod 2$. Set $h=g+q-p$. For $h\ge0$ the
child has gap $h$ and intercept
$$
                (3^q b+q-3^h p)/2,
$$
taking the absolute value at a tie. For $h=-1$ the child is
$(1,(1-3b)/2)$ by reversing the order. Only $F$ can go from
distinct rows to $X$ in one step. In order of lower parities
$0,1$ the children of $F$ are $U,X$, and those of $H$ are $F,H$.

Search the tree of actual bits in breadth-first order. At each
node apply these rules.

1. Reject a mixed equality. Collapse equal rows of one color and
   decide the smaller list by induction if any collapse occurred.
   Two distinct remaining classes of opposite colors give success.
2. Discard a repetition of a normalized state on this branch.
   Reject if some proper sublist containing both colors fails
   its prescribed split, using the smaller decisions.
3. At integral nodes reject two mixed $F$ edges with opposite
   lower parities (the lower rows differ modulo two), or two
   mixed $H$ edges sharing a vertex.
   For disjoint mixed $H$ edges write the two lower rows as
   $x,z=3^d x+c$ in increasing count order, $d\ge0$. Reject
   if $c=3^d-1$ and $c\equiv2\bmod4$.

Expand both children elsewhere. Accept on a successful node
and reject if the search empties. Rejection at a node ends
only its branch. A shortest attaining word cannot repeat a
normalized state, since its suffix could be transferred to
the earlier occurrence. Each restriction with both colors
must also be attained.

Opposed $F$ edges force a crossing on either bit. Two $H$ edges
sharing a vertex in a distinct list form a chain with that
vertex in the middle. A common even step produces opposed $F$
edges, and a common odd step preserves the chain. More generally
on two disjoint $H$ edges, $c\equiv2\bmod4$ makes the lower
parities equal and the common even step gives opposed $F$ edges
with lower rows $x/2,z/2$. On common odd steps the edges remain
$H$ and the displacement changes by
$$
 c'=\frac{3c+1-3^d}{2},\qquad
 c'-(3^d-1)=\frac32\bigl(c-(3^d-1)\bigr).
$$
Thus all the rejections in rule 3 prevent opening. This proves
soundness and termination on positive instances. When the answer
is positive one may also search the original words in order of
length for a witness.

## Monitoring at most three edges

For termination on negative instances we need a uniform bound
on the time to open certain small sets of integral edges. Allow
either assignment of an edge's two children to the common bits,
independently for each edge. The joint assignment at a node is a
*matching*, given before we choose a bit. It may depend on the
past. This includes the actual choices even with shared endpoints.

Call a tuple **terminal** if it contains $X$, two $F$'s, or two
$H$'s. For now stop at any terminal, regardless of the actual
parities. Call a tuple **blocked** if some tree of matchings
prevents opening before a terminal. This includes an infinite
branch that never reaches either event. Include all terminals
among the blocked tuples and call all remaining tuples **free**.
A blocked nonterminal admits a matching with both children
blocked. Conversely, such a matching blocks a tuple that is
not already open.

For one edge only $X$ is blocked. A distinct tie holds for
exactly $\nu_2(b)$ steps before splitting. A positive gap $g$
can be made to move within $1+\nu_2(3^g-1)$ steps and increased
at that move. Indeed holding for $l$ steps means the two parity
words agree, so
$$
              (3^g-1)x+b\equiv0\pmod {2^l}.
$$
The lower parity word can be prescribed, and parametrizes $x$
modulo $2^l$. Thus a long enough hold cannot occur for both
first choices. At a move the direction is freely chosen. This
opens one distinct edge in uniformly bounded time, since only
finitely many relations start with $\delta\le N$.

Suppose free tuples of size $r-1$ open in at most $a$ steps.
For $r=2,3$ a nonterminal with one $\delta>N+a$ is free within
$a$ steps provided all nonterminal tuples of size $r-1$ are free.
Open the others. The omitted edge stays above $N$ and cannot
participate in a terminal since $X,F,H$ have times $0,1,2$.
Thus the blocked nonterminals lie in the finite family with
every $\delta\le N+a$. This also bounds opening times on free
tuples. Start with the nonterminal tuples in this family that
are not open. Keep terminals separately. Delete a tuple unless
some matching has both children retained. At stability the
retained choices give a blocking tree, and each deletion round
increases the preceding time bound for free tuples by at most
one, starting with $a$.

**Two edges.** If a blocked nonterminal exists, choose one
maximizing the sum $s$ of the gaps. Follow a blocking tree.
While preserving $s$ and avoiding terminals we remain at a
maximum. A strict increase avoiding terminals is impossible.

* A tie is impossible. Go to the first movement and favor
  growth of a moving positive gap. If this would give two unit
  gaps, only ties moved. Choose on one splitting tie the
  negative output $(1-3b)/2$ to avoid both double types.
* With both gaps positive, a strict increase when available
  cannot shrink either gap and is safe. Otherwise both hold
  or they move oppositely. At two unit gaps in opposition,
  shrink a non-$F$ to a distinct tie. On a double hold at
  two units make a non-$H$ intercept odd. Its children
  $b/2,(3b-2)/2$ have opposite parity and neither is one
  for even $b\ne2$. This avoids a terminal and the next step
  must move.
* For $s\ge3$ drive the first gap down to a tie. On double
  holds force movement by the hold bound. On opposite moves
  shrink the first gap unless it is $F$. At $F$ take the
  avoiding bit to $U$, safe since the second gap was at
  least two. From $U$ take lower parities $0,1,1$, giving
  $(2,1),(1,-1),(0,1)$. At each step we can assume no
  strict growth is available, so the other gap compensates.
  No double type is possible at this sum.

This contradiction proves that all nonterminal pairs of edges
are free. The finite argument now applies to three edges too.
Let $K$ bound opening times from free tuples of all three sizes.

## The finite calculation for three edges

We need three facts.

1. For a nonterminal triple that is not already open, each
   matching has a free child or two terminal children.
2. No blocked nonterminal triple contains $U$.
3. If a blocked triple contains $F,H$, its third edge lies in
   $S=\{X,F,H,(0,1),(1,4),V,(2,7)\}$. The only parameters
   with both children in $S$ are $X,H,P$.

Here is the reduction to [the finite check](evidence/main.py).
If a nonterminal blocked triple has a positive gap,
there is a largest such gap $G$ by finiteness. Mark one edge of
positive gap and cover the other two in blocked tuples by a
table of unordered pairs, permitting a blank $*$ in either
slot. Use
$$
 B=\{(*,X),(F,F),(H,H)\},\qquad
 B^+=\{(*,X),(*,F),(*,H)\}.
$$
These cover terminals at marked gaps at least two and at least
one respectively. At a marked gap above $G$ and at least two
the table $B$ suffices.

Let $C(A,D)$ consist of projected parents admitting a matching
with one child projection in each table. A child $(h,v)$ has
possible parents
$$
        g=h+p-q,\qquad b=(2v+3^h p-q)/3^q .
$$
Try both parities independently and either sign of $v$ at a
tie, keeping $g\ge0$ and integral $b$. Take $|b|$ at an old
tie. Reversal is possible only from a tie whose labels can be
exchanged before inversion. This accounts for all preimages.

The program's `combine` computes $C$ or intersection. With a
specified pair in the first table it inverts each entry and
tests the two complementary children against the other table.
With a blank it tries each clause of the second table in both
orders and imposes the conditions slot by slot. Two blanks
leave a blank, and one blank requires just the other child.
For intersection it uses two copies of a parameter in place
of its children. It drops clauses covered by a blank.

**Bounding the gaps.** Suppose $G\ge3$. Begin with $B$ at
$G+1$ and add levels $G,G-1,G-2$ in that order. Given the
table $A$ immediately above, start
$W=B^+\cup C(A,\mathrm{all})$ and close it under adjoining
$C(W,W)$. In a blocking tree an occurrence outside $W$ must
hold the marked gap, since a move would give a child above.
At least one child stays outside $W$ by closure. This can
continue forever. Two such children are impossible, since the
hold congruence for $l>\nu_2(3^g-1)$ cannot hold at two lower
arguments of opposite parity. Therefore one child lies in $W$.
Starting from the unrestricted table, five updates
$R\gets W\cup C(W,R)$ preserve coverage.

After each addition refine from top to bottom. Intersect each
current table $R$ with the union of the terminal table,
$C(R,R)$ for a hold, and $C(A,D)$ for a move, using its
upper and lower neighbors $A,D$. At the bottom use $B^+$
for terminals and an unrestricted lower neighbor. At higher
levels use $B$ for terminals. The program makes up to twelve
refinement rounds per addition. Only the closure of $W$
requires stabilization, which is checked. The table sizes
below the boundary are successively
$$
                  (17),\quad(14,79),\quad(3,14,79).
$$
The last top table equals $B$, impossible for a nonterminal
at the maximum. Thus the two-level calculation with upper
boundary three covers gaps two and one.

**Bounding the intercepts.** In a blocked nonterminal with a
positive gap, mark a largest gap in the triple. At two the only
blank requires $X$. At one a blank requires $X,F$, or $H$.
In that last case, mark the $F$ or $H$ instead. If the new
projection still requires a blank, the other special type
must occur, since repetitions would be terminal. Thus two
entries are specified by an exact clause or as $F,H$. After
dropping terminal pairs and entries above the marked maximum,
there are 38 possible specified pairs.

For each, `leave` checks that one gap can be raised past two
without a terminal within six steps, trying both children as
alternatives for every matching. Follow these choices on a
blocking tree. By that time a terminal must have occurred
because the gaps of blocked nonterminals are at most two.
It must involve the third edge, which therefore reaches
$X,F$, or $H$. This confines it initially to the 203 ancestors
through at most six steps with gaps at most two.

Combine the two lists, keeping nonterminals with some positive
gap. Delete a triple unless a matching has both children
allowed, where each may be terminal, all ties, or still on
the list. This retains every blocked triple in the sample.
The sizes are
$$
                 7379,\ 788,\ 107,\ 31,\ 17,\ 14,\ 14.
$$
For every remaining triple each matching with both children
allowed gives two terminal children. Thus fact 1 holds for
positive gaps, since a matching with two blocked children
blocks a parent that is not already open.
Each remaining triple contains $F$ or $V$ and none contains
$U$. A nonterminal of three ties cannot be blocked either.
At their first movement there is no $X,F$, or $V$ output.
Each moving tie gives $H$ on at most one bit. Some child thus
has a positive gap and at most one $H$, contradicting the
list. Finally the third entries beside $F,H$, together with
$X,F,H$ themselves, give $S$. Inverting both children checks
the last assertion of fact 3.

## Two disjoint edges of type H

Return to actual choices. Monitor at most three mixed edges
of distinct integral rows. With two $F$ edges, either some
two $F$ edges are opposed or we can take the bit making
their lower sites even. This gives two $U$'s and no monitored
crossing. The resulting
tuple is free by fact 2 or the two-edge result.

Now suppose two monitored $H$ edges are disjoint and a third
edge, if present, joins a fifth row to one of the four. Exclude
the shared $H$ obstruction of rule 3. With $x,z,d,c$ as there,
we show that **unless $c\equiv2\bmod4$ the monitored edges
open within $K+4$ steps**.

For odd $c$, each child has $F,H$. With just two edges this
suffices. With a third, some child is free unless that edge
is $P$, by fact 3. Write its sites $t,3t+3$ and choose $t$
odd. They become $v,v+1$ with $v=Tt$. Next take the $F$
lower site even, giving $U$. No monitored edge crosses. To prevent a
free tuple, both the tie and the remaining $H$ must give $H$
by fact 2. This needs $v$ even and the remaining $H$ lower
site odd.

* If $t$ was the shared endpoint, its $H$ persisted and
  contains $v$, impossible since both sites have the same
  parity.
* If $3t+3$ was shared, it was the lower site of its $H$.
  Otherwise $3t+3=3w+2$ would give tied rows $w,t$ differing
  by $1/3$, contrary to relative integrality. Thus $v+1$
  is the new $F$ lower site, chosen even, so $v$ is odd.

For $4\mid c$ try the common even choice, giving aligned
$F$ edges. The preceding $F$ argument succeeds unless the
third edge gives $X$ or an opposed $F$. The only parents of
$X$ or $F$ are $X,F,H,V$, so in this exception the third
edge was $F$ or $V$. Take common odd instead. The third
edge now gives $U$ or $(3,8)$ respectively, by taking
the other choice. If $c'$ is odd the odd case works. If
$4\mid c'$ the even exit works since neither parameter has
a child $X$ or $F$. If $c'\equiv2\bmod4$, then $d$ is even
by the formula for $c'$ and one more common odd gives odd
$c''$. Neither child of $U$ or $(3,8)$ is $X,H$, or $P$,
so the odd case again works. This proves the bound.

## Why a negative search stops

Suppose the search on a negative instance does not terminate.
Finite branching gives an infinite path of distinct normalized
states. Along this path the rows eventually have integral
relative intercepts, are distinct, and have positive answers
on every proper restriction with both colors. The full answer
remains negative.

At each such state draw the mixed edges of $\delta\le h$,
where $h=N+K+4$. Opening these edges within $K+4$ steps
would open all mixed edges, since each omitted $\delta$ loses
at most one per step. This is impossible on the path.

Only finitely often can a connected component have at least
four vertices. For a connected list this follows from the
spanning tree bound. For a component of four and one isolate,
the normalized four rows range over a finite family. Their
split is attainable, so over these restrictions there is a
finite bound $b$ for opening their mixed edges. Some mixed
edge to the isolate must have $\delta\le N+b$, else the same
word would suffice globally. The full list is therefore
connected at $\max(h,N+b)$ and again ranges over a finite
family.

Thereafter the graph has at most three edges, since it is
bipartite and all components have at most three vertices.
A terminal is impossible on this tail. Indeed rule 3 and
the $F$ argument exclude two $F$ edges and any two $H$
edges with a shared vertex. For disjoint $H$ edges any
third edge must join the fifth row to one of the four. The
preceding bound forces $c\equiv2\bmod4$. The path must take
common odd since common even gives opposed $F$ edges. The
same two $H$ edges remain in the graph, though the other
edges are tested afresh. The displacement $c-(3^d-1)$ is
nonzero by rule 3 and its valuation at two drops by one
at every such step. This cannot continue indefinitely.

With no edges we are already open. With one or two edges
a nonterminal opens within $K$ steps.
With three, a free child would give opening within $K+1$
steps. By fact 1 both children must therefore be terminal.
The edges witnessing a terminal have $\delta\le2$, so the
actual next graph still contains that terminal, a contradiction.
This proves termination without needing to evaluate the horizon
or any of the large time bounds in the search.

## Delay in the four-row example

Use the two pairs $x,H(x)$ and $z,H(z)$ in the statement, with
$z=27x+26+2^r$. On the first $r-1$ forced odd steps the
displacement after $i$ steps is $3^i2^{r-i}$. Until $i=r-1$
the intercept is two modulo four. A common even choice then
gives opposed $F$ edges, while both $H$ edges persist on common
odd choices. No earlier prefix passes (a).

After $r-1$ forced steps the intercept $c=26+2\cdot3^{r-1}$
is divisible by four. The two other mixed relations are
$H(z)=81x+3c+2$ and $z=9H(x)+c-18$. As $r$ grows their shortest
merger times eventually exceed $N+K+4$ by finiteness of the
short relations. Two common even choices give aligned $F$ edges
and then two $U$ edges. These open in at most $K$ more steps.
The other two mixed edges are still open, so the split is
attainable. Thus the length in (a) of the prefix itself cannot
be bounded in terms of the number of rows alone.
