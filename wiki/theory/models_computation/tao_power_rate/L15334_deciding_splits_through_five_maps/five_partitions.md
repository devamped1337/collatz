---
name: theory/models_computation/tao_power_rate/L15334_deciding_splits_through_five_maps/five_partitions
desc: |
  Deciding the opening test for any partition of at most
  five rows. For a triangle and a separate pair, a finite
  calculation keeps the two actual choices on the triangle
  and allows either matching with the pair.
tags: []
sources: []
created: 2026-12-26T06:14:10Z
updated: 2026-12-26T06:14:10Z
---

# theory/models_computation/tao_power_rate/L15334_deciding_splits_through_five_maps/five_partitions

***

For [[theory/models_computation/tao_power_rate/L15334_deciding_splits_through_five_maps/_index|L15334(c)]]
we decide whether a prefix opens all mixed edges for any
partition on at most five rows. Take $N=N(5)$ and use the
notation and stopping rules of the [split proof](_proof.md).
Color the rows by their blocks. Throughout the induction,
including restrictions to fewer colors, success means
$\delta>N$ on every mixed edge. For three or more blocks
the [partition criterion](partition_support.md) identifies
existence of such a prefix with $C(Q)>0$.

The only extra shape needed on a long branch consists of
a triangle of three mixed edges and a separate mixed pair.
Treat the two choices on the triangle exactly. Allow either
matching of those choices with the two children of the
separate pair, which we call the external edge.

## Triangles and matchings

Work with an integral list. Sort the three triangle rows
by count and then by intercept. Take the first row as
variable. Write
$$
 t=((g,b),(h,c))
 \quad\text{for}\quad
 x,\quad 3^g x+b,\quad 3^h x+c.
$$
The parameters of the three edges are $(g,b),(h,c)$, and
$(h-g,c-3^{h-g}b)$. All intercepts are integral. The children
of $t$ use $x=2v$ and $x=1+2v$, followed by the shortcut and
the same normalization. Forgetting labels is safe since
every pair on the triangle is mixed.

Use the same terminal test on the four monitored edges
as on smaller tuples. Stop on $X$, two $F$'s, or two $H$'s.
As before a state is blocked if some tree of matchings
prevents opening before a terminal. This includes terminal
states. All other states are free.
The triangle alone is terminal on the set
$$
 B=[X]\ \cup\ \{((1,1),(2,4)),\ ((1,2),(2,8))\},
$$
where $[e]$ means all triangles containing edge $e$.
Indeed two $F$'s or two $H$'s in a distinct triple must
form a chain.

For triangle sets $A,D$ let $C(A,D)$ consist of parents
with one child in each set, in either order. The
[finite check](evidence/util/triangles.py) gives $C(B,B)=B$.
Thus a triangle outside $B$ opens in at most $K+1$ steps
without meeting $B$. Indeed apply fact 1 of the three-edge
calculation to its actual matching. Unless already open,
it has a free child since two terminal children would
put it in $B$.

Consequently blocked nonterminals range over a finite
family of states $(t,e)$. If the external edge $e$ has
$\delta>N+K+1$, open the triangle alone. If at most one
triangle edge has $\delta\le N+K+1$, open that edge and
the external edge by the two-edge bound. Omitted edges
stay above $N$ and cannot take part in a terminal. In the
remaining cases two short edges determine the triangle
up to finitely many choices and the external edge has
bounded merger time. The same argument bounds the time
to open free states uniformly, say by $K_*$ with
$K_*\ge K+1$. Each free state in the finite family has
a finite bound. Otherwise there would be trees of matchings
blocking to each finite depth. Finite branching would give
an infinite blocking tree.

## Computing the triangle tables

A table is a union of clauses $[e]$ and individual triangles.
Remove individual triangles covered by any such clause.
Two distinct edges determine the triangle once the common
endpoint is specified. For parameters $(g,b),(h,c)$ with
$g\le h$, try a shared lower row, either order in a chain,
or a shared upper row. In this last case the relation of
the lower rows has gap $h-g$ and intercept $(c-b)/3^g$,
which must be integral. This gives table intersections.

To invert a child of two or three rows, choose each old
parity $p_i$ separately. A child site $y_i=3^{g_i}v+b_i$
comes from
$$
             (2y_i-p_i)/3^{p_i}.
$$
Use counts $g_i-p_i$ since the slopes have a common
factor two. Normalize and keep integral intercepts.
In the program the intercepts are scaled by three before
normalization and divided back afterwards. This inverts
every possible choice, including reversals at ties.

