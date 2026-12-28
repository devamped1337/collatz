---
name: theory/g0_cycles/L15424_parity_distance_and_block_edits/comparison
desc: |
  At each power of the base, a long interval contains either
  a high segment with few distinct words or two disjoint low
  segments reading the same factor up to edits. Count the
  intervals that must use more than the allowed number of edits.
tags: []
sources: []
created: 2026-12-26T08:27:02Z
updated: 2026-12-26T08:27:02Z
---

# theory/g0_cycles/L15424_parity_distance_and_block_edits/comparison

***

We prove [[theory/g0_cycles/L15424_parity_distance_and_block_edits/_index|L15424(c)]] under (H) of
[[theory/models_computation/L15422_moving_subspace_scales/_index|L15422]].
Use the [test for two low starts](_proof.md) and the
[test for high departures](dictionary.md). Logs are binary
except for $\ln$.

Take $P$ distinct departures on a segment of one sign over a
fixed odd denominator $b>0$. Write $x$ for its first absolute
numerator and $H_b(y)=\log\max(b,y)$ for the height at absolute
numerator $y$. This changes by at most one at each step. For
$y\ge b$ the new magnitude lies between $y/2$ and $2y$.
Otherwise it is at most $2b$ and the height has floor $\log b$.

Take a fixed alignment to $V$, allowing one rotation of $V$.
Use $E$ for its block count. To specify cuts, order all the
letters of each error along any monotone path from one end
of the error to the other. A cut at a prescribed boundary
on one side uses the last vertex at that boundary. For a
subinterval keep each nonempty clipped error as one error.
Each of its two lengths can only decrease. Ordered cuts give
ordered images on the other side and adjacent intervals
use a common cut. This treats a gap, even at an endpoint,
without duplicating any letter.

## 1. A partition of the comparison interval

Suppose an interval of $L$ departures uses at most $J$ errors.
Its comparison substring $U$ has length $L'$ with
$|L'-L|\le JM$. Take a sufficiently large power $\ell$ of $u$,
at most $P$, with
$$
                 L/\ell\ge400(K+1),\qquad JM\le\ell/100.
$$
We show that $U$ can be partitioned into $O(L/\ell)$ words
whose distinct members have total length less than $L/8$.

In case 1 of the card, rotation adds at most $\ell-1$ new
length-$\ell$ factors, since each crosses the old seam.
Thus $U$ has at most $(K+1)\ell$ distinct ones. Cut it into
blocks of length $q=\lfloor\ell/2\rfloor$ with a possible
last fragment. For each complete block choose its first
occurrence anywhere in $U$.

The union of these chosen occurrences has length at most
$(K+2)\ell$. Indeed a length-$\ell$ factor at $s$ with an
earlier occurrence excludes site $s+q-1$ from this union.
A length-$q$ block covering that site would lie wholly
inside the factor, so it too would have occurred earlier.
There are at least $L'-\ell+1-(K+1)\ell$ such excluded sites.

Place a grid of mesh $f=\lfloor\ell/1024\rfloor$ on $U$.
Cut each chosen occurrence at grid boundaries and copy the
cuts to its corresponding original blocks. Full grid cells
in the chosen occurrences are disjoint or identical. Counting
also at most two partial cells per complete block and the
last fragment, the total distinct length is at most
$$
               (K+2)\ell+2fL'/q+q<L/8 .
$$
Here $q\ge\ell/3$ and $f\ge\ell/2048$ also give the claimed
number of pieces.

In case 2 a substring of a rotation uses at most two
subintervals of $V$. Its partition consists of complete
tiles and at most six fragments of length at most $2\ell$.
The cuts can leave two partial pieces per subinterval and
there are at most two original end fragments. The cost of
the distinct words is at most $(2K+12)\ell<L/8$, and the
number of pieces is at most $L'/\ell+6$. For the refinement
on tile pairs add at most six vectors, one for each fragment
pair with coefficient one.

## 2. Testing two lengths

Let $B$ be the least power of $u$ at least $10^6(K+1)$.
Take $A$ a sufficiently large absolute integer multiple
of $B$ and $S$ as in the high departure test at $A,J$.
Use its polynomial choice when the extra condition on
tile pairs holds, allowing $k+6$ vectors. Set $R=S(J+2)$.
Take the constants large enough that $R\ge C_1(2J+2)$
for the test of two low starts.

For $N=u^i\ge B$ write $m=N/B$ and $n=BN$. Retain
indices with
$$
 \begin{aligned}
         m&\ge(M+\log(2b))\exp(100S^2 R^{15}),\\
         n&\ge100(1+H_b(x)),\qquad 8n\le P .
 \end{aligned}                                             \tag{2}
$$
We claim that except for $S^{O(1)}(J+2)^{15}$ indices, the
alignment on $[n,8n)$ uses more than $J$ errors. Suppose
it uses at most $J$. Each subinterval inherits that bound.

### High throughout the first interval

If all heights on $[n,4n)$ are at least $m/100$, take
$L=3n$ and partition at $\ell=N$. The starting height is
at most $H_b(x)+n\le2L/5$. All heights are at least $N/A$,
the number of pieces is $O(B)$, and $L/N=3B$. Thus $N$
is among the exceptional scales in the high departure test.

### A rise from low height

