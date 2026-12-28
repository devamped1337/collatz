---
name: theory/g2_divergence/L15472_height_after_a_compressed_prefix/partitions
desc: |
  First occurrences test the partition condition by factor counts.
  Insertion of equal-length closed walks proves it for coded
  morphisms even when accessible letters grow at different rates.
tags: []
sources: []
created: 2026-12-26T08:27:02Z
updated: 2026-12-26T08:27:02Z
---

# theory/g2_divergence/L15472_height_after_a_compressed_prefix/partitions

***

We prove (c) of [[theory/g2_divergence/L15472_height_after_a_compressed_prefix/_index|L15472]]
and give an equivalent test for its condition (C). Both arguments
apply over any finite output alphabet.

## A test by factor counts

Let $P_w(m)$ count distinct contiguous factors of length $m$
inside $w$, including overlapping starts. Condition (C) is
equivalent to
$$
       \lim_{\alpha\downarrow0}\limsup_{n\to\infty}
                  P_w(\lfloor\alpha n\rfloor)/n=0.           \tag{1}
$$
Indeed a partition into $K$ pieces with total distinct length $D$
gives $P_w(m)\le D+(K-1)(m-1)$ by counting internal starts and
starts crossing a cut. First fix the tolerance for $D/n$, then
take $\alpha$ small with this $K$ fixed.

Conversely use the first-occurrence argument of
[[theory/g2_divergence/L14402_factor_counts_and_initial_height/_proof|L14402]].
Choose fixed $0<\alpha<\varepsilon/3$ small enough that for
$m=\lfloor\alpha n\rfloor$ we eventually have
$P_w(m)\le\varepsilon n/2$. Cut into consecutive pieces of
length $r=\lfloor m/2\rfloor$ and possibly one shorter final
piece. Choose each piece's earliest occurrence. Their union
misses position $s+r-1$ whenever $w[s,s+m)$ has an earlier copy.
Otherwise a chosen occurrence of length at most $r$ containing
this position would lie wholly inside the copied factor, so
would itself have an earlier copy.

These excluded positions are distinct for the
$n-m+1-P_w(m)$ such starts. The union thus has length at most
$m-1+P_w(m)$. Split all chosen intervals at all their endpoints
and pull the subdivisions back to the original pieces. Distinct
pieces of the refinement have total length at most that of
the union, since each comes from one interval between successive
endpoints. Their number counting repeats is $O(\alpha^{-2})$.
This proves (C). The test concerns finite words, so large factor
counts elsewhere in an infinite word do not preclude it.

## Exponentially growing coded prefixes

Let $A$ be the alphabet of $\sigma$ and
$M_j=|\psi(\sigma^j(a))|$. These lengths are nondecreasing by
nesting. Give each occurrence of $c$ in $\sigma(b)$ an edge from
$b$ to $c$. Then $M_j$ sums the weights of length-$j$ paths
from $a$, weighting a path ending at $c$ by $|\psi(c)|$.

Call a strongly connected component branching if some vertex
has two internal outgoing edges, counting multiplicity. Paths
avoiding these components have polynomial total weight. Indeed
each remaining component is a simple directed cycle or a single
vertex without a loop. A path leaving one cannot return. There
are boundedly many choices of component sequence and connecting
edges, and at most $(j+1)^{|A|}$ choices of the internal lengths.
Internal movement is determined by its length and starting point.

At each vertex of each branching component there are two
different closed walks of one common positive length $r$. Travel
to a vertex with a choice, take either edge, and return to the
starting vertex. Repeat each walk to a common multiple of all
the lengths so obtained. The edge where the two walks differed
still distinguishes them. For a path meeting any branching
component, insert either walk at the first vertex in such a
component. The new path retains the weight. Locate the first
such vertex and delete the next $r$ edges to recover the old path.

By the growth hypothesis some positive-weight path meets such a
component. Iterated insertion and monotonicity give an exponential
lower bound for all large $j$. The polynomial weight of the paths
avoiding these components is therefore $o(M_j)$. Inserting on all
other paths gives $M_{j+r}\ge(3/2)M_j$ eventually.

There is a fixed $b$ such that every accessible letter occurs
in $\sigma^b(a)$, by nesting. Hence every accessible $c$ has
$|\psi(\sigma^j(c))|\le M_{j+b}$. Take the least $j$ with
$M_j\ge n$, and fix $s>b+1$. For large $n$, the individual
letters of $\sigma^s(a)$ after applying $\psi\sigma^{j-s}$
cut the coded word into at most $|\sigma^s(a)|$ nonempty pieces.
Only $|A|$ different images are possible. Thus
$$
    \frac{D}{n}\le |A|\frac{M_{j-s+b}}{M_{j-1}}
       \le |A|(2/3)^{\lfloor(s-b-1)/r\rfloor}.
$$
Choose $s$ first to make this arbitrarily small. Restrict to
length $n$ by copying cuts as in [§1 of the proof](_proof.md).
For a block starting at $i\le Cn$, use the prefix of length
$i+n$ with tolerance $\varepsilon/(1+C)$ and restrict again.

The argument also passes through a fixed deterministic machine
with $R$ states emitting at most $L$ letters per input symbol,
provided $O(n)$ initial input symbols suffice to emit $n$ letters.
An input piece has at most $R$ images, one per entering state.
Their total distinct length increases by at most the factor $RL$.
Omit empty images and copy the cut at the last output needed.

## A word with quadratic factor complexity

Take
$$
 a\mapsto abc,\quad b\mapsto bb,\quad c\mapsto cd,\quad d\mapsto d.
$$
Start at $a$, erase $a$, and send $b$ to one and $c,d$ to zero.
The output is the concatenation of $1^{2^j}0^{j+1}$ for $j\ge0$.
It has (C) on prefixes by the preceding argument.

Yet the number of distinct length-$m$ factors of the infinite
word is of order $m^2$. For large $m$ every zero run of length
$m/4\le k\le m/2$ has at least $m$ ones on each side. Each
$1^i0^k1^{m-k-i}$ with $1\le i<m-k$ occurs, giving the lower
bound. Only $O(m)$ starts precede the first run of at least
$m$ ones, by summing the preceding run lengths. Later factors
meet at most one zero run, so the interval of their zeros
determines them. This gives the upper bound.

Thus the superlinear count required of a nonperiodic rational
itinerary by [[theory/g2_divergence/L15201_superlinear_complexity_for_the_two_three_class/_index|L15201]]
would hold for this word. But it is not eventually periodic
since its finite runs of ones have unbounded lengths. A fixed
rational realizing it would have distinct inputs and violate
L15472(b).