For $C(A,D)$ invert each individual triangle in either
table and test the complementary child in the other.
For two one-edge clauses, the two child witnesses may
use the same edge. Then the parent clause is itself
a one-edge condition, found by inversion and testing both
children. Otherwise join the two parent edges as above
and test both actual triangle children. In $C(A,\mathrm{all})$
there is no condition on the other child.

**External gaps.** Suppose the maximum external gap $G$
of a blocked nonterminal is at least three. Project onto
the triangle just as the [split proof](_proof.md) projects
onto two edges. At gap $G+1$ use $B$. At a positive
gap the terminal cover is
$B^+=[X]\cup[F]\cup[H]$, and at gaps at least two
one may use $B$.

Add $G,G-1,G-2$ successively. With upper table $A$ start
$W=B^+\cup C(A,\mathrm{all})$ and close under adjoining
$C(W,W)$. In a blocking tree an occurrence outside $W$
must hold the external gap, with at least one child outside.
Both children cannot be outside, since that would allow
an infinite hold of a positive gap from each first parity.
Thus starting from the unrestricted table, five updates
$R\gets W\cup C(W,R)$ preserve coverage. After each addition
make up to twelve top-to-bottom refinements, intersecting
each current table $R$ with the union of the terminal cover,
$C(R,R)$ and $C(A,D)$ for its neighbors above and below.
Use $B^+$ and unrestricted $D$ at the bottom, and $B$ for
terminals elsewhere.

Counting one-edge clauses and individual triangles separately,
the final sizes after each addition are
$$
 ((3,27)),\qquad
 ((1,16),(3,56)),\qquad
 ((1,2),(1,16),(3,56)).
$$
The last top table equals $B$, contradicting maximality.
Thus the external gap is at most two on a blocked
nonterminal. Repeating with boundary three gives the
two-level tables above, denoted by $A_2,A_1$.

**Ties and unit gaps.** For a distinct external tie use
$Z=B\cup C(A_1,A_1)$. The check gives $C(Z,Z)\subseteq Z$.
This suffices since every such tie eventually splits on
all paths, with two gap-one children at that step.

For external $F$, $H$, and every other unit gap use
tables $R_F,R_H,J$ initially equal to $A_1$. Put
$D=C(J,J\cup R_H)$. Twice intersect the four current
tables simultaneously with the respective bounds
$$
\begin{aligned}
 R_F &: \quad B\cup[F]\cup C(A_2,\mathrm{all}),\\
 R_H &: \quad B\cup[H]\cup C(R_F,R_H),\\
 J   &: \quad B\cup D\cup C(A_2,Z),\\
 Z   &: \quad B\cup D\cup C(Z,Z).
\end{aligned}
$$
Indeed $F$ gives $U,X$ and $H$ gives $F,H$.
At other unit gaps an odd intercept gives gap two and
a distinct tie. An even intercept $b\ne2$ gives two
unit gaps with intercepts $b/2,(3b-2)/2$ of opposite
parity, neither equal to one. A splitting tie of odd
difference $b>0$ gives unit intercepts $(1+3b)/2$ and
$(1-3b)/2$, neither one, with at most one equal to two.

All remaining one-edge clauses now imply a terminal for
the corresponding external type. The union of individual
triangles in the five tables, outside $B$, has size 92.
Each of these triangles admits a choice of at most two
steps leaving this set while avoiding $B$. Follow that
choice in a blocking tree. By the exit the external edge
must have reached $X,F$, or $H$ since no blocked
nonterminal remains possible. Inverting through at most
two steps, keeping gaps at most two throughout, gives
15 possible initial external parameters.

Combine these with the 92 triangles, keeping nonterminals
in the relevant tables. Delete a state unless some matching
gives two allowed children, where allowed means terminal
or still listed. The sizes are
$$
                   414,\quad 86,\quad 58,\quad 55,\quad 55.
$$
This retains all blocked nonterminals. The check establishes
two facts about the last list.

1. No entry has external edge $U$.
2. Starting at any entry and using only matchings with
   two allowed children, every path reaches a terminal
   within three steps, or stops earlier for lack of such
   a matching.

## The actual parities

Return to actual bits on four monitored edges. A terminal
triangle already prevents opening, by rule 3 and the
opposed parities in a chain of two $F$'s. Suppose the
triangle is outside $B$ and the external pair is distinct.

If there are two $F$ edges, one is external. Opposed
parities prevent opening. Aligned parities allow both
lower sites even, giving two $U$ edges. No triangle
edge merges, since its only $F$ gives $U$. A triangle
with $U$ and distinct rows lies outside $B$. Hence the
child is free by fact 1 of the last list.