Otherwise some height on $[n,4n)$ is below $m/100$.
Suppose the height subsequently reaches $N/1000$ before
date $7n$. Before the first such crossing take the last
date of height below $N/10000$. This exists by the earlier
low value. Start immediately after this last date and take
$L=\lfloor N/2000\rfloor$ steps. These fit before the
crossing since height changes by at most one per step.
The starting height is at most $N/10000+1\le2L/5$,
and every height is at least $N/10000$. Partition at
$\ell=m$. Here $400(K+1)\le L/m\le B/2000$, the number
of pieces is $O(B)$, and the height floor exceeds $m/A$.
Thus $m$ falls under the same exceptional scale count.

### Two low copies

In the remaining case every height on $[4n,7n)$ is below
$N/1000$. Its comparison substring has length at least
$3BN-JM$. It contains disjoint equal factors of length
$h=\lfloor N/4\rfloor$.

* In case 1 more than $(K+1)N$ starts give a repeated
  length-$N$ factor. If their distance $d$ is at least $h$,
  take both prefixes. If $d<h$, the first occurrence has
  period $d$. A multiple of $d$ in $[N/2,N/2+d)$ is less
  than $3N/4$, so the prefix also occurs at that offset
  inside the first occurrence.
* In case 2 at least $(3BN-JM-12N)/(2N)>K$ complete tiles
  survive. Two equal ones give the desired prefixes.

Clip the alignment to each copy by the ordered cuts above.
This gives disjoint intervals of departures. Identify the
two reference factors and take the closed spans of all
errors in these reference coordinates, including point
spans for insertions. Merge intersecting spans, including
those touching at a single endpoint. There are at most
$2J$ components of total reference length at most $2JM$.
A component of length $s$ receives at most $s$ matched
letters and at most $JM$ replacement letters on each
actual side. Pair the two resulting strings as one error,
omitting pairs empty on both sides. Each has side lengths
at most $3JM$.

All reference letters outside these components give actual
matches, with count $n'$ satisfying
$$
                   N/5\le h-2JM\le n'\le h\le N/4.
$$
Their states differ by disjointness and distinctness.
The combined starting height is less than $N/500\le n'/16$.
By (2),
$$
 n'\ge (4JM+\log(2b))\exp(2(C_1(2J+2))^{15}).
$$
Thus [Section 5 of the proof](_proof.md) applies at $n'$
with $2J$ errors of size at most $4JM$.

Each exceptional dyadic scale of $N$, $m$, or $n'$ excludes
only $O(1)$ indices, since $u\ge2$, $B$ is fixed throughout,
and $N/5\le n'\le N/4$. Both high cases and the low case
together therefore cost at most $S^{O(1)}(J+2)^{15}$ indices.

## 3. Counting the intervals

The number of powers retained by (2) is at least
$$
      \frac{\log(P/(1+H_b(x)+M))}{\log u}
           -O(S^2 R^{15}+\log B).
$$
Indeed $H_b(x)\ge\log b$, and the lower cutoff on $N$
is at most $100 B(1+H_b(x)+M)\exp(100S^2R^{15})$.
Among indices left after the exclusions, take the largest
residue class modulo four. Consecutive starts grow by at
least a factor of 16. The gap after $[n,8n)$ is at least
$8n>M$. An original error can thus meet at most one of
these intervals, even if it uses no trajectory letter.
Each interval requires more than $J$ errors, so there are
at most $E/J$ intervals in the class. We obtain
$$
 \log\frac{P}{1+H_b(x)+M}
        \le O_u(S^{O(1)}(J+2)^{15})+O_u(E/J).
$$
Since $B=O_u(K)$ this gives (1) of the card for integers,
using a minimum alignment.

For a primitive $W$ with a one, use its rational cycle from
[Section 4 of the proof](_proof.md). Rotate the alignment
to start at the least magnitude. This rotates $V$ too
and may split one error, increasing the cost by at most one.
The new height $H_b(x)$ is at most $\log b+O(\log(2P))$
by that section. This gives the second version of (1),
absorbing an absolute additive constant. With fixed $u,K$
and bounded error count take $J=1$ and exponentiate to get
$\log b\ge c'P-\log(2P)-M$.

## 4. Growth of the error count

For a least positive integer cycle take the primitive version
with $b=1$. For a fixed escaping positive integer start all
departures are distinct by determinism. In both cases the
left side of (1) is at least $(\rho/2)\log P$ for large $P$
when $M\le P^{1-\rho}$. Choose
$J=\lfloor(\ln P)^{1/16}\rfloor$. With $K\le c_u\ln\ln P$
and $c_u$ sufficiently small the exponential factor in (1)
is at most $(\ln P)^{1/32}$ for large $P$. The same is true
of the polynomial factor for $K\le(\ln P)^{c_{u,k,t}}$
with a sufficiently small exponent. The first term on the
right is $o(\log P)$, giving the stated error lower bounds.
For fixed $u,K,\rho$ take $J=\lfloor c(\ln P)^{1/15}\rfloor$
with $c>0$ small enough that this term is at most
$(\rho/4)\log P$.

For instance let a deterministic program read positions
from zero in padded base $u$, most significant digit first,
with at most $K$ states per layer and a final binary output.
Every complete aligned block of $u^i$ outputs is determined
by the state before the last $i$ digits. A terminal partial
block is allowed, so the word meets the tiling condition.
If $u^i$ exceeds the word length the whole word is a fragment.
The program and the transitions at each layer can depend
on the length. If at each scale the complete aligned blocks
have at most two weights, those two pairs give the extra
condition with $k=2,t=0$.