For two $H$ edges let $x,z=3^d x+c$ be the lower rows
in increasing count order as in rule 3. We show that
if $c\not\equiv2\bmod4$ the monitored edges open within
$K_*+3$ steps.

Write $t_0,t_1$ for the triangle children in order of
lower parity on the unique triangle $H$. If that edge
joins the second and third rows, the lower parity is the
first row parity plus $b$ modulo two. Otherwise the lower
row is the first. Write $A_e$ for triangles giving
an allowed state with external
edge $e$ on the last list, including terminals. Thus for
$e=F,H$ take $B\cup[e]$ and the individual triangles
listed with $e$.

* For odd $c$ the two children are $(t_0,H),(t_1,F)$.
  If both are allowed then $t_1$ still contains $H$, so
  $t\in[H]\cap C(A_F\cap[H],A_H)$. The check gives nine
  individual triangles and no one-edge clause. For each
  outside $B$, testing the actual order gives
  $t_0\notin A_H$ or $t_1\notin A_F$. Thus a child is free.
* For $4\mid c$, the common even step gives aligned
  $F$ edges. This works unless $t_0\in B$. The table
  $[H]\cap C(B,\mathrm{all})$ again contains just nine
  individual triangles. Testing $t\notin B$ and $t_0\in B$
  leaves only $((1,1),(2,5))$ and $((2,5),(3,17))$.

In these two exceptions take common odd. Both $H$ edges
persist. The respective triangles after one and two
successive common odd steps are
$$
\begin{array}{c|c}
 \text{one}&\text{two}\\ \hline
 ((2,2),(3,8)) & ((2,-1),(3,-1))\\
 ((3,8),(4,26))& ((3,-1),(4,-1)).
\end{array}
$$
Both columns avoid $B$ and the two exceptions.
For $c'=(3c+1-3^d)/2$ odd or divisible by four we can
therefore exit after the first common odd step. If
$c'\equiv2\bmod4$, then $d$ is even since $4\mid c$.
The next common odd step makes $c''$ odd. This proves
the bound.

## Termination for every partition

Run the search of the [split proof](_proof.md) with
success tested by opening all mixed edges. This is
decidable at a node by testing all words through
length $N$. Use induction on list size at same-color
collapses and proper restrictions, always for opening.
A single color succeeds immediately. Two distinct rows
can open by raising their count gap past $N$ after any
initial tie. Retain the repetition test and rule 3.
A word opening all mixed edges opens them on every
restriction. The normalized state preserves
the opening test and its reachability in each number of
steps. Thus the search is sound and terminates on positive
instances. A witness can be found by testing the original
words in order of length.

On a negative instance take a hypothetical infinite path
of distinct normalized states. As in the split proof the
rows are eventually integral. Draw mixed edges with
$\delta\le h=N+K_*+4$. Components of four or more
vertices again occur only finitely often. Indeed for
four and an isolate, the finite family of normalized
four-row restrictions that pass the smaller decision
has a finite bound $b$ for opening. Some mixed edge to
the isolate must have $\delta\le N+b$, or the same word
would suffice globally. Thus the full list is connected
at a fixed threshold and can occur only finitely often.
The same finiteness holds directly for connected lists
of four or five.

Thereafter the graph has at most three edges, or it is
a triangle and a separate pair. For either shape opening
its edges within $K_*+4$ steps is impossible, since all
omitted edges stay open that long. No graph can contain
a terminal on this tail. Indeed rule 3 and the actual
parity arguments here and in the split proof exclude
all except two disjoint $H$ edges with $c\equiv2\bmod4$.
With at most three edges any third edge in this case
must join the fifth row to one of the four. Common even
gives opposed $F$ edges, so the path must take common odd.
The same two $H$ edges persist in the next graph. Thus
common odd would have to continue forever. Rule 3 ensures
$c-(3^d-1)\ne0$, and its valuation at two drops by one
at each step. This proves the exclusion.

With at most three edges the contradiction now follows
as in the split proof, since two terminal children would
put a terminal in the next graph. With four edges track
these same four for three more steps. At each step a free
child would give a short enough opening from the initial
graph. Thus the initial state must be on the last list
and every matching encountered before a terminal must
have both children allowed. By fact 2 a terminal occurs
within three steps. Its witnessing edges have $\delta\le2$
and therefore occur in the graph at that date. This is
again impossible, proving termination.
